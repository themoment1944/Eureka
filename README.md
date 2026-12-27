# Scientific Plotting Workflow (`scientific-plotting-workflow`)

面向科研顶刊投稿的 **Antigravity Skill**（适配 *Nature*、*Science*、*PNAS*、*Powder Technology*、*Chemical Engineering Science*、*Bioresource Technology*、*Fuel* 及中文核心期刊）。

核心理念：**彻底消除“开盲盒式”画图返工** —— 先自动完成数据体检与同领域文献画法参考，再通过**精简两轮可点击向导**确认版面/字体与肉眼可见的高清色板，最后一次性输出 **≥ 600 DPI PNG + 可编辑 TrueType 矢量 PDF + 顶部参数集中的可复用 Python 源码**，并支持同论文多图一键风格继承。

---

## 核心特性

1. **后台全自动诊断 + 领域文献画法参考**
   - 支持本地路径/目录自动扫描与对话上传/粘贴数据（Excel / CSV / TSV，及按需触发的 HDF5 / 矢量场 / 粒子轨迹 / 多切面仿真数据）。
   - 自动核查维度、工况结构、缺失值与异常点，并严守**数据真实性红线**（绝不私自篡改、伪造或静默平滑原始数据）。
   - 联网检索同领域顶刊常见图表表现形式作为排布参考。
2. **极简两轮点选向导（说大白话，无代码术语负担）**
   - **第 1 轮卡片**：确认图表排布、误差展示方式与**语言字体三选一**（全英文 `Times New Roman` / 全中文 `宋体 SimSun` / 中英混排）。
   - **第 2 轮卡片**：根据实际图型（折线 / 柱状 / 散点 / 箱线 / 连续场）自动生成高清白底选色预览图，点选编号即可锁定或局部微调。
3. **同论文风格记忆（Style Lock）**
   - 自动保存 `plot_style.json`，同一篇论文绘制第 2、3、4 张图时可一键沿用相同字体、配色、字号与线宽。
4. **顶刊出图硬性底线与自检**
   - 同步导出 `>= 600 DPI` `.png` 与 `pdf.fonttype = 42` 可编辑矢量 `.pdf`；
   - 默认纯白底、关闭背景网格、刻度朝内、稀疏打点、防图例遮挡、中英混排含公式零“豆腐块”。

---

## 选色预览图示例（由 `scripts/preview_palettes.py` 自动生成）

### 1. 离散 / 多工况折线图预览（`--chart-type line`）
![Discrete Line Palettes Preview](assets/palette_preview_line.png)

### 2. 分组柱状图色感预览（`--chart-type bar`）
![Discrete Bar Palettes Preview](assets/palette_preview_bar.png)

### 3. 连续场 / 热图 / 方向场色图预览（`--mode continuous`）
![Continuous Colormaps Preview](assets/palette_preview_continuous.png)

---

## 目录结构

```text
scientific-plotting-workflow/
├── SKILL.md                          # 核心指令：两轮点选向导、双输入支持、字体三选一、600 DPI 双格式导出与顶刊规范
├── scripts/
│   └── preview_palettes.py           # 高清色板预览脚本（支持 line / bar / scatter / box / continuous 与自定义微调）
├── references/
│   └── palettes_and_styles.md        # 顶刊配色 HEX 清单、期刊尺寸字号表、中英混排防乱码配方与 plot_style.json 规范
├── assets/                           # 示例色板预览图（纯模拟数据生成，不含任何实验数据）
├── .gitignore                        # 忽略实验数据、本地成图与缓存文件
└── README.md                         # 本使用说明
```

---

## 安装方法（Antigravity）

将本仓库克隆到全局用户 Skill 目录即可在所有工作区自动生效：

```bash
# Windows (PowerShell)
git clone https://github.com/themoment1944/scientific-plotting-workflow.git "$HOME\.agents\skills\scientific-plotting-workflow"

# macOS / Linux
git clone https://github.com/themoment1944/scientific-plotting-workflow.git ~/.agents/skills/scientific-plotting-workflow
```

### 运行依赖

- Python ≥ 3.9，安装 `matplotlib >= 3.7`、`numpy >= 1.23`（或安装 [uv](https://docs.astral.sh/uv/) 通过 `uv run` 自动免配置运行）。
- Windows 原生自带 `宋体 (SimSun)` 与 `Times New Roman`，开箱即用；macOS / Linux 如需中英混排还原完全一致字形，请安装对应字体或使用系统宋体回退。

---

## 单独运行色板预览脚本

```bash
# 预览离散配色（按目标图型匹配：line | bar | scatter | box）
python scripts/preview_palettes.py --mode discrete --chart-type line --n-series 6 --output palette_preview.png

# 预览分组柱状图色感
python scripts/preview_palettes.py --mode discrete --chart-type bar --n-series 4 --output bar_preview.png

# 预览连续场 / 热图 / 发散色图（含黑白打印灰度核查条）
python scripts/preview_palettes.py --mode continuous --output cmap_preview.png

# 自定义临时微调色板预览
python scripts/preview_palettes.py --ids 1,2,8 --custom "MyFocus:#D62728,#1F77B4,#2CA02C,#7F7F7F" --output custom_preview.png
```
