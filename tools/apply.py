"""Apply translations to a working copy of the scene tree (offset-safe)."""
import glob
import json
import os
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
from gdstr import encode_godot, decode_godot  # noqa: E402

RAW = 'raw'
WORK = 'build/cn'

PROP = re.compile(r'^([A-Za-z_]+)(\s*=\s*)"((?:[^"\\]|\\.)*)"', re.M)
TRACK_PATH = re.compile(r'path = NodePath\("([^"]*):(bbcode_text|text)"\)')
VALUES = re.compile(r'"values": \[([\s\S]*?)\]\s*\}')
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')
KEYS = {'text', 'bbcode_text', 'placeholder_text', 'dialog_text'}


def load_map():
    m = {}
    for bf in sorted(glob.glob('trans/merged/b*.json')):
        for it in json.load(open(bf, encoding='utf-8')):
            if it.get('dst'):
                m[it['src']] = it['dst']
    # extra translations (tech/art strings excluded from the prose batches)
    extra = 'trans/done/extra.json'
    if os.path.exists(extra):
        by_id = {r['id']: r['src'] for r in json.load(open('trans/worklist.json', encoding='utf-8'))}
        for i, dst in json.load(open(extra, encoding='utf-8')).items():
            if i in by_id and dst:
                m[by_id[i]] = dst
    return m


def apply_scene(text, tr):
    """Collect all edits, then apply them right-to-left."""
    edits = []  # (start, end, replacement)

    # 1) plain property lines
    for m in PROP.finditer(text):
        if m.group(1) not in KEYS:
            continue
        src = decode_godot(m.group(3))
        if src in tr:
            edits.append((m.start(3), m.end(3), encode_godot(tr[src])))

    # 2) animation track values
    for pm in TRACK_PATH.finditer(text):
        vm = VALUES.search(text, pm.end())
        if not vm:
            continue
        between = text[pm.end():vm.start()]
        if 'path = NodePath' in between:
            continue
        base = vm.start(1)
        for sm in STR.finditer(vm.group(1)):
            src = decode_godot(sm.group(1))
            if src in tr:
                edits.append((base + sm.start(1), base + sm.end(1),
                              encode_godot(tr[src])))

    if not edits:
        return text, 0
    edits.sort(key=lambda e: -e[0])
    # sanity: no overlaps
    prev = None
    for s, e, _ in edits:
        if prev is not None and e > prev:
            raise RuntimeError('overlapping edits')
        prev = s
    out = text
    for s, e, rep in edits:
        out = out[:s] + rep + out[e:]
    return out, len(edits)


def main():
    tr = load_map()
    print('translation entries:', len(tr))
    if os.path.isdir(WORK):
        shutil.rmtree(WORK)
    shutil.copytree(RAW, WORK)

    total_files = 0
    total_repl = 0
    for f in sorted(glob.glob(os.path.join(WORK, '**', '*.tscn'), recursive=True)):
        s = open(f, encoding='utf-8', errors='replace').read()
        ns, n = apply_scene(s, tr)
        if n:
            open(f, 'w', encoding='utf-8', newline='').write(ns)
            total_files += 1
            total_repl += n
    print('applied: %d replacements in %d scene files' % (total_repl, total_files))


if __name__ == '__main__':
    main()
