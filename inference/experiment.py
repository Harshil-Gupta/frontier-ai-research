"""Bridge to a study's attempt ledger; scoring remains evaluator-owned."""
import math


def run_trial(provider, messages, *, origin, run_id, case_id, fixture_revision,
              method, trial, scorer, model=None, temperature=0.0, max_tokens=256, seed=None,
              token_parameter="max_tokens"):
    """Return a JSON-safe row; never include chat text, exceptions or credentials."""
    identifiers = (run_id, case_id, fixture_revision, method)
    if any(not provider._safe_id(x) for x in identifiers) or type(trial) is not int or trial < 1:
        raise ValueError("Invalid opaque experiment identifiers")
    if provider.config.allow_fallback:
        raise ValueError("Controlled trial requires fallback disabled")
    result = provider.complete(messages, origin=origin, model=model, temperature=temperature,
                               max_tokens=max_tokens, seed=seed, token_parameter=token_parameter)
    row = dict(run=run_id, case=case_id, fixture_revision=fixture_revision, method=method,
               trial=trial, provider="freellmapi", reward=None, outcome=result.status,
               **result.metadata)
    if result.ok:
        try:
            reward, outcome = scorer(result.text)
            if (type(reward) not in (float, int) or not math.isfinite(reward)
                    or outcome not in ("pass", "fail", "abstain")):
                raise ValueError("Invalid evaluator result")
            row.update(reward=reward, outcome=outcome)
        except Exception:
            row["outcome"] = "scorer_error"
    return row
