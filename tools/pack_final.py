"""Pack the CN tree, verify integrity, and emit a deterministic SHA256 of the pck."""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
import pack  # noqa: E402
import pck  # noqa: E402

SRC = r'D:/Games/KinitoPET/KinitoPET/KinitoPET.pck'
OUT = 'build/KinitoPET.cn.pck'

n, idx = pack.build('build/cn', OUT)
size = os.path.getsize(OUT)
print('packed %d files -> %s (%.1f MB)' % (n, OUT, size / 1e6))

orig = pck.read_pck(SRC)
new = pck.read_pck(OUT)
o = {e['path']: e for e in orig['entries']}
nw = {e['path']: e for e in new['entries']}
print('paths identical:', set(o) == set(nw))
print('added:', sorted(set(nw) - set(o)))
print('missing:', sorted(set(o) - set(nw)))
changed = [p for p in o if p in nw and o[p]['md5'] != nw[p]['md5']]
print('changed entries:', len(changed))

raw = new['raw']
bad = [e['path'] for e in new['entries']
       if hashlib.md5(raw[e['offset']:e['offset'] + e['size']]).digest() != e['md5']]
print('md5 mismatches in new pack:', len(bad))

h = hashlib.sha256()
with open(OUT, 'rb') as f:
    for chunk in iter(lambda: f.read(1 << 20), b''):
        h.update(chunk)
print('sha256:', h.hexdigest())
