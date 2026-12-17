"""Coverage report: dialogue values in the CN build vs the original."""
import collections
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PATH = re.compile(r'path = NodePath\("([^"]*):(bbcode_text|text)"\)')
VALS = re.compile(r'"values": \[([\s\S]*?)\]\s*\}')
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
CJK = re.compile(r'[一-鿿]')


def scan(p):
    s = open(p, encoding='utf-8', errors='replace').read()
    vals = []
    for pm in PATH.finditer(s):
        vm = VALS.search(s, pm.end())
        if not vm:
            continue
        for sm in STR.finditer(vm.group(1)):
            vals.append(sm.group(1))
    return vals


for label, p in (('ORIG', 'raw/-Scenes/Application001/Main/1.tscn'),
                 ('CN  ', 'build/cn/-Scenes/Application001/Main/1.tscn')):
    v = scan(p)
    cjk = sum(1 for x in v if CJK.search(x))
    empty = sum(1 for x in v if not x.strip())
    print('%s values=%d cjk=%d empty=%d other=%d' % (label, len(v), cjk, empty, len(v) - cjk - empty))

v = scan('build/cn/-Scenes/Application001/Main/1.tscn')
others = [x for x in v if not CJK.search(x) and x.strip()]
print('non-CJK non-empty values:', collections.Counter(others).most_common(15))
