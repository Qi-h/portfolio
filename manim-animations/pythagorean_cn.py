from manim import *

BG = "#1C1C1C"
PRIMARY = "#58C4DD"
SECONDARY = "#83C167"
ACCENT = "#FFFF00"
HIGHLIGHT = "#FF6B6B"
PURPLE = "#C17CF5"
ORANGE = "#FF9F43"
MONO = "Consolas"


class PythagoreanCN(Scene):
    def construct(self):
        self.camera.background_color = BG

        # ========== 场景1: 标题 ==========
        title = Text("勾股定理", font_size=52, color=PRIMARY, font=MONO, weight=BOLD)
        subtitle = Text("Pythagorean Theorem", font_size=28, color=GRAY_B, font=MONO)
        subtitle.next_to(title, DOWN, buff=0.4)
        formula_preview = Text("a² + b² = c²", font_size=32, color=WHITE, font=MONO)
        formula_preview.next_to(subtitle, DOWN, buff=0.5)

        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.8)
        self.play(FadeIn(formula_preview, shift=UP * 0.2), run_time=0.8)
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle), FadeOut(formula_preview), run_time=0.8)

        # ========== 场景2: 构建直角三角形 ==========
        intro_text = Text("首先，画一个直角三角形", font_size=26, color=GRAY_B, font=MONO)
        intro_text.to_edge(UP, buff=0.5)
        self.play(Write(intro_text), run_time=0.8)

        # 直角三角形顶点
        A = np.array([-2, -1.5, 0])  # 左下
        B = np.array([2, -1.5, 0])   # 右下
        C = np.array([-2, 1.5, 0])   # 左上

        # 画三角形
        triangle = Polygon(A, B, C, stroke_color=WHITE, stroke_width=3, fill_color=PRIMARY, fill_opacity=0.15)

        # 顶点标签
        label_a = Text("A", font_size=22, color=ACCENT, font=MONO, weight=BOLD)
        label_b = Text("B", font_size=22, color=ACCENT, font=MONO, weight=BOLD)
        label_c = Text("C", font_size=22, color=ACCENT, font=MONO, weight=BOLD)
        label_a.next_to(A, DL, buff=0.2)
        label_b.next_to(B, DR, buff=0.2)
        label_c.next_to(C, UL, buff=0.2)

        # 直角标记
        right_angle_size = 0.35
        right_angle = VGroup(
            Line(A + RIGHT * right_angle_size, A + RIGHT * right_angle_size + UP * right_angle_size, color=ACCENT, stroke_width=2),
            Line(A + UP * right_angle_size, A + RIGHT * right_angle_size + UP * right_angle_size, color=ACCENT, stroke_width=2),
        )

        self.play(Create(triangle), run_time=1.5)
        self.play(
            FadeIn(label_a), FadeIn(label_b), FadeIn(label_c),
            Create(right_angle),
            run_time=0.8
        )
        self.wait(1)

        # 边标签
        side_a_label = Text("勾 = 3", font_size=22, color=ORANGE, font=MONO, weight=BOLD)
        side_b_label = Text("股 = 4", font_size=22, color=PURPLE, font=MONO, weight=BOLD)
        side_c_label = Text("弦 = 5", font_size=22, color=HIGHLIGHT, font=MONO, weight=BOLD)

        side_a_label.move_to((B + A) / 2 + DOWN * 0.4)
        side_b_label.move_to((C + A) / 2 + LEFT * 0.55)
        side_c_label.move_to((C + B) / 2 + UR * 0.45)

        self.play(
            FadeIn(side_a_label),
            FadeIn(side_b_label),
            FadeIn(side_c_label),
            run_time=0.8
        )

        explain = Text("直角位于 A 点，三边分别为 3、4、5", font_size=20, color=GRAY_C, font=MONO)
        explain.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(explain), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(intro_text), FadeOut(explain), run_time=0.5)

        # ========== 场景3: 在三条边上画正方形 ==========
        step_text = Text("在每条边上各画一个正方形", font_size=26, color=GRAY_B, font=MONO)
        step_text.to_edge(UP, buff=0.5)
        self.play(Write(step_text), run_time=0.8)

        # 在边 a (底边 AB) 上画正方形 - 向下
        sq_a = Polygon(
            A, B,
            B + DOWN * 3, A + DOWN * 3,
            stroke_color=ORANGE, stroke_width=2,
            fill_color=ORANGE, fill_opacity=0.25
        )

        # 在边 b (左边 AC) 上画正方形 - 向左
        sq_b = Polygon(
            A, C,
            C + LEFT * 4, A + LEFT * 4,
            stroke_color=PURPLE, stroke_width=2,
            fill_color=PURPLE, fill_opacity=0.25
        )

        # 在边 c (斜边 BC) 上画正方形 - 向右上
        BC = B - C
        BC_perp = np.array([BC[1], -BC[0], 0])
        BC_perp = BC_perp / np.linalg.norm(BC_perp) * np.linalg.norm(BC)

        sq_c = Polygon(
            C, B,
            B + BC_perp, C + BC_perp,
            stroke_color=HIGHLIGHT, stroke_width=2,
            fill_color=HIGHLIGHT, fill_opacity=0.25
        )

        # 正方形面积标签
        area_a = Text("勾² = 9", font_size=24, color=ORANGE, font=MONO, weight=BOLD)
        area_b = Text("股² = 16", font_size=24, color=PURPLE, font=MONO, weight=BOLD)
        area_c = Text("弦² = 25", font_size=24, color=HIGHLIGHT, font=MONO, weight=BOLD)

        area_a.move_to(A + DOWN * 1.5)
        area_b.move_to(A + LEFT * 2)
        area_c.move_to((C + B) / 2 + BC_perp / 2)

        self.play(Create(sq_a), run_time=1.0)
        self.play(FadeIn(area_a), run_time=0.5)
        self.wait(0.5)

        self.play(Create(sq_b), run_time=1.0)
        self.play(FadeIn(area_b), run_time=0.5)
        self.wait(0.5)

        self.play(Create(sq_c), run_time=1.0)
        self.play(FadeIn(area_c), run_time=0.5)
        self.wait(1.5)

        # ========== 场景4: 展示公式 ==========
        self.play(FadeOut(step_text), run_time=0.3)

        proof_text = Text("勾股定理的公式为：", font_size=24, color=GRAY_B, font=MONO)
        proof_text.to_edge(UP, buff=0.5)
        self.play(Write(proof_text), run_time=0.8)

        formula_main = Text("a² + b² = c²", font_size=44, color=WHITE, font=MONO, weight=BOLD)
        formula_main.to_edge(UP, buff=1.2)

        self.play(Write(formula_main), run_time=1.0)
        self.wait(1)

        formula_sub = Text("3² + 4² = 5²", font_size=38, color=ACCENT, font=MONO, weight=BOLD)
        formula_sub.next_to(formula_main, DOWN, buff=0.4)

        self.play(Write(formula_sub), run_time=1.0)
        self.wait(1)

        formula_calc = Text("9 + 16 = 25", font_size=38, color=SECONDARY, font=MONO, weight=BOLD)
        formula_calc.next_to(formula_sub, DOWN, buff=0.4)

        self.play(Write(formula_calc), run_time=1.0)
        self.wait(1)

        check = Text("验证成立！", font_size=36, color=SECONDARY, font=MONO, weight=BOLD)
        check.next_to(formula_calc, DOWN, buff=0.5)
        self.play(FadeIn(check, scale=1.5), run_time=0.6)
        self.wait(2)

        # ========== 场景5: 面积可视化对比 ==========
        self.play(
            FadeOut(proof_text), FadeOut(formula_main),
            FadeOut(formula_sub), FadeOut(formula_calc), FadeOut(check),
            run_time=0.5
        )

        compare_text = Text("面积对比：两个小正方形之和 = 大正方形", font_size=24, color=GRAY_B, font=MONO)
        compare_text.to_edge(UP, buff=0.5)
        self.play(Write(compare_text), run_time=0.8)

        self.play(
            sq_a.animate.set_fill(ORANGE, opacity=0.6),
            sq_b.animate.set_fill(PURPLE, opacity=0.6),
            run_time=0.8
        )
        self.wait(0.5)

        self.play(
            sq_a.animate.set_fill(ORANGE, opacity=0.25),
            sq_b.animate.set_fill(PURPLE, opacity=0.25),
            sq_c.animate.set_fill(HIGHLIGHT, opacity=0.6),
            run_time=0.8
        )
        self.wait(0.5)

        for _ in range(2):
            self.play(
                sq_a.animate.set_fill(ORANGE, opacity=0.6),
                sq_b.animate.set_fill(PURPLE, opacity=0.6),
                sq_c.animate.set_fill(HIGHLIGHT, opacity=0.25),
                run_time=0.5
            )
            self.play(
                sq_a.animate.set_fill(ORANGE, opacity=0.25),
                sq_b.animate.set_fill(PURPLE, opacity=0.25),
                sq_c.animate.set_fill(HIGHLIGHT, opacity=0.6),
                run_time=0.5
            )

        self.play(
            sq_a.animate.set_fill(ORANGE, opacity=0.25),
            sq_b.animate.set_fill(PURPLE, opacity=0.25),
            sq_c.animate.set_fill(HIGHLIGHT, opacity=0.25),
            run_time=0.3
        )
        self.wait(1)

        # ========== 场景6: 最终总结 ==========
        self.play(
            FadeOut(compare_text),
            FadeOut(triangle), FadeOut(right_angle),
            FadeOut(label_a), FadeOut(label_b), FadeOut(label_c),
            FadeOut(side_a_label), FadeOut(side_b_label), FadeOut(side_c_label),
            FadeOut(sq_a), FadeOut(sq_b), FadeOut(sq_c),
            FadeOut(area_a), FadeOut(area_b), FadeOut(area_c),
            run_time=0.8
        )

        final_title = Text("勾股定理", font_size=48, color=PRIMARY, font=MONO, weight=BOLD)
        final_title.shift(UP * 1.5)

        final_formula = Text("a² + b² = c²", font_size=56, color=WHITE, font=MONO, weight=BOLD)
        final_formula.next_to(final_title, DOWN, buff=0.6)

        final_desc = Text(
            "在任意直角三角形中，\n斜边的平方等于\n两条直角边的平方之和。",
            font_size=24, color=GRAY_B, font=MONO,
            line_spacing=1.3
        )
        final_desc.next_to(final_formula, DOWN, buff=0.6)

        chinese = Text("勾² + 股² = 弦²", font_size=40, color=ACCENT, font=MONO, weight=BOLD)
        chinese.next_to(final_desc, DOWN, buff=0.6)

        history = Text("中国最早见于《周髀算经》", font_size=20, color=GRAY_C, font=MONO)
        history.next_to(chinese, DOWN, buff=0.4)

        self.play(Write(final_title), run_time=1.0)
        self.play(Write(final_formula), run_time=1.2)
        self.play(FadeIn(final_desc, shift=UP * 0.2), run_time=0.8)
        self.wait(1)
        self.play(Write(chinese), run_time=1.0)
        self.play(FadeIn(history, shift=UP * 0.2), run_time=0.6)
        self.wait(3)
