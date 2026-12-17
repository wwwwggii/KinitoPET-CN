import os, re, glob, collections, json

R = 'raw'
KEYS = {'text', 'bbcode_text', 'window_title', 'placeholder_text', 'dialog_text',
        'title', 'tooltip_text', 'hint_tooltip'}
PAT = re.compile(r'^([A-Za-z_]+)\s*=\s*("(?:[^"\\]|\\.)*")', re.M)

rows = []
props = collections.Counter()
for pat in ('*.tscn', '*.tres', '*.scn'):
    for f in glob.glob(os.path.join(R, '**', pat), recursive=True):
        b = open(f, 'rb').read()
        if b[:4] == b'RSCC':
            continue
        try:
            s = b.decode('utf-8')
        except UnicodeDecodeError:
            continue
        for m in PAT.finditer(s):
            if m.group(1) in KEYS:
                props[m.group(1)] += 1
                rows.append({'file': f.replace('\\', '/'), 'key': m.group(1),
                             'raw': m.group(2)})
print(len(rows), props)
json.dump(rows, open('audit/tscn_text_raw.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
for r in rows[:8]:
    print(r['file'], r['key'], r['raw'][:70])
