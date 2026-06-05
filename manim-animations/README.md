# Manim 动画作品集 / Manim Animation Portfolio

使用 Manim Community Edition 制作的动画视频，1080p / 720p 高清渲染。

## 作品列表

### 1. 告白动画 — 霓虹星空粒子效果
- **文件:** `love_confession.py`
- **效果:** 星尘飘动 → 粒子聚成爱心 → 逐句文字 → 霓虹名字闪烁 → 小心心飘散
- **风格:** 霓虹灯 + 粒子特效 + 暗黑背景

### 2. 霓虹粒子爆炸
- **文件:** `neon_explosion.py`
- **效果:** 能量聚集 → 核心膨胀 → 250粒子爆炸 → 冲击波 → 二次火花 → BOOM文字碎裂
- **风格:** 霓虹灯 + 粒子物理 + 暗黑背景

### 3. 勾股定理动画
- **文件:** `pythagorean_cn.py`
- **效果:** 直角三角形 → 三边正方形 → 公式推导 → 面积对比闪烁 → 总结
- **风格:** 教育动画 + 中文解说 + 几何可视化

### 4. 冒泡排序动画
- **文件:** `bubble_sort.py`
- **效果:** 柱状图 → 逐元素比较 → 交换动画 → 排序完成弹跳
- **风格:** 算法可视化 + 中文标注

## 依赖

```bash
pip install manim
# ffmpeg (必须)
```

## 渲染

```bash
manim -qm script.py SceneName   # 720p
manim -qh script.py SceneName   # 1080p
```

## 技术亮点

- 粒子系统（250+ 粒子并行动画）
- 参数方程图形（心形线）
- 霓虹灯发光效果
- 中文字体渲染（Microsoft YaHei）
- 多阶段动画编排
- 响应式布局和配色方案
