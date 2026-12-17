"""Generate translated external files (extra/msg1.vbs, msg2.vbs) as UTF-16 LE BOM."""
import os

OUT = 'build/extra'
os.makedirs(OUT, exist_ok=True)

msg1 = [
    'msgBox("我在等你")',
    'msgBox("回到我身边")',
    'msgBox("重新")',
    'msgBox("打开")',
    'msgBox("这个")',
    'msgBox("游戏")',
]
msg2 = [
    'msgBox("KinitoPET 请求你重新启动游戏。")',
    'msgBox("我迫不及待想让你看看我做的东西  :) ")',
]

for name, lines in (('msg1.vbs', msg1), ('msg2.vbs', msg2)):
    data = '\r\n'.join(lines) + '\r\n'
    p = os.path.join(OUT, name)
    with open(p, 'wb') as f:
        f.write(b'\xff\xfe')          # UTF-16 LE BOM
        f.write(data.encode('utf-16-le'))
    print(p, os.path.getsize(p), 'bytes')
