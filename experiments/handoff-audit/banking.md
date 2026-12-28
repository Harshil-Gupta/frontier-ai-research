# A published regrade changed the top terminal submission

27 December 2026. Exploratory follow-up to the [retail check](results.md). The [maintainers' release notes](https://github.com/sierra-research/tau2-bench/blob/fc0055dc4e0a316c3f83133267fbd6faaa770992/RELEASE_NOTES.md) reported changes in ranking before this check. They describe reusing banking trajectories, preserving language judgments and revising environment and reference checks. We independently compared the score files, without downloading the banking traces or executing the grader.

**What changed.** Compare the [parent metadata](https://github.com/sierra-research/tau2-bench/tree/a1e85084a3960281cb06997594133e8f39ea42a7/web/leaderboard/public/submissions) with the [merged revision](https://github.com/sierra-research/tau2-bench/commit/fc0055dc4e0a316c3f83133267fbd6faaa770992) of [PR 408](https://github.com/sierra-research/tau2-bench/pull/408). Among the three submissions marked terminal, the single-trial leader changed. The four-trial leader stayed the same.

| Terminal submission | pass¹ before → after | pass⁴ before → after |
|---|---:|---:|
| Claude Sonnet 4.5 | 22.42% → 25.26% | 10.31% → 10.31% |
| Gemini 3 Flash | 20.62% → 27.32% | 4.12% → 7.22% |
| Gemini 3 Pro | 15.72% → 18.04% | 4.12% → 4.12% |

Sonnet led Flash by 1.80 percentage points before the update. Flash led by 2.06 afterward. This demonstrates a decision change for someone choosing the highest pass¹ from this group. The comparison is post hoc. Model runs used different seeds and reasoning settings. It cannot establish a statistically reliable model preference, actual adoption or the effect of one isolated fix.

**All changed submissions.** For each of 17 submissions, compare only within the recorded retrieval configuration. Round to two decimal percentage points before counting strict sign changes. A tie is never a reversal. Exclude GLM-5 Think for pass⁴ because the maintainers retained a prior number after finding incomplete trials.

| Configuration | pass¹ strict reversals / pairs | pass⁴ strict reversals / pairs |
|---|---:|---:|
| alltools, 11 entries | 1/55 | 2/55 |
| terminal, 3 entries | 1/3 | 0/3 |
| text-emb-3-large, 2 entries | 0/1 | No comparable pair |
| qwen_embeddings, 1 entry | No pair | No pair |

GPT-5.5 led alltools under both metrics in both versions. GPT-5.2 overtook Opus 4.7 on both metrics. Opus 4.5 also overtook Gemini 3.1 Pro Preview on pass⁴. The 59 and 58 pairs reuse models and tasks. Treat these as counts within the update, without population inference.

**Why this matters for H2.** The authors attribute most recovered passes to [logging of extra reads](https://github.com/sierra-research/tau2-bench/pull/329). They also changed task references, normalization and failure accounting. Their release warns that the two scoring schemes differ. The first control is to keep evidence of required reads separate from unrelated observations, preserve forbidden effects and validate the reference before grading. A measurable reversal supports checking these invariants. It does not establish that a learned checker outperforms them.

From the YC root run `python -B frontier-ai-research/experiments/handoff-audit/check_regrade.py`. The [script](check_regrade.py) reads the GitHub commit listing and 34 public metadata files with Python's standard library. No paid calls or archived conversations. This is a version comparison, separate from a prospective study.
