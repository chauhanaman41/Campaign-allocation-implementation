"""CLI and reproducible public run API."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import uuid
from contracts import read_requests, write_csv, dump
from evidence import Evidence
from creative import CreativeIndex
from planner import plan_case
from usage import summarize

def encode(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    raise TypeError(type(value).__name__)

def run(dataset, output, run_dir, requests="marketing_requests.csv", inspections=None, usage_ledger=None):
    dataset, output, run_dir = Path(dataset), Path(output), Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "traces").mkdir(exist_ok=True)
    tools, index = Evidence(dataset), CreativeIndex(inspections)
    rows, states, needs, pairs = [], {}, [], defaultdict(list)
    consumed_calls = {}
    code_root = Path(__file__).parent
    manifest = {
        "run_id": str(uuid.uuid4()), "started_at": datetime.now(timezone.utc).isoformat(),
        "requests": requests,
        "inputs": {str(p.relative_to(dataset)): hashlib.sha256(p.read_bytes()).hexdigest() for p in dataset.rglob("*") if p.is_file() and (not p.name.startswith("sample_") or p.name == requests)},
        "code": {str(p.relative_to(code_root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in code_root.rglob("*.py")},
        "model_calls": 0, "input_tokens": 0, "output_tokens": 0, "estimated_cost_usd": 0,
    }
    manifest["media_observations_sha256"]=hashlib.sha256((code_root/"media_observations.json").read_bytes()).hexdigest()
    manifest["trace_directory"] = "traces/" + manifest["run_id"]
    trace_directory = run_dir / manifest["trace_directory"]
    trace_directory.mkdir(parents=True)
    for request in read_requests(dataset / requests):
        row, trace = plan_case(request, tools, index)
        for inspection in trace.get("inspection_evidence", []):
            usage = inspection.get("model_usage")
            if usage:
                consumed_calls[usage["call_id"]] = usage
        trace["run_id"] = manifest["run_id"]
        trace["row_sha256"] = hashlib.sha256(dump(row).encode()).hexdigest()
        (trace_directory / (request["case_id"] + ".json")).write_text(
            json.dumps(trace, ensure_ascii=False, indent=2, default=encode), encoding="utf-8")
        rows.append(row)
        states[request["case_id"]] = trace["review"]
        needs.extend(trace["inspection_requests"])
        signature = tuple((k, v) for k, v in request.items() if k != "case_id")
        pairs[signature].append({"case_id": request["case_id"], "allocations": row["allocations_json"], "unallocated": row["unallocated_budget_usd"]})
    temporary_output = output.with_suffix(output.suffix + ".tmp")
    write_csv(temporary_output, rows)
    temporary_output.replace(output)
    manifest.update(request_count=len(rows), output_sha256=hashlib.sha256(output.read_bytes()).hexdigest(), review_cases=sum(bool(x) for x in states.values()))
    manifest["consumed_usage"]=summarize(consumed_calls.values(),len(rows))
    preprocessing_calls=dict(consumed_calls)
    if usage_ledger:
        for line in Path(usage_ledger).read_text(encoding="utf-8").splitlines():
            record=json.loads(line)
            preprocessing_calls[record["call_id"]]=record
        manifest["usage_ledger_sha256"]=hashlib.sha256(Path(usage_ledger).read_bytes()).hexdigest()
    manifest["usage"] = summarize(preprocessing_calls.values(), len(rows))
    (run_dir / "preprocessing_model_calls.json").write_text(dump(list(preprocessing_calls.values())), encoding="utf-8")
    for field in ("model_calls", "input_tokens", "output_tokens", "estimated_cost_usd"):
        manifest[field] = manifest["usage"][field]
    manifest["inspections_sha256"] = hashlib.sha256(Path(inspections).read_bytes()).hexdigest() if inspections else None
    (run_dir / "consumed_model_calls.json").write_text(dump(list(consumed_calls.values())), encoding="utf-8")
    (run_dir / "manifest.json").write_text(dump(manifest), encoding="utf-8")
    (run_dir / "inspection_requests.json").write_text(dump(needs), encoding="utf-8")
    (run_dir / "paired_cases.json").write_text(dump([v for v in pairs.values() if len(v) > 1]), encoding="utf-8")
    (run_dir / "review.json").write_text(json.dumps(states, indent=2), encoding="utf-8")
    return manifest

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", default=str(Path(__file__).resolve().parents[1] / "dataset"))
    p.add_argument("--output", default="output.csv")
    p.add_argument("--run-dir", default="code/run")
    p.add_argument("--requests", default="marketing_requests.csv")
    p.add_argument("--inspections")
    p.add_argument("--usage-ledger",help="Include all preprocessing attempts, including failures and pilot overhead")
    args = p.parse_args()
    manifest = run(args.dataset, args.output, args.run_dir, args.requests, args.inspections, args.usage_ledger)
    print(json.dumps({k: manifest[k] for k in ("run_id", "request_count", "review_cases", "output_sha256")}))
