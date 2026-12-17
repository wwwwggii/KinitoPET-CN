import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
import pck  # noqa: E402

p = pck.read_pck(r'D:/Games/KinitoPET/KinitoPET/KinitoPET.pck')
ents = p['entries']
print('file size', os.path.getsize(r'D:/Games/KinitoPET/KinitoPET/KinitoPET.pck'))
print('min off', min(e['offset'] for e in ents), 'max end', max(e['offset'] + e['size'] for e in ents))
print('header+index approx', p['header_len'] + sum(4 + ((len(e['path'].encode()) + 3) & ~3) + 32 for e in ents))
print('first 3 offsets', [e['offset'] for e in ents[:3]])

rows = json.load(open('audit/anim_text_raw.json', encoding='utf-8'))
uniq = {}
for r in rows:
    if len(r['raw']) > 2:
        uniq[r['raw']] = uniq.get(r['raw'], 0) + 1
print('anim uniq', len(uniq), 'chars', sum(len(k) for k in uniq))
rows2 = json.load(open('audit/tscn_text.json', encoding='utf-8'))
u2 = {}
for r in rows2:
    if len(r['text']) > 2:
        u2[r['text']] = u2.get(r['text'], 0) + 1
print('tscn uniq', len(u2), 'chars', sum(len(k) for k in u2))
json.dump(sorted(uniq.items(), key=lambda kv: -kv[1])[:20], open('audit/_top_anim.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
for k, v in sorted(uniq.items(), key=lambda kv: -kv[1])[:15]:
    print(v, repr(k[:70]))
