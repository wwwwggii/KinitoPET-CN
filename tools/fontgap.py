"""Find text-bearing nodes whose font comes from nowhere (default theme font)."""
import glob
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

NODE = re.compile(r'\[node name="([^"]*)" type="([^"]*)"(?: parent="([^"]*)")?\]\n((?:(?!\[)[^\n]*\n)*)')
TEXT = re.compile(r'^(?:text|bbcode_text)\s*=\s*"((?:[^"\\]|\\.)*)"', re.M)

gap = Counter()
examples = []
for f in sorted(glob.glob('raw/**/*.tscn', recursive=True)):
    s = open(f, encoding='utf-8', errors='replace').read()
    for m in NODE.finditer(s):
        ntype, body = m.group(2), m.group(4)
        if ntype not in ('Label', 'RichTextLabel', 'LineEdit', 'TextEdit', 'Button'):
            continue
        tm = TEXT.search(body)
        if not tm or len(tm.group(1)) < 2:
            continue
        has_font = 'custom_fonts' in body or 'theme =' in body or 'font' in body
        has_text_script = 'script/source' in body or 'script = SubResource' in body
        if not has_font:
            gap[(ntype, has_text_script)] += 1
            if len(examples) < 25:
                examples.append((f.replace(os.sep, '/'), m.group(1), tm.group(1)[:40]))
print('text nodes without explicit font:', gap)
for e in examples:
    print('   ', e[0][4:], '|', e[1], '|', repr(e[2]))
