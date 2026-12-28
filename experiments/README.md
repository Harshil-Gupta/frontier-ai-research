# Experiment register

**28 December 2026 · [C2 evidence screening](specifications/c2-evidence-screen.md) complete.** [20 papers](../research/curriculum-evidence.md), [release checks](../research/c2-release-audit.md), zero eligible. Metadata only. No new run, selected source, target comparison or reserved holdout.

**28 December - [C1 source choice](source-choice/results.md) complete.** [Exploratory protocol](source-choice/protocol.md). From frontier-ai-research run `python -B experiments/source-choice/run.py` and `python -B -m unittest discover -s experiments/source-choice`. No network or models needed.

**27 December 2026 · Reward, repair and source comparisons completed.** These are bounded exploratory studies, separate from the three proposed full studies below. The public tables and synthetic cards are now exposed. Work from the YC root with Python and the standard library. Leave recording modes alone.

| Study | What was measured | Read-only reproduction after setup |
|---|---|---|
| [R1 design](reward-transfer/protocol.md) and [result](reward-transfer/runs/2026-12-27-r1/results.md) | Republished training outcomes organized by repository and seed, with independent SQL check. No model training. [Setup](reward-transfer/setup.md) | `python -B frontier-ai-research/experiments/reward-transfer/run.py` then `python -B frontier-ai-research/experiments/reward-transfer/crosscheck.py` |
| [Q1 design](clarification/protocol.md) and [result](clarification/runs/2026-12-27-q1/results.md) | One truthful answer, synthetic owner decisions, 16 cards. [Identifiability](clarification/limits-results.md) and [menu sensitivity](clarification/menu-results.md) are post hoc. | `python -B frontier-ai-research/experiments/clarification/run.py`, then repeat with `limits.py` and `menu.py` in the same directory |
| [B1 design](repair-order/protocol.md) and [result](repair-order/runs/2026-12-27-b1/results.md) | Attempt budget on archived retrieval repair proposals, HotpotQA-style. Public score audit, no new episodes. | `python -B frontier-ai-research/experiments/repair-order/run.py` then `python -B frontier-ai-research/experiments/repair-order/crosscheck.py` |
| [Published repair arithmetic](../research/repair-evidence.md) and [two transfer matrices](../research/curriculum-evidence.md) | Integer constraints and rounded paper cells, no individual outcomes or training. | `python -B frontier-ai-research/research/check_comparisons.py` and `python -B frontier-ai-research/research/source_check.py` |

For an empty local cache use only the pinned public inputs in [R1](reward-transfer/runs/2026-12-27-r1/results.md) or [B1](repair-order/runs/2026-12-27-b1/results.md). Keep caches local. The [next comparisons](specifications/next-comparisons.md) require new evidence. No production or partner validation.

**27 December 2026 - Optional inference infrastructure, mocked only.** [Adapter and diagnostic commands](../inference/README.md). This is not a study result; no live gateway calls, new holdouts or changes to the D1-D3 or A1-A4 implementations.

**27 December 2026 · AgentRewardBench offline reanalysis.** Follow the [five read-only commands and cache instructions](web-audit/AGENTS.md). [A1](web-audit/runs/2026-12-27-web-a1/results.md) compares choices under two scoring methods. [A2](web-audit/runs/2026-12-27-web-a2/results.md) adds the archived judge. [A3](web-audit/runs/2026-12-27-web-a3/results.md) checks every fixed order and hindsight quota bounds. [A4](web-audit/runs/2026-12-27-web-a4/results.md) checks a split chosen after seeing A3. All four reproduced. No new trajectories, customer validation or full study 2.

**27 December 2026 · Banking metadata.** [Published regrade](handoff-audit/banking.md). From the YC root run `python -B frontier-ai-research/experiments/handoff-audit/check_regrade.py` to compare the 17 paired submissions. Internet required. No banking trajectories executed or regraded locally.

**27 December 2026 · Public archive audit.** [Retail transfer sensitivity and a separate rerun](handoff-audit/results.md). Exploratory reanalysis of synthetic public submissions, no new agent episodes. From the YC root use `python -B frontier-ai-research/experiments/handoff-audit/test_audit.py -v`, `python -B frontier-ai-research/experiments/handoff-audit/check_update.py` and `python -B frontier-ai-research/experiments/handoff-audit/audit.py`. The last two read public data over the network.

**27 December 2026 · D4 unrun.** [Provisioning feasibility screen](specifications/provisioning-screen.md). The workload evidence gate remains unmet. No implementation, generated starts, run directory or reserved outcomes.

**27 December 2026.** [D3 equipment controls](study1/runs/2026-12-26-s1-d3/results.md) reproduced under the [development design](study1/d3/design.md). The two-call settlement check left zero primary regret in this disclosed family. Keep D3 frozen. From the YC root run `python -B frontier-ai-research/experiments/study1/d3/run.py` to run the gate and compare ledgers without writing.

Start with the [experiment instructions](AGENTS.md) and [specification index](specifications/README.md). Paused study 1 has an [interface contract](specifications/booking.openapi.json) and [development acceptance checks](specifications/transfer-study.md).

**Study 1 development, 26 December 2026.** [D1 smoke gate and policy matrix](study1/runs/2026-12-26-s1-d1/results.md) and [D2 post hoc fixed-probe check](study1/runs/2026-12-26-s1-d2/results.md) reproduced. One disclosed family. From the YC root use the following read-only commands. Keep D1 and D2 frozen. Add new versions separately.

```powershell
python -B frontier-ai-research/experiments/study1/test_smoke.py -v
python -B frontier-ai-research/experiments/study1/run.py
python -B frontier-ai-research/experiments/study1/probe.py
```

**Completed, CPU only.** [Three measurement controls](results.md) and [a one-state learning experiment](transfer-results.md). Source code, frozen designs and reproduction commands are linked there. None uses an LLM. These are sanity checks, not replications or a commercial MVP.

**Completed separately.** [Blind micro-study](pilot/findings.md) with an agent-authored grader and separate label author. Python evaluation only, no outside model service.

**Proposed, unrun.** [Three studies](studies.md). The [live queue](../TODO.md) supersedes their initial order. Archive blind splits and baseline outputs before model-assisted generation. Freeze candidate prompts, task groups, randomization manifest, grading code and cost ceiling. Any change after a look at test outcomes starts a new, separately named study. Record failed runs including setup failures. Never run unreviewed code from model outputs, benchmark repositories or external inputs.

**Dependencies.** CPython 3.13.5 suffices for completed controls. The proposed local model requires a separately approved resource decision if unavailable on existing equipment. No services, downloads of model weights or accounts were activated.
