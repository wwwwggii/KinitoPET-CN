"""Validate a translation map: tags, placeholders, line counts."""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# tags the engine or scripts substitute or that are bbcode
BB = {'b', '/b', 'i', '/i', 'u', '/u', 'center', '/center', 'wave', '/wave',
      'shake', '/shake', 'rainbow', '/rainbow', 'fade', '/fade', 'pulse',
      '/pulse', 'code', '/code', 'url', '/url', 'img', '/img', 'color',
      '/color', 'font', '/font', 'right', '/right', 'left', '/left',
      'tornado', '/tornado', 's', '/s', 'table', '/table', 'cell', '/cell'}
PH = {'name', 'Term', 'term', 'TERM'}
TAG = re.compile(r'\[([^\]]{1,40})\]')


def tags(s):
    out = set()
    for m in TAG.finditer(s):
        t = m.group(1)
        base = t.split('=')[0].strip()
        if base in BB or t in PH or base in PH:
            out.add(t)
        elif t.startswith('color=') or t.startswith('img='):
            out.add(base)
    return out


def check(src, dst):
    errs = []
    if src.count('\n') != dst.count('\n'):
        errs.append('lines %d != %d' % (src.count('\n'), dst.count('\n')))
    a, b = tags(src), tags(dst)
    if a - b:
        errs.append('lost tags %s' % sorted(a - b))
    if b - a:
        errs.append('extra tags %s' % sorted(b - a))
    # colour/image payloads must survive verbatim
    for m in re.finditer(r'\[(color=[^\]]+|img=[^\]]+)\]', src):
        if m.group(0) not in dst:
            errs.append('missing %s' % m.group(0))
    return errs


def main(path):
    data = json.load(open(path, encoding='utf-8'))
    bad = 0
    for it in data:
        errs = check(it['src'], it.get('dst', ''))
        if errs:
            bad += 1
            print(it['id'], '|', '; '.join(errs))
            print('   SRC', repr(it['src'][:100]))
            print('   DST', repr(it.get('dst', '')[:100]))
    print('checked', len(data), 'bad', bad)


if __name__ == '__main__':
    main(sys.argv[1])
