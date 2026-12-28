# Asking from a wider menu helped in one of six comparisons

27 December 2026 IST · [Exploratory plan](menu-study.md) · [Exact calculation](menu.py) · [Input manifest](runs/2026-12-27-q1/manifest.json)

A reviewer gets one answer before deciding 20 new three-change combinations per synthetic owner. An unrestricted pair menu can distinguish **all** rules in the [grammar](limits-results.md) if *all* pairs are answered. With just one answer the extra options reduced aggregate error cost in one setting, tied twice and increased it three times. All six comparisons reuse the same 16 owners, 54 valid and 266 invalid outcomes. No independent replication. The old two-change test items are excluded from every arm to avoid asking the exact test.

Loss = wrongly rejected valid outcomes + price × wrongly accepted invalid outcomes. Price is hypothetical. The prior is the weight assigned to six proposals relative to all allowed rules. One fixed price changes both the selector's objective and each method's accept threshold. Restricted = 12 possible questions. Wide = 21. Fractions average exact ties. Lower is better.

| Prior | Price | No answer | Direct | Split restricted | Split wide | Risk restricted | Risk wide | Wide vs restricted risk, owner W/T/L |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 50% | 1 | 49 | 41 | 43.82 | 41.92 | **35.67** | 36.50 | 2/12/2 |
| 50% | 4 | 54 | 51 | 53.42 | 53.75 | **49** | **49** | 0/16/0 |
| 50% | 16 | 54 | 54 | 54 | 54 | 54 | 54 | 0/16/0 |
| 90% | 1 | 42 | 41 | 29.25 | 30.30 | 32 | **29** | 3/11/2 |
| 90% | 4 | 53 | 51 | 44.77 | 44.72 | **41.67** | 45.50 | 2/12/2 |
| 90% | 16 | 54 | 51 | 51.30 | 52.33 | **44.67** | 49.17 | 2/13/1 |

For the first row the restricted rule accepts one invalid outcome and rejects 34.67 valid ones. The wide rule accepts two invalid and rejects 34.5 valid. In the only wide win, the margin over the cheap restricted split is **0.25 error units across 16 owners**. At the higher cost and 50% prior every method rejects every triple. A zero false-pass count alone obscures that failure. The first row's best improvement over asking nothing is 13.33 units. Divided by 16, a question costing more than 0.83 mistaken rejections would erase that saving before other costs. Even this assumes 20 such decisions per answer.

Under each assumed prior a larger menu can never increase *predicted* optimal loss, since all existing questions remain available. The observed owner distribution can violate those predictions. Policy assumptions and the cost of a wrong decision matter more than counting possible questions. Stop optimizing the toy. A [decision on real evidence](../specifications/next-comparisons.md) needs independent outcomes and a priced alternative.

**Audit.** From YC run `python -B frontier-ai-research/experiments/clarification/menu.py`. This prints all counts including uniform controls, selection rates, cost margins, matched owner signs and fingerprints. Uses integer posterior weights and rational aggregation. Two label implementations agree for every query and triple over all 461 policies. A separate local check by intersecting sets of rejecting policies matched all 18 aggregate cost cells for no answer and both risk selectors, and verified the original manifest hashes. No stochastic simulations, charges, retries, absent cases or new data. This deterministic calculation reuses the exposed Q1 inputs. No new attempt ledger, recorded author time or sampling interval. No actual owner labor or monetary observations.
