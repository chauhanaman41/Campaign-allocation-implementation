from collections import defaultdict
import re
from contracts import cents, number, money, shown
from evidence import active_limit
from metrics import compute, serialized, secondary_value, projected_account_rate
from rules import unit_value, request_features, creative_required
from allocator import solve
from comparisons import analyze, pool_allowed
from decision import commitment, audit_bound, funnel, creative_pass
from experiments import proposed
from creative import CreativeIndex
from scheduling import schedule
from benchmarks import analyze_references


def _fmt_ts(ms):
    sec = ms / 1000
    mins = int(sec // 60)
    rem = sec - mins * 60
    if abs(rem - round(rem)) < 1e-9:
        return f"{mins:02d}:{int(round(rem)):02d}"
    return f"{mins:02d}:{rem:04.1f}"


def _video_segment_recommendation(request, evidence, rows, candidates, best):
    q = request["question"]
    if not evidence["video_segment_metrics"] or not re.search(
        r"opening|timestamp|segment|shorter version|cta clicks|playbacks|bring into the opening", q, re.I
    ):
        return None
    segs_by_did = defaultdict(list)
    for s in evidence["video_segment_metrics"]:
        if s.get("playbacks_at_start"):
            segs_by_did[s["delivery_id"]].append(s)
    if not segs_by_did:
        return None

    target = next((c for c, _ in best if any(d in segs_by_did for d in c["delivery_ids"])), None)
    if target is None:
        target = next((c for c in candidates if not c["blocks"] and any(d in segs_by_did for d in c["delivery_ids"])), None)
    if target is None:
        target = next((c for c in candidates if any(d in segs_by_did for d in c["delivery_ids"])), None)
    if target is None:
        return None

    seg_pool = [s for d in target["delivery_ids"] for s in segs_by_did.get(d, ())]
    if not seg_pool:
        return None
    seg_pool.sort(key=lambda s: (s["segment_start_ms"], s["segment_end_ms"]))
    best_seg = max(seg_pool, key=lambda s: (number(s["cta_clicks"]) / number(s["playbacks_at_start"]), -s["segment_start_ms"]))
    open_seg = seg_pool[0]
    best_rate = shown(number(best_seg["cta_clicks"]) * 100 / number(best_seg["playbacks_at_start"]))
    open_rate = shown(number(open_seg["cta_clicks"]) * 100 / number(open_seg["playbacks_at_start"]))
    ts = f"{_fmt_ts(best_seg['segment_start_ms'])}–{_fmt_ts(best_seg['segment_end_ms'])}"
    return {
        "ad_variant_id": target["ad_id"],
        "element": "video opening" if "shorter" not in q.lower() else "shorter-cut key segment",
        "reference": ts,
        "proposed_change": (
            f"Lead with or preserve the {ts} segment ({best_seg['segment_start_ms']}–{best_seg['segment_end_ms']} ms), "
            f"which recorded {best_seg['cta_clicks']} CTA clicks across {best_seg['playbacks_at_start']} starts ({best_rate}%)."
        ),
        "reason": (
            f"Segment {best_seg['segment_report_id']} achieved {best_rate}% CTA clicks/start "
            f"(vs {open_rate}% on opening {open_seg['segment_report_id']}); test its qualifying outcome lift in a clean cut."
        ),
        "source_id": best_seg["segment_report_id"],
    }


def _copy_or_concept_recommendation(request, evidence, candidates, best, existing_records):
    q = request["question"]
    if not re.search(
        r"draft creative question|write a testable sentence|suggest one wording change|draft a controlled test|"
        r"sketch the .*test|what should stay if design creates a new still|follow-up that can isolate|"
        r"what A/B test would show",
        q,
        re.I,
    ):
        return None
    if any(r.get("source_id", "").startswith("video-segment_") or r.get("ad_variant_id") is None for r in existing_records):
        return None

    target = best[0][0] if best else next((c for c in candidates if not c["blocks"]), None)
    if target is None and candidates:
        target = candidates[0]
    if target is None:
        return None
    ad = next((a for a in evidence["ads"] if a["ad_id"] == target["ad_id"]), None)
    if not ad:
        return None

    copy = ad.get("ad_copy") or ""
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", copy) if s.strip()]
    quoted = re.search(r"[‘“]([^’”]+)[’”]", q)
    if "second sentence" in q.lower() or "verification" in q.lower():
        element = "second sentence of the copy"
        ref = sentences[1] if len(sentences) > 1 else copy
    elif "new still" in q.lower():
        element = "new still visual and shared caption"
        ref = copy
    elif "framing" in q.lower() or "cup" in q.lower():
        element = "visual framing"
        ref = copy
    else:
        element = "primary copy"
        ref = sentences[0] if sentences else copy

    if quoted:
        proposed_change = f"Test the change addressing: '{quoted[1]}', keeping all other copy, CTA, media, and audience fixed."
    else:
        m = re.search(
            r"(?:write a testable sentence that |suggest one wording change |draft a controlled test of |sketch the |what A/B test would show whether )([^.?!]+?)(?:,\s*and|\s+and (?:tell|find|calculate|specify)|$)",
            q,
            re.I,
        )
        proposed_change = (
            f"Revise {element} for {m[1].strip()} while preserving the CTA '{ad.get('cta') or '[none]'}' and remaining assets."
            if m
            else f"Test a focused single-element revision of {element} while holding all other creative and delivery factors fixed."
        )
    return {
        "ad_variant_id": target["ad_id"],
        "element": element,
        "reference": ref,
        "proposed_change": proposed_change,
        "source_id": target["ad_id"],
    }


def plan_case(request, tools, creative=None):
    evidence = tools.retrieve(request)
    features = request_features(request)
    ads = {a["ad_id"]: a for a in evidence["ads"]}
    scopes = {s["scope_id"]: s for s in evidence["case_scopes"]}
    extra_reqs = features["extra_secondary"]
    rows = {d["delivery_id"]: compute(d, evidence, extra_reqs) for d in evidence["delivery_report"]}
    grouped = defaultdict(list)
    for did, m in rows.items():
        d = m["delivery"]
        if d["scope_id"] in scopes:
            grouped[(d["scope_id"], d["ad_id"])].append(m)
    candidates = []
    review = []
    inspections = []
    creative_records = []
    inspection_evidence = []
    creative = creative or CreativeIndex()
    for (sid, aid), members in sorted(grouped.items()):
        scope, ad = scopes[sid], ads[aid]
        lim = active_limit([x for x in evidence["ad_limits"] if x["scope_id"] == sid and x["ad_id"] == aid], request["as_of"])
        block = []
        ineligible = scope["eligible"] != 1 or ad["ad_source"] != "campaign"
        if ineligible:
            block.append("Ineligible client placement")
        if len(members) > 1:
            assignment = [x for x in evidence["ab_tests"] if x["delivery_id"] in {m["delivery"]["delivery_id"] for m in members}]
            if not pool_allowed(assignment):
                block.append("Overlapping or unresolved cohorts")
                review.append(f"{aid}/{sid}: pooling needs assignment reconciliation")
        q = sum(m["q"] for m in members) if all(m["q"] is not None for m in members) else None
        n = sum(m["n"] for m in members) if all(m["n"] is not None for m in members) else None
        den = sum(m["d"] for m in members) if all(m["d"] is not None for m in members) else None
        rate = secondary_value(n,den)
        ok = None if rate is None else (rate <= number(request["secondary_limit_pct"]) if request["secondary_operator"] == "<=" else rate >= number(request["secondary_limit_pct"]))

        extra_checks = {}
        extra_secondary_ids = []
        for req in extra_reqs:
            mname = req["metric"]
            emembers = [m["extra_secondary"].get(mname, {}) for m in members]
            for em in emembers:
                if em.get("report"):
                    extra_secondary_ids.append(em["report"]["report_id"])
            en = sum(em["n"] for em in emembers) if emembers and all(em.get("n") is not None for em in emembers) else None
            ed = sum(em["d"] for em in emembers) if emembers and all(em.get("d") is not None for em in emembers) else None
            erate = number(en) * 100 / ed if en is not None and ed else None
            eok = None if erate is None else (erate <= number(req["limit_pct"]) if req["operator"] == "<=" else erate >= number(req["limit_pct"]))
            extra_checks[mname] = {
                "name": mname,
                "value": shown(erate),
                "numerator": en,
                "denominator": ed,
                "unit": "percent",
                "status": "confirmed" if erate is not None else ("pending" if extra_secondary_ids else "unavailable"),
                "operator": req["operator"],
                "limit": float(req["limit_pct"]),
                "meets_limit": eok,
            }
            if eok is None:
                block.append(f"{mname} unresolved")
            elif not eok:
                block.append(f"{mname} limit failed")

        spend = sum(number(m["delivery"]["spend_usd"]) for m in members)
        cap = min(cents(request["budget_usd"]), cents(scope["max_spend_usd"]) if scope["max_spend_usd"] is not None else cents(request["budget_usd"]))
        if lim:
            if lim["max_spend_usd"] is not None:
                cap = min(cap, cents(lim["max_spend_usd"]))
            if lim["remaining_capacity"] == 0:
                cap = 0
        bounds = None
        if ok is None and request["secondary_operator"]=="<=":
            bounded=audit_bound(request, den)
            if bounded:
                bounds,ok=bounded
        if spend <= 0:
            block.append("No positive spend for extrapolation")
        if q is None:
            block.append("Qualifying outcome unresolved")
        elif q < features["minimum"]:
            block.append("Minimum confirmed outcome count not met")
        elif q == 0:
            block.append("No confirmed qualifying outcomes")
        if ok is None:
            block.append("Secondary metric unresolved")
        elif not ok:
            block.append("Secondary limit failed")
        if cap <= 0:
            block.append("No current booking capacity")
        value = unit_value(request, aid, lim)
        if request["objective"] == "net_value" and value is None:
            block.append("Missing contribution terms")
        yield_ = number(q) / spend if q is not None and spend > 0 else number(0)
        if request["objective"] == "net_value" and value is not None:
            yield_ = yield_ * value - 1
            if yield_ <= 0:
                block.append("Nonpositive net contribution")
        if not ineligible and creative_required(request, lim, ads):
            dids = {m["delivery"]["delivery_id"] for m in members}
            segments = [s for s in evidence["video_segment_metrics"] if s["delivery_id"] in dids]
            inspection = creative.approval(request, ad, scope, lim, tools.root, segments)
            if inspection is None:
                block.append("Creative approval requires inspection")
                inspections.append(creative.request(request, ad, scope, lim, tools.root, segments))
                review.append(f"{aid}/{sid}: creative inspection missing")
            else:
                inspection_evidence.append(inspection)
                if inspection.get("uncertain"):
                    block.append("Creative approval unresolved")
                    review.append(f"{aid}/{sid}: uncertain visual evidence")
                elif not inspection["approved"]:
                    block.append("Creative fails signed approval")
                creative_records.append({
                    "ad_variant_id": aid,
                    "scope": {"scope_id": sid},
                    "element": "approved creative" if inspection["approved"] else "creative clearance restriction",
                    "proposed_change": inspection.get("production_instruction", ""),
                    "reference": inspection["observations"],
                    "source_id": lim["limit_id"] if lim else aid,
                    "approved": inspection["approved"],
                    "served_windows": inspection.get("served_windows", []),
                })
        candidates.append({
            "ad_id": aid,
            "scope_id": sid,
            "region": scope["region"],
            "q": q,
            "n": n,
            "d": den,
            "rate": rate,
            "ok": ok,
            "extra_secondary": extra_checks,
            "extra_secondary_ids": extra_secondary_ids,
            "spend": spend,
            "yield": yield_,
            "bounds": bounds,
            "cap": cap,
            "scope_cap": cents(scope["max_spend_usd"]) if scope["max_spend_usd"] is not None else cents(request["budget_usd"]),
            "booking_price": cents(lim["max_spend_usd"]) if lim and lim["max_spend_usd"] is not None else cents(request["budget_usd"]),
            "unit_value": value,
            "blocks": block,
            "limit_id": lim["limit_id"] if lim else None,
            "outcome_ids": [m["outcome"]["report_id"] for m in members if m["outcome"]],
            "secondary_ids": [m["secondary"]["report_id"] for m in members if m["secondary"]],
            "delivery_ids": [m["delivery"]["delivery_id"] for m in members],
        })
    features["commit"] = commitment(request["question"], candidates)
    best, alternatives = solve(candidates, request, features)
    if not features["fixed"] and not features["bundles"]:
        features["projected_account_rate_pct"]=shown(projected_account_rate(best))
    allocations = [{"ad_variant_id": c["ad_id"], "scope": {"scope_id": c["scope_id"]}, "allocation_usd": money(x)} for c, x in best]
    balance = cents(request["budget_usd"]) - sum(x for _, x in best)
    comparisons = analyze(evidence, rows)
    if comparisons:
        review.append("Completed comparison attribution requires semantic and creative review.")
    benchmarks, peer_ideas, peer_refs = analyze_references(evidence, rows)
    comparisons.extend(benchmarks)
    creative_records.extend(peer_ideas)

    seg_rec = _video_segment_recommendation(request, evidence, rows, candidates, best)
    if seg_rec:
        creative_records.append(seg_rec)
    copy_rec = _copy_or_concept_recommendation(request, evidence, candidates, best, creative_records)
    if copy_rec:
        creative_records.append(copy_rec)

    creative_notes = creative_pass(best, candidates, ads, [c for c in comparisons if c["status"]=="analyzed"], creative_records)
    tests, notes = proposed(request, balance, best, candidates, evidence, creative_records)
    comparisons.extend(tests)
    review.extend(notes)
    active_notes = []
    for c in candidates:
        if c["limit_id"]:
            active_notes.extend(x["reason"] for x in evidence["ad_limits"] if x["limit_id"] == c["limit_id"])
    slots = schedule(request, active_notes, balance)
    if tests and slots:
        tests[0].update({k: v for k, v in slots[0].items() if k != "feasible"})
        tests[0]["slot_alternatives"] = slots
        if not slots[0]["feasible"]:
            slot = slots[0]
            reasons = []
            if not slot["fits_budget"]:
                gap = slot["estimated_cost_usd"] - slot["available_for_test_usd"]
                reasons.append(f"USD {gap:.2f} funding shortfall")
            if not slot["fits_inventory"]:
                reasons.append("insufficient eligible participants")
            if not slot.get("fits_deadline", True):
                reasons.append("results unavailable by the deadline")
            tests[0]["launch_condition"] = (
                "Do not launch under the signed terms. " + slot["slot"] + " has " +
                ", ".join(reasons) + ". " + tests[0].get("launch_condition", "")
            ).strip()
    if any(x["delivery"]["scope_id"] not in scopes for x in rows.values()):
        review.append("Peer/reference benchmark and creative idea require compatibility review.")
    refs = {request["case_id"]: "Request budget, cutoff, metric and specific decision rules."}
    refs.update(peer_refs)
    for c in candidates:
        refs[c["scope_id"]] = "Placement dimensions, eligibility and scope limit."
        refs[c["ad_id"]] = "Catalog copy, CTA and attached assets."
        for did in c["delivery_ids"]:
            refs[did] = "Historical spend for this measured cohort."
        for rid in c["outcome_ids"]:
            refs[rid] = "Selected qualifying outcome snapshot."
        for rid in c["secondary_ids"]:
            refs[rid] = "Selected secondary metric audit."
        for rid in c["extra_secondary_ids"]:
            refs[rid] = "Separate required safety metric audit."
        if c["limit_id"]:
            refs[c["limit_id"]] = "Applicable clearance and signed terms."
    for comparison in evidence["ab_tests"]:
        refs[comparison["comparison_id"]] = "Recorded assignment, arms and varied elements."
    for segment in evidence["video_segment_metrics"]:
        refs[segment["segment_report_id"]] = "Served playback interval in original-media milliseconds; engagement is not a qualifying outcome."
    goal = request["objective"].replace("_"," ")
    lines = [f"Goal: {goal} for {request['success_event'].replace('_',' ')} with {request['secondary_metric']} {request['secondary_operator']} {request['secondary_limit_pct']}%."]
    for comparison in comparisons:
        if comparison.get("status") == "reference_review":
            lines.append(f"Reference {comparison['reference_delivery_id']} is descriptive only. "
                         "Rollout eligibility and projected returns use the client's own placement records.")
    if best and request["objective"]=="cost_per_outcome":
        lines.append("Use the requested rollout capacity in order of efficiency." if features["commit"] else "Minimize projected cost per qualifying outcome, using the most capacity at that cost.")
    if features["bundles"]:
        legs=alternatives[0]["projection"]
        lines.append(f"Signed forecast: {sum(l['orders'] for l in legs)} orders, {sum(l['uninstalls'] for l in legs)} uninstalls from {sum(l['installs'] for l in legs)} installs.")
    def placement(c):
        label = f"{c['ad_id']} in {c['region']}"
        if any(other["ad_id"] == c["ad_id"] and other["region"] == c["region"]
               and other["scope_id"] != c["scope_id"] for other in candidates):
            label += f" ({c['scope_id']})"
        return label

    lines += [f"Fund {placement(c)} with USD {money(x):.2f}." for c, x in best]
    for c, _ in best:
        if c["q"] and c["spend"]:
            lines.append(f"{c['ad_id']} records {c['q']} qualifying outcomes on USD {shown(c['spend'])} historical spend (USD {shown(c['spend']/c['q'])} per outcome).")
        if c["rate"] is not None:
            lines.append(f"Its {request['secondary_metric']} is {shown(c['rate'])}% against {request['secondary_operator']} {request['secondary_limit_pct']}%.")
        elif c["bounds"]:
            lines.append(f"Its audit remains pending; the permitted worst-case bound is {c['bounds']['worst_case_pct']}%.")
        for mname, em in c["extra_secondary"].items():
            lines.append(f"Separate audit {mname} is {em['value']}% ({em['numerator']}/{em['denominator']}) against {em['operator']} {em['limit']}%.")
    if best and alternatives:
        label = "net contribution in USD" if request["objective"] == "net_value" else "qualifying outcomes"
        lines.append(f"The allocation model projects {alternatives[0]['objective']} {label}; this forecast assumes the stated historical yield or signed booking forecast.")
    for c in candidates:
        if c["blocks"]:
            lines.append(f"Hold {placement(c)}: " + ", ".join(c["blocks"]) + ".")
    lines.append(f"USD {money(balance):.2f} remains unallocated after rollout.")
    if balance:
        unused = [c for c in candidates if not c["blocks"] and not any(c is b for b,_ in best)]
        if unused and best and not features["commit"] and request["objective"]=="cost_per_outcome":
            lines.append("Reconsider the remaining capacity if another eligible placement matches the funded cost per outcome.")
        elif features["fixed"] or features["bundles"]:
            lines.append("Reconsider if a new signed booking fits the balance and the same limits.")
        else:
            lines.append("Reconsider when evidence settles or current capacity or clearance changes.")
    row = {
        "case_id": request["case_id"],
        "allocations_json": allocations,
        "unallocated_budget_usd": money(balance),
        "decision_metrics_json": [serialized(c, request) for c in candidates],
        "creative_recommendations_json": creative_records,
        "comparisons_json": comparisons,
        "evidence_refs_json": [{"source_id": key, "detail": value} for key, value in refs.items()],
        "rationale": " ".join(lines),
    }
    for c,metric in zip(candidates,row["decision_metrics_json"]):
        metric["funnel"] = [funnel(rows[did], evidence, refs) for did in c["delivery_ids"]]
        if c["rate"] is not None:
            margin = number(request["secondary_limit_pct"])-c["rate"]
            metric["secondary"]["margin_pp"] = shown(margin if request["secondary_operator"]=="<=" else -margin)
        if features["bundles"]:
            metric["signed_projection"]=next((l for l in legs if (l["ad_id"],l["scope_id"])==(c["ad_id"],c["scope_id"])),None)
    row["evidence_refs_json"]=[{"source_id":key,"detail":value} for key,value in refs.items()]
    if features["fixed"]:
        for candidate, metric in zip(candidates, row["decision_metrics_json"]):
            if candidate["q"] is not None and candidate["spend"] > 0:
                projected = (number(candidate["booking_price"]) / 100 * candidate["q"] / candidate["spend"]).__floor__()
                forecast = {
                    "status": "projected",
                    "reservation_usd": money(candidate["booking_price"]),
                    "qualifying_outcomes": projected,
                    "formula": "floor(reservation_usd * historical_qualifying_outcomes / historical_spend_usd)",
                    "eligible": not candidate["blocks"] and candidate["booking_price"] <= candidate["cap"],
                }
                if request["objective"] == "net_value" and candidate["unit_value"] is not None:
                    forecast["net_value_usd"] = shown(projected * candidate["unit_value"] - number(candidate["booking_price"]) / 100)
                    forecast["net_contribution_per_outcome_usd"] = shown(candidate["unit_value"])
                    if projected:
                        forecast["break_even_net_unit_contribution_usd"] = shown(number(candidate["booking_price"]) / 100 / projected)
                        forecast["break_even_assumption"] = "Hold the projected whole outcome count and signed reservation price fixed."
                metric["booking_forecast"] = forecast
    return row, {
        "evidence": evidence,
        "candidates": candidates,
        "alternatives": alternatives,
        "creative_pass": creative_notes,
        "review": sorted(set(review)),
        "inspection_requests": inspections,
        "inspection_evidence": inspection_evidence,
        "features": features,
    }
