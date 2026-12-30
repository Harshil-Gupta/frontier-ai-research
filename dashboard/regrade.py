"""Render the two archived comparisons without fetching or running any agents."""
import json
import re
from decimal import Decimal
from html import escape
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent / "experiments" / "handoff-audit"
BEFORE = "a1e85084a3960281cb06997594133e8f39ea42a7"
AFTER = "fc0055dc4e0a316c3f83133267fbd6faaa770992"
RETAIL = "eb922f20204e3ed2e639699c87c6844f294d48e2"
# Published submission.json percentages at BEFORE and AFTER, terminal retrieval only.
# Columns are pass^1 old/new, then pass^4 old/new. Preserve published precision.
BANK = {
    "Claude Sonnet 4.5": ("22.42", "25.26", "10.31", "10.31"),
    "Gemini 3 Flash": ("20.62", "27.32", "4.12", "7.22"),
    "Gemini 3 Pro": ("15.72", "18.04", "4.12", "4.12"),
}
NAMES = {
    "qwen3.5-397b-a17b-think": "Qwen3.5 397B A17B Think",
    "gpt-5-2": "GPT-5.2 high",
    "claude-opus-4-5": "Claude Opus 4.5",
    "gemini-3-flash": "Gemini 3 Flash",
    "claude-sonnet-4-5": "Claude Sonnet 4.5",
}


def read_inputs():
    bank = (AUDIT / "banking.md").read_text(encoding="utf8")
    if BEFORE not in bank or AFTER not in bank:
        raise ValueError("Review banking revisions")
    observed = {}
    for line in bank.split("Sonnet led Flash", 1)[0].splitlines():
        if line.startswith("|") and "%" in line:
            observed[line.split("|")[1].strip()] = tuple(re.findall(r"(\d+\.\d+)%", line))
    if observed != BANK:
        raise ValueError("Reconcile banking cells before rendering")
    archive = json.loads((AUDIT / "aggregate.json").read_text(encoding="utf8"))
    if archive["revision"] != RETAIL or sorted(NAMES) != sorted(archive["compared"]):
        raise ValueError("Review retail cohort")
    text = (AUDIT / "results.md").read_text(encoding="utf8").split("## Why three")[0]
    retail = {}
    for key, name in NAMES.items():
        model = archive["models"][key]
        values = [model["scores"][s] for s in ("recorded", "marker", "all_missing")]
        line = "| " + name + " | " + " | ".join(f"{a} / {b}" for a, b in values) + " |"
        if model["missing"] or line not in text.splitlines():
            raise ValueError(f"Reconcile retail cells for {key}")
        retail[name] = values
    return {name: tuple(map(Decimal, row)) for name, row in BANK.items()}, retail


def leaders(scores):
    return sorted(name for name, score in scores.items() if score == max(scores.values()))


def panel(bank, retail, metric):
    idx = 2 * metric
    old, new = ({name: row[i] for name, row in bank.items()} for i in (idx, idx + 1))
    first, = leaders(old)
    last, = leaders(new)
    gap = lambda scores: abs(scores["Claude Sonnet 4.5"] - scores["Gemini 3 Flash"])
    if first != "Claude Sonnet 4.5" or last != ("Gemini 3 Flash", first)[metric]:
        raise ValueError("Review banking narrative")
    def cell(value, best):
        return f'<td class="best">{value}</td>' if best else f"<td>{value}</td>"
    bars = []
    for name in bank:
        cells = "".join(cell(f'<span>{scores[name]}%</span><i style="width:{scores[name]*100/30:.2f}%"></i>',
                             name in leaders(scores)) for scores in (old, new))
        bars.append(f'<tr><th scope="row">{escape(name)}</th>{cells}</tr>')
    cols = [{name: v[i][metric] for name, v in retail.items()} for i in range(3)]
    if any(leaders(col) != ["Qwen3.5 397B A17B Think"] for col in cols):
        raise ValueError("Review retail leader")
    for col in cols[1:]:
        pairs = [(cols[0][a]-cols[0][b], col[a]-col[b]) for a,b in combinations(retail,2)]
        if any(x*y < 0 for x,y in pairs) or sum(x == 0 and y != 0 for x,y in pairs) != 2*metric:
            raise ValueError("Review ties or reversals")
    counts = "".join('<tr><th scope="row">' + escape(name) + '</th>' +
                     ''.join(cell(c[name], name in leaders(c)) for c in cols) + '</tr>'
                     for name in retail)
    title = ("The leader changes.", "The leader stays the same.")[metric]
    note = ("No strict ordering reversed across the ten pairs.",
            "Flash broke its tie with GPT-5.2 and Opus. Neither had previously led Flash.")[metric]
    unit = ("Successful trials out of 456", "Tasks passing all four trials out of 114")[metric]
    label = ("Single trial", "All four trials")[metric]
    return f"""
    <section class="result r{metric}" aria-label="{label}">
    <div class="verdict"><small>Banking · {label}</small><h2>{title}</h2>
    <p>Before regrading, {first} led by {gap(old):.2f} percentage points.
    Afterward, {last} led by {gap(new):.2f} points.</p></div>
    <table class="bars"><caption>Three terminal submissions · bars span 0–30%</caption>
    <thead><tr><th scope="col">Submission</th><th scope="col">Before</th><th scope="col">After</th></tr></thead>
    <tbody>{''.join(bars)}</tbody></table>
    <p class="caution"><strong>What changed?</strong> The maintainers regraded saved interactions.
    They changed several checks and how they counted failures. These scores show how the
    choice depends on grading. They cannot measure model improvement across versions.</p>
    <div class="rule"></div><small>02 / Retail · separate sensitivity analysis</small>
    <h2>Would stricter handoff checks change the winner?</h2>
    <p>Qwen stays first under both assumptions. {note}</p>
    <table class="counts"><caption>{unit} · higher is better</caption>
    <thead><tr><th scope="col">Submission</th><th scope="col">Original</th><th scope="col">Marker only</th><th scope="col">All missing</th></tr></thead>
    <tbody>{counts}</tbody></table>
    <p>On four handoff tasks, I withheld credit when a successful tool result was missing.
    <b>Marker only</b> restricts this to interactions ending in a transfer marker.
    <b>All missing</b> includes ordinary stops too. Missing evidence alone cannot establish
    that a handoff failed.</p></section>"""


def render_case():
    bank, retail = read_inputs()
    template = (HERE / "regrade-template.html").read_text(encoding="utf8")
    return (template.replace("<!--panels-->", "".join(panel(bank, retail, i) for i in (0, 1)))
            .replace("@before@", BEFORE).replace("@after@", AFTER).replace("@retail@", RETAIL))
