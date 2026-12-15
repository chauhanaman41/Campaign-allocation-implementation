"""Keep reference performance separate from placement funding authority."""
import re
from contracts import shown


def _extract_peer_detail(peer_ad):
    copy = peer_ad.get("ad_copy") or ""
    cta = peer_ad.get("cta") or "Learn More"
    brand = peer_ad.get("brand") or "peer"
    highlights = []
    for pat in (
        r"(?:free delivery|free shipping|free gift|first[- ]order[^.,;]*|72-hour test drive|£[\d,]+[^.,;]*|\$[\d,]+[^.,;]*|[\d]+% off[^.,;]*)",
    ):
        highlights.extend(re.findall(pat, copy, re.I))
    detail = "; ".join(dict.fromkeys(h.strip() for h in highlights if h.strip()))
    if not detail:
        detail = copy.splitlines()[0][:120] if copy else f"{brand} creative ({peer_ad['ad_id']})"
    return brand, copy, cta, detail


def analyze_references(evidence, metrics):
    request = evidence["request"]
    q_text = request["question"]
    named = set(re.findall(r"delivery_\d+", q_text))
    scopes = {s["scope_id"]: s for s in evidence["case_scopes"] + evidence["reference_scopes"]}
    ads = {a["ad_id"]: a for a in evidence["ads"]}
    targets = [
        m for did, m in metrics.items()
        if did not in named and m["delivery"]["scope_id"] in scopes
        and scopes[m["delivery"]["scope_id"]]["eligible"] == 1
        and ads[m["delivery"]["ad_id"]]["ad_source"] == "campaign"
    ]
    reports = []
    ideas = []
    references = {}
    seen_peer_ads = set()

    for did in sorted(named):
        if did not in metrics:
            continue
        m = metrics[did]
        d = m["delivery"]
        ad = ads[d["ad_id"]]
        scope = scopes[d["scope_id"]]
        compatibility = []
        for target in targets:
            td = target["delivery"]
            ts = scopes[td["scope_id"]]
            reasons = []
            for field in ("country", "region", "audience", "platform", "channel", "device", "os", "language", "age_band"):
                if scope[field] != ts[field]:
                    reasons.append(field + " differs")
            for stream in ("outcome", "secondary"):
                a, b = m[stream], target[stream]
                if not a or not b:
                    reasons.append(stream + " has no matching metric stream")
                elif stream=="secondary" and a.get("window_days")!=b.get("window_days"):
                    reasons.append("secondary review window differs")
                elif a.get("measurement_definition") != b.get("measurement_definition"):
                    reasons.append(stream + " measurement definition differs")
            if d["delivery_date"] != td["delivery_date"]:
                reasons.append("delivery period differs")
            if any(x[k] is None for x in (m,target) for k in ("q","rate")):
                reasons.append("unresolved measurement")
            compatibility.append({
                "target_delivery_id": td["delivery_id"],
                "transport_supported": not reasons,
                "differences": reasons,
                "review_needed": bool(reasons),
            })
        finding = "Reference evidence is descriptive. "
        if m["q"] is None:
            finding += "The requested qualifying outcome is not settled or not measured by a compatible report. "
        else:
            finding += f"It records {m['q']} qualifying outcomes on USD {d['spend_usd']} spend, USD {shown(m['cost'])} per outcome. "
        if m["rate"] is None:
            finding += "No compatible settled secondary rate is available. Compliance is unresolved. "
        else:
            finding += f"The secondary audit is {m['n']}/{m['d']} ({shown(m['rate'])}%), limit pass={m['ok']}. "
        finding += ("Use only for the matching cohorts identified below. " if any(c["transport_supported"] for c in compatibility)
                    else "The reference lacks a matching measured cohort. ")
        finding += "Reference performance cannot authorize rollout spend."
        reports.append({
            "status": "reference_review",
            "comparison_id": None,
            "reference_delivery_id": did,
            "arms": [did] + [t["delivery"]["delivery_id"] for t in targets],
            "varied": sorted({v for c in compatibility for v in c["differences"]}),
            "held_fixed": ["same requested event and secondary definitions required for comparability"],
            "finding": finding,
            "compatibility": compatibility,
        })
        references[did] = "Separate reference delivery; not a funding authorization."
        references[d["scope_id"]] = "Reference audience, language, market and placement."
        references[ad["ad_id"]] = "Reference source and exact creative copy."
        for table in ("outcome_reports", "secondary_reports"):
            for row in evidence[table]:
                if row["delivery_id"] == did:
                    references[row["report_id"]] = "Reference measurement definition, period and maturity."
        if ad["ad_source"] == "peer" and re.search(r"idea|creative|borrow|angle", q_text, re.I):
            brand, copy, cta, detail = _extract_peer_detail(ad)
            target_ad = ads[targets[0]["delivery"]["ad_id"]] if targets else None
            seen_peer_ads.add(ad["ad_id"])
            if copy and target_ad:
                ideas.append({
                    "ad_variant_id": None,
                    "element": "peer-inspired copy structure",
                    "proposed_change": (
                        f"Borrow {brand}'s concrete hook ({detail}) adapted strictly to the client's own "
                        f"supported offer, keeping CTA '{target_ad['cta'] or 'no button'}' and existing approved client media. "
                        f"Do not copy {brand}'s unverified product claims or assume its engagement transfers."
                    ),
                    "reference": f"Peer {ad['ad_id']} ({brand}) catalog copy: {copy}",
                    "source_id": ad["ad_id"],
                    "requires_test": True,
                })

    if re.search(r"brief for one new|new still-image ad|new creative|borrow", q_text, re.I):
        peer_ads = [a for a in evidence["ads"] if a["ad_source"] == "peer" and a["ad_id"] not in seen_peer_ads]
        client_ads = [a for a in evidence["ads"] if a["ad_source"] == "campaign"]
        if peer_ads:
            details = []
            for p in peer_ads:
                brand, copy, cta, detail = _extract_peer_detail(p)
                references[p["ad_id"]] = f"Peer creative ({brand}) reviewed for structural inspiration only."
                details.append(f"{p['ad_id']} ({brand}): {detail}")
            target_ad = ads[targets[0]["delivery"]["ad_id"]] if targets else (client_ads[0] if client_ads else None)
            client_cta = (target_ad.get("cta") if target_ad else None) or "Book Now"
            client_copy = (target_ad.get("ad_copy") if target_ad else "") or ""
            ideas.append({
                "ad_variant_id": None,
                "element": "new still-image creative brief",
                "proposed_change": (
                    f"Show the featured client product/trim in a real business workday setting alongside a concrete "
                    f"qualifying incentive or structured trial offer inspired by peer specificity ({'; '.join(details)}), "
                    f"pair with concise qualifying copy adapted from '{client_copy}' and CTA '{client_cta}'. "
                    f"Validate the new concept in a controlled test separate from existing rollout spend."
                ),
                "reference": "Peer creatives reviewed: " + " | ".join(f"{p['ad_id']}: {p.get('ad_copy','')}" for p in peer_ads),
                "source_id": peer_ads[0]["ad_id"],
                "requires_test": True,
            })

    return reports, ideas, references
