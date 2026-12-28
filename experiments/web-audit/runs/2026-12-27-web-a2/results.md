# A second judge helps find misses but leaves many questionable passes

27 December 2026 · [Plan](../../review-protocol.md) · [A1](../2026-12-27-web-a1/results.md) · [Code](../../review.py) · [Sampling distributions](../../uncertainty.py) · [Manifest](manifest.json) · [Full counts](counts.json)

**Decision.** Useful for finding runs the functional checker rejected and a human accepted. Keep an independent sample and a separate review of passes. Disagreement alone failed the requirement to beat the best simple queue in both directions. The existing judge already selected all four unique human leaders. These data give little reason to build another judge to select a winner.

## What each method sees

The [published archive](https://huggingface.co/datasets/McGill-NLP/agent-reward-bench/tree/b6d17e646009d6cb63d5dd7be78807b680693f61) supplied the functional result, an archived GPT-4o accessibility-tree assessment and the first human rating. All 1,302 model responses parsed. The 1,106 test records have complete labels, including the six records excluded from A1's matched ranking. We matched each archived judgment to its A1 trajectory by benchmark, agent and task, and checked the goal fingerprint, seed, functional verdict and step count. We did not rerun the tasks or inspect raw histories.

| Functional | Model | Human accepts | Human rejects |
|---|---|---:|---:|
| Pass | Pass | 152 | 18 |
| Pass | Fail | 13 | 14 |
| Fail | Pass | 93 | 88 |
| Fail | Fail | 37 | 691 |

The second judge agreed with review on 245 successes and 705 failures. Precision 69.8%, recall 83.1% and F1 75.9% reproduce [Table 1](https://arxiv.org/html/2504.08942v2#S4) to a decimal. Using it in place of the functional check would reduce missed successes from 130 to 50 and increase disputed passes from 32 to 106. Overall agreement would improve by only 6/1,106. We selected this model for its published performance on these data. Selection bias and correlated mistakes are likely. Reviewers themselves disagreed on 9 of 84 double-rated test records, of which 78 were GPT on WebArena.

A full review of the 208 grader conflicts would recover 107 of 162 differences from human review. **55 differences sit among the 898 agreements.** These include 18 of 32 disputed passes and 37 of 130 missed successes. A human judgment is a comparison label. None of these counts identifies which party made a mistake.

## Same review budget

At 20%, each benchmark rounds its slots up and reserves one in five, also rounded up, for a random audit after prioritization. Total 223 reviews, including 47 reserved. In each row the first number is the expected count. Brackets are the central 95% of random tie and audit draws on this archive. They do not measure generalization to new tasks. The [calculation](../../uncertainty.py) conditions on the cutoff group then the audit sample. Its means agree with a separate inclusion-probability calculation.

| Queue | Disputed passes out of 32 | Missed successes out of 130 | Total out of 162 |
|---|---:|---:|---:|
| Uniform | 6.4 [2–11] | 26.2 [18–35] | 32.6 [24–42] |
| Failures first | 1.6 [0–4] | 31.2 [23–40] | 32.8 [24–42] |
| Passes first | 24.2 [20–28] | 10.4 [5–16] | 34.6 [28–42] |
| Errors or truncations, then long runs | 1.6 [0–4] | 15.5 [9–22] | 17.1 [11–24] |
| Grader disagreement first | 10.6 [7–14] | 66.1 [59–73] | 76.7 [69–84] |

The disagreement queue recovers 2.35 times the uniform count while leaving about 21 of the 32 disputed passes unreviewed. It beats the strongest simple queue for total yield in each menu. Equal value for each disagreement is an assumption. As a descriptive sensitivity, the additional 55.7 misses found versus passes first cost 13.7 fewer disputed passes discovered. On these two policies alone a disputed pass valued at over 4.08 times a missed success favors passes first, even before any second-judge costs. There is no observed customer loss ratio.

| Test menu | Reviews | Disagreement queue, both directions | Best simple total | Uniform total |
|---|---:|---:|---:|---:|
| AssistantBench | 22 | 1.30 + 6.15 | 4.21 | 2.04 |
| VisualWebArena | 56 | 2.20 + 17.80 | 8.32 | 8.32 |
| WebArena | 62 | 4.81 + 25.52 | 14.77 | 14.40 |
| WorkArena L1 | 13 | 0 + 3.00 | 1.11 | 0.61 |
| WorkArena L2 | 70 | 2.25 + 13.64 | 8.54 | 7.24 |

**Sensitivity.** At 10% (112 reviews), disagreement finds 47.3 versus uniform 16.3, passes first 19.5, failures first 16.4 and flags 8.5. At 40% (445 reviews), the same sequence is 120.7, 65.1, 65.4, 65.4 and 35.9. Passes first catches more disputed passes at both budgets. Removing the GPT agent leaves 806 records and 105 differences. At 164 reviews, the disagreement queue finds 51.3 versus uniform 21.3 and passes first 25.4. It still loses on disputed passes, 8.5 versus 19.4. Queue ordering never uses a human outcome. A prospective test would need fresh tasks, measured time and a common total cost.

## Does selective correction preserve the decision?

Evaluate the original A1 menu on complete tasks only. WebArena has 76 matched tasks, 304 records and 61 slots here. The five menus together have 222 slots. Counts in the last three columns are draws returning the same unique leader as full human review, out of 1,000 each. For naive estimates change only reviewed entries. The weighted estimate adds reviewed score changes divided by their inclusion probabilities to each agent's original total.

| Menu | Functional leader | Model leader | Human leader | Uniform naive | Disagreement naive | Disagreement weighted |
|---|---|---|---|---:|---:|---:|
| AssistantBench | Llama | GPT | GPT | 223 | 878 | 878 |
| VisualWebArena | Claude | GPT | GPT | 35 | 726 | 810 |
| WebArena | Claude | Claude | Claude | 890 | 960 | 768 |
| WorkArena L1 | Llama and Qwen | Claude | Claude | 112 | 1,000 | 1,000 |
| WorkArena L2 | Qwen | Claude | Claude and GPT | — | — | — |

On the first four menus naive disagreement review gave 3,564 unique matches, 264 ties and 172 wrong unique choices in 4,000 draws. Weighted disagreement review gave 3,456 matches, zero ties and 544 wrong unique choices. An agent's weighted total left its possible score range in 369 draws. Weighting corrects expected totals under this design. It cannot guarantee a correct ranking. These are repeated draws on four menus with seed 9001, with at most about 1.6 percentage points of simulation standard error per menu and no new independent benchmark evidence.

**Failure case.** On WorkArena L2, 803 of 1,000 naive disagreement draws picked a single agent outside the human tie. Another 33 picked one member. None of the 164 ties recovered the exact top set. The weighted version returned 314 outside choices and 686 single members. Treating a tie as a unique correct answer would hide a material limitation. Removing GPT changes the decision problem. The model then matches four unique leaders and ties on VisualWebArena, where human review favors Claude. On L2, naive disagreement recovers the remaining human leader in just 51/1,000 draws.

The model has three strict pair reversals against human review across 27 pairs. Missing-score bounds retain the four unique human and model leaders on the full test split. On the 11 L2 tasks sharing literal goals, model and review select different unique leaders, Claude and GPT respectively. This subset is too small to settle the question. The [ledger](counts.json) includes exploratory paired checks, draw outcomes and 10% and 40% distributions for each queue.

## Reproduce

From the YC root first prepare and verify [A1](../2026-12-27-web-a1/results.md#reproduce). Then run `python -B frontier-ai-research/experiments/web-audit/second.py` with public internet access and `python -B frontier-ai-research/experiments/web-audit/run_review.py` offline. The first recording used `--record` and will refuse to overwrite. Ten synthetic tests passed. A fresh process reproduced every result and fingerprint. The first calculation took 3.8 seconds excluding downloads and tests. No acquisition failures, new inference, purchases, reviewer work or held-out cases. The 1,106 archived test price fields sum to 29.2103275 in the source's `total_price` units, 34.0489475 across both splits. Actual acquisition spend was zero. Reviewer minutes and current inference cost remain unknown. Keep the numeric cache private under the [source terms](https://huggingface.co/datasets/McGill-NLP/agent-reward-bench/blob/b6d17e646009d6cb63d5dd7be78807b680693f61/README.md#terms-of-use).
