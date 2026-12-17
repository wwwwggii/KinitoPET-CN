"""Emit translation batches from the worklist, preserving line counts.

Priority order (per the guide): P0 dialogue/web, P1 UI, P2 credits/legal.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

rows = json.load(open('trans/worklist.json', encoding='utf-8'))
prose = [r for r in rows if r['cls'] == 'prose']


def priority(r):
    f = r['files'][0] if r['files'] else ''
    if 'Application001' in f:
        return 0
    if 'Application005' in f:
        return 1
    if 'Application003' in f or 'End_Demo' in f:
        return 2
    if 'Application029' in f or 'Application030' in f or 'Application026' in f:
        return 3
    if 'Application000' in f or 'Application0' in f:
        return 4
    return 5


prose.sort(key=lambda r: (priority(r), r['len'], r['id']))

os.makedirs('trans/batches', exist_ok=True)
BATCH = 90
n = 0
for b in range(0, len(prose), BATCH):
    chunk = prose[b:b + BATCH]
    items = []
    for r in chunk:
        items.append({'id': r['id'], 'lines': r['lines'], 'len': r['len'],
                      'files': r['files'][:2], 'src': r['src']})
    path = 'trans/batches/b%02d.json' % n
    json.dump(items, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n += 1

print('batches', n, 'items', len(prose))
tot = 0
for b in range(n):
    items = json.load(open('trans/batches/b%02d.json' % b, encoding='utf-8'))
    c = sum(i['len'] for i in items)
    tot += c
    print('b%02d' % b, len(items), 'strings', c, 'chars',
          items[0]['files'][0].replace('raw/', '')[:40])
print('total chars', tot)
