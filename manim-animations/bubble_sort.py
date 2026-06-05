from manim import *

BG = "#1C1C1C"
PRIMARY = "#58C4DD"
SECONDARY = "#83C167"
ACCENT = "#FFFF00"
HIGHLIGHT = "#FF6B6B"
MONO = "Consolas"

class BubbleSortAnimation(Scene):
    def construct(self):
        self.camera.background_color = BG

        # --- 数据 ---
        data = [5, 3, 8, 1, 6, 2, 7, 4]
        n = len(data)

        # --- 标题 ---
        title = Text("Bubble Sort", font_size=52, color=PRIMARY, font=MONO, weight=BOLD)
        subtitle = Text("冒泡排序动画演示", font_size=28, color=GRAY_B, font=MONO)
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.8)
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle), run_time=0.5)

        # --- 创建柱状图 + 数字标签 ---
        bar_width = 0.7
        spacing = 0.9
        max_val = max(data)
        base_y = -2.5

        bars = VGroup()
        labels = VGroup()

        for i, val in enumerate(data):
            x = (i - n / 2 + 0.5) * spacing + 0.5
            height = val / max_val * 3.5
            bar = Rectangle(
                width=bar_width,
                height=height,
                fill_color=PRIMARY,
                fill_opacity=0.85,
                stroke_color=WHITE,
                stroke_width=1.5,
            )
            bar.move_to(np.array([x, base_y + height / 2, 0]))
            bars.add(bar)

            label = Text(str(val), font_size=26, color=WHITE, font=MONO, weight=BOLD)
            label.next_to(bar, UP, buff=0.15)
            labels.add(label)

        # 底部索引
        indices = VGroup()
        for i in range(n):
            idx = Text(str(i), font_size=18, color=GRAY_C, font=MONO)
            idx.next_to(bars[i], DOWN, buff=0.2)
            indices.add(idx)

        self.play(
            *[GrowFromEdge(b, DOWN) for b in bars],
            *[FadeIn(l, shift=DOWN * 0.2) for l in labels],
            *[FadeIn(idx) for idx in indices],
            run_time=1.2
        )
        self.wait(0.8)

        # --- 状态栏 ---
        status = Text("", font_size=22, color=ACCENT, font=MONO)
        status.to_edge(UP, buff=0.4)

        pass_text = Text("", font_size=20, color=GRAY_B, font=MONO)
        pass_text.to_edge(DOWN, buff=0.3)

        # --- 冒泡排序动画 ---
        for i in range(n - 1):
            # 显示当前轮次
            new_pass = Text(f"Pass {i + 1}/{n - 1}", font_size=20, color=GRAY_B, font=MONO)
            new_pass.to_edge(DOWN, buff=0.3)
            self.play(ReplacementTransform(pass_text, new_pass), run_time=0.4)
            pass_text = new_pass

            for j in range(n - 1 - i):
                # 高亮正在比较的两个元素
                self.play(
                    bars[j].animate.set_fill(HIGHLIGHT, opacity=0.95),
                    bars[j + 1].animate.set_fill(HIGHLIGHT, opacity=0.95),
                    run_time=0.3
                )

                # 显示比较信息
                new_status = Text(
                    f"Compare: {data[j]} vs {data[j + 1]}",
                    font_size=22, color=ACCENT, font=MONO
                )
                new_status.to_edge(UP, buff=0.4)
                self.play(ReplacementTransform(status, new_status), run_time=0.2)
                status = new_status

                if data[j] > data[j + 1]:
                    # 显示交换
                    swap_text = Text(
                        f"Swap! {data[j]} > {data[j + 1]}",
                        font_size=22, color=HIGHLIGHT, font=MONO
                    )
                    swap_text.to_edge(UP, buff=0.4)
                    self.play(ReplacementTransform(status, swap_text), run_time=0.2)
                    status = swap_text

                    # 交换数据
                    data[j], data[j + 1] = data[j + 1], data[j]

                    # 交换柱子位置
                    pos_j = bars[j].get_center()
                    pos_j1 = bars[j + 1].get_center()
                    lbl_j = labels[j].get_center()
                    lbl_j1 = labels[j + 1].get_center()

                    self.play(
                        bars[j].animate.move_to(np.array([pos_j1[0], pos_j1[1], 0])),
                        bars[j + 1].animate.move_to(np.array([pos_j[0], pos_j[1], 0])),
                        labels[j].animate.move_to(np.array([lbl_j1[0], lbl_j1[1], 0])),
                        labels[j + 1].animate.move_to(np.array([lbl_j[0], lbl_j[1], 0])),
                        run_time=0.5
                    )

                    # 交换引用
                    bars[j], bars[j + 1] = bars[j + 1], bars[j]
                    labels[j], labels[j + 1] = labels[j + 1], labels[j]

                self.wait(0.15)

                # 恢复颜色
                if j + 1 == n - 1 - i:
                    self.play(
                        bars[j + 1].animate.set_fill(SECONDARY, opacity=0.9),
                        bars[j].animate.set_fill(PRIMARY, opacity=0.85),
                        run_time=0.2
                    )
                else:
                    self.play(
                        bars[j].animate.set_fill(PRIMARY, opacity=0.85),
                        bars[j + 1].animate.set_fill(PRIMARY, opacity=0.85),
                        run_time=0.2
                    )

            # 最后一个已排好，变绿
            self.play(
                bars[n - 1 - i].animate.set_fill(SECONDARY, opacity=0.9),
                run_time=0.3
            )

        # 第一个也变绿
        self.play(bars[0].animate.set_fill(SECONDARY, opacity=0.9), run_time=0.3)

        # --- 完成 ---
        done_status = Text("Sorting Complete!", font_size=26, color=SECONDARY, font=MONO, weight=BOLD)
        done_status.to_edge(UP, buff=0.4)
        self.play(
            ReplacementTransform(status, done_status),
            *[bars[i].animate.set_fill(SECONDARY, opacity=0.9) for i in range(n)],
            run_time=0.8
        )
        self.wait(0.5)

        # 所有柱子弹跳一下表示完成
        animations = []
        for i, bar in enumerate(bars):
            anim = bar.animate.shift(UP * 0.3).set_rate_functions(rush_from)
            animations.append(anim)
        self.play(*animations, run_time=0.4)
        self.play(*[bar.animate.shift(DOWN * 0.3) for bar in bars], run_time=0.4)

        self.wait(2)
