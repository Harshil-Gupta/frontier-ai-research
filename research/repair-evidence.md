# Does diagnosis buy a better repair on the next task?

27 December 2026 IST · H3 evidence review

**Keep direct repair as the default.** Structured diagnosis combined with validation helped on fresh tasks. No study reviewed here shows a minimal patch beating both direct repair and a strong rule on new long tasks at equal total cost.

## What the comparisons establish

Figures are author reports. All manuscripts are from 2026. Treat arXiv versions as preprints with review unverified except where noted. Confidence is moderate within benchmarks and low for wider transfer. No model runs or independent replication.

| Evidence inspected | Result and denominator | What limits the claim |
|---|---|---|
| [Trace-to-Architecture, Fig. 4](https://arxiv.org/pdf/2610.16725v1#page=8) and [Appendix D.4](https://arxiv.org/html/2610.16725v1) · 12 Oct v1 | On 241 held-out ScienceWorld tasks, changing Meta-Harness revision instructions raised mean score from 31.0 to 52.6. Three runs per arm used 178 initial episodes and up to 356 additional episodes each. | Diagnosis, edit targeting and validation changed together. Actual token costs and the separate value of localization remain open. |
| [HarnessFix, §§IV–V and Table VI](https://arxiv.org/html/2606.06324v2) · 2 Jul v2 | Across three runs, completion with trace diagnosis vs raw summaries was 61.7% vs 51.1% on 60 held-out GAIA tasks and 43.0% vs 38.1% on 90 AppWorld tasks. | Multiple components could change. Table VI omits costs for this ablation. |
| [DAAF, Tables 2, 10 and 13](https://arxiv.org/html/2609.32498v1) · 26 Sep v1 | Three repeats on 114 held-out Telecom tasks. Recovery on 83 failures averaged 62.65% vs 35.74% for direct model selection. Regressions on 31 successes averaged 3.23% vs 19.35%. | Five registered edits, 5,280 offline executions and 2.00 vs 1.48 online runs per failure. Each selected edit was tested on its triggering task. |
| [When Harnesses Lose the Signal, §5.4](https://arxiv.org/html/2610.00372v1#S5.SS4) · 30 Sep v1 | On 75 held-out ALFWorld tasks × four conditions, learned refresh gained 3.00 points over never refreshing. Against a threshold on the same anomaly detector at similar frequency, the gain was 1.00 point, 95% interval [−0.67, 2.67]. | The learned policy rescued 11 and harmed two vs six and zero. Refresh was the only edit. Training costs remain unmatched. |
| [RESKILL, EMNLP main proceedings](https://aclanthology.org/2026.emnlp-main.2024/) · [Tables 1–4](https://aclanthology.org/2026.emnlp-main.2024.pdf#page=6) | Cumulative success averaged 3.7 points above direct repair across six settings. On 274 ALFWorld tasks with Qwen2.5-3B it reached 54.7% vs 53.3% after seven rounds. | Same-task retests. Equal rounds allow different numbers of proposals, calls and tokens. |
| [ReplayRCA, §§3–5.6](https://arxiv.org/html/2610.41025v1) · 29 Oct v1 | On 62 reproducible OpsWorld failures averaging 66 steps, GPT-6.1 Sol gained 45.2 points over original-action replay with free step choice and 28.1 when restricted to the last step. Five continuations per arm. | The random-step control repeated the original action. It never proposed a repair. |
| [Intervened partial replay, Table 1](https://arxiv.org/pdf/2612.17271v1#page=7) · 10 Dec v1, [NeurIPS LCFM workshop per authors](https://arxiv.org/abs/2612.17271v1) | On 50 τ-bench airline tasks with GPT-5-mini throughout, best-of-five success was 54% with instructions, 64% replaying from the same locations without guidance and 72% restarting. | With GPT-4.1-mini worker and user the rates were 70%, 58% and 62%. Compute per trial can differ. |

## A second attempt changes the winner

Reproduce the rounded-rank constraints with [check_comparisons.py](check_comparisons.py) from the YC root using `python -B frontier-ai-research/research/check_comparisons.py`. The [next comparison](../experiments/specifications/next-comparisons.md) distinguishes the exploratory ceiling from the full experiment.

[AgentBlackBox, 8 Dec v1, Tables 3, 20, 34 and 35](https://arxiv.org/html/2612.13437v1) tested 3,001 held-out 2Wiki failures of two to five actions. With one try its ranking recovered 465, a direct learned ranker 448 and a fixed final-answer check 433. The headline 92.4% counts only cases with a winning candidate (465/503). Across all failures the gain over the rule was 1.07 percentage points.

With two tries **direct ranking leads by 495–499 to 493**. An arithmetic check of Appendix F.1 found 44 possible allocations of the remaining 55 first successes over ranks two through five, given 439 first hits and mean reciprocal rank rounding to 0.942 over 494 mixed cases. Adding nine all-success cases reproduced the authors’ bounds.

On AgentBench the 32B ranker recovered 125 vs 118 for the first valid proposal across 996 failures from 43 native tasks. The paired gain was 0.70 points, 95% interval [−0.40, 1.89]. Equal wall time remains untested.

## A falsifiable low-cost question

**New evidence, 27 December.** [B1](../experiments/repair-order/runs/2026-12-27-b1/results.md) tests the attempt-budget premise on separate archived HotpotQA-style outcomes. It ruled out ten points of two-try headroom against proposal order in that menu. The following delay-versus-omission experiment is conditional on evidence of repeated defects and fresh-task evaluation. It remains a proposal. A bigger toy would not change the purchasing decision.

Can replay distinguish a persistent lookup defect from a delayed result when both produce an empty response? The strongest cheap substitute to test is the best safe edit on development cases, triggered by a visible error. Across DAAF’s 220 training tasks, the support procedure changed outcomes in 52.20% of isolated trials for that edit vs at most 1.25% for any other. Changes can include harms.

Before [study 3](../experiments/studies.md), run a CPU-only scripted screen against that substitute, the [visible-error rule](../reports/independent-review.md) and direct repair in proposal order. Keep the same edit menu and six-execution cap. In [Credit Without Ground Truth, 25 Oct v3, §5](https://arxiv.org/html/2608.19760v3#S5), choosing positions beat frozen random positions with identical repair selection by 3.33 points on 30 ALFWorld failures, adjusted interval [−2.08, 13.33].

Follow the [restoration protocol](../experiments/specifications/attribution-study.md). Stop on unexplained deterministic mismatch. Exclude and report stochastic families with over five points of unchanged-replay drift. Hold external events fixed within pairs, regenerate dependent steps and test both single edits before calling a pair necessary. Freeze the patch and retry on a fresh episode with independent shocks. Count abstentions and healthy regressions.

Stop if a cheap rule exhausts the possible gain. Require at least ten points on fresh cases over the strongest simple or random comparator, a paired lower bound above zero across held-out families and no increase in false blame. Include offline search, verification and review time. This proposal remains unrun. Buyer demand and time saved are unknown.
