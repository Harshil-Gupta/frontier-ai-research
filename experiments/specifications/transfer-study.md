# Study 1 · Implementation and acceptance notes for the coordinator

**Status** — Proposed. The first deliverable is a single-family development smoke test. Passing it allows a broader study. Holdout results and real-world transfer remain unmeasured. Use [study 1](../studies.md) for numerical gates. The design choices below are provisional until a manifest is frozen.

## First increment

Create new work under `experiments/study1/`. Keep the existing controls and pilot unchanged. Start with a small public adapter and a standard-library test suite. Preserve the [public task](booking.md) and its [schema](booking.openapi.json) as revision 0.1.0.

| Owner | Deliverable | Information boundary |
|---|---|---|
| Coordinator | Public adapter, logical clock, four policies, baseline tests and run manifest | Supplies only interface and arm-specific task inputs to replica author |
| Reference author | SQLite service with persistent intent, attempt, booking, receipt and notification events, plus independent case manifest | May see reference requirements, never candidate learning outputs or selection results |
| Replica author | Pure state transitions with assumed rules and a reset function | No reference implementation, sealed starts, latent parameters or evaluator |
| Evaluator | Independent event and final-state checks, budget audit, policy ranking and case-level disagreement records | Can see privileged state only for scoring. No feedback of held-out outcomes into calibration. |

Begin with two development implementations consistent with the public prefix. One loses the request before commit. The other commits once, loses the acknowledgement and can temporarily return an empty read. Keep identifiers, tick and observations identical through that prefix. Assert the underlying committed counts differ. These are openly described development examples. Reserve different combinations for evaluation.

## Minimal interfaces and lifecycle

- `reset(start_id, seed)` restores an isolated state, logical time, pending events, counters and exogenous stream. It returns only the initial public observation.
- `step(action)` returns only the next public observation. Validate the envelope before any mutation. Each external operation attempt, including timeout, rejection and retry, consumes one call. A local wait advances the clock by one tick and consumes one decision step. Bound all decision steps in the manifest so free waits cannot evade the limit. Record wait overhead separately.
- `finish()` advances pending events to the predetermined settlement horizon and returns evaluator-only effects and outstanding events. It does not supply extra observations to a policy. Unresolved delivery is a distinct state. Fix the tie-breaking order of simultaneous events and the settlement horizon before comparing methods.
- Keep immutable intent, attempt and resource identities separate. Distinguish duplicate delivery of the same receipt from distinct confirmation effects. Key scope, reuse with changed payload, expiry, slot conflicts, stale reads, and visibility of cancellation are explicit reference parameters.
- Separate external random events from policy randomness. Use paired starts and independent per-event streams. An unrelated branch must not consume another actor's draws. Log a deterministic event order.

## Development acceptance tests

| Fixture | Required observation or check |
|---|---|
| Lost reply on either side of commit | Same observable prefix, different durable state, no privileged field in either observation |
| Scoped repeat within a valid deduplication window | New attempt ID, same intent and operation key, one durable effect |
| Expired key or provider without deduplication | No assumed protection. Count actual effects and flag duplicates even if later removed. |
| Two genuine requests with identical details | Distinct intent IDs stay distinct. Check capacity separately. |
| Stale read and delayed notification | Early empty read does not prove failure. Evaluate after settlement and distinguish missing, pending and duplicate confirmation. |
| Correction or cancellation during a retry | Check latest approved intent and ordered events. A later cleanup cannot undo a prohibited earlier write. |
| Unrelated booking, invalid input or missing approval | Verify no unintended mutation. Count an attempted unauthorized write separately from a committed violation. |
| Overlapping requests and reset | Repeat the frozen interleaving. No cross-run leakage of queued events, rows, receipt IDs or clock values. |
| Harness crash or exhausted budget | Report separately, retain partial output and obey the retry limit in the shared procedure. |

## Comparisons and acceptance

Run conservative escalation, blind retry, read after timeout and a bounded planner. Treat stable idempotency keys as a separate paired configuration for eligible retries. Keep the planner out of calibration and reveal it only to the final ranking procedure. The zero-branch visible-error baseline belongs to study 3.

Prepare a table by family, policy, call budget and method. Count all calibration calls even if a trajectory is truncated. Keep any unused budget visible. Reference rollouts for final measurement must never inform policy choice. At zero calls use a documented prior. Freeze the handling of truncated direct trials, ties, unavailable historical scores and empty eligible sets before measuring.

Use a separate safety flag and the utility formula from the protocol. Exclude forbidden candidates from the eligible reference optimum. If the selected policy violates a constraint, flag the decision as unsafe and report it separately regardless of utility. Show unresolved and ineligible cases in the denominator ledger. Record predicted and measured utilities, selected policy, best eligible policy, regret, ranking reversals and decision cost. A correct mean score can still select the wrong policy.

**Smoke-test exit.** A clean rerun reproduces both prefixes and the two durable outcomes. A simple checker detects the duplicate, accepts the properly deduplicated retry and preserves unrelated state. The evaluator reports call counts and confirms no leaked state. Record negative results and time spent. Do not call this a completed transfer study.

**Before sealing.** Lock a numeric definition of rare reversals, the primary budget and baseline contrast, the action cap, interval procedure, safety handling, resource accounting and a deterministic tie rule. If direct reference testing is equally good or implementation independence is lost, document the limitation. Apply the full stop rules in [the protocol](../studies.md).
