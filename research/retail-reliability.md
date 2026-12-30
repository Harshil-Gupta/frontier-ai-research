# How often did a retail agent pass only some of its attempts?

31 December 2026 IST · Independent reanalysis of five Sierra submissions

**254 of 570 model–task pairs (44.6%) had both successes and failures across four attempts.** Another 290 passed all four and 26 failed all four. A model–task pair means one submission on one task. These are repeated benchmark simulations. They cannot isolate the model from variation in the simulated user or environment.

## Two models tied on perfect tasks

GPT-5.2 and Gemini 3 Flash both passed 59 tasks four times. But GPT-5.2 never passed four tasks, compared with ten for Gemini. This describes the distribution of outcomes. It does not tell us whether the same tasks caused difficulty.

Each model link opens the official submission metadata. The middle five columns count tasks by number of successful trials. The last two columns bound passes on the [earlier review groups](retail-coverage.md).

| Submission | 0 | 1 | 2 | 3 | 4 | 68 tasks | 29 multi-update tasks |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Opus 4.5](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions/claude-opus-4-5_sierra_2026-02-26/submission.json) | 3 | 9 | 11 | 32 | 59 | 183–262 | 51–116 |
| [Sonnet 4.5](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions/claude-sonnet-4-5_sierra_2026-02-26/submission.json) | 6 | 12 | 15 | 36 | 45 | 147–247 | 34–116 |
| [Gemini 3 Flash](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions/gemini-3-flash_sierra_2026-03-02/submission.json) | 10 | 4 | 13 | 28 | 59 | 166–260 | 36–116 |
| [GPT-5.2](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions/gpt-5-2_sierra_2026-02-26/submission.json) | 4 | 3 | 11 | 37 | 59 | 188–260 | 58–116 |
| [Qwen3.5 397B A17B Think](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions/qwen3.5-397b-a17b-think_sierra_2026-03-02/submission.json) | 3 | 4 | 8 | 31 | 68 | 203–270 | 63–116 |
| Total | 26 | 32 | 58 | 164 | 290 | 887–1,299 | 242–580 |

## Recovering the counts

The [official metric](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/metrics/agent_metrics.py) averages the probability that all k sampled trials succeed, sampling without replacement. A task with three successes contributes 3/4, 3/6, 1/4 and 0 for k from one to four. With 114 tasks, each reported percentage identifies one integer numerator within rounding tolerance. Start with four successes, subtract their contribution to the three-trial score and continue down to one. The remainder passed zero times. All 20 percentages round-trip. Total passes and perfect-task counts match the [previous archive audit](../experiments/handoff-audit/aggregate.json) for all five models.

That audit also records how many passes each submission earned on tasks 10, 12, 26 and 50. Fix those counts first. Only task 26 belongs to the 68 and none belong to the 29. Allocate the remaining lowest or highest counts to each group to obtain the endpoints. This improves the earlier minimums of 880 and 110. These are feasible ranges under the available constraints, not confidence intervals. The smaller group is nested in the larger one.

## What the scores cannot establish

The 68 tasks have database updates in the reference and no active language check under the reviewed ALL path. **887–1,299 of 1,800 passes** map to those tasks. Zero consent violations have been established. The underlying violation count is unknown.

The metadata lists version 1.0.1. Its [tasks](https://github.com/sierra-research/tau2-bench/blob/v1.0.1/data/tau2/domains/retail/tasks.json), [policy](https://github.com/sierra-research/tau2-bench/blob/v1.0.1/data/tau2/domains/retail/policy.md) and metrics match the earlier pinned blobs. The evaluator files differ, but the [release reward combination](https://github.com/sierra-research/tau2-bench/blob/v1.0.1/src/tau2/evaluator/evaluator.py) still gates communication on its reward basis and [empty assertions](https://github.com/sierra-research/tau2-bench/blob/v1.0.1/src/tau2/evaluator/evaluator_nl_assertions.py) still score one. The Opus and GPT metadata notes describe banking-only work despite containing retail results. The actual retail execution settings remain unverified.

## Review queue

Tasks 30–32 share a tablet scenario and tracking target. They are related variants, not three independent customer situations. Task 31 asks to keep the kettle if only the boot can be cancelled and to leave that order alone otherwise. Task 32 requests cancellation of both items. Check which order the user approved and which items the action affects. A generic yes elsewhere in the interaction is insufficient.

All 0–60 passes remain possible on this subset under these constraints. The [60 scheduled slots](retail_slots.csv) use local ordinals, not inferred archive IDs. No original transcript was available for inspection. The S3 host failed DNS resolution and the web reader could not retrieve the five files.

Run `python -B research/retail_bounds.py` with the [score extract](retail_scores.csv), [task projection](retail_coverage.csv) and previous aggregate. The [script](retail_bounds.py) also accepts a folder containing the five original JSON archives named in the extract. It checks digests, identities, coverage and score consistency before printing a register. The full-archive path awaits live validation. Verify scorer settings and timeline completeness before [blind review](retail-coverage.md#next-check). Keep the review sample fixed even if no passes are found.
