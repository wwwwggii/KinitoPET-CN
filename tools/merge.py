"""Merge per-id translation maps into batch files and validate."""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from check_tr import check  # noqa: E402

os.makedirs('trans/merged', exist_ok=True)
allmap = {}
for f in sorted(glob.glob('trans/done/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    allmap.update(d)
print('merged translations:', len(allmap))

total = bad = missing = 0
problems = []
for bf in sorted(glob.glob('trans/batches/b*.json')):
    items = json.load(open(bf, encoding='utf-8'))
    out = []
    for it in items:
        total += 1
        dst = allmap.get(it['id'])
        if dst is None:
            missing += 1
            out.append(dict(it, dst=''))
            continue
        errs = check(it['src'], dst)
        if errs:
            bad += 1
            problems.append((it['id'], errs, it['src'], dst))
        out.append(dict(it, dst=dst))
    json.dump(out, open('trans/merged/' + os.path.basename(bf), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

print('total', total, 'missing', missing, 'invalid', bad)
for p in problems[:25]:
    print(p[0], '|', '; '.join(p[1]))
    print('   SRC', repr(p[2][:90]))
    print('   DST', repr(p[3][:90]))
