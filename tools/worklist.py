"""Build the translation worklist with classification.

Output: work/trans/worklist.json  [{id, src, files, kind, prop}]
"""
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from gdstr import decode_godot  # noqa: E402

PROP = re.compile(r'^([A-Za-z_]+)\s*=\s*"((?:[^"\\]|\\.)*)"', re.M)
TRACK_PATH = re.compile(r'path = NodePath\("([^"]*):(bbcode_text|text)"\)')
VALUES = re.compile(r'"values": \[([\s\S]*?)\]\s*\}')
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
KEYS = {'text', 'bbcode_text', 'placeholder_text', 'dialog_text'}

BOX = set('─│┌┐└┘├┤┬┴┼═║╔╗╚╝╠╣╦╩╬░▒▓█▄▀■□▪▫●○◆◇★☆▲△▼▽◄►')
TECH = re.compile(r'(res://|user://|\.exe|\.png|\.dll|\.bat|\.vbs|\.wav|\.ogg|/root/|\\\\|[A-Za-z]:\\)')

records = {}
order = []


def add(src, kind, prop, f):
    if src not in records:
        records[src] = {'src': src, 'kind': kind, 'prop': prop, 'files': []}
        order.append(src)
    if f not in records[src]['files']:
        records[src]['files'].append(f)


for f in sorted(glob.glob('raw/**/*.tscn', recursive=True)):
    s = open(f, encoding='utf-8', errors='replace').read()
    rel = f.replace(os.sep, '/')
    for m in PROP.finditer(s):
        if m.group(1) in KEYS:
            add(decode_godot(m.group(2)), 'prop', m.group(1), rel)
    for pm in TRACK_PATH.finditer(s):
        vm = VALUES.search(s, pm.end())
        if not vm:
            continue
        for sm in STR.finditer(vm.group(1)):
            add(decode_godot(sm.group(1)), 'anim', pm.group(2), rel)


def classify(t):
    st = t.strip()
    if not st:
        return 'empty'
    if len(st) <= 1:
        return 'tiny'
    if any(c in BOX for c in t):
        return 'art'
    if TECH.search(t):
        return 'tech'
    letters = sum(1 for c in t if c.isalpha())
    if letters < 2:
        return 'noletters'
    if re.fullmatch(r'[A-Za-z0-9+/=]{40,}', st):
        return 'blob'
    if not re.search(r'[A-Za-z]{2,}', t):
        return 'noletters'
    return 'prose'


rows = []
for i, src in enumerate(order):
    r = records[src]
    cls = classify(src)
    rows.append({'id': 's%04d' % i, 'src': src, 'kind': r['kind'],
                 'prop': r['prop'], 'files': r['files'], 'cls': cls,
                 'len': len(src), 'lines': src.count('\n') + 1})

json.dump(rows, open('trans/worklist.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

import collections
c = collections.Counter(r['cls'] for r in rows)
print(c)
prose = [r for r in rows if r['cls'] == 'prose']
print('prose', len(prose), 'chars', sum(r['len'] for r in prose),
      'lines', sum(r['lines'] for r in prose))
for cls in ('tech', 'art', 'blob', 'noletters', 'tiny'):
    ex = [r['src'] for r in rows if r['cls'] == cls][:6]
    print('--', cls, len([r for r in rows if r['cls'] == cls]))
    for e in ex:
        print('     ', repr(e[:70]))
