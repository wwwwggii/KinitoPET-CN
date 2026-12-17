"""Read Godot 3.3 RSCC-compressed .translation resources."""
import struct
import sys

import pyzstd

sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def load(path):
    b = open(path, 'rb').read()
    assert b[:4] == b'RSCC', b[:4]
    ver, big_endian, comp = struct.unpack_from('<III', b, 4)
    payload = b[16:]
    raw = pyzstd.decompress(payload) if comp == 0 else payload
    return ver, raw


def parse(raw):
    # Translation: u32 version, u32 locale_len, locale, u32 n, then key/msg pairs
    p = 0
    ver = struct.unpack_from('<I', raw, p)[0]
    p += 4
    n = struct.unpack_from('<I', raw, p)[0]
    p += 4
    loc = raw[p:p + n].decode('utf-8')
    p += n
    cnt = struct.unpack_from('<I', raw, p)[0]
    p += 4
    out = []
    for _ in range(cnt):
        kl = struct.unpack_from('<I', raw, p)[0]
        p += 4
        k = raw[p:p + kl].decode('utf-8')
        p += kl
        ml = struct.unpack_from('<I', raw, p)[0]
        p += 4
        m = raw[p:p + ml].decode('utf-8')
        p += ml
        out.append((k, m))
    return ver, loc, out


if __name__ == '__main__':
    ver, raw = load(sys.argv[1])
    print('rscc ver', ver, 'raw size', len(raw))
    v, loc, pairs = parse(raw)
    print('translation ver', v, 'locale', loc, 'pairs', len(pairs))
    for k, m in pairs:
        print(repr(k), '->', repr(m))
