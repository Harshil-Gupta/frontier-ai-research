"""Build the public cases, or use --check to detect stale files without writing."""
import argparse
from pathlib import Path
from html import escape
import sys
from markdown_it import MarkdownIt
from regrade import render_case

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root / 'research'))
from trial_audit import examples, compare
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='fail if a dashboard output is missing or stale')
check = parser.parse_args().check

def output(name, content):
    path = here / name
    if check:
        if not path.is_file() or path.read_text(encoding='utf-8') != content:
            raise SystemExit(f'Missing or stale {name}. Run python -B dashboard/build_cases.py')
    else:
        path.write_bytes(content.encode('utf-8'))

output('regrade.html', render_case())

def trial_cases():
    before, cases = examples()
    expected_rejections = {"Replaced ID", "Duplicate ID", "Missing row", "IDs moved between tasks"}
    rejected, count_flags = set(), set()
    for name, after in cases.items():
        result = compare(before, after)
        if not result["count_match"]:
            count_flags.add(name)
        if result["eligible"]:
            group = result["rankings"]["standard"]
            def score_line(version):
                scores = group[version + "_passes"]
                n = group["trials_per_agent"]
                return " · ".join(f"{escape(a)} {p}/{n}" for a, p in sorted(scores.items()))
            verdict = f'{score_line("before")} → {score_line("after")}'
            explanation = (f'{len(result["changed"])} of {len(before)} judgments changed. '
                           f'Leader status — {group["leader_change"]}.')
        else:
            rejected.add(name)
            verdict = "Ranking withheld"
            explanation = " ".join(
                f'{label} — {escape(agent)}, {escape(task)}, ID {escape(trial)}.'
                for key, label in [("duplicates_after","Duplicate"), ("missing","Missing"),
                                   ("added","New key")]
                for agent, _, task, trial in result[key])
        count = "Counts agree" if result["count_match"] else "Counts differ"
        def row(r):
            return f'{r["agent"]} / {r["task"]} / {r["trial_id"]} / {r["outcome"]}'
        table = []
        for i, old in enumerate(before):
            a, b = row(old), row(after[i]) if i < len(after) else "Absent"
            table.append(f'<tr><td>{escape(a)}</td><td class="{"diff" if a != b else ""}">{escape(b)}</td></tr>')
        yield f'''<details><summary>{escape(name)} <span>{count}</span></summary>
        <div><h3>{verdict}</h3><p>{explanation}</p>
        <table><caption>Agent / task / trial ID / outcome</caption>
        <thead><tr><th>Before · v1</th><th>After · v2</th></tr></thead>
        <tbody>{"".join(table)}</tbody></table></div></details>'''
    if len(cases) != 8 or rejected != expected_rejections or count_flags != {"Missing row"}:
        raise ValueError("Review the synthetic checker summary before publishing")

output('trial-audit.html', (here/'trial-template.html').read_text(encoding='utf8')
       .replace('<!--cases-->', ''.join(trial_cases())))

md = MarkdownIt('commonmark', {'html':False}).enable('table').disable('image')
page = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Agent evaluation and reliability | Harshil Gupta</title>
<style>
body{background:#faf9f3;color:#142f34;margin:auto;padding:5vw;max-width:820px;font:17px/1.55 system-ui}
h1{font:2.5rem/1.15 Georgia;border-top:1px solid #8eaaa4;padding-top:1em}
a{color:#006459}td,th{padding:.5em;text-align:left;border-bottom:1px solid #bbcfc8}
table,pre{display:block;overflow:auto}code{overflow-wrap:anywhere}pre{background:#e0efe6;padding:1rem}
</style><main>''']
for anchor, name in [('index','CASES.md'),('trials','trial-audit.md'),('booking','stale-reads.md'),('screen','regrade-screen.md')]:
    path = here / name if anchor == 'index' else root / 'research' / name
    tokens = md.parse(path.read_text(encoding='utf8'))
    for token in tokens:
        for child in token.children or ():
            if child.type != 'link_open':
                continue
            link = child.attrGet('href')
            if link == 'cases.html':
                child.attrSet('href','#index')
                continue
            if link.startswith('https://'):
                child.attrSet('target','_blank')
                child.attrSet('rel','noopener noreferrer')
                continue
            target = (path.parent / link.split('#')[0]).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                raise ValueError(link)
            if target.name in ('trial-audit.md','stale-reads.md','regrade-screen.md'):
                child.attrSet('href','#'+{'trial-audit.md':'trials','stale-reads.md':'booking','regrade-screen.md':'screen'}[target.name])
            else:
                child.attrSet('href','../'+target.relative_to(root).as_posix()+('#'+link.split('#')[1] if '#' in link else ''))
    page.append(f'<article id="{anchor}">'+md.renderer.render(tokens,md.options,{})+'</article>')
page.append('</main></html>')
output('cases.html', '\n'.join(page))
