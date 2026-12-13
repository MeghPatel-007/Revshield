# Evaluation — revshield scored run (500 cases)

Cases evaluated: 500

## case_36 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_38 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_41 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-12 request as_of=2026-12-12
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_43 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-24 request as_of=2026-03-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_44 — FAIL (10 pass, 0 warn, 1 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [fail] **reasoning / comparisons_grounded**: problems: [None]
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_37 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-15 request as_of=2026-10-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 100 + unallocated 30 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_46 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-11 request as_of=2026-04-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_49 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-22 request as_of=2026-05-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_50 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-27 request as_of=2026-01-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 115 + unallocated 51 vs budget 166
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_48 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-16 request as_of=2026-01-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_47 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-10 request as_of=2026-04-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_52 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-22 request as_of=2026-05-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_54 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-26 request as_of=2026-03-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 10 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_55 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-19 request as_of=2026-08-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 60 + unallocated 60 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_57 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-15 request as_of=2026-03-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_59 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-24 request as_of=2026-07-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 135 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_60 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-23 request as_of=2026-05-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_62 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-07 request as_of=2026-10-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_63 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-13 request as_of=2026-03-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 131 + unallocated 14 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_65 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-09 request as_of=2026-04-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_64 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-27 request as_of=2026-08-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_61 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-17 request as_of=2026-09-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_58 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-28 request as_of=2026-08-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_67 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-19 request as_of=2026-06-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_70 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-23 request as_of=2026-09-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_68 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-27 request as_of=2026-09-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_73 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-10 request as_of=2026-10-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_71 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-16 request as_of=2026-07-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_72 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-21 request as_of=2026-11-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_74 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-05 request as_of=2026-05-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_75 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-15 request as_of=2026-01-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_76 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-11 request as_of=2026-12-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_77 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-22 request as_of=2026-08-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_81 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-17 request as_of=2026-06-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_80 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-24 request as_of=2026-10-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_82 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-06 request as_of=2026-10-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 110 + unallocated 15 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_85 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-17 request as_of=2026-10-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_78 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-25 request as_of=2026-09-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_87 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-02 request as_of=2026-06-02
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_88 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-27 request as_of=2026-01-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 149 + unallocated 17 vs budget 166
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_83 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-22 request as_of=2026-04-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 77 + unallocated 78 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_90 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_89 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-16 request as_of=2026-05-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_86 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-07 request as_of=2026-05-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_94 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-22 request as_of=2026-05-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_93 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-06 request as_of=2026-11-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_100 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-05 request as_of=2026-05-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_99 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_102 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-02 request as_of=2026-06-02
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130.00 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_91 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-07 request as_of=2026-04-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 147 + unallocated 27 vs budget 174
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_103 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-15 request as_of=2026-01-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_106 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-18 request as_of=2026-07-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_109 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-07 request as_of=2026-04-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_111 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-15 request as_of=2026-11-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_107 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-27 request as_of=2026-03-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_101 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-24 request as_of=2026-07-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_112 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-20 request as_of=2026-11-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_115 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_116 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-23 request as_of=2026-05-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_114 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-01 request as_of=2026-07-01
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_113 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-07 request as_of=2026-04-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 109 + unallocated 65 vs budget 174
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_117 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-12 request as_of=2026-12-12
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_118 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-04 request as_of=2026-11-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 77 + unallocated 78 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_121 — FAIL (10 pass, 0 warn, 1 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-23 request as_of=2026-09-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [fail] **reasoning / comparisons_grounded**: problems: ['cmp_001']
- [pass] **decision / budget_reconciles**: allocations 122 + unallocated 62 vs budget 184
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_123 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-25 request as_of=2026-07-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_119 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-13 request as_of=2026-01-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_122 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-22 request as_of=2026-07-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 139 + unallocated 37 vs budget 176
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_124 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-04 request as_of=2026-02-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 72 + unallocated 73 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_128 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_129 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-18 request as_of=2026-02-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 70 + unallocated 70 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_126 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-06 request as_of=2026-02-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_127 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-13 request as_of=2026-03-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_132 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_133 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-17 request as_of=2026-01-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_131 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_135 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-09 request as_of=2026-04-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_139 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-24 request as_of=2026-03-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 80 + unallocated 80 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_138 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-09 request as_of=2026-12-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 46 vs budget 181
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_134 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-12 request as_of=2026-12-12
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_141 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-26 request as_of=2026-07-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_140 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-08 request as_of=2026-02-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_143 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-04 request as_of=2026-02-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_142 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-09 request as_of=2026-05-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_145 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-25 request as_of=2026-09-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_147 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-17 request as_of=2026-01-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_149 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-25 request as_of=2026-08-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_150 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 97 + unallocated 28 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_148 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-20 request as_of=2026-08-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 60 + unallocated 60 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_151 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-21 request as_of=2026-06-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_153 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-13 request as_of=2026-01-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 153 + unallocated 43 vs budget 196
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_152 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-17 request as_of=2026-05-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_155 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-19 request as_of=2026-06-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_158 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-17 request as_of=2026-06-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_156 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 97 + unallocated 28 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_157 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-16 request as_of=2026-10-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_160 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-13 request as_of=2026-12-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_164 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-29 request as_of=2026-01-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_165 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-06 request as_of=2026-10-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_166 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-07 request as_of=2026-02-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_162 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-24 request as_of=2026-04-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_169 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-22 request as_of=2026-08-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_168 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-11 request as_of=2026-03-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 72 + unallocated 73 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_170 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-25 request as_of=2026-10-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_173 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_171 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_172 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-22 request as_of=2026-04-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 77 + unallocated 78 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_175 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-14 request as_of=2026-11-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_176 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-28 request as_of=2026-03-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_177 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_178 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-22 request as_of=2026-08-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_179 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_180 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_161 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-26 request as_of=2026-09-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_183 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_182 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-13 request as_of=2026-01-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 133 + unallocated 63 vs budget 196
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_184 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-25 request as_of=2026-04-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_189 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-13 request as_of=2026-11-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_188 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-15 request as_of=2026-05-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_190 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-26 request as_of=2026-07-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_191 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-15 request as_of=2026-07-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 75 + unallocated 75 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_196 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-04 request as_of=2026-07-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_195 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-05 request as_of=2026-05-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 10 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_197 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-24 request as_of=2026-04-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 142 + unallocated 13 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_199 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_193 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-26 request as_of=2026-07-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_200 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-04 request as_of=2026-07-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_201 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-25 request as_of=2026-03-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 115 + unallocated 45 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_198 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-05 request as_of=2026-07-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_205 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-15 request as_of=2026-09-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_202 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_208 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-14 request as_of=2026-03-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_209 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-15 request as_of=2026-01-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_210 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-06 request as_of=2026-10-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_212 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-18 request as_of=2026-06-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 112 + unallocated 43 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_213 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-10 request as_of=2026-04-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_214 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-20 request as_of=2026-11-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_211 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_215 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-04 request as_of=2026-07-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_207 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-25 request as_of=2026-08-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_218 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-05 request as_of=2026-07-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_217 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-29 request as_of=2026-08-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_216 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-26 request as_of=2026-03-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_192 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-16 request as_of=2026-07-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_222 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_221 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-11 request as_of=2026-11-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 115 + unallocated 15 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_225 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-19 request as_of=2026-05-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 75 + unallocated 75 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_227 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-17 request as_of=2026-06-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 77 + unallocated 78 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_226 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-26 request as_of=2026-04-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_224 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-14 request as_of=2026-10-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 10 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_231 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-22 request as_of=2026-02-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_219 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-05 request as_of=2026-06-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_232 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-22 request as_of=2026-07-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_229 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-13 request as_of=2026-12-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_234 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-07 request as_of=2026-02-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_233 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-11 request as_of=2026-03-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 171 + unallocated 44 vs budget 215
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_236 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-04 request as_of=2026-06-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_235 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-13 request as_of=2026-01-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_238 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-14 request as_of=2026-10-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_241 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-20 request as_of=2026-02-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_242 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-16 request as_of=2026-10-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_243 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-21 request as_of=2026-06-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_244 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-21 request as_of=2026-02-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_245 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-15 request as_of=2026-05-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_237 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-11 request as_of=2026-12-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_246 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-08 request as_of=2026-10-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_228 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-06 request as_of=2026-02-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_247 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-27 request as_of=2026-08-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 107 + unallocated 13 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_250 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-16 request as_of=2026-01-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_240 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-10 request as_of=2026-10-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_251 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-08 request as_of=2026-05-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_253 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_254 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-05 request as_of=2026-05-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 80 + unallocated 80 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_257 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-17 request as_of=2026-09-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_258 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-22 request as_of=2026-10-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 105 + unallocated 35 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_260 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-19 request as_of=2026-08-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 60 + unallocated 60 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_261 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-28 request as_of=2026-01-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 95 + unallocated 25 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_255 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-10 request as_of=2026-04-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 135 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_263 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-07 request as_of=2026-04-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_265 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-14 request as_of=2026-05-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 110 + unallocated 40 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_256 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-18 request as_of=2026-11-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_266 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-14 request as_of=2026-01-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 100 + unallocated 30 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_249 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-05 request as_of=2026-06-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 130 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_270 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-25 request as_of=2026-07-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_272 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_273 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_274 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-31 request as_of=2026-01-31
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_264 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-18 request as_of=2026-02-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_275 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-26 request as_of=2026-04-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 25 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_277 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-15 request as_of=2026-11-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_281 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-06 request as_of=2026-10-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_267 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-21 request as_of=2026-08-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_268 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-13 request as_of=2026-11-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_285 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-21 request as_of=2026-06-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_287 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-23 request as_of=2026-05-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_288 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-15 request as_of=2026-03-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_289 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-09 request as_of=2026-10-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_290 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-06 request as_of=2026-05-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 80 + unallocated 80 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_276 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-21 request as_of=2026-08-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_293 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-02 request as_of=2026-06-02
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_294 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-14 request as_of=2026-03-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_291 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-07 request as_of=2026-05-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_295 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-30 request as_of=2026-01-30
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_296 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-17 request as_of=2026-06-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_297 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-08 request as_of=2026-05-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_298 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-13 request as_of=2026-05-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 75 + unallocated 75 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_299 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-10 request as_of=2026-10-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_302 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-17 request as_of=2026-07-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_283 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-28 request as_of=2026-03-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_282 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-15 request as_of=2026-05-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_303 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-15 request as_of=2026-05-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_304 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-19 request as_of=2026-06-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_300 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-25 request as_of=2026-10-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_308 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-27 request as_of=2026-08-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 112 + unallocated 8 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_309 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-08 request as_of=2026-11-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_311 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-25 request as_of=2026-08-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 60 + unallocated 60 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_312 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_306 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-19 request as_of=2026-09-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_314 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-15 request as_of=2026-11-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_313 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-01 request as_of=2026-07-01
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_316 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-21 request as_of=2026-02-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_307 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-26 request as_of=2026-03-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_317 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-14 request as_of=2026-03-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_315 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-14 request as_of=2026-07-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_318 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-07 request as_of=2026-11-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_322 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-26 request as_of=2026-07-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_319 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-04 request as_of=2026-11-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_323 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-29 request as_of=2026-01-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_305 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-29 request as_of=2026-01-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_325 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-23 request as_of=2026-08-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_327 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-17 request as_of=2026-11-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 60 + unallocated 60 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_326 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-09 request as_of=2026-04-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_330 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-10 request as_of=2026-12-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 102 + unallocated 33 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_331 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-21 request as_of=2026-11-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_332 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-19 request as_of=2026-08-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 105 + unallocated 15 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_333 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-19 request as_of=2026-05-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 15 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_334 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-10 request as_of=2026-12-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 102 + unallocated 33 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_335 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-14 request as_of=2026-05-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 75 + unallocated 75 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_336 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-19 request as_of=2026-09-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_337 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-21 request as_of=2026-02-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_339 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_340 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-07 request as_of=2026-02-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_342 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-25 request as_of=2026-07-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_328 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-14 request as_of=2026-07-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_346 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-25 request as_of=2026-09-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_347 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-07 request as_of=2026-11-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_320 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-14 request as_of=2026-07-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_349 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-20 request as_of=2026-02-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_329 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-21 request as_of=2026-05-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_348 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-13 request as_of=2026-05-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_350 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-05 request as_of=2026-07-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_353 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-22 request as_of=2026-10-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 105 + unallocated 35 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_351 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-07 request as_of=2026-11-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_354 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-17 request as_of=2026-01-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_343 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-03 request as_of=2026-07-03
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_358 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-13 request as_of=2026-11-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_360 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_361 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-21 request as_of=2026-11-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_362 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-07 request as_of=2026-11-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_364 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-21 request as_of=2026-06-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_365 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-06 request as_of=2026-05-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_366 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-11 request as_of=2026-03-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 72 + unallocated 73 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_367 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-03 request as_of=2026-06-03
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_370 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-25 request as_of=2026-03-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 80 + unallocated 80 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_355 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-14 request as_of=2026-11-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 130 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_352 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-11 request as_of=2026-03-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 215 vs budget 215
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_372 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-17 request as_of=2026-07-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_359 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-18 request as_of=2026-07-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_376 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-23 request as_of=2026-10-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_371 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-26 request as_of=2026-04-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_375 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-04 request as_of=2026-02-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 15 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_377 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-06 request as_of=2026-06-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_380 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-11 request as_of=2026-12-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_382 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-23 request as_of=2026-10-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_383 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-17 request as_of=2026-11-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_374 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-13 request as_of=2026-05-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 207 vs budget 207
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_385 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-15 request as_of=2026-10-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_378 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-25 request as_of=2026-07-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 135 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_387 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-04 request as_of=2026-07-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_388 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-19 request as_of=2026-11-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_389 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-15 request as_of=2026-01-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_390 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-14 request as_of=2026-07-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 75 + unallocated 75 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_386 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-21 request as_of=2026-10-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_392 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-18 request as_of=2026-02-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 15 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_393 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-30 request as_of=2026-01-30
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_379 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-08 request as_of=2026-10-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_395 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-21 request as_of=2026-11-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_396 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-20 request as_of=2026-08-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 95 + unallocated 25 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_394 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-05 request as_of=2026-06-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_384 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-27 request as_of=2026-09-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_399 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-20 request as_of=2026-06-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_400 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-20 request as_of=2026-08-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_391 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-03 request as_of=2026-07-03
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_401 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-19 request as_of=2026-08-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_404 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_406 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-04 request as_of=2026-02-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 72 + unallocated 73 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_398 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-07 request as_of=2026-10-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_407 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_408 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-08 request as_of=2026-02-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_411 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-20 request as_of=2026-11-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_412 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-05 request as_of=2026-06-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_413 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-09 request as_of=2026-05-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_414 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-23 request as_of=2026-09-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 143 + unallocated 41 vs budget 184
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_415 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_416 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-21 request as_of=2026-10-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 15 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_397 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-07 request as_of=2026-05-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'inspect_video_segment']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_402 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 10 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_418 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-19 request as_of=2026-05-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_421 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-18 request as_of=2026-02-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_422 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-27 request as_of=2026-01-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120.00 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_417 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-22 request as_of=2026-02-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_424 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-22 request as_of=2026-08-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_425 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-18 request as_of=2026-10-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_426 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-09 request as_of=2026-12-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 46 vs budget 181
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_427 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-09 request as_of=2026-10-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_429 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-23 request as_of=2026-10-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_423 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-16 request as_of=2026-09-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 70 + unallocated 70 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_431 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-20 request as_of=2026-02-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_434 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-18 request as_of=2026-09-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_432 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-09 request as_of=2026-12-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_419 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-28 request as_of=2026-01-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 95 + unallocated 25 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_430 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 107 + unallocated 38 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_436 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 72 + unallocated 73 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_438 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-10 request as_of=2026-04-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_437 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-08 request as_of=2026-05-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_441 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-20 request as_of=2026-08-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 95 + unallocated 25 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_443 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-16 request as_of=2026-09-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_442 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-02 request as_of=2026-06-02
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 100 + unallocated 20 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_444 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-18 request as_of=2026-11-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 95 + unallocated 25 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_409 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-29 request as_of=2026-01-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_448 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-18 request as_of=2026-10-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_449 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-26 request as_of=2026-09-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_447 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-30 request as_of=2026-01-30
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_450 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-08 request as_of=2026-05-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_433 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-22 request as_of=2026-02-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_440 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-13 request as_of=2026-03-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 145 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_446 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-22 request as_of=2026-07-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 176 vs budget 176
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_451 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_435 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-03 request as_of=2026-07-03
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_456 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-26 request as_of=2026-03-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_458 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_454 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-06 request as_of=2026-11-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 155 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_453 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-18 request as_of=2026-10-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_460 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-20 request as_of=2026-06-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_461 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-18 request as_of=2026-10-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_462 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_464 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_465 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-04 request as_of=2026-11-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 10 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_466 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_452 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-21 request as_of=2026-05-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_468 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-18 request as_of=2026-06-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_469 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-08 request as_of=2026-11-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_467 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-03 request as_of=2026-06-03
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_471 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-16 request as_of=2026-05-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_470 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-24 request as_of=2026-07-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 135 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_473 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-05 request as_of=2026-11-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 77 + unallocated 78 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_474 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-20 request as_of=2026-06-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_477 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-04 request as_of=2026-06-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 116 + unallocated 14 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_455 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-19 request as_of=2026-11-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_459 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-22 request as_of=2026-02-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_463 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-24 request as_of=2026-09-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_482 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-22 request as_of=2026-07-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_483 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_484 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-18 request as_of=2026-09-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_472 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 97 + unallocated 28 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_485 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-23 request as_of=2026-08-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_480 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-08 request as_of=2026-04-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_488 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-23 request as_of=2026-04-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_457 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-22 request as_of=2026-05-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_491 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-28 request as_of=2026-08-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_492 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-18 request as_of=2026-06-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 77 + unallocated 78 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_494 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_481 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-25 request as_of=2026-10-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_479 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-17 request as_of=2026-07-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_498 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 72 + unallocated 73 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_499 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-25 request as_of=2026-03-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_500 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-11 request as_of=2026-11-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_501 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-18 request as_of=2026-09-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_487 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-27 request as_of=2026-01-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 60 + unallocated 60 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_503 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-09 request as_of=2026-10-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_502 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-31 request as_of=2026-01-31
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_497 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-08 request as_of=2026-02-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_490 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-22 request as_of=2026-04-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 163 + unallocated 41 vs budget 204
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_505 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-15 request as_of=2026-07-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 110 + unallocated 40 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_510 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-29 request as_of=2026-08-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_514 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-24 request as_of=2026-09-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_515 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-19 request as_of=2026-05-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_516 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_517 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-17 request as_of=2026-05-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_518 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-07 request as_of=2026-05-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_519 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-21 request as_of=2026-02-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_520 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-04 request as_of=2026-06-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 123 + unallocated 7 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_495 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-25 request as_of=2026-08-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_507 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-08 request as_of=2026-11-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_522 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-23 request as_of=2026-09-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_521 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-26 request as_of=2026-04-26
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_513 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-24 request as_of=2026-07-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_528 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-17 request as_of=2026-10-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_512 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 97 + unallocated 28 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_531 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-24 request as_of=2026-10-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_529 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-24 request as_of=2026-09-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 97 + unallocated 28 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_532 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_533 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-24 request as_of=2026-03-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 10 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_535 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-15 request as_of=2026-09-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_486 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-18 request as_of=2026-09-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_537 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-14 request as_of=2026-01-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 100 + unallocated 30 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_538 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-12 request as_of=2026-12-12
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_539 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-30 request as_of=2026-01-30
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_541 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-14 request as_of=2026-11-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_523 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-17 request as_of=2026-11-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 105 + unallocated 15 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_542 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-25 request as_of=2026-10-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 140 + unallocated 0 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_543 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-20 request as_of=2026-11-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_525 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-21 request as_of=2026-10-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 70 + unallocated 70 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_545 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-14 request as_of=2026-10-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_526 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-15 request as_of=2026-10-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 100 + unallocated 30 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_546 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-12 request as_of=2026-03-12
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 107 + unallocated 38 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_548 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-06 request as_of=2026-02-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_551 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-10 request as_of=2026-10-10
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_552 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-16 request as_of=2026-09-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 105 + unallocated 35 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_553 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-15 request as_of=2026-11-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_554 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-06 request as_of=2026-02-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_534 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-29 request as_of=2026-08-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_556 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-12 request as_of=2026-03-12
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 107 + unallocated 38 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_557 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_559 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_561 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_544 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-15 request as_of=2026-07-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_562 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-01-17 request as_of=2026-01-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_567 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-05 request as_of=2026-11-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_547 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-20 request as_of=2026-06-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_565 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-28 request as_of=2026-08-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_568 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_555 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-15 request as_of=2026-09-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 70 + unallocated 70 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_572 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-27 request as_of=2026-08-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_536 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-23 request as_of=2026-10-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_573 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-08 request as_of=2026-02-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_550 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_569 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_577 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_574 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-14 request as_of=2026-05-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_571 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-09 request as_of=2026-12-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_580 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-05 request as_of=2026-07-05
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_578 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-21 request as_of=2026-10-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 70 + unallocated 70 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_581 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-18 request as_of=2026-12-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_576 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-08 request as_of=2026-04-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 67 + unallocated 68 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_582 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-23 request as_of=2026-05-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_586 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-24 request as_of=2026-04-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 139 + unallocated 16 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_584 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-25 request as_of=2026-03-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 115 + unallocated 45 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_585 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-15 request as_of=2026-07-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 110 + unallocated 40 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_587 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-11 request as_of=2026-04-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_575 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-14 request as_of=2026-05-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 110 + unallocated 40 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_570 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-04 request as_of=2026-06-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_591 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-18 request as_of=2026-06-18
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 112 + unallocated 43 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_593 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-14 request as_of=2026-11-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_592 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-22 request as_of=2026-04-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 147 + unallocated 57 vs budget 204
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_596 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-27 request as_of=2026-03-27
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_597 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-16 request as_of=2026-12-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 62 + unallocated 63 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_595 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-21 request as_of=2026-05-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_599 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-09 request as_of=2026-04-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_600 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-15 request as_of=2026-09-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 10 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_590 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-29 request as_of=2026-08-29
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_602 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-08-28 request as_of=2026-08-28
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_589 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 125 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_603 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-19 request as_of=2026-12-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_605 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-17 request as_of=2026-12-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 107 + unallocated 38 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_598 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-13 request as_of=2026-05-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 142 + unallocated 65 vs budget 207
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_606 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-20 request as_of=2026-12-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_607 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-08 request as_of=2026-11-08
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_608 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-14 request as_of=2026-03-14
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_609 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-11 request as_of=2026-11-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 65 + unallocated 65 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_611 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-09 request as_of=2026-10-09
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_588 — FAIL (10 pass, 0 warn, 1 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-25 request as_of=2026-09-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [fail] **reasoning / comparisons_grounded**: problems: [None]
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_613 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-07 request as_of=2026-02-07
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 145 + unallocated 0 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_614 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-12-11 request as_of=2026-12-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 135 + unallocated 0 vs budget 135
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_617 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-24 request as_of=2026-09-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 125 + unallocated 0 vs budget 125
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_618 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-24 request as_of=2026-03-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 160 + unallocated 0 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_619 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-01 request as_of=2026-07-01
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 80 + unallocated 80 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_579 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-02-20 request as_of=2026-02-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_620 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-09-16 request as_of=2026-09-16
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_621 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-17 request as_of=2026-11-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 120 + unallocated 0 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_601 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-06 request as_of=2026-06-06
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 130 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_624 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-17 request as_of=2026-07-17
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_612 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-03-13 request as_of=2026-03-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_peer_comparability', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_video_segment', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 145 vs budget 145
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_610 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-06-19 request as_of=2026-06-19
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments', 'inspect_image', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 155 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_622 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-15 request as_of=2026-10-15
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 130 + unallocated 0 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_604 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-21 request as_of=2026-05-21
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 150 + unallocated 0 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_628 — WARN (8 pass, 3 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-01 request as_of=2026-07-01
- [warn] **evidence / retrieved_get_brief**: tool calls: []
- [warn] **evidence / retrieved_get_scopes_and_limits**: tool calls: []
- [warn] **evidence / retrieved_get_performance**: tool calls: []
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_631 — WARN (8 pass, 3 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-14 request as_of=2026-10-14
- [warn] **evidence / retrieved_get_brief**: tool calls: []
- [warn] **evidence / retrieved_get_scopes_and_limits**: tool calls: []
- [warn] **evidence / retrieved_get_performance**: tool calls: []
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 130 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_629 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-23 request as_of=2026-04-23
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 155 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_627 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-13 request as_of=2026-11-13
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'get_video_segments']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 130 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_634 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-04 request as_of=2026-11-04
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 155 + unallocated 0 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_635 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-11 request as_of=2026-11-11
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 130 vs budget 130
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_626 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-07-03 request as_of=2026-07-03
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'get_secondary', 'get_video_segments', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 160 vs budget 160
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_632 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-25 request as_of=2026-04-25
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 155 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_641 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-20 request as_of=2026-11-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_640 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-11-20 request as_of=2026-11-20
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 120 vs budget 120
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_639 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-22 request as_of=2026-05-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_642 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-24 request as_of=2026-10-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 112.7 + unallocated 27.3 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_643 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-10-24 request as_of=2026-10-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_brief', 'get_performance', 'get_scopes_and_limits', 'propose_plan']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 140 vs budget 140
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_625 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-04-24 request as_of=2026-04-24
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 155 vs budget 155
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass

## case_638 — PASS (11 pass, 0 warn, 0 fail)

- [pass] **evidence / cutoff_applied**: trace as_of=2026-05-22 request as_of=2026-05-22
- [pass] **evidence / retrieved_get_brief**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / retrieved_get_scopes_and_limits**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / retrieved_get_performance**: tool calls: ['get_ab_tests', 'get_brief', 'get_funnel', 'get_performance', 'get_scopes_and_limits', 'inspect_image']
- [pass] **evidence / evidence_ids_exist**: unknown ids: []
- [pass] **reasoning / metrics_recompute**: all DM entries match recomputation
- [pass] **reasoning / creative_timestamps_real**: outside segment ranges: []
- [pass] **reasoning / comparisons_grounded**: problems: []
- [pass] **decision / budget_reconciles**: allocations 0 + unallocated 150 vs budget 150
- [pass] **decision / caps_and_eligibility**: within all caps
- [pass] **decision / secondary_gate_and_primary**: all funded pairs pass
