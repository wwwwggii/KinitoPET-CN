"""Minimal TrueType/OpenType cmap reader: reports CJK coverage."""
import struct
import sys


def read_cmap(path):
    d = open(path, 'rb').read()
    if d[:4] == b'ttcf':
        off0 = struct.unpack('>I', d[12:16])[0]
        d = d[off0:]
    ntab = struct.unpack('>H', d[4:6])[0]
    tables = {}
    for i in range(ntab):
        off = 12 + i * 16
        t, chk, o, ln = struct.unpack('>4sIII', d[off:off + 16])
        tables[t.decode('latin1')] = (o, ln)
    if 'cmap' not in tables:
        return set()
    base = tables['cmap'][0]
    n = struct.unpack('>H', d[base + 2:base + 4])[0]
    best = None
    for i in range(n):
        p = base + 4 + i * 8
        pid, eid, off = struct.unpack('>HHI', d[p:p + 8])
        fmt = struct.unpack('>H', d[base + off:base + off + 2])[0]
        if fmt == 12:
            best = (base + off, 12)
        elif fmt == 4 and best is None:
            best = (base + off, 4)
    if not best:
        return set()
    sub, fmt = best
    cps = set()
    if fmt == 4:
        segx2 = struct.unpack('>H', d[sub + 6:sub + 8])[0]
        seg = segx2 // 2
        ends = struct.unpack('>%dH' % seg, d[sub + 14:sub + 14 + segx2])
        starts = struct.unpack('>%dH' % seg, d[sub + 16 + segx2:sub + 16 + segx2 * 2])
        for a, b in zip(starts, ends):
            if a == 0xFFFF:
                continue
            cps.update(range(a, min(b, 0xFFFE) + 1))
    else:
        ngroups = struct.unpack('>I', d[sub + 12:sub + 16])[0]
        for i in range(ngroups):
            p = sub + 16 + i * 12
            a, b, g = struct.unpack('>III', d[p:p + 12])
            cps.update(range(a, min(b, a + 65535) + 1))
    return cps


SAMPLE = list(range(0x4E00, 0x9FA6, 61))
PUNCT = [0x3002, 0xFF0C, 0xFF01, 0xFF1F, 0x201C, 0x201D, 0x3010, 0x3011]


def report(path):
    cps = read_cmap(path)
    hit = sum(1 for c in SAMPLE if c in cps)
    p = sum(1 for c in PUNCT if c in cps)
    return len(cps), hit, len(SAMPLE), p


if __name__ == '__main__':
    for p in sys.argv[1:]:
        try:
            n, hit, want, pu = report(p)
            print('%-58s glyphs=%6d cjk=%3d/%d punct=%d/8' % (p, n, hit, want, pu))
        except Exception as e:
            print(p, 'ERR', e)
