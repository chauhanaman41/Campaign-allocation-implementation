# Token usage and estimated cost

Run: ff3a8ac9-f994-4002-a44b-f2838705caa8

Scored requests: 37

Original generation attempts from the configured preprocessing ledger plus consumed inspections, including cache construction, pilot replacements and retries; deduplicated by call ID.

| Provider | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|

Generation attempts excluding rejected calls: 0. Completed: 0. Rejected: 0. Total tokens: 0.
Average tokens per request: 0.0000.
Estimated total cost: USD 0.00000000.
Estimated cost per request: USD 0.00000000.

Output tokens include reported thinking tokens. Rates and original usageMetadata are preserved in run/preprocessing_model_calls.json.
Deterministic planning and evaluation make no generation calls. Token-count preflights are excluded from generation call totals.
This report attributes preprocessing costs even when the run uses cached results; it does not claim these were newly billed during replay.
Calls without reported usage: 0; their retained budget reservations total USD 0.00000000.
Unknown failed-call billing is not reported as zero: token/cost totals above include only provider-reported usage and are incomplete when unknown calls exist. Reservations are conservative application estimates, not charges.
Pilot replacements and failed preprocessing attempts are included when a ledger is supplied. Coding-assistant usage is outside the scored runtime and unavailable here.
Prices are estimates, not invoice totals. See https://aistudio.google.com/docs/pricing.

## Replay and attribution

The replay made zero live generation calls. The inspection observations it used trace back to 0 completed calls, 0 tokens and USD 0.00000000 in estimated costs.
This is a subset of the historical preprocessing totals above. Do not add the two estimates.
