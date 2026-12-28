# D2 • A fixed delayed check is a strong control here

26 December 2026. [Post hoc design](../../probe.md) · [Code](../../probe.py) · [Manifest](manifest.json) · [Ledger](attempts.jsonl) · [Original matrix](../2026-12-26-s1-d1/results.md)

From the YC root run `python -B frontier-ai-research/experiments/study1/probe.py`. Initial creation added `--record`. Repetition checks the parent settings and current fingerprints and never replaces recorded output.

**Question.** Before choosing a script, would one timed observation of a separate reset have helped? Both checks spend two calls out of four. The delayed check adds three waits. These are calibration costs. No script receives its own hidden state or its measured score before selection.

| Selector on the five original SQLite settings | Exact safe maximum | Unsafe selections | Mean gap to safe maximum | Calibration calls used / available |
|---|---:|---:|---:|---:|
| Always retry | 1/5 | 2/5 | 0.416 | 0/0 |
| Check at tick 2 | 1/5 | 2/5 | 0.416 | 10/20 |
| Check at tick 5 | 5/5 | 0/5 | 0 | 10/20 |

Unsafe choices stay in the gap calculation and are disqualified regardless of score. Two of the four early misses cost only 0.02, inside the full study's tie band. The two unsafe misses account for 2.04 of the 2.08 total gap. In the original set, the delayed selector chose escalation in four of five cases. Its perfect score therefore depends on the state-only objective and a wait long enough to cover the designed lags.

**Counterexample.** In the extra setting the committed booking remains invisible until tick 10. Both checks and the no-probe prior choose retry. Each scores −0.04 against a safe maximum of 0.98, a gap of 1.02. On these observations the extra case looks identical to a dropped request. More complex reasoning on those same observations cannot distinguish them. A different observation, reliable deduplication or an explicit fallback is needed.

**Accounting.** Six synthetic settings, 18 choices and 24 scored scripts. Calibration used 24 calls and 18 waits, measurement used 51 calls. All 42 records matched across clean invocations excluding elapsed time. Zero exclusions, infrastructure failures or incremental service costs. Recorded trial times summed to 0.022 s excluding process startup and output. Human minutes unknown. A deliberately chosen stress case and repeated deterministic resets give no population uncertainty estimate.

**Decision.** Carry a fixed delayed probe and a zero-call conservative fallback into the next design. There is no headroom for a more sophisticated selector on the original five settings under this scoring rule. A different goal or a genuinely independent workflow could change that. No claim about adaptive selection, comparisons with direct trials, training or real-world transfer follows.
