#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "matplotlib>=3.7",
#     "numpy>=1.23",
# ]
# ///
"""
Top-Journal Scientific Palette Visual Preview Generator.

Generates a clean, white-background, high-resolution horizontal PNG chart so users
can visually compare solid color swatches, simulated line/scatter plots (or 2D field
heatmaps for continuous colormaps), and HEX codes before finalizing publication plots.

Usage examples:
    python scripts/preview_palettes.py --mode discrete --chart-type line --output palette_preview.png
    python scripts/preview_palettes.py --mode discrete --chart-type bar --n-series 4 --output bar_preview.png
    python scripts/preview_palettes.py --mode discrete --chart-type scatter --n-series 5 --output scatter_preview.png
    python scripts/preview_palettes.py --mode discrete --chart-type box --n-series 6 --output box_preview.png
    python scripts/preview_palettes.py --mode continuous --output cmap_preview.png
    python scripts/preview_palettes.py --ids 1,2,3,5,7,8 --n-series 4 --output selected.png
    python scripts/preview_palettes.py --ids 1,2 --custom "Custom:#D62728,#1F77B4,#2CA02C,#7F7F7F"
    uv run --offline --with matplotlib --with numpy scripts/preview_palettes.py --mode discrete --chart-type bar
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

import matplotlib as mpl
import matplotlib.font_manager as fm
import matplotlib.gridspec as gridspec
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# Built-in Top-Journal Palette Catalog (synchronized with references/palettes_and_styles.md)
# ---------------------------------------------------------------------------

DISCRETE_PALETTES: List[Dict[str, object]] = [
    {
        "id": "1",
        "name": "Nature (NPG)",
        "tag_zh": "珊瑚红·青蓝·深蓝 | 现代均衡",
        "tag_en": "Coral, Cyan & Navy | Balanced Modern",
        "colors": ["#E64B35", "#4DBBD5", "#00A087", "#3C5488", "#F39B7F", "#8491B4"],
    },
    {
        "id": "2",
        "name": "Science (AAAS)",
        "tag_zh": "高饱和经典强对比 | 视觉极显眼",
        "tag_en": "High-Saturation Classic | Bold Contrast",
        "colors": ["#3B4992", "#EE0000", "#008B45", "#631879", "#008280", "#BB0021"],
    },
    {
        "id": "3",
        "name": "Okabe-Ito",
        "tag_zh": "高辨识度·色盲友好 | 交叉曲线清晰",
        "tag_en": "Colorblind-Safe | High Discriminability",
        "colors": ["#E69F00", "#56B4E9", "#009E73", "#0072B2", "#D55E00", "#CC79A7"],
    },
    {
        "id": "4",
        "name": "Paired 2×2",
        "tag_zh": "深浅成对分组 | 对照组与成对工况",
        "tag_en": "Dark-Light Pairs | Control vs Treatment",
        "colors": ["#1F78B4", "#A6CEE3", "#E31A1C", "#FB9A99", "#33A02C", "#B2DF8A"],
    },
    {
        "id": "5",
        "name": "Lancet",
        "tag_zh": "深海蓝+正红主调 | 沉稳高对比",
        "tag_en": "Deep Navy & Crimson | Authoritative Contrast",
        "colors": ["#00468B", "#ED0000", "#42B540", "#0099B4", "#925E9F", "#FDAF91"],
    },
    {
        "id": "6",
        "name": "PNAS / Academic Classic",
        "tag_zh": "耐看柔和低刺眼 | 适合多面板组合图",
        "tag_en": "Refined & Soft | Ideal for Multi-Panel",
        "colors": ["#264653", "#2A9D8F", "#E9C46A", "#F4A261", "#E76F51", "#6D597A"],
    },
    {
        "id": "7",
        "name": "Dusk Violet & Pine Teal",
        "tag_zh": "紫青暖橙高级撞色 | 2–4 组核心对比",
        "tag_en": "Warm-Cool Editorial | 2–4 Key Series",
        "colors": ["#5B4B8A", "#2A8C7B", "#9B8EC4", "#C87D55"],
    },
    {
        "id": "8",
        "name": "Blue–Red High Contrast",
        "tag_zh": "深蓝–正红/砖红阶梯 | 冷热/正负对比",
        "tag_en": "Blue-to-Red Ladder | Cold/Hot & Polarity",
        "colors": ["#08306B", "#2171B5", "#6BAED6", "#FB6A4A", "#CB181D", "#67000D"],
    },
]

CONTINUOUS_PALETTES: List[Dict[str, object]] = [
    {
        "id": "9a",
        "group": "9",
        "name": "Viridis",
        "cmap": "viridis",
        "kind": "sequential",
        "tag_zh": "感知均匀顺序色图 | 黑白打印清晰",
        "tag_en": "Perceptually Uniform Sequential | B&W Safe",
    },
    {
        "id": "9b",
        "group": "9",
        "name": "Cividis",
        "cmap": "cividis",
        "kind": "sequential",
        "tag_zh": "色盲极友好顺序色图 | 蓝黄柔和过渡",
        "tag_en": "CVD-Optimized Sequential | Blue-Yellow",
    },
    {
        "id": "10a",
        "group": "10",
        "name": "RdBu_r",
        "cmap": "RdBu_r",
        "kind": "diverging",
        "tag_zh": "蓝-白-红对称发散 | 正负偏差/方向对比",
        "tag_en": "Blue-White-Red Diverging | Signed Deviation",
    },
    {
        "id": "10b",
        "group": "10",
        "name": "Coolwarm",
        "cmap": "coolwarm",
        "kind": "diverging",
        "tag_zh": "柔和冷暖发散色图 | 对称速度/残差场",
        "tag_en": "Balanced Cool-Warm Diverging | Velocity Field",
    },
    {
        "id": "11a",
        "group": "11",
        "name": "Plasma",
        "cmap": "plasma",
        "kind": "sequential",
        "tag_zh": "高对比紫橙黄顺序 | 突出峰值与局部细节",
        "tag_en": "High-Contrast Sequential | Peak Emphasis",
    },
    {
        "id": "11b",
        "group": "11",
        "name": "Turbo",
        "cmap": "turbo",
        "kind": "sequential",
        "tag_zh": "多色阶高分辨云图 | 复杂流场与切面",
        "tag_en": "High-Detail Multi-Hue | Complex Field Slices",
    },
]

LINE_MARKERS = ["o", "s", "^", "D", "v", "P", "X", "*"]
LINE_STYLES = ["-", "-", "-", "-", "--", "-.", ":", "--"]


def configure_fonts(lang: str) -> None:
    """Configure clean mixed serif + CJK font fallback without missing-glyph warnings."""
    available = {f.name for f in fm.fontManager.ttflist}
    if lang == "en":
        candidates = ["Times New Roman", "STIXGeneral", "DejaVu Serif", "Liberation Serif"]
    else:
        candidates = [
            "Times New Roman",
            "SimSun",
            "NSimSun",
            "Microsoft YaHei",
            "STSong",
            "Songti SC",
            "Noto Serif CJK SC",
            "SimHei",
            "DejaVu Serif",
        ]
    chosen = [name for name in candidates if name in available]
    if not chosen:
        chosen = ["DejaVu Sans"]

    # Suppress harmless bold-weight fallback logs for CJK fonts (e.g., SimSun lacks a bold face)
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

    mpl.rcParams.update(
        {
            "font.family": chosen,
            "mathtext.fontset": "stix",
            "axes.unicode_minus": False,
            "axes.grid": False,
            "xtick.direction": "in",
            "ytick.direction": "in",
            "figure.facecolor": "#FFFFFF",
            "axes.facecolor": "#FFFFFF",
            "savefig.facecolor": "#FFFFFF",
        }
    )


def parse_custom_palettes(custom_specs: Sequence[str], start_index: int = 12) -> List[Dict[str, object]]:
    """Parse --custom 'Name:#HEX1,#HEX2,...' flags into discrete palette entries."""
    entries: List[Dict[str, object]] = []
    for offset, raw in enumerate(custom_specs):
        if ":" not in raw:
            raise ValueError(f"Invalid --custom format '{raw}'. Expected 'Name:#HEX1,#HEX2,...'")
        name, hex_str = raw.split(":", 1)
        colors = [c.strip().upper() for c in hex_str.split(",") if c.strip()]
        if len(colors) < 2:
            raise ValueError(f"Custom palette '{name}' must contain at least 2 HEX colors.")
        for col in colors:
            if not (col.startswith("#") and len(col) in (4, 7)):
                raise ValueError(f"Invalid HEX color '{col}' in custom palette '{name}'.")
        entries.append(
            {
                "id": f"C{offset + 1}",
                "name": name.strip() or f"Custom {offset + 1}",
                "tag_zh": "用户自定义 / 微调配色方案",
                "tag_en": "Custom / Fine-Tuned Palette",
                "colors": colors,
            }
        )
    return entries


def filter_palettes(
    mode: str,
    ids_filter: Sequence[str] | None,
    custom_entries: List[Dict[str, object]],
) -> Tuple[List[Dict[str, object]], List[Dict[str, object]]]:
    """Select discrete and continuous palettes based on --mode and --ids."""
    disc = list(DISCRETE_PALETTES) if mode in ("discrete", "all") else []
    cont = list(CONTINUOUS_PALETTES) if mode in ("continuous", "all") else []

    if ids_filter:
        wanted = {item.strip().lower() for item in ids_filter if item.strip()}
        disc = [p for p in DISCRETE_PALETTES if str(p["id"]).lower() in wanted]
        cont = [
            p
            for p in CONTINUOUS_PALETTES
            if str(p["id"]).lower() in wanted or str(p.get("group", "")).lower() in wanted
        ]

    disc.extend(custom_entries)
    return disc, cont


def rgb_to_luminance(rgb: np.ndarray) -> np.ndarray:
    """Compute perceptual relative luminance (ITU-R BT.709) for grayscale check."""
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


def build_simulated_curves(n_series: int) -> Tuple[np.ndarray, List[np.ndarray]]:
    """Create smooth, realistic multi-series curves with controlled crossings to test legibility."""
    x = np.linspace(0.0, 10.0, 90)
    base_curves = [
        1.15 + 0.85 * np.exp(-0.18 * x) * np.sin(0.68 * x + 0.2) + 0.06 * x,
        0.55 + 0.92 * (1.0 - np.exp(-0.34 * x)) + 0.14 * np.cos(0.75 * x),
        1.70 - 0.10 * x + 0.24 * np.sin(0.85 * x + 1.1),
        0.35 + 0.12 * x + 0.26 * np.sin(0.55 * x + 2.3),
        1.42 + 0.30 * np.cos(0.62 * x + 0.7) - 0.045 * x,
        0.82 + 0.42 * np.sin(0.52 * x - 0.5) + 0.03 * x,
        1.05 - 0.35 * np.cos(0.90 * x) + 0.02 * x,
        0.65 + 0.50 * np.exp(-0.08 * (x - 4.5) ** 2) + 0.05 * x,
    ]
    return x, base_curves[: max(2, min(n_series, len(base_curves)))]


def build_simulated_2d_field(kind: str) -> np.ndarray:
    """Generate a smooth 2D scalar/signed field slice for continuous colormap preview."""
    gx = np.linspace(-2.2, 2.2, 90)
    gy = np.linspace(-1.2, 1.2, 50)
    X, Y = np.meshgrid(gx, gy)
    if kind == "diverging":
        Z = (
            1.2 * np.exp(-((X + 0.9) ** 2 + (Y - 0.2) ** 2) / 0.55)
            - 1.15 * np.exp(-((X - 0.9) ** 2 + (Y + 0.18) ** 2) / 0.55)
            + 0.25 * np.sin(1.4 * X) * np.cos(1.3 * Y)
        )
        return Z
    Z = (
        1.0 * np.exp(-((X + 0.75) ** 2 + (Y - 0.15) ** 2) / 0.70)
        + 0.75 * np.exp(-((X - 0.85) ** 2 + (Y + 0.25) ** 2) / 0.45)
        + 0.12 * (X + 2.2) / 4.4
    )
    return Z


def draw_simulated_mini_plot(
    ax_plot: plt.Axes,
    colors: Sequence[str],
    n_series: int,
    chart_type: str,
) -> None:
    """Render a realistic mini publication plot matching the target chart type."""
    k = max(2, min(n_series, len(colors)))
    rng = np.random.default_rng(42)

    if chart_type == "bar":
        n_groups = 3
        x_centers = np.arange(n_groups, dtype=float)
        total_w = 0.76
        bar_w = total_w / k
        base_heights = np.array(
            [
                [0.52, 0.74, 0.88],
                [0.64, 0.82, 0.94],
                [0.45, 0.63, 0.78],
                [0.72, 0.68, 0.85],
                [0.58, 0.79, 0.71],
                [0.49, 0.87, 0.92],
                [0.61, 0.56, 0.76],
                [0.69, 0.73, 0.81],
            ]
        )
        for idx in range(k):
            offset = (idx - (k - 1) / 2.0) * bar_w
            h = base_heights[idx % len(base_heights)]
            err = 0.04 + 0.015 * ((idx + 1) % 3)
            ax_plot.bar(
                x_centers + offset,
                h,
                width=bar_w * 0.90,
                color=colors[idx],
                edgecolor="#334155",
                linewidth=0.5,
                yerr=err,
                error_kw={"elinewidth": 0.65, "capsize": 1.6, "ecolor": "#334155"},
            )
        ax_plot.set_xlim(-0.55, n_groups - 0.45)
        ax_plot.set_ylim(0.0, 1.12)
        ax_plot.set_xticks(x_centers)
        ax_plot.set_xticklabels(["G1", "G2", "G3"])
        ax_plot.set_yticks([])

    elif chart_type == "scatter":
        centers = [
            (2.2, 2.4),
            (4.8, 3.9),
            (7.5, 2.7),
            (3.4, 5.2),
            (6.4, 5.5),
            (8.2, 4.6),
            (2.5, 4.1),
            (5.4, 2.1),
        ]
        for idx in range(k):
            cx, cy = centers[idx % len(centers)]
            xs = cx + rng.normal(0.0, 0.52, size=14)
            ys = cy + rng.normal(0.0, 0.48, size=14)
            ax_plot.scatter(
                xs,
                ys,
                s=19,
                color=colors[idx],
                marker=LINE_MARKERS[idx % len(LINE_MARKERS)],
                alpha=0.86,
                edgecolors="#FFFFFF",
                linewidths=0.4,
            )
        ax_plot.set_xlim(0.4, 9.8)
        ax_plot.set_ylim(0.8, 6.8)
        ax_plot.set_xticks([2, 5, 8])
        ax_plot.set_yticks([])

    elif chart_type == "box":
        samples = []
        means = [0.42, 0.58, 0.72, 0.50, 0.66, 0.79, 0.47, 0.62]
        stds = [0.10, 0.12, 0.09, 0.11, 0.10, 0.08, 0.11, 0.09]
        for idx in range(k):
            samples.append(rng.normal(means[idx % len(means)], stds[idx % len(stds)], size=40))
        bp = ax_plot.boxplot(
            samples,
            widths=0.56,
            patch_artist=True,
            showfliers=True,
            flierprops={"marker": "o", "markersize": 2.4, "markerfacecolor": "#475569", "markeredgecolor": "none", "alpha": 0.6},
            medianprops={"color": "#0F172A", "linewidth": 1.1},
            whiskerprops={"color": "#334155", "linewidth": 0.75},
            capprops={"color": "#334155", "linewidth": 0.75},
            boxprops={"edgecolor": "#334155", "linewidth": 0.7},
        )
        for idx, patch in enumerate(bp["boxes"]):
            patch.set_facecolor(colors[idx])
            patch.set_alpha(0.88)
        ax_plot.set_xlim(0.35, k + 0.65)
        ax_plot.set_xticks(range(1, k + 1))
        ax_plot.set_xticklabels([f"C{i}" for i in range(1, k + 1)])
        ax_plot.set_yticks([])

    else:  # default: "line"
        x, curves = build_simulated_curves(k)
        mark_step = max(1, len(x) // 7)
        for idx in range(k):
            ax_plot.plot(
                x,
                curves[idx],
                color=colors[idx],
                linewidth=1.7,
                linestyle=LINE_STYLES[idx % len(LINE_STYLES)] if k > 4 else "-",
                marker=LINE_MARKERS[idx % len(LINE_MARKERS)],
                markersize=3.4,
                markevery=(idx % 3, mark_step),
                markerfacecolor=colors[idx],
                markeredgecolor="#FFFFFF",
                markeredgewidth=0.45,
            )
        ax_plot.set_xlim(0.0, 10.0)
        y_all = np.concatenate(curves)
        y_margin = 0.16 * (y_all.max() - y_all.min() + 1e-6)
        ax_plot.set_ylim(y_all.min() - y_margin, y_all.max() + y_margin)
        ax_plot.set_xticks([0, 5, 10])
        ax_plot.set_yticks([])

    ax_plot.grid(False)
    ax_plot.tick_params(axis="both", direction="in", length=2.8, width=0.7, labelsize=7.2, colors="#475569")
    for spine in ax_plot.spines.values():
        spine.set_linewidth(0.8)
        spine.set_color("#334155")


def draw_discrete_row(
    ax_info: plt.Axes,
    ax_swatch: plt.Axes,
    ax_plot: plt.Axes,
    palette: Dict[str, object],
    n_series: int,
    chart_type: str,
    lang: str,
    draw_bottom_divider: bool,
) -> None:
    """Render one discrete palette row: ID + Name | Solid Swatches + HEX | Simulated Plot."""
    pid = str(palette["id"])
    name = str(palette["name"])
    tag = str(palette["tag_zh"] if lang == "zh" else palette["tag_en"])
    colors: List[str] = list(palette["colors"])  # type: ignore[arg-type]

    # 1) Left info panel
    ax_info.set_xlim(0, 1)
    ax_info.set_ylim(0, 1)
    ax_info.axis("off")

    badge = patches.FancyBboxPatch(
        (0.02, 0.36),
        0.18,
        0.38,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#1E293B",
        edgecolor="none",
    )
    ax_info.add_patch(badge)
    ax_info.text(
        0.11,
        0.55,
        pid,
        color="#FFFFFF",
        fontsize=11,
        fontweight="bold",
        ha="center",
        va="center",
    )
    ax_info.text(
        0.24,
        0.65,
        name,
        color="#0F172A",
        fontsize=10.5,
        fontweight="bold",
        ha="left",
        va="center",
    )
    ax_info.text(
        0.24,
        0.34,
        tag,
        color="#475569",
        fontsize=8.3,
        ha="left",
        va="center",
    )

    # 2) Middle solid swatches + HEX codes
    ax_swatch.set_xlim(0, 1)
    ax_swatch.set_ylim(0, 1)
    ax_swatch.axis("off")

    max_slots = max(6, len(colors))
    pad_x = 0.015
    gap_x = 0.018
    slot_w = (1.0 - 2 * pad_x - gap_x * (max_slots - 1)) / max_slots

    for idx, hex_col in enumerate(colors):
        x0 = pad_x + idx * (slot_w + gap_x)
        rect = patches.FancyBboxPatch(
            (x0, 0.34),
            slot_w,
            0.52,
            boxstyle="round,pad=0.004,rounding_size=0.025",
            facecolor=hex_col,
            edgecolor="#CBD5E1",
            linewidth=0.7,
        )
        ax_swatch.add_patch(rect)
        ax_swatch.text(
            x0 + slot_w / 2.0,
            0.16,
            hex_col.upper(),
            color="#334155",
            fontsize=7.8,
            ha="center",
            va="center",
            family="monospace",
        )

    # 3) Right mini simulated preview matching target chart type
    draw_simulated_mini_plot(ax_plot, colors, n_series, chart_type)

    if draw_bottom_divider:
        for ax in (ax_info, ax_swatch):
            ax.plot([0.0, 1.0], [0.01, 0.01], color="#E2E8F0", linewidth=0.8, clip_on=False)


def draw_continuous_row(
    ax_info: plt.Axes,
    ax_bar: plt.Axes,
    ax_field: plt.Axes,
    palette: Dict[str, object],
    lang: str,
    draw_bottom_divider: bool,
) -> None:
    """Render one continuous colormap row: ID + Name | Colorbar + Grayscale + HEX | 2D Field."""
    pid = str(palette["id"])
    name = str(palette["name"])
    cmap_name = str(palette["cmap"])
    kind = str(palette["kind"])
    tag = str(palette["tag_zh"] if lang == "zh" else palette["tag_en"])
    cmap = mpl.colormaps[cmap_name]

    # 1) Left info panel
    ax_info.set_xlim(0, 1)
    ax_info.set_ylim(0, 1)
    ax_info.axis("off")

    badge = patches.FancyBboxPatch(
        (0.02, 0.36),
        0.18,
        0.38,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#0F4C81" if kind == "diverging" else "#1E293B",
        edgecolor="none",
    )
    ax_info.add_patch(badge)
    ax_info.text(
        0.11,
        0.55,
        pid,
        color="#FFFFFF",
        fontsize=10.5,
        fontweight="bold",
        ha="center",
        va="center",
    )
    ax_info.text(
        0.24,
        0.66,
        f"{name}  ({cmap_name})",
        color="#0F172A",
        fontsize=10.2,
        fontweight="bold",
        ha="left",
        va="center",
    )
    ax_info.text(
        0.24,
        0.34,
        tag,
        color="#475569",
        fontsize=8.2,
        ha="left",
        va="center",
    )

    # 2) Middle gradient colorbar + B&W luminance strip + sampled HEX stops
    ax_bar.set_xlim(0, 1)
    ax_bar.set_ylim(0, 1)
    ax_bar.axis("off")

    grad = np.linspace(0.0, 1.0, 256)
    rgba = cmap(grad)
    rgb_strip = rgba[np.newaxis, :, :3]
    lum = rgb_to_luminance(rgb_strip)
    gray_strip = np.repeat(lum[..., np.newaxis], 3, axis=-1)

    ax_bar.imshow(rgb_strip, extent=[0.015, 0.985, 0.44, 0.86], aspect="auto", interpolation="bicubic")
    ax_bar.add_patch(
        patches.Rectangle((0.015, 0.44), 0.97, 0.42, fill=False, edgecolor="#94A3B8", linewidth=0.7)
    )

    ax_bar.imshow(gray_strip, extent=[0.015, 0.985, 0.27, 0.39], aspect="auto", interpolation="bicubic")
    ax_bar.add_patch(
        patches.Rectangle((0.015, 0.27), 0.97, 0.12, fill=False, edgecolor="#CBD5E1", linewidth=0.6)
    )
    bw_label = "黑白打印灰度预览" if lang == "zh" else "Grayscale check"
    ax_bar.text(0.985, 0.91, bw_label + " (下条)" if lang == "zh" else bw_label + " (lower bar)", color="#64748B", fontsize=7.0, ha="right", va="bottom")

    sample_stops = [0.0, 0.25, 0.5, 0.75, 1.0]
    for s in sample_stops:
        hx = mpl.colors.to_hex(cmap(s)).upper()
        x_pos = 0.015 + s * 0.97
        ha = "left" if s == 0.0 else ("right" if s == 1.0 else "center")
        ax_bar.text(x_pos, 0.13, hx, color="#334155", fontsize=7.4, ha=ha, va="center", family="monospace")

    # 3) Right mini 2D scalar/diverging slice heatmap
    Z = build_simulated_2d_field(kind)
    if kind == "diverging":
        lim = float(np.max(np.abs(Z)))
        norm = mpl.colors.TwoSlopeNorm(vmin=-lim, vcenter=0.0, vmax=lim)
    else:
        norm = mpl.colors.Normalize(vmin=float(Z.min()), vmax=float(Z.max()))

    ax_field.imshow(Z, cmap=cmap, norm=norm, origin="lower", aspect="auto", interpolation="bicubic")
    ax_field.grid(False)
    ax_field.set_xticks([])
    ax_field.set_yticks([])
    for spine in ax_field.spines.values():
        spine.set_linewidth(0.8)
        spine.set_color("#334155")

    if draw_bottom_divider:
        for ax in (ax_info, ax_bar):
            ax.plot([0.0, 1.0], [0.01, 0.01], color="#E2E8F0", linewidth=0.8, clip_on=False)


def render_preview(
    discrete_items: List[Dict[str, object]],
    continuous_items: List[Dict[str, object]],
    n_series: int,
    chart_type: str,
    output_path: Path,
    dpi: int,
    lang: str,
) -> Path:
    """Render all selected discrete and/or continuous palettes into one clean white-bg PNG."""
    configure_fonts(lang)

    row_blocks: List[Tuple[str, Dict[str, object] | str]] = []
    if discrete_items:
        if continuous_items:
            row_blocks.append(
                (
                    "section",
                    "一、离散 / 多工况对比系列（折线图 · 柱状图 · 散点图 · 箱线图）"
                    if lang == "zh"
                    else "Part 1: Discrete / Multi-Condition Palettes (Lines, Bars, Scatter, Boxplots)",
                )
            )
        for item in discrete_items:
            row_blocks.append(("discrete", item))

    if continuous_items:
        if discrete_items:
            row_blocks.append(
                (
                    "section",
                    "二、连续场 / 热图 / 方向场系列（云图 · 切面 · 相关性矩阵 · 速度幅值）"
                    if lang == "zh"
                    else "Part 2: Continuous / Heatmap / Field Colormaps (Contours, Slices, Matrices)",
                )
            )
        for item in continuous_items:
            row_blocks.append(("continuous", item))

    if not row_blocks:
        raise ValueError("No palettes matched the requested --mode / --ids filter.")

    # Compute figure height dynamically from row types
    height_ratios: List[float] = []
    for rtype, _ in row_blocks:
        height_ratios.append(0.36 if rtype == "section" else 1.0)

    n_data_rows = sum(1 for t, _ in row_blocks if t != "section")
    n_sec_rows = sum(1 for t, _ in row_blocks if t == "section")
    fig_w = 12.6
    fig_h = 1.42 + n_data_rows * 1.24 + n_sec_rows * 0.50

    fig = plt.figure(figsize=(fig_w, fig_h), dpi=dpi, facecolor="#FFFFFF")

    # Header text
    if lang == "zh":
        if discrete_items and continuous_items:
            title_txt = "科研顶刊配色方案高清预览（离散系列 + 连续场色图）"
        elif continuous_items:
            title_txt = "科研顶刊连续场 / 热图 / 方向场色图高清预览"
        else:
            title_txt = "科研顶刊配色方案高清预览（离散 / 多工况对比系列）"
        subtitle_txt = (
            "每行包含：编号 + 名称 + 实心大色块/渐变色条 + HEX 色号 + 模拟数据效果图   |   "
            "请直接回复编号锁定（如“选 2”或“选 1，主曲线改正红”）"
        )
    else:
        if discrete_items and continuous_items:
            title_txt = "Publication-Grade Scientific Color Palettes Preview (Discrete + Continuous)"
        elif continuous_items:
            title_txt = "Publication-Grade Continuous / Heatmap / Field Colormaps Preview"
        else:
            title_txt = "Publication-Grade Scientific Color Palettes Preview (Discrete Series)"
        subtitle_txt = (
            "Each row shows: ID + Name + Solid Swatches / Gradient + HEX Codes + Simulated Plot   |   "
            "Reply with the palette ID to lock (or specify local tweaks)"
        )

    top_margin = 1.0 - (1.14 / fig_h)
    bottom_margin = 0.28 / fig_h

    fig.text(0.025, 1.0 - (0.34 / fig_h), title_txt, fontsize=14.0, fontweight="bold", color="#0F172A", ha="left", va="center")
    fig.text(0.025, 1.0 - (0.68 / fig_h), subtitle_txt, fontsize=8.8, color="#475569", ha="left", va="center")

    # Column header strip
    col_y = 1.0 - (0.97 / fig_h)
    chart_hdr_zh = {
        "line": "模拟多曲线/折线效果",
        "bar": "模拟分组柱状图效果",
        "scatter": "模拟散点分布效果",
        "box": "模拟箱线图填充效果",
    }.get(chart_type, "模拟多曲线效果")
    chart_hdr_en = {
        "line": "Simulated Multi-Line Preview",
        "bar": "Simulated Grouped Bar Preview",
        "scatter": "Simulated Scatter Preview",
        "box": "Simulated Boxplot Preview",
    }.get(chart_type, "Simulated Plot Preview")

    if lang == "zh":
        fig.text(0.032, col_y, "编号与方案名称", fontsize=8.3, fontweight="bold", color="#64748B", ha="left", va="center")
        mid_hdr = "实心色块与 HEX 色号" if not continuous_items else ("色块 / 梯度色条与 HEX 色号" if discrete_items else "渐变色条、黑白灰度核查与采样 HEX")
        fig.text(0.305, col_y, mid_hdr, fontsize=8.3, fontweight="bold", color="#64748B", ha="left", va="center")
        right_hdr = "模拟效果预览" if (discrete_items and continuous_items) else (chart_hdr_zh if discrete_items else "模拟 2D 云图切面")
        fig.text(0.755, col_y, right_hdr, fontsize=8.3, fontweight="bold", color="#64748B", ha="left", va="center")
    else:
        fig.text(0.032, col_y, "ID & Palette Name", fontsize=8.3, fontweight="bold", color="#64748B", ha="left", va="center")
        fig.text(0.305, col_y, "Color Swatches / Gradient & HEX", fontsize=8.3, fontweight="bold", color="#64748B", ha="left", va="center")
        right_hdr = "Simulated Plot Preview" if (discrete_items and continuous_items) else (chart_hdr_en if discrete_items else "Simulated 2D Field Slice")
        fig.text(0.755, col_y, right_hdr, fontsize=8.3, fontweight="bold", color="#64748B", ha="left", va="center")

    gs = gridspec.GridSpec(
        nrows=len(row_blocks),
        ncols=3,
        figure=fig,
        height_ratios=height_ratios,
        width_ratios=[2.75, 4.45, 2.80],
        left=0.022,
        right=0.978,
        top=top_margin,
        bottom=bottom_margin,
        hspace=0.24,
        wspace=0.07,
    )

    for idx, (rtype, payload) in enumerate(row_blocks):
        is_last = idx == len(row_blocks) - 1
        next_is_section = (not is_last) and (row_blocks[idx + 1][0] == "section")
        draw_divider = (not is_last) and (not next_is_section)

        if rtype == "section":
            ax_sec = fig.add_subplot(gs[idx, :])
            ax_sec.set_xlim(0, 1)
            ax_sec.set_ylim(0, 1)
            ax_sec.axis("off")
            ax_sec.add_patch(
                patches.FancyBboxPatch(
                    (0.0, 0.12),
                    1.0,
                    0.76,
                    boxstyle="round,pad=0.005,rounding_size=0.01",
                    facecolor="#F1F5F9",
                    edgecolor="none",
                )
            )
            ax_sec.text(0.012, 0.50, str(payload), fontsize=9.5, fontweight="bold", color="#1E293B", ha="left", va="center")
        elif rtype == "discrete":
            ax_info = fig.add_subplot(gs[idx, 0])
            ax_swatch = fig.add_subplot(gs[idx, 1])
            ax_plot = fig.add_subplot(gs[idx, 2])
            draw_discrete_row(ax_info, ax_swatch, ax_plot, payload, n_series, chart_type, lang, draw_divider)  # type: ignore[arg-type]
        else:
            ax_info = fig.add_subplot(gs[idx, 0])
            ax_bar = fig.add_subplot(gs[idx, 1])
            ax_field = fig.add_subplot(gs[idx, 2])
            draw_continuous_row(ax_info, ax_bar, ax_field, payload, lang, draw_divider)  # type: ignore[arg-type]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=dpi, bbox_inches="tight", pad_inches=0.14, facecolor="#FFFFFF")
    plt.close(fig)
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a high-resolution visual preview PNG of top-journal color palettes."
    )
    parser.add_argument(
        "--mode",
        choices=["discrete", "continuous", "all"],
        default="discrete",
        help="Palette category to render (default: discrete).",
    )
    parser.add_argument(
        "--ids",
        type=str,
        default="",
        help="Comma-separated palette IDs to show, e.g. '1,2,3,5,7,8' or '9,10,11' or '9a,10a,11a'.",
    )
    parser.add_argument(
        "--n-series",
        type=int,
        default=6,
        help="Number of series/categories to draw in discrete mini-plots (default: 6).",
    )
    parser.add_argument(
        "--chart-type",
        choices=["line", "bar", "scatter", "box"],
        default="line",
        help="Simulated chart type for discrete palette previews (default: line).",
    )
    parser.add_argument(
        "--custom",
        action="append",
        default=[],
        help="Append a custom discrete palette formatted as 'Name:#HEX1,#HEX2,...' (repeatable).",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="palette_preview.png",
        help="Output PNG file path (default: palette_preview.png).",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=300,
        help="Output PNG DPI for crisp preview (default: 300).",
    )
    parser.add_argument(
        "--lang",
        choices=["zh", "en"],
        default="zh",
        help="Label language for the preview image (default: zh).",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Print the built-in palette catalog as JSON and exit without writing an image.",
    )
    args = parser.parse_args(argv)

    if args.list:
        catalog = {"discrete": DISCRETE_PALETTES, "continuous": CONTINUOUS_PALETTES}
        print(json.dumps(catalog, ensure_ascii=False, indent=2))
        return 0

    custom_entries = parse_custom_palettes(args.custom)
    ids_filter = [s.strip() for s in args.ids.split(",") if s.strip()] if args.ids else None
    disc, cont = filter_palettes(args.mode, ids_filter, custom_entries)

    out = render_preview(
        discrete_items=disc,
        continuous_items=cont,
        n_series=args.n_series,
        chart_type=args.chart_type,
        output_path=Path(args.output).resolve(),
        dpi=args.dpi,
        lang=args.lang,
    )
    print(f"Saved palette preview ({len(disc)} discrete [{args.chart_type}], {len(cont)} continuous) -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
