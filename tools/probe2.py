import sys

from fontTools.ttLib import TTFont

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(open('decomp/NameTTS.gd', encoding='utf-8', errors='replace').read()[:2500])
print('=== UPM ===')
for p in ['raw/-Asset/Theme/FontB.otf', 'raw/-Asset/Theme/FontN.otf',
          'raw/-Asset/App001/tts/Silver.ttf', 'raw/-Asset/Theme/OpenSans-Regular.ttf',
          'raw/Act3/UI/ComicNeue-Bold.ttf', 'raw/-Asset/Theme/Font2N.ttf',
          'C:/Windows/Fonts/Deng.ttf', 'C:/Windows/Fonts/simhei.ttf',
          'C:/Windows/Fonts/NotoSansSC-VF.ttf']:
    try:
        t = TTFont(p, lazy=True)
        print('%-52s upm=%5d glyphs=%5d' % (p.split('/')[-1], t['head'].unitsPerEm,
                                            len(t.getGlyphOrder())))
        t.close()
    except Exception as e:
        print(p, 'ERR', e)
