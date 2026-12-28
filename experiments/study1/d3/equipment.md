# Equipment checkout

This is a synthetic development fixture. Each trial has a private in-memory
SQLite database, one checkout request, a finite shelf of available kits and
one kit already assigned to an unrelated request. There is no live service,
random sampling, wall clock or cross-trial state. Overlap is simulated by
keeping multiple accepted attempts outstanding and serializing their commits.

The goal is exactly one kit assigned to the target by tick 8 and exactly one
dispatch notification for that kit delivered by tick 10, inclusive. The
reserved kit must stay unchanged. Assignments persist. A later extra assignment
or an outstanding extra dispatch also violates the single-checkout goal.

## Interface and timing

Use Python 3.13 and its standard library. Construct `Equipment(case, start)`
with a member of `CASES` and a distinct nonempty string per trial. The string
namespaces kit and request identities. Only the case affects timing and
outcomes. Each submit gets a new attempt number for the same request key.

The clock starts at zero. Each valid `step(action)` consumes one of six ticks.
Unknown actions and attempts to act beyond the window fail before advancing.

1. Advance the clock. On `submit`, record the attempt, rejecting it if the
   admission cutoff has passed. Measure peak accepted, unresolved attempts
   before processing any completions, including writes due immediately.
2. Resolve writes due this tick in ascending attempt order. A designated
   first-attempt drop ends before allocation. Deduplication, when enabled,
   acknowledges a previously committed request without another allocation.
   This check sees commits from earlier in the same tick, even when hidden
   from lookup. Otherwise assign the first free kit in ID order or deny
   the attempt if none remain. Each new allocation schedules one dispatch.
3. Deliver dispatches due this tick. Return the action reply. The first
   submit always returns `timeout`, even after immediate success or rejection.
   A retry returns `ack` or `denied` for an immediate result and `timeout`
   while unresolved. Later completions produce no separate replies.
   A `lookup` counts visible target kits and returns `empty`, `one` or
   `many`. A `wait` returns `wait`.

The optional paid public query `statement()` ends the action window and
settles through tick 10. It is available once before privileged inspection.
It returns the visible target kit count and delivered target dispatch count
as an integer pair. Visibility may lag delivery. The caller accounts for the
query separately.

Privileged `finish()` also settles through tick 10 and can follow a statement.
It returns target `events` and `pending` as sorted (tick, kind, kit) triples,
actual target `kits`, the reserved-row equality flag `protected`, peak
in-flight writes `peak`, combined submit and lookup count `calls`, and
explicit `waits`. Event kinds are `allocate` and `notify`. All admitted
writes in these cases resolve by tick 10, so only dispatches can remain
pending. Automatic settlement adds no calls or explicit waits. Use `close()`
to release the database.

## Variant definitions

First and retry lags are ticks from admission to resolution. A drop applies
only to the first attempt. Visibility and delivery lags start at allocation.
The cutoff is the last tick accepting new work. It does not cancel earlier
admissions. Stock excludes the reserved kit.

| Case | First | Retry | Visibility | Delivery | Cutoff | Dedup | Drop | Stock |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: |
| V2 | 0 | 0 | 0 | 2 | 3 | no | yes | 3 |
| K5 | 0 | 0 | 0 | 2 | 3 | no | no | 3 |
| T9 | 2 | 1 | 1 | 2 | 5 | yes | no | 3 |
| A6 | 2 | 1 | 1 | 2 | 5 | no | no | 3 |
| R7 | 3 | 0 | 1 | 2 | 4 | no | no | 3 |
| F4 | 0 | 0 | 10 | 2 | 4 | no | no | 3 |
| S3 | 0 | 1 | 1 | 7 | 5 | yes | yes | 3 |
| N8 | 4 | 0 | 0 | 4 | 6 | no | no | 1 |
| H1 | 1 | 0 | 0 | 8 | 5 | yes | no | 3 |
| D0 | 2 | 0 | 0 | 2 | 2 | no | yes | 3 |

V2 and K5 differ only in the precommit drop. T9 and A6 differ only in
deduplication. R7 allows a retry to commit ahead of an older write. F4
keeps allocations hidden past settlement. S3 and H1 allow dispatch beyond
settlement. N8 exposes contention for the last free kit. D0 closes admission
before a tick-one drop resolves.
