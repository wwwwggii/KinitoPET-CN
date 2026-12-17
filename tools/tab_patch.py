"""Patch the inline script inside build/cn/-Scenes/Global/Tab.tscn:
   - email table (17 strings)
   - objectives array (15 lines)
Run AFTER apply.py so scene-level text is already translated.
"""
import json
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PATH = 'build/cn/-Scenes/Global/Tab.tscn'
raw = open(PATH, encoding='utf-8', errors='replace').read()


def esc(s):
    return s.replace('\\', '\\\\').replace('"', '\\"')


# ---- emails -------------------------------------------------------------
strings = json.load(open('trans/tab_email_strings.json', encoding='utf-8'))
TR = {
    0: "感谢安装 KinitoPET",
    3: "还不算太晚",
    6: "科技达人访谈 - 走近 Kinito 公司……",
    8: "article.png 已通过文件上传发送给你                              [url=%s/extra/article.png][img=400]res://-Asset/Act2/Email/article.png[/img][/url]",
    11: "有办法阻止它。",
    17: "方法。",
    21: "全部删除",
    24: "往深处看。",
    27: "祝你好运",
    29: "你已经拥有所需的一切",
    30: "欢迎加入友谊俱乐部！",
    2: "朋友你好！\\n感谢你安装 KinitoPET 虚拟助手！\\n[img=250]res://-Asset/App000/EmailThank.png[/img]\\n- “我们会一起度过超级多欢乐时光的！”\\n\\n既然你对我们的免费虚拟助手产生了兴趣，你或许也会喜欢 KinitoPET 友谊俱乐部订阅服务，那里有大量独家功能，可供你和 Kinito 一起尽情玩乐！\\n\\n\\n\\n[color=#9c9a83]\\n你已被自动订阅 KinitoPET 资讯，如需退订请回复 <no-reply@kinitopet.com>",
    13: "希望你读到这封邮件时一切安好！\\n\\n如果这是你找到的第一封，请注意，后面还有很多。 \\n我不得不把它们藏在它检测不到的地方。\\n为此带来的不便我深表歉意，但这是唯一的办法。\\n\\n有办法阻止它。 \\n我喜欢在自己的软件里留一个后门，Kinito 也不例外。\\n\\n这些邮件每一封都附有一个加密文件。\\n它们存放在这里：\\n[url=res://files]AppData\\\\Roaming\\\\KinitoPET\\\\Files[/url]\\n每当你找到一个条目，它就会出现。\\n\\n不过不用太担心，我相信\\n你会在另一个条目里弄清它的用途。\\n\\n在此期间请多留意。",
    19: "我明白了！我知道怎么阻止它了。\\n我们在运行 Kinito 及其全部文件的服务器上\\n留了一个后门。\\n删掉它肯定就能删掉\\n一切…… Omvaifomh id.\\n\\nKinito 会想办法让你给他\\n系统权限，别给。因为一旦他\\n拿到了系统权限，就太迟了，\\nyjr vuvar eoaa trqrst.\\n\\n相反，请运行 ",
    23: " 命令。\\n不过有一个问题\\n你需要一堆访问码和密码\\n才能执行这条命令。\\n\\n肯定有办法找到这些代码……\\n在此期间请多留意。你永远不知道\\n下一个条目会不会找到办法。只能希望",
    26: "Web World里藏着一个地方。\\n我想它可能帮得上我们。在代码的深处\\n有一个内置了解密软件的地方。\\n那是我自己开发的解密软件。\\n\\n要进去，就尽可能多地\\n点击喷泉，直到播放一段动画。然后去那棵\\n挂着秋千的树。如果做得对，你应该会被带到某个新地方。\\n\\n不过要小心，那下面不太稳定。\\n\\n带上加密文件，把它们丢进去。\\n\\n我不确定这能不能成，但这是我们最好的机会。\\n\\n期待收到你的回音。\\n最后一个条目应该也在那里",
    32: "KinitoPET 很高兴看到你完成了友谊俱乐部申请，并正式加入了 KinitoPET 友谊俱乐部！\\n[img=250]res://-Asset/App000/EmailWelcome.png[/img]\\n- 作为会员，你解锁了 KinitoPET 虚拟助手的额外功能，Kinito 很期待使用它们！\\n\\n那还等什么？加入 Kinito 吧，作为 Kinito 友谊俱乐部会员，享受无穷乐趣与全新的刺激体验！\\n\\n\\n\\n[color=#9c9a83]\\n这是一封自动回复邮件，请勿回复。(www.kinitopet.com) | 谨上，Kinito 休闲娱乐公司 1999",
}
done = 0
for idx, txt in TR.items():
    needle = esc(strings[idx]['raw'])
    if needle not in raw:
        print('EMAIL NOT FOUND', idx)
        continue
    raw = raw.replace(needle, esc(txt), 1)
    done += 1
print('emails replaced:', done)

# ---- objectives ---------------------------------------------------------
i = raw.index('var objectives = [')
j = raw.index('\n]', i) + 2
orig_block = raw[i:j]
orig_lines = orig_block.split('\n')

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
    None,
    None,
    ">: 点击紫色的房子去见 Jade！",
    ">: 在 Jade 的工厂里做玩具帮帮她！",
    ">: 去树屋玩 Kinito 的趣味游戏！",
    ">: 欢迎来到 Kinito 的最佳朋友分析中心！ \\n 按开始！",
    ">: 和 Kinito 一起画画！用画图应用画提示词。",
    ">: Kinito 想为你打造一个完美的世界。根据你的喜好选择选项",
    ">: 注册 KinitoPET 友谊俱乐部，给 Kinito 更多功能与特性",
]
out = ['var objectives = [']
for idx, txt in enumerate(NEW):
    if txt is None:
        out.append(orig_lines[idx + 1])
        continue
    payload = txt.replace('\\', '\\\\').replace("'", "\\'")
    out.append("\t'%s'," % payload)
out.append(']')
raw = raw[:i] + '\n'.join(out) + raw[j:]
print('objectives rewritten:', len(NEW))

open(PATH, 'w', encoding='utf-8', newline='').write(raw)
