"""Extract prose string literals from inline GDScript in .tscn and decompiled .gd.

Two escape layers in a .tscn inline script:
  1. scene text-format layer:  \\" -> "   \\\\ -> \\   (newlines stay literal)
  2. GDScript layer inside a literal:  \\n -> newline  \\" -> "  \\\\ -> \\
"""
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

SUB = re.compile(r'\[sub_resource type="GDScript" id=(\d+)\]\nscript/source = "')
LIT = re.compile(r'"((?:[^"\\]|\\.)*)"')
SKIP = re.compile(r'^(res://|user://|/root/|[A-Za-z]:\\|[\w./-]+\.(png|wav|ogg|tscn|gd|bat|exe|dll|json|txt)$)')


def unescape(s, newlines=True):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            n = s[i + 1]
            if n == 'n' and newlines:
                out.append('\n')
            elif n == 't' and newlines:
                out.append('\t')
            else:
                out.append(n)
            i += 2
        else:
            out.append(c)
            i += 1
    return ''.join(out)


def scene_unescape(s):
    """Undo the .tscn text-format escaping (quotes and backslashes only)."""
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s) and s[i + 1] in '"\\':
            out.append(s[i + 1])
            i += 2
        else:
            out.append(c)
            i += 1
    return ''.join(out)


def script_bodies(path):
    s = open(path, encoding='utf-8', errors='replace').read()
    out = []
    pos = 0
    while True:
        m = SUB.search(s, pos)
        if not m:
            break
        start = m.end()
        j = start
        while True:
            j = s.index('"', j)
            k = j - 1
            cnt = 0
            while k >= start and s[k] == '\\':
                cnt += 1
                k -= 1
            if cnt % 2 == 0:
                break
            j += 1
        out.append((m.group(1), scene_unescape(s[start:j])))
        pos = j
    return out


def is_prose(t):
    st = t.strip()
    if len(st) < 3:
        return False
    if SKIP.match(st):
        return False
    if not re.search(r'[A-Za-z]{3,}', t):
        return False
    return len(re.findall(r'[A-Za-z]{2,}', t)) >= 2


def main():
    rows = []
    for f in sorted(glob.glob('raw/**/*.tscn', recursive=True)):
        for sid, body in script_bodies(f):
            for m in LIT.finditer(body):
                t = unescape(m.group(1))
                if is_prose(t):
                    rows.append({'file': f.replace(os.sep, '/'), 'sub': sid,
                                 'where': 'tscn', 'text': t})
    for f in sorted(glob.glob('decomp/**/*.gd', recursive=True)):
        s = open(f, encoding='utf-8', errors='replace').read()
        for m in LIT.finditer(s):
            t = unescape(m.group(1))
            if is_prose(t):
                rows.append({'file': f.replace(os.sep, '/'), 'sub': '',
                             'where': 'gd', 'text': t})

    uniq = {}
    for r in rows:
        uniq.setdefault(r['text'], []).append(r)
    print('script prose occurrences', len(rows), 'unique', len(uniq),
          'chars', sum(len(k) for k in uniq))
    json.dump([{'text': k, 'uses': len(v),
                'files': sorted({x['file'] for x in v})[:3]} for k, v in uniq.items()],
              open('trans/script_prose.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    for k in sorted(uniq, key=lambda k: -len(k))[:15]:
        print(len(k), repr(k[:120]))
    return rows


if __name__ == '__main__':
    main()
