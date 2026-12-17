import glob
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from script_prose import script_bodies  # noqa

# Where are [Term], [34], [yes], [island] etc. substituted?
keys = ['Term', 'term', 'TERM', 'yes', 'no', 'island', 'forest', 'field',
        'tornado', '34', '5', '10.99', 'FINISH', 'name']
for f in sorted(glob.glob('raw/**/*.tscn', recursive=True)):
    for sid, body in script_bodies(f):
        for k in keys:
            pat = r'\[%s\]' % re.escape(k)
            if re.search(pat, body):
                for m in re.finditer(r'.{0,90}' + pat + r'.{0,90}', body):
                    print(f.replace('\\', '/'), 'sub', sid, '|', m.group(0).replace('\n', '\\n')[:190])
