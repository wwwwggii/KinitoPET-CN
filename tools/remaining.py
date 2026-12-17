"""Report remaining English prose in the CN build that we have not translated."""
import glob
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
CJK = re.compile(r'[一-鿿]')
WORDS = re.compile(r'[A-Za-z]{3,}')

rows = {}
for f in sorted(glob.glob('build/cn/**/*.tscn', recursive=True)):
    s = open(f, encoding='utf-8', errors='replace').read()
    rel = f.replace(os.sep, '/')
    for m in PROP.finditer(s):
        if m.group(1) in KEYS:
            t = decode_godot(m.group(2))
            if WORDS.search(t) and not CJK.search(t) and len(t.strip()) > 3:
                rows.setdefault(t, set()).add(rel)
    for pm in TRACK_PATH.finditer(s):
        vm = VALUES.search(s, pm.end())
        if not vm:
            continue
        for sm in STR.finditer(vm.group(1)):
            t = decode_godot(sm.group(1))
            if WORDS.search(t) and not CJK.search(t) and len(t.strip()) > 3:
                rows.setdefault(t, set()).add(rel)

print('untranslated English strings still in scenes:', len(rows))
tot = sum(len(k) for k in rows)
print('chars:', tot)
for k in sorted(rows, key=lambda k: -len(k))[:40]:
    print(len(k), '|', repr(k[:100]), '|', sorted(rows[k])[0].replace('build/cn/', '')[:40])
