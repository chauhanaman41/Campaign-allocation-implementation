"""Offline worked-example agreement, ablations and warm latency. Never used by the planner."""
import argparse
import csv
from collections import Counter
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import statistics
import time
from unittest.mock import patch

from contracts import read_requests
from creative import CreativeIndex
from evidence import Evidence
from planner import plan_case
import metrics


def key(item):
    return item["scope"]["scope_id"],item["ad_variant_id"]


def alloc(items):
    return sorted((key(a), Decimal(str(a["allocation_usd"]))) for a in items)


def equivalent(actual, expected):
    for field in ("status","name","unit","operator","limit","meets_limit"):
        if actual.get(field)!=expected.get(field):
            return False
    a,b=actual["value"],expected["value"]
    return a==b or (a is not None and b is not None and abs(Decimal(str(a))-Decimal(str(b)))<=Decimal("0.005"))


def baseline(evidence):
    # Simple measurable baseline: take the highest-CTR eligible ad up to the scope cap.
    scopes={s["scope_id"]:s for s in evidence["case_scopes"] if s["eligible"]}
    ads={a["ad_id"] for a in evidence["ads"] if a["ad_source"]=="campaign"}
    choices=[d for d in evidence["delivery_report"] if d["scope_id"] in scopes and d["ad_id"] in ads and d["impressions"]]
    if not choices:return []
    d=max(choices,key=lambda d:d["clicks"]/d["impressions"])
    cap=scopes[d["scope_id"]]["max_spend_usd"]
    budget=Decimal(evidence["request"]["budget_usd"])
    return [((d["scope_id"],d["ad_id"]),min(budget,Decimal(str(cap))) if cap is not None else budget)]


def benchmark(dataset,code,output):
    tools=Evidence(dataset)
    index=CreativeIndex(code/"creative_inspections.json")
    examples=read_requests(dataset/"sample_marketing_requests.csv")
    with (dataset/"sample_output.csv").open(encoding="utf-8-sig",newline="") as f:
        answers={r["case_id"]:r for r in csv.DictReader(f)}
    scores=Counter()
    for r in examples:
        a,t=plan_case(r,tools)
        expected=answers[r["case_id"]]
        target=alloc(json.loads(expected["allocations_json"]))
        scores["exact"]+=alloc(a["allocations_json"])==target
        scores["ctr"]+=baseline(t["evidence"])==target
        scores["balance"]+=Decimal(str(a["unallocated_budget_usd"]))==Decimal(expected["unallocated_budget_usd"])
        actual={key(x):x for x in a["decision_metrics_json"]}
        for m in json.loads(expected["decision_metrics_json"]):
            scores["placements"]+=1
            for name in ("primary","secondary"):
                scores[name]+=key(m) in actual and equivalent(actual[key(m)][name],m[name])
        for field in ("creative_recommendations_json","comparisons_json"):
            if json.loads(expected[field]):
                scores[field+"_needed"]+=1
                scores[field]+=bool(a[field])
    requests=read_requests(dataset/"marketing_requests.csv")
    with output.open(encoding="utf8",newline="") as f:
        emitted={x["case_id"]:json.loads(x["allocations_json"]) for x in csv.DictReader(f)}
    manifest=json.loads((code/"run/manifest.json").read_text(encoding="utf8"))
    assert hashlib.sha256(output.read_bytes()).hexdigest()==manifest["output_sha256"]
    elapsed=[];latencies=[]
    for repeat in range(3):
        start=time.perf_counter()
        for request in requests:
            before=time.perf_counter()
            a,t=plan_case(request,tools,index)
            latencies.append((time.perf_counter()-before)*1000)
            assert alloc(a["allocations_json"])==alloc(emitted[request["case_id"]])
            if not repeat:
                scores["extra_tests"]+=any(c.get("evidence_gap") for c in a["comparisons_json"])
                scores["inspections"]+=len(t["inspection_evidence"])
                scores["funnel"]+=sum(len(x["funnel"]) for x in a["decision_metrics_json"])
        elapsed.append(time.perf_counter()-start)
    def changes(creative):
        return sum(alloc(plan_case(r,tools,creative)[0]["allocations_json"])!=alloc(emitted[r["case_id"]]) for r in requests)
    no_media=changes(CreativeIndex())
    original=metrics.select_report
    def earliest(rows,r,secondary=False):
        for day in sorted({x["reported_on"] for x in rows}):
            result=original([x for x in rows if x["reported_on"]==day],r,secondary)
            if result:return result
    with patch.object(metrics,"select_report",earliest):
        no_revisions=changes(index)
    times=[]
    for _ in range(3):
        start=time.perf_counter()
        for r in requests:tools.retrieve(r)
        times.append(time.perf_counter()-start)
    n=len(examples);total=len(requests)
    q=statistics.quantiles(latencies,n=100)
    lines=["# Offline benchmark","",f"Run {manifest['run_id']}. The worked examples were available during development. They are a regression set. The scored requests have no supplied gold answers.","",
           "| Measure | Agreement |","|---|---:|",
           f"| Exact complete ad, scope and amount list | {scores['exact']}/{n} |",
           f"| Unallocated USD | {scores['balance']}/{n} |",
           f"| Primary metric | {scores['primary']}/{scores['placements']} |",
           f"| Secondary metric and limit decision | {scores['secondary']}/{scores['placements']} |",
           f"| Simple highest-CTR baseline, exact allocations | {scores['ctr']}/{n} |"]
    for field in ("creative_recommendations_json","comparisons_json"):
        lines.append(f"| Required {field} present | {scores[field]}/{scores[field+'_needed']} |")
    lines.extend(["","Metric checks match the worked placement, name, status, units, limit, operator and pass flag. Numeric tolerance is 0.005 for examples rounded to two decimals. Presence measures coverage only. It does not grade prose.","",
        f"Three warm passes over {total} requests reproduced every allocation. Median planning time was {statistics.median(elapsed):.3f} s ({total/statistics.median(elapsed):.1f} requests/s). Per-request p50, p95 and p99 were {q[49]:.3f}, {q[94]:.3f} and {q[98]:.3f} ms. Median retrieval-only time was {statistics.median(times):.4f} s. These measurements exclude initialization, live inference, output writes and evaluation.","",
        f"Withholding cached inspections changed {no_media}/{total} allocations. Using the first compatible snapshot changed {no_revisions}/{total}. These differences measure sensitivity, not correctness. The run used {scores['inspections']} inspection records, emitted {scores['funnel']} delivery funnels and proposed {scores['extra_tests']} tests for observed evidence gaps.","",
        "See evaluation.md for allocation certificates and review limitations. See usage_report.md for preprocessing costs."])
    (code/"evaluation/benchmarks.md").write_text("\n".join(lines)+"\n",encoding="utf8")
    print("\n".join(lines))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--dataset",type=Path,default=Path("dataset"))
    parser.add_argument("--output",type=Path,default=Path("output.csv"))
    args=parser.parse_args()
    benchmark(args.dataset,Path(__file__).resolve().parent,args.output)
