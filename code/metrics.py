from contracts import number, shown
from evidence import select_report

def settled(report, cutoff, field):
    return bool(report and report.get(field) is not None and
                (not report.get("settles_on") or report["settles_on"] <= cutoff))

def select_named_secondary(rows, metric_name):
    candidates = [r for r in rows if r.get("metric") == metric_name]
    if not candidates:
        return None
    latest_date = max(r["reported_on"] for r in candidates)
    latest = [r for r in candidates if r["reported_on"] == latest_date]
    if len(latest) != 1:
        raise ValueError("Ambiguous authoritative snapshot")
    return latest[0]

def compute(delivery, evidence, extra_secondary=()):
    r = evidence["request"]
    outcome = select_report([x for x in evidence["outcome_reports"] if x["delivery_id"] == delivery["delivery_id"]], r)
    sec_rows = [x for x in evidence["secondary_reports"] if x["delivery_id"] == delivery["delivery_id"]]
    secondary = select_report(sec_rows, r, True)
    q = outcome["count"] if settled(outcome, r["as_of"], "count") else None
    n = secondary["numerator"] if settled(secondary, r["as_of"], "numerator") else None
    d = secondary["denominator"] if secondary else None
    rate = number(n) * 100 / number(d) if n is not None and d else None
    ok = None if rate is None else (rate <= number(r["secondary_limit_pct"]) if r["secondary_operator"] == "<=" else rate >= number(r["secondary_limit_pct"]))
    extra = {}
    for req in extra_secondary:
        mname = req["metric"]
        rep = select_named_secondary(sec_rows, mname)
        en = rep["numerator"] if settled(rep, r["as_of"], "numerator") else None
        ed = rep["denominator"] if rep else None
        erate = number(en) * 100 / number(ed) if en is not None and ed else None
        eok = None if erate is None else (erate <= number(req["limit_pct"]) if req["operator"] == "<=" else erate >= number(req["limit_pct"]))
        extra[mname] = {"report": rep, "n": en, "d": ed, "rate": erate, "ok": eok,
                        "operator": req["operator"], "limit_pct": req["limit_pct"]}
    return {"delivery": delivery, "outcome": outcome, "secondary": secondary,
            "q": q, "n": n, "d": d, "rate": rate, "ok": ok, "extra_secondary": extra,
            "cost": number(delivery["spend_usd"]) / q if q else None}

def serialized(c, r):
    q, spend = c["q"], c["spend"]
    value = None if q is None else (spend/q if q else None)
    unit = "USD"
    if r["objective"] == "max_confirmed_outcomes":
        value, unit = q, "count"
    elif r["objective"] == "net_value":
        value = q*c["unit_value"]-spend if q is not None and c["unit_value"] is not None else None
    primary_status = "confirmed" if value is not None else ("pending" if q is None and c["outcome_ids"] else "unavailable")
    s = {"name": r["secondary_metric"], "value": shown(c["rate"]), "unit": "percent",
         "status": "confirmed" if c["rate"] is not None else ("pending" if c["secondary_ids"] else "unavailable"),
         "operator": r["secondary_operator"], "limit": float(r["secondary_limit_pct"]), "meets_limit": c["ok"]}
    if c.get("bounds"):
        s.update(c["bounds"])
    if c["n"] is not None and c["d"]:
        threshold=number(r["secondary_limit_pct"])*c["d"]/100
        if r["secondary_operator"]=="<=":
            s["additional_adverse_events_tolerated_at_fixed_denominator"]=threshold.__floor__()-c["n"]
        else:
            s["additional_successes_required_at_fixed_denominator"]=max(0,threshold.__ceil__()-c["n"])
    entry = {"ad_variant_id": c["ad_id"], "scope": {"scope_id": c["scope_id"]},
             "spend_usd": shown(spend), "qualifying_outcomes": q,
             "primary": {"name": r["objective"], "value": shown(value), "unit": unit, "status": primary_status},
             "secondary": s}
    if c.get("extra_secondary"):
        entry["additional_secondary_checks"] = c["extra_secondary"]
    return entry

