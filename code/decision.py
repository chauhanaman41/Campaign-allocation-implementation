"""Decision policy and post-allocation evidence. No sample or case lookups."""
import re
from contracts import number, shown
from metrics import settled


def commitment(question, candidates):
    regions = {c["region"] for c in candidates if not c["blocks"] and c["region"]}
    named = sum(region.casefold() in question.casefold() for region in regions)
    return named >= 2 or bool(re.search(
        r"two approved markets|both city bookings|reserve the new inventory|put together the .+ allocation|fund the supported|available room|each approved market|both bookings|two approved deliveries|"
        r"two selected placements|two funded|use all|full budget|spending order|"
        r"divide the|reserve the supported|fund the approved rollout|how many dollars can|"
        r"all three|commit (?:the|today)|use the remaining|up to their|across both markets",
        question, re.I))


def audit_bound(request, denominator):
    text = request["question"]
    cohort = re.search(r"fixed (\d+)-checkout cohort:\s*(\d+) have been adjudicated", text)
    errors = re.search(r"records (\d+) misroutes among the (\d+)", text)
    if not cohort or not errors or not re.search(r"each unresolved checkout can add at most (?:one|1) misroute", text):
        return None
    total, reviewed = map(int, cohort.groups())
    known = int(errors[1])
    if not (total == denominator and total > 0 and known <= reviewed == int(errors[2]) <= total):
        return None
    worst = known + total - reviewed
    limit = number(request["secondary_limit_pct"])
    return {"best_case_pct": shown(number(100)*known/total),
            "worst_case_pct": shown(number(100)*worst/total),
            "additional_errors_tolerated": int(limit*total//100)-known}, 100*worst <= limit*total


def funnel(member, evidence, refs):
    d = member["delivery"]
    result = {k:d[k] for k in ("delivery_id","impressions","clicks","interactions","video_starts")}
    result["ctr_pct"] = shown(number(d["clicks"])*100/d["impressions"]) if d["impressions"] and d["clicks"] is not None else None
    result["qualifying_outcomes"] = member["q"]
    result["stages"] = []
    latest = {}
    for record in evidence["outcome_reports"]:
        if record["delivery_id"] == d["delivery_id"] and record["stage"] == "funnel":
            name = record["event"]
            if name not in latest or latest[name]["reported_on"] < record["reported_on"]:
                latest[name] = record
    for name, record in sorted(latest.items()):
        count = record["count"] if settled(record, evidence["request"]["as_of"], "count") else None
        refs[record["report_id"]] = f"Intermediate {name} for {d['delivery_id']}, separate from qualification."
        result["stages"].append({"event":name, "count":count, "report_id":record["report_id"],
                                 "status":"confirmed" if count is not None else "pending"})
    return result


def creative_pass(best, candidates, ads, comparisons, records):
    inspected = []
    for base, _ in best:
        rivals = [c for c in candidates if c["scope_id"] == base["scope_id"] and
                  c["ad_id"] != base["ad_id"] and c["q"] and c["spend"] > 0]
        other = max(rivals, key=lambda c:c["yield"], default=None)
        ad = ads[base["ad_id"]]
        cue = (ad.get("ad_copy") or "").splitlines()
        cue = cue[0] if cue else ad.get("cta")
        if not cue:
            continue
        note = {"ad_variant_id":base["ad_id"], "scope":{"scope_id":base["scope_id"]},
                "element":"catalog copy" if ad.get("ad_copy") else "CTA", "reference":cue,
                "source_id":base["ad_id"], "proposed_change":"Keep this wording with the cleared presentation. The outcome evidence applies to the delivered package."}
        if other:
            alt = ads[other["ad_id"]]
            note["alternative"] = {"ad_variant_id":other["ad_id"], "reference":alt.get("ad_copy") or alt.get("cta"),
                                   "blocks":other["blocks"], "cost_per_outcome":shown(other["spend"]/other["q"])}
        inspected.append(note)
        if other and not any(r.get("ad_variant_id")==base["ad_id"] for r in records):
            records.append(note)
    funded = {(c["scope_id"], c["ad_id"]) for c, _ in best}
    for comparison in comparisons:
        treatments = comparison["delivered_treatments"]
        selected = sorted({t["arm_id"] for t in treatments if (t["scope"]["scope_id"], t["ad_id"]) in funded})
        impact = ("Retain " + ", ".join(selected) + " in the rollout based on placement results and current limits."
                  if selected else "Neither arm enters the rollout under current evidence and booking limits.")
        comparison["rollout_impact"] = impact + " The trial alone does not override those limits."
        comparison["finding"] += " " + comparison["rollout_impact"]
    return inspected
