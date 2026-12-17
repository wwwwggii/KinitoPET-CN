import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
path, sid = sys.argv[1], sys.argv[2]
s = open(path, encoding='utf-8', errors='replace').read()
i = s.index('[sub_resource type="GDScript" id=%s]' % sid)
start = s.index('script/source = "', i) + len('script/source = "')
# find closing quote not preceded by backslash
j = start
while True:
    j = s.index('"', j)
    if s[j - 1] != '\\':
        break
    j += 1
body = s[start:j]
sys.stdout.write(body.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t'))
