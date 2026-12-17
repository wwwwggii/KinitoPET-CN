"""Report which translated sources were not found/applied in the scene tree."""
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from gdstr import decode_godot  # noqa: E402

m = {}
for bf in sorted(glob.glob('trans/merged/b*.json')):
    for it in json.load(open(bf, encoding='utf-8')):
        if it.get('dst'):
            m.setdefault(it['src'], []).append(it)

# decode all raw scene strings
raw_vals = set()
PROP = re.compile(r'^[A-Za-z_]+\s*=\s*"((?:[^"\\]|\\.)*)"', re.M)
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
for f in glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    for mm in PROP.finditer(s):
        raw_vals.add(decode_godot(mm.group(1)))
    for mm in STR.finditer(s):
        raw_vals.add(decode_godot(mm.group(1)))

missing = [k for k in m if k not in raw_vals]
print('translated', len(m), 'not found in raw:', len(missing))
for k in missing[:30]:
    print('  ', repr(k[:90]), m[k][0]['id'], m[k][0]['files'][:1])
