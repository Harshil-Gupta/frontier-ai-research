# Web archive handoff

Read [parent rules](../AGENTS.md) and the [current decision](runs/2026-12-27-web-a4/results.md). The four archived comparisons are complete. Their "test" split is public development evidence for any subsequent analysis. Do not tune new methods on it and call the result a replication.

## Offline reproduction

From the YC workspace root, with the existing private derived cache, run in order with standard-library Python (recorded on 3.13.5).

```powershell
python -B frontier-ai-research/experiments/web-audit/run.py
python -B frontier-ai-research/experiments/web-audit/inspect_goals.py
python -B frontier-ai-research/experiments/web-audit/run_review.py
python -B frontier-ai-research/experiments/web-audit/run_tradeoff.py
python -B frontier-ai-research/experiments/web-audit/run_mixture.py
```

Plain verification requires no network, paid inference or live browser. Check the exit code after each command. Stop on a fingerprint, count or membership mismatch. Preserve prior scripts and runs. Never restore agreement by changing expected values. New methods need a separate identifier and dated protocol. No recording flag for replay.

If the derived cache in `frontier-ai-research/.local/agent-reward` is missing, first check [terms](https://huggingface.co/datasets/McGill-NLP/agent-reward-bench/blob/b6d17e646009d6cb63d5dd7be78807b680693f61/README.md#terms-of-use) and the pinned revision in [collector](collect.py). Public acquisition is separate from verification. Follow [A1](runs/2026-12-27-web-a1/results.md#reproduce) and [A2](runs/2026-12-27-web-a2/results.md#reproduce) for the main cache. The optional formatting diagnostic uses `inspect_goals.py --fetch` once after A1 if its derived cache is missing. Keep all derived row files private, omit trace contents and never fetch referenced media.

For subsequent work consult [the queue](../../TODO.md). Scores here concern fixed records. No customer release was evaluated. Distinguish finding human disagreements from changing a decision, and a changed choice from a better one.
