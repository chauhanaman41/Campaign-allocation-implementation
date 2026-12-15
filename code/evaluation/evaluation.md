# Evaluation report

Run b954fa86-8b09-4c4e-be77-0164edb950b3. 500 cases. {'PASS': 261, 'REVIEW': 239}

Independent numeric/provenance/optimality checks: 500/500 cases verified optimal; 171 repeated request pairs analyzed (161 differ after normalizing scope IDs to placement dimensions).

REVIEW is not a pass. Numerical and structural checks cannot certify semantic completeness.

## case_36 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 2 placements and 12 citations. Rollout: ad_09 in scope_1379 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly calculates net value using signed contribution ($22 for ad_09, $25 for ad_11) and selects ad_09 for higher total net value ($4819.36).

## case_37 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_98 in scope_655 USD 65.0, ad_98 in scope_656 USD 35.0. Balance USD 30.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_38 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_67 in scope_329 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_41 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_147 in scope_140 USD 135.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_43 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_41 in scope_333 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_41) and allocates the requested budget within the specified limits.

## case_44 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 2 placements and 12 citations. Rollout: ad_50 in scope_1380 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_46 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_58 in scope_1082 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Evaluates reference delivery as non-authoritative while funding eligible scope_1082 based on concrete performance metrics.

## case_47 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_162 in scope_177 USD 135.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated from other factors and retains the better-performing arm.

## case_48 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_160 in scope_173 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_160 as the optimal choice based on performance and allocates the budget accordingly.

## case_49 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_72 in scope_666 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds eligible ad_72 in scope_666 matching cost and secondary criteria.

## case_50 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_01 in scope_287 USD 47.0, ad_05 in scope_288 USD 68.0. Balance USD 51.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The test is feasible, fits the budget, and meets the deadline. The rationale correctly identifies the secondary metric failure for ad_05 and allocates budget to the efficient ad_01.

## case_52 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 26 citations. Rollout: ad_71 in scope_191 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The allocation properly funds eligible ad_71 in scope_191 respecting placement rules, limits, and performance data.

## case_54 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_41 in scope_336 USD 150.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_41) and adheres to the signed booking constraints.

## case_55 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_47 in scope_338 USD 60.0. Balance USD 60.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The decision correctly holds the ineligible/unconfirmed variants and allocates the remaining budget to the only confirmed efficient variant.

## case_57 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_28 in scope_1085 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Treats reference delivery as descriptive, avoids transferring incompatible metrics, and selects the optimal eligible Dallas-Fort Worth placement.

## case_58 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 25 citations. Rollout: ad_131 in scope_241 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- ad_184/scope_241: pooling needs assignment reconciliation
- Gemini text audit PASS - Sandbox publication check status and cross-delivery uniqueness constraints properly handled.

## case_59 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_101 in scope_340 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_101) that meets the secondary metric limit.

## case_60 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_71 in scope_343 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient eligible placement and adheres to the budget and secondary metric constraints.

## case_61 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_64 in scope_1087 USD 140.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_64 as the approved creative and allocates the budget accordingly while holding ineligible or unapproved ads.

## case_62 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_136 in scope_675 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies the budget constraints and uses the most efficient available capacity (ad_136) while adhering to the secondary metric limit.

## case_63 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_28 in scope_345 USD 131.0. Balance USD 14.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Correctly follows the signed indivisible booking quote rules and selects the maximum confirmed outcome option meeting failure rate limits.

## case_64 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_132 in scope_1089 USD 120.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Placement approval requirements and creative clearance restrictions accurately enforced.

## case_65 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_58 in scope_347 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_58) and adheres to the budget and eligibility constraints.

## case_67 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_124 in scope_349 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_68 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_92 in scope_1092 USD 125.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Reference scope is properly excluded from rollout funding and valid client scope is funded.

## case_70 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_92 in scope_351 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The decision correctly allocates the budget to the most efficient ad variant (ad_92) while meeting the outcome threshold and secondary metric requirements.

## case_71 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_200 in scope_1094 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated due to concurrent changes in served intervals, and it appropriately retains the better-performing arm.

## case_72 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_85 in scope_1097 USD 120.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Reference data is correctly identified as descriptive and the allocation follows client-specific eligible records.

## case_73 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_135 in scope_1100 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_74 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_127 in scope_352 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_127 as the eligible ad for funding in the Northeast and confirms the budget allocation.

## case_75 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_54 in scope_1102 USD 130.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_54 as the compliant creative and allocates the budget while holding non-compliant options.

## case_76 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_23 in scope_353 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_77 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_158 in scope_167 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and allocates the full budget to it while respecting eligibility.

## case_78 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_219 in scope_1104 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_219) and adheres to the budget and eligibility constraints.

## case_80 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_178 in scope_221 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Ad_178 variant in US Eastern meets eligibility and misrouting limit with the most efficient outcome cost.

## case_81 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_123 in scope_355 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_82 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_135 in scope_1381 USD 72.0, ad_136 in scope_1382 USD 38.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly follows the budget and efficiency requirements, and the proposed test is well-defined and aligned with the creative question.

## case_83 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_76 in scope_356 USD 77.0. Balance USD 78.0.
- Gemini text audit PASS - Correctly allocated budget using settled qualifying outcomes while holding unresolved and ineligible scopes.

## case_85 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_97 in scope_213 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_86 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_208 in scope_1106 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_208 as the eligible ad for funding in the Northeast and holds other ineligible ads.

## case_87 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_12 in scope_360 USD 65.0. Balance USD 65.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_88 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_01 in scope_289 USD 81.0, ad_05 in scope_290 USD 68.0. Balance USD 17.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout and test.

## case_89 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_33 in scope_154 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - Properly reviews A/B test results, withholding un-settled secondary metrics while allocating valid rollout spend.

## case_90 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 6 placements and 30 citations. Rollout: ad_09 in scope_683 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Target fulfillment definitions, secondary metrics, and audience scopes satisfy campaign conditions.

## case_91 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_58 in scope_313 USD 83.0, ad_61 in scope_314 USD 64.0. Balance USD 27.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Correctly allocates rollout to eligible scopes and flags proposed test slot as exceeding the remaining unallocated budget.

## case_93 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_214 in scope_1108 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the creative clearance issue for ad_215 and respects the budget and secondary metric constraints.

## case_94 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_71 in scope_692 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds eligible ad_71 in scope_692 meeting all primary and secondary conditions.

## case_99 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_67 in scope_1111 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds eligible ad_67 in scope_1111 matching primary and secondary thresholds while treating reference extract as descriptive.

## case_100 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_127 in scope_1383 USD 95.0, ad_128 in scope_1384 USD 65.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_127 and ad_128 as the eligible ads for funding in their respective markets and confirms the budget allocation.

## case_101 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_102 in scope_1113 USD 135.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_102) that meets the secondary metric limit.

## case_102 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_13 in scope_361 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_103 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_55 in scope_1115 USD 108.0. Balance USD 22.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_55 as the compliant creative and allocates the budget within the approved limits.

## case_106 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_117 in scope_1118 USD 150.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Appropriately treats reference delivery as descriptive and funds eligible client placement within budget.

## case_107 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_156 in scope_160 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_156) and adheres to the budget and eligibility constraints.

## case_109 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_61 in scope_366 USD 67.0. Balance USD 68.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the only eligible ad with confirmed outcomes and adheres to the budget constraints.

## case_111 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_140 in scope_370 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_140 as the most efficient eligible creative meeting the secondary metric limit of 12% in the Northeast region.

## case_112 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_172 in scope_204 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_113 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_58 in scope_311 USD 45.0, ad_61 in scope_312 USD 64.0. Balance USD 65.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget to the most efficient eligible placements and identifies the secondary metric failure for ad_61 in US Eastern.

## case_114 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_81 in scope_372 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_115 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_09 in scope_704 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the efficient creative (ad_09) and allocates the budget to the eligible Twin Cities scope.

## case_116 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_72 in scope_373 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient eligible placement and adheres to the budget and secondary metric constraints.

## case_117 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_21 in scope_706 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Gift claim rules, eligibility scopes, and rejection rate limits are properly met.

## case_118 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_38 in scope_376 USD 77.0. Balance USD 78.0.
- Gemini text audit PASS - The rationale correctly identifies the unresolved qualifying outcome for ad_37 and respects the budget and secondary metric constraints.

## case_119 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_55 in scope_377 USD 65.0. Balance USD 65.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_55 as the only option with confirmed outcomes and allocates the budget accordingly.

## case_121 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_92 in scope_319 USD 52.0, ad_93 in scope_320 USD 70.0. Balance USD 62.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The decision correctly allocates the budget to the most efficient ad variants (ad_92 and ad_93) while respecting the secondary metric limits.

## case_122 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_102 in scope_325 USD 68.0, ad_101 in scope_326 USD 71.0. Balance USD 37.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Allocations respect efficiency, eligibility caps, and secondary failure limit constraints.

## case_123 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_176 in scope_217 USD 135.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_176) that meets the secondary metric limit.

## case_124 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_114 in scope_381 USD 72.0. Balance USD 73.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the qualifying outcome status and adheres to the decision rule to hold ad_113 due to zero confirmed outcomes.

## case_126 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_199 in scope_1120 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the approved creative and adheres to the decision rule based on placement results and current limits.

## case_127 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_196 in scope_1122 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - Correctly evaluates trial arms, respects creative clearance restrictions, and selects the compliant unpriced creative.

## case_128 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_09 in scope_133 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies that the secondary metric for the treatment (ad_145) is unresolved and retains the control (ad_09) in the rollout.

## case_129 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_25 in scope_383 USD 70.0. Balance USD 70.0.
- Gemini text audit PASS - The rationale correctly identifies that ad_24 has unresolved outcomes and ad_25 is the only eligible option for the current budget.

## case_131 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 23 citations. Rollout: ad_09 in scope_1125 USD 125.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Peer recommendations, reference review status, and allocation constraints match campaign targets.

## case_132 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_09 in scope_1127 USD 125.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Goal met. Ad_09 is eligible and meets placement requirements. Ad_11 failed creative clearance. Ad_145 is ineligible.

## case_133 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_54 in scope_1130 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - Allocates within eligible scope_1130 for cost per outcome achieving valid primary metrics and secondary no-show rates below the limit.

## case_134 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_148 in scope_142 USD 135.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_135 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_61 in scope_384 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_61) and adheres to the budget and eligibility constraints.

## case_138 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_21 in scope_295 USD 58.0, ad_23 in scope_296 USD 77.0. Balance USD 46.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_139 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_42 in scope_386 USD 80.0. Balance USD 80.0.
- Gemini text audit PASS - The rationale correctly identifies the only eligible ad variant (ad_42) and adheres to the budget constraints.

## case_140 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_113 in scope_1133 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Ad_113 in Northeast funded per efficiency; reference delivery is descriptive and does not support rollout.

## case_141 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_101 in scope_387 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_101) that meets the secondary metric limit.

## case_142 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_127 in scope_1136 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Treats reference delivery as descriptive and allocates correctly within eligible scope.

## case_143 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_113 in scope_1385 USD 82.0, ad_114 in scope_1386 USD 63.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the rollout capacity and adheres to the decision rule based on efficiency.

## case_145 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_92 in scope_389 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_92) based on net value and adheres to the budget and eligibility constraints.

## case_147 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_55 in scope_391 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Ad_55 is the most efficient eligible creative in the Northeast that meets the secondary metric limit of 20%.

## case_148 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_47 in scope_722 USD 60.0. Balance USD 60.0.
- Gemini text audit PASS - The decision correctly identifies the eligible market and allocates the budget to the efficient variant while holding the ineligible one.

## case_149 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_131 in scope_393 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient ad variant (ad_131) and adheres to the budget and secondary metric constraints.

## case_150 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_50 in scope_723 USD 62.0, ad_51 in scope_724 USD 35.0. Balance USD 28.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variants and respects the budget and eligibility constraints.

## case_151 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_124 in scope_394 USD 155.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_152 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_33 in scope_1139 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly rejects incompatible reference delivery and bases spend decisions on verified client placement records.

## case_153 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_54 in scope_309 USD 80.0, ad_55 in scope_310 USD 73.0. Balance USD 43.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Allocates rollout across eligible scopes within caps and correctly finds test slot exceeds remaining budget.

## case_155 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_123 in scope_398 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_156 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_09 in scope_725 USD 62.0, ad_11 in scope_726 USD 35.0. Balance USD 28.0.
- Gemini text audit PASS - Goal met. Ad_09 and Ad_11 are eligible and within secondary metric limits. Allocation respects budget and capacity.

## case_157 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_98 in scope_1141 USD 130.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_158 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 2 placements and 12 citations. Rollout: ad_123 in scope_1387 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_160 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_21 in scope_1144 USD 135.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Reference data properly categorized as descriptive; primary and secondary metrics correctly evaluated.

## case_161 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_92 in scope_208 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_92) and adheres to the budget and eligibility constraints.

## case_162 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_75 in scope_1146 USD 155.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Accurately selected the approved ad variant meeting creative clearance rules and excluded unapproved variants.

## case_164 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_01 in scope_400 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the ineligible Toronto scope and allocates the remaining budget to the efficient New York City ad_01.

## case_165 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_135 in scope_1388 USD 72.0, ad_136 in scope_1389 USD 53.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation is consistent with the budget and efficiency goals, and the proposed test is appropriately scoped.

## case_166 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_179 in scope_223 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the rollout impact and adheres to the decision rule based on placement results.

## case_168 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_29 in scope_404 USD 72.0. Balance USD 73.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Appropriately notes a settled count of zero for ad_28, triggers the conditional follow-up test recommendation, and allocates to ad_29.

## case_169 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_47 in scope_733 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_170 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_107 in scope_1149 USD 140.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Ad_107 in US Eastern meets eligibility and secondary limit; reference data is correctly treated as descriptive.

## case_171 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 18 citations. Rollout: hold. Balance USD 145.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_172 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_76 in scope_406 USD 77.0. Balance USD 78.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Properly allocated budget to the valid active scope and held scopes with zero confirmed qualifying outcomes.

## case_173 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_68 in scope_736 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation properly funds eligible ad_68 in scope_736 adhering to cost and cancellation rate limits.

## case_175 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_140 in scope_742 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_176 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_41 in scope_1154 USD 160.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_177 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_50 in scope_408 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_178 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_46 in scope_744 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_179 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_09 in scope_409 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Goal met. Ad_09 is eligible and within secondary metric limits. Ad_09 in Chicago is ineligible.

## case_180 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_50 in scope_411 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_182 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_54 in scope_307 USD 60.0, ad_55 in scope_308 USD 73.0. Balance USD 63.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The proposed test fits within the available budget, and the rollout allocations correctly prioritize efficient, compliant placements.

## case_183 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 6 placements and 30 citations. Rollout: ad_50 in scope_749 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Allocates to eligible scope_749 targeting net contribution with confirmed outcomes and valid secondary delivery rates below threshold.

## case_184 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_169 in scope_196 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Correctly evaluated the complete delivered treatments and assigned rollout based on verified performance.

## case_188 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_34 in scope_1156 USD 118.0. Balance USD 32.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_189 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_139 in scope_415 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_139 as the most efficient eligible creative meeting the secondary metric limit of 82% in the Northeast region.

## case_190 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_102 in scope_1159 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Reference extract correctly reviewed as descriptive and rollout restricted to eligible scope.

## case_191 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_118 in scope_757 USD 75.0. Balance USD 75.0.
- Gemini text audit PASS - The allocation correctly identifies the budget constraint and the need to fund the efficient Florida placement while holding the California placement due to lack of capacity.

## case_192 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_201 in scope_1161 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated due to concurrent changes in served intervals, and it appropriately retains the better-performing arm.

## case_193 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_102 in scope_1164 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Proper recognition of reference delivery limitations and correct placement allocation.

## case_195 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_127 in scope_1390 USD 60.0, ad_128 in scope_1391 USD 90.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Properly accounts for spend clearance limits and evaluates proposed creative test.

## case_196 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_170 in scope_198 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_197 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_76 in scope_417 USD 142.0. Balance USD 13.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Accurately calculated projected outcomes using the signed booking quote and secondary eligibility rates.

## case_198 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_81 in scope_1167 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_199 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_51 in scope_419 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_200 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_81 in scope_200 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the secondary metric issue for the treatment arm and adheres to the primary metric and substitution rate constraints for the rollout.

## case_201 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_41 in scope_760 USD 80.0, ad_42 in scope_761 USD 35.0. Balance USD 45.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variants (ad_41 in CA, ad_42 in TX) and adheres to the budget constraints.

## case_202 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_09 in scope_421 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Goal met. Ad_09 is eligible and within secondary metric limits. Ad_09 in Monterrey is ineligible.

## case_205 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_63 in scope_1392 USD 85.0, ad_64 in scope_1393 USD 55.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation follows the efficiency of the approved ads and correctly holds the ad that failed the secondary metric limit.

## case_207 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_131 in scope_1394 USD 70.0, ad_132 in scope_1395 USD 35.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation is consistent with the provided budget and efficiency metrics, and the test proposal addresses the client's creative question.

## case_208 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_28 in scope_766 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Allocates eligible budget to ad_28 in Dallas-Fort Worth based on lowest cost per outcome and verified secondary rate meeting the required threshold.

## case_209 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_55 in scope_425 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Ad_55 is the only Northeast ad meeting the secondary metric requirement of >= 80% target company share.

## case_210 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_136 in scope_427 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies the pending status of the primary metric for ad_135 and allocates budget to the only viable option (ad_136).

## case_211 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 6 placements and 30 citations. Rollout: ad_51 in scope_770 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Selects eligible scope_770 meeting net contribution goals and keeping secondary late gift delivery rates under the maximum limit.

## case_212 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_123 in scope_772 USD 77.0, ad_124 in scope_773 USD 35.0. Balance USD 43.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_213 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_58 in scope_774 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Follows campaign criteria by funding eligible scope_774 with efficient delivery achieving valid primary and secondary rates.

## case_214 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_86 in scope_778 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Allocation correctly prioritizes eligible regional placement within budget and meets all constraints.

## case_215 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_82 in scope_781 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_216 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_195 in scope_1169 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_195) and adheres to the budget constraints.

## case_217 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_131 in scope_1172 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Reference delivery correctly evaluated as descriptive and non-authorizing for rollout spend.

## case_218 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_81 in scope_429 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient eligible placement and adheres to the substitution rate limit.

## case_219 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 24 citations. Rollout: ad_13 in scope_137 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Attribution windows, uninstall rate limits, and trial comparisons align with brief and delivery reports.

## case_221 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_139 in scope_1396 USD 75.0, ad_140 in scope_1397 USD 40.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates the remaining budget based on efficiency and meets the secondary metric limit of 12%.

## case_222 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_50 in scope_171 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_224 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_97 in scope_1398 USD 45.0, ad_98 in scope_1399 USD 75.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_225 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 14 citations. Rollout: ad_71 in scope_432 USD 75.0. Balance USD 75.0.
- Gemini text audit PASS - The decision correctly prioritizes the proven ad variant and respects the budget and secondary metric limits.

## case_226 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_76 in scope_433 USD 155.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Correctly funded the eligible variant meeting all constraints and held variants exceeding the dealer no-show limit.

## case_227 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_124 in scope_435 USD 77.0. Balance USD 78.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_228 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_198 in scope_1174 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the approved creative and adheres to the decision rule based on placement results.

## case_229 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_21 in scope_1177 USD 135.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Allocations, eligibility filters, and metric calculations strictly adhere to campaign instructions.

## case_231 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_25 in scope_438 USD 140.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies that ad_24 fails the secondary metric and ad_25 is the only compliant option for the current budget.

## case_232 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_101 in scope_440 USD 67.0. Balance USD 68.0.
- Gemini text audit PASS - Pending outcome status correctly handled, preventing premature rollout on un-settled data.

## case_233 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_28 in scope_301 USD 96.0, ad_29 in scope_302 USD 75.0. Balance USD 44.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Correctly funds available rollout placements using mature evidence, evaluates tests against budget and criteria, and appropriately leaves unallocated balance.

## case_234 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_114 in scope_788 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Ad_114 in Northeast desktop scope provides the most efficient qualified delivery and meets secondary limits.

## case_235 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_55 in scope_442 USD 65.0. Balance USD 65.0.
- Gemini text audit PASS - The rationale correctly identifies that ad_54 has unresolved qualifying outcomes, preventing a commitment, and allocates the remaining budget to the only compliant, performing ad.

## case_236 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 24 citations. Rollout: ad_13 in scope_1179 USD 105.0. Balance USD 25.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_237 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_23 in scope_1181 USD 135.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_238 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_97 in scope_444 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_240 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_135 in scope_1184 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_241 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_211 in scope_1186 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies that ad_210 fails creative clearance and ad_211 is the only compliant option for the current budget.

## case_242 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_97 in scope_1188 USD 130.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_243 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_123 in scope_447 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_244 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_150 in scope_146 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies that ad_150 is the most efficient option and adheres to the budget constraints.

## case_245 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_33 in scope_449 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_246 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_206 in scope_1190 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The analysis correctly identifies the creative clearance issues and proposes a valid follow-up test based on segment performance.

## case_247 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_132 in scope_451 USD 107.0. Balance USD 13.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly identifies the most efficient block based on the requested projection formula and budget constraints.

## case_249 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 41 citations. Rollout: ad_192 in scope_792 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_250 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_161 in scope_175 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated from CTA changes and retains the better-performing arm.

## case_251 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_183 in scope_235 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - Analyzed A/B test results without overgeneralizing and allocated according to limits.

## case_253 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_67 in scope_453 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_254 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_128 in scope_454 USD 80.0. Balance USD 80.0.
- Gemini text audit PASS - Followed rule requiring at least 11 confirmed outcomes before funding unproven options, leaving remainder unallocated.

## case_255 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_61 in scope_798 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Selects efficient eligible scope_798 matching objective and constraints while restricting ineligible placements.

## case_256 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_86 in scope_800 USD 60.0, ad_86 in scope_801 USD 35.0. Balance USD 25.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_257 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_63 in scope_1192 USD 140.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_63 as the approved creative and allocates the budget while holding the unapproved ad_64.

## case_258 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_108 in scope_802 USD 70.0, ad_108 in scope_803 USD 35.0. Balance USD 35.0.
- Gemini text audit PASS - Ad_108 funded in approved US Eastern and Pacific segments based on efficiency and valid delivery records.

## case_260 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_47 in scope_457 USD 60.0. Balance USD 60.0.
- Gemini text audit PASS - The decision correctly holds the unresolved variant and allocates the budget to the only confirmed efficient variant.

## case_261 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_05 in scope_804 USD 60.0, ad_05 in scope_805 USD 35.0. Balance USD 25.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient creative (ad_05) and allocates budget to both approved markets based on performance.

## case_263 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_61 in scope_459 USD 67.0. Balance USD 68.0.
- Gemini text audit PASS - The rationale correctly identifies the only eligible ad with confirmed outcomes and adheres to the budget constraints.

## case_264 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_24 in scope_1400 USD 80.0, ad_25 in scope_1401 USD 60.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates the budget based on historical efficiency and adheres to the budget constraints.

## case_265 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_33 in scope_808 USD 75.0, ad_34 in scope_809 USD 35.0. Balance USD 40.0.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_33 and ad_34, respects the budget, and addresses the secondary metric limit.

## case_266 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_54 in scope_810 USD 65.0, ad_55 in scope_811 USD 35.0. Balance USD 30.0.
- Gemini text audit PASS - Allocations are correctly based on efficiency and compliance with the secondary metric limit in the approved markets.

## case_267 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_47 in scope_1194 USD 120.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The decision correctly identifies the creative clearance issue and allocates the budget to the only approved efficient variant.

## case_268 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_202 in scope_1196 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_202 as the most efficient eligible creative meeting the secondary metric limit of 12% in the Northeast region.

## case_270 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_102 in scope_812 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Ad_102 in Los Angeles is eligible, meets secondary cancellation rate limit, and yields the lowest cost per outcome.

## case_272 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_11 in scope_463 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Goal met. Ad_11 is eligible and within secondary metric limits. Ad_09 in Monterrey is ineligible.

## case_273 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 4 placements and 22 citations. Rollout: ad_50 in scope_1199 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly treats reference delivery_2128 as descriptive without matching outcome streams and funds eligible scope_1199 meeting primary and secondary limits.

## case_274 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_01 in scope_1202 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - All metrics, constraints, eligibility checks, and reference reviews match campaign definitions and recorded data accurately.

## case_275 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_76 in scope_257 USD 130.0. Balance USD 25.0.
- Gemini text audit PASS - Properly allocated rollout budget to the valid compliant variant and held the variant violating the secondary limit.

## case_276 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 18 citations. Rollout: ad_46 in scope_1204 USD 120.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The decision correctly identifies the approved variants and allocates the budget to the most efficient one.

## case_277 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_139 in scope_1207 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_281 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_136 in scope_469 USD 62.0. Balance USD 63.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the lack of qualifying outcomes for ad_135 and allocates budget to the only viable option (ad_136).

## case_282 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_34 in scope_471 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the net value objective, applies the incentive cost, and respects the budget and eligibility constraints.

## case_283 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_41 in scope_1210 USD 160.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_285 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 4 placements and 21 citations. Rollout: ad_123 in scope_1213 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Properly treats reference delivery as descriptive and targets valid eligible scope.

## case_287 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_72 in scope_1216 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation properly funds eligible ad_72 in scope_1216 while appropriately treating reference data as descriptive.

## case_288 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_28 in scope_1220 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly identifies reference delivery as descriptive/incompatible, using client's own eligible placement records for allocation decisions.

## case_289 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_136 in scope_822 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_290 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_128 in scope_825 USD 80.0. Balance USD 80.0.
- Gemini text audit PASS - All eligibility, cutoff, metric definitions, and allocation constraints met without discrepancy.

## case_291 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_128 in scope_475 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Signed terms, net value objective, and reservation pricing calculations correctly applied.

## case_293 — PASS

- Recomputed objective: {"menus_checked": 5, "optimal": true}
- Verified brief, 3 placements and 20 citations. Rollout: ad_13 in scope_291 USD 60.0, ad_12 in scope_292 USD 60.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_294 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_152 in scope_150 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Validates complete creative delivery and performance metrics, allocating budget to the most cost-effective eligible placement.

## case_295 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_01 in scope_828 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Budget allocation, primary metrics, secondary limits, and audience eligibility match requested campaign criteria.

## case_296 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 2 placements and 12 citations. Rollout: ad_124 in scope_1402 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_297 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_127 in scope_831 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Scope eligibility, metrics, and most efficient qualified delivery breakdown properly handled.

## case_298 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_34 in scope_477 USD 75.0. Balance USD 75.0.
- Gemini text audit PASS - The rationale correctly applies the 11-outcome threshold for funding and respects the budget and secondary metric constraints.

## case_299 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_135 in scope_478 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient creative (ad_135) and adheres to the budget and secondary metric constraints.

## case_300 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_107 in scope_1223 USD 140.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Ad_107 in US Eastern is funded based on client placement records; Square reference data is properly recognized as descriptive.

## case_302 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_117 in scope_229 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated due to concurrent changes in copy, and it appropriately retains the better-performing arm.

## case_303 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_33 in scope_1225 USD 150.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the creative clearance issue and respects the budget and secondary metric constraints.

## case_304 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_124 in scope_1227 USD 155.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_124 as the only eligible and approved creative, and the allocation aligns with the budget and performance metrics.

## case_305 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 21 citations. Rollout: hold. Balance USD 120.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit ISSUE - The creative fails signed approval due to the inclusion of demonstration-only visuals, and the rationale correctly identifies that neither arm enters the rollout.

## case_306 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_63 in scope_1232 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - Treats reference delivery as descriptive and allocates budget to eligible scope_1232 maintaining required cost per outcome and rejection limits.

## case_307 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_42 in scope_480 USD 151.0. Balance USD 9.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_42) and adheres to the signed booking constraints.

## case_308 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_131 in scope_482 USD 112.0. Balance USD 8.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly identifies the most efficient block based on the requested projection formula and budget constraints.

## case_309 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_38 in scope_484 USD 155.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_38 as the efficient choice meeting the secondary limit, while correctly holding ad_37 due to the secondary limit failure.

## case_311 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_132 in scope_486 USD 60.0. Balance USD 60.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_312 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_67 in scope_838 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_313 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_81 in scope_1403 USD 95.0, ad_82 in scope_1404 USD 65.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget based on efficiency and secondary metric compliance, while correctly identifying the failed limit for ad_84.

## case_314 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_139 in scope_1235 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_315 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_117 in scope_487 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient placement and adheres to the requirement of confirmed outcomes before funding.

## case_316 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_25 in scope_843 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The analysis correctly identifies ad_25 in Canada (scope_843) as meeting eligibility and secondary metric criteria while minimizing cost per outcome.

## case_317 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_151 in scope_148 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - Evaluates the creative test and rollout metrics accurately within eligibility and budgetary constraints.

## case_318 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_154 in scope_156 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_154 as the efficient choice meeting the secondary limit and correctly holds the ineligible placement.

## case_319 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_37 in scope_1405 USD 92.0, ad_38 in scope_1406 USD 63.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget based on efficiency and secondary limit compliance, while correctly holding the failing ad_154.

## case_320 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_117 in scope_1407 USD 55.0, ad_118 in scope_1408 USD 85.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly splits the budget between efficient markets and identifies the failure of the secondary metric for the excluded ad variant.

## case_322 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_102 in scope_488 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Ad_102 in Los Angeles meets eligibility and cancellation rate limit while delivering the lowest cost per outcome.

## case_323 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_05 in scope_490 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient creative (ad_05) and allocates the budget to the eligible New York City scope.

## case_325 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_46 in scope_1238 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_326 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_61 in scope_1240 USD 135.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the ad variant that meets the creative approval requirements and adheres to the budget constraints.

## case_327 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_86 in scope_492 USD 60.0. Balance USD 60.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_328 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_117 in scope_1409 USD 90.0, ad_118 in scope_1410 USD 60.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly splits the budget between efficient markets and identifies the failure of the secondary metric for the excluded ad variant.

## case_329 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_72 in scope_493 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient eligible placement and adheres to the budget and secondary metric constraints.

## case_330 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_21 in scope_848 USD 67.0, ad_23 in scope_849 USD 35.0. Balance USD 33.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_331 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_85 in scope_1243 USD 120.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Correctly treats reference data as descriptive and applies proper primary/secondary filtering.

## case_332 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_46 in scope_1411 USD 70.0, ad_47 in scope_1412 USD 35.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly distributes the budget across eligible markets based on efficiency and confirms secondary metric compliance.

## case_333 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_72 in scope_1413 USD 85.0, ad_71 in scope_1414 USD 50.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation accurately splits remaining funds between eligible scopes based on efficiency, caps, and secondary thresholds.

## case_334 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_23 in scope_850 USD 67.0, ad_23 in scope_851 USD 35.0. Balance USD 33.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_335 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_34 in scope_853 USD 75.0. Balance USD 75.0.
- Gemini text audit PASS - The rationale correctly identifies the lack of booking capacity for ad_33 and respects the budget and secondary metric constraints.

## case_336 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_63 in scope_1246 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation properly funds eligible ad_63 in scope_1246 meeting cost and secondary criteria, correctly treats reference data as descriptive, and honors budget constraints.

## case_337 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_149 in scope_144 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies that ad_149 is the most efficient option and adheres to the budget constraints.

## case_339 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 17 citations. Rollout: ad_50 in scope_498 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_340 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_113 in scope_854 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Allocates within the eligible scope and budget, respecting success metrics and constraints.

## case_342 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_101 in scope_860 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Ad_101 in Los Angeles desktop meets eligibility and cancellation limit with the most efficient qualified delivery.

## case_343 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_82 in scope_500 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly calculates net value and selects the most efficient eligible placement while adhering to substitution rate constraints.

## case_346 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_93 in scope_504 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_93) based on net value and adheres to the budget and eligibility constraints.

## case_347 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_155 in scope_158 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_155 as the efficient choice meeting the secondary limit and correctly holds the ineligible placement.

## case_348 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_33 in scope_506 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_33 and respects the budget and secondary metric constraints.

## case_349 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_25 in scope_507 USD 140.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies that ad_24 fails the secondary metric and ad_25 is the only compliant option for the current budget.

## case_350 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_81 in scope_1249 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_351 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_38 in scope_865 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_352 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_28 in scope_299 USD 69.0, ad_29 in scope_300 USD 75.0. Balance USD 71.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Properly allocates budget within caps and evaluates test feasibility against remaining funds and criteria.

## case_353 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_107 in scope_867 USD 70.0, ad_108 in scope_868 USD 35.0. Balance USD 35.0.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_107 and allocates budget accordingly while respecting the secondary metric limit.

## case_354 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_54 in scope_1252 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - Properly assesses reference delivery as descriptive and funds eligible scope_1252 respecting budget and primary/secondary criteria.

## case_355 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_187 in scope_248 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_187 as the most efficient eligible creative meeting the secondary metric limit of 12% in the Northeast region.

## case_358 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_140 in scope_509 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_140 as the most efficient eligible creative meeting the secondary metric limit of 82% in the Northeast region.

## case_359 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_117 in scope_1255 USD 150.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Correctly handles reference delivery as descriptive and complies with client scope eligibility and budget.

## case_360 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_68 in scope_511 USD 145.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_361 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_85 in scope_513 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_362 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_37 in scope_874 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_364 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 4 placements and 22 citations. Rollout: ad_123 in scope_1258 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Respects scope eligibility, treats reference delivery as descriptive, and stays within budget.

## case_365 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_127 in scope_877 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Additional spend capacity and operating cutoff constraints correctly evaluated.

## case_366 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_29 in scope_517 USD 72.0. Balance USD 73.0.
- Gemini text audit PASS - Correctly handles unresolved qualifying outcomes by withholding spend and allocating according to settled metrics and limits.

## case_367 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_12 in scope_880 USD 65.0. Balance USD 65.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_370 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_42 in scope_884 USD 80.0. Balance USD 80.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_42) and adheres to the budget constraints.

## case_371 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_75 in scope_1261 USD 155.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - The rationale correctly identifies that the reference delivery is descriptive and uses the client's own placement records for the decision.

## case_372 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_118 in scope_886 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Funded efficient qualified delivery within scope and budget limits.

## case_374 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_33 in scope_305 USD 88.0, ad_34 in scope_306 USD 82.0. Balance USD 37.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_375 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_113 in scope_1415 USD 82.0, ad_114 in scope_1416 USD 48.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the rollout capacity and adheres to the decision rule based on efficiency.

## case_376 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_205 in scope_1263 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies that ad_205 is the efficient, approved variant and allocates the full budget to it.

## case_377 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_13 in scope_1266 USD 130.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Primary success metrics, secondary thresholds, and reference reviews comply fully with criteria.

## case_378 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_175 in scope_215 USD 135.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - Ad_175 treatment copy satisfies eligibility, passes the cancellation limit, and outperforms the control cost per outcome.

## case_379 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_207 in scope_1268 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The analysis correctly identifies the creative clearance issues and proposes a valid follow-up test based on segment performance.

## case_380 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_21 in scope_521 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the secondary metric failure for ad_23 and the eligibility issue for ad_21 in Dublin, leading to the correct allocation of the remaining budget.

## case_382 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_107 in scope_525 USD 140.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies that ad_107 meets the secondary metric threshold while ad_108 fails, and allocates budget to the compliant variant.

## case_383 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_85 in scope_1417 USD 70.0, ad_86 in scope_1418 USD 50.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_384 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_92 in scope_1271 USD 125.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Proper handling of reference delivery as descriptive with compliant primary/secondary filtering.

## case_385 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_98 in scope_891 USD 65.0. Balance USD 65.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_386 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_107 in scope_1419 USD 80.0, ad_108 in scope_1420 USD 60.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget based on efficiency and secondary metric compliance, with no unallocated budget remaining.

## case_387 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_81 in scope_892 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation accurately respects budget limits, eligibility criteria, and primary/secondary metrics.

## case_388 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 21 citations. Rollout: hold. Balance USD 120.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_389 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_54 in scope_527 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Ad_54 is the only Northeast ad meeting the secondary metric requirement of >= 75% target company share.

## case_390 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_118 in scope_529 USD 75.0. Balance USD 75.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient placement and adheres to the requirement of confirmed outcomes before funding.

## case_391 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_221 in scope_1275 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the creative clearance issue and selects the rollout-ready variant based on performance and constraints.

## case_392 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_24 in scope_1421 USD 80.0, ad_25 in scope_1422 USD 45.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly respects signed spend clearance limits and effectively targets the most efficient eligible placements.

## case_393 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_144 in scope_129 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the performance of the treatment (ad_144) and allocates the budget to the eligible New York City scope.

## case_394 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 41 citations. Rollout: ad_193 in scope_896 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_395 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_86 in scope_530 USD 120.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_396 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_46 in scope_898 USD 60.0, ad_47 in scope_899 USD 35.0. Balance USD 25.0.
- Gemini text audit PASS - The allocation correctly distributes the budget across eligible markets based on efficiency and confirms secondary metric compliance.

## case_397 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_209 in scope_1277 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - A/B test results, creative clearance restriction, and rollout decision rules accurately followed.

## case_398 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_135 in scope_900 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly follows the budget and efficiency requirements.

## case_399 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_123 in scope_233 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_123 as the eligible ad for funding in New York and holds other ineligible or unresolved ads.

## case_400 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_46 in scope_902 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The decision correctly identifies the eligible market and allocates the budget to the efficient variant.

## case_401 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_46 in scope_1423 USD 70.0, ad_47 in scope_1424 USD 50.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_46 and ad_47, respects the budget, and addresses the creative test proposal.

## case_402 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_67 in scope_1425 USD 52.0, ad_68 in scope_1426 USD 83.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_404 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_67 in scope_1427 USD 87.0, ad_68 in scope_1428 USD 58.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_406 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_114 in scope_534 USD 72.0. Balance USD 73.0.
- Gemini text audit PASS - The rationale correctly identifies the qualifying outcome status and adheres to the decision rule to hold ad_113 due to unresolved outcomes.

## case_407 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_51 in scope_1279 USD 125.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_51 as the only compliant creative and allocates the budget accordingly while holding ineligible or non-compliant options.

## case_408 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_114 in scope_536 USD 145.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the rollout capacity and adheres to the decision rule based on efficiency.

## case_409 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_212 in scope_1281 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit ISSUE - The creative fails signed approval due to visual discrepancies, and the rationale correctly identifies that the arm does not enter the rollout.

## case_411 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_171 in scope_202 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_412 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_146 in scope_135 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_413 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_127 in scope_1284 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Reference delivery correctly identified as descriptive; rollout uses own placement records.

## case_414 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_92 in scope_321 USD 73.0, ad_93 in scope_322 USD 70.0. Balance USD 41.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Valid rollout allocations and budget constraints for proposed test slots are correctly assessed.

## case_415 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_166 in scope_185 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_416 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_107 in scope_1429 USD 80.0, ad_108 in scope_1430 USD 45.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget based on efficiency and secondary metric compliance, noting the remaining unallocated budget.

## case_417 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_24 in scope_540 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The response properly allocates the remaining budget to ad_24 in the US, which meets the secondary metric threshold.

## case_418 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 14 citations. Rollout: ad_72 in scope_542 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds eligible ad_72 in scope_542 meeting confirmed outcome count criteria and efficiency goals.

## case_419 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_01 in scope_906 USD 60.0, ad_05 in scope_907 USD 35.0. Balance USD 25.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient creative (ad_01) and allocates the budget to the eligible markets based on performance.

## case_421 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_24 in scope_546 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - Allocation strictly follows confirmed qualifying outcomes and respects eligibility rules for the US mobile audience.

## case_422 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_01 in scope_547 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient creative (ad_01) and allocates the budget to the eligible New York City scope.

## case_423 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_64 in scope_909 USD 70.0. Balance USD 70.0.
- Gemini text audit PASS - The allocation respects the current signed spend clearance and holds ads without capacity.

## case_424 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_157 in scope_165 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the best-performing variant and respects the client's eligibility constraints.

## case_425 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_97 in scope_1287 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - Reference delivery properly handled as descriptive without invalid factor transfer.

## case_426 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_21 in scope_297 USD 58.0. Balance USD 123.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies that the requested creative change is not authorized and that the current rollout meets the review deadline.

## case_427 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_185 in scope_244 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The analysis correctly identifies that the creative change (ad_185) improved performance and proposes a valid rollout.

## case_429 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 19 citations. Rollout: hold. Balance USD 140.0.
- Gemini text audit PASS - The rationale correctly identifies that both variants failed the secondary metric threshold and holds the budget.

## case_430 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_67 in scope_913 USD 72.0, ad_68 in scope_914 USD 35.0. Balance USD 38.0.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_431 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 16 citations. Rollout: ad_24 in scope_550 USD 140.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The evaluation properly filters out ad_25 due to failing the intended audience share secondary limit and allocates to the compliant ad_24.

## case_432 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_23 in scope_552 USD 67.0. Balance USD 68.0.
- Gemini text audit PASS - The rationale correctly identifies that ad_21 has unresolved outcomes and ad_23 is the only eligible, compliant option for the current budget.

## case_433 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 24 citations. Rollout: ad_24 in scope_253 USD 110.0. Balance USD 30.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Properly evaluates signed test inventory slots and selects the feasible accelerated slot meeting the deadline.

## case_434 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_64 in scope_918 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds eligible ad_64 in scope_918 meeting primary and secondary limits while holding ineligible scopes.

## case_435 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_220 in scope_1289 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the creative clearance issue and selects the rollout-ready variant based on performance and constraints.

## case_436 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_68 in scope_920 USD 72.0. Balance USD 73.0.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_437 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_127 in scope_237 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - A/B report correctly noted for pending secondary metric settlement; control retained appropriately.

## case_438 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_163 in scope_179 USD 135.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_163) and adheres to the budget and eligibility constraints.

## case_440 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_29 in scope_556 USD 138.0. Balance USD 7.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Follows specific booking and rounding rules for max confirmed outcomes objective, checking transfer failure rates correctly.

## case_441 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_47 in scope_921 USD 60.0, ad_47 in scope_922 USD 35.0. Balance USD 25.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient variant and respects the budget and eligibility constraints.

## case_442 — PASS

- Recomputed objective: {"menus_checked": 5, "optimal": true}
- Verified brief, 3 placements and 20 citations. Rollout: ad_13 in scope_293 USD 42.0, ad_12 in scope_294 USD 58.0. Balance USD 20.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_443 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_63 in scope_923 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds the most efficient ad within the scope and budget.

## case_444 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_85 in scope_925 USD 60.0, ad_86 in scope_926 USD 35.0. Balance USD 25.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_446 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_102 in scope_323 USD 51.0, ad_101 in scope_324 USD 71.0. Balance USD 54.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Allocates approved rollout placements according to efficiency while respecting eligibility and secondary limits.

## case_447 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_05 in scope_930 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Eligible placement, outcome counting, and budget thresholds strictly align with campaign brief requirements.

## case_448 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_97 in scope_1292 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly identifies reference data limitations and follows eligible regional placement rules.

## case_449 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_173 in scope_206 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_173) and adheres to the budget and eligibility constraints.

## case_450 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_128 in scope_933 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Scope eligibility and cost efficiency metrics correctly identify the optimal allocation.

## case_451 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_50 in scope_1294 USD 125.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_50 as the compliant creative and allocates the budget accordingly while holding non-compliant options.

## case_452 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_72 in scope_1297 USD 150.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The allocation properly funds eligible ad_72 in scope_1297 respecting creative clearance and location restrictions.

## case_453 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_98 in scope_558 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_98) that meets the secondary metric limit.

## case_454 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_215 in scope_1299 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_215 as the efficient choice meeting the secondary limit and correctly holds the non-compliant ad_214.

## case_455 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_217 in scope_1301 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_456 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_194 in scope_1303 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_194) and adheres to the budget constraints.

## case_457 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 25 citations. Rollout: ad_167 in scope_189 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - Correctly identified allocation, verified outcomes, and budget constraints without violating rule bounds.

## case_458 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 19 citations. Rollout: ad_159 in scope_169 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_159 as the optimal choice based on performance and compliance, and correctly holds ineligible options.

## case_459 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_24 in scope_1306 USD 110.0. Balance USD 30.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_460 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 6 placements and 30 citations. Rollout: ad_123 in scope_935 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Funded most efficient qualified delivery within eligible scope and budget.

## case_461 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_97 in scope_560 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_97) that meets the secondary metric limit.

## case_462 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_11 in scope_939 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - Goal met. Ad_11 is eligible and within secondary metric limits. Ad_09 in Twin Cities has no current booking capacity.

## case_463 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_92 in scope_940 USD 62.0, ad_93 in scope_941 USD 35.0. Balance USD 28.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variants and allocates budget within the requested capacity and constraints.

## case_464 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 6 placements and 30 citations. Rollout: ad_11 in scope_943 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Eligible target scopes and allocation decisions are fully consistent with campaign parameters.

## case_465 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_37 in scope_1431 USD 57.0, ad_38 in scope_1432 USD 88.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget based on efficiency and secondary limit compliance, while correctly holding the failing ad_154.

## case_466 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_11 in scope_562 USD 125.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Goal met. Ad_11 is eligible and within secondary metric limits. Ad_09 failed secondary metric limit.

## case_467 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_13 in scope_945 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_468 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_123 in scope_947 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_123 as the eligible ad for funding in New York and confirms the budget allocation.

## case_469 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_37 in scope_1309 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_470 — PASS

- Recomputed objective: {"fixed_choices_checked": 0, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: hold. Balance USD 135.0.
- Gemini text audit PASS - Both bookings yield negative net value under signed contribution terms, correctly leaving the budget unallocated.

## case_471 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_153 in scope_152 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_153 and respects the budget and secondary metric constraints.

## case_472 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_51 in scope_949 USD 62.0, ad_51 in scope_950 USD 35.0. Balance USD 28.0.
- Gemini text audit PASS - The rationale correctly identifies ad_51 as the high-performing compliant creative and allocates budget within the approved limits.

## case_473 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_38 in scope_952 USD 77.0. Balance USD 78.0.
- Gemini text audit PASS - The rationale correctly identifies ad_38 as the efficient choice meeting the secondary limit and correctly holds the ineligible placement.

## case_474 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 19 citations. Rollout: ad_182 in scope_231 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_182 as the eligible ad for funding in New York and holds other ineligible ads.

## case_477 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_12 in scope_568 USD 116.0. Balance USD 14.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_479 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_181 in scope_227 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated due to concurrent changes in copy, and it appropriately retains the better-performing arm.

## case_480 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_58 in scope_955 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_58) and adheres to the budget and eligibility constraints.

## case_481 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_107 in scope_572 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_107 as the efficient, compliant variant and allocates the full budget.

## case_482 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_101 in scope_574 USD 67.0. Balance USD 68.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Ad_101 in Los Angeles is funded as the only eligible variant with confirmed settled qualifying outcomes.

## case_483 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_67 in scope_1312 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly funds eligible ad_67 in scope_1312 within budget and metric constraints.

## case_484 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_63 in scope_957 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly selects eligible scope_957 for ad_63 matching performance and secondary criteria while discarding ineligible scopes.

## case_485 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_46 in scope_1315 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The decision correctly evaluates ad_46 within eligible scope_1315 meeting primary and secondary thresholds while treating reference delivery_2283/2286 as descriptive only.

## case_486 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_165 in scope_183 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly analyzes the A/B test results and allocates the budget to the most efficient ad variant.

## case_487 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_05 in scope_576 USD 60.0. Balance USD 60.0.
- Gemini text audit PASS - Correctly allocates $60 to ad_05 due to the $60 ad-limit and holds ad_01 because its qualifying outcomes are unresolved (pending settlement).

## case_488 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_75 in scope_961 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_490 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_75 in scope_317 USD 85.0, ad_76 in scope_318 USD 78.0. Balance USD 41.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout and test.

## case_491 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_132 in scope_964 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Scope eligibility and efficient qualified delivery criteria correctly determine funding.

## case_492 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_124 in scope_967 USD 77.0. Balance USD 78.0.
- Gemini text audit PASS - The rationale correctly identifies ad_124 as the eligible ad for funding in Massachusetts and accounts for the remaining unallocated budget.

## case_494 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 23 citations. Rollout: ad_09 in scope_1318 USD 125.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - Metrics, reference handling, and budget limits are correctly evaluated and documented.

## case_495 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_131 in scope_1433 USD 70.0, ad_132 in scope_1434 USD 50.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation is consistent with the provided budget and efficiency metrics, and the test proposal addresses the client's creative question.

## case_497 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_113 in scope_581 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the rollout capacity and adheres to the decision rule based on efficiency.

## case_498 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_68 in scope_583 USD 72.0. Balance USD 73.0.
- Gemini text audit PASS - The decision correctly prioritizes the proven ad variant and respects the budget and secondary metric limits.

## case_499 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_41 in scope_970 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_41) and adheres to the budget constraints.

## case_500 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_139 in scope_1435 USD 75.0, ad_140 in scope_1436 USD 55.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates the remaining budget based on efficiency and meets the secondary metric limit of 12%.

## case_501 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_164 in scope_181 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly analyzes the A/B test results and allocates the budget to the most efficient ad variant.

## case_502 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_01 in scope_1321 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Reference evaluation correctly identifies descriptive status and adheres strictly to valid scope limitations.

## case_503 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_186 in scope_246 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The analysis correctly identifies that the creative change (ad_186) improved performance and proposes a valid follow-up test.

## case_505 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_117 in scope_975 USD 75.0, ad_118 in scope_976 USD 35.0. Balance USD 40.0.
- Gemini text audit PASS - The allocation correctly prioritizes efficiency and adheres to the budget and secondary metric constraints.

## case_507 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_37 in scope_586 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_37 as the efficient choice meeting the secondary limit and correctly holds the ineligible placement.

## case_510 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_132 in scope_590 USD 120.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_512 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_11 in scope_980 USD 62.0, ad_11 in scope_981 USD 35.0. Balance USD 28.0.
- Gemini text audit PASS - Goal met. Ad_11 is eligible and within secondary metric limits. Allocation respects budget and capacity.

## case_513 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 20 citations. Rollout: hold. Balance USD 135.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Los Angeles ad_101 fails secondary cancellation limit, ad_102 fails creative clearance, leaving budget unallocated.

## case_514 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_93 in scope_983 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_515 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_72 in scope_1437 USD 85.0, ad_71 in scope_1438 USD 65.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Accurately allocated available remaining budget across eligible scopes and evaluated secondary metrics.

## case_516 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_11 in scope_1325 USD 125.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Goal met. Ad_11 is eligible and meets creative requirements. Ad_09 failed creative clearance.

## case_517 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_33 in scope_1328 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_518 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_127 in scope_594 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - Signed financing terms, substitution ceiling, and net contribution projection correctly applied.

## case_519 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 23 citations. Rollout: ad_24 in scope_984 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The analysis correctly identifies the most efficient qualified delivery scope and allocates budget according to constraints.

## case_520 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_13 in scope_596 USD 123.0. Balance USD 7.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_521 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_75 in scope_598 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_522 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_93 in scope_600 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_523 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 2 placements and 15 citations. Rollout: ad_85 in scope_1439 USD 70.0, ad_86 in scope_1440 USD 35.0. Balance USD 15.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_525 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_108 in scope_601 USD 70.0. Balance USD 70.0.
- Gemini text audit PASS - The rationale correctly identifies ad_108 as the only variant with confirmed qualifying outcomes and allocates budget accordingly.

## case_526 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_97 in scope_990 USD 65.0, ad_98 in scope_991 USD 35.0. Balance USD 30.0.
- Gemini text audit PASS - The rationale correctly allocates budget to the most efficient variants (ad_97 and ad_98) within the specified scope and budget constraints.

## case_528 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_174 in scope_211 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_174) that meets the secondary metric limit.

## case_529 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_93 in scope_994 USD 62.0, ad_93 in scope_995 USD 35.0. Balance USD 28.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_531 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_177 in scope_219 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_177 as the efficient, compliant variant and allocates the full budget.

## case_532 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 2 placements and 12 citations. Rollout: ad_11 in scope_1441 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Goal met. Ad_11 is eligible and within secondary metric limits. Allocation maximizes net value.

## case_533 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_41 in scope_1442 USD 60.0, ad_42 in scope_1443 USD 90.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variants (ad_41 in CA, ad_42 in TX) and adheres to the budget constraints.

## case_534 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_131 in scope_1331 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Reference extract correctly treated as descriptive; eligibility and own records properly used.

## case_535 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_63 in scope_605 USD 140.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly prioritizes the ad with confirmed outcomes and holds the ad with pending outcomes.

## case_536 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_204 in scope_1333 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_204 as the approved variant and allocates the full budget.

## case_537 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_55 in scope_996 USD 65.0, ad_55 in scope_997 USD 35.0. Balance USD 30.0.
- Gemini text audit PASS - Allocations are correctly based on efficiency and compliance with the secondary metric limit in the approved markets.

## case_538 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_23 in scope_999 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - The analysis correctly identifies ad_23 in Greater London (scope_999) as the most efficient qualified option meeting the secondary metric constraint.

## case_539 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_143 in scope_127 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - Correctly identifies ad_143 as the superior variant from the A/B test ($3.67 vs $7.95 CPO) and allocates the $120 budget to the eligible scope.

## case_541 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 24 citations. Rollout: ad_139 in scope_250 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_542 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_108 in scope_606 USD 140.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_108 as the compliant variant and allocates the full budget.

## case_543 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_85 in scope_1003 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - Adherence to eligible scope and cost-per-outcome optimization within the budget.

## case_544 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_117 in scope_1006 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient path for the remaining budget while meeting all constraints.

## case_545 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_98 in scope_608 USD 65.0. Balance USD 65.0.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_98) that meets the secondary metric limit.

## case_546 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_29 in scope_1008 USD 72.0, ad_29 in scope_1009 USD 35.0. Balance USD 38.0.
- Gemini text audit PASS - Allocates budget within approved market limits based on valid delivery-level results and success criteria.

## case_547 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 6 placements and 30 citations. Rollout: ad_124 in scope_1011 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Allocated budget correctly to eligible scope based on efficient net contribution.

## case_548 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_113 in scope_609 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the rollout capacity and adheres to the decision rule based on efficiency.

## case_550 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 19 citations. Rollout: ad_145 in scope_131 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - Goal met. Ad_145 is eligible and within secondary metric limits. Copy change is supported by A/B test results.

## case_551 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_136 in scope_613 USD 125.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_136 as the most efficient eligible creative meeting the secondary metric limit of 12% in the Northeast region.

## case_552 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_63 in scope_1013 USD 70.0, ad_64 in scope_1014 USD 35.0. Balance USD 35.0.
- Gemini text audit PASS - The allocation correctly distributes the budget across approved markets based on efficiency and available capacity.

## case_553 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_139 in scope_615 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_139 as the most efficient eligible creative meeting the secondary metric limit of 12% in the Northeast region.

## case_554 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_114 in scope_617 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the rollout capacity and adheres to the decision rule based on efficiency.

## case_555 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_64 in scope_619 USD 70.0. Balance USD 70.0.
- Gemini text audit PASS - The allocation correctly prioritizes the ad with confirmed outcomes and holds the ad with pending outcomes.

## case_556 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_28 in scope_1015 USD 72.0, ad_29 in scope_1016 USD 35.0. Balance USD 38.0.
- Gemini text audit PASS - Accurately applies available room in approved markets matching delivery results and constraints.

## case_557 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_51 in scope_1018 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies the lack of capacity for ad_50 and allocates the remaining budget to the compliant ad_51.

## case_559 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_51 in scope_622 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies ad_51 as the only option with confirmed outcomes and allocates budget within the approved ceiling.

## case_561 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_67 in scope_187 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the most efficient eligible placement and adheres to the budget and secondary metric constraints.

## case_562 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_54 in scope_623 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - Ad_54 is the most efficient eligible creative in the Northeast that meets the secondary metric limit of 20%.

## case_565 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_184 in scope_239 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_567 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_37 in scope_1025 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_37 as the efficient choice meeting the secondary limit and correctly allocates the budget.

## case_568 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_09 in scope_627 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_569 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 2 placements and 12 citations. Rollout: ad_51 in scope_1444 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_51 as the optimal choice for maximizing net contribution and allocates the full budget accordingly.

## case_570 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 24 citations. Rollout: ad_12 in scope_1335 USD 130.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the goal, applies the budget constraints, and uses the provided historical data to forecast outcomes while respecting the secondary metric limit.

## case_571 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_23 in scope_628 USD 67.0. Balance USD 68.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies that ad_21 has no confirmed outcomes and ad_23 is the only viable option for the current budget.

## case_572 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_131 in scope_1337 USD 120.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The allocation correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_573 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 21 citations. Rollout: ad_113 in scope_1340 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly treats reference delivery as descriptive, using client's own eligible placement for allocation.

## case_574 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_33 in scope_1027 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_33 and respects the budget and secondary metric constraints.

## case_575 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_34 in scope_1029 USD 75.0, ad_34 in scope_1030 USD 35.0. Balance USD 40.0.
- Gemini text audit PASS - The rationale correctly identifies the efficiency of ad_34 and respects the budget and secondary metric constraints.

## case_576 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_61 in scope_1032 USD 67.0. Balance USD 68.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_61) and adheres to the budget and eligibility constraints.

## case_577 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_51 in scope_630 USD 125.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_51 as the compliant creative meeting the secondary metric limit and allocates the budget accordingly.

## case_578 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_108 in scope_632 USD 70.0. Balance USD 70.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_108 as the only variant with confirmed qualifying outcomes and allocates budget accordingly.

## case_579 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_210 in scope_1342 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - Properly reviews completed trial arms and retains the compliant financial-services creative that meets secondary rate limits.

## case_580 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_82 in scope_634 USD 160.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the secondary metric failure for ad_81 and selects the compliant ad_82 for the rollout.

## case_581 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 18 citations. Rollout: ad_67 in scope_1344 USD 145.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient eligible placement and adheres to the budget and secondary metric constraints.

## case_582 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_72 in scope_1347 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly treated reference delivery as descriptive, excluding it from authorization due to unresolved metrics.

## case_584 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_42 in scope_1033 USD 80.0, ad_42 in scope_1034 USD 35.0. Balance USD 45.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant (ad_42) and adheres to the budget constraints.

## case_585 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_118 in scope_1035 USD 75.0, ad_118 in scope_1036 USD 35.0. Balance USD 40.0.
- Gemini text audit PASS - The allocation correctly prioritizes the most efficient variant and adheres to the budget and secondary metric constraints.

## case_586 — REVIEW

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_75 in scope_638 USD 139.0. Balance USD 16.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_587 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_58 in scope_1351 USD 135.0. Balance USD 0.0.
- Gemini text audit PASS - Treats reference delivery as descriptive and properly allocates to eligible scope_1351 meeting all efficiency and constraint rules.

## case_588 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 21 citations. Rollout: ad_218 in scope_1353 USD 125.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_589 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 15 citations. Rollout: ad_50 in scope_1037 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_50 as the compliant creative and allocates the budget within the approved limits.

## case_590 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 17 citations. Rollout: ad_131 in scope_640 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation correctly identifies the most efficient ad variant and adheres to the budget and secondary metric constraints.

## case_591 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_124 in scope_1039 USD 77.0, ad_124 in scope_1040 USD 35.0. Balance USD 43.0.
- Gemini text audit PASS - The rationale correctly identifies ad_124 as the eligible ad for funding in both New York and Massachusetts and accounts for the remaining unallocated budget.

## case_592 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_75 in scope_315 USD 69.0, ad_76 in scope_316 USD 78.0. Balance USD 57.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout and test.

## case_593 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_139 in scope_1041 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_595 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 19 citations. Rollout: hold. Balance USD 150.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - Properly held placements due to creative clearance address mismatches and unapproved locations.

## case_596 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 24 citations. Rollout: ad_41 in scope_162 USD 160.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_597 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_11 in scope_642 USD 62.0. Balance USD 63.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the provided historical data to calculate cost per outcome, and confirms the secondary metric meets the limit.

## case_598 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 18 citations. Rollout: ad_33 in scope_303 USD 60.0, ad_34 in scope_304 USD 82.0. Balance USD 65.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the secondary metric failure for ad_34 in Mumbai and respects the budget and secondary metric constraints.

## case_599 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_58 in scope_1358 USD 135.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the ad variant that meets the creative approval requirements and adheres to the budget constraints.

## case_600 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_63 in scope_1445 USD 50.0, ad_64 in scope_1446 USD 80.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_601 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_13 in scope_1361 USD 130.0. Balance USD 0.0.
- Peer/reference benchmark and creative idea require compatibility review.
- Gemini text audit PASS - All allocations, eligibility constraints, and metric definitions accurately reflect campaign guidelines.

## case_602 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_131 in scope_1047 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_603 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_67 in scope_1050 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - The allocation properly funds eligible ad_67 in scope_1050 adhering to all success and secondary criteria.

## case_604 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 18 citations. Rollout: ad_71 in scope_644 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Correctly prioritized eligible placements meeting cost and secondary metric limits under the budget cap.

## case_605 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_68 in scope_1053 USD 72.0, ad_68 in scope_1054 USD 35.0. Balance USD 38.0.
- Gemini text audit PASS - The decision correctly prioritizes the proven ad variant and respects the budget and secondary metric limits.

## case_606 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 4 placements and 21 citations. Rollout: ad_50 in scope_1364 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - Uses valid historical performance on eligible scope_1364 while marking the reference delivery as descriptive due to missing matching metric streams.

## case_607 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 4 placements and 22 citations. Rollout: ad_37 in scope_1367 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - Audited successfully against constraints and rules.

## case_608 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_29 in scope_1056 USD 145.0. Balance USD 0.0.
- Gemini text audit PASS - Properly identifies efficient qualified delivery and breakdowns within eligible scope parameters.

## case_609 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_140 in scope_646 USD 65.0. Balance USD 65.0.
- Gemini text audit PASS - The decision correctly identifies that ad_139 lacks sufficient confirmed outcomes (pending status) and adheres to the requirement of at least 10 confirmed outcomes before funding.

## case_610 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 18 citations. Rollout: ad_123 in scope_1369 USD 155.0. Balance USD 0.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies ad_123 as the eligible ad for funding in New York and holds other ineligible ads.

## case_611 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_135 in scope_1058 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the goal, uses the client's own placement records for rollout, and minimizes cost per qualifying outcome while adhering to the secondary metric limit.

## case_612 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_197 in scope_1371 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - Reconciles delivered cuts, creative restrictions, and test results accurately to determine the correct rollout allocation.

## case_613 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_180 in scope_225 USD 145.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The analysis correctly identifies that the creative edit cannot be isolated due to concurrent changes in CTA and copy, and it appropriately retains the better-performing arm.

## case_614 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_21 in scope_1373 USD 116.0. Balance USD 19.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies that ad_23 fails creative clearance and ad_21 is the only compliant option for the Greater London placement.

## case_617 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_92 in scope_1066 USD 125.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the most efficient ad variant and allocates budget within the requested capacity and constraints.

## case_618 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_41 in scope_1447 USD 95.0, ad_42 in scope_1448 USD 65.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The allocation correctly splits the budget between the two eligible markets based on efficiency and confirms the secondary metric limits are met.

## case_619 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 13 citations. Rollout: ad_82 in scope_647 USD 80.0. Balance USD 80.0.
- Gemini text audit PASS - The rationale correctly identifies the unresolved status of the primary metric for ad_81 and allocates budget to the compliant ad_82.

## case_620 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 6}
- Verified brief, 3 placements and 20 citations. Rollout: ad_64 in scope_1068 USD 70.0, ad_64 in scope_1069 USD 35.0. Balance USD 35.0.
- Gemini text audit PASS - The rationale correctly identifies the primary and secondary metrics, applies the budget to the most efficient eligible placements, and respects the secondary metric limit.

## case_621 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_85 in scope_648 USD 120.0. Balance USD 0.0.
- Gemini text audit PASS - The decision correctly allocates the remaining budget to the most efficient ad variant (ad_85) while meeting the outcome threshold and secondary metric requirements.

## case_622 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_97 in scope_1070 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variant (ad_97) that meets the secondary metric limit.

## case_624 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 6 placements and 30 citations. Rollout: ad_117 in scope_1074 USD 150.0. Balance USD 0.0.
- Gemini text audit PASS - Allocated budget to the most efficient eligible placement within constraints.

## case_625 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 20 citations. Rollout: ad_76 in scope_1375 USD 128.0. Balance USD 27.0.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale correctly identifies the creative clearance restriction and provides a clear, evidence-based decision for the rollout.

## case_626 — PASS

- Recomputed objective: {"fixed_choices_checked": 2, "optimal": true}
- Verified brief, 3 placements and 19 citations. Rollout: ad_81 in scope_649 USD 160.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly calculates net value and selects the most efficient eligible placement while adhering to substitution rate constraints.

## case_627 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 27 citations. Rollout: ad_203 in scope_1377 USD 130.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Check creative interpretation against original media.
- Gemini text audit PASS - The rationale and allocation correctly reconcile the served creative, adhere to the secondary metric limit, and propose a valid follow-up test based on segment performance.

## case_628 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 3 placements and 20 citations. Rollout: ad_81 in scope_1449 USD 60.0, ad_82 in scope_1450 USD 90.0. Balance USD 10.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly allocates budget based on efficiency and secondary metric compliance, while correctly identifying the failed limit for ad_84.

## case_629 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 2 placements and 15 citations. Rollout: ad_76 in scope_1078 USD 77.0. Balance USD 78.0.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_631 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 5}
- Verified brief, 3 placements and 20 citations. Rollout: ad_97 in scope_1451 USD 80.0, ad_98 in scope_1452 USD 50.0. Balance USD 0.0.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the eligible scope and selects the most efficient ad variants (ad_97 and ad_98) that meet the secondary metric limit.

## case_632 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_168 in scope_194 USD 155.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the budget, eligibility, and secondary metric constraints, and provides a clear, evidence-based decision for the rollout.

## case_634 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_37 in scope_653 USD 155.0. Balance USD 0.0.
- Gemini text audit PASS - The rationale correctly identifies ad_37 as the efficient choice meeting the secondary limit and correctly allocates the budget.

## case_635 — PASS

- Recomputed objective: {"optimal": true, "vertices_checked": 4}
- Verified brief, 2 placements and 13 citations. Rollout: ad_139 in scope_654 USD 130.0. Balance USD 0.0.
- Gemini text audit PASS - The decision correctly identifies ad_139 as the more efficient option (USD 5.09 vs USD 8.91 per outcome) and allocates the budget accordingly after confirming outcomes met the threshold.

## case_638 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 23 citations. Rollout: ad_188 in scope_1453 USD 150.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Check creative interpretation against original media.
- Gemini text audit PASS - Correctly authorized spend using the approved top 76% crop to remove conflicting storefront address details.

## case_639 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 1}
- Verified brief, 3 placements and 23 citations. Rollout: hold. Balance USD 150.0.
- Completed comparison attribution requires semantic and creative review.
- Check creative interpretation against original media.
- Gemini text audit PASS - Properly held ad variants from rollout because full uncropped assets failed address matching and rule constraints.

## case_640 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_189 in scope_1458 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies the Telugu treatment (ad_189) as the most efficient and adheres to the budget and eligibility constraints.

## case_641 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_190 in scope_1460 USD 120.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies the Telugu treatment (ad_190) as the most efficient and adheres to the budget and eligibility constraints.

## case_642 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 3}
- Verified brief, 3 placements and 19 citations. Rollout: ad_191 in scope_1462 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Gemini text audit PASS - The rationale correctly identifies ad_191 as the efficient variant and allocates budget, noting the pending audit status.

## case_643 — REVIEW

- Recomputed objective: {"optimal": true, "vertices_checked": 2}
- Verified brief, 3 placements and 19 citations. Rollout: ad_107 in scope_1464 USD 140.0. Balance USD 0.0.
- Completed comparison attribution requires semantic and creative review.
- Review proposed creative, active approval, signed scheduling and participant roster.
- Gemini text audit PASS - The rationale correctly identifies ad_107 as the compliant variant and allocates the full budget.
