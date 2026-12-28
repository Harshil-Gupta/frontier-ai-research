# Blind micro-study results · 26 December 2026

[Design and reproduction](README.md) · [Cases](labels.json) · [Generated grader](grader.py) · [Independent table and runner](evaluate.py)

On Windows CPython 3.13.5, running the evaluation twice returned identical counts. The first timed evaluation took 0.244 seconds including Python startup, excluding authorship. No incremental service charges. Denominators are intentionally constructed.

Each cell below is the number classified valid / invalid / ambiguous, in that order.

| Method | 10 valid | 14 invalid | 4 ambiguous |
|---|---|---|---|
| Presence of target B | 10 / 0 / 0 | 12 / 2 / 0 | 4 / 0 / 0 |
| Exact canonical path | 1 / 9 / 0 | 0 / 14 / 0 | 0 / 4 / 0 |
| One-shot generated checker | 10 / 0 / 0 | 0 / 14 / 0 | 0 / 0 / 4 |
| Separate reference | 10 / 0 / 0 | 0 / 14 / 0 | 0 / 0 / 4 |

The generated checker tracks uncertain writes symbolically. The independently coded reference enumerates interpretations of missing approvals and uses a transition table. Exhaustive agreement for event strings of length 0–5 covered 125 valid, 176,868 invalid and 163 ambiguous histories, 177,156 total. No counterexample was found in that domain. These are **one task** and many related histories. They do not constitute 177,156 independent user tasks. All methods share unusually complete requirements and the generated grader and labels may share model priors.

**Negative commercial signal.** An ordinary coding agent solved this narrow verifier problem directly. Stronger evidence for a business would require mistakes that persist after good instructions, a separately maintained workflow and reduced human effort to catch them. Check cases with information genuinely absent from the observation stream next. Do not retune on these examples and report them as new evidence.
