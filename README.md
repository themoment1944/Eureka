# 科研绘图助手（`scientific-plotting-workflow`）教程

> 把实验或仿真数据直接丢给 AI，动鼠标点两轮简单选项（或者直接发一张好看的论文截图），就能一次性生成达到科研期刊投稿标准的高清图（≥ 600 DPI PNG + 可编辑矢量 PDF + 可复用 Python 源码）。

---

## 一、装之前准备什么？（只需要做一次）

1. **Python（3.9 或以上版本）**：用来在本地自动运行出图脚本。
2. **画图需要的小工具包**（两种方法二选一）：
   - **方法 A（推荐）**：安装 [uv](https://docs.astral.sh/uv/)，之后脚本缺什么包会自动补齐。
   - **方法 B（直接装）**：打开终端运行下面一行：
     ```bash
     pip install matplotlib numpy pandas openpyxl h5py
     ```

---

## 二、怎么装到电脑上？

### 情况 1：你在用 Antigravity（推荐，体验最完整）

- **方法 1：直接让 Antigravity 一句话自动装（不用自己开终端）**

  打开 Antigravity 对话框，直接把下面这句话发给它就行：

  ```text
  请帮我把这个 GitHub 仓库安装成我的全局 Antigravity Skill，并顺便检查画图需要的 Python 依赖（matplotlib、numpy、pandas、openpyxl）：https://github.com/themoment1944/scientific-plotting-workflow
  ```

- **方法 2：自己打开终端运行一行命令**

  ```powershell
  # Windows (PowerShell)
  git clone https://github.com/themoment1944/scientific-plotting-workflow.git "$HOME\.gemini\config\skills\scientific-plotting-workflow"
  ```

  ```bash
  # macOS / Linux
  git clone https://github.com/themoment1944/scientific-plotting-workflow.git ~/.gemini/config/skills/scientific-plotting-workflow
  ```

  装好之后**新开一个对话**，在电脑上任何一个文件夹里干活都能自动生效。

### 情况 2：你在用 Claude Code / Cursor / Codex 等其他本地 AI 工具

把整个 `scientific-plotting-workflow` 文件夹放到对应工具的 `skills/` 目录里就行（例如 `.claude/skills/`、`.cursor/skills/` 或 `.agents/skills/`）。  
*小区别：没有弹窗选项按钮的工具会自动改用文字分两轮列出 1、2、3 让你打数字回复，核心流程一样能走通。*

### 情况 3：你只用网页版大模型（ChatGPT / Claude / DeepSeek / Kimi 等）

把仓库里的 `SKILL.md` 和 `references/palettes_and_styles.md` 两个文件直接上传给网页版 AI，让它严格按说明写绘图代码；选颜色时直接看下方色板预览图报编号，最后把 `.py` 代码复制到自己电脑运行即可。

---

## 三、装好后怎么用？（日常 4 步）

**平常在 Antigravity 里怎么调用它？**
- **点名调用（最稳）**：发数据时说一句 `用 scientific-plotting-workflow 这个 skill 帮我画这份数据`，或者 `用科研绘图 skill 帮我处理这份表格`。
- **自然说话自动触发**：不记名字也行，直接发数据说 `帮我把这份数据画成论文用的高清图`，Antigravity 会自动识别并按这套流程执行。

把 Excel、CSV 表格发给 AI（本地路径、直接上传或粘贴表格都行），按下面 4 步走：

1. **第一步：AI 自己先“体检”数据**  
   自动检查表格结构、缺失值与异常点，并联网参考同领域顶刊常见画法，只用 3、4 句大白话汇报结果，绝不私自篡改原始数据。
2. **第二步：点第 1 轮卡片（选排布、误差和字体）**  
   点选图表排布方式、误差展示方式与文字字体（全英文 `Times New Roman` / 全中文 `宋体` / 中英混排）。
3. **第三步：看选色图，点第 2 轮卡片（肉眼挑颜色）**  
   AI 按本次实际图型（折线、柱状、散点、箱线或热图）现场生成一张白底高清选色预览图，肉眼对比后点编号即可锁定，也可点 `Other` 补充局部微调。
4. **第四步：坐等收图（AI 会先自己检查一遍）**  
   出图后 AI 先放大自检（确认无文字重叠、无图例遮挡、无中文方块、无背景网格），再同时交付：
   - **高清图片（`.png`，≥ 600 DPI）**：直接插 Word / PPT
   - **可编辑矢量文件（`.pdf`）**：直接投稿或后期无损排版
   - **可复用 Python 源码（`.py`）**：数据路径、色号、字号、线宽都集中在文件顶部，换数据改两行即可重出

---

## 四、5 种其它功能

1. **发配色截图 → 精准吸色**：把喜欢的色卡或论文配图截图连同数据发给 AI，自动提取真实 HEX 色号套用（也可永久收录进配色库）。
2. **发论文插图截图 → 照着风格画**：截取目标期刊的参考插图连同你的数据一起发给 AI，自动复刻其版面排布、线条/误差样式、图例位置与色系，并用你自己的真实数据成图（注：纯手绘 3D 装置图/机理图建议单独绘制后拼接）。
3. **直接上传参考论文 PDF**：上传目标期刊近期参考文章 PDF，对齐其图表画风与物理量单位规范。
4. **同论文画第 2、3、4 张图 → 一键沿用风格**：出图目录会自动保存 `plot_style.json`，画本论文后续图时在第 1 轮卡片直接点“沿用本论文已定风格”，整篇论文视觉完全统一。
5. **仿真数据专项支持**：遇到 Fluent / COMSOL 导出的 `.h5`、速度矢量场、粒子轨迹或多切面云图时自动激活仿真选项，统一多子图色标并防止箭头拥挤。

---

## 五、直接复制的提问模板

| 我想干嘛 | 直接把这句话发给 AI（附上数据或路径） |
| :--- | :--- |
| **正常画第一张图** | `用科研绘图 skill 帮我处理这份数据，准备投 Powder Technology。` |
| **照着喜欢的插图截图画** | `参考这张截图的排版风格和颜色，用这份数据帮我画一张同款图，字体用全英文。` |
| **只借用某张截图的颜色** | `用这张截图里的颜色帮我画这份数据，排版按流程让我选一下。` |
| **参考整篇文献的画风** | `我上传了一篇参考论文，帮我对齐里面 Fig. 3 的风格来画这份数据。` |
| **同一篇论文画下一张图** | `沿用上一张图的论文风格，直接帮我画这份新表。` |
| **赶时间，一步直接出图** | `跳过前面的选择步骤，按默认顶刊风格（中英混排）直接帮我出 600 DPI 成品图。` |
| **画完后想微调细节** | `整体满意，帮我把文字改成全英文、去掉局部放大框，把 20 Hz 那条线改红色加粗重出。` |

---

## 六、内置选色预览效果示例

### 1. 离散 / 多工况折线图预览（`--chart-type line`）
![Discrete Line Palettes Preview](assets/palette_preview_line.png)

### 2. 分组柱状图色感预览（`--chart-type bar`）
![Discrete Bar Palettes Preview](assets/palette_preview_bar.png)

### 3. 连续场 / 热图 / 方向场色图预览（`--mode continuous`）
![Continuous Colormaps Preview](assets/palette_preview_continuous.png)

---

## 七、平时使用注意事项

1. **不同论文尽量分文件夹放**：风格记忆文件 `plot_style.json` 保存在出图目录中，分文件夹放不会串味；若放同一目录画另一篇论文，第 1 轮选“重新定制”即可。
2. **Mac / Linux 电脑的中文字体**：Windows 自带宋体与 Times New Roman；Mac / Linux 投英文期刊直接选“全英文”最稳，画中文图建议提前安装对应字体。
3. **不同大模型的效果区别**：在 Antigravity 中使用支持看图的旗舰模型效果最好（出完图会自动检查重叠）；纯文本或网页版模型可能需要肉眼看图后再补充微调。
4. **注意实验数据保密**：本工具在本地运行，数据不离机；若同步项目到公开 GitHub 仓库，请确认未发表的原始表格与成品图没有一起提交（`.gitignore` 已默认忽略常见数据格式）。

---

## 目录结构

```text
scientific-plotting-workflow/
├── SKILL.md                          # 核心指令：两轮点选向导、参考图/论文复刻、字体三选一与 600 DPI 双格式导出
├── scripts/
│   └── preview_palettes.py           # 高清色板预览脚本（支持 line / bar / scatter / box / continuous 与自定义微调）
├── references/
│   └── palettes_and_styles.md        # 顶刊配色 HEX 清单、期刊尺寸字号表、中英混排防乱码配方与 plot_style.json 规范
├── assets/                           # 示例色板预览图（纯模拟数据生成，不含任何实验数据）
├── .gitignore                        # 忽略实验数据、本地成图与缓存文件
└── README.md                         # 本使用教程
```
