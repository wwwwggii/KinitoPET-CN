import hashlib
import struct
import sys

sys.path.insert(0, 'tools')
import pck  # noqa: E402

SRC = r'D:/Games/KinitoPET/KinitoPET/KinitoPET.pck'
p = pck.read_pck(SRC)
raw = p['raw']
ents = p['entries']

bad = [e for e in ents if hashlib.md5(raw[e['offset']:e['offset'] + e['size']]).digest() != e['md5']]
print('md5 mismatches:', len(bad), [b['path'] for b in bad[:3]])

s = sorted(ents, key=lambda e: e['offset'])
gaps = {}
for a, b in zip(s, s[1:]):
    g = b['offset'] - (a['offset'] + a['size'])
    gaps[g] = gaps.get(g, 0) + 1
print('gap histogram:', sorted(gaps.items())[:20])
print('min offset', s[0]['offset'], 'first path', s[0]['path'])
print('last end', s[-1]['offset'] + s[-1]['size'], 'file', len(raw))

# index length as parsed
print('parsed index end = 88 +', sum(4 + ((len(e['path'].encode()) + 3) & ~3) + 32 for e in ents))
# are there 4 extra bytes between index and data?
idx_end = 88 + sum(4 + ((len(e['path'].encode()) + 3) & ~3) + 32 for e in ents)
print('bytes at idx_end..+8', raw[idx_end:idx_end + 8])
