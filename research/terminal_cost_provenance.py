"""Check seven selected Terminal-Bench 4.1 summaries. No network or billing access."""
from decimal import Decimal as D
import json
from pathlib import Path
import sys

# Source comments linked by PR number in terminal-bench-checks.md.
# Counts are noncached input, cached input, output. Rates are USD per million.
USAGE = {
    2841: ((193930265, 5739959488, 102067572), ("0.834", "0.042", "2.501")),
    2934: ((118721026, 11717521408, 51026771), ("1.50", "0.075", "4.50")),
    2942: ((144741822, 3730867776, 78443572), ("1.40", "0.26", "4.40")),
    2945: ((161860509, 27101592141, 244656744), ("1", "0.03", "3")),
    2977: ((138660669, 4733587980, 41083697), ("0.070", "0.002", "0.350")),
}
FILES = {
    2796: "2026-11-12-4-1-0-inkling-none-mini-swe-agent-regrade.json",
    2841: "2026-11-15-4-1-0-hy4-preview-regrade.json",
    2934: "2026-12-01-4-1-0-dashscope-qwen4-max-xhigh-mini-swe-agent.json",
    2942: "2026-12-03-4-1-0-openrouter-z-ai-glm-5-4-max-claude-code.json",
    2945: "2026-12-03-4-1-0-bedrock-global-amazon-ergo-1-0-max-mini-swe-agent.json",
    2977: "2026-12-09-4-1-0-meta-muse-ember-1-1-xhigh-muse-code.json",
    3077: "2026-12-19-4-1-0-gemini-gemini-helium-xhigh-antigravity-cli.json",
}


def check(folder):
    for pr, filename in FILES.items():
        row = json.loads((folder / filename).read_text(encoding="utf8"), parse_float=D)
        ids = row["trials"]
        metrics = row["metrics"]
        if (row["leaderboard"] != "4-1-0" or not all(isinstance(i, str) and i for i in ids)
                or not len(set(ids)) == len(ids) == metrics["n_trials"] == 330):
            raise ValueError(f"Unexpected trial schema in {pr}")
        recorded = metrics["total_cost_usd"]
        if pr in USAGE:
            tokens, prices = USAGE[pr]
            estimate = sum(t * D(p) for t, p in zip(tokens, prices, strict=True)) / 1000000
            if round(estimate, 2) != recorded:
                raise ValueError(f"{pr}: {estimate} does not reproduce {recorded}")
            print(pr, estimate, recorded)
        else:
            # No full token breakdown. Only compare published totals.
            reported = {2796: D("1011.52040473"), 3077: D("742.02")}[pr]
            if round(reported, 2) != recorded:
                raise ValueError(f"Total mismatch in {pr}")
            print(pr, "total only", recorded)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
