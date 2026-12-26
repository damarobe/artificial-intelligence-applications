#!/usr/bin/env python3
"""Check that every tutorial in metadata/tutorials.json is installed and linked."""
import json, pathlib, hashlib, sys
root=pathlib.Path(__file__).resolve().parents[1]
meta=json.loads((root/'metadata'/'tutorials.json').read_text(encoding='utf8'))
errors=[]
for item in meta['tutorials']:
    slug=item['slug']
    html=root/'docs'/'tutorials'/'apps'/slug/'index.html'
    wrapper=root/'docs'/'tutorials'/f'{slug}.md'
    lecture=root/'docs'/'lectures'/f'{item["lectureslug"]}.md'
    for f in (html,wrapper,lecture):
        if not f.exists(): errors.append('Missing: '+str(f))
    if html.exists() and hashlib.sha256(html.read_bytes()).hexdigest()!=item['sha256']:
        errors.append('Tutorial HTML modified: '+slug)
    if wrapper.exists() and f'apps/{slug}/index.html' not in wrapper.read_text(encoding='utf8'):
        errors.append('Missing launch link in wrapper: '+slug)
    if lecture.exists() and f'../../tutorials/apps/{slug}/index.html' not in lecture.read_text(encoding='utf8'):
        errors.append('Missing direct lecture link: '+slug)
assert meta['tutorial_count']==len(meta['tutorials'])
if errors:
    print('\n'.join(errors),file=sys.stderr);sys.exit(1)
print(f'Validated {len(meta["tutorials"])} tutorial HTML files, overviews, links and original content digests.')
