"""Dump the #US (user string) heap of KinitoPET.dll properly."""
import struct
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
path = 'raw/.mono/assemblies/Release/KinitoPET.dll'
d = open(path, 'rb').read()

# PE -> CLI header
pe = struct.unpack_from('<I', d, 0x3C)[0]
assert d[pe:pe + 4] == b'PE\x00\x00'
nsec = struct.unpack_from('<H', d, pe + 6)[0]
opt_size = struct.unpack_from('<H', d, pe + 20)[0]
opt = pe + 24
magic = struct.unpack_from('<H', d, opt)[0]
dd = opt + (96 if magic == 0x10B else 112)
cli_rva, cli_size = struct.unpack_from('<II', d, dd + 14 * 8)

sections = []
so = opt + opt_size
for i in range(nsec):
    p = so + i * 40
    name = d[p:p + 8].rstrip(b'\x00').decode()
    vsize, vaddr, rsize, raddr = struct.unpack_from('<IIII', d, p + 8)
    sections.append((name, vaddr, vsize, raddr, rsize))


def rva2off(rva):
    for name, vaddr, vsize, raddr, rsize in sections:
        if vaddr <= rva < vaddr + max(vsize, rsize):
            return raddr + (rva - vaddr)
    raise ValueError(hex(rva))


cli = rva2off(cli_rva)
meta_rva, meta_size = struct.unpack_from('<II', d, cli + 8)
meta = rva2off(meta_rva)
ver_len = struct.unpack_from('<I', d, meta + 12)[0]
p = meta + 16 + ver_len
p += 2  # flags
nstreams = struct.unpack_from('<H', d, p)[0]
p += 2
streams = {}
for _ in range(nstreams):
    off, size = struct.unpack_from('<II', d, p)
    p += 8
    end = d.index(b'\x00', p)
    name = d[p:end].decode()
    p = (end + 4) & ~3
    streams[name] = (meta + off, size)
print('streams', {k: v[1] for k, v in streams.items()})

us_off, us_size = streams['#US']
heap = d[us_off:us_off + us_size]
i = 1
out = []
while i < len(heap):
    b = heap[i]
    if b & 0x80 == 0:
        ln, i2 = b, i + 1
    elif b & 0xC0 == 0x80:
        ln, i2 = ((b & 0x3F) << 8) | heap[i + 1], i + 2
    else:
        ln = ((b & 0x1F) << 24) | (heap[i + 1] << 16) | (heap[i + 2] << 8) | heap[i + 3]
        i2 = i + 4
    if ln == 0:
        i = i2
        continue
    raw = heap[i2:i2 + ln]
    if raw:
        try:
            s = raw.decode('utf-16-le').rstrip('\x00')
        except UnicodeDecodeError:
            s = repr(raw)
        out.append(s)
    i = i2 + ln
print('user strings:', len(out))
for s in out:
    print(repr(s))
