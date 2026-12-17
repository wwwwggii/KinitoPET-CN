"""Replace tr() key literals with Chinese display text in the CN tree.

These keys resolve at runtime through the compiled PHashTranslation table.
Replacing the key literal with the Chinese text makes tr() fall through to
the string itself, which is what we want.
"""
import glob
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

KEYS = {
    'TITLE_MYCOMPUTER': '我的电脑',
    'TITLE_SETTINGS': '设置',
    'TITLE_THEINTERNET': '互联网',
    'TITLE_MYPICTURES': '我的图片',
    'TITLE_MYMUSIC': '我的音乐',
    'TITLE_EMAIL': '电子邮件',
    'TITLE_CLOSEGAME': '关闭游戏',
    'TITLE_MINESWEEPER': '扫雷',
    'TITLE_PINBALL': '3D 弹珠',
    'TITLE_PAINTICON': '画图',
    'TITLE_PAINT': '画图',
    'TITLE_NOTES': '记事本',
    'TITLE_CMD': '命令提示符',
    'TITLE_DATA': '数据：',
    'TITLE_VOLUME': '主音量：',
    'TITLE_MVOLUME': '音乐音量：',
    'TITLE_MUSICV': '音乐音量：',
    'TITLE_ASOUND': '环境音：',
    'TITLE_BGV': '背景：',
    'TITLE_MANDK': '键盘/鼠标音效：',
    'TITLE_AD': '广告',
    'TITLE_WELCOME': '欢迎',
    'TITLE_HOWTOUSE': '如何使用！',
    'TITLE_SETUP': 'KinitoPET 安装向导',
    'TITLE_WEB': '网络浏览器',
    'TITLE_DOWNLOAD': '下载',
    'TITLE_SETUP_WIZARD': 'KinitoPET 虚拟助手安装向导',
    'BUTTON_OK': '确定',
    'BUTTON_YES': '是',
    'BUTTON_NO': '否',
    'BUTTON_CLOSE': '关闭',
    'BUTTON_FINISH': '完成',
    'BUTTON_RESETGAME': '重置游戏数据',
    'TEXT_ALLOWDESKBG': '允许桌面背景',
    'TEXT_ALLOWCUSTOMGAME': '允许自定义游戏',
    'TEXT_NOREVERSE': '不可逆',
    'TEXT_RESET': '*需要重启。更改才会生效。',
    'MSG_ERROR': '错误',
    'MSG_ERROR_PATH_ERROR': '无法访问该路径。',
    'MSG_REMOVE_SAVE_DATA': '这将删除所有存档数据。确定吗？',
    'MSG_RESETGAMEDATA': '重置游戏数据',
}

root = sys.argv[1] if len(sys.argv) > 1 else 'build/cn'
n_files = 0
n_repl = 0
for dirpath, _d, files in os.walk(root):
    for fn in files:
        if not fn.endswith(('.tscn', '.tres')):
            continue
        p = os.path.join(dirpath, fn)
        s = open(p, encoding='utf-8', errors='replace').read()
        orig = s
        for k, v in KEYS.items():
            for pat in ('"%s"' % k, '\\"%s\\"' % k):
                if pat in s:
                    n_repl += s.count(pat)
                    rep = pat.replace(k, v)
                    s = s.replace(pat, rep)
        if s != orig:
            open(p, 'w', encoding='utf-8', newline='').write(s)
            n_files += 1
print('tr keys replaced: %d occurrences in %d files' % (n_repl, n_files))
