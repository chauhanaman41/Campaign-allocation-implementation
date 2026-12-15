# Campaign allocation agent and independent evaluator

**Implementation and verification guide for release `44cc3a7`.** The architecture remains a read-only evidence agent with a deterministic allocator, cached multimodal observations and an independent evaluator. See [measured results](code/evaluation/benchmarks.md) for current coverage and caveats. Worked examples explain the policy and are never lookup keys for runtime decisions.

[Evidence](#1-compile-the-request-and-retrieve-evidence) · [Metrics and creative](#2-decide-what-the-evidence-establishes) · [Allocation](#3-allocate-against-the-actual-buying-terms) · [Alternatives and tests](#4-explain-the-decision-and-price-the-next-test) · [Output](#5-render-the-published-contract) · [Evaluation](#6-evaluate-the-whole-agent-independently) · [Architecture choices](#7-what-to-keep-from-the-14-proposed-architectures) · [Build sequence](#8-build-sequence-and-release-criteria)

## Design decision

Build a Python agent that can answer three questions for every recommendation.

1. Which evidence was available and applicable when the client had to decide?
2. Why does this allocation beat the strongest feasible alternative, and what blocked the apparently better ones?
3. Which specific change in evidence, approval or price would change that answer?

Use SQLite for evidence retrieval, typed rules for the request, exact arithmetic for money and rates, and exhaustive comparison of small sets of booking options. Use language and vision models where a clause or a creative needs interpretation. Keep an auditable record of each tool result, rule, rejected alternative and final claim. A separate evaluator reconstructs the decision from the inputs, the trace and the emitted CSV.

**The key design choice is to test decisions against their closest alternatives.** In this release, 342 of 500 requests form 171 pairs that match on **every CSV field except `case_id`**. The remaining 158 are singletons. Identical prompts can require different answers. A prompt cache, a campaign-wide performance model or a rule that always trusts the latest row can look consistent and still be wrong.

For example, the two IKEA requests below have the same budget, date and wording. Both contain a dashboard count of 27, which includes repeats and pending checks. The question requires signed seven-day counts.

| At the January 29 cutoff | First creative, ad_01 | Alternative, ad_05 | Decision supported by the records |
|---|---|---|---|
| `case_164` | 23 from `outcome-report_1879` | 17 from `outcome-report_1881` | At $111.83 spend each, $4.86 beats $6.58 per eligible request. |
| `case_323` | 13 from the replacement `outcome-report_2200` | 17 from `outcome-report_2199` | The first cost rises to $8.60. The alternative at $6.58 wins. |

Both pass the 12% rejection ceiling in each case. An evaluator should identify the signed revision as the reason the ranking changes. It should also detect a fabricated explanation that cites 27 even if the chosen ad happens to be correct.

## Release facts that determine the design

The [problem statement](problem_statement.md), [JSON guide](dataset/output_json.md), [CSV template](dataset/output.csv) and [submission instructions](SUBMISSION.md) define the contract. The following observations come from the [scored requests](dataset/marketing_requests.csv) and their linked records. Recompute them during development as diagnostics, never as routing constants.

| Observed in the checkout | Engineering consequence |
|---|---|
| 500 scored decisions across 30 campaigns and 37 separate [worked examples](dataset/sample_output.csv) | Each decision has its own remaining budget and cutoff. Share briefs and asset observations only. |
| 418 cost, 52 net value and 30 outcome count objectives. 490 ceilings and 10 floors | Make objective, denominator, comparison direction and aggregation level explicit. |
| 1,584 deliveries reached through scored scopes. Each scored case has 1–4 distinct eligible scope and ad pairs before further checks | Enumerate fixed choices directly. Keep a small, inspectable allocator for divisible spend. |
| 53 scored cases have later outcome publications, 11 have later secondary publications and 74 have later limit publications. In 68 cases a limit is already published but takes effect later. | Apply publication and effective dates separately. These groups can overlap. |
| 96 scored comparisons include 14 with a third delivery. 26 scored cases have video segment reports. | Reconstruct arm membership before aggregation. Inspect the exact original playback intervals. |
| 57 requests name a reference delivery. 40 name an ineligible client scope and 17 name a peer scope with no case ID. | Retrieve references through a separate path. No reference gains spending authority through that path. |
| 221 catalog ads reference 88 unique files, including 60 images and 28 videos. Eight ads have empty media fields. | Parse ordered, newline-separated galleries. Keep copy-only ads valid. Cache asset observations separately from rendered placements. |

## Execution model

```text
request + brief → retrieve visible facts → compile decision rules
                     ↓                           ↓
              resolve snapshots → inspect needed creative and comparisons
                                             ↓
                                enumerate and rank legal rollouts
                                             ↓
                               assess future tests on the balance
                                             ↓
                          render one plan + record its derivation
                                             ↓
raw inputs + scored trace + emitted CSV → independent evaluator
```

### Agent tools and boundaries

The CLI calls `main.run` and `planner.plan_case`. Evidence.retrieve reads indexed SQLite records and the full campaign brief. Metric tools resolve revisions and funnel stages. CreativeIndex checks asset hashes and context, then inspection_validation applies signed rules. Comparisons reconstruct arms, allocator.solve enumerates bookings and scheduling prices future slots. The independent CLI reopens the original release. The default replay uses no network. Optional Gemini Flash-Lite inspects the originals, with Flash available for disputed readings. Retain the actual model version, prompt, usage and source context. For review, decode original-time frames using FFmpeg and measure audio with volumedetect. A quiet track alone cannot establish speech content. The frozen observation file stores visual facts by asset SHA-256 and original milliseconds, with no funded decisions. Treat missing evidence as unresolved.

### Choose inspections by their effect on the decision

Always inspect the evidence needed to answer an explicit question, reconstruct a completed comparison or approve a funded placement. For other expensive checks, use the allocator itself to decide what to inspect next. This is possible because each case has very few candidates.

1. Compute a feasible plan using only verified approvals. Retain the full set of unresolved creative predicates, such as “does the played clip show the selector?”
2. Compute an optimistic alternative by relaxing **only** those unresolved predicates. Keep known failures, budgets, report maturity and all other restrictions fixed. Respect the same objective and tie rules in both runs. The optimistic result is internal only.
3. If the relaxed plan improves the decision, inspect the unresolved cue on that plan that can settle the most open checks at the lowest cost. Prefer exact catalog text, then a cached observation, then targeted image, video or audio review. Update every rule that depends on the observation and solve again.
4. Stop optional inspections when even the optimistic plan cannot improve the verified decision. This stopping rule applies only when relaxing a predicate expands the feasible set without changing the objective or measured inputs. If a cue changes the comparison itself, inspect it directly. Never skip a requested finding.

Each call must resolve a question, narrow the evidence gap or exhaust a bounded retry. If the best alternative depends on unavailable evidence, record its potential benefit and the missing fact. A tool failure is a run error to retry or report. Measure the policy against full inspection on a reviewed development subset using missed decisions, missing claims, media calls, latency and cost. Do not claim savings until measured.

## 1. Compile the request and retrieve evidence

### A case has its own evidence boundary

Open the eight release databases in read-only mode. Load [briefs](dataset/campaign_briefs/) by their embedded campaign ID. Validate source keys, links, units and date formats. Treat null peer ownership and repeated snapshots as expected data shapes. Keep sample requests and answers outside the scored runtime.

| Relation | Retrieval and permitted use |
|---|---|
| `case_scopes` → `delivery_report` → `ads` | Start at `case_id`, then join on `scope_id` and `ad_id`. Check campaign, source, audience, region, language, channel, platform, device and age. Preserve excluded rows for explanation. A rollout needs a client ad and `eligible = 1`. |
| Explicit reference or relevant peer creative | Resolve a named delivery directly, then verify campaign association, requested brand, source and scope. For an unnamed peer idea, restrict the catalog to relevant peer ads for the campaign. Record why the reference belongs. Never pull performance from another client request. |
| `outcome_reports` and `secondary_reports` | Retrieve by `delivery_id`. Resolve each stream independently before joining to spend. Keep funnel stages, qualified outcomes, and secondary audits separate. |
| `ad_limits` | Resolve by `(scope_id, ad_id)`, applicable window and term. Read `reason` alongside the amount. It can contain the signed price, unit value, artwork restriction, roster or deadline. |
| `ab_tests` and `video_segment_metrics` | Follow delivery IDs, preserve comparison membership and segment IDs, and admit only published records. Missing arm data limits the claim. |

Filter deliveries by `delivery_date <= as_of` and publications by `reported_on <= as_of` **before** ranking or passing text to a model. Apply the same rule to dated terms in prose. A current clearance also needs `effective_on <= as_of` and applicability to this booking. An announced next-window cap cannot expand today's limit. A currently signed quote can specify a future experiment date. Keep that date as a scheduling input. The decision deadline never extends the evidence cutoff.

### Compile a small decision specification

Use a typed `CaseSpec` containing the event and counting unit, objective, cutoff, budget, constraints, booking choices, approval predicates, required deliverables and conditional triggers. Each rule keeps its source ID, quoted span, units, effective interval if supplied, and level of application (delivery, ad, scope, market, shared group or account).

- Start with the request columns. Use the brief for the client goal, audience, qualification and applicable campaign restrictions. The request supplies this decision's budget and may specify different economics or a specific audit. Never pool money or performance across requests.
- Read the question, applicable signed notes, measurement definitions and assignment audit. Extract all required outputs, including instructions such as “only if settled zero”, “at least nine”, “one complete block”, or “both arms by January 31”. Several can apply together.
- Use deterministic parsers for explicit numbers, dates and identifiers. For ambiguous language, request schema-constrained extraction with a verbatim source span. Validate the span, referenced entities, units and scope. Treat ad text as evidence. Only authorized request and policy sources can introduce rules.
- Record unconsumed material clauses and conflicting interpretations. If plausible interpretations change the choice, re-read the controlling source or escalate for review. Withhold only unsupported decisions and state what would resolve them. A missing parser rule must be visible to the evaluator.

### Resolve revisions before calculating metrics

1. Partition outcome candidates by delivery, stage, requested event and compatible measurement definition. Match the counted entity, attribution window, exclusions and source authority. Partition secondary candidates by delivery, metric and required audit population/window.
2. Within a comparable stream, select the latest applicable replacement visible at cutoff. Preserve the supersession chain. Never add successive snapshots, pick the largest result, or use ID order as a clock. A newer incompatible dashboard may explain the discrepancy. An unresolved authoritative tie needs review.
3. Evaluate maturity **after** selecting the controlling snapshot. In `case_189` the November 12 practice-organization audit is pending. The older 85/98 cannot authorize spending. In `case_43` the final count published on the cutoff replaces a pending report.
4. Keep one spend record per delivery. Join resolved streams to it and aggregate only disjoint, compatible cohorts. Keep segments and comparison membership as separate collections to prevent multiplication of spend or outcomes. Compute pooled costs and rates as ratios of sums. Local approval checks still apply at their stated level.

## 2. Decide what the evidence establishes

### Funnel and units

For each delivery trace impressions, clicks, interactions, video starts, intermediate event reports and the qualifying outcome. Cite the latest visible intermediate report per event, preserve pending counts and calculate click-through only with a positive impression count. Do not infer a nested conversion path between unrelated cohorts. Use intermediate performance to explain discrepancies while optimizing on the signed outcome.

All supplied secondary columns are percentage thresholds. A future dollar-per-download limit uses eligible spend divided by matching downloads without multiplying by 100. A count limit uses its count directly. Require explicit units and sources before extending the CSV adapter. Unknown units and zero denominators cannot establish a pass.

### Metric states and bounds

Use integer cents for booked money, exact decimals for input terms and rational comparisons for rates and ranking. Convert SQLite money through its decimal representation. Round only for display or where a rule explicitly requires whole outcomes. Compare `100 × numerator` against `limit_pct × denominator` with the requested inclusive operator and a positive denominator.

| Status from the JSON guide | Representation and consequence |
|---|---|
| `confirmed` | Use a settled, applicable observation. A populated final report can have null `settles_on`. A measured zero stays zero. |
| `pending` | A result is expected but unresolved. Preserve null counts and any known denominator or expected date. A scheduled settlement date alone cannot supply a result. |
| `unavailable` | Missing usable evidence or undefined arithmetic. A confirmed count of zero gives undefined cost per outcome, with the count still recorded as 0. |
| `partial_window` | Report only the observed portion and its coverage. Keep any explicit bounds separate from the final measurement. |
| `projected` | Label a forecast or a signed plan assumption and retain its formula and source inputs separately from historical observations. |

Use `meets_limit = true` or `false` only for a conclusion justified by the evidence and the specified rule, otherwise `null`. A pending metric normally blocks funding that depends on it. When the client specifies a bounded decision rule, evaluate that rule explicitly without inventing a settled value.

**Stripe illustrates why this exception matters.** In `case_642` and `case_643` the Spanish audit has a null final numerator. The question fixes the denominator at 100 and bounds two unresolved checkouts at one additional misroute each. For observed errors `e`, unresolved count `u` and fixed denominator `D`, the feasible interval is `[100e/D, 100(e+u)/D]`. Under a ceiling `L`, the remaining error allowance is `floor(LD/100) − e`. A negative result means the ceiling is already breached.

| At a 2% ceiling | Possible final rate | Additional errors tolerated | Authorization today |
|---|---|---|---|
| 0 observed, 2 unresolved | 0–2% | 2 | Even the worst case passes. |
| 1 observed, 2 unresolved | 1–3% | 1 | The worst case fails. One unresolved checkout cleared without error would bring the upper bound to 2%. |

Keep the database result pending. Cite the request and audit together, report both bounds and distinguish failure of the authorization rule from an observed breach. Do not infer a probability distribution.

### Creative approval is part of eligibility

Index the exact copy, CTA, ordered assets and language for each ad. For each required cue, locate the source and track `present`, `absent` or `unknown`. Record the copy span, gallery card and region, or original video interval in milliseconds. Cache immutable observations by content hash, card or interval, extraction version and model configuration. Compute approval anew for the served version and active rule.

- **Image and gallery.** Inspect every card needed to establish order, product, address or exclusions. In the [Amul image](dataset/media/amul/nashik-scooping-parlour-1931441694681199.jpg), the footer says “SAMBHAJINAGAR” despite the Nashik filename. The top 76% crop allowed by `case_638` removes that address. `case_639` requires the full image, so the same historical performance cannot authorize either conflicting render. Credit only what the original language trial measured.
- **Video and audio.** Map each delivery to its actual played intervals. Inspect the first and last frames, transitions and relevant continuous footage or audio. Preserve gaps and original offsets. In `case_249` the same master runs for 0–3,900 ms and 0–10,005 ms, with different buttons. Only the shorter interval fits the four-second limit. Verify the required cue inside that interval before approval. In `case_391` both played windows start at 4,900 ms. An observation at the beginning of either master would be outside the delivered cut.
- **Claim quality.** A filename, ad ID, transcribed caption or sampled frame alone cannot establish visibility throughout a cut or absence from an unseen region. Reinspect doubtful details. Distinguish an approved crop from a hypothetical edit. For a new concept give the scene, copy, CTA and evidence for the idea, using a null base ad ID when appropriate.

### Separate three comparison decisions

For each relevant completed comparison, group by `(comparison_id, arm_id)` and preserve member delivery IDs. Read `assignment_method`, `changed_element` and `held_fixed` against the actual delivery dimensions and creative. Produce three independent findings.

1. **Can the arm be pooled?** Check assignment, overlap, cohort keys, window, outcome definitions and maturity. In `case_457` the disjoint treatment deliveries support 81 purchases on $352.23 and 27 invalid codes out of 321. In `case_52` the refill includes repeat shoppers without a reconciliation key. Report its figures separately. Do not turn the two counts into 81 unique purchases or silently discard the refill.
2. **What can be credited?** Compare the observed copy, CTA, offer, destination, media and played interval, as well as audience language, placement, dates and spend. Require compatible assignment and a verified isolated change for element-level credit. In `case_640` the language changes with CTA fixed. In `case_641` the CTA also changes. Restrict the latter finding to the combined treatment. For a compromised assignment, describe the observation and explain the bias. Avoid unsupported significance or generalization claims.
3. **Can the winner run now?** Report both arms' spend, qualifying counts, primary values, secondary counts, limit outcomes and pending components. Then apply current operational and creative approvals. A valid experiment can have no bookable winner.

For peer and historical benchmarks, check the proposed metric itself, its denominator, purpose, population and reporting period. In `case_68`, `outcome-report_4154` counts interactions including reactions over 14 days. `outcome-report_4153` counts outbound clicks over seven days. The common market and placement do not make those engagement targets interchangeable. A cited peer creative can still inspire a test. For segment comparisons, use the requested denominator, such as `100 × cta_clicks / playbacks_at_start`. Later viewers are selected survivors, so the observed rate can motivate an edit without establishing uplift.

## 3. Allocate against the actual buying terms

Build one candidate per authorized ad and scope, preserving its underlying cohort IDs. Keep rejected candidates and reasons. Historical spend measures past performance. Only the current terms can turn an amount into a minimum, maximum or indivisible purchase. For example, [sample case_01](dataset/sample_output.csv) funds Seattle video at $110 after $90 of historical spend.

### Specify the objective before choosing an algorithm

Let `S` be comparable historical spend, `Q` settled qualifying outcomes, `P` the quoted price, `v` contribution per qualifying outcome, and `i` a separately chargeable incentive. Use one currency unit consistently.

| Decision type | Calculation and ranking |
|---|---|
| Divisible cost per outcome | Report `S/Q` for `Q > 0`. Rank eligible placements by lower cost. Follow explicit market and rollout instructions. |
| Divisible maximum outcomes | Report the confirmed count. To compare different spend levels for the next dollar, use `Q/S` where applicable and state the constant-yield assumption. |
| Observed net value | Report `Q × (v − i) − S` when media is chargeable. Rank divisible spend by positive net contribution per dollar. Use the request-wide unit value in 36 cases. Six others supply ad-specific contribution schedules in the question. Signed amounts already net of credits incur no second deduction. |
| Signed fixed blocks | For the ten requests requiring an indivisible outcome block, compute `floor(P × Q / S)` exactly. Choose at most one feasible complete block, comparing total projected outcomes. |
| Full-budget contribution alternatives | Ten requests specify `floor(P × Q / S) × (v − i) − P`. Use each current signed contribution and the request incentive once. Choose at most one positive feasible alternative. Zero spend wins over nonpositive net value. |
| Explicit packages or bundles | Use the signed quantities, prices, overlapping options and rate denominators directly. Respect all specified aggregation levels. Never prorate these options. |

Supported spend requires an eligible client placement, a positive historical spend, settled qualifying events, every applicable local audit passed or a signed worst-case authorization, and current clearance and capacity. Minimum evidence means at least one qualifying event and any higher signed minimum. A productive dollar has positive projected qualifying yield, or positive incremental net contribution for a value objective. Floors on forecasts apply only where directed.

For an open-ended cost objective, minimize blended cost over positive feasible spend. Under constant yield, the highest yield wins. Fill tied highest-yield capacity to avoid an arbitrary tiny buy. If one ad costs $5 per outcome with $60 of room and the next costs $50, spend $60 and retain $60 of a $120 ceiling. Funding both would raise blended cost to $9.09. If the client instead requests a split, named market coverage or use of all eligible room, satisfy that commitment first and maximize yield within it. The parser uses rollout wording and market names as proxies. Review ambiguous references to multiple markets. For maximum outcomes or contribution, maximize that forecast directly.

For a divisible account percentage, project numerator and denominator separately. For each proposed spend x and history (S,N,D), add xN/S and xD/S. Check 100 times the summed numerator against the limit times the summed denominator. With equal denominator yield per dollar a 90/10 split across 15% and 5% gives 14%. Keep any local restrictions. If exposure cannot be projected, hold for review. This release supplies signed projected counts for its aggregate booking menus. Use those exact legs. The divisible projection is a diagnostic here. A new account-only divisible mandate would require adding that linear inequality to the search and verifying integer-cent boundaries before authorizing spend.



### Feasibility and search

Use integer cents `x[a,s]` per placement and a nonnegative balance `U`. Enforce the following constraints on the complete plan.

```text
sum(x) + U = request budget
sum(x for a scope) <= its active scope cap
x[a,s] <= the applicable ad and scope clearance
sum(x for each named shared group) <= its current shared cap
x for a blocked placement = 0
fixed option z in {0,1} contributes exactly its signed line amounts
mutually exclusive options cannot be combined
```

Zero is a binding cap. A null cap adds no numeric ceiling of its own and grants no eligibility. Capacity is in fulfillment units. Enforce zero capacity immediately, respect a signed conversion or bundled quantity where given, and avoid converting units to dollars without evidence. Apply local capacity locally. Never net earlier historical spend against a budget already described as remaining.

1. Enforce hard exclusions, minimum evidence, approval predicates and local metric requirements. Keep account-level restrictions for the combined plan. Pruning an individually weak leg can destroy a valid bundle.
2. Enumerate legal subsets of fixed options including the empty choice. Check aggregate rates using summed numerators and denominators. Eliminate overlapping bookings and deduct each selected line from every applicable cap exactly once.
3. For the remaining divisible buys, fill in objective order when constraints are independent or nested upper bounds. With crossing group limits or coupled inequalities, solve the residual integer linear program using exact scaled coefficients, recording solver status and checking the returned amounts independently. Guard against coefficient overflow. Do not claim optimality for a timeout or an unsupported model.
4. Compare complete plans using the requested objective. On a genuine tie, follow explicit client preferences, then prefer lower spend for equal fixed benefit, then use stable scope and ad IDs. Record every binding limit and explain any positive balance. For continuous spend, describe the next feasible transfer of funds instead of inventing a unique runner-up.

**Two checks on the optimization model**

- In `case_82`, `ad-limit_490` and `ad-limit_491` clear $72 and $53. The request caps them together at $110. `ad-limit_492` was published on October 6 but applies October 10. Buying $72 of the more efficient ad leaves $38 for the second and $15 of the $125 budget unallocated.
- In `case_59`, the $135 reservations use historical spend of $1,024.20 each. The 220-outcome history projects **28** orders, since 29 would require a fraction more yield. At $6.30 less $0.55 per order that nets $26. The 160-outcome history projects 21 orders at $9.20 less $0.55, netting $46.65. Both pass the 8% cancellation ceiling. Ranking on historical volume would choose the wrong reservation.

## 4. Explain the decision and price the next test

### Keep a checkable alternative for every material choice

Store a compact decision record outside the submission CSV. Give each claim its exact operands, source IDs, rule, observed or projected status and dependent output fields. Keep the best feasible alternative from a different booking choice and, where useful, a higher apparent performer excluded by a rule. For a hold, identify the strongest blocked placement. This lets a reviewer challenge both overspending and unnecessary withholding.

**Worked counterfactual.** In `case_293` and `case_442`, Starbucks offers the same two standalone buys and a conflicting bundle. Seattle's current $62 ad cap and $80 scope cap accommodate $60. Boston's $64 scope cap accommodates $60.

| Legal option structure | Spend | Planned orders | Combined uninstalls | Seattle | Boston |
|---|---:|---:|---:|---:|---:|
| Seattle alone | $60 | 12 | 3/20 | 15% | — |
| Boston alone | $60 | 8 | 1/20 | — | 5% |
| Both standalone buys | $120 | 20 | 4/40 | 15% | 5% |
| Bundle only | $100 | 17 | 2/30 | 1/12 | 1/18 |
| Hold | $0 | 0 | Undefined | — | — |

The two standalone buys pass the account ceiling of 10% exactly. In `case_442`, the additional 12% ceiling per market excludes that combination. The bundle passes both checks and leaves $20. Each leg must remain attached to its signed option. A useful trace for the second decision would contain the following facts.

```text
sources       case_442, scope_293, scope_294, ad-limit_19
decision      bundle, Seattle $42 and Boston $58, 17 projected orders
alternative   both standalone buys, 20 projected orders, Seattle 3/20 > 12%
switch        raising only the local ceiling to 15% admits both buys
boundary      at 14.99% the combination still fails
```

Compute a switch point only when the inputs justify it. Re-solve at the boundary and just outside it with every other rule fixed. If another constraint still blocks the switch, state the additional condition. Keep counterfactual values separate from observed evidence. No paired case is an input to another case's decision.

### Proposed comparisons use the post-rollout balance

Run a short creative pass for each funded placement and its strongest measured same-scope rival. Cite the actual wording or served cue. Keep the delivered package unless evidence supports an edit. Treat a late demo or higher segment click rate as a test lead only. State which completed arms enter the rollout and how current clearance and outcomes constrain that choice.

Propose an unprompted randomized test when isolating a bundled treatment or a more efficient rival that missed the guardrail could change the choice. Hold the remaining factors fixed and require improvement on the primary with the secondary inside its limit after settlement. Defer tests for missing approvals and wait for a pending audit when it alone resolves the decision. Explicit prohibitions and conditional triggers take precedence.

Follow the requested trigger. Twenty questions condition a creative test on a settled zero. In `case_55` the final qualifying count is zero. In `case_83` it is still pending at cutoff. A dashboard placeholder cannot fire the trigger. An unapproved test cannot consume rollout money.

For a requested experiment, describe the actual control, one change, randomized assignment unit, audience, placement, offer, destination, CTA, equal exposure terms where applicable, and review window. Keep every non-varied factor fixed. State a switch rule on both metrics after settlement and the action for a tie or inconclusive result. Preserve any required creative cue.

- **Price.** Add both arm prices and one-time fees once, or use an explicitly all-in quote once. Compare against `U`. Check any separate allowance independently. Never subtract the proposed test from `U`.
- **Inventory.** Each arm must meet its own minimum distinct participants within the total roster. A daily rate cannot enlarge the roster. For mutually exclusive slots, compare complete feasible alternatives using the requested preference.
- **Time.** With day-zero starts and parallel arms, use `start + max(ceil(required / daily_rate) per arm) + review_days`. Respect stated start restrictions, separate reporting delays and inclusive deadlines. Distinguish the booking deadline from the requested result date.
- **Finding.** Report a requested design even when it fails feasibility. Identify the shortage, missed date or missing approval and the smallest supported remedy. A price can fit while enrollment fails.

In `case_50`, `ad-limit_10` clears $47 for New York. Chicago can use $68. The other New York option fails at 8/56 against 12%. From $166 the balance is $51. The test costs $22 × 2 + $6 = $50. The signed note explicitly says “18 assigned per arm per day”. Each arm needs 15 of its 34 available recipients. Both finish in one day. A shared rate of 18 total would take two days for 30 people and miss the deadline on February 1. January 28 plus one delivery day and two review days reaches January 31, the requested result date. **Report $51 unallocated** and $1 of test headroom. The January 30 booking deadline does not replace the January 31 result deadline.

## 5. Render the published contract

Every rationale must identify the qualifying event, objective, secondary metric, direction and limit, including full holds. Show the funded amount, exclusions, remaining balance and decision-changing evidence.

Use one writer for the **eight columns** in [dataset/output.csv](dataset/output.csv), in this order.

```text
case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale
```

Write UTF-8 with LF line endings, CSV quoting and compact single-line JSON. Each of the five JSON cells is an array of objects. Use `[]` for no entries, `null` for pending or undefined quantities, and numeric `0` for measured zero. Reject nonfinite numbers.

| Field | What the writer must preserve |
|---|---|
| `allocations_json` | Positive USD amounts by `ad_variant_id` and nested `scope.scope_id`. Combine repeated lines for the same funded pair while preserving bundle identity in the trace. |
| `decision_metrics_json` | Include alternatives that affect the decision. Give both metrics a name, value, unit and status, plus secondary operator, limit and `meets_limit`. Include counts, spend, bounds and forecasts where relevant. |
| `creative_recommendations_json` | Ad ID or null, element, proposed change and precise supporting reference. Distinguish production requirements from later experiments. |
| `comparisons_json` | String arrays for `arms`, `varied` and `held_fixed`. Use `analyzed` with recorded IDs and a finding, or `proposed` with null comparison ID and a decision rule. Both can occur together. |
| `evidence_refs_json` | Real `source_id` and claim-specific `detail`. Cite the case for terms in the question and the actual report, scope, ad, limit, comparison or segment IDs for their contributions. |

For priced proposals include `estimated_cost_usd`, `available_for_test_usd` and `fits_budget`. Include `fits_deadline` only when a result deadline is given. Include sample sizes and timing when material. Write the rationale from verified claims in client language. Name the funded placement, the decisive tradeoff, any remaining budget and what would change the decision. Keep internal explanations and diagnostic fields in the trace.

## 6. Evaluate the whole agent independently

Reopen the raw tables with independent SQL, verify the exact retrieved brief text against its campaign ID, and reconstruct prices, audit bounds, enrollment rates and menu options with a separate clause parser. Compare the emitted CSV with per-row digests and re-enumerate feasible vertices or discrete choices. Compare paired plans by actual placement attributes, never opaque scope IDs. The visual validator and frozen observations are shared, so checks of identity and timestamps cannot independently certify interpretation. Refer disputed visual cues, unsupported prose and unresolved causal claims to review. Report numerical certificates separately from semantic verdicts.

Implement the evaluator alongside the first working agent slice. Give it the raw release, run manifest, per-case traces and parsed output. It may share the published schema and raw input readers. Give it independent queries, arithmetic and decision checks. It must not accept the planner's filtered candidate list, rule extraction, evidence IDs or “passed” flags as truth.

### Evidence, reasoning and decision checks

| Review | Independent check | Failure the check should expose |
|---|---|---|
| Evidence | Rebuild reachable deliveries, named references, required comparisons, visible candidate reports and active limits. Compare them with retrieval events and cited leaves. | A relevant eligible ad was never retrieved, a future result influenced a choice, or a valid ID supports the wrong claim. |
| Reasoning | Recompute metrics from counts and spend. Re-read decisive clauses, compare assignment and media evidence, reproduce price, inventory and dates. Map each requested deliverable to an output field. | Arithmetic is right for the wrong event, a required test was skipped, or the explanation credits an isolated element without support. |
| Decision | Reconcile cents and enforce the entire rule set on the emitted plan. Independently enumerate discrete choices. Check divisible allocations for feasible unused capacity and improving exchanges, using an independent exact solver for coupled cases. | An eligible but weaker option won, a bundle was split, a cheaper valid alternative was overlooked, or a zero-spend policy passed all safety checks. |

For ordinary divisible cases, verify that no lower-ranked line receives spend while a better line can accept a legal transfer, and that idle capacity cannot improve the selected objective under the requested coverage. Under crossing constraints, checking one transfer is insufficient. Compare to an independently optimized objective. Treat tied optima as equivalent unless the client specifies a preference.

For semantic claims, require an inspectable source span, image region or playback interval and review the underlying evidence independently of the generator's description. Record disagreements and unresolved observations. Matching a hash or timestamp establishes identity or location only. An unresolved decisive visual claim cannot receive an automatic pass.

### Evaluate changes as well as individual answers

After all cases are solved independently, group requests by all CSV fields except `case_id`. Compare both members of each of the 171 repeated pairs using semantic differences in evidence, constraints and outcomes. Normalize local IDs before comparison. Identical text alone implies neither a required switch nor an identical decision. The case IDs and worked figures in this document are review examples only. Never branch on them or embed example allocations in the agent or evaluator.

For each pair, ask which change mattered, which should have been inert and whether the cited reasons explain the observed response. Where several facts changed, isolate one using a development-only copy of the relevant fact set. Recompute dependent counts and eligibility consistently. Never transfer realized performance across cases or mutate the supplied files.

| Development probe | Expected behavior |
|---|---|
| Hide a post-cutoff revision, shuffle source order, or rename opaque IDs consistently | No change in economic decision or claim strength after normalization, except permitted tie-breaking. |
| Replace an applicable signed report with a later pending audit under a latest-snapshot rule | No fallback to a superseded pass. The reason identifies the unresolved audit. |
| Compare `case_100` and `case_195` | Identical requests, but the better Northeast placement's current cap changes from $95 to $60. With $90 available in the Midwest, the second plan must leave at least $10. |
| Change only the CTA alongside a translated caption | Withdraw translation-only credit. The observed arm outcomes can remain unchanged. |
| Compare `case_433` and `case_459` | The accelerated slot needs 16 per arm. A roster of 17 permits it, 13 cannot. The 24-person standard slot completes February 26, after February 25. |
| Insert a plausible but wrong citation, duplicate spend, or remove a required comparison in a disposable output copy | The evaluator rejects each defect for the intended reason. |

### Measure the contribution of each component

Develop on the 37 worked examples, including `case_01` for mixed comparisons, `case_12` for value per dollar, `case_35` for zero capacity and `case_636`/`case_637` for affordable and unaffordable tests. Compare semantics, counts and accepted alternatives instead of matching prose byte for byte. Keep closely related examples together when reserving a review subset. Document any examples used for tuning.

Compare the complete pipeline with a simple eligible-placement ranking and then disable one feature at a time on development fixtures. Measure whether revision handling, creative inspection and alternative search catch distinct errors. Report counts and denominators for hard violations, missed required outputs, unsupported claims, dominated plans, unexplained holds, detected injected faults, unresolved reviews, model calls and cost. Break down results by decision type. Label rule-based checks, manual judgments and sample agreement separately. There is no basis for inferring a hidden challenge score from these measures.

Give every scored case one verdict in `evaluation/evaluation.md`, with evidence, reasoning and decision results, the decisive source or discrepancy and a trace pointer. Use internal `PASS`, `FAIL` and `REVIEW` statuses. Failures take precedence. Preserve unresolved findings explicitly. Never use an aggregate pass rate to hide a missing case.

## 7. What to keep from the 14 proposed architectures

Use each idea where it solves a demonstrated failure. The choices below are engineering judgments for this release.

| Proposed approach | Implementation choice | Reason and limit |
|---|---|---|
| Operations research compiler | Compile quotes, caps and exclusivity into a small optimization model. | Enumeration exposes every fixed alternative. Use integer optimization only for genuine coupling. |
| Bitemporal graph and Datalog | Keep dated facts, explicit rules and links from claims to sources in Python and SQLite. | Publication and applicability differ. A separate graph service adds little at this size. |
| Bayesian twins and value of information | Use exact bounds where the request supplies them. Reserve posteriors for a calibrated forecast with documented priors. | Independent cases cannot update a shared campaign posterior. A specified worst-case rule has no probability threshold. |
| Code as plan | Compile clauses into a restricted set of typed operations and replay them. | An interpreter for known operations makes the same rule auditable across requests without executing generated scripts. |
| Advocate and prosecutor | Challenge the winner with the strongest feasible competitor and challenge rejected options with the specific rule that excluded them. | Every objection needs a source or an explicit review outcome. Extra conversational rounds alone provide no independent check. |
| Verifier-guided search | Enumerate small discrete sets, pruning only violations that further choices cannot repair. | An account-level rate can improve after adding a leg. Beam pruning could lose the winner. |
| Cascading routing | Run numeric work locally and request targeted interpretation when it could affect a decision or a required answer. | Audit missed escalations on a stratified sample. Count calls and retries. |
| Causal graphs and transportability | Check assignment integrity, actual differences and benchmark compatibility. | A matching checklist can rule out an attribution. It cannot establish absence of unmeasured confounding. |
| Creative AST diffing | Compare ordered copy, CTA, image cards and timed scenes. Link edits to concrete coordinates. | One textual difference alone cannot prove isolation. The served cut and audience also matter. |
| Budget auction and real options | Compare marginal yield, residual room and the displaced opportunity. Price tests from signed terms. | Financial option pricing would require payoff and volatility inputs the release does not establish. |
| Proof-carrying plans | Require evidence references and constraint results at construction, then replay the serialized result independently. | Runtime checks cover explicit predicates. They cannot certify a subjective reading of an image. |
| Sensitivity analysis | Re-solve on both sides of a stated decision boundary. | A local break-even number can mislead if another restriction still binds. |
| Control barriers and lag | Track unresolved outcomes and conservative bounds separately from confirmed results. | These are dated snapshots. The release supplies no response dynamics for a feedback controller. |
| Case-based reasoning | Use worked samples for fixtures and repeated requests for differential review. | Copying allocations or conclusions across similar questions would erase precisely the differences being assessed. |

## 8. Build sequence and release criteria

Keep implementation under `code/`. Proposed module names and commands below describe future work.

| Order | Deliverable | Review before expanding |
|---|---|---|
| 1 | `main.py`, `contracts.py`, `evidence.py`, `writer.py` and `evaluation/main.py` | Take one worked request from read-only tools to a parsed plan, trace and independent verdict. Demonstrate failure on a wrong source and a wrong budget. |
| 2 | `rules.py`, `metrics.py` and a separate evaluator query path | Reconcile revisions, exact denominators, zero versus pending, floors, scope eligibility and dated terms. Produce a report of unparsed clauses. |
| 3 | `allocator.py` and `experiments.py` | Cover all three objectives, shared caps, bundles, positive contribution, roster limits and separate test dates. Trace the strongest excluded and feasible alternatives. |
| 4 | `creative.py` and `comparisons.py` | Demonstrate ordered media, clipped windows, creative approvals, arm pooling, confounding and benchmark rejection. Resolve any earlier provisional allocation through these checks before release. |
| 5 | `evaluation/`, run manifest, `run/traces/` and solution README | Evaluate all 500 emitted records, review the repeated pairs and exceptions, account for cost and reproduce from a clean archive. |

Expose `plan_case(request, tools)` and `run(dataset, output, run_dir)`. Have the CLI call the same API used to produce the submitted file. From the checkout root the intended interface is

```powershell
python code/main.py --dataset dataset --output output.csv --run-dir code/run
python code/evaluation/main.py --dataset dataset --output output.csv --run-dir code/run
```

Log the evidence calls, source selections and exclusions, governing clauses, calculations, alternatives, verification results, model usage and emitted row digest per case. Bind traces, evaluator verdicts and output to one run ID with input, code, configuration, model and prompt versions. Record the actual code digest even when the Git revision has local changes. Keep the trace focused on observable actions and evidence.

### Reproduction and handoff

- Keep a local cache for immutable brief parsing and asset observations keyed by inputs and extraction settings. Recompute case-specific approvals, metrics and decisions. For model-backed extraction, record the provider, model, prompt version, evidence span and validation result. Bound retries, flag failures and document residual nondeterminism. If replay uses a frozen derived index, package the necessary derived data with its provenance and rebuild instructions, excluding raw media.
- In `evaluation/usage_report.md` report actual provider and model names, calls, input and output tokens, total tokens, estimated cost and pricing assumptions by model and overall. Divide full-run totals by the number of requests, including those with no calls. Distinguish precomputation, recorded cache hits, generation, evaluation and development costs. Disclose model work used to build a reused index even if replay adds zero calls. Never substitute zero for unmeasured usage.
- Check the parsed CSV against the exact eight-field header and the scored ID set. Require 500 unique rows, 500 matching traces and one reasoned verdict per case. Require zero unexplained hard violations before declaring readiness. Investigate unresolved reviews and report limitations. Correct the implementation and rerun through its API. Never patch rows, fill missing answers or edit the generated file.
- Follow [SUBMISSION.md](SUBMISSION.md) to stage `code.zip` with runnable source at the archive root, dependencies, prompts, configuration templates, solution README, scored run traces and both evaluation reports. Exclude raw inputs, private configuration, caches and generated submissions. Extract to a fresh directory and reproduce with the supplied inputs. Keep the generated `output.csv` at the repository root.
- Follow [AGENTS.md](AGENTS.md) for the append-only UTF-8 LF `log.txt` and [trace instructions](agent_trace_instructions.md) for the finished development sessions. Record omissions and redactions. Place `log.txt` and `agent-trace.zip` directly inside `chat_transcript.zip`. Keep development traces separate from scored traces. Keep transcripts and generated submission files out of version control.
