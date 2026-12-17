import hashlib, io, os, re

p = 'release/KinitoPET.cn.pck'
h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
size = os.path.getsize(p)
r = 'release/README.md'
with io.open(r, 'r', encoding='utf-8') as f:
    s = f.read()
s = re.sub(r'SHA256: [0-9a-f]{64}', 'SHA256: ' + h, s)
s = re.sub(r'[0-9,]{11,} ', '{:,} '.format(size), s, count=1)
with io.open(r, 'w', encoding='utf-8', newline='') as f:
    f.write(s)
print(h, size)
d = open(p, 'rb').read()
print('old term hits', d.count('网络世界'.encode('utf-8')))
print('Web World hits', d.count(b'Web World'))
