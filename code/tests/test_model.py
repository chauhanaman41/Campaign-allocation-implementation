import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from model import Gemini, ProviderRejectionError
from usage import summarize


class TransportTests(unittest.TestCase):
    def test_budget_rejects_before_generation(self):
        with tempfile.TemporaryDirectory() as directory, patch("model.google_api_key",return_value="test"):
            root=Path(directory)
            client=Gemini("test-model",root/"cache",root/"usage.jsonl",1,1,.0001)
            with patch.object(client,"_post",return_value={"totalTokens":100000}) as post:
                with self.assertRaisesRegex(RuntimeError,"budget"):
                    client.call("inspect")
                self.assertEqual([c.args[0] for c in post.call_args_list],["countTokens"])

    def test_cache_retains_original_cost_and_skips_network(self):
        with tempfile.TemporaryDirectory() as directory, patch("model.google_api_key",return_value="test"):
            root=Path(directory)
            client=Gemini("test-model",root/"cache",root/"usage.jsonl",1,2,1)
            response={"usageMetadata":{"promptTokenCount":20,"candidatesTokenCount":10,"thoughtsTokenCount":5},
                      "candidates":[{"finishReason":"STOP","content":{"parts":[{"text":'{"approved":true}'}]}}]}
            with patch.object(client,"_post",side_effect=[{"totalTokens":20},response]):
                result=client.call("inspect")
            first=client.last_record
            with patch.object(client,"_post",side_effect=AssertionError("Unexpected network")):
                self.assertEqual(result,client.call("inspect"))
            summary=summarize([first,client.last_record],500)
            self.assertTrue(client.last_record["cache_hit"])
            self.assertEqual(summary["model_calls"],1)
            self.assertEqual(summary["total_tokens"],35)
            self.assertAlmostEqual(summary["estimated_cost_usd"],.00005)

    def test_failed_generation_retains_cost_reservation(self):
        with tempfile.TemporaryDirectory() as directory, patch("model.google_api_key",return_value="test"):
            root=Path(directory)
            client=Gemini("test-model",root/"cache",root/"usage.jsonl",1,2,1)
            with patch.object(client,"_post",side_effect=[{"totalTokens":20},RuntimeError("network")]):
                with self.assertRaises(RuntimeError):client.call("inspect")
            restored=Gemini("test-model",root/"cache",root/"usage.jsonl",1,2,1)
            self.assertGreater(restored.spent,0)
            self.assertEqual(json.loads((root/"usage.jsonl").read_text())["status"],"reserved")

    def test_rate_limit_rejection_releases_unbilled_reservation(self):
        with tempfile.TemporaryDirectory() as directory, patch("model.google_api_key",return_value="test"):
            root=Path(directory)
            client=Gemini("test-model",root/"cache",root/"usage.jsonl",1,2,1)
            with patch.object(client,"_post",side_effect=[{"totalTokens":20},ProviderRejectionError(429,"quota")]):
                with self.assertRaises(ProviderRejectionError):client.call("inspect")
            restored=Gemini("test-model",root/"cache",root/"usage.jsonl",1,2,1)
            self.assertEqual(restored.spent,0)
            records=[json.loads(line) for line in (root/"usage.jsonl").read_text().splitlines()]
            summary=summarize(records,500)
            self.assertEqual(summary["model_calls"],0)
            self.assertEqual(summary["unresolved_reservations_usd"],0)


if __name__=="__main__":unittest.main()
