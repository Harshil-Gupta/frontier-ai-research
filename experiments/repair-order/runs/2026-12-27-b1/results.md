# B1 · A second repair attempt erased most of the advantage over proposal order

27 December 2026 IST · [Protocol](../../protocol.md) · [Manifest and development winner](manifest.json) · [Paired decisions](decisions.jsonl) · [Counts](counts.json) · [Timing](timing.json)

**Decision. Stop extending this menu.** With two tries the learned ranker recovered 336 of 476 failures. Simply trying the first two proposed repairs recovered 333. Even an oracle choosing perfectly could recover only 364, 6.51 points beyond proposal order. There is a stronger result at one try. It concerns rescue of a recorded retrieval failure. We do not know whether the same edit would fix a new question.

## What changed the decision?

Source [Eyerf's AgentBlackBox RAG repair scores](https://huggingface.co/datasets/Eyerf/agentblackbox-rag-repair-outcomes/tree/4763e012fd18234383a0e04592e969f009e8adef/evals/qwen3_8b_pairwise_lora_eval_v2_train10k_r32_e3_logodds/repair_scores) from [HotpotQA](https://aclanthology.org/D18-1259/)-style tasks. This analysis reorganizes the published labels and ranks under the dataset's [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) terms. The derived decision ledger is under the same license. No raw text, new training or execution of candidate repairs. Keep this upload separate from [2Wiki](../../../../research/repair-evidence.md).

Development had 477 traces, 2,149 proposals and 1,200 labeled successes. Choose among 92 cheap policies by two-try recovery, then attempts, then name. Six policies shared the best first two criteria. The frozen winner prioritizes an answer completeness check, then multihop decomposition when available, filling from proposal order. It recovered 322 using 670 attempts. Selection occurred before fetching the test file. Published headline results were known. No shared trace IDs between splits. No proof against semantically related questions.

Test had 476 traces with 2,122 proposals, 1,213 labeled successes. Exactly 347 traces had five options and 129 had three. All failed on 112 traces, all worked on 175 and ordering could affect the first outcome on 189. There were no exclusions. Count one attempt per tried repair, stopping on success. Uniform values are exact expectations.

| Policy | One try, successes | Up to two, successes | Two-try executions | Mean executions | Fraction of 364 solvable traces recovered at two |
|---|---:|---:|---:|---:|---:|
| Uniform | 275 | 324.87 | 677 | 1.42 | 89.25% |
| Proposal order | 286 | 333 | 666 | 1.40 | 91.48% |
| Proposal confidence | 283 | 333 | 669 | 1.41 | 91.48% |
| Fixed development rule | 289 | 325 | 663 | 1.39 | 89.29% |
| Learned order | **309** | **336** | **643** | **1.35** | **92.31%** |

**Primary comparison.** At two attempts the learned order beats the fixed development rule 17 times, loses six times and ties 453 times. The +2.31 point difference has a paired 95% resampling range of [+0.42, +4.20], exact two-sided discordance p = 0.0347. Omitting any one first-proposal type gives +1.16 to +2.55. An oracle could improve this baseline by only 8.19 points. The prespecified ten-point gain is impossible. At one attempt the difference is +4.20 [+0.84, +7.56], 42 wins, 22 losses, 412 ties and omission range +2.21 to +6.36. The primary rule was chosen for two attempts. The other comparisons are exploratory. Intervals assume independent traces and condition on these archived outcomes, ignoring training, labeling and selection variability.

**Strong cheap substitute.** Proposal order did better on test than the development winner at two tries. A separate [SQL check](../../crosscheck.py) found 38 learned-only vs 15 proposal-only recoveries at one try. At two tries there were nine vs six, with 327 both and 134 neither (exact p = 0.607). Even the most favorable and unfavorable resolutions of all equal learned scores kept both learned totals unchanged. Six harmful switches matter to a team that cannot tolerate a regression. The table does not show the model dominates every baseline.

**Cost boundary.** The learned order saves 20 attempts against the preselected rule, 23 against proposal order. Assuming equal cost per attempt, a ranker costing over 23/476 = 0.0483 attempts per case consumes those execution savings against proposal order. If an extra success has value V and an attempt costs C, the largest additional per-case cost justified by this point estimate is (3V + 23C)/476. Generation, ranking latency, replay and training prices are unavailable. This is not a speed or ROI measurement.

**Equal execution count, requested after review.** Give proposal order the same 643 executions, one per trace and 167 retries for 190 first-try failures. Exactly 47 of those second attempts would work. With uniform random retry allocation, expected recoveries are 286 + 167 × 47/190 = **327.31**, compared with **336** learned. The central 95% of random allocations gives 323–331 recoveries, conditional on these labels. This is allocation uncertainty only. It excludes uncertainty about performance on new traces. A perfect choice of which second attempts to fund can reach at most 333 with the same two proposals. It remains possible that a cheap alternative order or another repair generator wins. Equal attempts also exclude the extra work of ranking. [Recompute](../../crosscheck.py) from the existing counts.

## Audit and reproduction

The public [top-k table](https://huggingface.co/datasets/Eyerf/agentblackbox-rag-repair-outcomes/blob/4763e012fd18234383a0e04592e969f009e8adef/results/final_tables/table_topk_replay.csv) gives 0.6873256638655462 for the test first try, which implies 327.167 successes. Its recovery fraction 0.848901 × 364 implies 309. The [underlying evaluation metrics](https://huggingface.co/datasets/Eyerf/agentblackbox-rag-repair-outcomes/blob/4763e012fd18234383a0e04592e969f009e8adef/evals/qwen3_8b_pairwise_lora_eval_v2_train10k_r32_e3_logodds/metrics.csv), score rows and our recomputation agree on 309/476 = **64.92%**. The two-try figure agrees at 70.59%. Cause of the one-cell inconsistency unknown. No inference about the separate paper's figures.

From the YC root run `python -B frontier-ai-research/experiments/repair-order/run.py` and `python -B frontier-ai-research/experiments/repair-order/crosscheck.py`. On a new machine only, first run `python -B frontier-ai-research/experiments/repair-order/collect.py --fetch dev` and repeat with `--fetch test`. These fetch two pinned public score files. Both hashes and the reduced data are checked in verification. Do not refreeze or record over the original.

Six synthetic checks passed. A fresh execution matched all summaries and 476 decision records. The SQL implementation independently checked all four nonrandom policies at both budgets. Initial comparison and serialization took 0.530 seconds excluding download, tests and selection. No model calls, new observations, monetary spend or measured human effort. Unknown original trial timing, retries and label quality. This cannot establish attribution of an original cause, the effectiveness of a persistent code change or customer demand. Reopen B only with separately evaluated fresh episodes, realistic costs and stronger direct baselines.
