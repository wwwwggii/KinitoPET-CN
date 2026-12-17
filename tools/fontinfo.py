import glob
import os
import sys

from fontTools.ttLib import TTFont

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
for f in sorted(glob.glob('raw/**/*.ttf', recursive=True) + glob.glob('raw/**/*.otf', recursive=True)):
    try:
        t = TTFont(f, lazy=True)
        kind = 'CFF' if 'CFF ' in t else ('glyf' if 'glyf' in t else '?')
        n = len(t.getGlyphOrder())
        print('%-6s %7d glyphs %9d B  %s' % (kind, n, os.path.getsize(f), f.replace(os.sep, '/')))
        t.close()
    except Exception as e:
        print('ERR', f, e)
