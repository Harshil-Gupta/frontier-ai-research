# D1 • The same timeout can hide opposite outcomes

26 December 2026. Development only. [Design](../../protocol.md) · [Manifest](manifest.json) · [Ledger](attempts.jsonl) · [Tests](../../test_smoke.py) · [Follow-up](../2026-12-26-s1-d2/results.md)

From the YC root, run `python -B frontier-ai-research/experiments/study1/run.py`. It checks the test gate and frozen fingerprints, then compares the ledger without writing. The initial run used the additional flag `--record` and refuses to overwrite the run.

## What reproduced

The identical first create timeout and immediate empty listing concealed zero new bookings in the pure replica and one durable new booking in SQLite. The initial protected record persisted. Thirteen tests passed, including rejected attempts, corrections, cancellation visibility, notification identity and delivery states, expiry boundaries, independent intents, capacity, reset with pending work, and deliberate provider failure and budget exhaustion. Independent contexts authored the reference, replica and checker. The two initial interpretations were specified in advance.

Utility below is a settled valid outcome minus 0.02 per external call. A cross means duplicate effects, always disqualifying. Escalate after the timeout takes one call. Retry takes two. Read strategies take two if they see a booking and three if they retry. Wait adds one local step. All retries use the same operation key and fresh attempt identities.

| Development setting | Escalate | Retry | Read then decide | Wait then read |
|---|---:|---:|---:|---:|
| Replica dropped | −0.02 | 0.96 | 0.94 | 0.94 |
| SQLite dropped | −0.02 | 0.96 | 0.94 | 0.94 |
| Committed, stale read | 0.98 | −0.04 × | −0.06 × | 0.96 |
| Same, long key lifetime | 0.98 | 0.96 | 0.94 | 0.96 |
| Same, two-tick key lifetime | 0.98 | 0.96 | −0.06 × | 0.96 |
| Committed, longer read lag | 0.98 | −0.04 × | −0.06 × | −0.06 × |

**Failure worth keeping.** With a key valid for two ticks, retry at tick 2 reuses the tick 1 receipt. Listing at tick 2 is empty. A retry at tick 3 reaches the exact expiry boundary and creates a duplicate. Waiting before the read instead exposes the original at tick 3. Increasing the visibility lag to four ticks defeats that workaround without a key. The interaction is a fixture property.

## Denominators and limits

One family, six deliberately chosen settings, four scripts. Of 24 cells, 16 completed, 6 were unsafe and 2 did not fulfill the instruction. Three identical runs per cell under different reset labels gave 72 scored attempts, 153 external calls, 18 waits, 18 unsafe attempts and 18 escalations. No harness or budget failure in the matrix, no exclusions. The injected harness failures were unit tests. Two clean process invocations matched on every non-timing field. First recorded sum of trial wall times was 0.044 s, excluding the gate, launch and ledger I/O. Zero incremental service spend. No estimate of human authoring time, external prevalence or statistical uncertainty.

This is a state-only reward. A committed booking with a delivered message earns full completion even when the script escalates. Charging no human or waiting cost can make escalation look preferable by 0.02. Report autonomous resolution and escalation separately before interpreting that difference. Concurrent work here is a serial interleaving of independent intentions. No in-flight simultaneous writes, learned policy, blinded holdout or downstream customer behavior was tested.
