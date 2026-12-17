"""Smoke test on a working copy: CJK fallback font + one translated line."""
import os
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
import pack  # noqa: E402

BASE = 'raw'
WORK = 'build/cn'
FONT_SRC = 'tools/fusion12.ttf'

if os.path.isdir(WORK):
    shutil.rmtree(WORK)
shutil.copytree(BASE, WORK)
os.makedirs(os.path.join(WORK, 'CN'), exist_ok=True)
shutil.copyfile(FONT_SRC, os.path.join(WORK, 'CN', 'fusion12.ttf'))

target = os.path.join(WORK, '-Scenes/Application001/Main/1.tscn')
s = open(target, encoding='utf-8', errors='replace').read()

need = '[ext_resource path="res://CN/fusion12.ttf" type="DynamicFontData" id=9001]\n'
if need not in s:
    i = s.index('\n\n', s.index('[gd_scene'))
    s = s[:i + 1] + need + s[i + 1:]

for sid in (4, 5, 6):
    pat = re.compile(r'(\[sub_resource type="DynamicFont" id=%d\]\n(?:[^\[][^\n]*\n)*)' % sid)
    m = pat.search(s)
    assert m, sid
    if 'fallback/0' not in m.group(1):
        s = s[:m.end()] + 'fallback/0 = ExtResource( 9001 )\n' + s[m.end():]

old = '"Hello there! "'
assert old in s
s = s.replace(old, '"你好呀！ "')
open(target, 'w', encoding='utf-8').write(s)

n, idx = pack.build(WORK, 'build/KinitoPET.smoke.pck')
print('patched 1 scene, packed', n, 'files, index', idx)
