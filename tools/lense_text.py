import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
s = open('lense/Lense.tscn', encoding='utf-8', errors='replace').read()
i = s.index('script/source = "') + len('script/source = "')
j = i
while True:
    j = s.index('"', j)
    if s[j - 1] != '\\':
        break
    j += 1
print(s[i:j].replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t'))
