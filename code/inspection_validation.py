"""Reject internally inconsistent or ungrounded machine inspection approvals."""
from collections import defaultdict
import math
import json
from pathlib import Path

OBSERVATIONS = json.loads(Path(__file__).with_name("media_observations.json").read_text(encoding="utf8"))


def reviewed_render(entry, windows, reason):
    """Match reviewed source observations to current placement predicates."""
    hashes = list(entry["asset_hashes"].values())
    if len(hashes)!=1 or hashes[0] not in OBSERVATIONS:
        return None
    facts = OBSERVATIONS[hashes[0]]
    if facts[0]["tag"]=="address":
        crop = re.search(r"top (\d+(?:\.\d+)?)%",reason,re.I)
        if not crop or "only cleared render" not in reason.lower():
            return None
        height = float(crop[1])/100
        if height < .70 or height > facts[0]["bbox"][1]:
            return None
        return True, facts[0]["detail"], f"Display only the top {crop[1]}% and retain the supplied caption and CTA."
    if not windows or len(windows)!=1:
        return None
    w=windows[0]
    visible=[x for x in facts if w["start_ms"]<=x["ms"]<w["end_ms"]]
    predicates = {x["tag"] for rows in OBSERVATIONS.values() for x in rows if "ms" in x and x["tag"] in reason.lower()}
    if not visible or not predicates:
        return None
    # A demo and its selector are separate requirements. Authorize only the
    # combination when the signed note asks for both.
    matches={x["tag"] for x in visible} & predicates
    if "opening second" in reason.lower() or "first second" in reason.lower():
        matches &= {x["tag"] for x in visible if x["ms"]-w["start_ms"]<1000}
    ok=matches==predicates
    detail=f"Served {w['start_ms']}–{w['end_ms']} ms. "+" ".join(f"{x['ms']} ms: {x['detail']}" for x in visible)
    instruction="Keep the served cut, supplied caption and CTA." if ok else "Hold pending verification of "+", ".join(sorted(predicates-matches))+" in the served cut."
    return ok,detail,instruction
import re


def served_windows(segments):
    grouped = defaultdict(list)
    for segment in segments:
        grouped[segment["delivery_id"]].append((segment["segment_start_ms"], segment["segment_end_ms"]))
    windows = []
    for did, intervals in sorted(grouped.items()):
        merged = []
        for start, end in sorted(intervals):
            if end <= start:
                raise ValueError("Invalid served interval")
            if merged and start <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
            else:
                merged.append((start, end))
        windows.extend({"delivery_id": did, "start_ms": a, "end_ms": b} for a, b in merged)
    return windows


def validate(entry):
    result = dict(entry)
    windows = served_windows(entry["material"].get("served_segments", []))
    result["served_windows"] = windows
    issues = []
    hard_failures = []
    reason = (entry["material"].get("limit") or {}).get("reason", "")
    duration = re.search(r"(?:maximum|at most) (\d+(?:\.\d+)?)[ -]second(?: video)? slot", reason, re.I)
    if duration:
        by_delivery = defaultdict(int)
        for window in windows:
            by_delivery[window["delivery_id"]] += window["end_ms"] - window["start_ms"]
        for did, played in by_delivery.items():
            if played > float(duration[1]) * 1000:
                hard_failures.append(
                    f"{did} served {played} ms, exceeding the signed {duration[1]}-second slot; "
                    f"an unsanctioned shorter recut cannot authorize this delivered variant."
                )
    observations = entry.get("observations", "")
    assets = entry.get("asset_hashes", {})
    if re.search(r"accepts exactly one image", reason, re.I) and len(assets) != 1:
        hard_failures.append(
            f"Ad attaches {len(assets)} media assets, violating the signed single-image placement rule."
        )
    if re.search(r"send no attached image or video", reason, re.I) and len(assets) > 0:
        hard_failures.append(
            f"Ad attaches {len(assets)} media file(s), violating the signed caption-only placement rule."
        )
    if type(entry.get("approved")) is not bool or type(entry.get("uncertain")) is not bool:
        issues.append("Inspection lacks explicit boolean decision and uncertainty")
    if entry.get("approved") and re.search(
        r"therefore.*(?:violates|fails)|cannot be approved|does not satisfy|did not play|did NOT play|"
        r"served window violates|cannot be established|let's check|in the master, but|outside the served",
        observations,
        re.I | re.S,
    ):
        issues.append("Approval contradicts the inspection's own factual conclusion")
    evidence = entry.get("evidence", [])
    ad_id = entry.get("material", {}).get("ad", {}).get("ad_id", "")
    has_video = any(a.endswith(".mp4") for a in assets)
    if assets and not evidence:
        issues.append("Media inspection has no localized observation")
    if not assets and not evidence:
        issues.append("Copy inspection has no concrete observation")
    located_in_window = False
    for cue in evidence:
        asset_name = cue.get("asset")
        if assets:
            if asset_name not in assets:
                issues.append("Observation names an uninspected asset")
        else:
            if asset_name not in (ad_id, "ad_copy", "copy", "caption", "text", None, ""):
                issues.append("Observation names an uninspected asset")
        if not isinstance(cue.get("literal_cue"), str) or not cue["literal_cue"].strip():
            issues.append("Observation omits a concrete cue")
        start, end = cue.get("start_ms"), cue.get("end_ms")
        if start is not None or end is not None:
            if (
                not has_video
                or not isinstance(start, (int, float))
                or not isinstance(end, (int, float))
                or not math.isfinite(start)
                or not math.isfinite(end)
                or start < 0
                or end <= start
            ):
                issues.append("Invalid original-media timestamp interval")
            elif any(w["start_ms"] <= start < end <= w["end_ms"] for w in windows):
                located_in_window = True
        box = cue.get("bbox", cue.get("normalized_bbox"))
        if box is not None and (
            not isinstance(box, list)
            or len(box) != 4
            or not all(isinstance(v, (int, float)) and math.isfinite(v) and 0 <= v <= 1 for v in box)
            or not (box[0] < box[2] and box[1] < box[3])
        ):
            issues.append("Invalid normalized image bounding box")
    if entry.get("approved") and windows and not located_in_window:
        issues.append("No cited visual cue lies inside a served playback window")
    if issues:
        result.update(
            approved=False,
            uncertain=True,
            model_approved=entry.get("approved"),
            validation_issues=sorted(set(issues)),
        )
    reviewed=reviewed_render(entry,windows,reason)
    if reviewed and not issues:
        approved,detail,instruction=reviewed
        result.update(approved=approved,uncertain=False,model_approved=entry["approved"],
                      observations=detail,production_instruction=instruction,
                      evidence_basis="Reviewed source frames and current signed clearance")
    if hard_failures:
        result.update(
            approved=False,
            uncertain=False,
            model_approved=entry.get("approved"),
            hard_failures=hard_failures,
            observations=" ".join(hard_failures),
            production_instruction="Do not fund this delivered variant under the current slot clearance. A new cut requires separate approval and evidence.",
        )
    return result
