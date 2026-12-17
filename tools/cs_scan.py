import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
pat = re.compile(r'"((?:[^"\\]|\\.){4,})"')
for f in sorted(glob.glob('raw/**/*.cs', recursive=True)):
    s = open(f, encoding='utf-8', errors='replace').read()
    hits = [m.group(1) for m in pat.finditer(s) if re.search(r'[A-Za-z]{3,}', m.group(1))]
    print('==', f.replace(os.sep, '/'), len(s), 'chars,', len(hits), 'strings')
    for h in hits[:12]:
        print('    ', repr(h[:100]))
