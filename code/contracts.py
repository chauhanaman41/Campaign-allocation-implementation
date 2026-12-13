"""Public output contract and exact numeric helpers."""
import csv
import json
from decimal import Decimal
from fractions import Fraction

HEADER = "case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale".split(",")

def number(value):
    return Fraction(str(value))

def cents(value):
    d = Decimal(str(value)) * 100
    if d != d.to_integral_value():
        raise ValueError("Money must have at most two decimal places")
    return int(d)

def money(value):
    return float(Decimal(value) / 100)

def shown(value):
    return None if value is None else round(float(value), 6)

def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)

def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: dump(row[k]) if k.endswith("_json") else row[k] for k in HEADER})

def read_requests(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len({r["case_id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate request ID")
    return rows

