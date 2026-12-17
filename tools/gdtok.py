"""Tokenize GDScript: yield (kind, value, line) for string literals and comments.

Handles: # comments, '...' "...", '''...''' \"\"\"...\"\"\" (multi-line allowed).
"""


def unescape(s):
    out = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == '\\' and i + 1 < n:
            d = s[i + 1]
            if d == 'n':
                out.append('\n')
            elif d == 't':
                out.append('\t')
            elif d == 'r':
                out.append('\r')
            elif d == 'u' and i + 5 < n:
                try:
                    out.append(chr(int(s[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    out.append('u')
            else:
                out.append(d)
            i += 2
        else:
            out.append(c)
            i += 1
    return ''.join(out)


def tokens(src):
    """Yield ('str', text, line) and ('comment', text, line)."""
    i = 0
    n = len(src)
    line = 1
    while i < n:
        c = src[i]
        if c == '\n':
            line += 1
            i += 1
            continue
        if c == '#':
            j = src.find('\n', i)
            j = n if j < 0 else j
            yield ('comment', src[i:j], line)
            i = j
            continue
        if c in '"\'':
            q = c
            triple = src.startswith(q * 3, i)
            qn = 3 if triple else 1
            j = i + qn
            buf = []
            while j < n:
                if src[j] == '\\' and j + 1 < n:
                    buf.append(src[j:j + 2])
                    if src[j + 1] == '\n':
                        line += 1
                    j += 2
                    continue
                if triple and src.startswith(q * 3, j):
                    break
                if not triple and src[j] == q:
                    break
                if src[j] == '\n':
                    line += 1
                    if not triple:
                        break  # unterminated single-line string; stop
                buf.append(src[j])
                j += 1
            raw = ''.join(buf)
            yield ('str', unescape(raw), line)
            i = j + qn
            continue
        i += 1


if __name__ == '__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    for k, v, ln in tokens(open(sys.argv[1], encoding='utf-8', errors='replace').read()):
        print(k, ln, repr(v[:80]))
