# C1 - A bigger gain on the training game can accompany a worse target score

28 December 2026 IST. [Protocol and exposure](protocol.md) | [Source cells](cast.csv) | [Calculation](run.py) | [Checks](test_source.py)

**Decision.** Do not rank training environments by the largest measured improvement on the game alone. In this table the rule beat uniform in six of ten comparisons yet lost on average. Even knowing all the in-game results did not protect the target. These are differences of reported means. No training, fresh holdouts, model calls or cost estimates.

## Data and boundaries

[Wang et al., CAST](https://arxiv.org/abs/2607.25308), 28 July 2026, sections 3.1-3.3, Tables 1-2 and appendix B.2. Qwen3-4B-Instruct-2507, five methods, three independent source choices, two targets. CAST uses solver guidance during training. Authors report four rollouts per instance, normally averaged across three runs. ALFWorld uses seen validation, WebShop uses 500 test instructions. The selected models saw no additional target training. These benchmarks overlap earlier project analyses. Games end at 200, 400 and 300 training steps respectively. Solver effort, per-run uncertainty and matched costs are unavailable from these cells. Training game success rates also differ in scale and headroom.

Extracted displayed in-domain and target cells in paper order. Blank ReAct source-specific target columns are inapplicable. The ReAct target rates are 30.2 and 18.8 percent. Arithmetic uses integer tenths and exact fractions. Uniform is the expectation over three choices, not a trained mixture. Regret is the gap to the best source or keeping the base, whichever scores higher.

## Target changes in percentage points

S = Sokoban, M = Minesweeper, R = Rush Hour. Highest initial score always picks S, lowest always R. Keep is zero throughout. Gain uses the greatest realized training-game improvement and therefore consumes information unavailable before training.

| Target | Method | Uniform | Highest | Lowest | Gain pick | Gain | Gain regret |
|---|---|---:|---:|---:|---|---:|---:|
| ALFWorld | GRPO | -2.97 | +1.30 | -2.30 | R | -2.30 | 3.60 |
| ALFWorld | GSPO | +1.87 | +4.00 | +9.80 | S | +4.00 | 5.80 |
| ALFWorld | DAPO | +0.17 | +7.10 | -11.60 | R | -11.60 | 18.70 |
| ALFWorld | GiGPO | +0.67 | +5.40 | +1.90 | R | +1.90 | 3.50 |
| ALFWorld | CAST | +7.70 | +8.20 | +11.20 | R | +11.20 | 0.00 |
| WebShop | GRPO | -1.33 | +1.60 | -0.80 | R | -0.80 | 2.40 |
| WebShop | GSPO | -1.47 | -0.80 | +2.10 | S | -0.80 | 2.90 |
| WebShop | DAPO | -2.17 | -1.30 | -5.20 | R | -5.20 | 5.20 |
| WebShop | GiGPO | -0.87 | -1.60 | -2.40 | R | -2.40 | 3.80 |
| WebShop | CAST | +3.87 | +4.40 | +0.90 | R | +0.90 | 5.40 |

All 15 game-method pairs improved on their own game. Of the 30 corresponding downstream cells, 5/15 ALFWorld and 8/15 WebShop results fell below base. Each source result is reused twice. DAPO on Rush Hour rose from 1.1 to 32.5 on the game, yet ALFWorld dropped from 30.2 to 18.6. Conversely CAST on Rush Hour gained 11.2 points on ALFWorld. The same game can accompany either outcome.

| Choice | Mean delta | Mean regret | Losses vs keep | Ties vs keep | Strict wins vs uniform |
|---|---:|---:|---:|---:|---:|
| Keep | 0.00 | 4.62 | 0 | 10 | 5 |
| Uniform | +0.55 | 4.07 | 5 | 0 | 0 |
| Highest initial | +2.83 | 1.79 | 3 | 0 | 9 |
| Lowest initial | +0.36 | 4.26 | 5 | 0 | 6 |
| Largest gain | -0.51 | 5.13 | 6 | 0 | 6 |

Highest initial success is indistinguishable from always picking Sokoban here. It lost on three of five WebShop comparisons. To separate those explanations, a fresh comparison needs checkpoints where initial source rankings change, with source identity held fixed. A fixed game, uniform selection and keeping the checkpoint must remain controls. Do not fit to these ten rows. No claim about population rates, causal effects, statistical significance, independent replication or compute savings.

## Reproduce from the project root

```powershell
python -B experiments/source-choice/run.py
python -B -m unittest discover -s experiments/source-choice
```

CSV SHA-256 after normalizing newlines to LF including final newline is 1a1c6f81c19779ced21ef92cc46ab78388bdfc394f4fc6ce79ed6ce05b16dcc6. The script checks order, coverage, range and published row means. A second calculation using the same extracted cells gave totals of -51 tenths for selected gains, +164 tenths across all target deltas and +462 tenths for the ten best options. It checks arithmetic, not independent transcription.
