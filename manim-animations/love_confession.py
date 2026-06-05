from manim import *
import random

BG = "#0A0A0A"
NEON_PINK = "#FF00FF"
NEON_CYAN = "#00FFFF"
NEON_ROSE = "#FF6B9D"
NEON_GOLD = "#FFD700"
NEON_PURPLE = "#C77DFF"
NEON_WHITE = "#FFFFFF"
HEART_RED = "#FF2D55"


class LoveConfession(Scene):
    def construct(self):
        self.camera.background_color = BG

        # ========== 阶段1: 星尘 ==========
        stars = VGroup()
        for _ in range(30):
            x = random.uniform(-6, 6)
            y = random.uniform(-3, 3)
            size = random.uniform(0.02, 0.04)
            color = random.choice([NEON_WHITE, NEON_CYAN, NEON_GOLD])
            s = Dot(point=np.array([x, y, 0]), radius=size, color=color)
            s.set_opacity(random.uniform(0.3, 0.7))
            stars.add(s)
        self.add(stars)
        self.play(
            *[s.animate.shift(np.array([random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), 0])) for s in stars],
            run_time=2, rate_func=smooth
        )

        # ========== 阶段2: 粒子聚成爱心 ==========
        def heart_point(t, scale=1.2):
            x = 16 * np.sin(t) ** 3
            y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)
            return np.array([x * scale / 16, y * scale / 16 + 0.2, 0])

        heart_dots = VGroup()
        for i in range(40):
            t = i / 40 * TAU
            pos = heart_point(t)
            d = Dot(point=pos, radius=random.uniform(0.025, 0.04), color=HEART_RED)
            d.set_opacity(0)
            heart_dots.add(d)
        for _ in range(20):
            t = random.uniform(0, TAU)
            sc = random.uniform(0.3, 0.9)
            pos = heart_point(t, scale=1.2 * sc)
            d = Dot(point=pos, radius=random.uniform(0.02, 0.03), color=HEART_RED)
            d.set_opacity(0)
            heart_dots.add(d)

        self.add(heart_dots)
        gather = []
        for i, hd in enumerate(heart_dots):
            if i < len(stars):
                gather.append(stars[i].animate.move_to(hd.get_center()).set_color(HEART_RED).set_opacity(0.9))
            else:
                gather.append(hd.animate.set_opacity(random.uniform(0.5, 0.9)))
        self.play(*gather, run_time=2.0, rate_func=rush_from)
        self.remove(stars)

        # 脉冲
        self.play(*[d.animate.set_opacity(1).scale(1.06) for d in heart_dots], run_time=0.35)
        self.play(*[d.animate.set_opacity(0.7).scale(1/1.06) for d in heart_dots], run_time=0.35)
        self.wait(0.3)

        # 缩小到左上
        heart_group = VGroup(*heart_dots)
        self.play(heart_group.animate.scale(0.3).to_edge(UL, buff=0.6).set_opacity(0.4), run_time=0.8)

        # ========== 阶段3: 逐句文字 ==========
        sentences = [
            ("世界很大",      NEON_CYAN,  0.8),
            ("人来人往",      NEON_CYAN,  0.8),
            ("而我",          NEON_ROSE,  0.8),
            ("偏偏遇见了你",  NEON_ROSE,  1.2),
            ("你的名字",      NEON_GOLD,  0.8),
            ("是我见过的",    NEON_GOLD,  0.8),
            ("最美的情诗",    NEON_GOLD,  1.2),
            ("刘燕",          HEART_RED,  1.5),
            ("我喜欢你",      NEON_PINK,  1.2),
            ("不是说说而已",  NEON_PINK,  1.2),
        ]

        current_text = None
        for text_str, color, wait_time in sentences:
            new_text = Text(text_str, font_size=44, color=color, font="Microsoft YaHei", weight=BOLD)
            new_text.move_to(ORIGIN)
            if current_text:
                self.play(
                    current_text.animate.set_opacity(0).shift(UP * 0.3),
                    FadeIn(new_text, shift=DOWN * 0.3),
                    run_time=0.6
                )
            else:
                self.play(FadeIn(new_text, shift=DOWN * 0.2), run_time=0.6)
            current_text = new_text
            self.wait(wait_time)

        if current_text:
            self.play(current_text.animate.set_opacity(0), run_time=0.5)

        # ========== 阶段4: 大爱心 + 名字 + 告白 ==========
        big_heart = VGroup()
        for i in range(60):
            t = i / 60 * TAU
            pos = heart_point(t, scale=2.2)
            d = Dot(point=pos, radius=random.uniform(0.025, 0.04), color=HEART_RED)
            big_heart.add(d)
        for _ in range(30):
            t = random.uniform(0, TAU)
            sc = random.uniform(0.3, 0.95)
            pos = heart_point(t, scale=2.2 * sc)
            d = Dot(point=pos, radius=random.uniform(0.015, 0.03), color=HEART_RED)
            d.set_opacity(random.uniform(0.3, 0.7))
            big_heart.add(d)

        big_heart.shift(UP * 0.6)
        for d in big_heart:
            d.set_opacity(0)
        self.add(big_heart)

        self.play(*[d.animate.set_opacity(random.uniform(0.6, 1.0)) for d in big_heart], run_time=1.2)

        # 名字
        name = Text("刘燕", font_size=80, color=NEON_GOLD, font="Microsoft YaHei", weight=BOLD)
        name_glow = Text("刘燕", font_size=84, color=NEON_PINK, font="Microsoft YaHei", weight=BOLD)
        name_glow.set_opacity(0.25)
        name.shift(DOWN * 1.6)
        name_glow.shift(DOWN * 1.6)

        self.play(FadeIn(name_glow, scale=1.2), FadeIn(name, scale=1.05), run_time=1.2, rate_func=rush_from)

        # 告白
        confession = Text("我喜欢你", font_size=60, color=NEON_PINK, font="Microsoft YaHei", weight=BOLD)
        c_glow = Text("我喜欢你", font_size=64, color=NEON_ROSE, font="Microsoft YaHei", weight=BOLD)
        c_glow.set_opacity(0.2)
        confession.next_to(name, DOWN, buff=0.5)
        c_glow.next_to(name, DOWN, buff=0.5)

        self.play(FadeIn(c_glow, scale=1.15), FadeIn(confession, scale=1.05), run_time=1.0, rate_func=rush_from)

        # 闪烁
        for _ in range(3):
            self.play(
                confession.animate.set_opacity(0.3), name.animate.set_opacity(0.4),
                c_glow.animate.set_opacity(0.05), name_glow.animate.set_opacity(0.08),
                run_time=0.08
            )
            self.play(
                confession.animate.set_opacity(1.0), name.animate.set_opacity(1.0),
                c_glow.animate.set_opacity(0.2), name_glow.animate.set_opacity(0.25),
                run_time=0.08
            )

        self.wait(0.5)

        # 飘出小心心
        mini = VGroup()
        for _ in range(12):
            angle = random.uniform(0, TAU)
            dist = random.uniform(1, 3)
            start = np.array([np.cos(angle) * dist, np.sin(angle) * dist, 0]) + UP * 0.6
            d = Dot(point=start, radius=random.uniform(0.02, 0.04),
                    color=random.choice([HEART_RED, NEON_PINK, NEON_GOLD]))
            d.set_opacity(random.uniform(0.5, 1.0))
            mini.add(d)
        self.add(mini)

        self.play(*[m.animate.shift(
            np.array([random.uniform(-0.5, 0.5), random.uniform(0.5, 1.5), 0])
        ).set_opacity(0) for m in mini], run_time=2.0, rate_func=slow_into)

        self.wait(2)

        # ========== 阶段5: 最终定格 ==========
        self.play(
            big_heart.animate.set_opacity(0),
            confession.animate.set_opacity(0), c_glow.animate.set_opacity(0),
            name_glow.animate.set_opacity(0),
            run_time=1.2
        )

        final_name = Text("刘燕", font_size=72, color=NEON_GOLD, font="Microsoft YaHei", weight=BOLD)
        final_name.shift(DOWN * 1.6)
        subtitle = Text("愿所有美好，都与你有关", font_size=28, color=NEON_CYAN, font="Microsoft YaHei")
        subtitle.next_to(final_name, DOWN, buff=0.6)

        self.play(FadeIn(final_name), run_time=1.0)
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=1.0)
        self.wait(3)
