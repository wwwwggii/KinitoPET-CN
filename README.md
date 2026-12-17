# KinitoPET 简体中文汉化补丁

对应版本：Godot 3.3.3 Mono 版 `KinitoPET.pck`（4001 个资源文件）。

## 安装

以**管理员身份**打开 PowerShell，进入本目录，执行：

```powershell
.\Install_CN.ps1
```

脚本会：
1. 把原版 `KinitoPET.pck` 备份为 `KinitoPET.pck.bak`（只备份一次）；
2. 写入汉化版 `KinitoPET.pck`；
3. 备份并替换 `extra\msg1.vbs`、`extra\msg2.vbs`（UTF-16 LE BOM，避免中文乱码）。

默认游戏目录 `D:\Games\KinitoPET\KinitoPET`，不同则加参数：

```powershell
.\Install_CN.ps1 -GameDir "E:\Games\KinitoPET\KinitoPET"
```

## 还原英文原版

```powershell
.\Restore_EN.ps1
```

## 汉化范围

- **对话与字幕**：Act1 主线全部 Kinito 对话（1721 条动画字幕值）、章节选择、结局与制作人员表。
- **模拟桌面应用**：邮件（含隐藏剧情邮件 17 封）、浏览器与搜索结果、设置、画图、扫雷、弹珠、命令提示符、调查问卷、会员注册表单。
- **UI**：窗口标题、桌面图标名、按钮、设置项、目标提示条。
- **外部文件**：`extra\msg1.vbs`、`extra\msg2.vbs`。

## 技术说明

- **人物名保持原文**：Kinito、KinitoPET、Jade、Sam、Web World 等专有名词一律保留拉丁写法；`Sam the Sea Anenome` / `Jade the Jellyfish` 译为 `海葵 Sam` / `水母 Jade`。
- **TTS 语音不受影响**：游戏语音由英文音素词典拼接，字幕与语音走不同数据通路，因此只替换了显示文本。
- **字体回退**：游戏原有字体（FontB.otf、OpenSans、SourceCodePro 等）不含汉字，已为全部 222 个 `DynamicFont` 资源注入 `fallback/0`，回退到随包附带的像素中文字体 `CN/fusion12.ttf`（Fusion Pixel 12px，OFL 协议）。
- **运行时替换的占位符**保留原样：`[name]`、`[Term]`/`[term]`/`[TERM]`、搜索结果里的 `error`，以及 `[yes]`/`[island]` 等问卷标签。

## 已知限制

- 少数纯 ASCII 图形、终端输出、网址、`{{SECRET_*}}` 占位符按原样保留。
- 章节选择菜单的乱码渐变动画在中文下退化为同一行文字（中文无大小写）。
- `extra\article.png`、`extra\lense\lense.exe` 内的文字未汉化。

## 校验值

```
KinitoPET.cn.pck
SHA256: 4587fe3f68e51b2ce20df25a8a3260ed995947c7764ee932bc4607866a7eaf87
大小:   713,620,704 字节
```

## 目录内容

| 文件 | 说明 |
| :--- | :--- |
| `KinitoPET.cn.pck` | 汉化资源包（4002 个条目：原版 4001 + `CN/fusion12.ttf`） |
| `extra\msg1.vbs` / `msg2.vbs` | 汉化后的弹窗脚本（UTF-16 LE BOM） |
| `Install_CN.ps1` | 安装脚本（自动备份原版） |
| `Restore_EN.ps1` | 一键还原英文原版 |
