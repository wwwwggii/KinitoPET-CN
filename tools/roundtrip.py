"""Verify the PCK writer reproduces the original pack byte-for-byte."""
import hashlib
import os
import struct
import sys

sys.path.insert(0, 'tools')
import pck  # noqa: E402

SRC = r'D:/Games/KinitoPET/KinitoPET/KinitoPET.pck'
p = pck.read_pck(SRC)
raw = p['raw']

ALIGN = 16
head = bytearray()
head += b'GDPC'
head += struct.pack('<IIII', 1, 3, 3, 3)
head += b'\x00' * 64
head += struct.pack('<I', len(p['entries']))

index_len = len(head)
for e in p['entries']:
    b = e['path'].encode('utf-8')
    index_len += 4 + ((len(b) + 3) & ~3) + 32

index = bytearray()
body = bytearray()
cursor = index_len
for e in p['entries']:
    b = e['path'].encode('utf-8')
    padded = (len(b) + 3) & ~3
    data = raw[e['offset']:e['offset'] + e['size']]
    index += struct.pack('<I', padded)
    index += b + b'\x00' * (padded - len(b))
    index += struct.pack('<QQ', cursor, len(data))
    index += hashlib.md5(data).digest()
    body += data
    pad = (-len(data)) % ALIGN
    body += b'\x00' * pad
    cursor += len(data) + pad

out = bytes(head) + bytes(index) + bytes(body)
print('orig size', len(raw), 'new size', len(out))
print('identical:', out == raw)
if out != raw:
    n = min(len(out), len(raw))
    for i in range(n):
        if out[i] != raw[i]:
            print('first diff at', i, raw[i - 40:i + 40], out[i - 40:i + 40])
            break
