# R1 · Cleaner training tasks helped more consistently than extra tests

27 December 2026 IST · [Design](../../protocol.md) · [Setup correction](../../setup.md) · [Manifest](manifest.json) · [All counts and intervals](counts.json) · [Timing](timing.json)

**Decision.** Prioritize finding which training examples have unreliable rewards. A general claim that adding missing tests by itself improves downstream pass rate failed our screens. This experiment reuses outcomes from [Zhang et al., Table 2 and Appendices E–F](https://arxiv.org/html/2611.30207v1). Only the computations below were performed locally. Published scores and seed means were visible before design. No models were trained or judged here.

## What was compared

One Qwen3.5-9B training setup, four sets of 512 tasks, three training seeds per set. **Original** uses the authors' screened pool. **Filter** removes all tasks with zero base successes in eight tries and replaces them. **Clean** audits and repairs or replaces suspect tasks, including tests that fail correct solutions. Clean and Original share only 314 tasks. **Extra tests** uses the same Clean tasks and per-seed order with additional regression tests on 143 tasks. Those tests caught only about a quarter of sampled false positives in the authors' analysis split.

All 13 development selections including the base matched the held-out checkpoint. The 76,032 outcome rows comprise 38,800 checkpoint-selection records and 37,232 held-out records. Of all rows, 27,128 reconstruct counts without attempt numbers. No inferred attempt pairing. Verified has four attempts on each of 397 tasks per seed, Pro v2 has two on each of 638. The original study excludes three Verified and four Pro tasks. We kept every released outcome. All arms use the same tasks within each suite. Eleven repositories per suite, ranging from 1 to 185 tasks in Verified and 4 to 82 in Pro.

| Condition | Verified successes / attempts | Pro successes / attempts |
|---|---:|---:|
| Base, one run | 908 / 1,588 | 686 / 1,276 |
| Original | 2,867 / 4,764 | 2,049 / 3,828 |
| Filter | 2,921 / 4,764 | 1,968 / 3,828 |
| Clean | 2,983 / 4,764 | 2,152 / 3,828 |
| Extra tests | 2,980 / 4,764 | 2,195 / 3,828 |

## How much depends on the mix?

All differences below in percentage points. Equal repository weight gives a one-task repository the same influence as a large one. The last two columns show central 95% ranges across 10,000 draws, keeping methods paired, first resampling repositories and then also resampling matched seed numbers. These are sensitivity checks. Three training seeds are too few for strong population inference.

| Comparison | Suite | Per task | Equal repo | Drop any one repo | Repo draws | Repo + seed draws |
|---|---|---:|---:|---:|---:|---:|
| Extra tests − Clean | Verified | −0.06 | −2.36 | −1.14 to 0.38 | −2.88 to 1.12 | −3.39 to 1.58 |
| Extra tests − Clean | Pro | +1.12 | +0.88 | 0.72 to 1.53 | −0.45 to 2.63 | −2.48 to 5.46 |
| Clean − Original | Verified | +2.43 | +3.75 | 2.13 to 2.88 | 1.08 to 3.95 | −0.85 to 5.23 |
| Clean − Original | Pro | +2.69 | +2.78 | 2.34 to 3.10 | 1.30 to 4.01 | −0.04 to 6.11 |
| Clean − Filter | Verified | +1.30 | +4.19 | 0.70 to 1.68 | −0.41 to 4.30 | −1.96 to 5.54 |
| Clean − Filter | Pro | +4.81 | +5.08 | 4.48 to 5.14 | 3.73 to 5.86 | 0.64 to 8.92 |
| Filter − Original | Verified | +1.13 | −0.44 | 0.63 to 1.43 | −1.02 to 2.37 | −2.58 to 4.00 |
| Filter − Original | Pro | −2.12 | −2.31 | −2.49 to −1.70 | −3.22 to −1.06 | −4.68 to 0.54 |

**Failure case.** On Pro the three Extra tests − Clean differences were −23, +1 and +65 successes out of 1,276 each. Omitting seed 3 leaves −22/2,552 (−0.86 points). In Verified this contrast is only −3 successes in total. Shifting as little as 0.18% of probability between the two most opposed Verified repositories would erase the negative mean if their within-repository estimates stayed fixed. The corresponding Pro figure is 13.46%. Small groups make those extremes noisy. This is a mathematical stress test, with no estimate of how often the distribution changes.

Only Clean − Original stays positive on both suites with both weighting schemes and under **every single repository or paired seed omission**. Erasing its point estimates by changing weights among these repositories would require moving at least 72.63% of task probability in Verified and 52.48% in Pro. It loses on Verified seed 2 by 9/1,588. No comparison meets the stronger replication priority criterion. The selected checkpoints differ, so even equal planned training schedules do not guarantee equal steps at evaluation.

**What counts as improvement matters.** On Verified, Extra tests solved at least one of four tries on 882 of 1,191 task–seed combinations versus 896 for Clean. It passed all four on 587 versus 570. A different objective changes the descriptive conclusion. Pro language shifts for Extra tests are +2.34 (Go, 256 tasks), +1.35 (Python, 235), −1.40 (JavaScript, 143) and zero (TypeScript, four). These exploratory subgroups cannot separate language from repository effects.

## Limits and next measurement

The held-out suites use their own tests. A wrong answer passing both could conceal a genuine improvement. The study cannot distinguish task replacement, repaired descriptions, removal of unfair tests and training dynamics. Nothing here establishes that automatic requirement discovery works, that paid review saves money or that serving real users improves. The strongest next measurement would be independently established valid completions rejected and invalid completions accepted on fresh tasks, plus reviewer minutes at a matched budget. See the [technical comparison](../../../../research/reward-gaps.md) for contrary evidence at higher treatment coverage.

## Reproduce

From the YC workspace root on CPython 3.13.5, with the existing derived cache, run the first two commands. The last command is for a missing cache only and requires public internet. After acquisition repeat the first two. No recording flag is needed.

```powershell
python -B frontier-ai-research/experiments/reward-transfer/run.py
python -B frontier-ai-research/experiments/reward-transfer/crosscheck.py
python -B frontier-ai-research/experiments/reward-transfer/collect.py --fetch
```

[Six synthetic tests](../../test_analysis.py) include an independent vertex-enumeration check for 125 small weight-shift examples. [SQL cross-check](../../crosscheck.py) independently recomputes checkpoint choices, all eight suite comparisons, seed and repository omissions and secondary outcomes from the same cached counts. It does not check the original training process or resample uncertainty. Fresh Python execution matched the recorded ledger. The initial calculation took 0.211 seconds excluding acquisition, controls and SQL check. Standard library only. Zero service spend, no new reviewer minutes measured. No retries of model outputs, model APIs or third-party code. The [source ledger](https://github.com/Arist12/SWE-Gym-Verified/blob/ecb39c8a31eb1d043cc3f1c7bfff7bb86aa89778/experiments/results/heldout_attempts.jsonl) is pinned in the manifest. Avoid sharing the private cache.
