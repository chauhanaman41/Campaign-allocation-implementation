"""Reconstruct experiment arms before pooling and limit attribution to the design."""
from collections import defaultdict
import re
from contracts import number, shown


def pool_allowed(rows):
    text = " ".join(r["assignment_method"] for r in rows)
    negative = r"repeat shoppers|no cross-list|unlinked roster|cannot.*(?:pool|join|clear)|overlap"
    positive = r"disjoint|mutually exclusive|one eligible assignment per subject|passed deduplication|randomized share.*assigned treatment has multiple deliveries"
    return not re.search(negative, text, re.I) and bool(re.search(positive, text, re.I))


def analyze(evidence, metrics):
    tests = defaultdict(lambda: defaultdict(list))
    ads = {a["ad_id"]: a for a in evidence["ads"]}
    scopes = {s["scope_id"]: s for s in evidence["case_scopes"] + evidence["reference_scopes"]}
    request = evidence["request"]
    for row in evidence["ab_tests"]:
        tests[row["comparison_id"]][row["arm_id"]].append(row)
    result = []
    for cid, arms in sorted(tests.items()):
        descriptions, changes, fixed, audit = [], [], [], []
        arm_metrics, treatments = {}, []
        all_rows = [r for rows in arms.values() for r in rows]
        can_pool = pool_allowed(all_rows)
        for arm, rows in sorted(arms.items()):
            actual = []
            members = []
            for row in rows:
                m = metrics[row["delivery_id"]]
                d = m["delivery"]; ad = ads[d["ad_id"]]; scope = scopes[d["scope_id"]]
                windows = sorted((s["segment_start_ms"], s["segment_end_ms"]) for s in evidence["video_segment_metrics"] if s["delivery_id"] == d["delivery_id"])
                treatments.append({"arm_id": arm, "ad_id": ad["ad_id"], "ad_copy": ad["ad_copy"],
                                   "cta": ad["cta"], "media": ad["media_path"].splitlines(),
                                   "served_intervals_ms": windows, "scope": scope,
                                   "delivery_date": d["delivery_date"]})
                actual.append({"delivery_id": row["delivery_id"], "spend_usd": d["spend_usd"],
                               "qualifying_outcomes": m["q"], "cost_per_outcome": shown(m["cost"]),
                               "secondary_numerator": m["n"], "secondary_denominator": m["d"],
                               "secondary_rate": shown(m["rate"]), "meets_limit": m["ok"]})
                members.append(m)
                changes.append(row["changed_element"]); fixed.append(row["held_fixed"]); audit.append(row["assignment_method"])
            description = {"arm_id": arm, "deliveries": actual}
            if len(members) == 1 or can_pool:
                q = sum(m["q"] for m in members) if all(m["q"] is not None for m in members) else None
                n = sum(m["n"] for m in members) if all(m["n"] is not None for m in members) else None
                den = sum(m["d"] for m in members) if all(m["d"] is not None for m in members) else None
                spend = sum(number(m["delivery"]["spend_usd"]) for m in members)
                rate = number(n)*100/den if n is not None and den else None
                passed = None if rate is None else (rate <= number(request["secondary_limit_pct"]) if request["secondary_operator"] == "<=" else rate >= number(request["secondary_limit_pct"]))
                aggregated = {"spend_usd": shown(spend), "qualifying_outcomes": q,
                              "cost_per_outcome": shown(spend/q) if q else None,
                              "secondary_numerator": n, "secondary_denominator": den,
                              "secondary_rate": shown(rate), "meets_limit": passed}
                description["pooled_result"] = aggregated
                arm_metrics[arm] = aggregated
            else:
                description["pooling_status"] = "Not pooled: overlap or assignment reconciliation unresolved."
            descriptions.append(description)
        differences = []
        for field in ("ad_copy", "cta", "media", "served_intervals_ms", "delivery_date"):
            values = [repr(t[field]) for t in treatments]
            if len(set(values)) > 1:
                differences.append(field)
        for field in ("region", "audience", "platform", "channel", "device", "os", "language", "age_band"):
            if len({t["scope"][field] for t in treatments}) > 1:
                differences.append("scope." + field)
        assignments = " ".join(audit)
        random = bool(re.search(r"\brandom(?:ized|ization|ly)?\b", assignments, re.I)) and not re.search(
            r"non[- ]?random|not random|without random|repeat shoppers|no cross-list|self.selected",assignments,re.I)
        if len(arms)!=2 or not random or not can_pool and any(len(v)>1 for v in arms.values()):
            attribution = "descriptive"
            boundary = "Assignment does not establish an isolated causal effect; retain delivery-level comparisons where cohorts may overlap."
        elif differences == ["ad_copy"]:
            attribution = "copy_only"
            boundary = "Recorded design supports the copy change in this audience; no claim of statistical significance or transport to a different audience."
            if "language from" in " ".join(changes).lower():
                attribution = "language_only"
                boundary = "The randomized comparison isolates copy language in the recorded audience language setting. It does not establish the same effect in other language audiences."
        else:
            attribution = "complete_creative"
            boundary = "Compare the complete delivered treatments. Do not credit one element when copy, CTA, media or delivery settings also change."
        findings = []
        for arm in sorted(arms):
            m = arm_metrics.get(arm)
            if not m:
                findings.append(arm + ": pooling withheld because cross-delivery uniqueness is unresolved.")
                continue
            if m["qualifying_outcomes"] is None or m["secondary_rate"] is None:
                findings.append(f"{arm} has an unresolved outcome or secondary audit. Await settlement before using it.")
                continue
            findings.append(f"{arm}: USD {m['spend_usd']} spend, {m['qualifying_outcomes']} qualifying outcomes, "
                            f"USD {m['cost_per_outcome']} per outcome; {m['secondary_numerator']}/{m['secondary_denominator']} "
                            f"on {request['secondary_metric']} ({m['secondary_rate']}%), limit pass={m['meets_limit']}.")
        findings.append(boundary)
        if "cta" in differences:
            findings.append("The CTA differs between treatments: " + " versus ".join(sorted({t["cta"] or "[no CTA]" for t in treatments})) + ".")
        result.append({"status": "analyzed", "comparison_id": cid, "arms": sorted(arms),
                       "varied": list(dict.fromkeys(changes)), "held_fixed": list(dict.fromkeys(fixed)),
                       "finding": " ".join(findings), "arm_results": descriptions,
                       "assignment_audit": list(dict.fromkeys(audit)), "observed_differences": differences,
                       "attribution_scope": attribution, "delivered_treatments": treatments})
    return result
