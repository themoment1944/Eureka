# 科研顶刊配色库、期刊版面尺寸与样式参数参考

本参考文档供 `Eureka` Skill 在**第二步（绘图方案预设）**、**第三步（色板多选）**与**第四步（最终出图）**查阅使用。支持随时按相同格式扩充自定义配色。

---

## 一、内置顶刊配色库（HEX 清单）

### 1. 离散 / 多工况对比系列（编号 1–8）

| 编号 | 配色名称 | 主色 HEX 清单（按推荐优先级排序） | 风格特征与适用场景 |
| :--- | :--- | :--- | :--- |
| **1** | **Nature (NPG)** | `#E64B35`, `#4DBBD5`, `#00A087`, `#3C5488`, `#F39B7F`, `#8491B4` | 珊瑚红、青蓝、深蓝，现代均衡；适用于通用多工况折线、柱状与箱线图（扩展备用：`#91D1C2`, `#DC0000`, `#7E6148`） |
| **2** | **Science (AAAS)** | `#3B4992`, `#EE0000`, `#008B45`, `#631879`, `#008280`, `#BB0021` | 高饱和经典强对比，视觉极显眼；适用于需强烈突出主曲线或核心对照组的图表 |
| **3** | **Okabe-Ito（高辨识度 / 色盲友好）** | `#E69F00`, `#56B4E9`, `#009E73`, `#0072B2`, `#D55E00`, `#CC79A7` | 国际公认色盲友好（CVD-safe），多曲线频繁交叉时区分度极高（扩展备用：`#000000`, `#F0E442`） |
| **4** | **Paired 2×2（成对分组对照）** | `#1F78B4`, `#A6CEE3`, `#E31A1C`, `#FB9A99`, `#33A02C`, `#B2DF8A` | 深浅两两成对（蓝/浅蓝、红/浅红、绿/浅绿）；适用于“实验 vs 仿真”“处理前 vs 处理后”等成对对照工况 |
| **5** | **Lancet（沉稳高对比）** | `#00468B`, `#ED0000`, `#42B540`, `#0099B4`, `#925E9F`, `#FDAF91` | 深海蓝 + 正红主调，学术厚重感强；适用于工程、化工、能源及医学顶刊严肃风格 |
| **6** | **PNAS / Academic Classic** | `#264653`, `#2A9D8F`, `#E9C46A`, `#F4A261`, `#E76F51`, `#6D597A` | 耐看柔和、低刺眼度；适用于多面板组合图（2×2、2×3）与长周期趋势对比 |
| **7** | **Dusk Violet & Pine Teal（高级冷暖撞色）** | `#5B4B8A`, `#2A8C7B`, `#9B8EC4`, `#C87D55` | 紫青暖橙撞色，高级感与辨识度兼备；适合 2–4 组核心系列对比（5–6 组可扩展：`#355C7D`, `#E2A86B`） |
| **8** | **经典蓝红强对比（Blue–Red High Contrast）** | `#08306B`, `#2171B5`, `#6BAED6`, `#FB6A4A`, `#CB181D`, `#67000D` | 深蓝系与正红/砖红系阶梯搭配；适用于冷/热、正/负、低/高参数梯度或双极工况对比 |

> **多系列扩展原则**：6 条及以内的多工况曲线**默认全部采用连续实线（`'-'`）**，通过高对比顶刊配色 + 稀疏 Marker 清晰区分，保证曲线视觉流畅连续；仅当需要突出“实验 vs 仿真”成对对照、黑白打印要求，或同图超过 6 条实在难以区分时，才按需启用虚线（`'--'`, `'-.'`, `':'`）。超过 6 条时优先拆分为多面板子图。

### 2. 连续场 / 热图 / 方向场系列（编号 9–11）

| 编号 | 色图名称 | Matplotlib Colormap 标识 | 特征与适用场景 |
| :--- | :--- | :--- | :--- |
| **9** | **Viridis / Cividis** | `viridis`, `cividis` | 感知均匀（perceptually uniform）顺序色图，灰度/黑白打印下依然保持单调明暗层次；适合浓度、温度、压力、误差幅值等非负标量场 |
| **10** | **RdBu_r / Coolwarm** | `RdBu_r`, `coolwarm` | 蓝-白-红对称发散色图，以零值或基准值为中心；适合正负偏差、速度分量、相关性矩阵与方向对比（建议配合 `TwoSlopeNorm(vcenter=0)`） |
| **11** | **Plasma / Turbo** | `plasma`, `turbo` | 高对比度、多色阶细节突出；适合复杂流场云图、多相流分布与高度切面展示（注意：`turbo` 为改进版彩虹色图，仍需确认期刊对彩虹色图的接受度） |

### 3. 如何扩充配色库

1. 在本文档对应表格中追加新编号与 HEX 清单。
2. 同步在 `scripts/preview_palettes.py` 的 `DISCRETE_PALETTES` 或 `CONTINUOUS_PALETTES` 字典中添加条目。
3. 临时单次预览也可直接通过 CLI 参数传入：`--custom "MyStyle:#1B9E77,#D95F02,#7570B3,#E7298A"`。

---

## 二、各期刊版面尺寸与字号参数参考表

### 1. 期刊真实印刷宽度基准

| 目标期刊 / 出版商 | 单栏宽度 (Single) | 1.5 栏宽度 | 双栏宽度 (Double) | 典型单图高宽比 | 风格备注 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nature / Nature 子刊** | `89 mm` (`3.50 in`) | `120–136 mm` (`4.7–5.35 in`) | `183 mm` (`7.20 in`) | `0.72–0.85` | 极简克制，子图标签常用小写加粗 **a**, **b** 或 `(a)` `(b)` |
| **Science / Science Advances** | `55–85 mm` (`2.25–3.35 in`) | `120 mm` (`4.72 in`) | `175–183 mm` (`6.9–7.2 in`) | `0.75–0.85` | 高对比清晰线条，标注紧凑，严禁冗余装饰 |
| **PNAS** | `87 mm` (`3.42 in`) | `114 mm` (`4.49 in`) | `178 mm` (`7.00 in`) | `0.72–0.82` | 经典学术风，多面板常见 |
| **Elsevier 工程/化工类**<br>（*Powder Technology*、<br>*Chemical Engineering Science* 等） | `90 mm` (`3.54 in`) | `140 mm` (`5.51 in`) | `190 mm` (`7.48 in`，常用 `7.0 in`) | `0.72–0.80` | 四周边框闭合或双边刻度朝内，工程物理量单位规范（变量斜体、单位正体） |
| **ACS / IEEE** | `84–89 mm` (`3.3–3.5 in`) | — | `178 mm` (`7.00 in`) | `0.70–0.80` | 线宽稍扎实，图例精简不占面积 |
| **中文核心期刊**<br>（《化工学报》《工程热物理学报》等） | `75–80 mm` (`3.0–3.15 in`) | — | `150–170 mm` (`5.9–6.7 in`) | `0.72–0.80` | 中文常用宋体、数字/字母 Times New Roman，六号/小五号字（7.5–9 pt） |

### 2. 多面板组合图推荐画布尺寸 (`figsize`, 单位: inch)

| 版面布局 | 推荐宽度 (`in`) | 推荐高度 (`in`) | 适用场景 |
| :--- | :--- | :--- | :--- |
| **1×1（单栏主图）** | `3.5` | `2.6–2.9` | 单工况/多工况单图对比 |
| **1×2（双栏横向双图）** | `7.0` | `2.8–3.2` | 左右双指标或双条件对比（可共享 Y 轴） |
| **1×3（双栏横向三图）** | `7.0` | `2.4–2.7` | 三个时刻/高度切面或三参数对比（强制统一 Colorbar） |
| **2×2（双栏四宫格）** | `7.0` | `5.2–5.8` | 经典四面板机理与性能综合图 |
| **2×3（双栏六宫格）** | `7.2` | `4.6–5.2` | 多因素敏感性分析或多时刻演化 |

### 3. 字号层级与线条/刻度规范（基于真实印刷尺寸）

| 元素 | 单栏图 (`~3.5 in`) | 双栏/多面板图 (`~7.0 in`) | 硬性规范 |
| :--- | :--- | :--- | :--- |
| **坐标轴标题 (`axes.labelsize`)** | `9–10 pt` | `9–11 pt` | 物理量变量斜体、单位正体，如 `$v$ (m/s)` 或 `$\Delta P$ (kPa)` |
| **刻度数字 (`xtick/ytick.labelsize`)** | `8–9 pt` | `8–9.5 pt` | 刻度线朝内 `direction='in'`，主刻度长 `3.5–4.0 pt`，次刻度 `2.0 pt` |
| **图例文字 (`legend.fontsize`)** | `7.5–8.5 pt` | `8–9 pt` | 默认去边框 `frameon=False` 或极淡半透明框，**严禁遮挡数据** |
| **子图编号 `(a)` `(b)` `(c)`** | `9.5–10.5 pt`（加粗） | `10–11 pt`（加粗） | 统一置于左上角（框内空白处或框外左上角），全图对齐一致 |
| **图内数值标注 / 热图文字** | `7–8 pt` | `7–8.5 pt` | 统一简洁小数位（如 `.2f` 或 `.1f`），根据底色明暗自动切换黑白字色 |
| **坐标轴边框 (`axes.linewidth`)** | `0.8–1.0 pt` | `0.9–1.2 pt` | 默认关闭背景网格线 `ax.grid(False)` |
| **主数据曲线 (`linewidth`)** | `1.5–2.0 pt` | `1.5–2.2 pt` | 重点主工况可略加粗（如 `2.0–2.2 pt`），辅助参考线 `1.0–1.2 pt` |
| **数据点标记 (`markersize`)** | `4.0–5.0 pt` | `4.5–5.5 pt` | 密集点必须使用 `markevery`（如 `max(1, len(x)//15)`）稀疏打点 |
| **误差棒 (`elinewidth`, `capsize`)** | `0.9–1.1 pt`, `2.5–3.0` | `1.0–1.2 pt`, `3.0` | 误差带（`fill_between`）透明度推荐 `alpha=0.18–0.25`、`edgecolor='none'` |

---

## 三、语言与字体三选一标准配置（Matplotlib，默认加粗）

在所有模式下，均必须强制设置：
- `plt.rcParams['axes.unicode_minus'] = False`（彻底防止负号乱码/方块）
- `plt.rcParams['pdf.fonttype'] = 42` 与 `plt.rcParams['ps.fonttype'] = 42`（导出 PDF 保留 TrueType 可编辑文字，避免 Type 3 位图字体被期刊拒稿）
- `plt.rcParams['axes.grid'] = False`（默认彻底关闭背景网格）
- **默认全图采用加粗字体**（`font.weight = 'bold'`、`axes.labelweight = 'bold'`、`axes.titleweight = 'bold'`），确保缩进论文双栏后依然清晰锐利；如某期刊明确要求常规细体，将 `FONT_WEIGHT` 改为 `"normal"` 并将中文切回 `SimSun` 即可一键还原。

### 选项 1｜全英文（Times New Roman，默认加粗）

```python
import matplotlib as mpl

mpl.rcParams.update({
    "font.family": ["Times New Roman", "STIXGeneral", "DejaVu Serif"],
    "font.weight": "bold",
    "axes.labelweight": "bold",
    "axes.titleweight": "bold",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Times New Roman:bold",
    "mathtext.it": "Times New Roman:bold:italic",
    "mathtext.bf": "Times New Roman:bold",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.grid": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
})
```

### 选项 2｜全中文（加粗宋体：华文中宋 STZhongsong）

> **Windows 字体实测说明**：Windows 原生 `SimSun`（宋体）没有独立粗体字库，设 `bold` 不会变粗；`STZhongsong`（华文中宋）是原生加粗宋体，笔画粗细与 `Times New Roman Bold` 高度协调。若系统无 `STZhongsong`，自动回退至 `Microsoft YaHei`（Bold）/ `SimHei` / `SimSun`。

```python
import matplotlib as mpl

mpl.rcParams.update({
    "font.family": ["STZhongsong", "Microsoft YaHei", "SimHei", "SimSun", "Songti SC", "Noto Serif CJK SC"],
    "font.weight": "bold",
    "axes.labelweight": "bold",
    "axes.titleweight": "bold",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Times New Roman:bold",
    "mathtext.it": "Times New Roman:bold:italic",
    "mathtext.bf": "Times New Roman:bold",
    "mathtext.sf": "STZhongsong",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.grid": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
})
```

### 选项 3｜中英混排（中文加粗宋体 STZhongsong + 英文/数字/单位/数学符号 Times New Roman Bold）

在 Matplotlib ≥ 3.6 中，**必须直接向 `font.family` 传入字体名称列表**（而非仅设为 `"serif"` 再填 `font.serif`），才能在普通文本中触发逐字回退。

> **重要防踩坑（含 `$...$` 数学公式的中英混排字符串）**：一旦标签字符串同时包含汉字和 `$...$`（如轴标题“时间 $t$ (s)”），Matplotlib 会把整串交由 `mathtext` 引擎解析；若 `mathtext.fontset = 'stix'`，STIX 缺中文字形会导致汉字变方块！**正确实测方案**是设置 `mathtext.fontset = 'custom'` 并将 `mathtext.sf` 绑定到 `STZhongsong`（常规细体时改 `'SimSun'`），在含公式的轴标题中用 `\mathsf{中文}` 包裹汉字，变量自动用 `Times New Roman:bold:italic`，单位用 `\mathrm{}` 保持正体加粗，PNG 与 PDF（`pdf.fonttype = 42`）均零告警、零方块：

```python
import matplotlib as mpl

mpl.rcParams.update({
    "font.family": ["Times New Roman", "STZhongsong", "Microsoft YaHei", "SimSun", "Songti SC", "Noto Serif CJK SC"],
    "font.weight": "bold",
    "axes.labelweight": "bold",
    "axes.titleweight": "bold",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Times New Roman:bold",
    "mathtext.it": "Times New Roman:bold:italic",
    "mathtext.bf": "Times New Roman:bold",
    "mathtext.sf": "STZhongsong",
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.grid": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
})
# 含公式的中英混排轴标题写法示例：
# ax.set_xlabel(r"$\mathsf{时间}\ t\ \mathrm{(s)}$")
# ax.set_ylabel(r"$\mathsf{物料温度}\ T\ \mathrm{(^\circ C)}$")
```

> **物理量与单位排版规范**：
> - 正确：`速度 $v$ (m/s)`、`压降 $\Delta P$ (kPa)`、`雷诺数 $\mathit{Re}$`、`温度 $T$ (K)`
> - 避免：`$v (m/s)$`（会导致单位也变斜体）或纯文本 `v (m/s)`（变量未斜体）。
> - 若在极旧 Matplotlib 版本或无 `SimSun` 的 Linux 环境中出现中文缺字告警，应显式检测系统已安装宋体/思源宋体字体文件并通过 `fm.fontManager.addfont()` 注册，确保绝无“豆腐块”。

---

## 四、特殊仿真数据绘图参数参考（按需触发）

仅当用户提供仿真导出文件或明确要求仿真场/轨迹/切面可视化时使用以下规范：

### 1. HDF5 / 仿真导出文件（`.h5`, `.dat.h5`, `.cas.h5`）诊断要点
- 递归打印 Group / Dataset 层级、变量键名、数组 `shape`、`dtype` 及属性（`attrs` 中的单位或时间戳）。
- 核查时间帧连续性（是否存在缺失帧、空数组、`NaN`/`Inf`）。
- 明确坐标网格类型（规则网格 vs 非结构化三角形/多面体网格，决定使用 `pcolormesh`/`imshow` 还是 `tricontourf`）。

### 2. 方向 / 矢量场（Quiver）防拥挤规范
- **降采样**：规则网格按步长 `stride` 抽稀（典型目标每边 18–28 个箭头）；非结构化网格按空间网格分箱或随机/泊松盘抽稀。
- **尺度与箭头比例**：显式固定 `scale`、`scale_units='xy'`（或 `'inches'`）、`width=0.003–0.005`、`headwidth=3.5–4.5`，多子图对比时必须使用**相同 `scale`**。
- **参考矢量标尺**：必须添加 `ax.quiverkey(Q, X=0.82, Y=1.04, U=ref_val, label=f'{ref_val} m/s', labelpos='E', coordinates='axes')`，清晰交代箭头长度对应的物理量级。

### 3. 粒子轨迹 / 运动路径
- 避免大量离散散点糊成一团；优先使用 `matplotlib.collections.LineCollection` 绘制连续轨迹线段，按时间 `t` 或速度幅值 `|v|` 映射感知均匀色图（如 `viridis`/`plasma`）。
- 长轨迹可结合透明度衰减（尾部 `alpha=0.15` → 头部 `alpha=0.95`）突出运动方向，并在终点加小圆点标记。
- 绘制清晰的容器/几何边界框（如 `color='#222222'`, `lw=1.2`, `zorder=5`）并锁定真实纵横比 `ax.set_aspect('equal')`。

### 4. 多时刻 / 多高度切面对比
- 在绘图前统一计算全局有效色标范围 `vmin, vmax`（如跨所有子图的真实 min/max，或经用户确认的统一分位数/固定工程范围）。
- 所有子图共享同一个 `mpl.colors.Normalize(vmin=vmin, vmax=vmax)`（发散场用 `TwoSlopeNorm(vmin=vmin, vcenter=0, vmax=vmax)`）。
- 仅放置**单一共享 Colorbar**（位于整组子图右侧或顶部，标注清晰物理量与单位），并在各子图左上角统一标注时刻或高度（如 `(a) $t = 0.5$ s`、`(b) $t = 1.0$ s`）。

---

## 五、不同图表类型的选色适配建议（配合 `--chart-type` 预览）

运行 `scripts/preview_palettes.py` 时，应按本次实际要画的图表类型传入 `--chart-type`：

| 图表类型 | CLI 参数 | 选色视觉要点 |
| :--- | :--- | :--- |
| 折线图 / 误差带曲线 | `--chart-type line` | 线条面积小，适合饱和度中等偏高的配色（如 **Nature 1**、**Science 2**、**Okabe-Ito 3**、**Lancet 5**），超过 4 条叠加虚实线与 Marker |
| 分组柱状图 / 堆叠柱 | `--chart-type bar` | 色块面积大，优先推荐柔和耐看或成对深浅色（如 **Nature 1**、**Paired 4**、**PNAS 6**、**Dusk Violet 7**），避免过高饱和纯红大面积刺眼；柱体加细深灰描边（`0.6 pt`）更显精致 |
| 散点图 / 相关性分布 | `--chart-type scatter` | 建议配合适度透明度（`alpha=0.80–0.88`）与白色细描边，优先高辨识度或色盲友好方案（**Okabe-Ito 3**、**Nature 1**、**Science 2**） |
| 箱线图 / 小提琴图 | `--chart-type box` | 填充面积大且内含中位线，优先中等明度配色（**PNAS 6**、**Nature 1**、**Paired 4**、**Dusk Violet 7**），填充透明度建议 `alpha=0.82–0.90` |

---

## 六、同论文风格继承配置（`plot_style.json` 规范）

第四步成功出图后，在当前项目输出目录（或工作区根目录）同步写入 `plot_style.json`，用于同一篇论文绘制第 2、3、4 张图时一键沿用统一视觉体系：

```json
{
  "schema_version": 1,
  "journal_style": "Powder Technology / Elsevier",
  "font_mode": "mixed",
  "font_weight": "bold",
  "line_style_mode": "solid",
  "dpi": 600,
  "palette_id": "1",
  "palette_name": "Nature (NPG)",
  "palette_colors": ["#3C5488", "#4DBBD5", "#00A087", "#8491B4", "#F39B7F", "#E64B35"],
  "error_style": "band",
  "single_col_figsize": [3.5, 2.7],
  "double_col_figsize": [7.0, 3.35],
  "font_sizes": {
    "label": 9.5,
    "tick": 8.5,
    "legend": 8.2,
    "panel": 10.5
  },
  "line_width": 1.65,
  "spine_width": 0.95
}
```

- 下次出图时若检测到工作区存在 `plot_style.json`，在第 1 轮向导卡片的首个选项中自动提供 **`沿用本论文已定风格直接出图（推荐）`**，用户一点即可复用相同字体、配色与期刊规范。
