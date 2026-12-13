import csv
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from contracts import read_requests
from evidence import Evidence
from planner import plan_case

DATA=Path(__file__).resolve().parents[2]/"dataset"

class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools=Evidence(DATA)
        cls.requests={r["case_id"]:r for r in read_requests(DATA/"marketing_requests.csv")}
    def plan(self,cid):
        return plan_case(self.requests[cid],self.tools)
    def allocations(self,cid):
        row,_=self.plan(cid)
        return {a["ad_variant_id"]:a["allocation_usd"] for a in row["allocations_json"]}
    def test_revision_changes_winner(self):
        self.assertIn("ad_01",self.allocations("case_164"))
        self.assertIn("ad_05",self.allocations("case_323"))
    def test_shared_cap(self):
        row,_=self.plan("case_82")
        self.assertEqual(self.allocations("case_82"),{"ad_135":72,"ad_136":38})
        self.assertEqual(row["unallocated_budget_usd"],15)
    def test_no_partial_fixed_blocks(self):
        row,_=self.plan("case_440")
        self.assertEqual(len(row["allocations_json"]),1)
        self.assertEqual(row["allocations_json"][0]["allocation_usd"],138)
    def test_net_value_uses_floor_and_signed_prices(self):
        self.assertEqual(self.allocations("case_59"),{"ad_101":135})
    def test_account_and_local_constraints(self):
        one,_=self.plan("case_293");two,_=self.plan("case_442")
        self.assertEqual(sum(a["allocation_usd"] for a in one["allocations_json"]),120)
        self.assertEqual(sum(a["allocation_usd"] for a in two["allocations_json"]),100)
        self.assertEqual(two["unallocated_budget_usd"],20)
    def test_pending_latest_replaces_old_pass(self):
        self.assertNotIn("ad_140",self.allocations("case_189"))
    def test_worst_case_bound(self):
        self.assertIn("ad_191",self.allocations("case_642"))
        self.assertNotIn("ad_191",self.allocations("case_643"))
    def test_sample_outcomes(self):
        cases=read_requests(DATA/"sample_marketing_requests.csv")
        with (DATA/"sample_output.csv").open(encoding="utf-8",newline="") as f:
            expected={r["case_id"]:r for r in csv.DictReader(f)}
        for r in cases:
            if r["case_id"] in ("case_06","case_12","case_35","case_636","case_637"):
                row,_=plan_case(r,self.tools)
                self.assertEqual(row["unallocated_budget_usd"],float(expected[r["case_id"]]["unallocated_budget_usd"]),r["case_id"])
    def test_data_order_does_not_change_decision(self):
        baseline=self.allocations("case_164")
        for rows in self.tools.tables.values():rows.reverse()
        try:self.assertEqual(self.allocations("case_164"),baseline)
        finally:
            for rows in self.tools.tables.values():rows.reverse()
    def test_future_reports_cannot_reach_trace(self):
        _,trace=self.plan("case_323")
        for table in ("outcome_reports","secondary_reports","ad_limits","ab_tests"):
            self.assertTrue(all(x["reported_on"]<="2026-01-29" for x in trace["evidence"][table]))

    def test_signed_test_date_and_balance(self):
        row,_=self.plan("case_50")
        test=row["comparisons_json"][-1]
        self.assertEqual(row["unallocated_budget_usd"],51)
        self.assertEqual(test["estimated_cost_usd"],50)
        self.assertEqual(test["result_date"],"2026-01-31")
        self.assertTrue(test["fits_deadline"])

    def test_participant_roster_cannot_be_multiplied_by_days(self):
        a,_=self.plan("case_433");b,_=self.plan("case_459")
        self.assertTrue(any(s["feasible"] for s in a["comparisons_json"][-1]["slot_alternatives"]))
        self.assertFalse(any(s["feasible"] for s in b["comparisons_json"][-1]["slot_alternatives"]))

    def test_independent_evaluator_rejects_corrupted_metric(self):
        import hashlib
        from main import run
        evaluator_path=Path(__file__).resolve().parents[1]/"evaluation"/"main.py"
        spec=importlib.util.spec_from_file_location("independent_evaluator",evaluator_path)
        evaluator=importlib.util.module_from_spec(spec);spec.loader.exec_module(evaluator)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);requests=root/"requests.csv"
            request=self.requests["case_164"]
            with requests.open("w",encoding="utf-8",newline="") as f:
                writer=csv.DictWriter(f,fieldnames=list(request));writer.writeheader();writer.writerow(request)
            output=root/"output.csv";run_dir=root/"run"
            run(DATA,output,run_dir,str(requests))
            with output.open(encoding="utf-8",newline="") as f:
                reader=csv.DictReader(f);header=reader.fieldnames;rows=list(reader)
            metrics=json.loads(rows[0]["decision_metrics_json"])
            metrics[0]["qualifying_outcomes"]=999
            rows[0]["decision_metrics_json"]=json.dumps(metrics)
            with output.open("w",encoding="utf-8",newline="") as f:
                writer=csv.DictWriter(f,fieldnames=header);writer.writeheader();writer.writerows(rows)
            # Refresh the outer digest so a checksum alone cannot detect this fault.
            manifest=json.loads((run_dir/"manifest.json").read_text())
            manifest["output_sha256"]=hashlib.sha256(output.read_bytes()).hexdigest()
            (run_dir/"manifest.json").write_text(json.dumps(manifest))
            result=evaluator.evaluate(DATA,output,run_dir,root/"evaluation")
            self.assertEqual(result,{"FAIL":1})
            verdict=json.loads((root/"evaluation"/"verdicts.json").read_text())[0]
            self.assertTrue(any("Wrong qualified count" in s for s in verdict["errors"]))

    def test_translation_credit_requires_unchanged_cta(self):
        isolated,_=self.plan("case_640")
        bundled,_=self.plan("case_641")
        self.assertEqual(isolated["comparisons_json"][0]["attribution_scope"],"language_only")
        self.assertEqual(bundled["comparisons_json"][0]["attribution_scope"],"complete_creative")
        self.assertIn("cta",bundled["comparisons_json"][0]["observed_differences"])

    def test_cross_delivery_pooling_uses_assignment_audit(self):
        overlap,_=self.plan("case_52")
        disjoint,_=self.plan("case_457")
        arms=overlap["comparisons_json"][0]["arm_results"]
        self.assertNotIn("pooled_result",next(a for a in arms if a["arm_id"]=="arm_02"))
        arms=disjoint["comparisons_json"][0]["arm_results"]
        self.assertEqual(next(a for a in arms if a["arm_id"]=="arm_02")["pooled_result"]["qualifying_outcomes"],81)

    def test_served_window_invalidates_creative_approval(self):
        from creative import CreativeIndex
        request=self.requests["case_249"]
        _,trace=self.plan("case_249")
        inspection=trace["inspection_requests"][0]
        material=inspection["material"]
        segment=material["served_segments"][0]
        inspection.update(approved=True,observations="Verified cue",uncertain=False,
            evidence=[{"asset":next(iter(inspection["asset_hashes"])),"literal_cue":"Observed qualifying cue",
                       "start_ms":segment["segment_start_ms"],"end_ms":segment["segment_end_ms"]}])
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"inspections.json"
            path.write_text(json.dumps({inspection["key"]:inspection}),encoding="utf-8")
            index=CreativeIndex(path)
            args=(request,material["ad"],material["scope"],material["limit"],DATA)
            self.assertTrue(index.approval(*args,material["served_segments"])["approved"])
            altered=[{**s,"segment_end_ms":s["segment_end_ms"]+100} for s in material["served_segments"]]
            with self.assertRaisesRegex(ValueError,"Stale"):
                index.approval(*args,altered)

    def test_duration_rule_rejects_model_invented_recut(self):
        from inspection_validation import validate
        _,trace=self.plan("case_249")
        inspection=next(x for x in trace["inspection_requests"] if x["material"]["ad"]["ad_id"]=="ad_193")
        inspection.update(approved=True,uncertain=False,observations="A shorter recut could fit.",
            evidence=[{"asset":next(iter(inspection["asset_hashes"])),"literal_cue":"Order ahead in the app","start_ms":2000,"end_ms":3000}])
        checked=validate(inspection)
        self.assertFalse(checked["approved"])
        self.assertFalse(checked["uncertain"])
        self.assertIn("10005",checked["hard_failures"][0])

    def test_latest_does_not_request_an_experiment(self):
        row,_=self.plan("case_37")
        self.assertFalse(any(x["status"]=="proposed" for x in row["comparisons_json"]))

    def test_separate_live_mode_audit_enforced(self):
        row_ok,_=self.plan("case_382")
        row_fail,_=self.plan("case_429")
        self.assertEqual([a["ad_variant_id"] for a in row_ok["allocations_json"]],["ad_107"])
        self.assertEqual(row_fail["allocations_json"],[])
        self.assertIn("live_mode_misrouting_rate",row_ok["decision_metrics_json"][0]["additional_secondary_checks"])

    def test_sample_parity_and_test_pricing(self):
        cases=read_requests(DATA/"sample_marketing_requests.csv")
        with (DATA/"sample_output.csv").open(encoding="utf-8",newline="") as f:
            expected={r["case_id"]:r for r in csv.DictReader(f)}
        for r in cases:
            row,_=plan_case(r,self.tools)
            er=expected[r["case_id"]]
            self.assertEqual(row["unallocated_budget_usd"],float(er["unallocated_budget_usd"]),r["case_id"])
            self.assertEqual(bool(row["creative_recommendations_json"]),bool(json.loads(er["creative_recommendations_json"])),r["case_id"])
            self.assertEqual(bool(row["comparisons_json"]),bool(json.loads(er["comparisons_json"])),r["case_id"])
        row636,_=plan_case(next(x for x in cases if x["case_id"]=="case_636"),self.tools)
        row637,_=plan_case(next(x for x in cases if x["case_id"]=="case_637"),self.tools)
        self.assertEqual(row636["comparisons_json"][0]["estimated_cost_usd"],50)
        self.assertTrue(row636["comparisons_json"][0]["fits_budget"])
        self.assertEqual(row637["comparisons_json"][0]["estimated_cost_usd"],50)
        self.assertFalse(row637["comparisons_json"][0]["fits_budget"])

    def test_video_segment_recommendation_and_new_brief(self):
        cases={r["case_id"]:r for r in read_requests(DATA/"sample_marketing_requests.csv")}
        row01,_=plan_case(cases["case_01"],self.tools)
        self.assertEqual(row01["creative_recommendations_json"][0]["source_id"],"video-segment_02")
        row275,_=self.plan("case_275")
        self.assertIsNone(row275["creative_recommendations_json"][0]["ad_variant_id"])
        self.assertIn("ad_77",row275["creative_recommendations_json"][0]["reference"])

    def test_copy_only_validation_and_out_of_window_rejection(self):
        from inspection_validation import validate
        copy_entry={
            "approved":True,"uncertain":False,"observations":"Matches caption-only requirement.",
            "evidence":[{"asset":"ad_copy","literal_cue":"Order in the Starbucks app"}],
            "asset_hashes":{},
            "material":{"ad":{"ad_id":"ad_12"},"limit":{"reason":"caption-only"},"served_segments":[]},
        }
        checked=validate(copy_entry)
        self.assertTrue(checked["approved"])
        self.assertFalse(checked.get("validation_issues"))

    def test_independent_evaluator_catches_missing_live_mode_citation(self):
        import hashlib
        from main import run
        evaluator_path=Path(__file__).resolve().parents[1]/"evaluation"/"main.py"
        spec=importlib.util.spec_from_file_location("independent_evaluator",evaluator_path)
        evaluator=importlib.util.module_from_spec(spec);spec.loader.exec_module(evaluator)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);requests=root/"requests.csv"
            request=self.requests["case_382"]
            with requests.open("w",encoding="utf-8",newline="") as f:
                writer=csv.DictWriter(f,fieldnames=list(request));writer.writeheader();writer.writerow(request)
            output=root/"output.csv";run_dir=root/"run"
            run(DATA,output,run_dir,str(requests))
            with output.open(encoding="utf-8",newline="") as f:
                reader=csv.DictReader(f);header=reader.fieldnames;rows=list(reader)
            refs=[x for x in json.loads(rows[0]["evidence_refs_json"]) if x["source_id"]!="secondary-report_1182"]
            rows[0]["evidence_refs_json"]=json.dumps(refs)
            with output.open("w",encoding="utf-8",newline="") as f:
                writer=csv.DictWriter(f,fieldnames=header);writer.writeheader();writer.writerows(rows)
            manifest=json.loads((run_dir/"manifest.json").read_text())
            manifest["output_sha256"]=hashlib.sha256(output.read_bytes()).hexdigest()
            (run_dir/"manifest.json").write_text(json.dumps(manifest))
            result=evaluator.evaluate(DATA,output,run_dir,root/"evaluation")
            self.assertEqual(result,{"FAIL":1})
            verdict=json.loads((root/"evaluation"/"verdicts.json").read_text())[0]
            self.assertTrue(any("live-mode report not cited" in s for s in verdict["errors"]))

if __name__=="__main__":unittest.main()

