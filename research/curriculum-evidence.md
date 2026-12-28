# Which generated experiences transfer?

## Gym-V and the fallback choice

28 December 2026 IST. Exploratory arithmetic on an exposed panel requested by the owner. [Registry](paper-registry.md) and [Table 4(b)](https://arxiv.org/html/2603.15432v1#S4.SS3). One baseline vector across four games cannot show a switch between starting models. No fresh evaluation or matched cost comparison. Separate from the original 20 and four supplementary checks.

Exclude the target from training. With the highest eligible initial score, Sokoban wins three times. When Sokoban is the target, Minesweeper wins. A fixed Sokoban rule needs a fallback. Uniform selection among the remaining three reproduces the supplied figure. This convention was inferred after exposure.

| Target | Highest initial gain | Uniform expected gain | Sokoban with uniform fallback |
|---|---:|---:|---:|
| FrozenLake | 35.4 | 35.37 | 35.4 |
| Game2048 | 0.9 | -0.27 | 0.9 |
| Minesweeper | 5.1 | 5.10 | 5.1 |
| Sokoban | 9.6 | 8.40 | 8.4 |
| Equal target mean | 12.75 | 12.15 | 12.45 |

The entire 0.30 gap comes from (9.6 - 8.4) / 4. A fixed priority order of Sokoban then Minesweeper ties exactly. This is a diagnostic equivalence chosen after inspection. A fresh study needs different leaders on identical menus across starts, a frozen fallback, unseen families and measured selection costs. Score units across games may have different practical value.

Reproduce with Python 3 using the printed deltas. Rows train, columns evaluate in table order.

```python
from statistics import mean
base = [0.3, 0.2, 1.1, 5.5]
gain = [[None,-2.7,6.5,8.6],[25.7,None,3.7,7.0],
        [45.0,1.0,None,9.6],[35.4,0.9,5.1,None]]
rows = []
for t in range(4):
    eligible = [s for s in range(4) if s != t]
    uniform = mean(gain[s][t] for s in eligible)
    top = max(eligible, key=base.__getitem__)
    rows.append((gain[top][t], uniform, gain[3][t] if t != 3 else uniform))
assert [round(mean(c), 2) for c in zip(*rows)] == [12.75,12.15,12.45]
```

[AgentGym-RL](https://github.com/WooooDyy/AgentGym-RL) is a metadata lead. The authors list Qwen2.5-3B and 7B across five scenarios. The README alone does not establish a leader switch, full cross-training matrix or costs. Check overlap with Xi before counting it. No target scores recorded for this lead.

## C2 · Can the leading source change without looking at the target?

28 December 2026 IST · [Eligibility rules](../experiments/specifications/c2-evidence-screen.md) · [C1, already exposed](../experiments/source-choice/results.md) · [Publication and inspection notes](paper-registry.md).

**No qualifying comparison in the original 20 papers.** Nine [agent and game comparisons](#game-and-agent-comparisons), four [cross-domain comparisons](#cross-domain-comparisons) and seven [additional studies](#additional-transfer-studies). The full-menu distinction remains untested on fresh, matched evidence. These exclusions provide no estimate of whether choosing by initial success helps or hurts. See [artifact checks](c2-release-audit.md). The [four supplementary checks](#supplementary-checks-on-training-choices) below are also descriptive.

**A change exists in a previously exposed panel.** [Xi et al., Table 3](https://arxiv.org/html/2603.12011v1) gives the five initial scores below. The [earlier design](check_comparisons.py) excludes the destination from the source menu for every target. For BabyAI as destination the leader changes from SearchQA to TextCraft. For the other four destinations BabyAI stays eligible and first. No subset was chosen to maximize a target gain. Do not compute another selection result on these known outcomes. Starting-score order by itself cannot establish transfer. The reward definitions and costs also differ.

### Game and agent comparisons

The [repository and release checks](c2-release-audit.md#games-and-agents) add configuration details and an access limitation for GIFT. The exclusions stand.

Figures below are published **initial source** values in paper order. Preserve their reported precision. Comparable confidence intervals for these starting vectors were not established. The test sizes below describe tasks or rounds, not independent training runs. Revisions identify the material inspected. A paper version is not a pinned generator build. Unless separately specified the exact simulator commit, independent training-seed count and selection-inclusive costs could not be verified. “Keep” means the paper includes the starting checkpoint on the relevant evaluation. Having a different target suite does not establish that it is unseen by this project or clean of pretraining exposure. “All arms” requires a separately trained policy for each source from each relevant start. Each row below is **descriptive only**.

| Source and generator | Starting checkpoints and game scores | Does the leader switch? | Keep, targets and arms | Replication and cost gaps |
|---|---|---|---|---|
| [CAST v1 §3](https://arxiv.org/html/2607.25308v1) · [author recipes](https://github.com/Wloner0809/CAST) | Qwen3-4B-Instruct-2507. In-domain scores for Sokoban 44.3, Minesweeper 4.5 and Rush Hour 1.1. | Only one start. Five methods reuse it. | Keep and all three arms. ALFWorld seen validation and WebShop already exposed. | 200 held-out instances per game and difficulty setting, four evaluation rollouts per instance. Usually three independent runs, 200/400/300 steps. No matched total costs including source probes. |
| [GIFT v2 Tables 1–2, §§4.1, B.3, C.2](https://arxiv.org/html/2601.05633v2) · RAGEN/verl with StarPO* | Qwen2.5-Instruct 1.5B then 7B. Matrix Games, TicTacToe, Who’s the Spy **7/1/2** and **40/40/25**. Math is a separate formal source. | Matrix alone → Matrix and TicTacToe tied. No strict reversal. Including formal Math yields the same formal leader for both. | Keep and separate game arms at both sizes. MMLU, MMLU-Pro, CommonGen and SocialIQA are external. CommonGen uses a model comparator. | Fixed task-prompt seed. 100 evaluation rounds. Gemini-2.5-Flash fixed for TicTacToe and Who’s the Spy. At most 250 iterations, group 16. Turns and opponent costs differ. No verified repeated training or cost of probing each start. |
| [lmgame-Bench v2 §3.3, Table 4, App. A](https://arxiv.org/html/2505.15146v2) · [GamingAgent](https://github.com/lmgame-org/GamingAgent) | Qwen2.5-7B-Instruct. Simplified gym-sokoban 6×6 and TetrisRL 4×4 with two types. Initial matching columns 11.3 / 4.7. | One start for this source comparison. | Keep and separate arms. Other game variants plus Blocksworld, GSM8K, BIRD and WebShop. | 256 test samples per simplified game. Validation chooses step 100 or 200. Eight H100s, roughly 2–3 hours per 100 steps, low-variance rollouts filtered. No per-arm and selection ledger. |
| [Social Gym study v1 §§3, App. B](https://arxiv.org/html/2611.31821v1) | Qwen3-4B-Instruct-2507 with SFT, 1.7B and 32B variants. No comparable initial vector linked to one-game arms. | Unidentified. | SFT and base controls described for 4B. Werewolves, Undercover and Insider sampled together. Spyfall, Resistance and Chameleon held out within the suite. | Ten lighter repeats of the mixture, with half as many deals as the main recipe. Fixed deals do not supply separately charged training arms. |
| [CAMOPD v1 §§3–4](https://arxiv.org/html/2611.21094v1) · GameWorld paused 100-step evaluation | Shared Qwen3.5-4B. Suite A has two sources and B three different sources. Initial comparable per-source vector unverified. | Different menus, one student start. | Prompted base and single-teacher specialists exist. Held-out GeoDash and Doodle Jump are from the same game benchmark. | 30 executions per target task, no matched cross-checkpoint training and selection ledger. |
| [Orak v3 §5.6 Table 7](https://arxiv.org/html/2506.03610v3) · [Orak author release](https://github.com/krafton-ai/Orak) | Llama 3.2 1B and 3B. Individual play scores do not correspond to individually trained arms. | No rank comparison for the actual training choices. | Base and pooled fine-tuning. Ten training games with two held-out games or all twelve with non-game targets. Data quality and volume variants. | No matched per-game seed and cost comparison. Changing the mixture cannot isolate a single source. |
| [Reasoning Gym v2 §§4.2–4.3 and appendix](https://arxiv.org/html/2505.24760v2) · [generator library](https://github.com/open-thought/reasoning-gym) | Qwen2.5-3B-Instruct for category transfer. No second start with matching vector. | One comparable start. | Base comparator. Separate procedural categories. Internal held-out domains share the generator suite. Only a subset carries through to external evaluation. | Three independent runs described for cross-domain evaluation. The example configuration assumes four GPUs. The paper reports about 1,500 A6000-hours across experiments. No per-arm or selector cost. |
| [Xi et al. v1 §3, Tables 3 and 5](https://arxiv.org/html/2603.12011v1) · AgentGym-RL | Qwen2.5-Instruct 3B and 7B. WebShop, SearchQA, TextCraft, ALFWorld, BabyAI **15.30/23.66/14.50/13.19/61.83** and **28.59/31.19/33.63/26.56/67.00**. | Yes for one of the five existing leave-destination-out menus. All-five leader unchanged. | Keep and all separate arms. Each destination has previously been seen. Target environments double as sources for other choices. | Test set sizes 200/400/100/200/90 in listed order. Avg@8 describes trajectories. Independent training seeds and matched costs unverified. Dense and binary rewards differ. |
| [Paying Less Generalization Tax v1 §§4–5, App. A](https://arxiv.org/html/2601.18217v1) | Warmed Llama-3.1-8B V1/V2. Common ALFWorld, WebShop, Sokoban **25.8/34.4/12.5** and **21.9/38.3/14.1**. | WebShop remains first. If excluded, ALFWorld stays first. | Both starting controls. Common three-domain matrix. SciWorld omitted in V1. Earlier target outcomes exposed. | Three seeds, 150 steps. Trained scores average the last four saved checkpoints. WebShop uses 500 test goals. Eight A100s per common setup. No all-in ledger or independent second size. |

**Exposure.** Screened by titles, headers, methods, appendices and selected rows of untrained source scores. Search results and articles can interleave outcomes with metadata. An Orak qualitative result about intra-game adaptation and general narrative claims were visible. Treat all reviewed panels as literature, with no newly reserved holdouts. No downstream score matrix collected, no source selected on a new target and no eligibility claim from a public headline. Previously exposed CAST, Xi and the two warmed checkpoints remain excluded.

### Cross-domain comparisons

28 December 2026 IST · Second pass. The unit is one paper and its releases. A source is the actual training domain or task generator. An unrelated benchmark in the same subject cannot supply an initial source score. Unknown includes the denominator and uncertainty if a matching initial vector could not be isolated. A missing record means it was not established in the inspected releases. **All four are descriptive only.** See [revision notes](paper-registry.md) and [artifact checks](c2-release-audit.md).

| Source and method | Starting checkpoints and initial source evidence | Leader | Keep, training arms and target independence | Replication and costs |
|---|---|---|---|---|
| [Hu et al. v3 §3.2, F.2 Table 7](https://arxiv.org/html/2506.19733v3) · GRPO, 40,000 problems each in math, code and knowledge-intensive reasoning | DeepSeek-R1-Distill-Qwen-1.5B and Llama-3.2-3B-Instruct. Sixteen benchmark columns do not give a predeclared score on each of the three training sets. | Unknown. | Both base rows present. Three separate Qwen arms. Only Math-RPT-Llama listed for Llama. The code and knowledge recipes do not verify completed runs. Authors cleaned training overlap with evaluation. Independent reserved targets unverified. | The 18-model observational comparison, DAPO variant and intermediate checkpoints cannot replace matched training seeds. One epoch, eight H100s for the main recipe. Per-arm consumption and probe costs unknown. |
| [Corrêa et al. v1 §§4–5, Tables 1, 4–6](https://arxiv.org/html/2612.36734v1) · IPC 2023 Learning Track, TRL 1.15.0, GRPO with rank-16 LoRA | Gemma 4 E4B-it and Ministral-3-3B-Reasoning-2512. Eight common domains. See initial scores below. | **Miconic twice.** Nearest rival trails by two displayed points on Ministral. | Both bases and all eight specialists per start. The five newly authored domains come from the same team. Appendix B reports mean and best expert per domain, with the latter chosen after testing. Neither identifies each expert on each new domain. | §5.1 footnote 3 reports repeats with different seeds. Counts, matched evaluation seeds and full run records unverified. On eight H100s, Gemma experts took 2.5–18.4 hours each, 76 hours combined. Table 5 groups experts and estimates FLOPs. No complete ledger for both starts. |
| [Wang et al. v4 §3.2, Tables 2–3](https://arxiv.org/html/2602.12566v4) · M2RL, Nemotron 3 Nano blend, GRPO | Qwen3-4B-Base followed by common supervised fine-tuning (SFT). The raw base did not independently start the five RL arms. No matched pair of initial source vectors. | One start. | SFT control and individual math, coding, science, instruction-following and agent runs. Nine evaluation benchmarks. Merging and distillation reuse specialists. No separate reserved target family established. | Sixteen rollouts per prompt. Matched independent seeds unverified. Useful training GPU-hours below. Costs for initial probes, selection and time to a common target unverified. |
| [Cheng et al. v1 §3, Figures 3 and 8](https://arxiv.org/html/2506.14965v1) · GURU-18K, 3,000 examples per domain | Qwen2.5-7B-Base and 32B-Base. Math, code, science, logic, simulation and tabular. Column-normalized heatmaps do not supply commensurate untrained source scores. | Unknown. | The preprint describes six single-domain arms and a mixture at each size. The heatmaps do not establish paired unchanged controls. Thirteen online tasks every ten steps inform checkpoint selection by best average. A fresh evaluation outside that selection is essential. | Up to 200 online examples per dataset, with a length filter on ARC-AGI. No verified paired seeds or selection-inclusive costs for all twelve single-domain runs. See [version differences](c2-release-audit.md). |

**Planning, source fields only.** The authors use the competition split of 89–99 training tasks per domain. They exclude Rovers and Sokoban for context limits. On the unchanged eight-domain menu, Table 1 reports whole percentages for the untrained models on 30 easy tasks per domain with three samples each (avg@3, validator success, temperature 1, 16,384-token limit). These are in-distribution proxies. Ninety completions share 30 tasks. No matched uncertainty intervals established. The small gap on Ministral warrants caution. Do not change to pass@3, remove Miconic or use the medium test set to obtain a reversal.

| Base | Blocksworld | Childsnack | Ferry | Floortile | Miconic | Satellite | Spanner | Transport |
|---|---|---|---|---|---|---|---|---|
| Gemma | 7 | 50 | 47 | 0 | 81 | 20 | 16 | 3 |
| Ministral | 0 | 28 | 37 | 0 | 39 | 20 | 18 | 9 |

**Cost check.** [M2RL Table 2](https://arxiv.org/html/2602.12566v4) reports 400 updates, batch size 128 and 16 rollouts for each individual source. Coding used 6,404.4 GPU-hours and science 1,140.8. Local arithmetic gives **5.61×** for coding relative to science. The authors point to response length and reward calculation costs. Matching step counts can leave substantial compute differences. These training totals alone cannot price a selector.

**Exposure log, 28 December.** The previous session reported one planning outcome summary row visible beside an appendix heading. The continuation isolated just the two in-distribution Base columns of Table 1. A text filter missed pipe-delimited tables during methods review. Part of Hu's observational table (models 10–15) and several M2RL Table 3 benchmark rows were visible. GURU captions and prose included qualitative transfer findings. Treat the reviewed panels as exposed. No downstream values copied here, scored, used to choose a menu or reserved for confirmation. Subsequent inspection used column labels, explicitly named source fields, method text and artifact metadata. No new blind material was opened.

### Additional transfer studies

28 December 2026 IST · Seven additional papers checked against the [same criteria](../experiments/specifications/c2-evidence-screen.md). **All seven are descriptive.** The [artifact audit](c2-release-audit.md#additional-transfer-studies) separates manuscript settings from release defaults. The [registry](paper-registry.md) identifies versions. Unless specified, matched training and evaluation seeds, a common pre-training probe denominator, generator revisions used in the runs, independent reserved target families, and measured costs including selection were not verified.

| Source and method | Untrained source evidence and change of leader | Controls, arms and independence | Replication and cost |
|---|---|---|---|
| [Yu Li et al. v1 §§2–3, Tables 1, 3–8](https://arxiv.org/html/2507.17512v1) · GRPO, DeepScaleR, CountDown, CodeR1, Knights-and-Knaves and Logic Puzzle Baron | Qwen2.5-7B Base and Instruct. Two source labels change order. Three missing counterparts preclude identifying the leader on the full menu. Details below. | Both references and separate runs for all five datasets. CodeR1's Table 6 omits the code columns included for other arms. External benchmark names alone do not show reserved independent evaluation. Both starts have the same size. | Eight A100s. Math, code and puzzle use different token limits, rollout counts and epochs. Different rewards include partial credit for Logic Puzzle Baron. No comparable run bills. |
| [Liu et al., SPIRAL v3 Tables 1, 4–5, 10, 13](https://arxiv.org/html/2506.24119v3) · three self-play games | Table 5 Base Model initial win rates against Gemini-2.0-Flash are 17.5%, 21.5%, 15.6% for TicTacToe, Kuhn Poker and Simple Negotiation. Trial counts and checkpoint mapping for that block unverified. No second matched specialist menu. | Table 5 includes a base comparator, three specialists and Snake, Pig Dice and Truth and Deception. Table 4 uses specialist opponents. The multi-model and Qwen3-4B-Instruct comparisons do not repeat the entire specialist block. | Table 10 uses seeds 14, 42 and 100 for Qwen3-4B base and multi-game comparisons. Appendix B estimates about 25 hours per run on eight H100s. Opponent, probing and per-arm costs unverified. |
| [Wang Yang et al. v1 §2, Tables 2–4 and Appendix E](https://arxiv.org/html/2602.01365v1) · GRPO, 5,000 examples per domain | Qwen3-4B-Base only. DeepSeek-R1-Distill-Qwen-7B provided difficulty annotations. It did not repeat the choice. | Begin and last evaluations for math, science, logic and puzzle training. Two use tests within their source datasets. No fresh confirmatory panel established. | Eight responses per problem. Appendix E specifies seed 0. The text, example configuration and public launcher describe different epoch counts. Actual usage by arm unresolved. |
| [Derek Li et al., Omni-Thinker v3 §4 and Tables 1, 5](https://arxiv.org/html/2507.14783v3) · multi-task GRPO | Qwen2.5-7B-Instruct only. No second starting vector. | Base and four single-task columns for coding, math, general QA and writing. Each single-task checkpoint selected on validation. Sequential and merged variants do not add starts. | Three-epoch ceiling and batch setting 256 × 6 for single-task RL. Reward computation and evaluation differ by task. No full ledger. |
| [Lei Yang et al. v2 §3, Appendix A and Tables 6–7](https://arxiv.org/html/2606.02398v2) · GRPO | Qwen3-4B-Thinking-2507 and Phi-4-mini-reasoning. No matched source vector for both. | Qwen has a base and four individual math, code, QA and writing experts. Phi has a base and sequential math, QA and math refresh. No comparable four-way choice. Checkpoint selection uses each current domain. AIME25 is reused for validation and separately excluded in a sensitivity analysis. | 5,120 training cases per main domain. Validation sizes 30 for math and 50 each elsewhere. No verified repeat or cost series across both families. |
| [Creus Castanyer et al., GlyphBench v1 §4, Appendices E–G and I](https://arxiv.org/html/2609.34214v1) · game environments | Qwen3.5-4B for 25 single-task curves. Task-specific return scales make ranking curves unjustified. No second trained start. | Base, game mixture, math and code policies evaluated on Reasoning Gym. The 100-task policy also uses held-out instances of the same tasks. No verified external panel for every single-task policy. | One training seed per single-task run. The paper and release describe different evaluation counts. No paired all-in compute record. |
| [Ning et al., Witness v1 §§2–3 and Appendix A.3](https://arxiv.org/html/2609.32208v1) · interactive puzzles | Qwen3.5-9B and Qwen3.8-27B. No isolated training by each game. No complete initial vector tied to such arms. | Base comparisons. Each update pools eight episodes from each of 22 games. Eight validation games select checkpoints. Seventeen private test games remain with maintainers. Four external transfer tasks do not supply the absent arms. | Three validation and five test evaluation seeds. 176 episodes before filtering. The paper reports about 950 B300 GPU-hours for one 27B mixture. The public release uses a revised harness. |

**Why the reversal in Yu Li et al. is incomplete.** Tables 4 and 8 agree on the following initial source-labelled percentages. Only the Base and Instruct rows and these two columns were used. The paper uses OpenCompass, temperature 0.7, top-p 0.95 and an 8,192-token output cap. CountDown uses a TinyZero split augmented with 1.36k 24-game examples. Knights-and-Knaves uses its test split. The 10k and 5.4k training sizes are not evaluation denominators. Exact scoring denominators and confidence intervals for these cells remain unverified.

| Start | CountDown | Knights-and-Knaves |
|---|---|---|
| Qwen2.5-7B Base | 1.05 | 17.86 |
| Qwen2.5-7B Instruct | 24.35 | 10.14 |

An unmeasured source could still rank first for both models. Do not drop DeepScaleR, CodeR1 or Logic Puzzle Baron, substitute an average over external benchmarks, or infer a full ranking from the reversal. A release with comparable source probes on all five, independent outcomes on the same tests per arm, paired runs and measured decision costs would materially change this assessment.

**Exposure.** The Witness abstract displayed public aggregate test results during the check of its release terms. SPIRAL captions, GlyphBench headings and other paper text included qualitative findings. The specialist base fields and the two named Yu Li source columns above are public. Treat all these panels as literature only. No private test items obtained, no new outcomes scored and no holdouts reserved.

### Supplementary checks on training choices

28 December 2026 IST · Session reconciliation. The [original screen](#game-and-agent-comparisons) covered 20 papers. These four distinct comparisons came from notes outside that count, including TAC already cited below for a different question. They add no eligible panel. See [inspected releases](c2-release-audit.md#supplementary-releases) and [manuscripts](paper-registry.md#supplementary-material-for-c2).

**Which choice did the authors actually vary?** Each entry fails before target scoring. Across the four, no pre-training vector tied to a complete menu at two starts was verified. Its leader, trial denominator, precision and uncertainty therefore remain unknown. Exact generator builds, paired training and evaluation seeds, independent reserved targets and the time and cost of reaching a common target including selection were also unverified. A cited code revision identifies the public release inspected.

| Study and initial models | Intervention and controls | Reason to stop |
|---|---|---|
| [TAC v2, Fig. 1, §4.1 and App. C](https://arxiv.org/html/2606.25178v2) | The figure describes separate runs of 1,000 queries per source over two epochs. The online study uses six GURU-derived domains with OpenScienceReasoning-2 for STEM. It includes an unchanged comparator, Qwen3-1.7B-Base and Llama3.2-3B-Instruct. | The three seeds for online curricula cannot be assigned to a second set of single-source runs. The [launcher](c2-release-audit.md#supplementary-releases) names a different checkpoint. A paired unchanged control for each offline arm remains unverified. |
| [State2State v1, §§4.1–4.3, 5.4, Table 5](https://arxiv.org/html/2608.04934v1) | Main setup uses Qwen3-4B and 8B. Table 5 compares no preliminary training, ScienceWorld human-task RL and ScienceWorld state matching. All three paths include downstream ALFWorld RL. | This varies the objective in one source. The no-pretraining path still gets target training. Equal preliminary steps do not price the choices. Two model sizes in the main setup cannot supply the missing source comparison. |
| [RITE v2, §§5.1–5.2](https://arxiv.org/html/2510.11184v2) | Qwen2.5 7B and 32B. Math3–5 and DeepScaler math examples are filtered for Python-solvable tasks and used within math. Four mathematical and three outside benchmarks. | No separate training choice for each input collection established. Instruct baselines do not identify the exact unchanged starting model for every run. A group of 16 samples is not 16 training seeds. |
| [CUA-Gym v2, §§3.1, 4.2 and C.4](https://arxiv.org/html/2605.25624v2) | Qwen3.5-35B-A3B and 397B-A17B. RL uses 10,858 verified tuples from over 80 environments. The separate diversity study uses teacher demonstrations at 35B, comparing 10 with 80 environments at 3,000 trajectories, plus an 80-environment condition at 6,000. | The authors cite the expense of environment-level RL as their reason for using distillation. The controlled 3,000-trajectory contrast tests breadth. It cannot identify which single environment to train on. Neither separate RL arms nor their paired unchanged controls could be established. |

**A cost observation with a narrow interpretation.** [CUA-Gym Appendix C.4.3](https://arxiv.org/html/2605.25624v2) reports approximately five days per 1,000-step pooled RL run. The two H200 allocations imply approximately 23,040 and 61,440 GPU-hours. Check with `python -B -c "print(192*5*24, 512*5*24)"`. These totals compare different model scales. Assigning a fraction to each environment would assume equal cost and ignore interaction within the mixture. The paper documents an expensive research decision. It gives no evidence of willingness to pay for a selector.

**Exposure and decision.** The TAC online results were previously public in this record. Qualitative findings appeared in the captions and prose of these checks. The planning appendix row mentioned in the earlier exposure log was the Dyeworks avg@3 summary. Its values were excluded. No new downstream score was recorded, no independent case was reserved, and the original screen remains frozen. Reopen only under the [existing criteria](../experiments/specifications/c2-evidence-screen.md).

## 28 December - What can be known before training?

[Our C1 calculation](../experiments/source-choice/results.md) uses the [CAST tables](https://arxiv.org/abs/2607.25308). The largest in-game gain picked a source below the unchanged target in six of ten decisions. The strongest initial source always had the same identity. A fixed-source comparison on a different checkpoint ordering is needed.

**A competing online method.** [Yang et al., TAC](https://arxiv.org/abs/2606.25178), Table 1, report macro pass@1 on 14 reasoning benchmarks over three seeds. Their gradient-based training scheduler scores 33.9 vs 32.1 for SEC on Qwen3-1.7B and 31.3 vs 29.7 for the math-first schedule on Llama3.2-3B. Both comparisons use the strongest other displayed mean. This updates the training mix after observing gradients. It cannot be treated as a free pre-training feature. Appendix C.2 reports 1.06 seconds added to a 115-second step on four H100s with projection dimension 1,024. Section 4 uses 4,096 by default. Measure that configuration directly before using the overhead estimate in a budget. A fair future test would give a pre-training selector and an online scheduler the same total compute, subtract selection costs and evaluate on independent workflows. Neither paper supplies that head-to-head comparison.

## 28 December 2026 - What does selection cost against a simple sampler?

[RISED, Wang et al., 1 October 2026](https://arxiv.org/abs/2610.00979), sections 4-5 and appendix C.6. The authors jointly train on ALFWorld, WebShop and DBBench. RISED selects 64 of 128 generated groups and adds rubric-conditioned self-distillation. Validation averages four rollouts per prompt and then weights environments equally. Table 2 reports means over multiple runs. The exact replicate count was not established here.

| Backbone | GRPO-64 | Strongest other mean | RISED | Difference from strongest |
|---|---:|---:|---:|---:|
| Qwen2.5-3B | 48.4% | 53.0% round-robin variance | 54.2% | +1.2 pp |
| Qwen3-4B | 51.6% | 57.9% GRPO-128 | 58.5% | +0.6 pp |

**Local break-even calculation.** Table 9 averages the first 300 steps on the 3B model. RISED took 252.9 seconds per step versus 177.3 for round-robin variance. At those rates RISED would have to reach the same prespecified target in at most 70.1% as many steps to tie elapsed time. That is 29.9% fewer steps, before pricing the additional eight-GPU judge alongside 32 training and rollout GPUs. Reproduce from the project root with `python -B -c "print(177.3/252.9, 1-177.3/252.9, 252.9/177.3-1)"`. This assumes constant rates. Neither actual time to the same target nor an equal-cost performance difference follows from final scores. Do not apply the 3B timing to 4B.

**Implication for [comparison C](../experiments/specifications/next-comparisons.md).** Include a round-robin variance baseline when per-rollout rewards exist. Count judge time, teacher inference and candidate generation. The paper's online choices combine selection and distillation within training environments. They cannot establish the value of choosing a source before training on an independent target. No new blind matrix, training job, significance claim or change to the study gate. A cost-matched comparison against this sampler on fresh workflows could change that assessment.


27 December 2026 IST · H1, H5, H8 and H9 · [Arithmetic](check_comparisons.py) · [Existing environment map](simulation-environments.md)

**Begin with the target, its scoring rule and the selection cost.** An agent improving in the simulator establishes learning in that simulator. Evidence strengthens when the task family, generator, tool interface, implementation and outcome judge are progressively more independent. A new seed in the same simulator changes very little. Real-world usefulness still requires independent validation.

## What seems to work

| Evidence | What transfers | Why it matters for a small founder |
|---|---|---|
| [No Regrets, NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1d0ed12c3fda52f2c241a0cebcf739a6-Abstract-Conference.html) | Selecting tasks that the policy sometimes solves is a strong curriculum baseline in binary-outcome worlds. | Start with unseen seeds, random coverage and a success-variance heuristic. Count attempts used to estimate difficulty. A bad grader can also create variance. |
| [VeriEnv, ICML 2026](https://proceedings.mlr.press/v306/chae26a.html), [Table 5 and exclusions](https://arxiv.org/html/2603.10505v1) | Successful trajectories from recreated sites improve WebJudge-7B success on 220 accessible Mind2Web-Online tasks. Qwen3-4B goes from 13.18% to 20.45%, Llama-3.2-3B from 11.36% to 24.55%. ADP already scores 24.09% for the latter. | Closest to an independent interface. Eighty blocked tasks excluded. Model grading and possible overlap of comparison training data with target distribution limit interpretation. |
| [EnvSched, Tables 1–3](https://arxiv.org/html/2610.37609v1) | On 2,550 tasks across 51 EnvScaler environments, balancing coverage and reward variation improves Qwen3-4B BFCL-v3 multi-turn from 28.83 under random scheduling to 31.88. Coverage alone gives 29.71, exploitation alone 29.17. Three seeds reported. | Prior art for adaptive task selection. One 200-step run uses 64 tasks × 8 rollouts × 200 = 102,400 trajectories. Equal rollout counts need not equal runtime. |
| [SynthAPI, §§4–5](https://arxiv.org/html/2610.37648v1) | Across 849 supervised tuning runs the reported error for extrapolating normalized performance on the high-compute quarter is 0.0285 with composition variables against 0.1706 for quantity alone. The diagnostic set combines AppWorld with new apps from the same generator. | A fitted relationship for a known target mixture is useful. It doesn't price an individual environment for a new model and customer. Even evaluating the diagnostic subset took 1.8 million episodes. |

## A second comparison changed the baseline

[Paying Less Generalization Tax, Table 2](https://arxiv.org/html/2601.18217v1) reports mean success over the last four checkpoints of 150 training steps, using three seeds. Both starting policies use Llama-3.1-8B-Instruct. V1 had a WebShop warm-up. V2 incorporated supervised demonstrations and other trajectories. We applied the [same choice rules](source-check.md) to ALFWorld, WebShop and Sokoban, excluding the destination from the training menu. The V2 extension adds SciWorld, unavailable for V1. It includes the same six V2 cells as the smaller matrix. Never count them twice.

| Average target change, points | Uniform | Best on itself | Best on other domains | Chosen by other checkpoint | Best source in hindsight | Declines |
|---|---:|---:|---:|---:|---:|---:|
| V1 common | −9.52 | −7.67 | −11.30 | −7.73 | −7.67 | 4/6 |
| V2 common | −4.72 | −4.67 | −3.77 | −4.67 | −3.50 | 6/6 |
| V2 all | −4.35 | −5.50 | −2.93 | unavailable | −2.68 | 12/12 |

The proxy beats random on the displayed means in both comparable panels, by 1.78 and 0.05 points. The second difference is around the reporting precision. This is counterevidence to treating a proxy as useless. **Keeping V2 unchanged beats all twelve off-domain choices on the target metric**. For WebShop, even the best alternative, SciWorld, gives 35.8% against 38.3% before further training. The source domain can still improve substantially. A buyer valuing both capabilities might choose training. These were single-source experiments and cannot exclude a superior mix.

After observing those losses we added an explicit no-training action. A hindsight chooser then reaches +0.50 on V1 and zero on V2. A selector forced to spend can beat competing selectors while destroying value. Include the unchanged model and direct target training, when available, in future decisions. None of these averages includes the price of measuring a proxy, and the same starting policies, few environments, prior exposure and rounded numbers preclude a clean confirmation.

From the YC root run `python -B frontier-ai-research/research/source_check.py` for exact arithmetic from the displayed cells, all choices, regret and a second implementation of the first comparison. No model calls or new seeds. The [original calculation](check_comparisons.py) independently agrees on both earlier mean rows.

## A small independent check on the selection problem

We recomputed gains from the displayed base and training cells of [Xi et al., Table 3](https://arxiv.org/html/2603.12011v1), ignoring the summary columns. Five sources, five targets, two Qwen2.5 sizes. For each target exclude training on it, leaving four candidate sources. Each selection method receives a hypothetical equal deployment weight for each target. Original training amounts, reward scales, turn limits and environment difficulty differ. This is post hoc arithmetic on rounded average scores, with no trial-level inference.

| Mean target gain in displayed points | 3B | 7B |
|---|---:|---:|
| Uniform source over the other four | +3.32 | +3.44 |
| Source with largest improvement on itself | +5.90 | +2.02 |
| Best transfer to three other targets, excluding itself and the current target | +2.91 | +2.69 |
| Source that worked best on this target for the other model size | +3.11 | −0.79 |
| Hindsight best for this exact model and target | +8.91 | +9.19 |

Twelve of 40 off-diagonal changes were negative. Training on BabyAI gave the largest observed improvement on WebShop for 3B (+13.06). For 7B the same choice drops WebShop by 18.34 points. That one example strongly affects the five-target mean. The proxy comparison has already seen the target with another model. It is an optimistic test of cheap prediction in one respect and pays no measurement cost in this calculation. Neither the matrix nor the observed reversal establishes a general negative relationship.

From the YC root run `python -B frontier-ai-research/research/check_comparisons.py` to print every decision and the arithmetic check in [repair evidence](repair-evidence.md). Python standard library only. This calculation uses copied numeric differences, not recorded training episodes. The paper is about cross-environment fine-tuning and does not isolate generator quality.

**Decision.** Keep target-aware selection as a research problem. Defer commercial infrastructure until a partner supplies repeated source-to-target experiments with selection costs and a target independent of the synthesis pipeline. Treat a source-only gain or a cheap proxy model as an input to test. Compare with stratified random selection and coverage plus learnability under a fixed total budget. [Proposed screen](../experiments/specifications/next-comparisons.md).
