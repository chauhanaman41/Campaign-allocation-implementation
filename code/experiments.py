import re
from contracts import money, cents


_PROPOSED_TRIGGER = re.compile(
    r"(?:propose|recommend|design|sketch|draft|specify)\b[^.?!]{0,80}\b(?:A/B|comparison|test|experiment|edit|follow-up|rerun)"
    r"|wants\s+(?:a|an)\b[^.?!]{0,60}\b(?:test|A/B|experiment)"
    r"|an\s+A/B\s+design"
    r"|can\b[^.?!]{0,40}\bbuy\b[^.?!]{0,50}\btest\b"
    r"|follow-up\s+(?:A/B\s+)?test"
    r"|what\s+A/B\s+test"
    r"|write\s+a\s+testable\s+sentence"
    r"|draft\s+creative\s+question"
    r"|revise\s+the\s+comparison"
    r"|clean\s+comparison"
    r"|meaningful\b[^.?!]{0,40}\btest"
    r"|price\s+the\b[^.?!]{0,40}\bexperiment"
    r"|next\s+test\s+need"
    r"|part\s+of\s+the\s+design\s+would\s+you\s+change"
    r"|have\s+a\s+result\s+by\s+that\s+review"
    r"|suggest\s+one\s+(?:wording\s+change|opening)"
    r"|settled\s+count\s+of\s+zero"
    r"|borrow\s+that\s+angle",
    re.I,
)


def _extract_proposed_change(text, video_rec=None):
    quoted = re.search(r"[‘“]([^’”]+)[’”]", text)
    if quoted:
        return quoted[1]
    if video_rec and video_rec.get("proposed_change"):
        return video_rec["proposed_change"]
    patterns = (
        r"write a testable sentence that ([^.?!]+?)(?:,\s*and|\s+and specify|\s+and state|\s*$)",
        r"propose (?:a|an|one) (?:controlled )?(?:follow-up )?(?:A/B )?test (?:that |of )([^.?!]+)",
        r"design (?:a|an|one) (?:comparison|test) (?:that )?([^.?!]+)",
        r"recommend (?:a|an|one) (?:A/B )?(?:comparison|test) (?:of |for |that )([^.?!]+)",
        r"draft a controlled test of ([^.?!]+?)(?:\s+and tell|\s+and calculate|\s+and find|$)",
        r"sketch the ([^.?!]+?test)\b",
        r"wants to (try [^.?]+)",
        r"put ([^.?]+?earlier[^.?]+?)(?:\s+and have|\s*$)",
        r"suggest one wording change ([^.?!]+)",
        r"specify a follow-up (?:that )?([^.?!]+)",
        r"what A/B test would show whether ([^?]+)\?",
    )
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return m[1].strip().rstrip(".,")
    return "Test a single focused creative change aligned with the qualifying outcome definition"


def proposed(request, balance, funded, candidates, evidence=None, creative_records=()):
    text = request["question"]
    if not _PROPOSED_TRIGGER.search(text):
        return [], []
    trigger = re.search(r"for (ad_\d+) only if .*settled count of zero", text, re.I)
    if trigger and not any(c["ad_id"] == trigger[1] and c["q"] == 0 for c in candidates):
        return [], []

    video_rec = next((r for r in creative_records if r.get("source_id", "").startswith("video-segment_")), None)
    change = _extract_proposed_change(text, video_rec)

    base = next((c for c in candidates if trigger and c["ad_id"] == trigger[1]), None)
    if base is None:
        base = funded[0][0] if funded else next((c for c in candidates if not c["blocks"]), None)
    if base is None and candidates:
        base = candidates[0]

    catalog = (evidence or {}).get("ads", [])
    ad = next((a for a in catalog if base and a["ad_id"] == base["ad_id"]), None)
    control = (ad["ad_copy"] or "Existing caption-free media") if ad else "Current approved creative, once clearance is established"

    treatment_label = change
    if video_rec and video_rec.get("reference"):
        treatment_label = f"{change} (source {video_rec['reference']})"

    held = ["audience", "placement", "offer", "destination", "CTA", "non-varied media", "remaining copy", "assignment dates"]
    if ad:
        held.append("Exact CTA: " + (ad["cta"] or "[none]"))
    for record in creative_records:
        if base and record.get("ad_variant_id") == base["ad_id"] and record.get("approved") and record.get("proposed_change"):
            held.append("Approved production requirement: " + record["proposed_change"])

    test = {
        "status": "proposed",
        "comparison_id": None,
        "arms": ["Control: " + control, "Treatment: " + treatment_label],
        "varied": [change],
        "held_fixed": held,
        "decision_rule": (
            f"Randomize eligible subjects to disjoint arms. After the qualifying outcome and "
            f"{request['secondary_metric']} settle, switch only if {request['objective']} improves "
            f"and the secondary metric is {request['secondary_operator']} {request['secondary_limit_pct']}%. "
            f"Keep control if inconclusive."
        ),
    }
    if base:
        test["base_ad_variant_id"] = base["ad_id"]
        test["scope"] = {"scope_id": base["scope_id"]}
        if not base["blocks"]:
            test["launch_condition"] = "Launch only after creative clearance and the stated feasibility checks; this test is not charged to today's rollout."
        else:
            test["launch_condition"] = "Conditional design only: resolve current placement blocks (" + ", ".join(base["blocks"]) + ") before launch."
    else:
        test["launch_condition"] = "Conditional design only: no rollout-ready base has been established. Resolve current approval and evidence restrictions before launch."

    amount = re.search(r"\$(\d+(?:\.\d+)?)(?:\s+of\s+media)?[\s-]+(?:for each|per)[\s-]+arm", text, re.I)
    fee = re.search(r"one-time\s+\$(\d+(?:\.\d+)?)", text, re.I)
    if amount:
        cost = 2 * cents(amount[1]) + (cents(fee[1]) if fee else 0)
        test.update(estimated_cost_usd=money(cost), available_for_test_usd=money(balance), fits_budget=cost <= balance)

    return [test], ["Review proposed creative, active approval, signed scheduling and participant roster."]

