# Q1 · One answer corrected some rejections and introduced false passes

27 December 2026 IST · [Frozen protocol](../../protocol.md) · [Code](../../method.py) · [Evaluator](../../evaluate.py) · [Manifest](manifest.json) · [Counts](counts.json) · [Trial ledger](attempts.jsonl)

**Decision. Neither proposal passes.** Choosing a question where the graders agreed most strongly performed worse on average than asking where they disagreed most. A question selected to minimize expected errors improved balanced accuracy by 5.51 percentage points over maximum disagreement, but accepted more invalid outcomes. Its margin shrank to 0.56 points under the other proposed prior. No customer, rollout or time-saving inference follows.

## Independent synthetic owner

Sixteen fictional goals had six possible changes each. One author encoded an intended policy per goal. Two other authors proposed three plausible policies each, with one also choosing a question directly. The answers were scored under a restricted grammar. For each goal the updater mixed those proposal votes with a uniform distribution over the 461 policies in the grammar. It got exactly one truthful yes/no reply, except for the zero-question baseline. All twelve hypothetical questions were evaluated separately. No updater received two answers.

For each method we evaluated the same 29 combinations per card, comprising 111 valid and 353 invalid overall. Rates below are averages over cards, giving each card equal influence. Expected counts allow fractional ties. A lower rate of rejected valid work can compensate for more false passes in balanced accuracy. Our decision rule guards against that.

| Method, 50% proposal weight | Balanced accuracy | Invalid accepted | Valid rejected | Expected counts, invalid accepted / valid rejected |
|---|---:|---:|---:|---:|
| No question | 67.27% | 1.11% | 64.35% | 4 / 76 |
| Uniform question | 73.06% | 3.16% | 50.73% | 12 / 60 |
| Reviewer's direct question | 74.87% | 4.58% | 45.69% | 18 / 54 |
| Split proposals evenly | 75.99% | 3.53% | 44.49% | 13.45 / 55.57 |
| Challenge consensus | 72.90% | 3.13% | 51.08% | 12 / 62 |
| Minimize expected error | 81.50% | 4.32% | 32.67% | 16 / 45 |
| Best question in hindsight | 85.83% | 2.61% | 25.75% | 10 / 36 |

- **Primary.** Challenge minus split averaged −3.09 points, central 95% paired resampling range [−7.89, +1.80]. Five wins, one tie and ten losses. The independent owner rule was absent from the proposals on seven cards. However, the proposals were unanimous on 53 of 192 possible questions and correct on **all 53**. There were no independent examples of an incorrect unanimous answer to detect. Reject the strategy as tested. Its claimed mechanism remains untested on genuine cases.
- **Secondary.** Expected error minus split had 12 wins, one tie and three losses. The paired range was [+1.45, +9.24] points. At 90% proposal weight it was [−3.96, +4.49]. For C08 the expected-error question accepted two invalid outcomes and rejected ten valid ones, against one and nine for split. On C10 the expected-error question reduced balanced accuracy by 2.17 points versus no question despite a truthful reply.
- **Cost illustration after inspection.** Expected error trades about 10.57 fewer mistaken rejections for 2.55 more mistaken acceptances than split. A false pass costing over 4.14 times as much as a false rejection would favor split in a direct comparison at these counts. This illustrative threshold gives each outcome equal exposure and ignores question effort. The zero-question baseline can become preferable as well. No observed customer costs.

## Controlled omissions

Across 84 distinct proposals counted within cards, treat each as hypothetical truth and remove all copies from its panel. Constructed responses then disagree with 64 of 337 unanimous question votes. The same outcomes are reused under both conditions. First average within card and then across cards.

| Truth panel | No question | Split | Challenge | Expected error | Hindsight |
|---|---:|---:|---:|---:|---:|
| Present | 64.27% | 76.50% | 69.61% | 79.98% | 89.48% |
| All copies removed | 60.16% | 64.52% | 62.43% | 65.53% | 76.98% |
| Equal panel weights | 62.22% | 70.51% | 66.02% | 72.76% | 83.23% |

Removing a candidate also changes the distribution of remaining votes. This comparison is constructed from the proposals, so it cannot supply independent evidence about real owners. See the [mathematical follow-up](../../limits-results.md) for a limit imposed by the menu.

## Reproduction and scope

From the YC root run `python -B frontier-ai-research/experiments/clarification/run.py`. All six controls passed twice. Two fresh processes matched all 4,784 rows and counts, using 10,000 paired card resamples with seed 9001. A row is a hypothetical single question or the zero-question baseline, shared by selectors. First recorded analysis plus ledger serialization took 0.453 seconds excluding setup and tests. No paid services, training, external model inference or human time measurements. The [timing](timing.json) excludes author work. No malformed answers or retries. The synthetic author files are exposed now. Never use these cases as new holdouts.

The authors worked in fresh contexts and reported following file restrictions. They shared a filesystem and may share model priors. The coordinator supplied the goals, grammar, query options, scoring and priors. The owner could always be represented by the grammar, six changes covered the entire world and no reply was vague. Such advantages can disappear on real tasks. The observed gain measures question selection conditional on an invented hypothesis class. Automatic discovery of an unstated requirement, extraction from prose, reviewer patience and downstream transfer are unproven.
