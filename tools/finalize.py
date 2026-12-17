import hashlib, io, os, re

OLD = '网络世界'
for p in ['tools/email_patch.py', 'tools/objective_patch.py', 'tools/tab_patch.py']:
    with io.open(p, 'r', encoding='utf-8') as f:
        s = f.read()
    n = s.count(OLD)
    if n:
        with io.open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(s.replace(OLD, 'Web World'))
    print(p, n)
