import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
s = open('lense/Lense.tscn', encoding='utf-8', errors='replace').read()
pat = re.compile(r'^([a-z_]+)\s*=\s*"((?:[^"\\]|\\.)*)"', re.M)
for m in pat.finditer(s):
    if len(m.group(2)) > 1:
        print(m.group(1), '=', repr(m.group(2))[:140])
print('--- nodes ---')
for m in re.finditer(r'\[node name="([^"]+)" type="(\w+)"', s):
    print(m.group(2), m.group(1))
