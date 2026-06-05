from manim import *
import random

BG = "#0A0A0A"


class NeonExplosion(Scene):
    def construct(self):
        self.camera.background_color = BG

        # 霓虹配色
        NEON_PINK = "#FF00FF"
        NEON_CYAN = "#00FFFF"
        NEON_GREEN = "#39FF14"
        NEON_ORANGE = "#FF6600"
        NEON_YELLOW = "#FFFF00"
        NEON_PURPLE = "#BF00FF"
        NEON_RED = "#FF0044"
        NEON_BLUE = "#0088FF"

        colors = [NEON_PINK, NEON_CYAN, NEON_GREEN, NEON_ORANGE,
                  NEON_YELLOW, NEON_PURPLE, NEON_RED, NEON_BLUE]

        # ========== 阶段1: 能量聚集 ==========
        # 中心点脉冲光圈
        center = ORIGIN
        glow_circles = VGroup()
        for i in range(5):
            c = Circle(
                radius=0.1 + i * 0.15,
                stroke_color=NEON_CYAN,
                stroke_width=2 - i * 0.3,
                fill_opacity=0,
            )
            glow_circles.add(c)

        self.play(
            *[Create(gc) for gc in glow_circles],
            run_time=0.8
        )

        # 小粒子从四面八方飞向中心
        particles_in = VGroup()
        for _ in range(60):
            angle = random.uniform(0, TAU)
            dist = random.uniform(3, 6)
            start = np.array([np.cos(angle) * dist, np.sin(angle) * dist, 0])
            size = random.uniform(0.02, 0.06)
            color = random.choice(colors)
            p = Dot(point=start, radius=size, color=color)
            p.set_opacity(random.uniform(0.6, 1.0))
            particles_in.add(p)

        self.add(particles_in)

        # 粒子飞向中心并消失
        animations_in = []
        for p in particles_in:
            anim = p.animate.move_to(center).set_opacity(0)
            animations_in.append(anim)

        self.play(*animations_in, run_time=1.5, rate_func=rush_into)

        # 能量核心膨胀
        core = Circle(
            radius=0.15,
            fill_color=WHITE,
            fill_opacity=1.0,
            stroke_color=NEON_CYAN,
            stroke_width=4,
        )
        self.play(FadeOut(glow_circles), run_time=0.3)
        self.play(Create(core), run_time=0.3)

        # 核心快速膨胀发光
        for color in [NEON_CYAN, NEON_PINK, WHITE]:
            self.play(
                core.animate.set_fill(color, opacity=1).scale(1.3),
                run_time=0.15
            )

        self.play(
            core.animate.scale(2).set_fill(WHITE, opacity=0.9),
            run_time=0.2
        )

        # ========== 阶段2: 爆炸！ ==========
        self.play(FadeOut(core), run_time=0.05)

        # 冲击波环
        shockwaves = VGroup()
        for i in range(4):
            sw = Circle(
                radius=0.1,
                stroke_color=colors[i],
                stroke_width=6 - i * 1.2,
                fill_opacity=0,
            )
            shockwaves.add(sw)
        self.add(shockwaves)

        # 爆炸粒子
        num_particles = 250
        explosion_particles = VGroup()
        particle_targets = []
        particle_colors = []

        for _ in range(num_particles):
            angle = random.uniform(0, TAU)
            # 不同距离层，模拟多环爆炸
            layer = random.choice([2.5, 4.0, 5.5, 7.0])
            dist = layer + random.uniform(-0.5, 0.5)
            end_x = np.cos(angle) * dist
            end_y = np.sin(angle) * dist

            size = random.uniform(0.015, 0.05)
            color = random.choice(colors)
            particle_colors.append(color)

            p = Dot(point=center, radius=size, color=color)
            p.set_opacity(random.uniform(0.7, 1.0))
            explosion_particles.add(p)
            particle_targets.append(np.array([end_x, end_y, 0]))

        self.add(explosion_particles)

        # 爆炸粒子飞散 + 冲击波扩散
        explosion_anims = []
        for i, p in enumerate(explosion_particles):
            anim = p.animate.move_to(particle_targets[i])
            explosion_anims.append(anim)

        shockwave_anims = []
        for i, sw in enumerate(shockwaves):
            target_radius = 3 + i * 2.5
            anim = sw.animate.scale(target_radius / 0.1).set_stroke(opacity=0.2 + i * 0.15)
            shockwave_anims.append(anim)

        self.play(
            *explosion_anims,
            *shockwave_anims,
            run_time=2.0,
            rate_func=rush_from
        )

        # 消散冲击波
        self.play(
            *[sw.animate.set_stroke(opacity=0) for sw in shockwaves],
            run_time=0.8
        )
        self.remove(shockwaves)

        # ========== 阶段3: 粒子拖尾 & 二次爆发 ==========
        # 粒子继续飘散并淡出
        fade_anims = []
        drift_anims = []
        for p in explosion_particles:
            # 继续向外飘
            direction = p.get_center() - center
            norm = np.linalg.norm(direction)
            if norm > 0:
                direction = direction / norm
            drift = direction * random.uniform(0.5, 1.5)
            drift_anims.append(p.animate.shift(drift).set_opacity(0))

        self.play(*drift_anims, run_time=1.5, rate_func=slow_into)

        self.remove(explosion_particles)

        # ========== 阶段4: 二次微型爆发（散射火花） ==========
        sparkles = VGroup()
        for _ in range(8):
            s_angle = random.uniform(0, TAU)
            s_dist = random.uniform(0.5, 2.5)
            s_center = np.array([np.cos(s_angle) * s_dist, np.sin(s_angle) * s_dist, 0])

            for _ in range(12):
                p_angle = random.uniform(0, TAU)
                p_dist = random.uniform(0.1, 0.8)
                p_end = s_center + np.array([np.cos(p_angle) * p_dist, np.sin(p_angle) * p_dist, 0])
                color = random.choice(colors)
                p = Dot(point=s_center, radius=random.uniform(0.01, 0.03), color=color)
                p.set_opacity(random.uniform(0.5, 1.0))
                sparkles.add(p)

        self.add(sparkles)

        # 微型爆炸
        sparkle_anims = []
        idx = 0
        for _ in range(8):
            s_angle = random.uniform(0, TAU)
            s_dist = random.uniform(0.5, 2.5)
            s_center = np.array([np.cos(s_angle) * s_dist, np.sin(s_angle) * s_dist, 0])

            for _ in range(12):
                if idx < len(sparkles):
                    p = sparkles[idx]
                    direction = p.get_center() - s_center
                    norm = np.linalg.norm(direction)
                    if norm > 0:
                        direction = direction / norm
                    sparkle_anims.append(
                        p.animate.shift(direction * random.uniform(0.3, 0.8)).set_opacity(0)
                    )
                    idx += 1

        self.play(*sparkle_anims, run_time=1.2, rate_func=slow_into)
        self.remove(sparkles)

        # ========== 阶段5: 余烬飘落 ==========
        embers = VGroup()
        ember_targets = []
        for _ in range(40):
            x = random.uniform(-5, 5)
            y = random.uniform(1, 3.5)
            start = np.array([x, y, 0])
            end_y = random.uniform(-3.5, -2)
            end_x = x + random.uniform(-1.5, 1.5)

            color = random.choice([NEON_ORANGE, NEON_YELLOW, NEON_RED, NEON_PINK])
            size = random.uniform(0.015, 0.04)
            e = Dot(point=start, radius=size, color=color)
            e.set_opacity(random.uniform(0.4, 0.9))
            embers.add(e)
            ember_targets.append(np.array([end_x, end_y, 0]))

        self.add(embers)

        ember_anims = []
        for i, e in enumerate(embers):
            # 飘落 + 左右摇摆效果
            target = ember_targets[i]
            anim = e.animate.move_to(target).set_opacity(0)
            ember_anims.append(anim)

        self.play(*ember_anims, run_time=2.5, rate_func=lambda t: t * t)
        self.remove(embers)

        # ========== 阶段6: 最终闪光文字 ==========
        self.wait(0.5)

        # 霓虹文字出现
        text = Text("BOOM", font_size=72, color=NEON_CYAN, weight=BOLD, font="Consolas")

        # 霓虹光晕效果
        glow1 = Text("BOOM", font_size=74, color=NEON_PINK, weight=BOLD, font="Consolas")
        glow1.set_opacity(0.3)
        glow2 = Text("BOOM", font_size=78, color=NEON_CYAN, weight=BOLD, font="Consolas")
        glow2.set_opacity(0.15)

        self.play(
            FadeIn(glow2, scale=1.5),
            FadeIn(glow1, scale=1.3),
            FadeIn(text, scale=1.1),
            run_time=0.8,
            rate_func=rush_from
        )

        # 文字闪烁
        for _ in range(3):
            self.play(
                text.animate.set_opacity(0.3),
                glow1.animate.set_opacity(0.1),
                glow2.animate.set_opacity(0.05),
                run_time=0.08
            )
            self.play(
                text.animate.set_opacity(1.0),
                glow1.animate.set_opacity(0.3),
                glow2.animate.set_opacity(0.15),
                run_time=0.08
            )

        self.wait(0.5)

        # 文字碎裂消散
        text_shatter = VGroup()
        for letter_idx in range(4):
            char = Text(
                "BOOM"[letter_idx], font_size=72,
                color=random.choice(colors), weight=BOLD, font="Consolas"
            )
            char.move_to(text[letter_idx].get_center() if hasattr(text, '__getitem__') else text.get_center())
            text_shatter.add(char)

        self.remove(text, glow1, glow2)
        self.add(text_shatter)

        shatter_anims = []
        for char in text_shatter:
            angle = random.uniform(0, TAU)
            dist = random.uniform(2, 5)
            target = char.get_center() + np.array([np.cos(angle) * dist, np.sin(angle) * dist, 0])
            shatter_anims.append(
                char.animate.move_to(target).set_opacity(0).rotate(random.uniform(-1, 1))
            )

        self.play(*shatter_anims, run_time=1.2, rate_func=rush_from)
        self.remove(text_shatter)

        self.wait(1)
