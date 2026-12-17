"""Godot 3.x PCK (GDPC v1) reader/writer for KinitoPET 3.3.3.

Entry layout (pack version 1):
  u32 path_len | path bytes | pad to 4 | u64 offset | u64 size | 16 md5
Offsets are relative to the start of the pck block.
"""
import os
import struct
import hashlib

MAGIC = b"GDPC"
HEADER = 4 + 4 * 4 + 64 + 4  # magic, ver, major, minor, patch, reserved[16], count


def _align4(n):
    return (n + 3) & ~3


def read_pck(path):
    with open(path, "rb") as f:
        raw = f.read()
    if raw[:4] != MAGIC:
        raise ValueError("not a GDPC pack: %r" % raw[:4])
    version, major, minor, patch = struct.unpack_from("<IIII", raw, 4)
    if version != 1:
        raise ValueError("unsupported pack version %d" % version)
    base = 0
    off = 20 + 64
    (count,) = struct.unpack_from("<I", raw, off)
    off += 4
    entries = []
    for _ in range(count):
        (plen,) = struct.unpack_from("<I", raw, off)
        off += 4
        name = raw[off:off + plen].rstrip(b"\x00").decode("utf-8", "surrogateescape")
        off += _align4(plen)
        offset, size = struct.unpack_from("<QQ", raw, off)
        off += 16
        md5 = raw[off:off + 16]
        off += 16
        entries.append({"path": name, "offset": offset + base,
                        "size": size, "md5": md5})
    return {
        "version": (version, major, minor, patch),
        "header_len": HEADER,
        "entries": entries,
        "raw": raw,
    }


def extract(pck_path, out_dir, only=None):
    p = read_pck(pck_path)
    raw = p["raw"]
    written = 0
    for e in p["entries"]:
        rel = e["path"].replace("res://", "").rstrip("/")
        if only and not only(rel):
            continue
        dst = os.path.join(out_dir, rel)
        os.makedirs(os.path.dirname(dst) or out_dir, exist_ok=True)
        data = raw[e["offset"]:e["offset"] + e["size"]]
        with open(dst, "wb") as f:
            f.write(data)
        written += 1
    return p, written


def build(entries, out_path):
    """entries: list of (res_path, bytes). Writes a GDPC v1 pack."""
    entries = sorted(entries, key=lambda kv: kv[0])
    head = bytearray()
    head += MAGIC
    head += struct.pack("<IIII", 1, 3, 3, 3)
    head += b"\x00" * 64
    head += struct.pack("<I", len(entries))
    body = bytearray()
    data_start = None
    # two passes: size the index first
    index_len = len(head)
    for path, data in entries:
        b = path.encode("utf-8")
        index_len += 4 + _align4(len(b)) + 16 + 16
    cursor = index_len
    index = bytearray()
    for path, data in entries:
        b = path.encode("utf-8")
        index += struct.pack("<I", len(b))
        index += b + b"\x00" * (_align4(len(b)) - len(b))
        index += struct.pack("<QQ", cursor, len(data))
        index += hashlib.md5(data).digest()
        body += data
        pad = _align4(len(data)) - len(data)
        body += b"\x00" * pad
        cursor += len(data) + pad
    with open(out_path, "wb") as f:
        f.write(bytes(head) + bytes(index) + bytes(body))
    return out_path


if __name__ == "__main__":
    import sys
    p = read_pck(sys.argv[1])
    print(p["version"], len(p["entries"]))
    for e in p["entries"][:5]:
        print(e["path"], e["size"], e["offset"])
