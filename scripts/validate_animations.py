#!/usr/bin/env python3
"""Verify 20 animation films remain unmodified and are linked from the course wiki."""
from pathlib import Path
import hashlib, json, sys
root=Path(__file__).resolve().parents[1]
meta=json.loads((root/'metadata'/'animations.json').read_text(encoding='utf8'))
errors=[]
for a in meta['animations']:
    slug=a['slug']
    page=root/'docs'/'animations'/f'{slug}.md'
    film=root/'docs'/'animations'/'apps'/slug/'index.html'
    lecture_meta=json.loads((root/'metadata'/'lectures.json').read_text(encoding='utf8'))
    for path in (page,film):
        if not path.exists(): errors.append('Missing: '+str(path))
    if film.exists() and hashlib.sha256(film.read_bytes()).hexdigest()!=a['sha256']:
        errors.append('Film changed: '+slug)
    if page.exists() and f'apps/{slug}/index.html' not in page.read_text(encoding='utf8'):
        errors.append('No film launch: '+slug)
    for number in [a['primary_lecture']]+a['related_lectures']:
        lm=next(l for l in lecture_meta if l['number']==number)
        lec=root/'docs'/'lectures'/f'{lm["slug"]}.md'
        if f'../animations/{slug}.md' not in lec.read_text(encoding='utf8'):
            errors.append(f'Lecture {number} lacks animation {slug}')
    for concept in a['concepts']:
        cp=root/'docs'/'concepts'/f'{concept}.md'
        if cp.exists() and f'../animations/{slug}.md' not in cp.read_text(encoding='utf8'):
            errors.append(f'Concept {concept} lacks animation {slug}')
    for tut in a['tutorials']:
        tp=root/'docs'/'tutorials'/f'{tut}.md'
        if tp.exists() and f'../animations/{slug}.md' not in tp.read_text(encoding='utf8'):
            errors.append(f'Tutorial {tut} lacks animation {slug}')
assert meta['count']==len(meta['animations'])==20
hub=(root/'docs'/'animations'/'index.md').read_text(encoding='utf8')
for a in meta['animations']:
    if f'({a["slug"]}.md)' not in hub:
        errors.append('Hub lacks film: '+a['slug'])
if errors:
    print('\n'.join(errors),file=sys.stderr)
    sys.exit(1)
print('Validated all 20 films (original hashes), their lecture/concept/tutorial links and animation hub.')
