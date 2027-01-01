# Which version scored the retail runs?

31 December 2026 IST · Retrospective metadata check within the [retail intake](retail-intake.md). No new agent runs or consent judgments.

I wanted to know which scorer judged the retail conversations. In all five submissions I checked, the methodology version changed from 0.2.1-dev to 1.0.1 between the second and third snapshots. The appended notes describe a banking regrade.

I compared the same submission paths at four revisions. Each retail filename and published retail result object stayed unchanged across those snapshots. Identical summaries could still hide changed trials or a regrade with the same scores.

I found different defaults in the same source snapshot. The run.py wrappers default to ALL. The batch run_tasks function defaults to ALL_WITH_NL_ASSERTIONS. That difference alone tells me neither which path ran nor whether scores would differ. I’ll keep consent grading on hold until run-specific evidence identifies the historical settings.

Compare the [command entry](https://github.com/sierra-research/tau2-bench/blob/17e07b1da2bbc0cadfddeea36412686e0604127b/src/tau2/cli.py#L673), [batch call](https://github.com/sierra-research/tau2-bench/blob/17e07b1da2bbc0cadfddeea36412686e0604127b/src/tau2/runner/batch.py#L883) and [batch default](https://github.com/sierra-research/tau2-bench/blob/17e07b1da2bbc0cadfddeea36412686e0604127b/src/tau2/runner/batch.py#L460). The [evaluator](https://github.com/sierra-research/tau2-bench/blob/17e07b1da2bbc0cadfddeea36412686e0604127b/src/tau2/evaluator/evaluator.py#L186) handles both modes in a shared branch.

## Reproduce

Run `python -B research/retail_versions.py` on the [metadata extract](retail-versions.json) and [fixed cohort](retail_scores.csv). Each record gives the repository path. Compare the parsed values of `methodology.tau2_bench_version`, the banking suffix in `methodology.notes`, `trajectory_files.retail` and `results.retail` at the following revisions.

- [Submission addition](https://github.com/sierra-research/tau2-bench/tree/17e07b1da2bbc0cadfddeea36412686e0604127b/web/leaderboard/public/submissions)
- [Pre-change snapshot](https://github.com/sierra-research/tau2-bench/tree/a1e85084a3960281cb06997594133e8f39ea42a7/web/leaderboard/public/submissions)
- [Banking grading update](https://github.com/sierra-research/tau2-bench/tree/fc0055dc4e0a316c3f83133267fbd6faaa770992/web/leaderboard/public/submissions)
- [Pinned leaderboard](https://github.com/sierra-research/tau2-bench/tree/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions)

Inspect the [runner defaults](https://github.com/sierra-research/tau2-bench/blob/17e07b1da2bbc0cadfddeea36412686e0604127b/src/tau2/run.py#L84) and [evaluation argument](https://github.com/sierra-research/tau2-bench/blob/17e07b1da2bbc0cadfddeea36412686e0604127b/src/tau2/run.py#L177). The check compares parsed fields at selected revisions only. It cannot verify historical file bytes or infer the scorer from an outcome.
