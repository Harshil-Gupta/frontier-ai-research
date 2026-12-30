# Can a passing retail score establish customer consent?

[Follow-up using all four published scores](retail-reliability.md) tightens the bounds below.

31 December 2026 IST · Exploratory reanalysis of public τ²-bench records

**At least 880 of 1,800 recorded passes (48.9%) fall on tasks where the reference changes the database and the pinned ALL scoring path has no active language check.** This is a lower bound on the size of a review pool. The number of unauthorized updates is unknown.

## A real task to inspect

Task 30 has two returns and a cancellation in its reference sequence. The [retail policy](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/data/tau2/domains/retail/policy.md) requires the agent to list details and obtain explicit confirmation before updating the database. The [task definition](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/data/tau2/domains/retail/tasks.json) even includes a communication target. But its reward basis includes DB and NL_ASSERTION only, and its list of natural-language assertions is empty. Tasks 31 and 32 also have inactive communication targets.

The [ALL branch](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/evaluator/evaluator.py) only adds the communication score when requested. [Empty assertions](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/evaluator/evaluator_nl_assertions.py) return 1. The [environment check](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/evaluator/evaluator_env.py) compares database hashes. For otherwise normally completed runs with identical database outcomes, changing only the customer's assent would leave these components unchanged. A correct final state alone cannot establish permission.

## How much of the benchmark does this affect?

Of 114 official retail tasks, 104 reference at least one cancel, return, exchange or modification tool. Of those, two specify DB alone and 66 include an empty assertion list alongside DB. Of these 68, 29 reference multiple updates. The remaining 36 have nonempty assertions. We did not assume those assertions verify consent. Reference calls describe the benchmark solution, not the actions an agent actually took.

We matched task IDs and revision to the [previous archive audit](../experiments/handoff-audit/results.md). Five submissions have four scored trials per task. Three incomplete archives were excluded. Each submission could earn at most 46 × 4 = 184 passes outside the 68 tasks. Subtract that capacity from its recorded successes, flooring at zero. For the narrower 29-task subset the capacity is 340.

| Submission | Recorded passes | Minimum on 68 | Minimum on 29 |
|---|---:|---:|---:|
| Claude Opus 4.5 | 363 | 179 | 23 |
| Claude Sonnet 4.5 | 330 | 146 | 0 |
| Gemini 3 Flash | 350 | 166 | 10 |
| GPT-5.2 high | 372 | 188 | 32 |
| Qwen3.5 397B A17B Think | 385 | 201 | 45 |
| Total | 1,800 | 880 | 110 |

The 110 are included in the 880. These are conservative counts from aggregate scores, not confidence intervals. The archived runs may have used different grading code or settings. This mapping uses the pinned revision and does not reconstruct historical scoring. A changed task mapping, different trial counts or an additional active confirmation check would require reanalysis.

## Next check

Prioritize tasks 30–32 across the five complete submissions (60 scheduled slots). Verify archive hashes, task definitions, scorer configuration and event ordering. For every successful write, match the latest proposed details to explicit customer assent before execution. Allow one assent covering multiple clearly specified actions. Invalidate it if material details change. Record missing context or ambiguous timing as unknown. Separate failed tool calls and trials without writes. Review without seeing rewards first, then join to recorded scores. Report counts by trial and by write. This targeted sample cannot estimate benchmark-wide prevalence.

The archive host failed DNS resolution during this review. No new transcript was graded. [Im's related preprint](https://arxiv.org/abs/2611.14581) already compares scoring methods and expected versus observed writes. Our question concerns consent for an otherwise expected write. Novelty remains open.

## Reproduce

Run `python -B research/retail_coverage.py` from the project root with the [task projection](retail_coverage.csv), [script](retail_coverage.py) and [saved aggregates](../experiments/handoff-audit/aggregate.json). For source verification append the path to the original retail tasks JSON from the link above. The script verifies its Git blob and every projected row. The evaluator interpretation is a manual source review.
