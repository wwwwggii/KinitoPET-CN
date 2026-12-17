import json
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
uniq = json.load(open('audit/uniq.json', encoding='utf-8'))
by = defaultdict(lambda: [0, 0])
for u in uniq:
    for f in u['files']:
        by[f][0] += 1
        by[f][1] += len(u['text'])
rows = sorted(by.items(), key=lambda kv: -kv[1][1])
print('unique strings per file (top):')
for f, (n, c) in rows[:40]:
    print('%6d chars %4d strs  %s' % (c, n, f.replace('raw/', '')))
print('total files', len(rows))
