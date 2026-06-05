"""
数据可视化脚本 — 生成 4 张专业风格图表
运行: python visualize.py
输出: output/ 目录下的 PNG 文件
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import seaborn as sns

# ── 路径 ──────────────────────────────────────────────
BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(BASE, "output")
os.makedirs(OUT, exist_ok=True)

# ── 中文字体设置 ──────────────────────────────────────
def setup_chinese_font():
    """尝试找到可用的中文字体，找不到则用默认字体。"""
    candidates = [
        "Microsoft YaHei", "SimHei", "PingFang SC", "Noto Sans CJK SC",
        "WenQuanYi Micro Hei", "Heiti SC", "STHeiti",
    ]
    available = {f.name for f in fm.fontManager.ttflist}
    for name in candidates:
        if name in available:
            plt.rcParams["font.sans-serif"] = [name]
            plt.rcParams["axes.unicode_minus"] = False
            return name
    # fallback
    plt.rcParams["axes.unicode_minus"] = False
    return None

FONT = setup_chinese_font()
print(f"使用字体: {FONT or '系统默认 (中文可能乱码)'}")

# ── 全局风格 ──────────────────────────────────────────
sns.set_theme(style="whitegrid", font=FONT or "sans-serif")
PALETTE = sns.color_palette("husl", 8)

def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  ✅ 已保存: {path}")


# ═══════════════════════════════════════════════════════
#  1. 柱状图 — 月度销售数据
# ═══════════════════════════════════════════════════════
def plot_bar():
    df = pd.read_csv(os.path.join(DATA, "monthly_sales.csv"))
    months = df["月份"]
    categories = ["电子产品", "服装鞋帽", "食品饮料", "家居日用"]
    x = np.arange(len(months))
    w = 0.2

    fig, ax = plt.subplots(figsize=(14, 6))
    colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52"]
    for i, (cat, color) in enumerate(zip(categories, colors)):
        bars = ax.bar(x + i * w, df[cat], w, label=cat, color=color, edgecolor="white", linewidth=0.5)
        # 在最高值处标注
        max_idx = df[cat].idxmax()
        ax.annotate(f"{df[cat][max_idx]}",
                     xy=(max_idx + i * w, df[cat][max_idx]),
                     xytext=(0, 4), textcoords="offset points",
                     ha="center", va="bottom", fontsize=8, fontweight="bold", color=color)

    ax.set_xlabel("月份", fontsize=12)
    ax.set_ylabel("销售额 (万元)", fontsize=12)
    ax.set_title("2025 年各品类月度销售数据", fontsize=16, fontweight="bold", pad=15)
    ax.set_xticks(x + w * 1.5)
    ax.set_xticklabels(months, fontsize=10)
    ax.legend(loc="upper left", fontsize=10, framealpha=0.9)
    ax.set_ylim(0, 320)
    sns.despine(left=True)
    save(fig, "01_bar_sales.png")


# ═══════════════════════════════════════════════════════
#  2. 折线图 — 日活趋势
# ═══════════════════════════════════════════════════════
def plot_line():
    df = pd.read_csv(os.path.join(DATA, "daily_trend.csv"))
    df["日期"] = pd.to_datetime(df["日期"])

    fig, ax1 = plt.subplots(figsize=(14, 5))

    # 日活用户 (左轴)
    color1 = "#4C72B0"
    ax1.plot(df["日期"], df["日活跃用户"], color=color1, linewidth=1.8, label="日活跃用户")
    ax1.fill_between(df["日期"], df["日活跃用户"], alpha=0.15, color=color1)
    ax1.set_ylabel("日活跃用户", fontsize=12, color=color1)
    ax1.tick_params(axis="y", labelcolor=color1)

    # 新增用户 (右轴)
    ax2 = ax1.twinx()
    color2 = "#C44E52"
    ax2.bar(df["日期"], df["新增用户"], width=1.0, alpha=0.4, color=color2, label="新增用户")
    ax2.set_ylabel("新增用户", fontsize=12, color=color2)
    ax2.tick_params(axis="y", labelcolor=color2)

    ax1.set_xlabel("日期", fontsize=12)
    ax1.set_title("2025 年 Q1 用户增长趋势", fontsize=16, fontweight="bold", pad=15)

    # 合并图例
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", fontsize=10)

    fig.autofmt_xdate()
    sns.despine()
    save(fig, "02_line_trend.png")


# ═══════════════════════════════════════════════════════
#  3. 饼图 — 市场份额
# ═══════════════════════════════════════════════════════
def plot_pie():
    df = pd.read_csv(os.path.join(DATA, "market_share.csv"))
    colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3", "#937860"]
    explode = [0.05 if i == 0 else 0 for i in range(len(df))]

    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(
        df["市场份额"], labels=df["品牌"], autopct="%1.1f%%",
        colors=colors, explode=explode, startangle=90,
        pctdistance=0.75, textprops={"fontsize": 12},
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    for t in autotexts:
        t.set_fontweight("bold")
        t.set_fontsize(11)

    # 中心装饰
    centre = plt.Circle((0, 0), 0.45, fc="white")
    ax.add_artist(centre)
    ax.text(0, 0, "市场份额\n2025", ha="center", va="center", fontsize=16, fontweight="bold", color="#333")

    ax.set_title("行业市场份额分布", fontsize=18, fontweight="bold", pad=20)
    save(fig, "03_pie_share.png")


# ═══════════════════════════════════════════════════════
#  4. 热力图 — 指标相关性
# ═══════════════════════════════════════════════════════
def plot_heatmap():
    df = pd.read_csv(os.path.join(DATA, "business_metrics.csv"))
    corr = df.corr()

    fig, ax = plt.subplots(figsize=(9, 7))
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    cmap = sns.diverging_palette(220, 10, as_cmap=True)

    sns.heatmap(corr, mask=mask, cmap=cmap, vmin=-1, vmax=1, center=0,
                annot=True, fmt=".2f", square=True, linewidths=2, linecolor="white",
                annot_kws={"size": 11, "weight": "bold"},
                cbar_kws={"shrink": 0.8, "label": "相关系数"},
                ax=ax)

    ax.set_title("业务指标相关性矩阵", fontsize=16, fontweight="bold", pad=15)
    ax.tick_params(labelsize=11)
    save(fig, "04_heatmap_corr.png")


# ═══════════════════════════════════════════════════════
if __name__ == "__main__":
    print("📊 开始生成图表...\n")
    plot_bar()
    plot_line()
    plot_pie()
    plot_heatmap()
    print(f"\n🎉 全部完成！图表已保存到 {OUT}/")
