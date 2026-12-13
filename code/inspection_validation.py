"""Reject internally inconsistent or ungrounded machine inspection approvals."""
from collections import defaultdict
import math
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
