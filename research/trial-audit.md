# Can a leaderboard change on the same attempts?

30 December 2026 IST · Week 3 · Offline engineering check with invented records

## Coverage review before implementation

| Existing check | What it establishes | Remaining question |
|---|---|---|
| [Terminal-Bench PR 3075](https://github.com/harbor-framework/terminal-bench/pull/3075) | The merged apply path compares sorted live and saved trial IDs before updating a submission. Its regression tests include a replaced trial. | How do two exported tables across multiple agents compare? |
| [Two-read demonstration](terminal_snapshot.py) | A mocked reader can return different attempts on two reads even when totals agree. | Does the same ID still belong to the same agent, configuration and task? |
| [Retail audit](../experiments/handoff-audit/audit.py) | Rejects duplicate task/trial slots in one archive, checks a fixed task grid and separates ties from reversals under different scoring assumptions. | Can arbitrary paired exports distinguish changed judgments from changed membership? |
| [Banking comparison](../experiments/handoff-audit/check_regrade.py) | Compares published scores inside retrieval groups. | Aggregates cannot establish attempt identity. |

Build only the cross-export check. Keep the upstream scoring and archive readers unchanged. Retire the extra checker if an existing tool handles this contract. The [follow-up screen](regrade-screen.md) did not establish an independent matched regrade.

## Fixed demonstration design

Use two invented agents with one configuration, two tasks and two attempts on each task. Compare counts within each agent, configuration and task against exact attempt matching. Reject repeated IDs within an agent and configuration. Require an unchanged set of keys, valid binary outcomes and equal per-task coverage across agents. Distinct version labels identify the two grading snapshots. Keep individual attempt IDs stable even if a grade changes.

Eight fixed cases. Accept unchanged rows, reversed row order, a changed judgment creating a tie and two changed judgments swapping unique leaders. Reject an ID replacement, a duplicate replacing another row, a missing row and a swap of IDs between tasks. Report false alarms and misses on these authored examples. Do not infer real-world detection rates. No training, model calls, benchmark execution, hidden data or independent holdout.

## What the checker caught

[Open the interactive comparison](../dashboard/trial-audit.html). Counts caught one invalid comparison and missed three. Identity matching caught all four. Neither blocked any of the four valid pairs. The cases were constructed to exercise these branches. This is a software check, with no estimate of error rates in real data.

| Only change between exports | Count check | Identity check | Consequence |
|---|---|---|---|
| None | Accept | Accept | A remains ahead |
| Row order reversed | Accept | Accept | A remains ahead |
| A's cancellation ID 4 replaced by 9 | Accept | Block | One missing, one added |
| A's ID 4 replaced by a second 3 | Accept | Block | Duplicate and missing |
| Last attempt removed | Block | Block | One missing |
| A's IDs 1 and 3 moved between tasks | Accept | Block | Same ID list, different task membership |
| One judgment changed | Accept | Accept | B draws level with A at 3/4 |
| Two judgments changed | Accept | Accept | A falls from 3/4 to 2/4, B rises from 2/4 to 3/4 |

The most informative control is the cross-task swap. It preserves every outcome, each task count and even the sorted list of IDs. Matching on task as well as ID catches it. This invented example makes no claim of a live upstream defect.

## Use the checker

Python 3, standard library only. Run from the project root.

```console
python -B research/trial_audit.py
python -B research/trial_audit.py research/trials-before.csv research/trials-after.csv
python -B research/test_trial_audit.py
```

The [checker](trial_audit.py) runs eight examples without arguments. With [before](trials-before.csv) and [after](trials-after.csv) it prints JSON identifying two changed judgments and a strict reversal. The [tests](test_trial_audit.py) also cover mixed configurations, ties in both directions, edits that cancel in aggregate, identical incomplete grids across versions with unequal agent coverage, malformed input and CLI exit codes.

Use UTF-8 CSV with exactly these six headers. Column order is flexible. Keep identifiers as opaque strings. Use synthetic or approved public data. The report includes identifiers.

| Field | Meaning |
|---|---|
| version | One unique snapshot label per file, different between files |
| agent | Stable agent or submission identifier |
| config | Comparison group. Encode benchmark, task version and shared test conditions here |
| task | Stable task identifier |
| trial_id | Unique attempt within agent and configuration. For task-local numbers, use a stable composite identifier from the original export |
| outcome | Binary 0 or 1. Do not fill unknown judgments with zero |

The key order in the JSON is agent, configuration, task, trial ID. Exit 0 means comparable, including ties or reversals. Exit 1 means a pairing or coverage failure. Exit 2 means bad input. A failure withholds rankings for the whole file pair. Compare one configuration at a time to isolate unrelated failures.

For each configuration, require at least two agents with identical task counts per task. Rank by total passes over all attempts, using exact integers since denominators match. Tasks with more attempts carry more weight. Pairwise reversals require strictly opposite score order. A tie appearing or disappearing is reported separately. Changed grades are descriptive. The checker cannot establish which grade is correct, detect silent ID reuse, verify identical interactions, or detect rows omitted from both files equally. Keep a separate immutable trial manifest and verify provenance before making research claims.

## Sources and scope

Reviewed the [upstream patch](https://github.com/harbor-framework/terminal-bench/commit/bcbb24f5f9ce513c06bd7a1c76e056dd08e4e5b6) and tests in PR 3075 on 30 December 2026. Did not run the upstream suite. The public [banking case](../dashboard/regrade.html) stays separate because we have no independently matched banking trial records here.
