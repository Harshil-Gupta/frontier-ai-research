# Optional FreeLLMAPI inference provider

## Worker contract and validation, 28 December 2026

The installed [skill](global-worker/SKILL.md) and [launcher](global-worker/Invoke-Worker.ps1) dispatch from the trusted checkout. They have no credentials or HTTP implementation. Each project must supply and review its own inference.worker entry point and policies. No cross-checkout borrowing. The [installer](global-worker/Install.ps1) refuses conflicting files. No global model settings or background process.

**Eligibility.** Follow [project policy](../AGENTS.md). The [closed fixture registry](worker.py) supplies objective, bounded input, expected output and deterministic validation. No user-provided text or paths. The only jobs currently implemented are integration diagnostics. Production work stays local unless a reviewed, objectively checkable language task saves effort. Even formatting and extraction stay deterministic where practical. Never send a research decision, sealed label, user prompt, file or secret. No independent tool, file, network or delegation capabilities are supplied to the model. Codex reviews acceptance before integration.

| v1 task | Category | Required ordered output |
|---|---|---|
| classify | Classification of three review paraphrases | WAIT, KEEP, FIX |
| extract | Synthetic log field extraction | R-83, K-72, M-32 |
| normalize | Label normalization | PT15M, PT1H30M, PT2H |
| route-fixtures | Historical synthetic fixture diagnostic | Five test routes, replacing only the first colon. Use Python for ordinary conversion. |

Each request uses one fixed message up to 1,024 bytes. Accept only an exact ordered JSON string array of the prescribed length and values. Reject malformed, extra, missing, duplicate or reordered values. Score a wrong response zero. Transport and qualification failures are unscored. No worker retries. End the batch on first failure or rejection and escalate to Codex. No baseline substitution. Batch runs the first three tasks once, capped at 1,536 requested completion tokens total. Each uses the configured loopback gateway, a project-only .env with enabled inference and fallback off, groq:openai/gpt-oss-120b in memory, temperature 0, max_tokens 512, and socket timeout capped at ten seconds. The loader ignores GROQ_API. Only LLM_API_KEY authenticates to the gateway. Confirm the gateway's free configuration separately.

**Audit.** Each UUID gets an exclusive .local/freellm-worker/ID.jsonl file. A flushed start precedes any network call. The final line includes the parent, task and schema, settings, actual route, usage including reasoning count if available, per-attempt diagnostics, validation, disposition and escalation. Unknown cost remains null. A lone start requires investigation. This is an append-only writer, not tamper-proof storage. Revision 3 hashes the approved message list and the UTF-8 answer. Expected arrays and prompts are versioned in source. Only accepted fixture values are reproducible from that source. Invalid text, raw reasoning and error messages are discarded. A future study needs separate approved artifacts under the [run specification](../experiments/specifications/run-record.md).

From the project root, verify the saved successful batch offline. The [verifier](verify_batch.py) checks compact JSON byte hashes, identity and coverage. Other whitespace needs manual review. See [execution history](../STATUS.md).

```powershell
python -B -m inference.verify_batch da2828d0198846c58a1f0a9ee541c903
python -B -m unittest discover -s inference -t .
```

For a new authorized live diagnostic only, install if needed and run from normal PowerShell.

```powershell
.\inference\global-worker\Install.ps1
& "$HOME\tools\freellm-worker\Invoke-Worker.ps1" -Task batch
```

**Parameter isolation.** The smoke CLI accepts --token-parameter max_tokens or max_completion_tokens, --max-tokens 1 through 512 and --temperature omit or a number from 0 to 2. Default smoke uses max_tokens 512 and temperature 0. The Python API takes token_parameter, max_tokens and temperature=None to omit temperature. [Offline payload tests](test_worker.py) vary one field at a time. Live Groq accepted the default worker shape. The earlier OVH 502 involved a different provider and budget. Its cause remains unresolved. No live parameter sweep.

**Routing evidence.** The [gateway REST reference](https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/api/01-rest-api.md), checked 28 December, describes fallback headers on provider changes. Absent count means no fallback reported. The ledger separately records header presence. Any trail, detail, invalid or positive count, conflicting body identity, missing or mismatched route, or duplicate route/count headers disqualifies the call. Strict mode verifies the returned route. Internal retries, hidden hops, immutable weights and billing cannot be established from these headers. Reject runs requiring stronger guarantees unless independently verified. The installed gateway revision is unknown.

Added 27 December 2026. This is plumbing, not a new study, model training, or a claim that the gateway is free or private. All existing deterministic controls, simulator providers, and archived outputs remain unchanged. No new dependency. CPython 3.13.5 tested offline.

## Setup and commands

From `frontier-ai-research` in PowerShell:

```powershell
python -B -m unittest inference.test_provider -v
Copy-Item .env.example .env # only if .env does not already exist
notepad .env
```

Fill in your local gateway key (do not paste it in chat or in a shell command). Set `LLM_ENABLED=true` when you intend to make requests. Start the gateway separately; this project does not install it, create accounts, or modify its settings. The CLI reads `.env` only with `--env-file`; process-level `LLM_*` variables override the file. The simple reader expects unquoted `KEY=value` lines, with separate comment lines, no expansion. The adapter itself reads only process environment by default; applications can pass a Config explicitly.

```powershell
python -B -m inference health --env-file
python -B -m inference models --env-file
```

Health checks authenticated model-list access, not upstream inference availability. Discovery includes provider-qualified catalog entries if the installed gateway supports that option. Pick an exact `provider:model` ID from the list and set `LLM_MODEL` in `.env`. Do not assume any particular model is available. With the gateway already configured and only approved free-tier routes enabled, optionally run:

```powershell
python -B -m inference smoke --env-file --confirm-synthetic
```

This sends one fixed arithmetic prompt (no files, personal content or tool calls), checks that the answer is exactly `4`, and prints a sanitized JSON trial record, not raw model text. It returns nonzero for an incorrect answer, configuration problem or failed call. The explicit flag authorizes this synthetic test only. Set `LLM_ENABLED=false` afterward if no further inference is intended. Do not interpret a catalog check or successful arithmetic answer as research evidence.

| Setting | Default | Meaning |
|---|---|---|
| `LLM_ENABLED` | `false` | No requests unless explicitly enabled |
| `LLM_BASE_URL` | `http://127.0.0.1:3001/v1` | Direct loopback gateway only (HTTP or HTTPS); no redirects/proxies |
| `LLM_API_KEY` | empty | Required when enabled; project-scoped secret |
| `LLM_MODEL` | empty | Exact catalog ID; no implicit model selection |
| `LLM_TIMEOUT_SECONDS` | `30` | Socket connect/read timeout, up to 300 seconds; not a hard total wall-clock deadline |
| `LLM_MAX_RETRIES` | `2` | At most two additional attempts (0–5); strict completion always uses zero |
| `LLM_MAX_BACKOFF_SECONDS` | `10` | Maximum delay before abandoning retry (0–60, exclusive zero) |
| `LLM_ALLOW_FALLBACK` | `false` | Strict provider/model pinning by default; explicit `true` permits gateway routing for non-controlled uses |

Transient connection failures, timeouts, 408, 429, 500 and 502–504 can retry with exponential delays (0.5 seconds, 1 second, etc.). Honor numeric or HTTP-date `Retry-After`; if longer than the configured delay cap, return failure immediately instead of retrying early. Known hard-quota error codes and HTTP 402 stop, as do authentication errors, other non-transient errors and invalid responses. Unknown quota errors may be reported as rate limits or upstream failures. A request may consume quota even if the response times out. No automatic switch to a different local provider, no background retries, and no automatic inference on import.

## Controlled trials

The primary [FreeLLMAPI REST documentation](https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/api/01-rest-api.md), consulted 27 December 2026 (moving main branch, not the installed version), describes `provider:model` catalog IDs, provider-only routing, `X-Routed-Via` as provider/model, fallback diagnostics, and per-request cache/compression controls. The [routing architecture](https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/architecture/01-routing-and-bandit-scoring.md) describes the gateway's own retry limits. These are upstream claims, not local verification.

With fallback disabled, the adapter rejects unqualified IDs, virtual routers, and custom handles whose routing identity is ambiguous. Before each controlled completion it verifies that the exact qualified ID is advertised by `/v1/models?provider_qualified=true`. It requests that ID verbatim, non-streaming, with cache and compression disabled. A successful result must identify the same provider and model in `X-Routed-Via`, have no reported fallback attempts/trail, and not supply a conflicting recognized body model. If routing telemetry is absent or inconsistent, the response is discarded rather than scored. Exact matching is intentionally conservative: aliases may be rejected. Discovery can retry; inference cannot. This does not prove an upstream did not reroute internally or change weights, and cannot cancel a substitution already executed by a misbehaving gateway. Operators must verify installed-version pinning and disable paid routes, or stop. A missing qualified row means stop, not try `auto`.

Use the evaluator-facing helper in a **new** study runner only after its protocol is approved. It returns a JSON-safe row, does not write any files, and never invokes a scorer on unavailable/mismatched inference. Example (synthetic only; process environment must already be set):

```python
from inference.provider import Config, FreeLLMProvider
from inference.experiment import run_trial

provider = FreeLLMProvider(Config.from_env())
row = run_trial(
    provider, [{"role": "user", "content": "Reply with the sum of 2 and 2."}],
    origin="synthetic", run_id="new-study-v1", case_id="case-001",
    fixture_revision="fixture-v1", method="fixed-prompt", trial=1,
    temperature=0, max_tokens=16, seed=271,
    scorer=lambda answer: (1, "pass") if answer.strip() == "4" else (0, "fail"),
)
```

Store the returned row in the prospective study's `attempts.jsonl` along with the additional fields in the [run-record specification](../experiments/specifications/run-record.md). Each row records requested/actual model identity, fixed generation parameters and seed, input origin and input fingerprint for approved text, route and usage on each HTTP attempt, discovery and completion latency separately, reward and outcome. Unavailable token counts and rewards are null, not zero; a failed call is not policy failure. The scorer must be trusted, return a finite numeric reward plus `pass`, `fail` or `abstain`, and remain separate from generation. The helper rejects all fallback-enabled configurations. It does not replace the manifest, split, budget or independent-evaluation requirements. Record gateway version/configuration and provider/model revision when known, support for seed/decoding controls, adapter/code hash, approved fixture and prompt template versions, caller budgets, and costs in the manifest. Hosted providers may ignore seeds or change weights; reproducibility means traceable settings and identities, not guaranteed deterministic text. Client usage is per response, not a full upstream quota or billing ledger.

## Privacy, security and reuse (including Habla)

The loopback gateway can forward requests to external providers. Explicitly classify each complete message batch as `public`, `synthetic` or `approved_non_sensitive` before calling. This is a caller attestation, **not** a DLP classifier: review/sanitize input at the application boundary, never mark private material as approved, do not send employer content, credentials, personal documents, financial or student records, private traces, sealed evaluator data or other sensitive records. The adapter rejects unclassified inputs, attachments and messages containing its own API key. It does not read files, fetch URLs, execute generated code, or load credentials from global Codex/OpenAI settings. It does not log prompt/answer text, raw errors, auth headers or fallback trail bodies. Only opaque IDs, known settings and route metadata belong in its ledger. Verify gateway/provider retention separately; disabling its response cache does not disable provider-side logs. Input fingerprints are not anonymization; never hash private data for this ledger.

Copy `inference/provider.py` into a project-local Python backend or reuse the package from a local shared source. For a Node/TypeScript backend, implement the same HTTP and result contract server-side or call a small local Python bridge; do not put the bearer key in Habla's browser code, HTML, bundled JavaScript, or a public deployment. Keep a separate `.env` for each project; Habla must use only generic public/synthetic language-learning requests, not learner records or chat logs. Example optional generic practice:

```python
result = provider.complete(
    [{"role": "user", "content": "Create one beginner Spanish exercise about estar."}],
    origin="synthetic",
)
if result.ok:
    # Validate any generated content as untrusted data before display.
    exercise = result.text
else:
    # Existing static lessons remain usable; surface AI unavailable.
    exercise = None
```

Callers decide how to degrade: use an existing deterministic lesson/policy for ordinary application requests if unavailable; do not record it as the requested model in controlled trials. For explicitly non-controlled calls only, enable fallback and choose a catalog model or `auto`; returned routing may vary. No automatic backup provider is invoked by this adapter. Habla and adjacent projects were not modified.

## Historical validation boundary, 27 December 2026

### Catalog parser correction (27 December 2026, adapter revision 2)

The original catalog check applied the strict request/ledger ID grammar to every row, so a single otherwise legitimate but unsupported ID could cause a valid HTTP 200 list to be rejected wholesale. The new parser validates the top-level object and `data` list, requires each row to contain a nonempty printable string ID, accepts optional metadata without interpreting it, and excludes unsupported IDs from the selectable set without dropping valid rows. Leading `@` IDs are supported; other opaque names outside the safe grammar are counted but not emitted or selected. Malformed rows, incompatible list object types and IDs containing the configured credential still fail the entire catalog. Strict completion still requires an exact advertised provider-qualified ID and matching route with no fallback.

The diagnostics now report the effective catalog URL, response media type (common types only), JSON list shape, row count, unsupported ID count, legacy ID rejection count and a fixed validation-error code. A positive legacy rejection count on a valid returned list demonstrates why the old parser would have rejected it. No raw catalog metadata, invalid ID values, prompt content or credentials are printed. Counts are null where no response was received.

The mixed-catalog regression is synthetic, not captured gateway data. The user's original HTTP 200 `invalid_response` observation is consistent with the old all-or-nothing bug; the actual offending live row is not confirmed because the subsequent direct authenticated requests and adapter checks timed out from the execution session. See [status](../STATUS.md) for measured results. Once the gateway is reachable, rerun health, models and the pinned synthetic smoke; do not treat an offline test as a live success.

Mock tests cover the adapter and trial ledger, including direct HTTP socket construction, but not a running gateway or an upstream provider. No live completion was made during implementation or the parser correction; all live catalog diagnostics in the correction timed out. Existing offline studies retain their original code and run manifests. The user-shell live discovery later succeeded; see the following result. The restricted execution session still timed out.

### User-shell live validation (27 December 2026)

User-provided console output: health and models returned HTTP 200 JSON; both reported 906 rows, 903 selectable IDs and three legacy rejections. This validates the parser fix on the real catalog. The exact `ovh:gpt-oss-120b` was advertised, but the single synthetic completion returned HTTP 502 (`upstream_unavailable`), with one gateway-reported fallback attempt/trail, no verified routing identity, no token usage and no reward. No successful substitution was observed. The reason for the upstream failure is not established; the client did not retry. Catalog reachability is not model availability.

After checking the OVH provider's health, a separate synthetic diagnostic may use the advertised `groq:openai/gpt-oss-120b` if it is confirmed free and configured. This is an explicit new pin and not fallback of the OVH call. In normal PowerShell, keep fallback false and restore any existing override afterward:

```powershell
$previousModel = $env:LLM_MODEL
$previousFallback = $env:LLM_ALLOW_FALLBACK
try {
    $env:LLM_MODEL = 'groq:openai/gpt-oss-120b'
    $env:LLM_ALLOW_FALLBACK = 'false'
    python -B -m inference smoke --env-file --confirm-synthetic
} finally {
    $env:LLM_MODEL = $previousModel
    $env:LLM_ALLOW_FALLBACK = $previousFallback
}
```

Require `outcome=pass`, reward 1, exact `groq/openai/gpt-oss-120b` route and no reported fallback. If the gateway fails again, stop and inspect the configured provider status; do not treat an advertised model as ready or repeatedly cycle providers. Groq subsequently passed the engineering diagnostics above. No research inference is authorized by these checks.
