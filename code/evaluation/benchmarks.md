# Offline benchmark

Run b954fa86-8b09-4c4e-be77-0164edb950b3. The worked examples were available during development. They are a regression set. The scored requests have no supplied gold answers.

| Measure | Agreement |
|---|---:|
| Exact complete ad, scope and amount list | 37/37 |
| Unallocated USD | 37/37 |
| Primary metric | 270/270 |
| Secondary metric and limit decision | 270/270 |
| Simple highest-CTR baseline, exact allocations | 5/37 |
| Required creative_recommendations_json present | 7/7 |
| Required comparisons_json present | 7/7 |

Metric checks match the worked placement, name, status, units, limit, operator and pass flag. Numeric tolerance is 0.005 for examples rounded to two decimals. Presence measures coverage only. It does not grade prose.

Three warm passes over 500 requests reproduced every allocation. Median planning time was 0.441 s (1132.8 requests/s). Per-request p50, p95 and p99 were 0.639, 2.487 and 3.913 ms. Median retrieval-only time was 0.0065 s. These measurements exclude initialization, live inference, output writes and evaluation.

Withholding cached inspections changed 62/500 allocations. Using the first compatible snapshot changed 31/500. These differences measure sensitivity, not correctness. The run used 138 inspection records, emitted 1584 delivery funnels and proposed 47 tests for observed evidence gaps.

See evaluation.md for allocation certificates and review limitations. See usage_report.md for preprocessing costs.
