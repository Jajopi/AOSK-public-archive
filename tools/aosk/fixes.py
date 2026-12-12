"""Hotfixes for the ZAO collection (fixes/zao.yaml): problems the Overleaf sources lack or mislabel,
taken from the problem PDFs on the AO website. Each entry should be removed once fixed in Overleaf."""
import re
from dataclasses import replace
from pathlib import Path

import yaml

from .layouts import Problem


def key(p) -> str:
    """'2022 DK SŠ Ú2' – how fixes/zao.yaml and tools/tags.yaml name a problem."""
    return '%d %s %s %s' % (p.year, p.round, p.category, p.label)


def parse_key(k: str):
    y, rnd, cat, label = k.split()
    return int(y), rnd, cat, label


def _number(label):
    m = re.search(r'\d+(\.\d+)?', label)
    return float(m.group(0)) if m else 0


def _retitle(title, label):
    # problems without a name are shown as "Úloha N" – N must follow the new number
    return 'Úloha %s' % label[1:] if re.fullmatch(r'Úloha [\d.]+', title) else title


def apply(problems: list, fixes_dir: Path, notes: list) -> list:
    path = fixes_dir / 'zao.yaml'
    if not path.exists():
        return problems
    data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    by_key = lambda: {key(p): p for p in problems}

    for e in data.get('relabel') or []:
        p = next((q for q in problems if key(q) == e['problem'] and q.title == e['title']
                  and e.get('source', '') in q.src), None)
        if not p:
            notes.append('fixes: relabel %s „%s“ – problem not found (fixed in Overleaf?)' % (e['problem'], e['title']))
            continue
        p.label = e['label']
        p.round = e.get('round', p.round)
        p.order = int(_number(p.label))
        p.title = _retitle(p.title, p.label)

    for e in data.get('reused') or []:
        have = by_key()
        if e['problem'] in have:
            notes.append('fixes: reused %s already exists in the sources – remove the entry' % e['problem'])
            continue
        twin = have.get(e['same_as'])
        if not twin:
            notes.append('fixes: reused %s – %s not found' % (e['problem'], e['same_as']))
            continue
        y, rnd, cat, label = parse_key(e['problem'])
        problems.append(replace(twin, year=y, round=rnd, category=cat, label=label, order=int(_number(label)),
                                title=_retitle(twin.title, label), topics=list(twin.topics)))

    for e in data.get('new') or []:
        if e['problem'] in by_key():
            notes.append('fixes: new %s already exists in the sources – remove the entry' % e['problem'])
            continue
        y, rnd, cat, label = parse_key(e['problem'])
        f = fixes_dir / 'problems' / e['file']
        problems.append(Problem(y, rnd, cat, e.get('type', 'teoria'), int(_number(label)), e['title'],
                                f.read_text(encoding='utf-8'), '', str(f.relative_to(fixes_dir.parent)), [f.parent],
                                collection='ZAO', label=label))

    for e in data.get('replace') or []:      # text in the statements / solutions (dead links…)
        hit = [p for p in problems if e['old'] in p.statement or e['old'] in p.solution]
        for p in hit:
            p.statement, p.solution = (t.replace(e['old'], e['new']) for t in (p.statement, p.solution))
        if not hit:
            notes.append('fixes: replace „%s“ – text not found (fixed in Overleaf?)' % e['old'])

    problems.sort(key=lambda p: (p.year, p.round, p.category, _number(p.label)))
    return problems
