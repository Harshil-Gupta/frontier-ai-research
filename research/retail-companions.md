# Can I identify the scorer from the retail index?

1 January 2027 IST. Retrospective follow-up to the [version comparison](retail-versions.md). I had already seen matching checksums. Could an exact comparison establish which scorer ran?

The five saved retail indexes each contain 456 rows, including 12 for tasks 30, 31 and 32.

I matched all 60 selected simulation IDs to the original archives by submission, task and trial. Each pair had the same recorded revision string, including Qwen's unknown value.

I checked for five exact keys directly in each index's info object and simulation_index rows. None contained evaluation_type, eval_type, communicate_scoring, semantic_communicate or elicitation_scoring_version. This check does not cover nested settings or aliases.

The pinned framework can record communicate_scoring and elicitation_scoring_version in Info. Its batch runner passes evaluation_type separately.

The index builder copies identifiers from simulations. A regenerated index could therefore agree even if a later regrade changed the scoring configuration. I cannot identify the historical evaluation mode from this match. I will keep consent grading paused until a verified revision and invocation or regrade record covers every selected trial.

## Evidence and reproduction

The [saved-file manifest](retail-inventory.json) lists both public URLs and local SHA-256 digests for each submission. Verify those digests before comparing a new download. Save originals under the filenames in the [cohort](retail_scores.csv) and companions as MODEL.json. Run `python -B research/retail_inventory.py .local/retail-originals .local/companions` and compare the output with the manifest. The [inventory](retail_inventory.py) calls the [identity check](retail_companions.py). Neither matching IDs nor matching revision strings verify transcript contents or scores.

The [index builder](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/data_model/simulation.py#L1292-L1305), [Info construction](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/runner/helpers.py#L264-L281) and [batch runner](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/src/tau2/runner/batch.py#L369-L449) describe one reference snapshot. I do not assume it produced these files.
