"""Split prose worklist into paragraphs (runs of non-empty lines)."""
import json
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
rows = json.load(open('trans/worklist.json', encoding='utf-8'))
prose = [r for r in rows if r['cls'] == 'prose']

paras = {}
for r in prose:
    lines = r['src'].split('\n')
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        block = lines[i:j]
        key = '\n'.join(block)
        p = paras.setdefault(key, {'text': key, 'nlines': len(block), 'uses': 0})
        p['uses'] += 1
        i = j

print('paragraphs', len(paras), 'chars', sum(len(k) for k in paras),
      'uses', sum(p['uses'] for p in paras.values()))
multi = [p for p in paras.values() if p['nlines'] > 1]
print('multi-line paragraphs', len(multi))
print('line counts', Counter(p['nlines'] for p in paras.values()).most_common(10))

out = sorted(paras.values(), key=lambda p: (-p['nlines'], p['text']))
json.dump(out, open('trans/paragraphs.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# tag inventory
import re
tags = Counter()
for p in paras:
    for m in re.finditer(r'\[[^\]\n]{1,20}\]', p):
        tags[m.group(0)] += 1
print('bbcode tags:', tags.most_common(30))
ph = Counter(re.findall(r'\[[a-z_]+\]|\{[^}]{1,40}\}', ' '.join(paras)))
print('placeholders:', [t for t in ph.items() if t[1] > 1][:20])
