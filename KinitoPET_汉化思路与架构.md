# KinitoPET 配套汉化工程：总体思路与架构设计

> 适用目标：`D:\Games\KinitoPET\KinitoPET`（Godot 3.3.3 Mono 版）

---

## 一、 本地游戏资产摸底与技术现状

通过对 `D:\Games\KinitoPET\KinitoPET` 目录及核心资源包进行只读扫描，确认目标版本具备以下技术特征：

| 项目 | 实测详情 | 汉化影响评估 |
| :--- | :--- | :--- |
| **主程序与引擎** | `KinitoPET.exe` + `KinitoPET.pck`（`GDPC v1`，**Godot 3.3.3 Mono**） | 需使用支持 Godot 3.3.3 的解包/重编译与重打包方案 |
| **PCK 资源规模** | 共 `4001` 个文件（约 `706 MB`） | 体积较大，宜采用自动化流水线提取与增量校验打包 |
| **场景与资源文本** | `200` 个 `.tscn`、`123` 个 `.tres`、`11` 个 `.scn`；其中 **`54` 个文件含 `436` 行文本属性**（`text` / `bbcode_text` / `window_title` / `placeholder_text` / `dialog_text`） | 可直接解析与回填，需注意 BBCode 标签与文本框防截断 |
| **GDScript 脚本** | `50` 个已编译 `.gdc` 字节码；其中 **`35` 个含 `350` 条字符串常量** | 需反编译提取，且必须区分“剧情/UI文本”与“节点路径/信号/存档键” |
| **C# Mono 程序集** | `res://.mono/assemblies/Release/KinitoPET.dll`（`31,744` 字节；`.cs` 源文件在包内为 `1` 字节占位符） | 含 Win32 窗口标题/进程检测及部分桌面交互字符串，需经 IL 反编译后精准修补 |
| **内置翻译表** | `project.binary` 中注册了 `Translation.en.translation` / `ja` / `csv`，但包内仅含 `res://Translation/Translation.en.translation`（`1,779` 字节，`RSCC` ZSTD 压缩） | 绝大部分文案未接入 Godot `TranslationServer`，不能仅靠补充 `.translation` 解决 |
| **字体资源** | 包内含 `17` 个 `.ttf` 与 `2` 个 `.otf`；`Silver.ttf`（`3.57 MB`）与 `Font.ttf`（`5.92 MB`）为大字库字体，其余如 `OpenSans-Regular.ttf`、`SpecialElite-Regular.ttf`、`ComicNeue-Bold.ttf`、`W95FA.otf` 等为纯英文字体 | 必须对纯英文字体注入中文 Fallback 字体，避免界面出现方块乱码（`□`） |
| **外部附属文件** | `extra\msg1.vbs`、`extra\msg2.vbs`、`extra\article.png`（`6.6 MB`）、`extra\lense\lense.exe`（内置 **Godot 3.5.2** `GDPC` 的自包含可执行文件，含 `14` 个文件）等 | 需同步汉化 VBS 弹窗、关键文字图片及检查 `lense.exe` 内嵌文本 |

---

## 二、 核心设计思路与关键避坑原则

### 1. TTS 语音合成与屏幕字幕解耦（核心难点）
* 实测 `res://Script/TTS.gdc` 依赖 `res://tts/cmudict-0.7b.txt`（英文音素词典）与 `res://tts/sounds/*.ogg`，按英文单词查表拼接发声。
* **设计约束**：绝对**不能**将传入 TTS 语音引擎的字符串直接替换为汉字，否则查不到音素会导致 Kinito 失声甚至卡死。
* **解决方案**：在 `TTS` / 对话展示链路实施**双轨分离**——内部语音拼接队列继续传入**英文原文**，屏幕对话框/字幕渲染节点通过映射表查找并输出**中文译文**。

### 2. 系统标识符与可译文本严格隔离
* 游戏包含大量第四面墙（Meta）交互与本地系统检测，例如：
  * 存档与数据路径：`user://Kinitopet_DATA/SAVE.data`（`DATA.gdc`）
  * Win32 窗口/进程检测：`'Command Prompt'`、`'MSPaintApp'`、`'ExploreWClass'`、`'Microsoft.Media.Player'` 等（`KinitoPET.dll`）
  * 场景树节点路径与信号名（如 `PLAY/Room/Wall/Viewport/Splatter`、`timeout` 等）
* **设计约束**：禁止对 `.gdc` 和 `.dll` 进行全局字符串替换。必须基于上下文与字段语义建立白名单/人工复核机制，仅翻译纯展示文案，底层逻辑键值保持原样。

### 3. 外部脚本编码兼容
* `extra\msg1.vbs` 与 `extra\msg2.vbs` 由 Windows Script Host 执行 `msgBox(...)`。
* **设计约束**：在简体中文 Windows 环境下，无 BOM 的 UTF-8 会导致弹窗中文乱码；输出时必须采用 **UTF-16 LE（带 BOM）** 或 **GBK（CP936）** 编码。

### 4. 非破坏性部署与一键回滚
* 所有构建产物与脚本均在独立汉化工程目录生成，部署到 `D:\Games\KinitoPET\KinitoPET` 前自动备份原始文件（如 `KinitoPET.pck.bak`、`extra\*.bak`），支持随时一键恢复英文原版。

---

## 三、 总体工程架构（4 层流水线）

```mermaid
flowchart TD
    A["原始游戏资产<br/>KinitoPET.pck / lense.exe / extra/*"] --> B

    subgraph L1["Layer 1: 解包与逆向提取层"]
        B["PCK 解析器 & GDRE Tools"] --> B1[".tscn / .tres / .scn"]
        B --> B2[".gdc 反编译为 .gd"]
        B --> B3["KinitoPET.dll IL 反编译"]
        B --> B4["字体与 .stex/.png 资源"]
    end

    B1 & B2 & B3 & B4 --> C

    subgraph L2["Layer 2: 语料清洗与分层词库层"]
        C["可译文本抽取器（过滤路径/节点/Win32类名）"] --> C1["glossary.json 术语表"]
        C --> C2["分模块词库: P0主线 / P1细节 / P2周边"]
        C --> C3["tts_map.json 英文发音-中文显示双轨表"]
    end

    C1 & C2 & C3 --> D

    subgraph L3["Layer 3: 字体适配与构建回填层"]
        D1["Font Fallback 注入<br/>（像素/手写/等宽/系统UI匹配）"]
        D2[".tscn/.tres 回填 & 换行防截断"]
        D3[".gd 重编译为 .gdc + TTS 双轨钩子"]
        D4["KinitoPET.dll 安全修补"]
        D5["VBS（UTF-16LE）/ 图片 / lense.exe 同步汉化"]
    end

    D1 & D2 & D3 & D4 & D5 --> E

    subgraph L4["Layer 4: 打包交付与安装还原层"]
        E["Godot PCK 重封包器"] --> E1["汉化版 KinitoPET.pck + extra/ 覆盖包"]
        E1 --> E2["Install_CN & Restore_EN 一键备份/安装/还原脚本"]
    end
```

### 各层职责明细

#### Layer 1：解包与逆向提取层（Extractor）
1. **资源解包**：解析 `KinitoPET.pck` 与 `extra\lense\lense.exe` 内嵌 PCK，导出原始目录树。
2. **脚本与二进制资源还原**：使用 **GDRE Tools**（适配 Godot `3.3.3`）反编译 `50` 个 `.gdc` 为 `.gd`，将 `11` 个 `.scn` 与 `Translation.en.translation` 转换为可读写格式。
3. **C# 程序集分析**：解析 `KinitoPET.dll` 的 IL 指令与用户字符串表，定位所有 UI/系统弹窗文案与不可修改的 Win32 API 参数。

#### Layer 2：语料清洗与分层词库层（Translation Pipeline）
1. **自动化清洗与分类**：过滤 `res://` 路径、节点名、信号名、调试输出等非文本项，生成结构化 JSON/CSV 词库（含文件路径、节点/函数上下文、原文、译文、校对状态）。
2. **优先级分级**：
   * **P0（核心剧情与游玩）**：Kinito 对话与 TTS 字幕、Act1~Act3 主线、32 个模拟桌面应用（邮件、浏览器、设置、CMD、画图、扫雷、3D 弹球等）、结局诗与制作人员表。
   * **P1（环境与交互细节）**：新闻滚动条、调查问卷、弹窗提示、章节选择与设置菜单。
   * **P2（Meta 周边体验）**：`msg1.vbs`、`msg2.vbs`、`article.png`、`lense.exe` 及 PCK 内含英文文字的关键贴图。
3. **术语统一（`glossary.json`）**：提前锁定核心专有名词译法（如 `Kinito`、`KinitoPET`、`Jade`、`Sam`、`Web World` 等），确保全流程称呼与 Meta 暗示语气一致。

#### Layer 3：字体适配与回填构建层（Builder）
1. **字体审计与 Fallback 注入**：
   * 抽检 `Silver.ttf` 与 `Font.ttf` 的 CJK 字符覆盖度，确认无缺字。
   * 为 `OpenSans-Regular.ttf`、`W95FA.otf`、`ComicNeue-Bold.ttf`、`SpecialElite-Regular.ttf` 等纯英文字体对应的 `.tres` 资源配置 `DynamicFont.fallback`（按场景风格分别匹配点阵宋体/思源黑体/手写体等开源中文字体），在保留原版英文排版风格的同时消除中文方框。
2. **文本回填与代码构建**：
   * 自动回填 `.tscn` / `.tres` 属性文本，针对固定宽度按钮与标签检查溢出并做自动换行/字号微调。
   * 将修改后的 `.gd`（含 TTS 双轨查表逻辑）通过 Godot `3.3.3` 编译为 `.gdc`（或直接校验重写入脚本），确保字节码版本与主程序完全一致。
   * 对 `KinitoPET.dll` 仅针对纯展示文本进行重编译或 IL 常量修补。
   * 同步更新 `extra\msg1.vbs`、`extra\msg2.vbs`（UTF-16 LE BOM 编码）及必要贴图。

#### Layer 4：打包交付与安装还原层（Packer & Installer）
1. **重封包与完整性校验**：按 `GDPC v1`（Godot 3.3.3）标准对齐与 MD5 校验格式生成新版 `KinitoPET.pck`。
2. **一键部署工具**：提供 PowerShell / Bat 安装与还原脚本：
   * `Install_CN`：校验目标路径 `D:\Games\KinitoPET\KinitoPET`，自动备份原版文件，写入汉化版 `KinitoPET.pck` 与 `extra/` 文件。
   * `Restore_EN`：根据备份一键恢复原始英文版，不残留脏文件。

---

## 四、 实施里程碑规划

| 阶段 | 目标 | 关键交付物 |
| :--- | :--- | :--- |
| **Phase 1：提取与审计** | 搭建解包工具链，导出全部待译语料并完成字体 CJK 覆盖检测 | 全量词库初稿（JSON）、字体审计报告、`lense.exe` 文本排查结果 |
| **Phase 2：MVP 闭环验证** | 打通“字体 Fallback + 主菜单 + TTS 双轨字幕 + 重打包”最小闭环 | 可在实机正常启动、有英文配音且显示中文字幕的验证版 PCK |
| **Phase 3：全量汉化与适配** | 完成 P0/P1/P2 全文本翻译、DLL 修补、外部 VBS/图片汉化及 UI 排版修正 | 完整校对后的中文词库与修补后资源集 |
| **Phase 4：打包测试与交付** | 跑通主要章节、桌面应用与 Meta 交互，封装安装/还原脚本 | 最终配套汉化补丁包 + `Install_CN` / `Restore_EN` 脚本 |
