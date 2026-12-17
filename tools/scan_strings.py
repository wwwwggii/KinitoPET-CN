import glob
import re
import json

STR = re.compile(r'"((?:[^"\\]|\\.)*)"')

rows = []
for f in glob.glob('decomp/**/*.gd', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    for m in STR.finditer(s):
        v = m.group(1)
        if len(v) > 18 and ' ' in v:
            rows.append((f.replace('\\', '/'), len(v), v))
rows.sort(key=lambda r: -r[1])
print(len(rows))
for r in rows[:30]:
    print(r[0], r[1], r[2][:110].replace('\n', ' '))
json.dump(rows, open('audit/gd_strings_long.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
