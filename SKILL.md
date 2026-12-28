---
name: Eureka
description: >-
  Publication-grade scientific plotting workflow for top academic journals (Nature,
  Science, PNAS, Powder Technology, Chemical Engineering Science, and Chinese core
  journals). Automates data diagnosis and field-specific literature plotting-style
  lookup, guides the user through a plain-language 2-round clickable wizard (layout
  & typography -> chart-type-matched visual palette preview), supports per-paper
  style inheritance via plot_style.json, and exports >= 600 DPI PNG + editable
  vector PDF with reusable Python scripts.
---

# 科研顶刊级绘图标准化工作流 (`Eureka`)

本 Skill 的核心原则是**消除“开盲盒式”返工，同时把交互做到极简、说大白话、点选即可完成**：
遵循 **“后台静默诊断与查文献画法 → 第 1 轮卡片定布局与字体 → 第 2 轮看对应图型色板图点选配色 → 一次性输出 ≥ 600 DPI 双格式成品 + 可复用源码 + 论文风格记忆”**。

> **硬性执行闸门（Hard Gate）**
> 1. 除非用户明确说明“跳过预设直接画”，或在已有 `plot_style.json` 时选择了“沿用本论文已定风格直接出图”，否则**严禁在首轮直接输出最终代码或成品图**。
> 2. **严禁仅用纯文字或 HEX 色号让用户盲选配色**：选色前必须运行 [scripts/preview_palettes.py](./scripts/preview_palettes.py) 生成匹配本次图表类型的高清白底预览图。
> 3. **交互原则（说人话 + 点选卡片）**：面向用户汇报与提问时**严禁堆砌代码/排版术语**（如 `markevery`、`fill_between`、`alpha`、`direction='in'`、`pdf.fonttype=42`、`mathtext` 等均由 AI 在后台默默落实，不要念给用户听）；所有决策通过 `ask_question` 弹出**可点击选项卡片**分两轮完成，不要把一堆问题塞在一段话里让用户手动打字。

---

## 运行环境与双执行模式

- **Antigravity 自动化模式（默认，有代码执行与联网能力）**：
  - 自动读数据 + 联网检索同领域顶刊常见画法 + 运行 `preview_palettes.py` 生成选色图 + 用 `ask_question` 分两轮引导用户点选 + 自动出 `>= 600 DPI` PNG/PDF 并用 `read_file` 自检无瑕疵后交付，同时保存 `.py` 源码与 `plot_style.json`。
- **常规脚本模式（无代码执行环境时）**：
  - 同样走完简明大白话确认流程，最终输出顶部 `CONFIG` 参数集中、注释完整、开箱即用的完整 `.py` 脚本与运行说明。

---

## 数据输入与双数据模式

- **双输入支持**：同时支持用户给出**本地文件/文件夹路径**（自动扫描）或**在对话中直接上传/粘贴数据**（自动落盘保留原始文件不篡改）。
- **参考风格输入（可选捷径）**：
  - **配色截图**：用户上传喜欢的色卡或配图截图时，使用 Python 精确提取像素 HEX 色号直接套用（并可按用户要求永久收录进配色库），无需再走通用 8 色板预览。
  - **目标版式截图 / 参考论文 PDF**：用户上传标杆插图截图或目标期刊论文 PDF 时，自动拆解其版面排布、线条/误差样式、图例与标注风格并对齐复刻到用户自己的原始数据上（严禁抄袭或篡改数据；仅限数据驱动图表，纯手绘 3D 装置/机理图需提示拆分处理）。若用户已明确“照这张图风格来”，仅需确认字体语言等少量关键项即可直达出图。
- **常规主力模式（默认）**：Excel（`.xlsx`/`.xls`）、CSV（`.csv`）、TSV（`.tsv`）等表格数据（折线图、误差带/误差棒图、分组柱状图、散点图、双 Y 轴图、箱线图/小提琴图、热图、多面板组合图等）。
- **特殊仿真数据模式（按需触发特例，平时不干扰常规绘图）**：仅当检测到 `.h5` / `.dat.h5` / `.cas.h5` 或用户明确要求矢量场（速度/位移箭头）、粒子轨迹、多时刻/多高度切面对比时激活，参数规范见 [references/palettes_and_styles.md](./references/palettes_and_styles.md) 第四节。

---

## 精简两轮向导工作流（核心执行逻辑）

### 后台静默阶段（第一步：数据诊断 + 风格记忆检查 + 同领域顶刊画法检索）

此阶段由 AI **全自动完成，无需打断用户**（仅当发现严重缺失、明显异常值或不确定该画哪几列时，才先发简短确认）：

1. **数据解析与真实性红线**：
   - 自动读取数据维度、列名、分组工况数、数值范围、单位、误差列及缺失/异常情况。
   - **数据真实性红线**：严禁私自篡改、插值伪造或静默剔除/平滑原始数据；若噪点较大建议平滑或物理边界截断（如非负物理量误差下界），必须征得同意并在图注注明。
2. **检查同论文风格继承（Style Lock）**：
   - 检查当前工作区或输出目录是否已存在 `plot_style.json`（规范见 [references/palettes_and_styles.md](./references/palettes_and_styles.md) 第六节）。若存在，记录已保存的期刊风格、字体与配色，准备在第 1 轮卡片提供“一键沿用”快捷项。
3. **同领域顶刊画法参考检索（有联网工具时默认执行）**：
   - 根据数据识别出研究主题与物理量，调用 `search_web` 做 1 次快速定向检索（例如查询近 1–3 年该领域顶刊对同类数据的常见图表表现形式：如单图双轴 vs 并排多面板、是否常用局部放大或衍生指标等）。
   - 将检索结果提炼为 **1 句大白话参考结论**，用于支撑第 1 轮卡片中的推荐布局（如受付费墙限制仅参考公开图注/排版惯例，如实简述即可，绝不编造未看过的文献细节）。

---

### 第 1 轮向导卡片（简明汇报 + `ask_question` 定布局与字体）

先用 **3–4 行极简大白话** 向用户汇报后台诊断结果（数据量与工况结构、核心变化趋势、是否发现缺失/异常、以及一句同领域顶刊常见画法参考），**紧接着立即调用 `ask_question` 弹出第 1 轮可点击卡片**：

- **若检测到已有 `plot_style.json`**：
  - 增加一个快捷选项或单独首题：`(Recommended) 沿用本论文已定风格直接出图（<字体> + <配色名>）` vs `重新定制这张图的布局与配色`。若用户选“沿用”，在确认完本图布局后直接跳至出图阶段！
- **标准第 1 轮卡片问题（2–3 题，全部用大白话，首选标注 `(Recommended)`）**：
  1. **图表怎么排布？**（结合数据与领域顶刊参考给出 2–3 个直白方案，例如：`左右并排双图，最清爽易对比（推荐）` / `合在一张图里用左右双纵轴` / `拆成两张独立单图`；如适合加末段局部放大也可直接放进选项描述里）。
  2. **波动/误差怎么展示？**（仅当数据包含标准差/误差列或明显重复波动时出现，如：`半透明阴影带（推荐，曲线多时不乱）` / `每隔一段画误差棒` / `只画均值线不画误差`）。
  3. **文字和字体选哪种？（每次必给三选一，默认加粗更清晰）**
     - `(Recommended) 中英混排：中文加粗宋体（华文中宋）+ 英文与数字 Times New Roman 加粗`（中文对话默认放首位，英文对话则把全英文放首位）
     - `全英文：Times New Roman（默认加粗）`
     - `全中文：加粗宋体（华文中宋 / 无则回退黑体或宋体）`
     - *说明：默认全图采用加粗字体以增强缩放后的清晰度；出图后也随时支持按用户要求放大/缩小字号、加粗或改回常规细体。*

---

### 第 2 轮向导卡片（生成对应图型的高清选色图 + `ask_question` 点选配色）

收到第 1 轮点击结果后，根据用户选定的图表类型（折线 `line` / 柱状 `bar` / 散点 `scatter` / 箱线 `box` / 连续场 `continuous`）和实际系列数：

1. **运行色板预览脚本生成“同图型”高清预览 PNG**：
   - 优先使用 `python`，缺库时无缝使用 `uv run --offline --with matplotlib --with numpy` 调用 [scripts/preview_palettes.py](./scripts/preview_palettes.py)：
   ```bash
   # 离散 / 多工况对比：务必用 --chart-type 匹配本次实际图表类型（line | bar | scatter | box）
   uv run --offline --with matplotlib --with numpy "<skill_dir>/scripts/preview_palettes.py" --mode discrete --chart-type line --n-series 6 --output "<output_dir>/palette_preview.png"

   # 连续场 / 热图 / 方向场色图预览
   uv run --offline --with matplotlib --with numpy "<skill_dir>/scripts/preview_palettes.py" --mode continuous --output "<output_dir>/cmap_preview.png"

   # 混合图表或按 --ids 精选 6~8 套
   uv run --offline --with matplotlib --with numpy "<skill_dir>/scripts/preview_palettes.py" --ids 1,2,3,4,5,6,9a,10a --chart-type bar --output "<output_dir>/palette_preview.png"
   ```
2. **展示预览图链接 + 弹出第 2 轮配色点选卡片**：
   - 在简短文字中给出 `palette_preview.png` 的点击链接，并用 1–2 句话点出最契合当前数据结构和图表类型的 2 个推荐色板；
   - 立即调用 `ask_question` 弹出**配色编号选择卡片**（将最推荐的配色放首位标 `(Recommended)`，覆盖预览图中的 6–8 套编号；用户也可直接点 `Other` 输入局部微调，如“选 1，但把主曲线改成正红”）。

---

### 第四步：后台静默出图、肉眼自检与归档交付

收到第 2 轮配色确认后，直接执行最终出图（所有顶刊排版细节在后台默默落实到位）：

1. **顶部配置区集中化（源码可复用）**：
   生成的 `.py` 脚本顶部必须集中放置 `CONFIG` 配置区（数据路径、输出目录、文件名前缀、`DPI >= 600`、`FONT_MODE`、`FIGSIZE`、`PALETTE`、`FONT_SIZES`、`LINE_WIDTH` 等），方便后续换数据一键重出。
2. **固定同步导出两种格式（仅需 `.png` 和 `.pdf`）**：
   - **高分辨率 PNG（`.png`）**：`dpi=600`（或用户指定 ≥ 600），`bbox_inches='tight'`，白底无锯齿；
   - **可编辑矢量 PDF（`.pdf`）**：同锁定 `dpi=600`（内嵌光栅元素同样高分辨率），强制 `pdf.fonttype = 42` 与 `ps.fonttype = 42` 保证文字为可编辑 TrueType 字体。
3. **保存同论文风格配置（Style Lock）**：
   - 在输出目录（或工作区）自动保存/更新 `plot_style.json`，记录本次锁定的期刊尺寸、字体模式、配色 HEX、字号、线宽与误差样式，供本论文下一张图一键继承。
4. **交付前强制肉眼自检**：
   - 必须调用 `read_file` 查看刚生成的 `.png` 成品图，逐项核查下节全部 6 条顶刊底线；发现任何重叠、遮挡、裁切、缺字方块或网格残留，立即修复重出直至无瑕。
5. **简洁交付**：
   - 附上 `.png`、`.pdf`、`.py` 源码及 `plot_style.json` 链接，用 3–4 行简明语言汇总参数，提示后续改图或画本论文下一张图可直接说“沿用风格画新表”。

---

## AI 后台静默落实的顶刊硬性底线（无需向用户念术语，但出图必查）

具体参数与字体实测代码片段见 [references/palettes_and_styles.md](./references/palettes_and_styles.md)：

1. **分辨率与真实印刷尺寸**：`dpi >= 600`；单栏约 `3.5 in`，双栏约 `7.0 in`，严禁超大画布缩小塞论文导致字号失真。
2. **背景与坐标轴卫生**：纯白底、默认彻底关闭背景网格（`ax.grid(False)`）、刻度线朝内（`direction='in'`）、边框线宽协调（`0.8–1.2 pt`）。
3. **防遮挡与防裁切**：图例绝不允许压在曲线/柱体/峰值上，优先放于顶部/外侧横向排布；合理留白与 `bbox_inches='tight'` 杜绝文字裁切或子图挤压。
4. **连续实线优先与密集点优化**：
   - **折线/曲线默认全部使用连续实线（`'-'`）**，优先靠高辨识度配色 + 稀疏 Marker（数据点极密且走势分明时可纯实线无 Marker）区分，**不再默认自动加虚线导致线条断续**；仅当用户明确要求用虚实线区分“实验 vs 仿真 / 成对对照”或同图超过 6 条曲线实在难以区分时，才按需启用虚线。
   - 若原始数据噪点明显、用户希望线条更丝滑，可在征得同意后采用“原始实测点 + 拟合/平滑连续实线”并在图注中如实说明，绝不私自篡改数据。
   - 使用 Marker 且数据点密集时，必须使用 `markevery` 稀疏打点，防止 Marker 糊成粗线。
5. **默认加粗字体、中英混排与负号零乱码**：
   - **默认全图字体加粗**（`font.weight = 'bold'`、`axes.labelweight = 'bold'`），英文/数字用 `Times New Roman Bold`，中文用 `STZhongsong`（华文中宋，真粗宋体，避免 `SimSun` 无粗体变细；缺失时回退 `SimHei / Microsoft YaHei Bold / SimSun`）；同时在脚本顶部留 `FONT_WEIGHT = "bold"`，随时可一键改回 `"normal"` 或单独放大字号。
   - 强制 `axes.unicode_minus = False`；物理量变量斜体、单位正体；含 `$...$` 数学公式的中英混排严格按 `references/palettes_and_styles.md` 的 `mathtext.fontset = 'custom'` + `mathtext.sf = 'STZhongsong'`（细体模式为 `'SimSun'`）方案，杜绝任何中文“豆腐块”。
6. **热图与多子图一致性**：热图数值小数位统一简洁且按底色自动切黑白字；多子图云图/热图/切面强制共享 `vmin`/`vmax` 与单一 `Colorbar`；全图字号层级与子图编号 `(a)(b)(c)` 风格严格统一。
