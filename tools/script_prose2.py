"""Prose literals in GDScript (inline in .tscn, and decompiled .gd), tokenizer-based."""
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from gdtok import tokens  # noqa: E402
from script_prose import script_bodies  # noqa: E402

SKIP = re.compile(r'^(res://|user://|/root/|[A-Za-z]:\\|[\w./-]+\.(png|wav|ogg|tscn|gd|bat|exe|dll|json|txt)$)')
IDENT = re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$')


def is_prose(t):
    st = t.strip()
    if len(st) < 3 or SKIP.match(st):
        return False
    if IDENT.match(st):
        return False
    if '/' in st and ' ' not in st:
        return False
    if not re.search(r'[A-Za-z]{3,}', t):
        return False
    return len(re.findall(r'[A-Za-z]{2,}', t)) >= 2


def main():
    rows = []
    for f in sorted(glob.glob('raw/**/*.tscn', recursive=True)):
        for sid, body in script_bodies(f):
            for kind, val, ln in tokens(body):
                if kind == 'str' and is_prose(val):
                    rows.append({'file': f.replace(os.sep, '/'), 'line': ln,
                                 'where': 'tscn:' + sid, 'text': val})
    for f in sorted(glob.glob('decomp/**/*.gd', recursive=True)):
        src = open(f, encoding='utf-8', errors='replace').read()
        for kind, val, ln in tokens(src):
            if kind == 'str' and is_prose(val):
                rows.append({'file': f.replace(os.sep, '/'), 'line': ln,
                             'where': 'gd', 'text': val})

    uniq = {}
    for r in rows:
        uniq.setdefault(r['text'], []).append(r)
    print('occurrences', len(rows), 'unique', len(uniq),
          'chars', sum(len(k) for k in uniq))
    json.dump([{'text': k, 'uses': len(v), 'files': sorted({x['file'] for x in v})[:3]}
               for k, v in uniq.items()],
              open('trans/script_prose.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    for k in sorted(uniq, key=lambda k: -len(k))[:15]:
        print(len(k), repr(k[:130]))


if __name__ == '__main__':
    main()
