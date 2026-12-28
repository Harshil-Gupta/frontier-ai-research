# Reproducible study records

For a new run, create a distinct directory under `experiments/<study>/runs/<run-id>/` once there is real work to record. Use an unambiguous ID such as an ISO date, study number, revision and sequence. Keep each record synthetic and free of personal or sensitive data. The [shared protocol](../studies.md) governs methodology.

## Before evaluation

Store a versioned `manifest.json` with the following fields. Use explicit null values with an explanation where something is unavailable. Prior protocols and completed runs remain unchanged.

| Group | Required contents |
|---|---|
| Identity | Run ID, UTC start, study and protocol revision, objective, null, comparison, decision thresholds and planned exclusions |
| Reproduction | Relative working directory, exact command, code revision or file fingerprints, OS, Python version, dependencies, hardware and optional model revision/configuration |
| Inputs | Public or synthetic origin, allowed use, fixture revision, family and split counts, normalized duplicate check, author separation and exposure history |
| Controls | Seed list and random streams, matched resource budgets, policies, stopping rule, action and timing limits, baselines and variant order |
| Analysis | Metric definitions, denominator and tie rules, abstention and failure accounting, grouping for uncertainty estimates, review plan and spending limit |

Keep sealed assignments and latent parameters with the evaluator. Record only an opaque version in a shared manifest. An exposed case becomes development material. Record when exposure occurred and which comparison it affects.

## During and after evaluation

- Write one row per attempt in `attempts.jsonl`. Include run ID, opaque family and case IDs, split, method, seed, trial, attempt number, outcome, abstention or error type, call count, elapsed time and cost basis. Keep evaluator-only outcomes separate from input available to generators. Do not put raw traces in a public handoff.
- Store a short `results.md` with command, raw counts, matched baseline differences, uncertainty, failures, exclusions, costs, deviations, and limits on the conclusion. Include a failing case when one exists. Report zero, unknown and unmeasured distinctly.
- Validate that every scheduled case and method has an outcome or a documented reason for absence. Retain both attempts for an allowed infrastructure retry. Reconcile baseline and candidate denominators and call budgets.
- Repeat the deterministic subset from a clean state. Compare outcomes separately from elapsed time. Document any mismatch, then link the evidence from the [register](../README.md). Complete the [handoff checklist](../../AGENTS.md).

A protocol amendment made after seeing reserved outcomes requires a new comparison and fresh independent cases. A deliberately small exploratory run can use a lighter record if it states what was omitted and why.

## Optional inference extension (27 December 2026)

The [FreeLLMAPI trial helper](../../inference/README.md) supplies a partial attempt row; add the remaining study fields above. Freeze exact provider-qualified ID, decoding settings, seed, model/gateway revision where known, adapter fingerprint, credential-free gateway settings, prompt/fixture revision, and fallback disabled in the manifest. Record approved input fingerprints, requested model, actual `X-Routed-Via`, response model, fallback evidence, per-request attempts/latency/usage, evaluator reward and outcome. Do not score a routing mismatch or missing identity; mark unavailable or unknown values explicitly. Do not replace a failed model response with a baseline under its label. Report discovery overhead separately, and include any model-specific seed support, quota or price uncertainty. Keep approved prompt templates in the study's fixture source, not raw request logs. This extension does not amend the frozen proposals' budgets or authorize protected data transfer.
