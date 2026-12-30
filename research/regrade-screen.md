# Can we verify a second regrade on the same attempts?

30 December 2026 IST · Exploratory metadata screen · No new scoring

**No eligible pair identified in the records checked.** The [interactive case](../dashboard/regrade.html) compares the published banking scores at PR 408. The first five eligible follow-up revisions remain a prospective target. No second effect size or confirmation is available here.

## Scope and method

We selected the first five previously unexamined qualifying revisions as the target, ordered by merge time after PR 408. We looked for explicit rescoring of saved attempts under a new grader with at least two comparable submissions. We used the pinned main history because GitHub issue search returned no matches even for the broad merged-PR query. Search failure does not count as evidence.

The [screen log](regrade-history.csv) covers all 110 first-parent commits after [PR 408](https://github.com/sierra-research/tau2-bench/pull/408) through [9daa383](https://github.com/sierra-research/tau2-bench/commit/9daa383b5fe51615248e320759c86a9e100ba5fa). Depth zero is the newest commit. First-parent order identifies changes on main. It need not match PR merge timestamps. We reviewed release notes, commit subjects and metadata patch indicators before inspecting candidate descriptions. We looked for files ending in /submission.json and removed lines containing the quoted pass_1 key. A removed line is a flag for review, including deletions and reformatting. We did not compare candidate score differences.

| Step | Count | Interpretation |
|---|---:|---|
| Unique commits | 110 | Bounded main history |
| Commits touching submission metadata | 28 | 51 visible file changes, including additions |
| Commits with an old pass_1 line removed | 2 | Five flagged patches |
| Verified matched regrades | 0 | No trial-level pairing attempted |

## Why the two flags did not qualify

- [PR 452](https://github.com/sierra-research/tau2-bench/pull/452) describes new banking results. Three [patches](https://github.com/sierra-research/tau2-bench/commit/0f67910830d0b0168c43637de9ed0d5a355cd56c) flagged. Evaluation dates changed for Opus and GPT, and the GLM metadata changed too. No explicit same-attempt regrade established. Different dates alone cannot prove the trials differ.
- [PR 679](https://github.com/sierra-research/tau2-bench/pull/679) temporarily removed two voice submissions. Removing a submission is a different intervention from rescoring it.

The [2.0.0 release notes](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/RELEASE_NOTES.md) describe a benchmark transition. The [merge](https://github.com/sierra-research/tau2-bench/commit/989d3285ae669e49503324bdb9981bf14fccedeb) hit the 300-file response limit. The corresponding [PR 642](https://github.com/sierra-research/tau2-bench/pull/642) listed 646 paths with no /submission.json suffix. This assumes equivalent paths at merge. [PR 651](https://github.com/sierra-research/tau2-bench/pull/651) describes packaging historical calls. Packaging alone cannot establish a regrade.

## Reproduce and challenge

From a full tau2-bench clone run `git rev-list --first-parent 9daa383b5fe51615248e320759c86a9e100ba5fa ^fc0055dc4e0a316c3f83133267fbd6faaa770992`. For each listed revision compare its first parent using `git diff REV~1 REV -- ":(glob)**/submission.json"`, substituting the SHA for REV. Inspect removed pass_1 lines and verify candidate PR descriptions. Local Git patch formatting can differ from GitHub. Replay the extracted counts from the research root with `python -B research/check_regrade_screen.py`.

This is a discovery pass, not exhaustive PR review. New paths, alternate filenames, pass_4-only changes, unavailable patches or external score tables can evade the filter. A qualifying release with stable attempt IDs would reopen the comparison. Otherwise stop here and keep the checker demonstration synthetic. No training, inference, holdout access or outreach.
