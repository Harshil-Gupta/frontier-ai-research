# Terminal-Bench evaluation checks

## What does the cost field measure?

30 December 2026 IST. I selected seven Terminal-Bench 4.1 submissions with public explanations of inference cost, including two from the earlier four-file check. This selection favors corrections and detailed reporting. It cannot establish how common missing costs are.

[All seven summaries](https://github.com/harbor-framework/terminal-bench/tree/567c989ec147751f955f5e29f6c2d57a51f636f2/leaderboard/submissions) contain 330 unique trial IDs each and an aggregate cost. None of these ID lists includes per-trial prices. The coverage statements below come from contributors. I checked the arithmetic and saved summaries. I could not independently verify request logs or invoices.

| Submission and source | Saved USD | What the contributor counted |
|---|---:|---|
| [Inkling](https://github.com/harbor-framework/terminal-bench/pull/2796#issuecomment-6840095733) | 1,011.52 | Recorded API response costs for 325 rollouts. Five failed before inference. |
| [Hy4 Preview](https://github.com/harbor-framework/terminal-bench/pull/2841#issuecomment-6904730336) | 658.09 | Estimate for 329 attempts. One timeout with unknown usage. The [original 4.0 run](https://github.com/harbor-framework/terminal-bench/pull/2837#issuecomment-6887297991) supplied the same inference attempts, so count it once. |
| [Qwen4 Max](https://github.com/harbor-framework/terminal-bench/pull/2934#issuecomment-7329866950) | 1,286.52 | List prices applied to gateway usage including 672 calls missing from two rollout summaries. |
| [GLM 5.4](https://github.com/harbor-framework/terminal-bench/pull/2942#issuecomment-7393624026) | 1,517.82 | Published token rates applied to aggregate usage. Actual routing charges unknown. |
| [Amazon Ergo](https://github.com/harbor-framework/terminal-bench/pull/2945#issuecomment-7423683225) | 1,708.88 | List-price estimate from 77,606 responses. Cache writes were not separately identified. |
| [Muse Ember](https://github.com/harbor-framework/terminal-bench/pull/2977#issuecomment-7566890777) | 33.55 | List-price estimate. Ten trials failed before inference. Contributor reports a promotional charge of $0. |
| [Gemini Helium](https://github.com/harbor-framework/terminal-bench/pull/3077#issuecomment-7877544715) | 742.02 | Original 257 priced trials plus estimates for 73 missing costs. |

The [offline check](terminal_cost_provenance.py) reproduced five of five available token breakdowns to the cent using the stated rates and rounding once. Inkling and Gemini allowed only a total comparison here. No full per-trial cost ledger was verified. Run `python -B research/terminal_cost_provenance.py ../terminal-bench/leaderboard/submissions` with the linked revision. The script uses the contributor rates as historical inputs, without assuming current prices.

**Decision.** Do not rank these agents by cost. A documented failure before inference, a promotional waiver and an unpriced timeout have different meanings. Separate usage at common rates from actual charges. Require each trial's usage source, cost basis, price date and missingness reason before comparing like-for-like costs. Preserve unknowns through aggregation.

## Trial copies and cost coverage

30 December 2026 IST. **Keep the two-read result synthetic.** The [submission guide](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/SUBMIT.md#L169-L206) describes a snapshot owned by the leaderboard. [Promotion](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/ci/clone_trials.py#L63-L94) replaces the source jobs with copies. The [apply step](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/ci/apply.py#L113-L118) checks IDs and preserves resource fields. [PR 2975](https://github.com/harbor-framework/terminal-bench/pull/2975#issuecomment-7565397295) shows a 9 December recheck before promotion. No trace here shows a changed set between two reads of a promoted job. A documented copy is not proof of transactional consistency.

**A separate observed correction.** On 20 December [commit f6476be](https://github.com/harbor-framework/terminal-bench/commit/f6476be0c030a7611a381da9224c2ded87cb8a1b) changed only three cost fields for Gemini Helium with Antigravity CLI. The [submission](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/submissions/2026-12-19-4-1-0-gemini-gemini-helium-xhigh-antigravity-cli.json) retained 200 successes in 330 trials (60.61%). Estimated cost increased from $600.34 to $742.02, up $141.68 or 23.60% relative to the original. Cost per successful trial rose from $3.0017 to $3.7101.

The [contributor](https://github.com/harbor-framework/terminal-bench/pull/3077#issuecomment-7877544715) reports 73 missing costs (22.12%), including 72 estimated from tokens and one from gateway telemetry. The last estimate reproduces as $6.114819675 using the stated prices and counts. Rounded components sum to $742.01. The author reports rounding once. Individual records, unrounded total and billing were not independently verified. The [automated check](https://github.com/harbor-framework/terminal-bench/pull/3077#issuecomment-7877552912) displayed $600.34 against the corrected commit. [PR 3075](https://github.com/harbor-framework/terminal-bench/pull/3075) distinguishes full refresh from applying judgments. No evidence the correction was lost at merge.

**Control.** In a convenience sample of four [4.1 submissions at 567c989](https://github.com/harbor-framework/terminal-bench/tree/567c989/leaderboard/submissions), PRs 2977, 3077, 3089 and 3093 each had 330 unique IDs matching the recorded count. Successes of 156, 200, 232 and 229 respectively reproduce the reported percentages to two decimals. These checks cannot establish historical trial identity, reward correctness or the frequency of missing costs. No inference about the separate 2.0 archive.

Run [the offline audit](terminal_cost_check.py) with `python -B research/terminal_cost_check.py ../terminal-bench/leaderboard/submissions` using that upstream revision. It reads four JSON files. The historical total, missing count and single-trial pricing inputs are transcribed from the linked sources. Report priced, estimated and unknown trial counts separately before comparing cost efficiency. A lower bound from incomplete pricing cannot establish the cheaper agent.

29 December 2026. Independent contribution preparation. The existing research pause remains in place.

## Can saved trial IDs reproduce the score?

30 December 2026 IST. Separate synthetic check of the [result writer at 567c989](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/core/metrics.py#L193-L234). When the trials field already exists and is non-null, the writer reads trials for metrics and reads again for IDs. The [Hub reader](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/core/hub.py) requests latest attempts per job. I did not establish whether a real promotion permits the set to change between reads.

I ran the upstream scoring module unchanged with a mock replacing Hub access. One invented task had two passes in five attempts on the first read. Replay used the records corresponding to the IDs saved from the second read. All saved scores were 40% with a reported count of five.

| Second read | IDs saved | Replay accuracy | Same ID set as scoring? |
|---|---:|---:|---|
| Same records | 5 | 40% | Yes |
| Reversed order | 5 | 40% | Yes |
| Replace a failure with another failure | 5 | 40% | No |
| Replace a failure with a success | 5 | 60% | No |
| Append a success | 6 | 50% | No |

Matching scores and counts alone cannot certify trial identity. Freezing both reads to the first set preserved agreement. A draft without a trials field read once and saved no IDs. A practical change would derive metrics and IDs from one materialized collection. That would still require consistent pagination and stable reward records for full replay.

Reproduce with the [test](terminal_snapshot.py) from this project root, with a reviewed upstream checkout at 567c989 in the sibling terminal-bench directory. Only leaderboard/src/leaderboard/core/metrics.py is needed in an otherwise empty source tree. Git blob 42e01539e660fe8eea650cb44e029873ef0fe784. Python standard library only.

```powershell
python -B -c "import sys,runpy; sys.path.insert(0,'../terminal-bench/leaderboard/src'); runpy.run_path('research/terminal_snapshot.py',run_name='__main__')"
```

This tests one function with forced input changes. No live jobs, frequency estimate or historical impact. The 2.0 archive is a separate data source. I could not verify its final scored IDs. Do not attribute the Grok count difference to this mechanism. Require a documented change during a real refresh and corresponding saved outputs before claiming operational impact.

## What does the leaderboard error bar measure?

[Issue 3114](https://github.com/harbor-framework/terminal-bench/issues/3114) distinguishes rerunning fixed tasks from sampling different tasks. I checked the [upstream function at 567c989](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/core/metrics.py#L16-L44). Four synthetic fixtures matched its accuracy and standard error. Run the [offline checks](terminal_checks.py) with `python -B research/terminal_checks.py`. For direct comparison in an upstream environment pass each CASES value as dict(enumerate(rows)) to compute_metrics and compare with the first two columns returned by compare.

| Synthetic input | Accuracy | Upstream SE | Fixed tasks, trial weights | Equal-weight task sample SE |
|---|---:|---:|---:|---:|
| Five tasks always pass, five always fail, five attempts each | 50% | 0 | 0 | 16.67 |
| One pass and one fail on separate tasks, one attempt each | 50% | 0 | unavailable | 50 |
| Two passes in five, five in five | 70% | 12.25 | 12.25 | 30 |
| Two passes in five, ten in ten | 80% | 12.25 | 8.16 | omitted |

All SEs are in percentage points, before any 1.96 multiplier. Zero plug-in variance means no observed variation within tasks. A single trial cannot estimate that variance. Task sample SE uses the sample standard deviation of task means divided by the square root of the task count. Interpreting that as generalization requires representative independent tasks. These tiny examples illustrate formulas only.

**Additional check.** With fixed attempt counts and independent trials, each task rate p from k attempts contributes estimated variance p(1-p)/(k-1) multiplied by its squared weight. The reported accuracy weights by k divided by total trials. The code uses equal task weights for variance. In the last row only the first task has observed variation. Its weight falls from 1/2 to 1/3, so the code gives 1.5 times the matched SE. Reversing which task varies can reverse the effect. Equal counts remove the discrepancy.

## Attempt counts in the issue 3114 sample

29 December 2026. The [static validator](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/ci/static_analysis.py) checks exact task membership and at least five trials per task. Five and ten would pass this count check. A singleton would fail. The [Hub filter](https://github.com/harbor-framework/terminal-bench/blob/567c989/leaderboard/src/leaderboard/core/hub.py) selects latest attempts by dataset, agent, version and model. The validator alone cannot tell us the frequency of unequal counts.

I counted paths in [Vijayarao's 27 December archive](https://zenodo.org/records/25681477) (CC BY 4.0), referencing [Terminal-Bench 2.0 revision 572b2614](https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard/tree/572b2614be2c0cb2527e14f5b1e4026f1072e6c1). The author's out.json reports 24 submissions loaded. The analysis selected 20 with five jobs covering the same 89 tasks once each. The leaderboard replay retains errors as failures. A separate analysis in the package drops 71 trials and has a different denominator.

| Attempts per task within a submission | Submission-task pairs | Trial paths |
|---|---:|---:|
| Below five | 0 | 0 |
| Five | 1,780 | 8,900 |
| Above five | 0 | 0 |

Run `python -B research/terminal_checks.py --manifest` online. It checks the path list digest, groups paths by submission and job, strips the final double-underscore suffix from each trial directory and verifies identical task sets without duplicates across all 100 jobs. No downloaded code runs.

**Close the weighting question for these 20 submissions.** Every task has weight 1/89 under both formulas. The choice between rerunning fixed tasks and generalizing to other tasks remains consequential even with equal counts. For agent comparisons preserve task pairing. This audit checks the selected manifest only. It cannot verify individual rewards, the reported pair tests, the four excluded submissions or the live board.

## Full archive count

29 December 2026. One of 75 folders had unequal counts within a submission. This answers a question about stored results. Which trials the leaderboard scored remains unknown.

I enumerated the [entire 2.0 directory at 572b2614](https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard/tree/572b2614be2c0cb2527e14f5b1e4026f1072e6c1/submissions/terminal-bench/2.0) rather than assuming the 24 submissions loaded by the issue analysis exhausted the archive. Its [README](https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard/blob/572b2614be2c0cb2527e14f5b1e4026f1072e6c1/README.md) specifies Apache 2.0, the submission structure and a five-trial minimum. The reason for the difference in coverage is unknown.

| Archived trial results per task | Folders | Task counts across folders | Result files |
|---|---:|---:|---:|
| Five throughout | 70 | 6,230 | 31,150 |
| One throughout | 3 | 267 | 267 |
| Ten throughout | 1 | 89 | 890 |
| Five on 38 tasks and six on 51 | 1 | 89 | 496 |
| Total | 75 | 6,675 | 32,803 |

All folders had 89 distinct task names internally. Five used `install-windows-3-11` in place of `install-windows-3.11`. No equivalence across versions was assumed. The three single-trial folders were Mux with Claude Opus 4.5 and GPT-5.2, and OpenCode with Claude Opus 4.5. JJAgent had ten per task. A single result per task cannot estimate within-task variability. Current rules alone cannot establish historical eligibility.

**Why the uneven case remains unresolved.** [Grok CLI](https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard/tree/572b2614be2c0cb2527e14f5b1e4026f1072e6c1/submissions/terminal-bench/2.0/grok-cli__grok-4.20-0309-reasoning) has 130, 356 and 10 trial directories in job-part1 through job-part3. Their respective result.json summaries report 131, 356 and 10 under stats.n_trials. The sum is 497, one more than the files. Neither total identifies the final scored trials. Stop before estimating a change in uncertainty or rank. Require the evaluator's included trial IDs and retry, error and disqualification rules.

Run `python -B research/terminal_checks.py --tree` online. Allow several minutes for API rate limits. The check follows pagination within each folder, counts job/trial/result.json paths by task name and checks that all 8,900 selected paths appear. It excluded 244 job-level summaries. For the three Grok jobs separately, open each job directory under the link above, count its subdirectories and compare with stats.n_trials in its summary. No trial rewards were replayed.

## What would isolate

[Issue 3120](https://github.com/harbor-framework/terminal-bench/issues/3120) reports different workloads under different policies. That comparison cannot isolate a policy effect. On 29 December the [cad-model manifest](https://github.com/harbor-framework/terminal-bench/blob/main/tasks/cad-model/task.toml) at version 2.0.5 specified 8192 MB and no explicit swap setting. [Harbor v0.31.0 Docker code](https://github.com/harbor-framework/harbor/blob/v0.31.0/src/harbor/environments/docker/docker.py) passes a RAM limit. Compose overrides and host settings still need verification.

The [Docker documentation](https://docs.docker.com/engine/containers/resource_constraints/#--memory-swap-details) describes the combined RAM and swap setting. The [Linux cgroup v2 interface](https://docs.kernel.org/admin-guide/cgroup-v2.html#memory-interface-files) reports swap separately.

Run `python -B research/terminal_checks.py --probe busybox:latest` only with a trusted local BusyBox image on Linux Docker using cgroup v2. The probe resolves one image ID, disables pulls and networking, then reads memory.max and memory.swap.max with the same 64 MiB RAM limit in both containers. The second sets combined memory and swap to 64 MiB. Expect 67108864 bytes of RAM and zero additional swap there. Record the default as observed. A nonzero cap does not guarantee available host swap. No workload or model is run.

Docker API access was denied here. Only parsing and failure cases were tested. Stop if limits are unreadable, both configurations are effectively identical or host swap is unavailable. Before recommending a default, verify the effective limits separately for official agent and verifier containers. A later matched workload would need identical inputs, image, host, concurrency and timeout, alternating order and recording peak swap, memory events, elapsed time and outcome. No claim about scores or the preferred policy follows yet.

On 29 December a later Docker inspection reached the daemon. No local BusyBox image was available. No pull or container run was attempted.

Follow the [contribution guide](https://github.com/harbor-framework/terminal-bench/blob/main/CONTRIBUTING.md). Coordinate with the original reporters, manually verify impact and obtain owner authorization before public participation.
