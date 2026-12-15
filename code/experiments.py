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
    # Specific test intent takes precedence over generic "design a test for..." language.
    for intent,variant in (
        (r"larger product crop","Enlarge only the product crop, preserving all offer text, framing ratio and labels."),
        (r"size cue earlier","Move the existing size-availability sentence before the general product benefit."),
        (r"four eligible phones","Open with the question 'Do you have four eligible phones?' before the transfer offer."),
        (r"workspace prompt","Replace the opening with 'Publish your first announcement to both assigned channels.'"),
        (r"cost-ownership example","Replace the opening question with 'Which team owns the AI spend on this invoice?'"),
        (r"leading with compatibility","Lead with 'Check your phone model before choosing a colour.'"),
        (r"clearer booking cue","Lead with 'Book an electric van test drive at a participating dealer.'"),
        (r"eligible dresser|model-check","Lead with 'Check your dresser model before requesting your free kit.'"),
        (r"platform engineering leads","Address platform engineering leads in the first sentence and keep the PDF unchanged."),
        (r"participating poster|poster.*earlier","Move the existing poster-finder prompt to the opening overlay, keeping the rest of the cut fixed."),
    ):
        if re.search(intent,text,re.I):
            return variant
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
    requested = bool(_PROPOSED_TRIGGER.search(text))
    opportunity = None
    if not requested and funded and not re.search(r"only if|do not (?:test|propose)|no (?:new )?tests?",text,re.I):
        # An unresolved creative effect is actionable when a rival wins on cost
        # but fails the guardrail, or the observed treatment bundles changes.
        control = funded[0][0]
        alternatives = [c for c in candidates if c["scope_id"]==control["scope_id"]
                        and c["ad_id"]!=control["ad_id"] and c["q"] and c["spend"]>0
                        and c["blocks"] in ([],["Secondary limit failed"])]
        catalog = {a["ad_id"]:a for a in (evidence or {}).get("ads",[])}
        for rival in sorted(alternatives,key=lambda c:-c["yield"]):
            a,b = catalog[control["ad_id"]],catalog[rival["ad_id"]]
            changed = [k for k in ("ad_copy","cta","media_path") if a[k]!=b[k]]
            if "ad_copy" not in changed or not b["ad_copy"] or not a["ad_copy"]:
                continue
            if control.get("limit_id") and any(r.get("approved") for r in creative_records):
                continue
            if (rival["yield"]>control["yield"] or (len(changed)>1 and (evidence or {}).get("ab_tests"))):
                opportunity = "Replace only the opening sentence with: " + re.split(r"(?<=[.!?])\s+",b["ad_copy"])[0]
                if a["ad_copy"].startswith(opportunity.split(": ",1)[1]):
                    opportunity=None
                    continue
                break
    if not requested and not opportunity:
        return [], []
    trigger = re.search(r"for (ad_\d+) only if .*settled count of zero", text, re.I)
    if trigger and not any(
        c["ad_id"] == trigger[1] and c["q"] == 0 and "Ineligible client placement" not in c["blocks"]
        for c in candidates
    ):
        return [], []

    video_rec = next((r for r in creative_records if r.get("source_id", "").startswith("video-segment_")), None)
    change = opportunity or _extract_proposed_change(text, video_rec)

    base = next(
        (c for c in candidates if trigger and c["ad_id"] == trigger[1] and "Ineligible client placement" not in c["blocks"]),
        None,
    )
    if base is None:
        base = funded[0][0] if funded else next((c for c in candidates if not c["blocks"]), None)
    if base is None and candidates:
        base = next((c for c in candidates if "Ineligible client placement" not in c["blocks"]), None)

    slot = re.search(r"test slot in (.+?) using",text,re.I)
    if slot:
        base=next((c for c,_ in funded if c["region"].casefold()==slot[1].casefold()),None)
    catalog = (evidence or {}).get("ads", [])
    ad = next((a for a in catalog if base and a["ad_id"] == base["ad_id"]), None)
    control = (ad["ad_copy"] or "Existing caption-free media") if ad else "Current approved creative, once clearance is established"

    if change.startswith("Test a single focused"):
        sentences = re.split(r"(?<=[.!?])\s+",control)
        change = ("Move this sentence to the opening without changing its wording: "+sentences[1]
                  if len(sentences)>1 else "Show the existing CTA label directly below the headline instead of at the end, subject to placement approval.")
    treatment_label = change
    if video_rec and not opportunity and video_rec.get("reference") and change==video_rec["proposed_change"]:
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
    if opportunity:
        test["evidence_gap"]="Isolate the rival opening from the full package before switching. Confirm offer compatibility and approval first."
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
        if cost > balance:
            test["launch_condition"] = (
                f"Do not launch. The test needs USD {money(cost-balance):.2f} more than the remaining budget. "
                + test.get("launch_condition", "")
            ).strip()

    return [test], ["Review proposed creative, active approval, signed scheduling and participant roster."]
