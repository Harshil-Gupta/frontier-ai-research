# Start here when resuming research

29 December - [Terminal-Bench checks](research/terminal-bench-checks.md) are separate from the paused studies. See [next steps](TODO.md) before continuing. Do not push to a public destination.

## Resume from the 28 December 2026 checkpoint

Research paused at the owner's request after commit `c135234`. Start from the latest private `main` including the documentation follow-up. Read [AGENTS.md](AGENTS.md), [README](README.md), [status](STATUS.md), [decisions](DECISIONS.md) and [the queue](TODO.md). The [two-session assignment](COORDINATION.md) is complete. The lead owns shared trackers. All current research questions require fresh evidence.

**C2 follow-up to `78d7ecb`.** The [supplement](research/curriculum-evidence.md#supplementary-checks-on-training-choices) and [release reconciliation](research/c2-release-audit.md#supplementary-releases) leave the pause in place. After every analysis follow the [private publication checklist](AGENTS.md#publish-every-completed-analysis). The lead refreshes the dashboard and publishes the findings and reader together to private `origin/main`. After each verified push, share the short X draft in chat under the same checklist.

| Question | Where the work stopped | Evidence that would justify the next step |
|---|---|---|
| A · Did review prevent a costly acceptance error? | Snorkel returned previously cleared tasks. Delphik offered vendor audits. Zero of 30 visible listings had an audit badge. Payment and recurrence remain unknown. [Evidence ledger](market/customer-evidence.md) | Look for the same missed obligation on two comparable reviewed deliveries. Record one aggregate row per batch in `market/customer-evidence.md` with the original checks, changed decision, independent resolution, final disposition, payer, time and cost. |
| H2 and N4 · Can a changed grade be trusted? | Terminal-Bench retained 134 of 162 changes and restored 28. The public dispute set selected cases on disagreement. [Archive review](research/benchmarks.md#screening-task-defects-against-acceptance-decisions) | Require a consequential decision and independent judgments covering changed and unchanged cases. Check whether the original grader reproduces its own scores on identical saved outputs. |
| B · Which repair should ship? | B1 measured recovery on archived cases. [Repair evidence](research/repair-evidence.md) | Look for recurring expensive attempts, a direct repair baseline and independent fresh cases that can reveal regressions. |
| C · Which training environment should come first? | In C1 the highest starting score always selected Sokoban. The original 20 studies and four supplementary checks leave the choice unresolved. [Release audit](research/c2-release-audit.md) | Screen a new release for a unique change of leader across checkpoints, complete arms and comparable costs including selection before viewing target outcomes. Follow the [eligibility rules](experiments/specifications/c2-evidence-screen.md). |
| H9 · Does zonal failover warrant simulation? | The last check reached Harbor v0.31.0 release metadata and issue 4270. Runtime behavior remains unverified. [Status](STATUS.md) | Require a single documented workload meeting all three [D4 conditions](experiments/specifications/provisioning-screen.md). |

If no qualifying evidence arrives, stop at the recorded decision. Keep exposed examples out of future holdouts. The [discovery guide](discovery/field-guide.md) is unsent. Outreach, spending, training, public release and live diagnostics require separate authorization. Record each milestone using the [project closeout instructions](AGENTS.md).

## Repository and prior work

**28 December · Private checkpoint.** [Supplier continuity](market/competitor-analysis.md#supplier-continuity) remains unverified for procurement. See [status](STATUS.md) for the Harbor metadata check. Follow the [conditional queue](TODO.md) on new evidence only. The saved offline batch passed.

**28 December 2026 IST · Acceptance evidence screened.** Read the [decision memo](reports/decision-memo.md), [post-review returns](market/customer-evidence.md#tasks-returned-after-review), [vendor audit offer](market/customer-evidence.md#vendor-paid-audits) and [conditional queue](TODO.md). The two accounts do not establish a common payer. Preserve the earlier [commercial review](market/three-direction-screen.md). The [archive screen](research/benchmarks.md#screening-task-defects-against-acceptance-decisions) records overlapping sources, exposure and missing independent judgments. No A, H2 or N4 run is ready.

**28 December 2026 IST · Original C2 screen.** No eligible panel in [20 studies](research/curriculum-evidence.md). The [release audit](research/c2-release-audit.md) and [verification record](STATUS.md) explain what was checked and what was exposed. Resume the [conditional queue](TODO.md) only on new evidence. No C2 experiment was run and no holdout was reserved.

**Private repository.** [Harshil-Gupta/frontier-ai-research](https://github.com/Harshil-Gupta/frontier-ai-research) holds the complete project history on `main`. The initial research and handoff commits are `e02b648` and `0d721fc`. Run `git fetch origin` and `git status --short --branch` before resuming. Use the latest `origin/main`. The working records and dashboard include individual experiment decisions. Keep this history private. The `.env` file, private caches and local exports are excluded.

**Local verification.** On the source machine, the ignored bundle is an offline backup. From the project directory use `git bundle verify .local/exports/frontier-ai-research.bundle` and `git bundle list-heads .local/exports/frontier-ai-research.bundle`. Compare the main branch to `git rev-parse HEAD`. On this Windows workspace Git reported an ownership mismatch. For commands here, use the per-command option shown in `git -c "safe.directory=$((Get-Location).Path.Replace('\','/'))" status` if needed. No global setting changed. The [offline dashboard](dashboard/index.html) opens locally. Rebuild with `python -B dashboard/build.py` using markdown-it-py.

**28 December · [C1](experiments/source-choice/results.md) is complete and exposed.** Lead owns shared trackers. Incidental exposure is documented. Check [status](STATUS.md) for reproduction and limitations, then [decisions](DECISIONS.md). The older priorities below apply to commercial work. Do not restart C1 or rerun live diagnostics.

**Two sessions, 27 December.** The [division of work](COORDINATION.md) is complete. The other session owns the [commercial review](market/three-direction-screen.md). The lead has integrated technical results and shared trackers. Preserve both sessions' work. New parallel assignments should claim distinct files first.

**27 December 2026 · Resume after R1, Q1, B1 and two transfer comparisons.** Read [the decision](reports/decision-memo.md), [next action](TODO.md), [first-party reports](market/customer-evidence.md) and [matched comparisons](experiments/specifications/next-comparisons.md). Preserve [the registered results](experiments/README.md). R1 and B1 use archived numeric outcomes. Q1 owners and proposal files are synthetic, shared on disk and now exposed. The menu follow-up and second transfer table are exploratory. No full study held-out cases were used. The [A4 result](experiments/web-audit/runs/2026-12-27-web-a4/results.md) and [D4 conditions](experiments/specifications/provisioning-screen.md) still apply.

Work only in `frontier-ai-research`. The active question is which expensive acceptance decision changed after an ordinary review missed a reward requirement. Evidence of review labor alone is insufficient. Look for a recurring, independently decided case, a cheaper alternative and the person who bears the cost. [Discovery](discovery/field-guide.md) is unsent. Do not revisit known cases to tune a better score, spend, run external models, publish or contact anyone. Keep the booking simulator paused.

## Optional inference tooling

28 December 2026 - Global launcher and skill installed and matched to repository copies. [Groq passed three synthetic tasks](STATUS.md) in normal PowerShell. Restricted shell discovery timed out. Offline verification is complete. The [saved batch check](inference/README.md) requires the source machine's ignored ledger. No live rerun is due. The [research queue](TODO.md) is separate. [New selection evidence](research/curriculum-evidence.md) does not reopen training.

## First five minutes

1. Read [project instructions](AGENTS.md), [founder context](README.md), [status](STATUS.md), [decisions](DECISIONS.md) and [the live task queue](TODO.md). The queue owns the next action. If this summary ever lags, use the latest dated status and task entry.
2. For experiments, read [experiment rules](experiments/AGENTS.md) and the [specification index](experiments/specifications/README.md). Find the active study and its prerequisites there. Check which files actually exist before assuming implementation has begun.
3. For the rationale, consult the [founder decision](reports/decision-memo.md) and [independent review](reports/independent-review.md). The reviewer found a rule that matched the toy replay experiment without extra branches. Keep that baseline. The prior blind checker was a single synthetic exercise. Its cases are now public within the project and cannot serve as fresh holdouts.

## Study 1 development through D3

Start with the [equipment comparison](experiments/study1/runs/2026-12-26-s1-d3/results.md). The [design](experiments/study1/d3/design.md), implementation and run already exist. The simple settlement check met the development stop condition. From the YC root verify with `python -B frontier-ai-research/experiments/study1/d3/run.py`. All three development records are exposed. No holdouts consumed.

Read the [D1 smoke and retry matrix](experiments/study1/runs/2026-12-26-s1-d1/results.md) and [D2 fixed check](experiments/study1/runs/2026-12-26-s1-d2/results.md). Both are disclosed exploratory work. Follow the [register](experiments/README.md) for verification commands. Do not re-record, tune on these cases or reuse the development planner as hidden.

## Reproduce the first cycle

From PowerShell in the YC workspace root, run the following commands individually. Use CPython 3.13.5 for the original environment. These scripts use only the standard library. They print to the terminal, require no model or service, and do not launch the proposed studies.

```powershell
python -B frontier-ai-research/experiments/controls.py
python -B frontier-ai-research/experiments/transfer.py
python -B frontier-ai-research/experiments/pilot/evaluate.py
```

Compare the outputs with [controls](experiments/results.md), [bandit](experiments/transfer-results.md) and [grader comparison](experiments/pilot/findings.md). Elapsed time varies. Preserve discrepancies and record the runtime before considering any change to an old result.

## Which file do I change?

| Need | Authoritative record |
|---|---|
| What happened, when and how it was checked | [STATUS](STATUS.md) |
| First open action, expected outcome and blockers | [TODO](TODO.md) |
| Why a direction changed | [DECISIONS](DECISIONS.md) |
| Research horizon and gates | [Plan](RESEARCH_PLAN.md) |
| What was run vs proposed | [Experiment register](experiments/README.md) |
| Protocol, interface and acceptance tests | [Specifications](experiments/specifications/README.md) |
| Literature and commercial evidence | [Source index](references/sources.md) |
| Hypotheses and reasons to reopen them | [Register](hypotheses/register.md) |
| Interview preparation, unsent | [Discovery guide](discovery/field-guide.md) |

## Leaving notes

Use the [project closeout checklist](AGENTS.md). A concise entry should let another agent answer these questions without chat history.

- Which dated study, revision, file or decision changed?
- What exact command, input or public source supports the result?
- What failed, stayed unknown or remains blocked?
- Which file should the next agent open first, what should they produce and when should they stop?

Keep labels, latent parameters and reserved cases out of handoff notes. Report their version and exposure status only. No background job advances this programme.
