"""
生成示例数据 CSV 文件，供 visualize.py 使用。
运行: python generate_sample_data.py
"""

import pandas as pd
import numpy as np
import os

np.random.seed(42)
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1. 月度销售数据
months = ["1月", "2月", "3月", "4月", "5月", "6月",
          "7月", "8月", "9月", "10月", "11月", "12月"]
sales = pd.DataFrame({
    "月份": months,
    "电子产品": [120, 135, 148, 160, 175, 190, 210, 225, 200, 185, 230, 280],
    "服装鞋帽": [95, 88, 110, 130, 145, 160, 155, 140, 170, 180, 210, 250],
    "食品饮料": [200, 185, 195, 210, 220, 240, 260, 255, 230, 215, 225, 270],
    "家居日用": [80, 75, 90, 105, 115, 125, 130, 120, 110, 100, 135, 165],
})
sales.to_csv(os.path.join(OUTPUT_DIR, "monthly_sales.csv"), index=False, encoding="utf-8-sig")

# 2. 日活趋势数据
days = pd.date_range("2025-01-01", periods=90, freq="D")
base = 5000 + np.cumsum(np.random.randn(90) * 80)
trend = pd.DataFrame({
    "日期": days.strftime("%Y-%m-%d"),
    "日活跃用户": np.clip(base + np.sin(np.arange(90) / 7 * 2 * np.pi) * 300, 3000, 9000).astype(int),
    "新增用户": np.clip(np.random.poisson(320, 90) + np.sin(np.arange(90) / 7 * 2 * np.pi) * 50, 100, 800).astype(int),
})
trend.to_csv(os.path.join(OUTPUT_DIR, "daily_trend.csv"), index=False, encoding="utf-8-sig")

# 3. 市场份额数据
share = pd.DataFrame({
    "品牌": ["品牌A", "品牌B", "品牌C", "品牌D", "品牌E", "其他"],
    "市场份额": [32.5, 24.8, 18.3, 12.1, 7.5, 4.8],
})
share.to_csv(os.path.join(OUTPUT_DIR, "market_share.csv"), index=False, encoding="utf-8-sig")

# 4. 相关性矩阵原始数据
n = 200
corr_df = pd.DataFrame({
        "广告投入": np.random.uniform(10, 100, n),
        "社交媒体曝光": np.random.uniform(1000, 50000, n),
        "网站流量": np.random.uniform(5000, 100000, n),
        "转化率": np.random.uniform(1, 10, n),
        "客单价": np.random.uniform(50, 500, n),
        "复购率": np.random.uniform(5, 40, n),
    })
# 人为制造一些相关性
corr_df["网站流量"] = corr_df["社交媒体曝光"] * 1.8 + np.random.normal(0, 5000, n)
corr_df["转化率"] = corr_df["广告投入"] * 0.05 + np.random.normal(0, 1, n) + 3
corr_df["客单价"] = corr_df["转化率"] * 20 + np.random.normal(0, 30, n) + 100
corr_df["复购率"] = corr_df["客单价"] * -0.03 + np.random.normal(0, 3, n) + 25
corr_df.to_csv(os.path.join(OUTPUT_DIR, "business_metrics.csv"), index=False, encoding="utf-8-sig")

print(f"✅ 已生成 4 个 CSV 文件到 {OUTPUT_DIR}/")
for f in os.listdir(OUTPUT_DIR):
    print(f"   - {f}")
