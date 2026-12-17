import glob, io, json

OLD = ['网络世界', '网页世界', '网站世界']
NEW = 'Web World'
total = 0
for p in sorted(glob.glob('trans/done/*.json')):
    with io.open(p, 'r', encoding='utf-8') as f:
        s = f.read()
    n = 0
    for o in OLD:
        n += s.count(o)
        s = s.replace(o, NEW)
    if n:
        json.loads(s)
        with io.open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(s)
        print(p, n)
        total += n
print('total replaced', total)
