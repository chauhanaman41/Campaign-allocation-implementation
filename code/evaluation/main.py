"""Independent release reader and numeric/provenance evaluator."""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
import hashlib
import json
from math import ceil
import re
import sqlite3
import sys
from fractions import Fraction
from importlib.util import spec_from_file_location,module_from_spec
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from usage import report
from inspection_validation import validate as validate_inspection
_spec=spec_from_file_location("independent_optimality",Path(__file__).with_name("optimality.py"))
_optimality=module_from_spec(_spec);_spec.loader.exec_module(_optimality)

HEADER="case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale".split(",")
D=lambda v:Decimal(str(v))


def _independent_creative_material(request, ad, scope, limit, segments):
    return {
        "inspection_contract_version": 2,
        "question": request["question"],
        "as_of": request["as_of"],
        "ad": ad,
        "scope": scope,
        "limit": limit,
        "served_segments": sorted(segments, key=lambda s: (s["delivery_id"], s["segment_start_ms"], s["segment_report_id"])),
    }


def _verify_creative_evidence(request, ad, scope, limit, segments, trace, dataset):
    """Independently verify creative inspection provenance and validation without trusting planner flags."""
    matches = [
        ev for ev in trace.get("inspection_evidence", [])
        if ev.get("key") == f"{request['case_id']}/{scope['scope_id']}/{ad['ad_id']}"
    ]
    if not matches:
        return None, "Missing creative inspection evidence"
    ev = matches[0]
    material = _independent_creative_material(request, ad, scope, limit, segments)
    expected_digest = hashlib.sha256(json.dumps(material, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    if ev.get("context_sha256") != expected_digest:
        return False, "Creative inspection context digest mismatch"
    root = dataset.resolve()
    for asset in (ad.get("media_path") or "").splitlines():
        path = (root / asset).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            return False, "Missing creative media asset"
        if ev.get("asset_hashes", {}).get(asset) != hashlib.sha256(path.read_bytes()).hexdigest():
            return False, "Creative inspection asset hash mismatch"
    checked = validate_inspection(ev)
    if checked.get("uncertain"):
        return False, "Uncertain or validation-rejected creative inspection"
    return bool(checked.get("approved")), None


def _independent_pair_summary(requests_dict, records_by_cid, query):
    groups = defaultdict(list)
    for cid, req in requests_dict.items():
        sig = tuple((k, v) for k, v in req.items() if k != "case_id")
        groups[sig].append(cid)
    pairs = []
    for cids in groups.values():
        if len(cids) < 2:
            continue
        cids = sorted(cids)
        rows = [records_by_cid[c] for c in cids if c in records_by_cid]
        if len(rows) < 2:
            continue
        allocs = [
            sorted((a["scope"]["scope_id"], a["ad_variant_id"], str(a["allocation_usd"])) for a in r["allocations_json"])
            for r in rows
        ]
        differ = len({tuple(a) for a in allocs}) > 1
        pairs.append({"case_ids": cids, "allocations_differ": differ})
    return pairs


def evaluate(dataset,output,run_dir,destination):
    dataset,output,run_dir,destination=map(Path,(dataset,output,run_dir,destination))
    destination.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((run_dir/"manifest.json").read_text(encoding="utf-8"))
    con=sqlite3.connect(":memory:",uri=True)
    con.row_factory=sqlite3.Row
    for path in dataset.glob("*.sqlite"):
        con.execute("ATTACH DATABASE ? AS "+path.stem+"_db",(path.resolve().as_uri()+"?mode=ro",))
    def query(sql,*params):
        return [dict(r) for r in con.execute(sql,params)]
    with (dataset/manifest["requests"]).open(encoding="utf-8-sig",newline="") as f:
        requests={r["case_id"]:r for r in csv.DictReader(f)}
    with output.open(encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f)
        header=reader.fieldnames
        records=list(reader)
    common=[]
    for name,digest in manifest["inputs"].items():
        path=(dataset/name).resolve()
        if not path.is_relative_to(dataset.resolve()) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            common.append("Input provenance mismatch: "+name)
    if header!=HEADER:common.append("Wrong header")
    if len(records)!=len(requests) or {r["case_id"] for r in records}!=set(requests):
        common.append("Case coverage mismatch")
    if hashlib.sha256(output.read_bytes()).hexdigest()!=manifest["output_sha256"]:
        common.append("Output digest differs from recorded run")
    verdicts=[]
    seen=set()
    records_by_cid={}
    for row in records:
        cid=row["case_id"]
        if cid not in requests:continue
        if cid in seen:continue
        seen.add(cid)
        request=requests[cid];cutoff=request["as_of"]
        errors=list(common);review=[]
        for field in HEADER:
            if field.endswith("_json"):
                try:
                    row[field]=json.loads(row[field],parse_constant=lambda s: (_ for _ in ()).throw(ValueError("Nonfinite number")))
                    if not isinstance(row[field],list) or not all(isinstance(x,dict) for x in row[field]):
                        raise ValueError()
                except (ValueError,TypeError):
                    errors.append("Invalid JSON array "+field);row[field]=[]
        records_by_cid[cid]=row
        trace_path=run_dir/manifest.get("trace_directory","traces")/(cid+".json")
        trace=json.loads(trace_path.read_text(encoding="utf-8")) if trace_path.exists() else {}
        if trace.get("run_id")!=manifest["run_id"]:errors.append("Missing or foreign trace")
        try:
            for allocation in row["allocations_json"]:
                if not D(allocation["allocation_usd"]).is_finite():raise ValueError()
                if not isinstance(allocation["scope"]["scope_id"],str) or not isinstance(allocation["ad_variant_id"],str):raise ValueError()
            for metric in row["decision_metrics_json"]:
                for name in ("primary","secondary"):
                    for key in ("name","value","unit","status"):metric[name][key]
                metric["secondary"]["meets_limit"]
                metric["scope"]["scope_id"];metric["ad_variant_id"];metric["qualifying_outcomes"]
                if not D(metric["spend_usd"]).is_finite():raise ValueError()
            if not D(row["unallocated_budget_usd"]).is_finite():raise ValueError()
            for reference in row["evidence_refs_json"]:
                if not isinstance(reference["source_id"],str):raise ValueError()
        except (KeyError,TypeError,ValueError,ArithmeticError):
            verdicts.append({"case_id":cid,"verdict":"FAIL","errors":errors+["Malformed output structure or numeric value"],"review":[],"trace":str(trace_path)})
            continue
        total=D(0);scope_spend=defaultdict(Decimal);ad_spend=defaultdict(Decimal)
        for allocation in row["allocations_json"]:
            amount=D(allocation["allocation_usd"])
            sid=allocation["scope"]["scope_id"];aid=allocation["ad_variant_id"]
            total+=amount;scope_spend[sid]+=amount;ad_spend[(sid,aid)]+=amount
            scopes=query("select * from case_scopes where case_id=? and scope_id=?",cid,sid)
            ads=query("select * from ads where ad_id=?",aid)
            if amount<=0 or amount*100!=(amount*100).to_integral_value():errors.append("Invalid allocation amount")
            if not scopes or scopes[0]["eligible"]!=1 or not ads or ads[0]["ad_source"]!="campaign" or ads[0]["campaign_id"]!=request["campaign_id"]:
                errors.append("Ineligible allocation");continue
            if scopes[0]["max_spend_usd"] is not None and scope_spend[sid]>D(scopes[0]["max_spend_usd"]):
                errors.append("Scope cap exceeded")
            limits=query("select * from ad_limits where scope_id=? and ad_id=? and reported_on<=? and effective_on<=? order by effective_on desc,reported_on desc",sid,aid,cutoff,cutoff)
            if limits and (limits[0]["remaining_capacity"]==0 or (limits[0]["max_spend_usd"] is not None and ad_spend[(sid,aid)]>D(limits[0]["max_spend_usd"]))):
                errors.append("Ad clearance exceeded")
            duration=re.search(r"(?:maximum|at most) (\d+(?:\.\d+)?)[ -]second(?: video)? slot",limits[0]["reason"] if limits else "",re.I)
            if duration:
                segments=query("select v.* from video_segment_metrics v join delivery_report d on v.delivery_id=d.delivery_id where d.scope_id=? and d.ad_id=? and d.delivery_date<=? and v.reported_on<=? order by v.delivery_id,v.segment_start_ms",sid,aid,cutoff,cutoff)
                by_delivery=defaultdict(list)
                for s in segments:
                    ranges=by_delivery[s["delivery_id"]]
                    if ranges and s["segment_start_ms"]<=ranges[-1][1]:ranges[-1]=(ranges[-1][0],max(ranges[-1][1],s["segment_end_ms"]))
                    else:ranges.append((s["segment_start_ms"],s["segment_end_ms"]))
                if any(sum(b-a for a,b in ranges)>D(duration[1])*1000 for ranges in by_delivery.values()):
                    errors.append("Funded served video exceeds signed slot duration")
        metric_keys=[(m["scope"]["scope_id"],m["ad_variant_id"]) for m in row["decision_metrics_json"]]
        if len(set(metric_keys))!=len(metric_keys):errors.append("Duplicate decision metric placement")
        if not set(ad_spend)<=set(metric_keys):errors.append("Funded placement has no decision metric")
        expected_pairs={(r["scope_id"],r["ad_id"]) for r in query("select distinct d.scope_id,d.ad_id from delivery_report d join case_scopes s on d.scope_id=s.scope_id join ads a on d.ad_id=a.ad_id where s.case_id=? and d.delivery_date<=? and a.campaign_id=?",cid,cutoff,request["campaign_id"])}
        if set(metric_keys)!=expected_pairs:errors.append("Decision metrics omit or add a candidate placement")
        if total+D(row["unallocated_budget_usd"])!=D(request["budget_usd"]):errors.append("Budget does not reconcile")
        if D(row["unallocated_budget_usd"])<0:errors.append("Negative balance")
        tables={"outcome-report_":("outcome_reports","report_id"),"secondary-report_":("secondary_reports","report_id"),
            "ad-limit_":("ad_limits","limit_id"),"delivery_":("delivery_report","delivery_id"),
            "scope_":("case_scopes","scope_id"),"ad_":("ads","ad_id"),
            "ab-test_":("ab_tests","comparison_id"),"video-segment_":("video_segment_metrics","segment_report_id")}
        cited={x["source_id"] for x in row["evidence_refs_json"]}
        for sid in cited:
            if sid==cid:continue
            pair=next((v for k,v in tables.items() if sid.startswith(k)),None)
            if not pair:errors.append("Unknown citation "+sid);continue
            facts=query("select * from "+pair[0]+" where "+pair[1]+"=?",sid)
            if not facts:errors.append("Missing citation "+sid)
            if any(x.get("reported_on","")>cutoff for x in facts):errors.append("Future citation "+sid)
        for rec in row["creative_recommendations_json"]:
            src_id = rec.get("source_id")
            if src_id and src_id not in cited:
                errors.append("Creative recommendation cites uncited source "+str(src_id))
        require_zero_live = bool(
            request.get("secondary_metric") != "live_mode_misrouting_rate"
            and re.search(r"Require zero live-mode misroutes in the separate live-mode routing review", request["question"], re.I)
        )
        reconstructed=[];optimization_obstacles=[];fixed_choices=[];counts_by_ad={}
        for metric in row["decision_metrics_json"]:
            sid=metric["scope"]["scope_id"];aid=metric["ad_variant_id"]
            funded=ad_spend.get((sid,aid),D(0))>0
            valid_scope=query("select scope_id from case_scopes where case_id=? and scope_id=?",cid,sid)
            if not valid_scope:errors.append("Decision metric outside case scope")
            ds=query("select * from delivery_report where scope_id=? and ad_id=? and delivery_date<=?",sid,aid,cutoff)
            counts=[];nums=[];dens=[];selected=[];live_nums=[];live_dens=[];live_selected=[]
            for delivery in ds:
                outcomes=query("select * from outcome_reports where delivery_id=? and event=? and stage='outcome' and reported_on<=? order by reported_on desc",delivery["delivery_id"],request["success_event"],cutoff)
                outcomes=[x for x in outcomes if not re.search("operational dashboard|dashboard placeholder|rolling 14-day",x["measurement_definition"] or "",re.I)]
                audits=query("select * from secondary_reports where delivery_id=? and metric=? and reported_on<=? order by reported_on desc",delivery["delivery_id"],request["secondary_metric"],cutoff)
                for source,target,field in [(outcomes,counts,"count"),(audits,nums,"numerator")]:
                    current=source[0] if source else None
                    target.append(current[field] if current and (not current["settles_on"] or current["settles_on"]<=cutoff) else None)
                    if current:selected.append(current["report_id"])
                dens.append(audits[0]["denominator"] if audits else None)
                if require_zero_live:
                    la=query("select * from secondary_reports where delivery_id=? and metric='live_mode_misrouting_rate' and reported_on<=? order by reported_on desc",delivery["delivery_id"],cutoff)
                    cur_la=la[0] if la else None
                    live_nums.append(cur_la["numerator"] if cur_la and (not cur_la["settles_on"] or cur_la["settles_on"]<=cutoff) else None)
                    live_dens.append(cur_la["denominator"] if cur_la else None)
                    if cur_la:live_selected.append(cur_la["report_id"])
            count=sum(counts) if counts and all(x is not None for x in counts) else None
            counts_by_ad[aid]=count
            spend=sum(D(d["spend_usd"]) for d in ds)
            if count!=metric["qualifying_outcomes"]:errors.append("Wrong qualified count "+aid+"/"+sid)
            if request["objective"]=="max_confirmed_outcomes" and metric["primary"]["value"]!=count:
                errors.append("Wrong primary outcome count")
            if funded and (count is None or count<=0):errors.append("Funded placement lacks settled positive qualifying outcomes")
            if abs(spend-D(metric["spend_usd"]))>D("0.000001"):errors.append("Wrong historical spend "+aid+"/"+sid)
            if not set(selected)<=cited:errors.append("Decisive report not cited "+aid+"/"+sid)
            if require_zero_live:
                if not set(live_selected)<=cited:errors.append("Separate live-mode report not cited "+aid+"/"+sid)
                live_ok=(live_nums and all(x is not None for x in live_nums+live_dens) and sum(live_dens)>0 and sum(live_nums)==0)
                if funded and not live_ok:errors.append("Funded placement fails separate live-mode zero-misroute check")
            if request["objective"]=="cost_per_outcome" and count:
                value=metric["primary"]["value"]
                if value is None or abs(spend/D(count)-D(value))>D("0.000001"):
                    errors.append("Wrong cost per outcome "+aid+"/"+sid)
            rate=D(sum(nums))*100/D(sum(dens)) if nums and all(x is not None for x in nums+dens) and sum(dens)>0 else None
            secondary=metric["secondary"];value=secondary["value"]
            if rate is not None and (value is None or abs(rate-D(value))>D("0.000001")):errors.append("Wrong secondary rate "+aid+"/"+sid)
            if rate is None and value is not None:errors.append("Pending audit reported numeric")
            if rate is not None:
                passed=rate<=D(request["secondary_limit_pct"]) if request["secondary_operator"]=="<=" else rate>=D(request["secondary_limit_pct"])
                if passed!=secondary["meets_limit"]:errors.append("Secondary flag contradicts counts")
                if funded and not passed and "fixed booking options" not in request["question"]:
                    errors.append("Funded placement fails secondary limit")
            elif funded:
                bound=re.search(r"records (\d+) misroutes",request["question"])
                bounded=("fixed 100-checkout cohort" in request["question"] and bound and
                         sum(dens)==100 and D(bound[1])+2<=D(request["secondary_limit_pct"]))
                if not bounded:errors.append("Funded placement has unresolved secondary audit")
            if secondary["name"]!=request["secondary_metric"] or secondary["operator"]!=request["secondary_operator"] or D(secondary["limit"])!=D(request["secondary_limit_pct"]):
                errors.append("Secondary definition differs from request")
            if metric["primary"]["name"]!=request["objective"]:errors.append("Primary objective differs from request")
            if len(ds)!=1:optimization_obstacles.append("Multiple delivery cohort needs semantic reconciliation")
            scope=query("select * from case_scopes where case_id=? and scope_id=?",cid,sid)
            ad=query("select * from ads where ad_id=?",aid)
            limits=query("select * from ad_limits where scope_id=? and ad_id=? and reported_on<=? and effective_on<=? order by effective_on desc,reported_on desc",sid,aid,cutoff,cutoff)
            creative_ok=True
            if scope and ad and scope[0]["eligible"]==1 and ad[0]["ad_source"]=="campaign":
                lim_text=(limits[0]["reason"] if limits else "")
                needs_cre=bool(re.search(r"artwork|caption|render|footage|placement.*(?:requires|needs|sign-off)|must show|must.*visible|visible in the cut|safely show|outside (?:the placement|this booking)|silent graphic cut|live performer|animated-only|live postal booth|in the first seconds|inventory.*(?:card|product)|hand.?off",lim_text,re.I)
                               or re.search(r"placement approval requires|check the actual|what can go live|look at the framing|production.*locked|top 76%|signed production note|live production sign-off|actual footage|without sound|which image can we put|in the first seconds",request["question"],re.I))
                if needs_cre:
                    segs=query("select v.* from video_segment_metrics v join delivery_report d on v.delivery_id=d.delivery_id where d.scope_id=? and d.ad_id=? and d.delivery_date<=? and v.reported_on<=?",sid,aid,cutoff,cutoff)
                    verified,cre_err=_verify_creative_evidence(request,ad[0],scope[0],limits[0] if limits else None,segs,trace,dataset)
                    if cre_err:
                        if funded:errors.append(cre_err+" for funded placement "+aid+"/"+sid)
                        creative_ok=False
                    else:
                        creative_ok=verified
                        if funded and not creative_ok:
                            errors.append("Funded placement fails independent creative validation "+aid+"/"+sid)
            contribution=None
            if request["objective"]=="net_value":
                signed=re.search(r"Contribution is \$(\d+(?:\.\d+)?)",limits[0]["reason"] if limits else "",re.I)
                named=re.search(r"\$(\d+(?:\.\d+)?) per qualifying (?:unit|order) for "+re.escape(aid)+r"\b",request["question"])
                raw=signed[1] if signed else named[1] if named else request.get("outcome_value_usd")
                if raw:
                    contribution=D(raw)
                    if "already reflect" not in request["question"] and request.get("incentive_cost_usd"):
                        contribution-=D(request["incentive_cost_usd"])
                expected_value=D(count)*contribution-spend if count is not None and contribution is not None else None
                actual_value=metric["primary"]["value"]
                if expected_value is None and actual_value is not None or expected_value is not None and (actual_value is None or abs(D(actual_value)-expected_value)>D("0.000001")):
                    errors.append("Wrong net contribution "+aid+"/"+sid)
            minimum=re.search(r"Require at least (\d+) confirmed",request["question"])
            live_clear=(not require_zero_live) or (live_nums and all(x is not None for x in live_nums+live_dens) and sum(live_dens)>0 and sum(live_nums)==0)
            if scope and ad and scope[0]["eligible"]==1 and ad[0]["ad_source"]=="campaign" and creative_ok and live_clear and count and count>0 and spend>0 and rate is not None and (rate<=D(request["secondary_limit_pct"]) if request["secondary_operator"]=="<=" else rate>=D(request["secondary_limit_pct"])):
                if minimum and count<int(minimum[1]):continue
                cap=min(D(request["budget_usd"]),D(scope[0]["max_spend_usd"]) if scope[0]["max_spend_usd"] is not None else D(request["budget_usd"]))
                if limits:
                    if limits[0]["max_spend_usd"] is not None:cap=min(cap,D(limits[0]["max_spend_usd"]))
                    if limits[0]["remaining_capacity"]==0:cap=D(0)
                if cap>0:
                    coefficient=Fraction(count)/Fraction(spend)
                    if request["objective"]=="net_value":
                        if contribution is None:continue
                        coefficient=coefficient*Fraction(contribution)-1
                        if coefficient<=0:continue
                    reconstructed.append({"ad_id":aid,"scope_id":sid,"cap_cents":int(cap*100),
                        "scope_cap_cents":int((D(scope[0]["max_spend_usd"]) if scope[0]["max_spend_usd"] is not None else D(request["budget_usd"]))*100),
                        "yield_per_dollar":coefficient})
                    price=D(limits[0]["max_spend_usd"]) if limits and limits[0]["max_spend_usd"] is not None else D(request["budget_usd"])
                    if re.search(r"No partial blocks|full-budget alternatives",request["question"],re.I):
                        projected=int(price*D(count)//spend)
                        score=D(projected)*contribution-price if request["objective"]=="net_value" else D(projected)
                        if price<=cap and score>0:fixed_choices.append((score,-price,sid,aid))
                        if funded and ad_spend[(sid,aid)]!=price:errors.append("Partial or wrong-price indivisible booking")
                        forecast=metric.get("booking_forecast")
                        if not forecast or forecast.get("qualifying_outcomes")!=projected or D(forecast.get("reservation_usd",-1))!=price:
                            errors.append("Missing or wrong signed booking forecast")
        group=re.search(r"shared cap covers (.*?) together",request["question"],re.I)
        if group:
            ids=set(re.findall(r"ad_\d+",group[1]))
            caps=sorted((day,D(value)) for day,value in re.findall(r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:was|is) \$(\d+(?:\.\d+)?)",request["question"],re.I) if day<=cutoff)
            if caps and sum(D(x["allocation_usd"]) for x in row["allocations_json"] if x["ad_variant_id"] in ids)>caps[-1][1]:
                errors.append("Shared cap exceeded")
        ab_visible={r["comparison_id"] for r in query("select distinct a.comparison_id from ab_tests a join delivery_report d on a.delivery_id=d.delivery_id join case_scopes s on d.scope_id=s.scope_id where s.case_id=? and d.delivery_date<=? and a.reported_on<=?",cid,cutoff,cutoff)}
        analyzed_ids={c.get("comparison_id") for c in row["comparisons_json"] if c.get("status")=="analyzed"}
        if not ab_visible<=analyzed_ids:
            errors.append("Missing visible completed A/B comparison")
        zero_trig=re.search(r"for (ad_\d+) only if .*settled count of zero",request["question"],re.I)
        if zero_trig:
            has_proposed=any(c.get("status")=="proposed" for c in row["comparisons_json"])
            if counts_by_ad.get(zero_trig[1])==0 and not has_proposed:
                errors.append("Settled-zero test trigger fired but proposed test omitted")
            elif counts_by_ad.get(zero_trig[1])!=0 and has_proposed:
                errors.append("Proposed test emitted without settled zero trigger")
        for comparison in row["comparisons_json"]:
            if "estimated_cost_usd" in comparison:
                balance=D(row["unallocated_budget_usd"])
                if D(comparison["available_for_test_usd"])!=balance:errors.append("Wrong test balance")
                if comparison["fits_budget"]!=(D(comparison["estimated_cost_usd"])<=balance):errors.append("Wrong test affordability")
        review.extend(trace.get("review",[]))
        objective_check=None
        if not optimization_obstacles and not trace.get("inspection_requests") and not re.search(r"fixed booking options|No partial blocks|full-budget alternatives|fixed 100-checkout cohort",request["question"],re.I):
            shared=None
            if group and caps:shared={"ad_ids":ids,"cap_cents":int(caps[-1][1]*100)}
            certificate=_optimality.certify(reconstructed,int(D(request["budget_usd"])*100),request["objective"],shared)
            actual_score=(Fraction(total*100),sum(Fraction(ad_spend.get((c["scope_id"],c["ad_id"]),D(0)))*c["yield_per_dollar"] for c in reconstructed))
            if request["objective"]=="net_value":actual_score=tuple(reversed(actual_score))
            objective_check={"vertices_checked":certificate["vertices"],"optimal":actual_score==certificate["score"]}
            if not objective_check["optimal"]:errors.append("Divisible allocation is dominated by an independently enumerated feasible vertex")
        elif re.search(r"No partial blocks|full-budget alternatives",request["question"],re.I) and not trace.get("inspection_requests"):
            if len(ad_spend)>1:errors.append("More than one indivisible booking funded")
            best_score=max((s,p) for s,p,_,_ in fixed_choices) if fixed_choices else (D(0),D(0))
            selected=next(((s,p) for s,p,sid,aid in fixed_choices if (sid,aid) in ad_spend),(D(0),D(0)))
            objective_check={"fixed_choices_checked":len(fixed_choices),"optimal":selected==best_score}
            if selected!=best_score:errors.append("Indivisible booking is dominated by a feasible signed alternative")
        review.append("Independent semantic completeness and global optimality review remains required.")
        verdicts.append({"case_id":cid,"verdict":"FAIL" if errors else "REVIEW","errors":errors,"review":review,"objective_check":objective_check,"trace":str(trace_path)})
    for cid in sorted(set(requests)-seen):
        verdicts.append({"case_id":cid,"verdict":"FAIL","errors":common+["Missing output row"],"review":[],"trace":None})
    pair_summary=_independent_pair_summary(requests,records_by_cid,query)
    con.close()
    counts=Counter(v["verdict"] for v in verdicts)
    opt_checked=sum(1 for v in verdicts if v.get("objective_check"))
    opt_passed=sum(1 for v in verdicts if (v.get("objective_check") or {}).get("optimal"))
    differ_pairs=sum(1 for p in pair_summary if p["allocations_differ"])
    lines=["# Evaluation report","",f"Run {manifest['run_id']}. {len(verdicts)} cases. {dict(counts)}","",
           f"Independent numeric/provenance/optimality checks: {opt_passed}/{opt_checked} cases verified optimal; "
           f"{len(pair_summary)} repeated request pairs analyzed ({differ_pairs} differ on allocation due to differing evidence/caps/audits).","",
           "REVIEW is not a pass. Numerical and structural checks cannot certify semantic completeness.",""]
    for v in verdicts:
        lines.extend(["## "+v["case_id"]+" — "+v["verdict"],""]+["- "+s for s in v["errors"]+v["review"]]+[""])
    (destination/"evaluation.md").write_text("\n".join(lines),encoding="utf-8")
    (destination/"verdicts.json").write_text(json.dumps(verdicts,indent=2),encoding="utf-8")
    (destination/"usage_report.md").write_text(report(manifest),encoding="utf-8")
    return dict(counts)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--dataset",default="dataset")
    parser.add_argument("--output",default="output.csv")
    parser.add_argument("--run-dir",default="code/run")
    parser.add_argument("--destination",default="code/evaluation")
    args=parser.parse_args()
    print(evaluate(args.dataset,args.output,args.run_dir,args.destination))

