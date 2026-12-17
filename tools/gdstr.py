import re
import json

ESC = re.compile(r'\\(u[0-9A-Fa-f]{4}|.)')


def decode_godot(s):
    """Decode a Godot 3 text-format quoted string body (without outer quotes)."""
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c != '\\':
            out.append(c)
            i += 1
            continue
        n = s[i + 1:i + 2]
        if n == 'u':
            out.append(chr(int(s[i + 2:i + 6], 16)))
            i += 6
        elif n == 'n':
            out.append('\n')
            i += 2
        elif n == 't':
            out.append('\t')
            i += 2
        elif n == 'r':
            out.append('\r')
            i += 2
        elif n == 'b':
            out.append('\b')
            i += 2
        elif n == 'f':
            out.append('\f')
            i += 2
        else:
            out.append(n)
            i += 2
    return ''.join(out)


def encode_godot(s):
    out = []
    for ch in s:
        if ch == '\\':
            out.append('\\\\')
        elif ch == '"':
            out.append('\\"')
        elif ch == '\n':
            out.append('\\n')
        elif ch == '\t':
            out.append('\\t')
        elif ch == '\r':
            out.append('\\r')
        elif ord(ch) < 0x20:
            out.append('\\u%04x' % ord(ch))
        else:
            out.append(ch)
    return ''.join(out)


if __name__ == '__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    rows = json.load(open('audit/tscn_text_raw.json', encoding='utf-8'))
    out = []
    for r in rows:
        v = decode_godot(r['raw'][1:-1])
        out.append({'file': r['file'], 'key': r['key'], 'text': v,
                    'raw': r['raw']})
    json.dump(out, open('audit/tscn_text.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    long = [o for o in out if len(o['text']) > 25]
    print('n', len(out), 'long', len(long), 'chars', sum(len(o['text']) for o in out))
    for o in long[:20]:
        print(o['file'][4:], '|', o['key'], '|', repr(o['text'][:80]))
