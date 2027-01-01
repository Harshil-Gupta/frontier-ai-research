# Retail archive intake · 31 December 2026

Follow-up [metadata comparison](retail-versions.md). Archive git revisions 7324fb57 and ef9454a8 returned HTTP 422 at the upstream GitHub commit endpoint. Qwen revision unknown. No basis to select a runtime configuration yet.

## Scorer provenance follow-up · 31 December 2026 IST

Before further lookup, I do not know whether a run-specific record survives. A version in leaderboard metadata could describe a later regrade in a different domain. Compare that label with archive metadata, source history and explicit evaluation settings. Require a binding to the retail scorer for all five submissions covering all 60 selected trials. No exclusions or substitutions. Stop before grading if any binding is missing or conflicts. Existing archive summaries are already exposed.

**Open question.** Did any successful update lack prior approval? I had scheduled attempts but no transcripts. I recovered the [five original archives](../experiments/handoff-audit/aggregate.json) using the browser and saved them without edits under `.local/retail-originals`. The historical scheduled-slot file is unchanged. The verified identities are in the local register. This is a progress log, with no consent classification.

Save the pinned [tasks](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/data/tau2/domains/retail/tasks.json) and [policy](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/data/tau2/domains/retail/policy.md) as original bytes at the paths below.

```powershell
python -B research/retail_bounds.py .local/retail-originals
python -B research/retail_preflight.py .local/retail-originals .local/pinned-tasks.json .local/pinned-policy.md
```

The [preflight](retail_preflight.py) checks the cohort, selected reference fields, policy text, stored reward basis, message timestamps and call pairing. The five file hashes matched. The selected 60 trial IDs passed the structural checks. Extra serialized fields are allowed. No tool contents or scores are emitted by the preflight.

**Stop before grading.** The Qwen file records an unknown git commit. Its [metadata](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/web/leaderboard/public/submissions/qwen3.5-397b-a17b-think_sierra_2026-03-02/submission.json) names version 1.0.1 and describes a banking regrade. This does not resolve the retail execution path. Seek a run manifest or explicit scorer record. Ordered timestamps alone cannot exclude omitted events. Keep transcripts and the identity key out of the public dashboard. No change to published conclusions until independent review.
