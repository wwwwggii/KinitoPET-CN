import glob
import re
import json

STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
PATH = re.compile(r'path = NodePath\("([^"]*):(bbcode_text|text)"\)')
VALUES = re.compile(r'"values": \[([\s\S]*?)\]\s*\}')

rows = []
for f in glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    for pm in PATH.finditer(s):
        vm = VALUES.search(s, pm.end())
        if not vm:
            continue
        for sm in STR.finditer(vm.group(1)):
            rows.append({'file': f.replace('\\', '/'), 'node': pm.group(1),
                         'prop': pm.group(2), 'raw': sm.group(1)})
print('values', len(rows), 'chars', sum(len(r['raw']) for r in rows))
import collections
c = collections.Counter(r['file'] for r in rows)
for k, v in c.most_common(12):
    print(v, k)
json.dump(rows, open('audit/anim_text_raw.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
