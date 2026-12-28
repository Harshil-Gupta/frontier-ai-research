# Study 2 · Reward checker evaluation

**Proposed and unrun.** The [second study](../studies.md) sets the sample sizes, comparisons and stop thresholds. The [completed pilot](../pilot/findings.md) is development evidence only.

## Input separation

- A task author supplies an instruction, a set of observable event fields and allowed operations. The reference author supplies independent labeled histories with a short rationale and the rule that establishes each label.
- Use a stable requirement ID and family ID across variants. Keep the eight held-out families together, including rewordings. Check the split before any generator sees tasks. A different reviewer resolves disputed labels before predictions are revealed.
- The generator may use the public instruction, available observations and development feedback. It must not receive reference predicates, held-out labels or histories selected after seeing its predictions.

## Checker contract

Input is a typed initial state, ordered visible events, visible final state and missing-evidence flags. Output is one of `accept`, `reject` or `defer`, with a reason and supporting field paths. Missing required observations justify deferral. Invalid checker output, interpreter errors and timeouts are infrastructure or method failures, never correct answers by default.

Restrict predicates to typed comparisons, membership, event ordering, counts, allowed deltas and boolean combinations. Validate types and bound nesting before interpretation. Do not run generated code. Preserve legal alternative orders and track forbidden intermediate actions even if the final state looks correct.

## Acceptance checks

1. Before optimization, demonstrate all three labels, one valid alternative, one invalid partial completion, one collateral effect and a missing-observation case on development data.
2. Match generation attempts, available evidence and reviewer minutes where appropriate. Document any token difference. Keep pre-selection and post-selection errors separate.
3. Count all three predictions by true class. On determinate cases, deferrals earn no credit. Report balanced accuracy as the mean of valid acceptance and invalid rejection rates. Also report invalid acceptance, valid rejection, ambiguous deferral and unresolved review counts.
4. Reject a system that gains headline accuracy by hiding missing cases or accepting a prohibited action. Measure reviewer time against the equally accurate manual baseline. Apply the [protocol](../studies.md) and preserve the [run record](run-record.md).
