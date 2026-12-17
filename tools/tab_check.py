import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from script_prose import script_bodies, LIT, unescape, is_prose  # noqa

bodies = script_bodies('raw/-Scenes/Global/Tab.tscn')
print('bodies in Tab.tscn:', len(bodies), [len(b) for _, b in bodies])
for sid, body in bodies:
    lits = LIT.findall(body)
    prose = [unescape(x) for x in lits if is_prose(unescape(x))]
    print('sub', sid, 'lits', len(lits), 'prose', len(prose))
    for p in prose[:5]:
        print('    ', repr(p[:100]))
