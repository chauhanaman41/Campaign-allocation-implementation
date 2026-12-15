"""Read-only release tools. Filtering occurs before facts leave the tool."""
from pathlib import Path
from contextlib import closing
import sqlite3
import re
from collections import defaultdict

TABLES = ("ads", "case_scopes", "delivery_report", "outcome_reports", "secondary_reports", "ad_limits", "ab_tests", "video_segment_metrics")

class Evidence:
    def __init__(self, dataset):
        self.root = Path(dataset).resolve()
        self.tables = {}
        for table in TABLES:
            with closing(sqlite3.connect((self.root / (table + ".sqlite")).as_uri() + "?mode=ro", uri=True)) as con:
                con.row_factory = sqlite3.Row
                self.tables[table] = [dict(r) for r in con.execute('SELECT * FROM "' + table + '"')]
        self.index = {}
        for table in TABLES:
            field = {"ads":"campaign_id","case_scopes":"case_id","delivery_report":"scope_id","ad_limits":"scope_id"}.get(table,"delivery_id")
            groups = defaultdict(list)
            for row in self.tables[table]:
                groups[row[field]].append(row)
            self.index[table] = groups
        self.delivery = {d["delivery_id"]:d for d in self.tables["delivery_report"]}
        self.ads = {r["ad_id"]: r for r in self.tables["ads"]}
        self.scopes = {r["scope_id"]: r for r in self.tables["case_scopes"]}
        self.briefs = {}
        for path in (self.root / "campaign_briefs").glob("*.md"):
            text = path.read_text(encoding="utf-8")
            match = re.search(r"campaign_\d+", text)
            if match:
                self.briefs[match[0]] = {"path": str(path.relative_to(self.root)), "text": text}

    def retrieve(self, request):
        cutoff = request["as_of"]
        scopes = list(self.index["case_scopes"].get(request["case_id"], ()))
        ids = {s["scope_id"] for s in scopes}
        named = set(re.findall(r"delivery_\d+", request["question"]))
        local = {d["delivery_id"] for sid in ids for d in self.index["delivery_report"].get(sid, ())}
        deliveries = [d for d in (self.delivery[k] for k in sorted((local | named) & self.delivery.keys())) if
                      (d["scope_id"] in ids or d["delivery_id"] in named)
                      and d["delivery_date"] <= cutoff
                      and self.ads[d["ad_id"]]["campaign_id"] == request["campaign_id"]]
        dids = {d["delivery_id"] for d in deliveries}
        ads = {d["ad_id"] for d in deliveries}
        peer_ads = [a for a in self.index["ads"][request["campaign_id"]] if a["ad_source"] == "peer"]
        ads.update(a["ad_id"] for a in peer_ads)
        evidence = {"request": request, "brief": self.briefs[request["campaign_id"]],
                    "case_scopes": scopes, "delivery_report": deliveries,
                    "reference_scopes": [self.scopes[d["scope_id"]] for d in deliveries if d["scope_id"] not in ids],
                    "ads": [self.ads[a] for a in sorted(ads)]}
        for table in ("outcome_reports", "secondary_reports", "ab_tests", "video_segment_metrics"):
            evidence[table] = [r for did in sorted(dids) for r in self.index[table].get(did, ()) if r["reported_on"] <= cutoff]
        evidence["ad_limits"] = [r for sid in sorted(ids) for r in self.index["ad_limits"].get(sid, ()) if r["reported_on"] <= cutoff]
        evidence["tool_event"] = {"tool": "retrieve_case", "case_id": request["case_id"], "cutoff": cutoff,
                                 "counts": {k: len(v) for k, v in evidence.items() if isinstance(v, list)}}
        return evidence

def select_report(rows, request, secondary=False):
    key, value = ("metric", request["secondary_metric"]) if secondary else ("event", request["success_event"])
    candidates = [r for r in rows if r.get(key) == value and (secondary or r.get("stage") == "outcome")]
    # An operational export can reuse an event name while measuring a different population.
    candidates = [r for r in candidates if not re.search(r"operational dashboard|dashboard placeholder|rolling 14-day", r.get("measurement_definition") or "", re.I)]
    if not candidates:
        return None
    latest_date = max(r["reported_on"] for r in candidates)
    latest = [r for r in candidates if r["reported_on"] == latest_date]
    if len(latest) != 1:
        raise ValueError("Ambiguous authoritative snapshot")
    return latest[0]

def active_limit(rows, cutoff):
    active = [r for r in rows if r["effective_on"] <= cutoff]
    if not active:
        return None
    order = max((r["effective_on"], r["reported_on"]) for r in active)
    selected = [r for r in active if (r["effective_on"], r["reported_on"]) == order]
    if len(selected) != 1:
        raise ValueError("Ambiguous active clearance")
    return selected[0]
