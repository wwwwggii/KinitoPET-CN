"""Build the translatable-string inventory from scene files.

Sources:
  - property assignments (text / bbcode_text / placeholder_text ...)
  - animation track values targeting :text / :bbcode_text
Filters out obvious non-prose (pure symbols, debug paths, single letters).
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

items = []  # dicts: file, kind, ctx, text
for f in sorted(glob.glob('raw/**/*.tscn', recursive=True)):
    s = open(f, encoding='utf-8', errors='replace').read()
    rel = f.replace(os.sep, '/')
    for m in PROP.finditer(s):
        if m.group(1) in KEYS:
            items.append({'file': rel, 'kind': 'prop', 'key': m.group(1),
                          'text': decode_godot(m.group(2))})
    for pm in TRACK_PATH.finditer(s):
        vm = VALUES.search(s, pm.end())
        if not vm:
            continue
        for sm in STR.finditer(vm.group(1)):
            items.append({'file': rel, 'kind': 'anim', 'key': pm.group(2),
                          'node': pm.group(1), 'text': decode_godot(sm.group(1))})

JUNK = re.compile(r'^[\s\W_0-9a-zA-Z]{0,2}$')


def is_text(t):
    t = t.strip()
    if not t:
        return False
    if len(t) <= 1:
        return False
    if not re.search(r'[A-Za-z]{2,}', t):
        return False
    return True


uniq = {}
for it in items:
    if is_text(it['text']):
        uniq.setdefault(it['text'], []).append(it)

print('items', len(items), 'unique prose', len(uniq))
print('chars (unique)', sum(len(k) for k in uniq))
print('chars (all occurrences)', sum(len(i['text']) for i in items if is_text(i['text'])))
long = sorted(uniq, key=lambda k: -len(k))[:5]
for k in long:
    print(len(k), repr(k[:60]))

json.dump([{'text': k, 'count': len(v),
            'files': sorted({x['file'] for x in v})[:4]} for k, v in uniq.items()],
          open('audit/uniq.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
