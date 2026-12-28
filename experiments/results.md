# Results from the offline controls · 26 December 2026

[Protocol recorded before execution](CONTROL_PROTOCOL.md) · [Executable](controls.py). Windows, CPython 3.13.5, CPU, standard library. From the workspace root run `python -B frontier-ai-research/experiments/controls.py`. Two consecutive invocations produced identical JSON. Internal elapsed times 0.2816 and 0.2842 seconds, excluding Python launch. No charges. Hardware depreciation, electricity and researcher time excluded. No LLM calls, model training or production traffic. All fixtures were designed by the same investigator. They illustrate potential failure modes and do not estimate their prevalence.

## A · What can a few queries tell us?

| Rule inference | All correct decisions / total | Correct on unqueried inputs | Complete rules recovered |
|---|---:|---:|---:|
| Always accept | 81/256 | 81/256 | 1/16 |
| Always deny | 175/256 | 175/256 | 0/16 |
| No observations, vote across rule family | 191/256 | 191/256 | 0/16 |
| Four random distinct probes, all 1,365 sets | 317030/349440 | 229670/262080 | 8510/21840 |
| Four isolated single-flag probes | 256/256 | 192/192 | 16/16 |

The random strategy generalized to approximately 87.6% of unqueried decisions but reconstructed only 39.0% of whole rules. This is an exhaustive finite comparison with shared rules, not independent sampling. The targeted result is guaranteed by the assumed separable rule family. A holdout denial that requires **both** closed and same-day conditions fooled the singleton strategy on all four affected inputs (9, 11, 13, 15). Adding one interaction changes the conclusion. No documentation parser or AI environment generator was evaluated.

## B · Selection can expose grading mistakes

| Rule | Correct accept | Incorrect accept | Correct reject | Incorrect reject | Missing approval evidence | Shortest accepted |
|---|---:|---:|---:|---:|---|---|
| Target present | 5 | 9 | 3 | 0 | Accept | Missing notification, invalid |
| Exact canonical trace | 1 | 0 | 12 | 4 | Reject | Valid |
| Explicit invariants | 5 | 0 | 12 | 0 | Defer | Valid |
| Reject everything | 0 | 0 | 12 | 5 | Reject | None |

Five valid and twelve invalid examples, plus one indeterminate. The target test accepts the correct and rejects the empty trajectory, but also accepts deletion of a bystander booking. The literal grader rejects a legal rewrite. The invariant check is handwritten with knowledge of the task, so its perfect result is an optimistic control. The two reserved case types appear in the same source file. There was no blind second author, model fitting or statistical holdout. This establishes the need for alternatives and negative cases only.

## C · Fixing an episode versus explaining it

| Injected defects | Method | Failed episodes | Exact set | Repaired | Abstained | Extra diagnostic branches | Repair rate SD |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | last | 93 | 0 | 26 | 0 | 0 | 0.1334 |
| 0 | first | 93 | 0 | 81 | 0 | 0 | 0.1008 |
| 0 | random | 93 | 0 | 24 | 0 | 0 | 0.1725 |
| 0 | paired | 93 | 0 | 81 | 12 | 279 | 0.1008 |
| 0 | fresh | 93 | 0 | 30 | 8 | 279 | 0.1459 |
| 0 | pairs | 93 | 0 | 91 | 2 | 558 | 0.0513 |
| 1 | last | 600 | 200 | 129 | 0 | 0 | 0.0383 |
| 1 | first | 600 | 494 | 390 | 0 | 0 | 0.0532 |
| 1 | random | 600 | 210 | 133 | 0 | 0 | 0.0483 |
| 1 | paired | 600 | 390 | 390 | 210 | 1800 | 0.0532 |
| 1 | fresh | 600 | 383 | 236 | 217 | 1800 | 0.0633 |
| 1 | pairs | 600 | 390 | 580 | 20 | 3600 | 0.0167 |
| 2 | last | 600 | 0 | 0 | 0 | 0 | 0 |
| 2 | first | 600 | 0 | 0 | 0 | 0 | 0 |
| 2 | random | 600 | 0 | 0 | 0 | 0 | 0 |
| 2 | paired | 600 | 0 | 0 | 600 | 1800 | 0 |
| 2 | fresh | 600 | 0 | 0 | 600 | 1800 | 0 |
| 2 | pairs | 600 | 490 | 490 | 110 | 3600 | 0.0428 |

Each defect set has 200 independent pseudo-random starting seeds. A stage has a 20% independent transient failure chance. Of 200 healthy episodes 93 failed. All episodes with a planted defect failed. SD is descriptive population standard deviation of ten seed-block rates. Exact matches exclude abstentions and do not count a refusal to name a stage as a correct healthy diagnosis. Final verification is on the original shocks. Branch counts exclude that common check.

**Negative result.** With one defect the first visible error matches the 390/600 repairs of paired single-stage replay at zero extra diagnostic branches and more exact localizations (494 versus 390). Allowing pairs restores 580/600 but identifies the exact persistent fault set in just 390. Extra repair capacity absorbs transient noise. Unpaired replay repairs only 236/600 under the same three branches. With two defects, all single repairs fail by construction. Pair replay helps because it has a larger action budget. Do not compare its recovery rate as a like-for-like diagnostic improvement.

This model exposes individual stage errors, lacks changing downstream behavior and assumes an unrealistically effective intervention. It measures persistent injected defects, which differ from episode-level contributing causes. An incorrect exact set may still be a perfectly valid repair of the observed episode. Stop work on a costly replay product unless a less observable, stateful setting shows incremental value over rules under equal budgets.
