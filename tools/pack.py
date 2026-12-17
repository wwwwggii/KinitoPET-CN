"""Rebuild a Godot 3.3.3 GDPC v1 pack from a directory tree.

Files are sorted by res:// path (pack order is by path, offsets assigned
sequentially with 16-byte alignment, matching Godot's own packer).
"""
import hashlib
import os
import struct
import sys

ALIGN = 16


def _pad4(n):
    return (n + 3) & ~3


def collect(root):
    items = []
    for dirpath, _dirnames, filenames in os.walk(root):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace(os.sep, '/')
            items.append(('res://' + rel, full))
    items.sort(key=lambda kv: kv[0])
    return items


def build(root, out_path, version=(1, 3, 3, 3)):
    items = collect(root)
    head = bytearray()
    head += b'GDPC'
    head += struct.pack('<IIII', *version)
    head += b'\x00' * 64
    head += struct.pack('<I', len(items))

    index_len = len(head) + sum(4 + _pad4(len(p.encode())) + 32 for p, _ in items)
    index_len = _pad4(index_len)
    # pad index so first data offset is 16-aligned
    index_len = (index_len + ALIGN - 1) // ALIGN * ALIGN

    index = bytearray()
    body = bytearray()
    cursor = index_len
    for path, full in items:
        b = path.encode('utf-8')
        data = open(full, 'rb').read()
        padded = _pad4(len(b))
        index += struct.pack('<I', padded)
        index += b + b'\x00' * (padded - len(b))
        index += struct.pack('<QQ', cursor, len(data))
        index += hashlib.md5(data).digest()
        body += data
        pad = (-len(data)) % ALIGN
        body += b'\x00' * pad
        cursor += len(data) + pad

    index += b'\x00' * (index_len - len(head) - len(index))
    with open(out_path, 'wb') as f:
        f.write(bytes(head))
        f.write(bytes(index))
        f.write(bytes(body))
    return len(items), index_len


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    n, idx = build(src, dst)
    print('packed %d files -> %s (index %d, size %d)' % (n, dst, idx, os.path.getsize(dst)))
