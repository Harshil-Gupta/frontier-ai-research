# Can you trust the winning agent?

Harshil Gupta · 30 December 2026 · Agent evaluation and reliability

Open [cases.html](cases.html) in a browser from a local checkout. The three interactive cases work offline.

| Case | Evidence | What to try |
|---|---|---|
| [01 · Would you switch agents?](regrade.html) | Reanalysis of published scores | Pick single-attempt success or four consecutive successes. Only the first criterion changes the banking leader after regrading. |
| [02 · Same count, same attempts?](trial-audit.html) | Eight synthetic checks | Swap IDs between tasks. Counts still match, but a paired ranking is invalid. |
| [03 · The booking timed out](booking.html) | Analytic model | Set initial success to 25% and the check cost to 0.10. At a 60% read miss rate, checking ties retrying. |

## Evidence and reproduction

Start with the [banking scores](../experiments/handoff-audit/banking.md), [retail sensitivity analysis](../experiments/handoff-audit/results.md) and [follow-up screen](../research/regrade-screen.md). No second matched regrade was verified. The [trial checker](../research/trial-audit.md) uses invented examples. The [booking model](../research/stale-reads.md) gives exact expectations under stated assumptions. Neither estimates production error rates.

Run from the repository root with Python 3, markdown-it-py and Node.js installed. The HTML files are already built.

```console
python -B research/trial_audit.py
python -B research/test_trial_audit.py
python -B research/check_regrade_screen.py
node dashboard/check_booking.cjs
python -B dashboard/build_cases.py --check
```

Expect 10 unit tests, 110 commits in the screening log and 2,060,602 combinations of slider settings. To regenerate the reports, run `python -B dashboard/build_cases.py`.
