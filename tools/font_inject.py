"""Inject CJK fallback fonts into every DynamicFont resource in .tscn/.tres.

Godot 3.3 DynamicFont serialises fallbacks as "fallback/0 = ExtResource( N )".
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FONT_RES = 'res://CN/fusion12.ttf'


def inject_text(text, rel_path):
    """Return (new_text, n_fonts_touched)."""
    if 'DynamicFont' not in text:
        return text, 0

    # find ext_resource ids already used
    ids = [int(m.group(1)) for m in re.finditer(r'^\[ext_resource [^\]]*id=(\d+)\]', text, re.M)]
    new_id = (max(ids) + 1) if ids else 1

    # add the font ext_resource right after the last ext_resource line
    lines = text.split('\n')
    last_ext = -1
    for i, ln in enumerate(lines):
        if ln.startswith('[ext_resource '):
            last_ext = i
    if last_ext < 0:
        # no ext_resource: insert after the [gd_scene]/[gd_resource] header line
        for i, ln in enumerate(lines):
            if ln.startswith('[gd_'):
                last_ext = i
                break
    ext_line = '[ext_resource path="%s" type="DynamicFontData" id=%d]' % (FONT_RES, new_id)
    added_ext = False
    if ext_line not in text:
        lines.insert(last_ext + 1, ext_line)
        added_ext = True
    text = '\n'.join(lines)

    if added_ext:
        # keep the load_steps hint consistent (ext + sub + 1)
        text = re.sub(r'^(\[gd_(?:scene|resource)[^\]]*load_steps=)(\d+)',
                      lambda m: m.group(1) + str(int(m.group(2)) + 1),
                      text, count=1, flags=re.M)

    # for every [sub_resource type="DynamicFont" ...] block or [resource] with DynamicFont type
    out = []
    pos = 0
    count = 0
    pat = re.compile(r'^\[sub_resource type="DynamicFont"[^\]]*\]\n', re.M)
    blocks = list(pat.finditer(text))
    for m in reversed(blocks):
        start = m.end()
        # block ends at next [ or EOF
        nxt = text.find('\n[', start)
        if nxt < 0:
            nxt = len(text)
        block = text[start:nxt]
        if 'fallback/' in block:
            continue
        ins = 'fallback/0 = ExtResource( %d )\n' % new_id
        text = text[:nxt] + ins + text[nxt:]
        count += 1

    # standalone resource files: [gd_resource type="DynamicFont" ...]
    m = re.match(r'\[gd_resource type="DynamicFont"[^\]]*\]\n', text)
    if m:
        nxt = text.find('\n[', m.end())
        if nxt < 0:
            nxt = len(text)
        block = text[m.end():nxt]
        if 'fallback/' not in block:
            # insert into the [resource] section (must be after [resource])
            r = text.find('[resource]\n', m.end())
            if r >= 0:
                ins = r + len('[resource]\n')
                text = text[:ins] + 'fallback/0 = ExtResource( %d )\n' % new_id + text[ins:]
                count += 1

    return text, count


def main(root):
    total_files = 0
    total_fonts = 0
    for dirpath, _d, files in os.walk(root):
        for fn in files:
            if not (fn.endswith('.tscn') or fn.endswith('.tres')):
                continue
            p = os.path.join(dirpath, fn)
            s = open(p, encoding='utf-8', errors='replace').read()
            ns, n = inject_text(s, p)
            if n:
                open(p, 'w', encoding='utf-8', newline='').write(ns)
                total_files += 1
                total_fonts += n
    print('font fallback injected: %d files, %d DynamicFonts' % (total_files, total_fonts))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'build/cn')
