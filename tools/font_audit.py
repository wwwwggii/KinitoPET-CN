import glob
import os
import re

for f in sorted(glob.glob('raw/**/*.ttf', recursive=True) + glob.glob('raw/**/*.otf', recursive=True)):
    print(os.path.getsize(f), f.replace(os.sep, '/'))

print('--- font resources (tres) ---')
for f in glob.glob('raw/**/*.tres', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    if 'DynamicFont' in s:
        print('==', f.replace(os.sep, '/'))
        print(s[:400])

print('--- DynamicFontData ext_resources in tscn ---')
seen = {}
for f in glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'\[ext_resource path="([^"]+)" type="DynamicFontData" id=(\d+)\]', s):
        seen.setdefault(m.group(1), set()).add(f.replace(os.sep, '/'))
for k, v in sorted(seen.items()):
    print(k, len(v))
