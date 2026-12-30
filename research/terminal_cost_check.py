"""Audit four public submission JSON files at terminal-bench 567c989. No network."""
import json
from decimal import Decimal as D
from pathlib import Path
import sys

FILES = {
    2977: "2026-12-09-4-1-0-meta-muse-ember-1-1-xhigh-muse-code.json",
    3077: "2026-12-19-4-1-0-gemini-gemini-helium-xhigh-antigravity-cli.json",
    3089: "2026-12-22-4-1-0-anthropic-claude-opus-5-6-max-claude-code.json",
    3093: "2026-12-22-4-1-0-anthropic-claude-sonnet-5-6-max-claude-code.json",
}


def audit(folder):
    for pr, filename in FILES.items():
        record = json.loads((folder / filename).read_text(encoding="utf8"), parse_float=D)
        ids, m = record["trials"], record["metrics"]
        if not (len(set(ids)) == len(ids) == m["n_trials"] == 330):
            raise ValueError(f"Unexpected trial counts for {pr}")
        if round(D(100) * m["successes"] / len(ids), 2) != m["accuracy"]:
            raise ValueError(f"Inconsistent accuracy for {pr}")
        print(pr, len(ids), m["successes"], m["accuracy"])
        if pr == 3077:
            # Original amount from f6476be diff. Coverage and rates from PR 3077.
            old, new = D("600.34"), m["total_cost_usd"]
            if new != D("742.02") or m["successes"] != 200:
                raise ValueError("Unexpected correction record")
            one = ((9113825 - 6374609) * D("1.50") + 6374609 * D("0.075")
                   + 203720 * D("7.50")) / 1000000
            print(f"Reported missing {73 / len(ids):.2%}, single estimate {one}")
            print(f"Increase {new-old} ({(new-old)/old:.2%})")
            print(f"Estimated cost per pass {old/200:.4f} -> {new/200:.4f}")


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
