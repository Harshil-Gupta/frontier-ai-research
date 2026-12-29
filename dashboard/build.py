"""Build the offline journal, or use --check to detect stale files without writing."""
import argparse
from pathlib import Path
from datetime import datetime, date
from html import escape
import re
import json
from markdown_it import MarkdownIt
from urllib.parse import unquote, quote, urlsplit
from collections import Counter

here = Path(__file__).resolve().parent
root = here.parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='fail if a dashboard output is missing or stale')
check = parser.parse_args().check

def output(name, content):
    path = here / name
    if check:
        if not path.is_file() or path.read_text(encoding='utf-8') != content:
            raise SystemExit(f'Missing or stale {name}. Run python -B dashboard/build.py')
    else:
        path.write_text(content, encoding='utf-8')

md = MarkdownIt('commonmark', {'html':False, 'maxNesting':50}).enable('table').disable('image')
def route(path, anchor=''):
    return '#read/'+quote(path)+('#'+quote(anchor) if anchor else '')

def render_doc(path, source):
    tokens = md.parse(source)
    seen = Counter()
    for i, token in enumerate(tokens):
        if token.type == 'heading_open':
            label = ''.join(c.content for c in tokens[i+1].children if c.type in ('text','code_inline'))
            slug = re.sub(r'[^\w -]', '', label.lower()).replace(' ','-')
            token.attrSet('id','doc-'+slug+('-'+str(seen[slug]) if seen[slug] else ''))
            seen[slug]+=1
        for c in token.children or []:
            if c.type != 'link_open':
                continue
            url = urlsplit(c.attrGet('href'))
            if url.scheme in ('https','http'):
                c.attrSet('target','_blank')
                c.attrSet('rel','noopener noreferrer')
                continue
            target = (path.parent/unquote(url.path)).resolve() if url.path else path
            if target in documents:
                c.attrSet('href',route(target.relative_to(root).as_posix(),unquote(url.fragment)))
            elif target.is_relative_to(root) and target.is_file() and not url.scheme:
                c.attrSet('href','../'+quote(target.relative_to(root).as_posix()))
            else:
                c.attrs.pop('href',None)
    return md.renderer.render(tokens,md.options,{})
briefs = {
    '2026-12-29': ('Terminal-Bench trial counts and Gym-V fallback',
        'Of 75 Terminal-Bench 2.0 submission folders, only Grok CLI had uneven counts. We found five results for 38 tasks and six for 51.',
        'The three job summaries total 497 trials against 496 files. The scored set remains unknown. In Gym-V, one fallback decision explained the full 0.30-point edge.',
        'Verify which trials counted before estimating score effects. Choose the backup game before testing.',
        'research/terminal-bench-checks.md'),
    '2026-12-28': ('Can starting scores guide training?',
        'In CAST, choosing the game with the biggest training gain left the agent below its starting performance in 6 of 10 decisions. Choosing the strongest starting game always picked Sokoban.',
        'The original 20 studies and four supplementary checks leave the benefit unknown. In a separate four-game Gym-V check, the entire 0.30 point edge over fixed Sokoban came from the fallback on one game.',
        'Reopen C2 when the leader changes across checkpoints on the same menu, every choice has comparable costs including selection, and independent tests remain unseen. The benefit is still unknown.',
        'research/curriculum-evidence.md'),
    '2026-12-27': ('When does a scoring change alter the winner?',
        'The retail audit kept the same winner across five complete submissions. A banking scoring revision changed the winner in a three-model group.',
        'Several banking changes shipped together, so a logging fix alone might explain the change. The web audit also found limits to using one review order for different goals.',
        'Look for repeat cases where a second check after ordinary review changes a paid acceptance decision. Staff effort alone does not establish demand.',
        'reports/decision-memo.md'),
    '2026-12-26': ('What can a simple baseline tell us?',
        'The first sessions assembled 30 papers and checked small synthetic experiments. Repeating the earlier scripts reproduced the key counts and choices.',
        'These checks establish that the calculations can be repeated. The same examples were available during development, so success on them cannot establish performance on new work.',
        'Compare simple methods under the same budget before trying adaptive selection. Keep fresh examples separate for confirmation.',
        'RESEARCH_PLAN.md')
}
days = {}
for name, kind in [('STATUS.md','Activity'),('DECISIONS.md','Decision')]:
    source = (root/name).read_text(encoding='utf-8-sig')
    year = re.search(r'\b20\d{2}\b',source)[0]
    for section in re.split(r'(?m)^## ',source)[1:]:
        heading, _, body = section.partition('\n')
        match = re.match(r'(\d{1,2} [A-Za-z]+)(?: (20\d\d))?|([0-9]{4}-\d\d-\d\d)',heading)
        if not match:
            print('Undated heading skipped',heading)
            continue
        if match[2]:
            year = match[2]
        key = match[3] or datetime.strptime(match[1]+' '+year,'%d %B %Y').date().isoformat()
        title = heading[match.end():].removeprefix(' IST').lstrip(' ·•–—-')
        days.setdefault(key,[]).append((kind,title,body.strip(),name))

def plain(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','').replace(chr(96),'')

nav, articles, reports = [], [], []
for i,key in enumerate(sorted(days,reverse=True)):
    records = days[key]
    stamp = date.fromisoformat(key).strftime('%d %B %Y')
    nav.append(f'<button data-day="{key}">{stamp}</button>')
    if key in briefs:
        title, finding, limit, action, link = briefs[key]
        notes = [('Finding',finding),('Evidence and limits',limit),('Next question',action)]
    else:
        title, link = records[0][1], records[0][3]
        notes = [(k,plain(b.split('\n\n')[0])) for k,t,b,n in records]
    assert (root/link).is_file()
    report = f'# {stamp} — {title}\n\n' + '\n\n'.join(f'## {k}\n{v}' for k,v in notes)
    report += f'\n\nSource in project folder — {link}\n\n## Daily record\n'
    cards = ''
    for kind,t,body,name in records:
        report += f'\n### {kind} · {t} ({name})\n\n{body}\n'
        cards += f'<details><summary><small>{kind}</small>{escape(t)}</summary><div class="body">{escape(plain(body))}</div><a href="../{name}">Open {name} ↗</a></details>'
    report = re.sub(r'\]\((?![a-z]+:|#|/)', '](../', report)
    reports.append(report)
    output(f'{key}.md', report)
    points = ''.join(f'<div><b>{escape(k)}</b><p>{escape(v)}</p></div>' for k,v in notes)
    articles.append(f'''<article id="d{key}" {"hidden" if i else ""}>
    <div class="line"><strong>{stamp} · IST</strong><a download href="{key}.md">Download day ↓</a></div>
    <h1>{escape(title)}</h1><section>{points}<a href="../{link}">Read the research ↗</a></section>
    <h2>Daily record <em>{len(records)}</em></h2>{cards}</article>''')
output('report.md', '# Frontier AI research · daily reports\n\n'+'\n---\n\n'.join(reports))
documents = {p for p in root.rglob('*.md') if p.resolve()==p and not any(
    x.startswith('.') or x in ('node_modules','__pycache__') for x in p.relative_to(root).parts)}
for p in list(documents):
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8-sig')):
        if ':' in link or not link.endswith(('.py','.ps1','.csv','.json','.jsonl')):
            continue
        file = (p.parent/link).resolve()
        if file.suffix in ('.json','.jsonl') and not file.is_relative_to(root/'experiments'):
            continue
        if file.is_relative_to(root) and file.is_file() and not any(x.startswith('.') for x in file.relative_to(root).parts):
            documents.add(file)
library = {}
for p in sorted(documents):
    source = p.read_text(encoding='utf-8-sig')
    library[p.relative_to(root).as_posix()] = render_doc(p,source) if p.suffix=='.md' else '<pre>'+escape(source)+'</pre>'
print(len(library),'reader files')
page = (here/'template.html').read_text(encoding='utf-8')
page = page.replace('/*library*/',json.dumps(library,ensure_ascii=False).replace('<',r'\u003c'))
exports = {f'{key}.md':text for key,text in zip(sorted(days,reverse=True),reports)}
exports['report.md'] = (here/'report.md').read_text(encoding='utf-8')
page = page.replace('/*reports*/',json.dumps(exports).replace('<',r'\u003c'))
page = page.replace('<!--dates-->',''.join(nav)).replace('<!--days-->',''.join(articles))
page = re.sub(r'href="\.\./([^"]+\.md)"',lambda m:'href="'+route(m[1])+'"',page)
output('index.html', page)
print(len(days),'days,',sum(map(len,days.values())),'records')
