# Frontier AI research · daily reports

# 29 December 2026 — Terminal-Bench trial counts and Gym-V fallback

## Finding
Of 75 Terminal-Bench 2.0 submission folders, only Grok CLI had uneven counts. We found five results for 38 tasks and six for 51.

## Evidence and limits
The three job summaries total 497 trials against 496 files. The scored set remains unknown. In Gym-V, one fallback decision explained the full 0.30-point edge.

## Next question
Verify which trials counted before estimating score effects. Choose the backup game before testing.

Source in project folder — research/terminal-bench-checks.md

## Daily record

### Activity · Full Terminal-Bench archive (STATUS.md)

[Counted 32,803 trial result files](../research/terminal-bench-checks.md#full-archive-count) across 75 submissions. Only Grok CLI had unequal counts across tasks. Its job summaries total 497 trials against 496 files. Stop pending the actual scoring manifest. No score or ranking impact established.

Passed `python -B research/terminal_checks.py --tree` after handling alternate task spellings and API rate limits. Offline checks and a synthetic two-page listing with a job summary passed. Refreshed and checked the dashboard and local links. Docker daemon reachable but no BusyBox image available. No live probe. No new evidence of paid repeat deliveries found. Origin fetched, public visibility confirmed. Private publication remains blocked.

### Activity · Trial eligibility and framework overlap (STATUS.md)

[Manifest audit](../research/terminal-bench-checks.md#attempt-counts-in-the-issue-3114-sample) found five attempts in all 1,780 submission-task pairs. The validator sets a minimum. The selected sample cannot establish wider prevalence. Close this check pending unselected trial metadata. [AgentGym-RL](../research/c2-release-audit.md#agentgym-rl-overlap) repeats the Xi framework snapshot. No target scores collected. Wait for a qualifying new release.

Passed `python -B research/terminal_checks.py --manifest`, offline checks, dashboard build and consistency check. No reward replay or Docker run. Fetch succeeded with a command-local ownership exception. GitHub API still reports public visibility, so publication remains blocked.

### Activity · Terminal-Bench measurement checks (STATUS.md)

[Terminal-Bench checks](../research/terminal-bench-checks.md). Four synthetic examples matched upstream at 567c989. Unequal attempts can change the appropriate standard error. Check whether submission rules permit them. No public trial replay or live Docker measurement. Docker denied API access. Run `python -B research/terminal_checks.py` for arithmetic and parser checks, which passed. Dashboard build and consistency check passed. Local only. GitHub reported public visibility, Git metadata writes and shell DNS were blocked. No public contribution.

### Activity · Gym-V verification and X drafts (STATUS.md)

Checked the [Gym-V calculation](../research/curriculum-evidence.md#gym-v-and-the-fallback-choice) against [Table 4(b)](https://arxiv.org/html/2603.15432v1#S4.SS3). The 0.30-point difference depends entirely on the fallback for Sokoban. A fixed second choice selected after inspection gives a tie. This example cannot establish a general advantage. The [next research action](../TODO.md) remains conditional. The [publication checklist](../AGENTS.md#publish-every-completed-analysis) now includes an X draft in chat after every verified push. No social post sent.

---

# 28 December 2026 — Can starting scores guide training?

## Finding
In CAST, choosing the game with the biggest training gain left the agent below its starting performance in 6 of 10 decisions. Choosing the strongest starting game always picked Sokoban.

## Evidence and limits
The original 20 studies and four supplementary checks leave the benefit unknown. In a separate four-game Gym-V check, the entire 0.30 point edge over fixed Sokoban came from the fallback on one game.

## Next question
Reopen C2 when the leader changes across checkpoints on the same menu, every choice has comparable costs including selection, and independent tests remain unseen. The benefit is still unknown.

Source in project folder — research/curriculum-evidence.md

## Daily record

### Activity · Gym-V fallback sensitivity (STATUS.md)

[Exposed four-game check](../research/curriculum-evidence.md#gym-v-and-the-fallback-choice). The 0.30 advantage over fixed Sokoban with uniform fallback comes entirely from one fallback. One start, no replication. Reproduce from the project root with python -B -c "from pathlib import Path; exec(Path('research/curriculum-evidence.md').read_text(encoding='utf8').split(chr(96)*3+'python')[1].split(chr(96)*3)[0])". Arithmetic and dashboard checks passed. No training or live inference. Next check AgentGym-RL metadata on resumption. Private sync blocked by Git metadata permissions, DNS and unverified destination access.

### Activity · Private publication workflow (STATUS.md)

The [standing instructions](../AGENTS.md#publish-every-completed-analysis) now cover every completed analysis across both sessions. This update includes the [four C2 checks](../research/curriculum-evidence.md#supplementary-checks-on-training-choices) and the refreshed [reader](../dashboard/index.html). The new read-only check flagged a stale HTML reader after an instruction changed. Rebuild with `python -B dashboard/build.py`, then verify with `python -B dashboard/build.py --check` before pushing. See the [handoff](../HANDOFF.md) for the paused scientific work.

### Activity · C2 session reconciliation (STATUS.md)

The other session's paused checkpoint `78d7ecb` includes the 20-paper screen. Recorded [four supplementary checks](../research/curriculum-evidence.md#supplementary-checks-on-training-choices) separately. Nine original pins matched and [four additional release trees](../research/c2-release-audit.md#supplementary-releases) are documented. The planning row previously disclosed was Dyeworks avg@3. Public caption claims were visible. No target values from those rows used, no reserved cases, no protocol change and no new study. The two CUA-Gym pooled totals recomputed to approximately 23,040 and 61,440 GPU-hours. Individual source costs remain unknown.

Updated the [registry](../research/paper-registry.md), [sources](../references/sources.md), [decision](../DECISIONS.md), [H5](../hypotheses/register.md), [plan](../RESEARCH_PLAN.md), [coordination](../COORDINATION.md), [entry point](../HANDOFF.md) and [queue](../TODO.md). The pause remains in effect. No experimental reruns were needed for a documentation update. No model inference, delegated work, purchases, customer contact or publication.

**Local checks.** Matched 24 distinct paper IDs to the registry (9 + 4 + 7 original, 4 supplementary) and 14 + 4 direct GitHub snapshots, excluding two setup links. All 145 experiment files and the commercial comparison matched the paused commit byte for byte. From this directory, verify with `git diff --exit-code 78d7ecb -- experiments/ market/three-direction-screen.md` and check for untracked additions with `git status --short -- experiments/ market/three-direction-screen.md`. Use the per-command Git option in the handoff if needed. The earlier 142-file digest also matched.

Validated paths and tables in 100 tracked Markdown files and parsed 66 Python files without running the experiments. Rebuilt with `python -B dashboard/build.py` using the existing user-installed Markdown renderer. Verified links and section anchors in 172 offline reader files. All four embedded downloads matched their local reports. The checks cover local navigation and content, without a fresh browser test or a complete retest of external URLs. No dependencies installed. At this checkpoint the notes and dashboard were still local.

### Activity · Documentation handoff (STATUS.md)

The owner paused work after the [research checkpoint](https://github.com/Harshil-Gupta/frontier-ai-research/commit/c1352345a885fc389b8511090bc9b6e2ccb3c10e). All 209 tracked paths, modes and Git object IDs matched private GitHub at that commit. Anonymous access returned 404 and the source machine's backup verified. The [handoff table](../HANDOFF.md#resume-from-the-28-december-2026-checkpoint) now collects the findings, exposure limits, remaining uncertainties and evidence needed to resume. The [README](../README.md) and [queue](../TODO.md) point to it. Rebuilt the offline dashboard and checked local links and protected file hashes. This documentation update required no experiment reruns, inference or workers.

### Activity · Private checkpoint (STATUS.md)

Checked [supplier continuity](../market/competitor-analysis.md#supplier-continuity) and updated the [source index](../references/sources.md) and [queue](../TODO.md). The founder described a spinout. The Mechanize reports remain secondary. No commercial access verified. [Harbor issue 4270](https://github.com/harbor-framework/harbor/issues/4270) was still open. Only [release metadata](https://github.com/harbor-framework/harbor/releases/tag/v0.31.0) was checked for v0.31.0. Current retry behavior remains unverified. No new evidence to reopen D4. Preserved all experiments and the original commercial comparison.

### Activity · Acceptance and regrading evidence screened (STATUS.md)

Read the [return and payment accounts](../market/customer-evidence.md#tasks-returned-after-review), [4.1 release, Harbor requirements and versioned audit methods](../research/benchmarks.md#screening-task-defects-against-acceptance-decisions). Checked 134 + 28 = 162, 134 / 11,550 = 1.16% and 28 / 162 = 17.28%. Verified the four Task Verification Bench method pages against revision `5bb20c2`. This release splits the methodology into four pages. The cached default-branch view used a different organization. The audit and regrade partly cover the same tasks. The public overview displayed defect examples and aggregate results. They are exposed. No individual outcome files inspected, code from those sources executed, holdouts used or new scores calculated.

Updated [hypotheses](../hypotheses/register.md), [memo](../reports/decision-memo.md), [sources](../references/sources.md), [decision](../DECISIONS.md), [handoff](../HANDOFF.md) and [queue](../TODO.md). No post-review payer and repeat loss verified. No new test protocol or implementation. No external inference, worker assignment or outreach.

### Activity · Vendor audit offer checked (STATUS.md)

Compared the [resale and direct channels](../market/competitor-analysis.md#who-sells-an-audit-separately) and counted flags in Delphik's [public catalog](../market/customer-evidence.md#vendor-paid-audits). The full and filtered endpoints agreed on zero badges across 30 listings. An advertised separate service leaves payment, repeat corrections and net savings unverified. No qualifying delivery records, sign-in, sample downloads or outreach. Preserved the other session's comparison. See [sources](../references/sources.md), [decision](../DECISIONS.md) and [next action](../TODO.md).

### Activity · Saved batch verified offline (STATUS.md)

On the source machine, `python -B -m inference.verify_batch da2828d0198846c58a1f0a9ee541c903` verified all three synthetic tasks. The hashes, routing fields and aggregate totals matched the earlier record (342.010 ms discovery, 1,538.767 ms completion and 970 tokens including 513 reasoning tokens). This checks the saved records only. The ignored ledger is absent from a fresh clone. No gateway call, worker assignment or experiment. Marked this step complete in the [queue](../TODO.md) and [handoff](../HANDOFF.md).

### Activity · Private GitHub delivery verified (STATUS.md)

Changed the empty [GitHub repository](https://github.com/Harshil-Gupta/frontier-ai-research) to private at the owner's request before uploading. GitHub returned private visibility. Unauthenticated Git access failed and anonymous API access returned 404. Pushed the original two commits without rewriting them. Local `main` now tracks `origin/main`. The initial tip `0d721fc` and all 209 paths, file modes and object IDs matched the authenticated remote. No secrets, local exports or private input caches were included. The [handoff](../HANDOFF.md) and [queue](../TODO.md) now reflect the completed transfer. No research results changed and no workers or inference services were used.

### Activity · Earlier local snapshot verified (STATUS.md)

The baseline commit `e02b648` captured 209 project files. A local clone of its Git bundle reproduced all 209 files byte for byte with conversion off. Checked Windows conversion separately with Git's checkout filters. All 145 files under `experiments/` and the commercial comparison stayed byte-identical under `.gitattributes`. Other differences were limited to line endings. Verified all project Markdown links to local files, two identical dashboard builds, four matching downloadable reports and desktop and mobile navigation. The protected studies were not rerun. No gateway diagnostics, worker calls or external publication. See the [handoff](../HANDOFF.md) for the source machine's export path.

### Activity · C2 verification and delivery (STATUS.md)

Closed [C2 evidence screening](../research/curriculum-evidence.md) with 0 eligible comparisons in 20 distinct papers. The [release audit](../research/c2-release-audit.md#search-and-verification) documents 14 direct snapshots and the search limits. Version and design gaps leave the effect unknown. The [queue](../TODO.md) now requires new evidence. Preserved exposure history including incidental public result rows. No new scores, private test access, reserved holdouts, training, experimental reruns, provider calls or worker assignments.

Verified counts of 9, 4 and 7 studies against the [registry](../research/paper-registry.md), initial scores and costs against the cited tables, and repository paths against pinned trees. Clarified test counts and distinguished Reasoning Gym's four-GPU example from the paper's total A6000-hours. The public URL check returned 81 successful HEAD responses. GURU's run listing was readable separately, and GIFT's anonymous repository remained inaccessible. All 142 protected experiment files, the eligibility specification and the commercial comparison matched the starting SHA-256 values. Only the two experiment indexes changed. No experimental code or inputs changed.

Updated this [handoff](../HANDOFF.md), [decisions](../DECISIONS.md), [plan](../RESEARCH_PLAN.md), [coordination](../COORDINATION.md), [sources](../references/sources.md), [indexes](../experiments/README.md) and [dashboard](../dashboard/index.html). Rebuild the dashboard with `python -B dashboard/build.py` from the project directory. Verified the offline reader on desktop and mobile widths, including navigation to both C2 documents and internal links. Git was initialized inside this project only. At that point the destination had yet to be supplied. The snapshot excludes `.env`, `.local/` and bytecode. The two credential-pattern matches were the same localhost rejection fixture in a test and its rendered copy. No global Git configuration change.

### Activity · C2 additional comparisons screened (STATUS.md)

Seven [additional studies](../research/curriculum-evidence.md#additional-transfer-studies) bring coverage to 20 papers and [14 repository trees](../research/c2-release-audit.md). No eligible study. Verified the partial CountDown and Knights-and-Knaves reversal against the untrained rows of both Tables 4 and 8 in Yu Li et al. Confirmed that the release configurations for GlyphBench and Witness require version-specific interpretation. The seven new panels are descriptive, including public aggregate exposure in the Witness abstract. No private materials acquired or new outcomes scored. Next verify the citation, count and preservation checks and leave the conditional queue. No new study, training, paid work, provider or worker calls.

### Activity · First thirteen release checks complete (STATUS.md)

Checked author links, readable repositories and supporting data in the [public release inventory](../research/c2-release-audit.md). The AgentGym example menu differs from Xi's paper, and Reasoning Gym's Llama configuration covers external math. GIFT's anonymous URL returned HTTP 403. No matching public run archive established for three other studies. No decision changed. No outcome files opened, external code executed or study reruns needed at this milestone. Next inspect the remaining title leads in [TODO](../TODO.md).

### Activity · C2 adjacent studies checked (STATUS.md)

Reconstructed [the four interrupted leads](../research/curriculum-evidence.md#cross-domain-comparisons) from versions and [public artifacts](../research/c2-release-audit.md). Thirteen studies screened to date, zero eligible. Verified Hu's Llama script inputs against the paper and model list, the two base columns for eight IPC domains, M2RL's cost ratio (`python -B -c "print(round(6404.4/1140.8, 2))"` gives 5.61) and both GURU versions including the proceedings supplement. Separate preprint and proceedings claims. Public result rows appeared incidentally in Hu and M2RL, along with earlier planning exposure and qualitative GURU claims. All are excluded from blind use. No outcome analysis, new holdout, calls to models, worker dispatch or spend. No study or code changed, so experiments were left intact. Finish repository and remaining literature checks per [queue](../TODO.md).

At this checkpoint all 333 relative links across nine changed files resolved, including eight fragments. Both source vectors matched the table, with Miconic ahead by 31 and 2 displayed points. All 142 protected experiment files, the C2 eligibility specification and the other session's commercial review matched their pre-edit hashes.

### Activity · C2 game and agent screen complete, adjacent releases pending (STATUS.md)

[Screen](../experiments/specifications/c2-evidence-screen.md), [first nine records and exposure](../research/curriculum-evidence.md), [source revisions](../research/paper-registry.md). GIFT has a tie. One previously exposed Xi menu changes leader. No row clears the cost and independence conditions. Next inspect related cross-domain training supplements and author releases. No worker assignment, provider call, new outcome table, experiment, cost or holdout. Only metadata and prior initial source scores inspected for selection. No rerun needed for this documentary checkpoint. The 142 existing experiment files excluding the two indexes and new screen were fingerprinted before changes.

### Activity · C1 completed, C2 evidence screen next (STATUS.md)

[Result](../experiments/source-choice/results.md), [protocol](../experiments/source-choice/protocol.md), [CSV](../experiments/source-choice/cast.csv), [runner](../experiments/source-choice/run.py), [tests](../experiments/source-choice/test_source.py). All 15 source comparisons improved on their training game. 13 of 30 downstream comparisons fell below base. Largest gain selected a losing source 6/10 times. The most successful starting game was always Sokoban. One checkpoint, unequal budgets, two dependent targets. No confirmatory evidence. No new holdouts consumed, training, worker calls or outreach. All arithmetic deterministic.

Reproduce from the project root with `python -B experiments/source-choice/run.py` and `python -B -m unittest discover -s experiments/source-choice`. All 99 offline tests passed, including four C1 tests. Checked local links. Ran unittest discovery from each research test directory and the inference command below. Checked displayed averages, repeated output and arithmetic totals. [TAC and CAST notes](../research/curriculum-evidence.md), [registry](../research/paper-registry.md), [source index](../references/sources.md), [register](../experiments/README.md), [plan](../RESEARCH_PLAN.md), [decisions](../DECISIONS.md), [handoff](../HANDOFF.md) and [queue](../TODO.md) updated. Earlier results preserved. Next agent should screen metadata for a changed source ranking before opening new targets. Stop if no eligible data.

### Activity · Live Groq validation completed in user PowerShell (STATUS.md)

This supersedes the installation and validation blockers in the earlier entry below. Global skill and launcher hashes match the staged copies. No change to credentials, default OVH pin, billing or gateway settings. [Mandatory policy](../AGENTS.md), [contract and CLI](../inference/README.md), [adapter](../inference/provider.py), [trial helper](../inference/experiment.py), [smoke command](../inference/__main__.py), [worker](../inference/worker.py), [offline audit](../inference/verify_batch.py) and [tests](../inference/test_worker.py).

The user ran the installed launcher. Codex checked local start and finish records. Each job is a fixed, authorized synthetic integration check with a precomputed answer. No research labels, repository text or instructions were sent. The earlier two failures remain below. All four successful calls reported groq/openai/gpt-oss-120b and body openai/gpt-oss-120b. No reported fallback or client retries. Cost unknown.

| Task and ID | Outcome | Completion ms | Total tokens | Reasoning tokens |
|---|---|---:|---:|---:|
| route-fixtures f3a05d80c94e4d14b2490f0492e97e1a | Accepted, adapter 2 | 552.824 | 407 | unknown |
| classify 79079e5e61594f198d9ab26c7bedb6a5 | Restricted session discovery timeout 10015.346 ms, unscored. Stopped before POST. | unavailable | unknown | unknown |
| classify 9f5384a12c71403ab98006bd0ef50a5f | Accepted | 393.406 | 300 | 149 |
| extract d9971b93378b404b8aeb7f3b79bc40a5 | Accepted | 597.361 | 344 | 190 |
| normalize 6f61086335ba4581b6b36e9c08a7414a | Accepted | 548.000 | 326 | 174 |

The new user-shell batch passed three ordered-array checks. Codex independently reproduced every v3 successful input and output hash. All three count headers were absent, consistent with no fallback reported. This cannot rule out invisible gateway retries. No live output was rejected. Rejection, escalation and ambiguous duplicate headers were checked offline. The earlier v2 logs lack output hashes. No retroactive fabrication. No provider parameter sweep. After the live run, duplicate HTTP routing header rejection was added and tested offline only.

**Checks from project root.** The inference suite passed 39 tests. Seven research test directories passed 56 tests. All 95 offline tests passed. Changed local links checked. Saved batch recorded 342.010 ms discovery and 1538.767 ms completion in aggregate, 970 total tokens including 513 reasoning tokens. Do not extrapolate from three diagnostics.

```powershell
python -B -m unittest discover -s inference -t .
python -B -m inference.verify_batch da2828d0198846c58a1f0a9ee541c903
Get-ChildItem experiments -Recurse -Filter 'test*.py' | Group-Object DirectoryName | ForEach-Object {
    Push-Location $_.Name
    try { python -B -m unittest discover } finally { Pop-Location }
}
```

**Research.** No further qualifying paired post-review losses surfaced. [The new RISED comparison](../research/curriculum-evidence.md) calculates the time advantage needed against a simple sampler. Added to the [registry](../research/paper-registry.md) and [index](../references/sources.md). No study was reopened. See [decisions](../DECISIONS.md), [handoff](../HANDOFF.md) and [remaining gates](../TODO.md).

### Activity · Worker attempts and evidence review (STATUS.md)

[Worker setup](../inference/README.md), [handoff](../HANDOFF.md), [queue](../TODO.md) and [decision](../DECISIONS.md) updated. No credentials or default routing changed. The [evidence screen](../market/customer-evidence.md) found no qualifying pair of paid batches. No study reruns or outreach.

Both invocations targeted synthetic route-fixtures v1 via groq:openai/gpt-oss-120b. The ignored local ledger retains per-attempt metadata.

| Run ID | Outcome | Decision |
|---|---|---|
| 8b38efb9228241d2a15cfcfef0956e69 | invalid_configuration before network access. Reader rejected the extra GROQ_API field. Now explicitly ignored. | Failed, null reward |
| 95b7aad7656f49d0adb3a4e101f887e0 | One discovery timeout after 10010.516 ms. No HTTP status, completion attempt, route or usage. | Failed, null reward |

No model answers received or rejected live. The five route expectations were written independently and checked offline. No listener visible on port 3001. Docker API denied access. Windows denied both global directories. Staged install and repeat install succeeded under a disposable profile inside .local. Unsupported task refused before dispatch. Global discovery and live completion remain unverified.

From the project root run `python -B -m unittest discover -s inference -t .` (28 passed including mocked rejection, fallback, credential isolation and audit checks). Live reproduction only after resolving [blockers](../TODO.md) via `python -B -m inference.worker route-fixtures --confirm-synthetic`. New local links checked.

### Decision · Publish the dashboard with each analysis (DECISIONS.md)

The owner requested publication after each analysis. The lead publishes findings, updated trackers and the offline dashboard together to the [existing private repository](https://github.com/Harshil-Gupta/frontier-ai-research). Follow the [project checklist](../AGENTS.md#publish-every-completed-analysis). Public hosting would require a separate decision.

### Decision · Keep comparisons of different training decisions separate (DECISIONS.md)

The [supplement](../research/curriculum-evidence.md#supplementary-checks-on-training-choices) changes no eligibility decision. A mixture's breadth, an objective within one source and an online schedule each vary a different choice. CUA-Gym documents the expense of running a finer comparison. Equally dividing its pooled bill across environments cannot recover what separate runs would cost. Preserve the pause and the [original eligibility criteria](../experiments/specifications/c2-evidence-screen.md). Reconsider H5 only on a fixed menu with a clear change in the leading source, paired controls, selection-inclusive costs and unseen independent tests.

### Decision · Compare the original grader with itself (DECISIONS.md)

For [previously graded work](../research/benchmarks.md#what-the-fixed-outputs-establish), check the same saved submission with the same verifier before attributing a disagreement to a missing requirement. Keep missing evidence and instability separate. Reopen H2 when a residual error affects a documented decision with independent evidence. Neither [selected disputes](../research/benchmarks.md#what-a-public-defect-archive-can-establish) nor a review confined to changed scores supplies the pass and failure coverage required for N4. Existing results and protocols stand.

### Decision · Distinguish public certification from avoiding rework (DECISIONS.md)

Keep A conditional. A vendor can [buy an audit separately](../market/competitor-analysis.md#who-sells-an-audit-separately) and show findings to prospective customers. [No listing in this snapshot](../market/customer-evidence.md#vendor-paid-audits) established a purchase. A verified receipt would change the payment finding. To support prevention, also require repeated decisions after ordinary review, independent resolution and net savings for the payer over the cheapest adequate check. Do not equate a task price with inspection cost or a supplier's loss.

### Decision · Keep the complete research history private (DECISIONS.md)

Use the owner's [private repository](https://github.com/Harshil-Gupta/frontier-ai-research) for collaboration and backup. The recorded attempts, working notes and offline dashboard belong together in this history. Any future public release would need a separate review of the files, their embedded copies and their history, including [the aggregate-only rule for B1](../experiments/repair-order/AGENTS.md).

### Decision · C2 eligibility after 20 papers (DECISIONS.md)

The [two measured sources in Yu Li et al.](../research/curriculum-evidence.md#additional-transfer-studies) change order between Base and Instruct. Three more datasets were separate choices, so the highest source remains unknown. Preserve the full menu. [Release differences](../research/c2-release-audit.md#additional-transfer-studies) also preclude silently substituting current recipe settings for observed run costs. Only a documented unique leader switch on a fixed menu, complete costed arms and fresh independent tests can reopen protocol design. This decision concerns identifiability. It does not reject the proposed selector.

### Decision · C2 cross-domain screening (DECISIONS.md)

Keep all [four adjacent panels](../research/curriculum-evidence.md#cross-domain-comparisons) descriptive. The same leader appears in both planning models. Hu's Llama recipes do not document the missing arms. GURU's validation tasks informed selection, and M2RL's equal steps used unequal compute from one start. Preserve the [version and exposure distinctions](../research/c2-release-audit.md). Only a complete matched panel with a credible source switch, independent fresh tests and measured total costs could justify a protocol.

### Decision · C2 first screen (DECISIONS.md)

Different leaders are possible under one existing Xi menu. It is already exposed and has no matched cost ledger. [GIFT's tie and seven other records](../research/curriculum-evidence.md) fail at least one eligibility condition. Preserve the [prevalent rule comparison](../experiments/specifications/c2-evidence-screen.md) and extend the search to related cross-domain releases without exposing new target scores.

### Decision · Test whether the source ranking changes before fitting (DECISIONS.md)

Focus scientific work on [C1](../experiments/source-choice/results.md). A remains the conditional commercial priority. The largest training gain fails as a guarantee. Highest starting success and fixed Sokoban pick exactly the same rows, so the two explanations are indistinguishable. Require fresh checkpoints with changed initial ordering, matched costs and independent target outcomes to test portability. Preserve known cases as descriptive only. Online gradient selection uses information unavailable before training.

### Decision · Accept Groq for bounded diagnostics (DECISIONS.md)

The [live batch](../STATUS.md) verified the normal user shell and exact reported Groq route. Keep max_tokens 512 and temperature 0 for these diagnostics. The OVH error is unresolved. Preserve its separate history. Do not enable general inference, score unqualified calls or infer free billing from usage. Stop on changed routing or cost uncertainty. Keep deterministic work local. No time saving has been measured for these fixtures.

[RISED](../research/curriculum-evidence.md) strengthens the case for timing the strongest simple sampler. Only independent matched-cost transfer evidence could reopen C. No change to the roadmap order.

### Decision · Keep worker policy local (DECISIONS.md)

Install only instructions and dispatch globally. Each trusted checkout owns authorization, provider, credentials, validation and audit. The [worker](../inference/worker.py) allows one synthetic batch type. Expand only with a separate approved input boundary and deterministic tests. Retain the deterministic baseline. [New evidence](../market/customer-evidence.md) leaves the commercial decision unchanged.

---

# 27 December 2026 — When does a scoring change alter the winner?

## Finding
The retail audit kept the same winner across five complete submissions. A banking scoring revision changed the winner in a three-model group.

## Evidence and limits
Several banking changes shipped together, so a logging fix alone might explain the change. The web audit also found limits to using one review order for different goals.

## Next question
Look for repeat cases where a second check after ordinary review changes a paid acceptance decision. Staff effort alone does not establish demand.

Source in project folder — reports/decision-memo.md

## Daily record

### Activity · Two-session research handoff complete (STATUS.md)

**Start at [the founder decision](../reports/decision-memo.md) and [the first open question](../TODO.md).** No startup commitment. A is a manual check of a task delivery after existing review. B is conditional on expensive retries and access to independent future episodes. C needs stronger evidence than simulated score gains. [Current specifications](../experiments/specifications/next-comparisons.md) and [discovery questions](../discovery/field-guide.md). No buyer interview, authorization to contact, repeat post-review loss, invoice or standalone demand has been established.

**Work split and review.** The [shared brief](../COORDINATION.md) was acknowledged and the second Codex session marked its [commercial comparison](../market/three-direction-screen.md) complete at 21:44 IST. It found a supplier-reported sourcing and inspection bundle. It owns that file and separate inference work. The lead handled [first-party incidents](../market/customer-evidence.md), [papers 41–58](../research/paper-registry.md), local analyses, specs and shared notes. Research helpers for repair, curriculum and market provided early leads before usage limits. The repair helper drafted the [repair evidence](../research/repair-evidence.md). The lead checked the key comparisons and finished the [reward](../research/reward-gaps.md) and [curriculum](../research/curriculum-evidence.md) reviews. Fresh Q1 owner, proposals and checklist authors each supplied a distinct data-only input. The independent critic proposed controls for question cost, menu limits and equal retry budgets. These were checked locally. No external worker services or employer material.

**Verification.** From the YC root run the following offline checks. Use the [register](../experiments/README.md) for cold-cache instructions. No record or freeze flags. All nine completed successfully, including 18 synthetic tests. The four deterministic table or enumeration scripts reproduced identical output twice.

```powershell
python -B frontier-ai-research/experiments/reward-transfer/run.py
python -B frontier-ai-research/experiments/reward-transfer/crosscheck.py
python -B frontier-ai-research/experiments/clarification/run.py
python -B frontier-ai-research/experiments/clarification/limits.py
python -B frontier-ai-research/experiments/clarification/menu.py
python -B frontier-ai-research/experiments/repair-order/run.py
python -B frontier-ai-research/experiments/repair-order/crosscheck.py
python -B frontier-ai-research/research/check_comparisons.py
python -B frontier-ai-research/research/source_check.py
```

- [R1](../experiments/reward-transfer/runs/2026-12-27-r1/results.md) used 76,032 public records including checkpoint selection. Independent SQL matched 13 choices and eight suite contrasts. [Setup correction](../experiments/reward-transfer/setup.md) preceded scoring. No new training.
- [Q1](../experiments/clarification/runs/2026-12-27-q1/results.md) matched 4,784 ledger entries, including constructed sensitivity panels. Neither rule advanced. All 16 synthetic owners are now exposed. No human labels. [Menu test](../experiments/clarification/menu-results.md) reused cases, with all newly askable pairs excluded from evaluation. [Proof](../experiments/clarification/limits-results.md) concerns the restricted grammar only.
- [B1](../experiments/repair-order/runs/2026-12-27-b1/results.md) independently matched 476 decision records for four policies at both budgets. One published top-k cell conflicts with the detailed metrics and rows. The SQL cross-check also verified the critic's equal-execution comparison. No fresh-episode transfer.
- [Two transfer comparisons](../research/curriculum-evidence.md) are arithmetic on rounded published cells. Retain the unchanged checkpoint. No new study holdouts, models or customer data. Pinned retrieval used read-only public sources and local caches. No private configuration accessed, provider requests, paid services, publishing, proposals sent or customer contact by the research lead. The optional gateway history below belongs to an independent activity.

### Activity · User-shell live discovery passed; OVH completion unavailable (STATUS.md)

User supplied normal Windows PowerShell output for the three previously requested diagnostics. Health HTTP 200 at 289.052 ms and discovery HTTP 200 at 145.663 ms; both application/json, 906 rows, 903 selectable IDs, three unsupported IDs, three legacy ID rejections, no validation error. This confirms the original all-or-nothing parser would have rejected this live catalog. The exact OVH pin was listed. The synthetic smoke discovered successfully in 80.299 ms, then one completion attempt returned HTTP 502 `upstream_unavailable` in 902.718 ms; fallback was disallowed locally, gateway reported one fallback attempt and a trail, route/response model/usage/reward null. No observed successful substitution; the gateway's internal behavior/cause of the 502 is unknown. Do not score or retry under another model identity. This is user-reported live evidence, not a successful call from the restricted execution session. No code/config changes; no new tests rerun because only evidence/handoff changed. See [validation boundary](../inference/README.md) and [next action](../TODO.md). The suggested separate synthetic comparison pin is `groq:openai/gpt-oss-120b`, only if user confirms a free configured route; it is advertised but unverified. No research study reopened.

### Activity · Gateway retry after desktop inspection (STATUS.md)

The prior desktop inspection confirmed the existing FreeLLMAPI v0.16.87 container running with port mapping 3001:3001. The dashboard opened in Brave, but Computer Use stopped because it could not verify the browser URL was allowed. No container restart or settings change occurred. A fresh execution-session retry from the project root with process-only `$env:LLM_TIMEOUT_SECONDS='5'; $env:LLM_MAX_RETRIES='0'` ran `python -B -m inference health --env-file`, `python -B -m inference models --env-file`, and `python -B -m inference smoke --env-file --confirm-synthetic`. Each exited 1 with a catalog timeout (5.009, 5.014 and 5.018 seconds respectively), no HTTP status/content type, and no completion attempt; OVH pin and fallback false preserved. The actual gateway accessibility from a normal user shell remains unverified. `python -B -m unittest inference.test_provider -q` passed 19 tests. No code changes or research activity; no inference prompt sent, spend, or secret disclosure. The next action remains the [blocked validation](../TODO.md) in an authorized environment with loopback access; do not relax the adapter or sandbox to manufacture a pass.

### Activity · Discovery parser correction and blocked live validation (STATUS.md)

Changed [provider](../inference/provider.py), [regression tests](../inference/test_provider.py) and [integration notes](../inference/README.md) for adapter revision 2. The old `any(not _safe_id(...))` validator rejected an entire otherwise valid catalog if any ID failed its narrow ASCII grammar. The synthetic mixed-catalog regression demonstrates the defect (seven rows, three old-regex rejections, two unsupported IDs excluded, four unique selectable IDs). Optional metadata is ignored; malformed rows, incompatible envelopes and credential-containing IDs still fail closed. Exact advertised pin and routing/fallback checks remain unchanged. Discovery emits sanitized URL, response media type, shape, counts and validation reason, not raw response metadata. The actual live offending ID is unknown.

**Live attempts.** Existing `.env` was enabled with a nonempty key, `ovh:gpt-oss-120b`, fallback false, `http://127.0.0.1:3001/v1`. Pre-fix short health and direct Python catalog request timed out; direct PowerShell `Invoke-WebRequest` to both `/v1/models?available=true` and `/v1/models?provider_qualified=true&execution_status=ready&supports_tools=true` returned `TaskCanceledException` (five-second limit). No visible port-3001 listener; Docker inspection denied access. These observations do not establish whether gateway is stopped or inaccessible from this session. No live HTTP 200 body, content type or offending row could be inspected. Post-fix commands from project root with process-only `$env:LLM_TIMEOUT_SECONDS='3'; $env:LLM_MAX_RETRIES='0'`: `python -B -m inference health --env-file`, `python -B -m inference models --env-file`, `python -B -m inference smoke --env-file --confirm-synthetic`. All exited 1, catalog timeout approximately 3.01 seconds each; HTTP status/media type null. Smoke pinned OVH with fallback false, zero completion attempts, reward/usage/route null. Earlier five-second post-fix attempts also timed out. No completion, prompt transmission, holdout, spending or `.env` edits.

**Checks and next action.** All 145 local link paths across six edited Markdown files resolved. `python -B -m unittest inference.test_provider -v` passed all 19 tests; `python -B experiments/study1/test_smoke.py -v` passed 13. Other frozen research scripts not rerun because they do not import this adapter. [TODO](../TODO.md) records the blocked gateway reachability check; verify the live legacy rejection count and exact pinned smoke when available. The original user-reported HTTP 200 `invalid_response` is consistent with the demonstrated bug, not a confirmed live root cause. No change to research gates.

### Activity · Optional FreeLLMAPI integration (STATUS.md)

Added [adapter](../inference/provider.py), [trial ledger helper](../inference/experiment.py), [diagnostic CLI](../inference/__main__.py), [mock tests](../inference/test_provider.py), [configuration example](../.env.example), ignore rules and [integration/portable backend instructions](../inference/README.md). Updated root instructions, handoff, queue, decisions, README, experiment/specification indexes, run-record specification, architecture and source index. Existing offline research code, manifests and results unchanged. No adjacent projects or global configuration touched; no actual key or `.env` created.

**Checks.** Verified 227 local link paths across 12 changed Markdown files; all targets exist (paths only). From the project root, `python -B -m unittest inference.test_provider -v` passed all 16 mocked tests on CPython 3.13.5. `python -B -m inference health` and `python -B -m inference smoke --confirm-synthetic` with inference disabled returned the expected disabled status and no model calls. `python -B experiments/study1/test_smoke.py -v` passed 13 tests; `python -B experiments/study1/run.py` matched 72 D1 rows, `python -B experiments/study1/probe.py` matched 42 D2 rows, and `python -B experiments/study1/d3/run.py` passed seven tests and matched 330 attempts plus 300 choices and 300 decisions. `python -B experiments/controls.py`, `python -B experiments/transfer.py` and `python -B experiments/pilot/evaluate.py` exited successfully; the latter reports no exhaustive disagreements. No changes to archive analysis; skipped A1-A4 and network archive reruns because they do not depend on inference.

**Validation limits.** Live gateway installation, model availability, routing enforcement, upstream behavior and provider retention remain unverified. Strict trials reject unsupported qualified IDs, mismatched/missing route identity and reported fallback. Retries are bounded, disabled for controlled completions; timeouts are socket-level. Origin is caller attestation, not automated sensitive-data detection. No model invocation, private transmission, spending, new holdouts, or new research findings. No Git metadata present, so ignore rules were inspected but cannot be verified with `git check-ignore`. Follow the optional live validation action in [TODO](../TODO.md); the first research task remains unchanged.

### Activity · Resume after A4 (STATUS.md)

Checked 423 local file references across 69 Markdown documents. All targets exist. This check covers paths only.

Reconciled the prior agents' A1 and A2 records, goal-format check and A3 design with the shared trackers. Completed A3 tests, runner, ledger and findings. The independent queue reviewer checked the fixed-quota derivation on a self-contained problem and suggested weighted-sum checks. A4 added an exploratory split, joint distribution and five omissions. [Register](../experiments/README.md) and [results](../experiments/web-audit/runs/2026-12-27-web-a4/results.md). The gain is sensitive to the menu mix. No follow-up optimization on these labels.

**Reproduction.** From YC, run the [five exact commands](../experiments/web-audit/AGENTS.md) in order. All exited successfully in fresh offline processes. A1, A2 and A3 ran 5, 10 and 5 synthetic tests respectively. The formatting diagnostic matched. A4 checked a tiny enumeration, probability mass and two independent calculations of the means. All comparison ledgers matched. Local CPU, zero service spend. Existing caches kept private. No new holdout, model calls, third-party code execution, external contact or customer data.

**Evidence and handoff.** Added [mobile judge research](../research/paper-registry.md), [release and archive evidence](../market/customer-evidence.md), [entry conditions](../experiments/specifications/archive-screen.md) and updated the decision, source and experiment indexes. The release search found missing test coverage without a demonstrated regrading effect. Mobile verdict availability, independent adjudication, time per review and commercial demand remain unresolved. H2 and D4 implementation stay paused. See [next action](../TODO.md).

### Activity · Evaluator archive review (STATUS.md)

Verified local link targets across 59 Markdown files and checked the leader against every other submission's upper bound for both metrics and all three retail scoring variants.

The [source review](../market/customer-evidence.md) checked Browser Use and τ² reports against pinned source and fixes. The [retail audit](../experiments/handoff-audit/results.md) reproduced 29 missing handoffs, including 21 transfer markers, across 3,648 slots. Three incomplete submissions contained 75 infrastructure errors. The [protocol](../experiments/handoff-audit/protocol.md) records two validation stops, the null-reward amendment and a published rerun mismatch. Two clean completed runs matched all archive hashes and counts. Five complete submissions had unchanged leaders. A separate [banking regrade](../experiments/handoff-audit/banking.md) changed the pass¹ leader among three terminal submissions. Both metadata comparisons matched twice. Three synthetic tests passed.

From the YC root run `python -B frontier-ai-research/experiments/handoff-audit/test_audit.py -v`, `python -B frontier-ai-research/experiments/handoff-audit/audit.py`, `python -B frontier-ai-research/experiments/handoff-audit/check_update.py` and `python -B frontier-ai-research/experiments/handoff-audit/check_regrade.py`. The last three require public internet access. No third-party code executed, raw conversations saved, banking trials rescored, models trained, holdouts used, external workers, spending or contacts. Next consult [TODO](../TODO.md).

### Activity · Public workflow and substitute review (STATUS.md)

Local link check passed across 56 Markdown files, including the new P1 section anchor. External sources were reviewed selectively. The browser comparison relies on the contributor's posted table because the separate raw summary could not be retrieved.

Reviewed Stripe, Shopify, Google Calendar, EC2, Salesforce and browser agents in the [decision memo](../reports/decision-memo.md). Compared [six existing approaches](../market/competitor-analysis.md#p1-alternatives) and recorded [public reports](../market/customer-evidence.md) alongside [discovery questions](../discovery/field-guide.md). D4 remains [unrun](../experiments/specifications/provisioning-screen.md). Follow the [queue](../TODO.md) for the evaluator review. No affected executable code, so no experiment reruns. No holdout exposure, provider trials, outreach, spending or external workers. Public reports and preprint claims were not independently replicated. No observed customer release reversal or willingness to pay.

### Activity · Equipment controls reproduced (STATUS.md)

Cross-checking the measurement ledger corrected the draft success total to 25/40. Independent arithmetic matched both regret measures for all 300 decisions. All local Markdown targets resolved across 55 files.

The earlier queue lagged the existing D3 design, selector, harness, SQLite reference and scorer. Reviewed and preserved those files. Added [contract tests](../experiments/study1/d3/test_d3.py), [runner](../experiments/study1/d3/run.py) and [D3 record](../experiments/study1/runs/2026-12-26-s1-d3/results.md). From the YC root run `python -B frontier-ai-research/experiments/study1/d3/run.py` with CPython 3.13.5. Seven checks passed and a clean process reproduced 330 attempts and both sets of 300 decisions excluding timing.

The two-call statement rule chose the safe maximum in 10/10 settings, with two autonomous resolutions. Direct retry-first at four calls had 0.006 mean regret and four autonomous resolutions. Adaptive work paused per [decision](../DECISIONS.md). Next review settlement access per [TODO](../TODO.md). Prior author separation unverified. No sealed cases created or consumed, no external workers, field validation or spending. D1 and D2 unchanged and outside this rerun.

### Decision · Spend the next hour on acceptance evidence (DECISIONS.md)

The [commercial review](../market/three-direction-screen.md) shows a plausible lab buyer and a competing bundle. [First-party reports](../market/customer-evidence.md) establish staff and training costs. We lack proof that a separate checker changes paid units or repeat work after normal QA. Choose A for discovery, B as a research alternative and C for longer-term investigation. Keep the original weights. This is an evidence gate. Reverse the decision for a documented, recurring expensive one-shot repair or an accessible independent training comparison with lower costs. See [the decision memo](../reports/decision-memo.md).

- **A.** Preserve both sides of the evidence. [R1](../experiments/reward-transfer/runs/2026-12-27-r1/results.md) cannot attribute broad cleaning gains to extra tests. [Q1](../experiments/clarification/runs/2026-12-27-q1/results.md) and [the menu sensitivity](../experiments/clarification/menu-results.md) fail to justify optimizing a question selector in isolation. Stop new toy variants. Require independently resolved decisions and net savings with no increase in false passes.
- **B.** A public archived repair menu was available. Use it before building a scripted simulator. [B1](../experiments/repair-order/runs/2026-12-27-b1/results.md) falsifies ten points of two-try headroom in that menu. Preserve the one-try benefit, equal-execution check and uncertain ranking cost. Require fresh episodes before claiming recurring fixes.
- **C.** [The checkpoint comparison](../research/curriculum-evidence.md) changes the baseline. Include no further training, direct target training and forgotten skills. Do not buy compute to test a proxy without an independent target.
- The older H2 archive and H9 deployment studies stay paused. [Study designs](../experiments/specifications/next-comparisons.md) describe what would reopen each direction. The [division of work](../COORDINATION.md) kept shared trackers and technical records with the lead. No gateway changes made by the lead.

### Decision · Separate live catalog success from upstream completion failure (DECISIONS.md)

The user's live catalog metrics confirm three legacy ID rejections in a valid list. Adapter revision 2 resolved that discovery blocker. The pinned OVH synthetic completion returned HTTP 502; retain the failed row and require successful exact route and no fallback before scoring. A separate explicit approved free-tier pin can test whether this is provider-specific, but may not be used as an implicit substitute. See [live validation](../inference/README.md). Reconsider once a verified completion or provider diagnosis exists.

### Decision · Separate catalog wire validation from selectable ID validation (DECISIONS.md)

The original all-or-nothing ID filter could reject an otherwise valid heterogeneous list. [Adapter revision 2](../inference/README.md) accepts optional metadata and leading `@` IDs, counts and excludes other structurally valid but unsupported IDs, and rejects malformed rows or credential-bearing IDs as a whole. Keep strict exact qualified pinning and route verification unchanged. Reconsider additional ID syntax only on sanitized observed catalog evidence. The original reported HTTP 200 failure is not locally reproduced on the live gateway because current requests time out; do not claim the actual offending row is identified.

### Decision · Optional inference without changing research controls (DECISIONS.md)

Add the [standard-library FreeLLMAPI adapter](../inference/README.md) as a separate opt-in capability, not a replacement for deterministic policies, environment providers or the proposed local proposer. Default disabled and strict provider-qualified selection; require advertised ID and matching route, reject fallback and score only verified results. Keep gateway configuration and credentials project-local. Reconsider aliases, additional transports or a shared service only after a new approved study demonstrates need and verifies installed gateway behavior. No live validation, no new holdouts, no change to the research gates or frozen studies.

### Decision · Stop fitting review queues to the web archive (DECISIONS.md)

[The external check](../market/customer-evidence.md) produced two fragile leader changes. [A3](../experiments/web-audit/runs/2026-12-27-web-a3/results.md) rules out a common priority order for the two discovery targets on these records. [A4](../experiments/web-audit/runs/2026-12-27-web-a4/results.md) gives an exploratory exception with split quotas, sensitive to budget and benchmark mix. Preserve both results. Do not generalize to fresh workloads. Keep N4 as a control and H2 as a question. Reopen on a documented consequential decision with paired grades, independent review and a cheap baseline, following the [screen](../experiments/specifications/archive-screen.md). H9 and D4 remain paused.

### Decision · Banking evidence qualifies the retail conclusion (DECISIONS.md)

The [banking comparison](../experiments/handoff-audit/banking.md) verified a published pass¹ leader change in a three-model group. H2 now has direct public evidence of a scoring revision affecting selection. The bundled changes limit attribution. A static logging correction could explain the gain. Require evidence that the simple control fails before allocating a new study. The [retail result](../experiments/handoff-audit/results.md) concerns different traces and remains unchanged.

### Decision · Separate a new run from a new grader (DECISIONS.md)

The [archive sensitivity](../experiments/handoff-audit/results.md) left the winner unchanged among five complete submissions. A separate rerun changed two pairwise orders. Treat a missing handoff following forced termination as unresolved unless an independent check establishes responsibility. Do not count infrastructure errors as agent errors. Hold the H2 study pending a verified same-trace reversal beyond deterministic controls. Reopen on independent labels and reproducible scores. Keep the inspected tasks out of blind work.

### Decision · Separate provider ambiguity from release errors (DECISIONS.md)

The [six-workflow review](../reports/decision-memo.md) established real uncertainty about write outcomes but no observed release ranking reversal. [D4](../experiments/specifications/provisioning-screen.md) stays unrun pending a deadline-constrained workload that needs zonal failover, lacks a sufficient managed alternative and offers a useful additional observation. Prioritize checking [grader reports](../market/customer-evidence.md) against their fixes. Reconsider H9 on specific workload evidence. No product or outreach decision.

### Decision · Pause adaptive selection (DECISIONS.md)

In [D3](../experiments/study1/runs/2026-12-26-s1-d3/results.md) a cheap settlement statement exhausted the available primary gain. Direct testing matched at twelve calls and resolved more cases autonomously at four. The tick-5 lookup alone was unsafe. Stop optimizing on these fixtures. Reconsider only with evidence of a material constraint on settlement or direct testing and fresh cases where simple controls leave room. Any change to the value of human time needs a prospective justification. The full study remains unrun.

---

# 26 December 2026 — What can a simple baseline tell us?

## Finding
The first sessions assembled 30 papers and checked small synthetic experiments. Repeating the earlier scripts reproduced the key counts and choices.

## Evidence and limits
These checks establish that the calculations can be repeated. The same examples were available during development, so success on them cannot establish performance on new work.

## Next question
Compare simple methods under the same budget before trying adaptive selection. Keep fresh examples separate for confirmation.

Source in project folder — RESEARCH_PLAN.md

## Daily record

### Activity · First session (STATUS.md)

First execution cycle completed on the date above. The month-long programme has not elapsed. Public research and synthetic controls only. No spending, outreach, publication, deployment, new accounts or edits to adjacent projects. No market validation.

| Workstream | Evidence state |
|---|---|
| Research and frameworks | 30 curated papers with publication caveats, requested benchmarks and training stack mapped. No independent replication of published studies. |
| Market | Supplier comparisons, direct audit alternatives, public incidents and 18 possible discovery organizations. Ownership and prices marked unknown where unverified. |
| Selection | Ten proposed hypotheses and eleven additional opportunities scored under the requested weights and six alternatives. H9 leads the research queue. No business approved. |
| Local measurement | Three synthetic controls, a tabular bandit and one blind checker exercise executed twice. Deterministic results matched apart from timing. No LLM policy training, external reference or deployed agent tests. |
| Review | Independent reviewer recorded a ranking before reading local controls. Lead verified its simpler repair rule and checked key competitor and research claims. |
| Next | Follow [TODO](../TODO.md) from step 1. The full studies remain unrun. External validation remains pending explicit authorization. |

**First-cycle contributors.** Learning researcher mapped RL and improvement layers, highlighting false rejections and matched repair controls. Environment researcher verified benchmark status and the gap between API conformance and downstream effects. Market researcher identified overlapping products, acquisitions and retirements. Independent skeptic favored testing duplicate writes and discovered a no-replay substitute. Separate fixture and grader authors worked in independent contexts on the same invented requirements. The lead coordinated, reviewed, ran experiments, added transfer studies and integrated the decision. Six research agents, no external Codex Workers or paid providers.

### Activity · Second session (STATUS.md)

Local link audit found no missing Markdown targets. The [plan](../RESEARCH_PLAN.md) now puts matched simple baselines before adaptive optimization.

Inspected and reran all three [previous scripts](../HANDOFF.md). Key control counts, all four bandit choices and exhaustive pilot agreement matched the earlier reports on CPython 3.13.5. The review focused on the experimental claims, without rechecking the entire literature or market inventory.

Three fresh local agent contexts wrote the SQLite reference, pure replica and independent evaluator separately. The coordinator implemented the adapter, scripts, tests, records and post hoc comparison and reviewed all code before running. Roles and assigned assumptions are in the [development protocol](../experiments/study1/protocol.md). No external worker, customer data or paid model. No sealed material created or used.

From the YC root run `python -B frontier-ai-research/experiments/study1/run.py` and `python -B frontier-ai-research/experiments/study1/probe.py`. All 13 smoke checks passed, including fault and budget handling. [D1](../experiments/study1/runs/2026-12-26-s1-d1/results.md) matched across 72 rows. [D2](../experiments/study1/runs/2026-12-26-s1-d2/results.md) matched across 42 rows, with an unsafe choice when visibility outlasted the probe. These are repeated deterministic observations from one disclosed family. No blind calibration, simultaneous in-flight writes, field evidence, human time measurement or ML training. Next address the scoring and observation boundaries in [TODO](../TODO.md).

### Decision · Development controls before calibration (DECISIONS.md)

The [D1 expiry case](../experiments/study1/runs/2026-12-26-s1-d1/results.md) makes an immediate read an inadequate sole baseline. Keep delayed reads, scoped key expiry and a no-call conservative selector. The [D2 fixed check](../experiments/study1/runs/2026-12-26-s1-d2/results.md) left no room for improvement on the five original SQLite settings under the settled-state metric. It failed on longer visibility lag. Do not tune a selector on these cases. Reopen adaptive work only if fresh workflows leave measurable headroom against the simple controls. Keep the original endpoint, report human escalations and autonomous resolution separately, and explicitly define any alternative objective before evaluation. The fourth D1 script is exposed and cannot be the unseen planner. The initial implementations were independently coded to assigned behaviors, so their disagreement was designed. No external validity or business conclusion.

### Decision · Scope (DECISIONS.md)

Investigate environment generation, outcome verification and causal intervention as separable claims. Begin with a zero-cost offline control. Keep upstream research, measured results and future experiments distinct. Revisit only on external evidence or an independently tested result.

### Decision · First review (DECISIONS.md)

1. Favor H9, decision-specific transfer under a reference budget. H1 supplies candidate worlds and H2 tests outcomes. H3 is a separate question about evidence for a causal claim.
2. Reject a standalone generator or generic audit as an immediate startup. Direct substitutes and the [blind pilot](../experiments/pilot/findings.md) make a clear instruction-to-code demonstration insufficient.
3. Keep matched random position and a zero-branch visible-error rule. The latter independently reproduced all paired repairs in the [review](../reports/independent-review.md). Require hidden state and fresh-episode benefit in a follow-up.
4. Adopt the reviewer’s uncertain-write case as the first experiment. Its recommendation against physical transfer is compatible with restricting H9 to software. Real-world transfer remains unverified.
5. A correctly scoped idempotency key, direct staging and fixed task coverage can each invalidate the commercial thesis. Include them before trying model-driven query selection. No RL training budget until simpler methods lose.
6. Do not launch or treat the ranked shortlist as evidence of demand. Reconsider only after the [technical and commercial gates](../reports/decision-memo.md). The earlier prototype is outside this project.

### Decision · Agent continuity and prospective specs (DECISIONS.md)

Use [HANDOFF.md](../HANDOFF.md) for orientation, [TODO.md](../TODO.md) for the live queue and the [specification index](../experiments/specifications/README.md) for study work. Keep the existing protocols authoritative for research criteria. The public interface omits hidden behavior by design. Two valid implementations must be able to disagree about a timeout. Revise the contract before sealing if it accidentally exposes the distinction.

Removed the obsolete six-method estimate from the unrun attribution protocol. The earlier reviewer amendment already specified seven methods. The corrected text now accounts for both repair widths. No completed experiment or finding changed.
