# Did a missing handoff change the winner?

27 December 2026. [Protocol and amendments](protocol.md) · [Archive audit](audit.py) · [Aggregate and source hashes](aggregate.json) · [Version check](check_update.py) · [Source review](../../market/customer-evidence.md)

**The retail handoff sensitivity broke a tie but left the leader unchanged.** A separate retail rerun changed two pairwise comparisons. In a third check, the maintainers' banking regrade changed the pass¹ winner among three terminal submissions. See the [banking comparison](banking.md). None establishes a wrong production release.

## Fixed traces

We reconstructed eight Sierra text submissions from the [public metadata](https://github.com/sierra-research/tau2-bench/tree/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions). Each lists four trials on the same 114 retail tasks. The [issue](https://github.com/sierra-research/tau2-bench/issues/384#issuecomment-7593047404) describes nine submissions but reports a total consistent with eight full sets. The precise membership of the author's sample remains unverified. This audit was informed by the [follow-up correction](https://github.com/sierra-research/tau2-bench/issues/384#issuecomment-7593932059).

A confirmed handoff requires an assistant call matched by ID to a successful tool result. The two sensitivities remove credit from previously passing trials on tasks 10, 12, 26 and 50. The first targets only missing results ending with a transfer marker. The second targets every missing result on these tasks, even ordinary stops. The second deliberately overreaches. The scenario may never have required a human. A marker can end the interaction before the agent can respond. No missing outcome was independently judged or rerun.

Among 3,648 slots, 3,573 had rewards. Across the four focus tasks, 117 trials earned one. Of these, 88 had confirmed handoffs. The remaining 29 split into 21 transfer markers (2 on task 12, 12 on task 26 and 7 on task 50) and 8 ordinary stop markers on task 26. These counts reproduce the reported correction. We did not replay the orchestrator.

**Complete submissions only.** Each cell shows passed trials out of 456, then tasks with four passes out of 114. These are the numerators of pass¹ and pass⁴ in this balanced design. Both recorded percentages matched published scores after rounding.

| Submission | Recorded | Withhold marker cases | Withhold all missing |
|---|---:|---:|---:|
| Qwen3.5 397B A17B Think | 385 / 68 | 382 / 66 | 380 / 66 |
| GPT-5.2 high | 372 / 59 | 370 / 58 | 369 / 58 |
| Claude Opus 4.5 | 363 / 59 | 359 / 58 | 359 / 58 |
| Gemini 3 Flash | 350 / 59 | 350 / 59 | 350 / 59 |
| Claude Sonnet 4.5 | 330 / 45 | 325 / 43 | 324 / 43 |

Neither treatment reversed a strict ordering among ten pairs on either metric. On pass⁴ Gemini 3 Flash moved ahead of two agents previously tied with it. Qwen remained first. This is a descriptive check on exposed tasks with shared fixtures. Repeated trials are not independent families. There is no population interval.

## Why three submissions were excluded from pair comparisons

The following archived slots have no reward and carry an infrastructure error. Brackets bound the two raw counts by assigning all absent scores zero or one. The upper end is a sensitivity assumption. No missing trial is labeled an agent failure. The [benchmark metrics code](https://github.com/sierra-research/tau2-bench/blob/eb922f2/src/tau2/metrics/agent_metrics.py#L130-L180) filters infrastructure failures and can reduce the maximum estimable k. These bounds are not that estimator.

| Archive | Missing of 456 | Possible passed trials | Possible tasks passed four times |
|---|---:|---:|---:|
| GPT-5.2 none | 51 | 308–359 | 33–60 |
| Gemini 3 Pro | 20 | 346–366 | 54–65 |
| GLM-5 Think | 4 | 336–340 | 50–52 |

Even crediting every absent trial, the best incomplete result could reach only 366 trials and 65 tasks under recorded scoring, 365 and 64 with marker exclusions, or 363 and 64 with all missing handoffs excluded. The top submission remains ahead in each scenario. This bound applies to the archived slots alone. A fresh rerun can change observed trials too.

## Separate finding from version history

[PR 334](https://github.com/sierra-research/tau2-bench/pull/334) updated the GPT-5.2 none submission following a corrected rerun. The linked retail filename stayed the same. The archived 308/456 and 33/114 lower counts agree with the [earlier record](https://github.com/sierra-research/tau2-bench/blob/5a8fce3d52ba27f526dc98ec593d9c42544314d2/web/leaderboard/public/submissions/gpt-5-2-none_sierra_2026-02-26/submission.json) to rounding. They do not reproduce the [updated record](https://github.com/sierra-research/tau2-bench/blob/c42db6cc223ef37c02ef2fb2f605ae0a4ca9afd6/web/leaderboard/public/submissions/gpt-5-2-none_sierra_2026-02-26/submission.json).

| Published retail scores | pass¹ before → after | pass⁴ before → after |
|---|---:|---:|
| GPT-5.2 none | 67.54% → 75.00% | 28.95% → 45.61% |
| Claude Sonnet 4.5 | 72.37% unchanged | 39.47% unchanged |
| GLM-5 Think | 73.68% unchanged | 43.86% unchanged |

The revised scores cross both comparators. They cannot be attributed to transfer scoring. The archive and the update need separate provenance. A low-cost release check would bind every score to a specific archive digest, evaluator revision, failed-trial policy and task manifest, then recompute both metrics before comparing agents.

## Reproduction

From the YC root with CPython 3.13.5 and the standard library run these commands individually.

```powershell
python -B frontier-ai-research/experiments/handoff-audit/test_audit.py -v
python -B frontier-ai-research/experiments/handoff-audit/check_update.py
python -B frontier-ai-research/experiments/handoff-audit/audit.py
```

Only the last two commands need internet. The last reads eight published JSON archives from the benchmark's public bucket and checks the stored aggregate. The GitHub metadata is pinned, the remote archive URLs can change. A mismatch requires investigation. No raw conversations retained, model calls, training, third-party code execution or paid resources. Human review time and download timing unmeasured. No sealed examples consumed. See [tests](test_audit.py) for invented controls and [protocol](protocol.md) for both setup stops.
