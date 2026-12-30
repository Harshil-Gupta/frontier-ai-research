"""Render only the three reviewed Terminal-Bench findings for 30 December."""
from pathlib import Path
import argparse
from markdown_it import MarkdownIt

here = Path(__file__).resolve().parent
source = here.parent / "research" / "terminal-bench-checks.md"
sections = source.read_text(encoding="utf8").split("\n## ")[1:4]
if [s.splitlines()[0] for s in sections] != [
    "What does the cost field measure?",
    "Trial copies and cost coverage",
    "Can saved trial IDs reproduce the score?",
]:
    raise SystemExit("Review changed section selection before export")
md = MarkdownIt("commonmark", {"html": False}).enable("table").disable("image")
body = md.render("".join("## " + s for s in sections))
body = body.replace('href="terminal_', 'href="../research/terminal_')
page = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>What does an agent cost? | Frontier AI Research</title>
<style>
body{max-width:860px;margin:auto;padding:4vw 5vw 10vw;color:#172d37;background:#fafbf9;font:17px/1.6 system-ui}
header{color:#14645a;font-weight:bold;letter-spacing:.07em}h1,h2{line-height:1.15}
h1{font:clamp(38px,6vw,65px)/1.06 Georgia}h2{margin-top:2em;border-top:1px solid #aac4bd;padding-top:1em}
a{color:#00685e}table{border-collapse:collapse;font-size:.9em}td,th{padding:.6em;text-align:left;border-bottom:1px solid #ccdcd9;vertical-align:top}
td:nth-child(2){text-align:right;font-variant-numeric:tabular-nums}th{background:#e3efea}
pre{overflow:auto;background:#e3efea;padding:1em}code{overflow-wrap:anywhere}
aside{display:flex;flex-wrap:wrap;gap:1em}aside div{flex:1;background:#123e40;color:white;padding:1em;min-width:130px}
aside b{display:block;font-size:1.7em;color:#a8e7ce}
@media(max-width:570px){table{font-size:.78em}td,th{padding:.35em}}
</style>
<header>FRONTIER AI RESEARCH &middot; 30 DEC 2026</header>
<h1>What does an agent cost?</h1>
<p>Terminal-Bench 4.1 reports a total cost. To compare agents, first check whether it measures recorded usage, a list-price estimate or an actual charge.</p>
<aside><div><b>7</b>selected submissions</div><div><b>5 of 5</b>token estimates reproduced</div>
<div><b>2</b>totals checked without full token breakdowns</div></aside>
""" + body + "</html>\n"
parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
target = here / "terminal-bench-2026-12-30.html"
if parser.parse_args().check:
    if target.read_text(encoding="utf8") != page:
        raise SystemExit("Stale report")
else:
    target.write_text(page, encoding="utf8")
