# A question can be informative and still leave an untestable distinction

27 December 2026 · [Structural question](limits.md) · [Enumeration](limits.py) · [Original study](runs/2026-12-27-q1/results.md)

**Even perfect answers to all twelve Q1 questions leave 369 of 461 possible policies indistinguishable from at least one policy that grades some unseen outcome differently.** This count is over a toy grammar. It is not an estimate of how many owners are misunderstood.

Consider two owners. Both reject any result with change B. Only one also rejects the combination of A and C. Both will answer every singleton and every adjacent-pair question identically. A result with A, C and D will be graded differently. More reasoning over the same answers cannot determine whose policy is intended.

| Fixed menu | Distinct answer patterns | Patterns hiding different decisions | Rules in those groups | Minimum ordinary mistakes over 13,369 equally weighted rule–outcome pairs |
|---|---:|---:|---:|---:|
| Six singletons | 41 | 21 | 441 | 2,214 |
| Twelve Q1 questions | 137 | 45 | 369 | 1,386 |
| All fifteen pairs | 461 | 0 | 0 | 0 |
| All twenty-one questions | 461 | 0 | 0 | 0 |

The minimum error under uniform weights is 10.37% even with the full Q1 menu. For each set of identical replies, the best guess per test outcome makes at least the count of errors in the minority label. Priors may help average performance but cannot guarantee identification. Enlarged menus include some of the tests. Their zero counts describe identifiability in a finite grammar only.

**Why all pairs suffice here.** A forbidden singleton causes all five containing pairs to be rejected. A permitted singleton can participate in at most three rejected pairs, since each of at most three patterns can rule out at most one of them. This identifies the singletons. Each remaining rejected pair must itself be a forbidden combination. Conversely, for any omitted pair choose a forbidden singleton outside it. Adding just that pair to the rule leaves every other pair and singleton answer unchanged, yet flips a triple containing the pair and a different allowed letter. Thus every pair is necessary for perfect worst-case recovery by a fixed menu restricted to these input sizes. The proof depends on the six flags, monotonicity, the three-pattern cap and the requirement for all rules to be recoverable.

**Use for research.** When a requirement is missing, first find two plausible policies consistent with every available observation. If they would treat a reachable outcome differently, supply that exact distinction for clarification. If no independent source can decide it, defer. Testing on real obligations would require authorized owner decisions and examples outside the proposal class.

From YC run `python -B frontier-ai-research/experiments/clarification/limits.py`. It exhausts the public grammar, checks all 15 necessity witnesses and prints counts and fingerprints. No candidate or owner files, RNG, model requests, episodes or spend. This calculation followed the Q1 outcome. No new holdout was reserved.
