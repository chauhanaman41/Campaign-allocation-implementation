# Token usage and estimated cost

Run: b954fa86-8b09-4c4e-be77-0164edb950b3

Scored requests: 500

Original generation attempts from the configured preprocessing ledger plus consumed inspections, including cache construction, pilot replacements and retries; deduplicated by call ID.

| Provider | Model | Calls | Input tokens | Output tokens | Estimated USD |
|---|---|---:|---:|---:|---:|
| Google | gemini-3-flash-preview | 20 | 49592 | 31603 | 0.11960500 |
| Google | gemini-3.1-flash-lite | 16 | 37549 | 4141 | 0.02161720 |
| Google | gemini-3.5-flash-lite | 232 | 509520 | 59569 | 0.30177850 |
| Google | gemini-3.6-flash | 19 | 59837 | 4898 | 0.06324525 |
| Google | gemini-3.8-flash | 20 | 46554 | 12941 | 0.08344425 |

Generation attempts excluding rejected calls: 307. Completed: 294. Rejected: 24. Total tokens: 816204.
Average tokens per request: 1632.4080.
Estimated total cost: USD 0.58969020.
Estimated cost per request: USD 0.00117938.

Output tokens include reported thinking tokens. Rates and original usageMetadata are preserved in run/preprocessing_model_calls.json.
Deterministic planning and evaluation make no generation calls. Token-count preflights are excluded from generation call totals.
This report attributes preprocessing costs even when the run uses cached results; it does not claim these were newly billed during replay.
Calls without reported usage: 13; their retained budget reservations total USD 0.29448170.
Unknown failed-call billing is not reported as zero: token/cost totals above include only provider-reported usage and are incomplete when unknown calls exist. Reservations are conservative application estimates, not charges.
Pilot replacements and failed preprocessing attempts are included when a ledger is supplied. Coding-assistant usage is outside the scored runtime and unavailable here.
Prices are estimates, not invoice totals. See https://aistudio.google.com/docs/pricing.

## Replay and attribution

The replay made zero live generation calls. The inspection observations it used trace back to 138 completed calls, 414457 tokens and USD 0.31488930 in estimated costs.
This is a subset of the historical preprocessing totals above. Do not add the two estimates.

## Separate Google Gemini evaluator costs (excluded from generation)

- gemini-3-flash-preview {'completed': 2, 'rejected_unbilled': 46, 'reserved': 1}, 34262 input and 865 output tokens, USD 0.019726 estimated, USD 0.015870 unresolved.
- gemini-3.1-flash-lite {'completed': 32, 'rejected_unbilled': 6}, 1391599 input and 21865 output tokens, USD 0.472142 estimated, USD 0.000000 unresolved.
- gemini-3.5-flash-lite {'completed': 11, 'rejected_unbilled': 4}, 534140 input and 6901 output tokens, USD 0.177494 estimated, USD 0.000000 unresolved.
