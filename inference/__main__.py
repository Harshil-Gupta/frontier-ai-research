"""Explicit diagnostic CLI. Never reads prompt files or prints model text."""
import argparse
import json
import os
from pathlib import Path

from .experiment import run_trial
from .provider import Config, FreeLLMProvider


def read_env(path, *, inherit=True):
    values = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")
        if sep and key == 'GROQ_API':  # Upstream secret belongs to the gateway only.
            continue
        if not sep or not key.startswith("LLM_"):
            raise ValueError("Invalid LLM env-file entry")
        values[key] = value.strip()
    return {**values, **os.environ} if inherit else values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("health", "models", "smoke"))
    parser.add_argument("--env-file", action="store_true", help="Read project-root .env (process variables override)")
    parser.add_argument("--confirm-synthetic", action="store_true", help="Authorize one synthetic inference")
    parser.add_argument("--token-parameter", choices=("max_tokens", "max_completion_tokens"), default="max_tokens")
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--temperature", default="0", help="0 to 2 or omit")
    args = parser.parse_args()
    if not 1 <= args.max_tokens <= 512:
        parser.error("Diagnostic token budget must be 1 to 512")
    try:
        env = read_env(Path(__file__).resolve().parent.parent / ".env") if args.env_file else None
        temperature = None if args.temperature == "omit" else float(args.temperature)
        provider = FreeLLMProvider(Config.from_env(env))
    except (ValueError, OSError, OverflowError):
        print(json.dumps({"status": "invalid_configuration"}))
        return 2
    if args.command == "smoke":
        if not args.confirm_synthetic:
            parser.error("smoke requires --confirm-synthetic")
        if provider.config.allow_fallback:
            parser.error("smoke requires LLM_ALLOW_FALLBACK=false")
        row = run_trial(provider, [{"role": "user", "content": "What is 2 + 2? Reply only with the digit."}],
                        origin="synthetic", run_id="synthetic-smoke", case_id="sum-01",
                        fixture_revision="v1", method="fixed-prompt", trial=1, max_tokens=args.max_tokens,
                        temperature=temperature, token_parameter=args.token_parameter,
                        scorer=lambda answer: (1, "pass") if answer.strip() == "4" else (0, "fail"))
        print(json.dumps(row, allow_nan=False))
        return 0 if row["outcome"] == "pass" else 1
    result = provider.health() if args.command == "health" else provider.discover()
    print(json.dumps(dict(status=result.status, models=list(result.models) if args.command == "models" else None,
                          model_count=len(result.models), **result.metadata)))
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
