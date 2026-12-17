"""Rewrite the `objectives` array inside Tab.tscn's inline script."""
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
PATH = 'raw/-Scenes/Global/Tab.tscn'
s = open(PATH, encoding='utf-8', errors='replace').read()

i = s.index('var objectives = [')
j = s.index('\n]', i) + 2

NEW = [
    ">: 欢迎回到你的电脑！双击一个应用程序打开它，探索你美妙的虚拟世界！",
    ">: 欢迎来到网络！搜索点什么，开始探索吧。",
    ">: 完成 KinitoPET 安装向导！",
    ">: 运行 kinitopet.exe",
    ">: 是时候见见你新的好朋友了。点击那颗蛋把他叫醒。",
    ">: “让我们互相认识一下吧！”, Kinito 想更多地了解你。用输入框回答问题。",
    ">: 欢迎回来！KinitoPET 在等你！运行 kinitoPET.exe 从上次中断的地方继续！",
    ">: 坐下来，听 Kinito 讲故事！",
    ">: 欢迎来到Web World！点击开始！",
    ">: 点击废弃的房子去见 Sam！",
    ">: 用海绵和掸子打扫并清理 Sam 的房子。",
    ">: 用滚筒刷给 Sam 的房子刷漆。*(记住，你可以尽情发挥创意！)",
    ">: 添加各种物品和家具来装饰 Sam 的房子！",
    None,   # cipher line - keep verbatim
    None,   # placeholder - keep verbatim
    ">: 点击紫色的房子去见 Jade！",
    ">: 在 Jade 的工厂里做玩具帮帮她！",
    ">: 去树屋玩 Kinito 的趣味游戏！",
    ">: 欢迎来到 Kinito 的最佳朋友分析中心！ \\n 按开始！",
    ">: 和 Kinito 一起画画！用画图应用画提示词。",
    ">: Kinito 想为你打造一个完美的世界。根据你的喜好选择选项",
    ">: 注册 KinitoPET 友谊俱乐部，给 Kinito 更多功能与特性",
]

orig_block = s[i:j]
orig_lines = orig_block.split('\n')

# original payloads (for the verbatim ones)
def orig_payload(idx):
    ln = orig_lines[idx + 1]
    t = ln.strip()
    # strip leading backslash before quote
    if t.startswith('\\'):
        t = t[1:]
    q = t[0]
    # find matching unescaped quote at end
    body = t[1:]
    # cut at the last quote char before optional comma/comment
    k = len(body)
    while k > 0:
        if body[k - 1] == q and (k < 2 or body[k - 2] != '\\'):
            break
        k -= 1
    return body[:k - 1]


out = ['var objectives = [']
for idx, txt in enumerate(NEW):
    if txt is None:
        out.append(orig_lines[idx + 1])
        continue
    # single-quoted GDScript string; escape as needed
    payload = txt.replace('\\', '\\\\').replace("'", "\\'")
    out.append("\t'%s'," % payload)
out.append(']')
new_block = '\n'.join(out)

s = s[:i] + new_block + s[j:]
open('build/tab_patched.txt', 'w', encoding='utf-8', newline='').write(s)
print('objectives rewritten, lines:', len(out))
