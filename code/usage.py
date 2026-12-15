"""Attribute cached inspection work to the output that consumes it."""
from collections import defaultdict


def summarize(records, request_count):
    unique = {r["call_id"]: r for r in records}
    models = defaultdict(lambda: {"model_calls": 0, "input_tokens": 0, "output_tokens": 0, "estimated_cost_usd": 0,
                                  "unknown_usage_calls":0,"unresolved_reservations_usd":0})
    for record in unique.values():
        if record.get("status") == "rejected_unbilled":
            continue
        group = models[(record["provider"], record["model"])]
        group["model_calls"] += 1
        group["input_tokens"] += record.get("input_tokens",0)
        group["output_tokens"] += record.get("output_tokens",0)
        group["estimated_cost_usd"] += record.get("cost_usd",0)
        if record.get("status")!="completed":
            group["unknown_usage_calls"]+=1
            group["unresolved_reservations_usd"]+=record.get("reserved_usd",0)
    breakdown = [{"provider": p, "model": m, **v} for (p, m), v in sorted(models.items())]
    totals = {field: sum(v[field] for v in breakdown) for field in ("model_calls", "input_tokens", "output_tokens", "estimated_cost_usd", "unknown_usage_calls", "unresolved_reservations_usd")}
    totals["total_tokens"] = totals["input_tokens"] + totals["output_tokens"]
    totals["average_tokens_per_request"] = totals["total_tokens"] / request_count if request_count else 0
    totals["estimated_cost_per_request_usd"] = totals["estimated_cost_usd"] / request_count if request_count else 0
    totals["completed_calls"]=totals["model_calls"]-totals["unknown_usage_calls"]
    totals["rejected_calls"]=sum(r.get("status")=="rejected_unbilled" for r in unique.values())
    return {**totals, "models": breakdown, "attribution": "Original generation attempts from the configured preprocessing ledger plus consumed inspections, including cache construction, pilot replacements and retries; deduplicated by call ID."}


def report(manifest):
    usage = manifest["usage"]
    lines = ["# Token usage and estimated cost", "", "Run: " + manifest["run_id"], "",
             "Scored requests: " + str(manifest["request_count"]), "", usage["attribution"], "",
             "| Provider | Model | Calls | Input tokens | Output tokens | Estimated USD |",
             "|---|---|---:|---:|---:|---:|"]
    for m in usage["models"]:
        lines.append(f"| {m['provider']} | {m['model']} | {m['model_calls']} | {m['input_tokens']} | {m['output_tokens']} | {m['estimated_cost_usd']:.8f} |")
    lines.extend(["", f"Generation attempts excluding rejected calls: {usage['model_calls']}. Completed: {usage['completed_calls']}. Rejected: {usage['rejected_calls']}. Total tokens: {usage['total_tokens']}.",
                  f"Average tokens per request: {usage['average_tokens_per_request']:.4f}.",
                  f"Estimated total cost: USD {usage['estimated_cost_usd']:.8f}.",
                  f"Estimated cost per request: USD {usage['estimated_cost_per_request_usd']:.8f}.", "",
                  "Output tokens include reported thinking tokens. Rates and original usageMetadata are preserved in run/preprocessing_model_calls.json.",
                  "Deterministic planning and evaluation make no generation calls. Token-count preflights are excluded from generation call totals.",
                  "This report attributes preprocessing costs even when the run uses cached results; it does not claim these were newly billed during replay.",
                  f"Calls without reported usage: {usage['unknown_usage_calls']}; their retained budget reservations total USD {usage['unresolved_reservations_usd']:.8f}.",
                  "Unknown failed-call billing is not reported as zero: token/cost totals above include only provider-reported usage and are incomplete when unknown calls exist. Reservations are conservative application estimates, not charges.",
                  "Pilot replacements and failed preprocessing attempts are included when a ledger is supplied. Coding-assistant usage is outside the scored runtime and unavailable here.",
                  "Prices are estimates, not invoice totals. See https://aistudio.google.com/docs/pricing.", ""])
    used=manifest.get("consumed_usage")
    if used:
        lines.extend(["## Replay and attribution","",
                      f"The replay made zero live generation calls. The inspection observations it used trace back to {used['completed_calls']} completed calls, {used['total_tokens']} tokens and USD {used['estimated_cost_usd']:.8f} in estimated costs.",
                      "This is a subset of the historical preprocessing totals above. Do not add the two estimates.",""])
    return "\n".join(lines)
