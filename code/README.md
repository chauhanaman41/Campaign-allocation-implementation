# Campaign allocation implementation

Implementation belongs in this directory. The challenge inputs remain under the sibling dataset directory. Python 3.11 or later is required. The default runtime uses only the standard library and performs no network or model calls.

Run from the repository root.

    python code/main.py --dataset dataset --output output.csv --run-dir code/run
    python code/evaluation/main.py --dataset dataset --output output.csv --run-dir code/run
    python -m unittest discover -s code/tests -v

When code.zip is extracted with main.py at its root, omit the code/ prefix and supply the dataset path explicitly.

The public APIs are planner.plan_case(request, evidence_tools, creative_index) and main.run(dataset, output, run_dir, requests, inspections). The CLI uses these APIs. Output must never be patched by hand.

Implemented features include read-only retrieval, separate publication/effective dates, applicable revisions, pending and zero semantics, exact fractional calculations, integer cents, all three objective types, shared caps, full-budget alternatives, indivisible bookings, explicit bundles, bounded pending audits, signed test price/roster/calendar checks, serialization, per-case traces, run hashes, paired-request reports, and independent numeric verification.

## Current limitations

This implementation is an offline numerical foundation. Independent causal interpretation, visual inspection, full requirement coverage, sensitivity sweeps, complete optimality verification and ablation experiments remain incomplete. Generic proposed creative text needs review. Every evaluator verdict is REVIEW unless a numeric violation produces FAIL. Do not treat REVIEW as a pass or these artifacts as a completed challenge submission.

Inspection tasks are written to run/inspection_requests.json. Pass a hash-bound observation file with --inspections. Without required observations, the pipeline withholds that placement and records why. This can leave spend unused even when inspection would authorize it.

An optional Gemini inspection adapter exists in inspect_creatives.py and model.py. It is disabled by default. The generated run was offline. The user subsequently supplied a Google credential and model-list authentication succeeded. Generation has not been exercised. Explicit generation requires a supported model, current pricing and a budget. Model judgments alone do not clear evaluator REVIEW.

On this Windows checkout, credentials.py first reads the user-encrypted credential under the repository's ignored .secrets directory. Decryption is bound to the current Windows user. On other machines, set GOOGLE_API_KEY or GEMINI_API_KEY. Do not include .secrets in an archive. Run python code/check_models.py to verify accessible models without generating content. Exported development traces need secret redaction because credentials supplied in conversation may appear in the original session record.

The allocator enumerates fixed alternatives and fill orders for the current small divisible candidate sets. Supported divisible constraints are scope caps and one shared ad group. There is no general MILP for crossing groups. No case IDs or sample answers are used for routing. Tests use case IDs as regression fixtures.

## Trace and reproducibility

Each trace includes visible raw evidence, selected report IDs, candidates and exclusions, exact rational coefficients, alternatives, unresolved reviews and a row digest. The manifest records input and code hashes, output hash, run ID and actual runtime usage. Offline execution is deterministic except run timestamps and IDs.

The independent evaluator reloads SQLite records directly and recomputes counts, spend, cost per outcome and secondary rates. It checks budgets, current caps and citation dates. Domain reasoning and global optimality remain explicit review work.

Run traces and output are generated locally and ignored by Git. Do not package the supplied dataset or private configuration. See ../SUBMISSION.md for archive requirements. Development log.txt is distinct from scored traces.

## Optional API reference

The optional adapter uses Google's generateContent format with inline media and usageMetadata. See https://ai.google.dev/api/generate-content and https://ai.google.dev/gemini-api/docs/video-understanding. Validate the model and rates before a paid run.

