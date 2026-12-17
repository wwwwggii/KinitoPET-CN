import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

print('--- text-like files in pck ---')
for f in glob.glob('raw/**/*', recursive=True):
    if os.path.isfile(f) and os.path.splitext(f)[1].lower() in (
            '.txt', '.html', '.json', '.csv', '.cfg', '.ini', '.xml', '.md'):
        print(os.path.getsize(f), f.replace(os.sep, '/'))

print('--- DynamicFont.new in scripts ---')
for f in glob.glob('decomp/**/*.gd', recursive=True) + glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    if 'DynamicFont' in s:
        print(f.replace(os.sep, '/'), s.count('DynamicFont'))

print('--- .text assignments in inline scripts ---')
pat = re.compile(r'\.(text|bbcode_text)\s*=\s*"((?:[^"\\]|\\.)*)"')
for f in glob.glob('raw/**/*.tscn', recursive=True):
    s = open(f, encoding='utf-8', errors='replace').read()
    hits = [m.group(2) for m in pat.finditer(s)
            if re.search(r'[A-Za-z]{3,}', m.group(2))]
    if hits:
        print('==', f.replace(os.sep, '/'), len(hits))
        for h in hits[:5]:
            print('    ', repr(h[:80]))
