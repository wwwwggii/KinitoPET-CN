import glob
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from gdstr import decode_godot  # noqa: E402

tr = {}
for bf in sorted(glob.glob('trans/merged/b*.json')):
    for it in json.load(open(bf, encoding='utf-8')):
        if it.get('dst'):
            tr[it['src']] = it['dst']

PROP = re.compile(r'^([A-Za-z_]+)(\s*=\s*)"((?:[^"\\]|\\.)*)"', re.M)
TRACK_PATH = re.compile(r'path = NodePath\("([^"]*):(bbcode_text|text)"\)')
VALUES = re.compile(r'"values": \[([\s\S]*?)\]\s*\}')
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
KEYS = {'text', 'bbcode_text', 'placeholder_text', 'dialog_text'}

prop_hits = 0
anim_hits = 0
anim_skipped = 0
not_found = []
for f in glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    for m in PROP.finditer(s):
        if m.group(1) in KEYS:
            if decode_godot(m.group(3)) in tr:
                prop_hits += 1
    for pm in TRACK_PATH.finditer(s):
        vm = VALUES.search(s, pm.end())
        if not vm:
            continue
        between = s[pm.end():vm.start()]
        if 'path = NodePath' in between:
            anim_skipped += 1
            continue
        for sm in STR.finditer(vm.group(1)):
            if decode_godot(sm.group(1)) in tr:
                anim_hits += 1

print('prop hits', prop_hits, 'anim hits', anim_hits, 'anim skipped blocks', anim_skipped)

# which translated strings never hit?
found = set()
for f in glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    for m in PROP.finditer(s):
        if m.group(1) in KEYS:
            found.add(decode_godot(m.group(3)))
    for pm in TRACK_PATH.finditer(s):
        vm = VALUES.search(s, pm.end())
        if not vm:
            continue
        for sm in STR.finditer(vm.group(1)):
            found.add(decode_godot(sm.group(1)))
miss = [k for k in tr if k not in found]
print('translated not in extractable positions:', len(miss))
for k in miss[:20]:
    print('   ', repr(k[:80]))
