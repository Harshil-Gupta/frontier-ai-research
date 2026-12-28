# A4 · The apparent gain depends on the benchmark mix

27 December 2026 · [Protocol](../../mixture-protocol.md) · [Code](../../run_mixture.py) · [Manifest](manifest.json) · [Full ledger](counts.json) · [Definitions and fixed orders](../2026-12-27-web-a3/results.md)

**Stop optimizing this rule.** We chose the split after seeing A3. With 223 reviews, the expected gains were just 0.72 disputed passes and 1.29 missed successes over the two respective cheap targets. The rule finds fewer total disagreements than prioritizing conflicts alone. Its purpose was to balance two different objectives. A team caring mainly about false passes might simply review passes.

We gave each menu three quarters of the weight on taking functional passes before failures and one quarter on taking conflicts before agreements. Both orders start with a functional pass rejected by the judge. Round the resulting tier counts together, then draw uniformly within tiers. Keep 47 random reviews of remaining cases at the primary budget. These are expected discoveries relative to the archived primary human rating.

| Scope | Slots | Cheap targets P / M | Split means P / M | Chance one draw clears both targets |
|---|---:|---:|---:|---:|
| All 1,106 at 10% | 112 | 15.70 / 15.66 | 19.79 / 14.79 | 37.7% |
| All at 20% | 223 | 24.21 / 31.21 | 24.93 / 32.50 | 37.3% |
| All at 40% | 445 | 32.00 / 61.61 | 29.49 / 67.78 | 0% |
| Exclude GPT agent, 806 at 10% | 84 | 12.53 / 10.03 | 15.66 / 9.60 | 31.0% |
| Exclude GPT agent at 20% | 164 | 19.35 / 19.52 | 19.79 / 21.50 | 45.8% |
| Exclude GPT agent at 40% | 325 | 26.00 / 38.28 | 24.13 / 41.31 | 0% |

At full 20% a draw must reach at least 25 P and 32 M. The probability compares one random split draw against two constant expectations. It says nothing about paired wins against realized baseline draws or about unseen tasks. At 40% the pass target equals the population total.

**Sensitivity.** Recompute both targets on retained menus for each omission at 20%. Without AssistantBench, M falls short by 3.36. Without WorkArena L2 it falls short by 4.32. Without WebArena, P falls short by 0.55. Only removing VisualWebArena or WorkArena L1 retains both expected gains. This fails the specified robustness check. Menus differ in size and removing one changes the number of available slots.

**Reproduce.** From YC run `python -B frontier-ai-research/experiments/web-audit/run_mixture.py` after [A1–A3](../../AGENTS.md). A six-record enumeration checks rounding, targeted draws and reserve. The joint distribution conditions on remaining P and M before sampling the reserve, then combines independently randomized menus. Floating-point probabilities sum to one within 1e−10. Means match rational expectations within 1e−9. First computation 0.177 s excluding preparation, no paid resources. No random seeds required, no agent attempts or reviewer minutes measured. Protocol written after exposure, manifest recorded with first output. All records remain development evidence only. There is no evidence here that buyers would change a release or pay for this review.
