# Review pilot · What reduced false positives?

31 December 2026 · [Sun et al., Findings of EMNLP 2026, Tables 1 and 2](https://aclanthology.org/2026.findings-emnlp.890.pdf)

The published AEGIS-D paper reports an 8.2-fold reduction in mean false positives per run versus Single-Judge. MajVote-Verify has higher recall than AEGIS-D in that comparison. The full-system comparison cannot isolate the gate alone.

The authors evaluated 195 variants of 58 competition mathematics problems. Correct answers were the positive class. Three-run mean false-positive counts were 24.7 for Single-Judge and 3.0 for AEGIS-D. The recall comparison uses a different baseline. MajVote-Verify had 81.6% recall and AEGIS-D had 63.8%. The full system changes multiple components. The paper separately examines roles and gating in a factorial comparison. These results give no measured improvement for this research workflow. This is a source check, not a replication.
