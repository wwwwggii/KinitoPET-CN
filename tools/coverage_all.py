"""Whole-project coverage: which original translatable strings are still English."""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from gdstr import decode_godot  # noqa: E402

PROP = re.compile(r'^([A-Za-z_]+)\s*=\s*"((?:[^"\\]|\\.)*)"', re.M)
PATH = re.compile(r'path = NodePath\("([^"]*):(bbcode_text|text)"\)')
VALS = re.compile(r'"values": \[([\s\S]*?)\]\s*\}')
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
KEYS = {'text', 'bbcode_text', 'placeholder_text', 'dialog_text'}
CJK = re.compile(r'[一-鿿]')
WORDS = re.compile(r'[A-Za-z]{3,}')


def collect(root):
    out = {}
    for f in glob.glob(os.path.join(root, '**', '*.tscn'), recursive=True):
        s = open(f, encoding='utf-8', errors='replace').read()
        rel = f.replace(os.sep, '/').replace(root + '/', '')
        for m in PROP.finditer(s):
            if m.group(1) in KEYS:
                t = decode_godot(m.group(2))
                if WORDS.search(t) and len(t.strip()) > 3:
                    out.setdefault(t, set()).add(rel)
        for pm in PATH.finditer(s):
            vm = VALS.search(s, pm.end())
            if not vm:
                continue
            for sm in STR.finditer(vm.group(1)):
                t = decode_godot(sm.group(1))
                if WORDS.search(t) and len(t.strip()) > 3:
                    out.setdefault(t, set()).add(rel)
    return out


orig = collect('raw')
cn = collect('build/cn')
still = {k: v for k, v in orig.items() if k in cn}
print('original translatable strings: %d' % len(orig))
print('still present verbatim in CN: %d  (%d chars)' % (
    len(still), sum(len(k) for k in still)))
for k in sorted(still, key=lambda k: -len(k))[:25]:
    print('  %4d %s | %s' % (len(k), repr(k[:80]), sorted(still[k])[0][:45]))
