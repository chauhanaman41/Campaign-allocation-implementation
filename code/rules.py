"""Compile explicit numerical clauses. Unsupported interpretation is recorded."""
import re
from contracts import number, cents

def unit_value(request, ad, limit):
    text = request["question"]
    specific = re.search(r"\$(\d+(?:\.\d+)?) per qualifying (?:unit|order) for " + re.escape(ad) + r"\b", text)
    dated = re.search(r"contribution terms published and effective on ([\d-]+) are (.+?)(?:\.\s|$)", text, re.I)
    if dated:
        specific = None
        if dated[1] <= request["as_of"]:
            specific = re.search(r"\$(\d+(?:\.\d+)?)(?: per qualifying (?:unit|order))? for "+re.escape(ad)+r"\b",dated[2])
    signed = re.search(r"Contribution is \$(\d+(?:\.\d+)?)", (limit or {}).get("reason", ""), re.I)
    raw = signed[1] if signed else specific[1] if specific else request.get("outcome_value_usd")
    if not raw:
        return None
    value = number(raw)
    if request.get("incentive_cost_usd") and "already reflect" not in text:
        value -= number(request["incentive_cost_usd"])
    return value

def shared_cap(request):
    text = request["question"]
    group = re.search(r"shared cap covers (.*?) together", text, re.I)
    if not group:
        return None
    entries = re.findall(r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:was|is) \$(\d+(?:\.\d+)?)", text, re.I)
    visible = sorted((date, cents(value)) for date, value in entries if date <= request["as_of"])
    if not visible:
        raise ValueError("Shared cap has no effective value")
    return {"ad_ids": re.findall(r"ad_\d+", group[1]), "cents": visible[-1][1]}

def creative_required(request, limit, ads):
    text = (limit or {}).get("reason", "")
    patterns = (
        r"artwork|caption|render|footage|placement.*(?:requires|needs|sign-off)|must show|must.*visible|"
        r"visible in the cut|safely show|outside (?:the placement|this booking)|silent graphic cut|"
        r"live performer|animated-only|live postal booth|in the first seconds|"
        r"inventory.*(?:card|product)|hand.?off"
    )
    q_patterns = (
        r"placement approval requires|check the actual|what can go live|look at the framing|"
        r"production.*locked|top \d+%|signed production note|live production sign-off|"
        r"actual footage|without sound|which image can we put|in the first seconds"
    )
    return bool(re.search(patterns, text, re.I) or re.search(q_patterns, request["question"], re.I))

def extra_secondary_requirements(request):
    """Extract secondary safety requirements beyond request['secondary_metric']."""
    requirements = []
    q = request["question"]
    if (
        request.get("secondary_metric") != "live_mode_misrouting_rate"
        and re.search(r"Require zero live-mode misroutes in the separate live-mode routing review", q, re.I)
    ):
        requirements.append({"metric": "live_mode_misrouting_rate", "operator": "<=", "limit_pct": "0"})
    return requirements

def request_features(request):
    q = request["question"]
    return {
        "fixed": bool(re.search(r"No partial blocks|full-budget alternatives", q, re.I)),
        "bundles": "fixed booking options" in q,
        "minimum": int(m[1]) if (m := re.search(r"Require at least (\d+) confirmed", q)) else 0,
        "needs_semantic": bool(re.search(r"creative|A/B|\btest\b|benchmark|peer|comparison|what.*visible|inspect|language|translation", q, re.I)),
        "shared": shared_cap(request),
        "extra_secondary": extra_secondary_requirements(request),
    }
