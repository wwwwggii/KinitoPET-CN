"""Extract the email table from Tab.tscn's inline script for translation."""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from script_prose import script_bodies  # noqa: E402
from gdtok import tokens  # noqa: E402

body = script_bodies('raw/-Scenes/Global/Tab.tscn')[0][1]
i = body.index('var email = [')
print(body[i:i + 400])
print('---')

# tokenize the array literal by scanning strings with positions
# simple approach: find the array text up to the closing "\n]" after start
j = body.index('\n]', i)
arr = body[i:j]
print('array len', len(arr))

# parse using gdtok positions
import gdtok  # noqa
# re-implement scanning with positions
out = []
k = 0
n = len(arr)
while k < n:
    if arr[k] in '"\'':
        q = arr[k]
        triple = arr.startswith(q * 3, k)
        qn = 3 if triple else 1
        p = k + qn
        buf = []
        while p < n:
            if arr[p] == '\\' and p + 1 < n:
                buf.append(arr[p:p + 2])
                p += 2
                continue
            if triple and arr.startswith(q * 3, p):
                break
            if not triple and arr[p] == q:
                break
            buf.append(arr[p])
            p += 1
        raw = ''.join(buf)
        out.append({'start': k, 'end': p + qn, 'raw': raw})
        k = p + qn
    else:
        k += 1
print('strings in email array:', len(out))
for s in out[:6]:
    print(len(s['raw']), repr(s['raw'][:80]))
json.dump(out, open('trans/tab_email_strings.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
