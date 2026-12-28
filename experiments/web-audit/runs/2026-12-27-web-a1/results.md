# Human review changed two web-agent leaders, with weak evidence for either preference

27 December 2026. [Design](../../protocol.md) · [Analysis](../../analysis.py) · [Manifest](manifest.json) · [Counts and intervals](counts.json) · [Source paper](https://arxiv.org/html/2504.08942v2) · [Public data](https://huggingface.co/datasets/McGill-NLP/agent-reward-bench/tree/b6d17e646009d6cb63d5dd7be78807b680693f61)

**What changed.** Human and functional judgments of the same archived trajectories selected different unique leaders on two of five menus. Neither comparison met the predeclared robustness conditions. Two more menus involved ties. This is evidence of grading sensitivity outside τ². No new runs or adjudication establish which agent to deploy.

## Matched test records

Each cell gives the number of tasks accepted by the published functional score and the primary human reviewer, in that order. Agents share a task denominator within a row. The agents use Claude 3.7 Sonnet, GPT-4o (2024-11-20), Llama 3.3 70B Instruct and Qwen2.5-VL 72B Instruct backbones. Llama has no entries on VisualWebArena. Scores reflect these particular runs.

| Menu | Matched tasks | Claude | GPT | Llama | Qwen | Functional → human leader |
|---|---:|---:|---:|---:|---:|---|
| AssistantBench | 27 | 0 / 3 | 1 / 4 | 2 / 1 | 1 / 0 | Llama → GPT |
| VisualWebArena | 92 | 22 / 26 | 16 / 33 | — | 16 / 20 | Claude → GPT |
| WebArena | 76 | 24 / 43 | 20 / 33 | 14 / 17 | 23 / 25 | Claude → Claude |
| WorkArena L1 | 16 | 8 / 11 | 8 / 8 | 9 / 9 | 9 / 9 | Llama and Qwen tied → Claude |
| WorkArena L2 | 87 | 7 / 16 | 4 / 16 | 3 / 8 | 10 / 12 | Qwen → Claude and GPT tied |

**AssistantBench.** GPT trailed Llama by one then led by three. All 27 tasks shared goal text and seed. One goal had a flagged execution for every agent. Removing flagged tasks left the same leaders. Only 25 of 27 leave-one-out comparisons retain a strict reversal. The paired task bootstrap interval for GPT minus Llama was −4 to +2 successes under the functional score and −1 to +7 under review. A few disputed examples could decide this comparison.

**VisualWebArena.** The official check missed 17 GPT successes relative to review and added none. For Claude it missed nine and added five. Claude's six-task advantage became a seven-task deficit, a 13/92 swing. The change in the Claude minus GPT margin had a descriptive interval of −23 to −3 successes. The individual margin intervals were −4 to +16 and −18 to +4. A margin shift can be clearer than either winner. Dropping any one task preserved the reversal. Across agents only 62 of 92 task IDs shared exact goal strings and seeds. On those, the original result was 10–10 and the reviewed result 15–21. Matching goal strings is a conservative diagnostic, since formatting or image references can also vary.

**Checks.** Nine of 27 pair orders reversed strictly across the five menus. The agents and tasks are reused. Both focal comparisons had Holm-adjusted p-values of 1 for each grader across the 54 paired sign tests. No extrapolation to a population. The [ledger](counts.json) includes the 10,000-draw task bootstrap, exact paired counts, both-split and missing-score checks. The two changed menus were fully observed. Dropping rows with rater disagreement or adding the development split did not change either focal result. The L2 joint goal check retained only 11 tasks, so do not treat a shared template as a shared instruction.

### Post hoc check on goal identity

The [format check](../../inspect_goals.py) reread 398 mismatched judgment files and verified their hashes. All 30 VisualWebArena differences disappear when just the temporary directory identifier and URL authority are masked, preserving image paths, queries and instructions. This makes formatting a plausible explanation. We did not fetch images, verify equal content or relax the primary exact-string test. One L1 task agreed after masking a UUID. Of 76 mismatched L2 tasks, 12 agreed after masking full or short identifiers, another 15 needed timestamps masked, and 49 still differed. Those fields can carry task meaning. The [counts](goal-check.json) use the first matching mask. The cases and scores were already known.

After A1, run `python -B frontier-ai-research/experiments/web-audit/inspect_goals.py --fetch` once for the public files. Omit `--fetch` to verify offline. This is a supplementary data check. It retains only local digests and makes no changes to the scores.

## How the audit was checked

The two pinned tables cover 351 task IDs, 1,408 reviews and 1,302 trajectories. Of 1,106 test trajectories, all had determinate primary labels. Two missing Llama trajectories on WebArena cost six other records in the matched comparison, leaving 1,100 trajectories on 298 tasks. The full test set includes 165 joint successes, 779 joint failures, 32 functional-only successes and 130 human-only successes. That gives the [paper's Table 1](https://arxiv.org/html/2504.08942v2#S4) functional precision of 83.8% and recall of 55.9% to one decimal. Test reviewers agreed on 75 of 84 double-reviewed records (89.3%). Across both splits 93 paired reviews agreed, 12 disagreed and one included an uncertain answer. Human annotations are imperfect. A judgment difference does not by itself identify a grader bug.

## N4 preliminary queue check

Use 222 review slots across the five matched menus. Counts are recovered functional-only / human-only successes in seed order 271, 829, 1297. These are disagreements with human assessments. Reviewer minutes were not measured.

| Queue | Seed 271 | Seed 829 | Seed 1297 |
|---|---:|---:|---:|
| Uniform | 4 / 26 | 4 / 27 | 4 / 27 |
| Failures first | 0 / 33 | 0 / 34 | 0 / 32 |
| Error or truncation first, then longest | 0 / 11 | 0 / 9 | 0 / 8 |

Prioritizing failures can miss every functional false acceptance relative to review. Simple flags did poorly here. The [second check](../2026-12-27-web-a2/results.md) reserves random review slots and uses a published model judgment for each run.

## Reproduce

From the YC root run `python -B frontier-ai-research/experiments/web-audit/collect.py` once with public internet access, then `python -B frontier-ai-research/experiments/web-audit/run.py` offline. The initial recording added `--record` and refuses to overwrite. The collector reads two tables, terms and 1,302 small judgment records, with no agent or model calls. Acquisition succeeded without retries. The local cache retains numeric signals, digests and the applicable terms. Keep it private. No raw page content in the results. Five synthetic tests passed. A clean Python process reproduced all counts and fingerprints. The first recorded analysis took 1.6 s excluding acquisition and tests. No service spend, paid resources, human review time measurement or reserved cases.
