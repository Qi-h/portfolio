# 数据可视化项目 / Data Visualization Project

## 中文

### 项目简介

使用 Python (matplotlib + seaborn + pandas) 生成四类专业风格的数据可视化图表。

### 功能

| 图表类型 | 文件 | 描述 |
|---------|------|------|
| 柱状图 | `01_bar_sales.png` | 2025 年四大品类（电子产品、服装鞋帽、食品饮料、家居日用）月度销售对比 |
| 折线图 | `02_line_trend.png` | Q1 用户增长趋势（日活 + 新增双轴） |
| 饼图 | `03_pie_share.png` | 行业市场份额环形饼图 |
| 热力图 | `04_heatmap_corr.png` | 六项业务指标相关性矩阵 |

### 安装与运行

```bash
pip install -r requirements.txt
python generate_sample_data.py   # 生成 data/ 下的 CSV
python visualize.py              # 生成 output/ 下的 PNG
```

### 目录结构

```
data-visualization/
├── README.md
├── requirements.txt
├── generate_sample_data.py   # 数据生成
├── visualize.py              # 图表生成
├── data/                     # CSV 数据 (运行 generate_sample_data.py 后生成)
└── output/                   # PNG 图表 (运行 visualize.py 后生成)
```

---

## English

### Overview

Generate four professional data visualizations using Python (matplotlib + seaborn + pandas).

### Charts

| Type | File | Description |
|------|------|-------------|
| Bar Chart | `01_bar_sales.png` | Monthly sales comparison across 4 product categories |
| Line Chart | `02_line_trend.png` | Q1 user growth trends (DAU + new users, dual-axis) |
| Pie Chart | `03_pie_share.png` | Market share donut chart |
| Heatmap | `04_heatmap_corr.png` | Correlation matrix of 6 business metrics |

### Quick Start

```bash
pip install -r requirements.txt
python generate_sample_data.py   # generates CSVs in data/
python visualize.py              # generates PNGs in output/
```

### Project Structure

```
data-visualization/
├── README.md
├── requirements.txt
├── generate_sample_data.py   # sample data generator
├── visualize.py              # chart generator
├── data/                     # CSV data (after running generate_sample_data.py)
└── output/                   # PNG charts (after running visualize.py)
```
