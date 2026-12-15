# Campaign allocation implementation

Implementation lives under this directory (`code/` when run from the repository root, or the archive root when `code.zip` is extracted). Python 3.11 or later is required. The core agent and independent evaluator use only the Python standard library (see `requirements.txt`); no third-party dependencies are needed.

## Setup and reproduction

Run from the repository root against the supplied `dataset/` directory:

```powershell
python code/main.py --dataset dataset --output output.csv --run-dir code/run --inspections code/creative_inspections.json --usage-ledger code/model_usage.jsonl
python code/evaluation/main.py --dataset dataset --output output.csv --run-dir code/run --destination code/evaluation
python -m unittest discover -s code/tests -v
```

When `code.zip` is extracted to a fresh directory with `main.py` at its root, omit the `code/` prefix and pass `--dataset <path-to-dataset>`:

```powershell
python main.py --dataset <path-to-dataset> --output output.csv --run-dir run --inspections creative_inspections.json --usage-ledger model_usage.jsonl
python evaluation/main.py --dataset <path-to-dataset> --output output.csv --run-dir run --destination evaluation
$env:DATASET_DIR="<path-to-dataset>"; python -m unittest discover -s tests -v
```

The public APIs are `planner.plan_case(request, evidence_tools, creative_index)` and `main.run(dataset, output, run_dir, requests, inspections, usage_ledger)`. The CLI delegates directly to `main.run`; `output.csv` is never modified or patched by hand.

## Architecture and key modules

- **Evidence retrieval (`evidence.py`)**: Opens the 8 release SQLite databases in read-only URI mode and loads the 30 campaign briefs. Filters deliveries by `delivery_date <= as_of`, reports/audits/comparisons/segments by `reported_on <= as_of`, and clearances by `effective_on <= as_of`, excluding non-authoritative operational dashboard placeholders.
- **Rules & metrics (`rules.py`, `metrics.py`, `contracts.py`)**: Uses `Fraction` arithmetic and integer cents. Resolves pending vs settled (`settles_on <= as_of`) vs confirmed-zero counts, signed unit contributions and incentives, shared ad caps, bounded 100-checkout audits, and separate secondary safety checks (e.g. `live_mode_misrouting_rate == 0` alongside primary floor audits).
- **Allocation & scheduling (`allocator.py`, `scheduling.py`)**: Enumerates discrete fixed-block reservations (`floor(P * Q / S)`), full-budget net-value alternatives, explicit conflicting bundles, and divisible fill orders with scope caps and shared ad groups. Schedules test slots with `ceil(required / daily_rate) + review_days` and distinct participant roster limits.
- **Comparisons, references & creative recommendations (`comparisons.py`, `benchmarks.py`, `experiments.py`, `planner.py`)**:
  - Completed `ab_tests` are grouped by `(comparison_id, arm_id)`. Arm pooling is allowed only when `assignment_method` establishes disjoint/mutually exclusive assignment. Element-level causal credit (`copy_only`, `language_only`) requires verified isolation across copy, CTA, media, served intervals, delivery date, and scope dimensions; otherwise attribution is restricted to `complete_creative` or `descriptive`.
  - Peer and named reference deliveries are evaluated in `benchmarks.py` with compatibility diffs with matching window and cohort checks so reference performance never grants rollout spend authority. Peer creatives and `video_segment_metrics` (`100 * cta_clicks / playbacks_at_start`) inform `creative_recommendations_json` and `experiments.proposed()` alongside signed clearance notes and test pricing/deadline checks.
- **Multimodal creative inspection (`creative.py`, `inspection_validation.py`, `inspect_creatives.py`, `model.py`, `usage.py`, `credentials.py`)**:
  - `CreativeIndex` binds each inspection to a SHA-256 digest of `(request question, as_of, ad, scope, active limit, served_segments)` and raw media hashes.
  - `inspection_validation.py` enforces deterministic constraints on inspection outputs: served-window bounds (`served_windows`), signed maximum video duration caps (rejecting unsanctioned shorter recuts), single-image vs multi-card gallery counts, caption-only attachment bans, valid `[0.0, 1.0]` image bounding boxes, and contradiction checks.
  - Optional online multimodal inspections are written into `creative_inspections.json` via `inspect_creatives.py` (with token-count preflight, cumulative budget caps, durable ledger `model_usage.jsonl`, and 429/503 retry backoff). Replaying `main.py` with `--inspections creative_inspections.json` is deterministic and makes zero live network calls.

## Independent evaluator (`evaluation/main.py`, `evaluation/optimality.py`)

The evaluator reloads the raw SQLite databases directly (ignoring planner candidate/approval flags) and checks:
- Input, code, output and per-row SHA-256 provenance and exact 8-column schema (`case_id` coverage, LF line endings, finite JSON).
- Eligibility, scope caps, active ad clearances, shared caps, served video durations, settled outcome/secondary counts, separate safety audits, and test-budget affordability.
- Independent creative provenance (`context_sha256`, `asset_hashes`) and `inspection_validation` re-verification.
- `ab_tests` coverage, settled-zero test triggers, and independent vertex enumeration (`optimality.py`) for divisible allocations and independent signed-menu reconstruction plus differential comparison across all `171` repeated request pairs.

The evaluator reads evaluation/semantic.json offline. PASS requires a matching Gemini text assessment, successful numeric checks and no outstanding review flags. REVIEW includes missing or stale assessments, disputed findings, unresolved creative, scheduling or causal checks. FAIL records deterministic errors. Gemini judgments are advisory and may misinterpret a correctly rejected alternative.

For a live refresh run python code/semantic.py from the repository root with Google credentials, then rerun evaluation. This sends batches of requests, briefs, cutoff records and answer text to Google. It excludes media files, ad metadata, citations and detailed funnels. Separate charges are recorded in evaluation/semantic_usage.jsonl. Repeating the command resumes missing batches and rechecks changed inputs.

## Model usage, credentials, and nondeterminism

- **Credentials**: On Windows, `credentials.py` unlocks `.secrets/google_api_key.dpapi` (excluded from archives); elsewhere it reads `GOOGLE_API_KEY` or `GEMINI_API_KEY`. Never include `.secrets/` or API keys in any submission archive.
- **Usage & costs**: `evaluation/usage_report.md` aggregates all attributable preprocessing and inspection calls from `model_usage.jsonl` (covering `gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-3.6-flash`, `gemini-3.1-flash-lite`, and `gemini-3-flash-preview` across 294 completed calls totaling `816,204` tokens and `$0.58969020` estimated USD, plus `13` earlier calls with unknown billing retained as `$0.29448170` reservations).
- **Nondeterminism**: Offline replay using the frozen `creative_inspections.json` is deterministic except for run UUIDs and timestamps in `manifest.json` and traces. Re-running live vision calls against Gemini endpoints may vary on phrasing, bounding-box coordinates, or borderline visual judgments despite `temperature=0`.


## Policy and verification

For an open cost target the planner fills the best yield, breaking ties by capacity. Explicit coverage or use-of-room language selects a rollout constrained by capacity first. Ambiguous market references may require review. Account booking menus use the stated projected counts and mutually exclusive options. The divisible account diagnostic uses projected exposure per dollar. The released request format supplies only percentage constraints. New account-only divisible constraints and nonpercentage input columns require an adapter and independent verification.

The archived media_observations.json contains observations from local source-frame inspection, indexed by SHA-256. The reviewer sampled four points within each of 22 served windows plus focused original-time frames. FFmpeg volumedetect measured the two holiday variants. The cached Gemini results supply other observations. These are frozen evidence inputs. Changing assets or review context invalidates cached clearance. To regenerate tasks, run the planner without --inspections in a separate run directory. Use inspect_creatives.py --help for the optional online inspector.

Run python benchmark.py --dataset <dataset> --output output.csv from the extracted archive after replay. The regression benchmark compares exact placements and money, metric agreement within published rounding, required output presence, a click-through baseline, revision and inspection ablations, and warm timing. The evaluator uses separate SQL and clause parsing, but shares the inspection validator. Arithmetic agreement is conditional on those assumptions. Creative meaning and causal attribution still require review. See evaluation/benchmarks.md, evaluation/evaluation.md and evaluation/usage_report.md.
