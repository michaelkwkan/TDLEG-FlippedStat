import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)
# Rebuild to pilot v5 standard (2026-12-12): one insight — 95% is long-run
# procedure coverage, not a probability for this interval. Interval rain with
# capture tally (deck scheme mu=50, sigma=10, n=16, t interval, seed 7606).
SERIF = "Noto Serif"  # Latin Modern Roman absent in this env (fallback was sans)

def X(v):   # value 40..60 -> stage x
    return (v - 50) * 0.55

def Y(v):   # value -> stage y for vertical intervals
    return (v - 50) * 0.185

class T7_6_coverage(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.00,"B02":1.18,"B03":1.10,"B04":1.11,"B05":1.03,
                   "B06":0.88,"B07":1.18,"B08":1.18,"B09":1.25,"B10":1.28}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.85):
        return MathTex(tex, color=color).scale(scale)

    def token(self, text, color, radius=0.36):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1,
                   stroke_color=SLATE, stroke_width=3)
        t = Text(text, font=SERIF, color=INK_DARK).scale(0.66)
        return VGroup(c, t)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

    def fade_out(self, *mobs, run_time=0.8):
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def hop(self, mobs, run_time=0.45, height=0.2):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def hinterval(self, lo, hi, y, color, width=9):
        return VGroup(
            Line([X(lo), y, 0], [X(hi), y, 0], color=color, stroke_width=width),
            Line([X(lo), y - 0.24, 0], [X(lo), y + 0.24, 0], color=color, stroke_width=width - 2),
            Line([X(hi), y - 0.24, 0], [X(hi), y + 0.24, 0], color=color, stroke_width=width - 2),
            Dot([X((lo + hi) / 2), y, 0], color=color, radius=0.09))

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30).move_to([0, 2.55, 0])
        title = self.label("Ninety-Five Percent of What?", color=TEXT_LIGHT, size=52).move_to([0, 1.55, 0])
        topic = self.label("Topic 7.6", color=TEXT_MUTED, size=30).move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2).move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 mystery hook ----------
        self.start_beat(beat["B01"])
        head = self.label("a 95% interval", color=CYAN, size=36)
        self.slide_in(head, [0, 3.05, 0], run_time=1.0)
        axis = Line([X(40), -0.5, 0], [X(60), -0.5, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(axis), run_time=1.4, rate_func=smooth)
        ticks = VGroup()
        for val in (40, 45, 50, 55, 60):
            ticks.add(Line([X(val), -0.68, 0], [X(val), -0.32, 0], color=TEXT_MUTED, stroke_width=3))
            ticks.add(self.math(str(val), color=TEXT_MUTED, scale=0.62).move_to([X(val), -1.05, 0]))
        self.play_t(LaggedStart(*[Create(t) if isinstance(t, Line) else t.animate.set_opacity(1)
                                  for t in ticks], lag_ratio=0.12), run_time=1.6, rate_func=smooth)
        centre = Dot([X(52.4), -0.5, 0], color=PASTEL_BLUE, radius=0.13)
        centre.set_opacity(0); self.add(centre)
        self.play_t(centre.animate.set_opacity(1).scale(1.5), run_time=0.9, rate_func=ease_out_bounce)
        self.play_t(centre.animate.scale(1 / 1.5), run_time=0.6, rate_func=ease_in_out_sine)
        arm_l = Line([X(52.4), -0.5, 0], [X(48.3), -0.5, 0], color=PASTEL_BLUE, stroke_width=10)
        arm_r = Line([X(52.4), -0.5, 0], [X(56.5), -0.5, 0], color=PASTEL_BLUE, stroke_width=10)
        cap_l = Line([X(48.3), -0.82, 0], [X(48.3), -0.18, 0], color=PASTEL_BLUE, stroke_width=8)
        cap_r = Line([X(56.5), -0.82, 0], [X(56.5), -0.18, 0], color=PASTEL_BLUE, stroke_width=8)
        self.play_t(Create(arm_l), Create(arm_r), run_time=2.4, rate_func=ease_out_cubic)
        self.play_t(Create(cap_l), Create(cap_r), run_time=1.0, rate_func=smooth)
        lab_lo = self.math("48.3", color=PASTEL_BLUE, scale=0.8).move_to([X(48.3), 0.25, 0])
        lab_mid = self.math(r"\bar{x}=52.4", color=TEXT_LIGHT, scale=0.8).move_to([X(52.4), 0.35, 0])
        lab_hi = self.math("56.5", color=PASTEL_BLUE, scale=0.8).move_to([X(56.5), 0.25, 0])
        for lab in (lab_lo, lab_mid, lab_hi):
            lab.shift(DOWN * 0.4); lab.set_opacity(0); self.add(lab)
        self.play_t(*[l.animate.set_opacity(1).shift(UP * 0.4) for l in (lab_lo, lab_mid, lab_hi)],
                    run_time=1.3, rate_func=ease_out_cubic)
        q = self.token("?", GOLD, radius=0.38).move_to([X(48.3), 1.35, 0]); self.add(q)
        self.play_t(self.arc_to(q, [X(52.4), 1.55, 0], angle=-0.4), run_time=2.6, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q, [X(56.5), 1.35, 0], angle=-0.4), run_time=2.6, rate_func=ease_in_out_sine)
        ques = self.label("Truth inside — with 95% probability?", color=TEXT_LIGHT, size=38)
        self.slide_in(ques, [0, -2.15, 0], run_time=1.2)
        self.hop([q], run_time=0.7, height=0.22)
        self.play_t(ques.animate.shift(UP * 0.12), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(ques.animate.shift(DOWN * 0.12), run_time=1.5, rate_func=ease_in_out_sine)
        self.hook = VGroup(head, axis, ticks, centre, arm_l, arm_r, cap_l, cap_r,
                           lab_lo, lab_mid, lab_hi, q, ques)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook, run_time=0.8)
        card_q = self.label("Yes, no — or is the question broken?", color=TEXT_LIGHT, size=38)
        card_p = self.label("Pause. Commit first.", color=GOLD, size=32)
        card_q.move_to([0, 1.15, 0]); card_p.move_to([0, 0.3, 0])
        card = VGroup(card_q, card_p); card.shift(DOWN * 2.2)
        self.play_t(card.animate.shift(UP * 2.2), run_time=1.5, rate_func=ease_out_cubic)
        opts = VGroup()
        for txt, col, x in (("yes", PASTEL_GREEN, -3.2), ("no", CORAL, 0), ("broken?", GOLD, 3.2)):
            tok = self.token("?", col, radius=0.34).move_to([x, -1.15, 0])
            lab = self.label(txt, color=col, size=32).move_to([x, -1.95, 0])
            opts.add(VGroup(tok, lab))
        for o in opts:
            o.shift(DOWN * 1.6)
        self.play_t(LaggedStart(*[o.animate.shift(UP * 1.6) for o in opts], lag_ratio=0.25),
                    run_time=2.0, rate_func=ease_out_bounce)
        self.hop([o[0] for o in opts], run_time=0.8, height=0.18)
        self.play_t(card.animate.shift(UP * 0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(card.animate.shift(DOWN * 0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.predict_stage = VGroup(card, opts)
        self.end_beat()

        # ---------- B03 mu fixed, interval captures or misses ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_stage, run_time=0.8)
        scheme = self.label("population mean · fixed truth", color=TEXT_MUTED, size=26)
        scheme.move_to([-3.9, 3.55, 0]); scheme.set_opacity(0); self.add(scheme)
        self.play_t(scheme.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        mu_line = DashedLine([0, 2.9, 0], [0, -2.1, 0], color=GOLD, stroke_width=5, dash_length=0.18)
        self.play_t(Create(mu_line), run_time=1.6, rate_func=smooth)
        mu_lab = self.math(r"\mu=50", color=GOLD, scale=0.95).move_to([0.95, 3.0, 0])
        self.slide_in(mu_lab, [0.95, 3.0, 0], run_time=0.9)
        pin = self.token("μ", GOLD, radius=0.34).move_to([0, 2.35, 0]); self.add(pin)
        self.play_t(pin.animate.shift(DOWN * 0.0).scale(1.15), run_time=0.7, rate_func=ease_out_bounce)
        self.play_t(pin.animate.scale(1 / 1.15), run_time=0.6, rate_func=ease_in_out_sine)
        cap = self.hinterval(44, 56, 1.05, PASTEL_GREEN)
        cap.shift(LEFT * 3.2); self.add(cap)
        self.play_t(cap.animate.shift(RIGHT * 3.2), run_time=2.6, rate_func=ease_in_out_sine)
        cap_lab = self.label("✓ captures μ", color=PASTEL_GREEN, size=32).move_to([-4.6, 1.75, 0])
        self.slide_in(cap_lab, [-4.6, 1.75, 0], run_time=0.9)
        miss = self.hinterval(52.5, 60, -1.15, CORAL)
        miss.shift(RIGHT * 2.6); self.add(miss)
        self.play_t(miss.animate.shift(LEFT * 2.6), run_time=2.6, rate_func=ease_in_out_sine)
        miss_lab = self.label("✗ misses μ", color=CORAL, size=32).move_to([4.4, -0.45, 0])
        self.slide_in(miss_lab, [4.4, -0.45, 0], run_time=0.9)
        self.hop([pin], run_time=0.6, height=0.14)
        note = self.label("randomness lived in the sample", color=CYAN, size=32)
        self.slide_in(note, [0, -2.55, 0], run_time=1.1)
        self.play_t(cap.animate.shift(UP * 0.14), miss.animate.shift(DOWN * 0.14),
                    run_time=1.7, rate_func=ease_in_out_sine)
        self.play_t(cap.animate.shift(DOWN * 0.14), miss.animate.shift(UP * 0.14),
                    run_time=1.7, rate_func=ease_in_out_sine)
        self.fixed_stage = VGroup(scheme, mu_line, mu_lab, pin, cap, cap_lab, miss, miss_lab, note)
        self.end_beat()

        # ---------- B04 build one interval ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.fixed_stage, run_time=0.8)
        scheme2 = self.label("one sample · n=25 · t interval", color=TEXT_MUTED, size=26)
        scheme2.move_to([-3.45, 3.55, 0]); scheme2.set_opacity(0); self.add(scheme2)
        self.play_t(scheme2.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        import random as _r
        rng = _r.Random(76)
        dots = VGroup(*[Dot([rng.uniform(-4.6, 4.6), rng.uniform(0.9, 2.7), 0],
                           color=PASTEL_PURPLE, radius=0.09) for _ in range(25)])
        for d in dots:
            d.shift(UP * 1.8)
        self.add(dots)
        self.play_t(LaggedStart(*[d.animate.shift(DOWN * 1.8) for d in dots], lag_ratio=0.05),
                    run_time=2.6, rate_func=ease_in_quad)
        axis2 = Line([X(40), -0.5, 0], [X(60), -0.5, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(axis2), run_time=1.2, rate_func=smooth)
        self.play_t(LaggedStart(*[d.animate.move_to([X(52.4) + rng.uniform(-0.25, 0.25),
                                                    -0.5 + rng.uniform(-0.16, 0.16), 0])
                                  for d in dots], lag_ratio=0.04),
                    run_time=3.0, rate_func=ease_in_out_sine)
        mid = Dot([X(52.4), -0.5, 0], color=PASTEL_BLUE, radius=0.15)
        mid.set_opacity(0); self.add(mid)
        self.play_t(dots.animate.set_opacity(0.25), mid.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        xlab = self.math(r"\bar{x}=52.4,\ s=10", color=TEXT_LIGHT, scale=0.85).move_to([X(52.4), 0.45, 0])
        self.slide_in(xlab, [X(52.4), 0.45, 0], run_time=1.0)
        se = BraceBetweenPoints([X(52.4), -1.05, 0], [X(54.4), -1.05, 0], direction=DOWN, color=CYAN)
        self.play_t(Create(se), run_time=1.4, rate_func=smooth)
        se_lab = self.math(r"\mathrm{SE}=2", color=CYAN, scale=0.8).move_to([X(53.4), -1.88, 0])
        self.slide_in(se_lab, [X(53.4), -1.88, 0], run_time=0.9)
        arm_l2 = Line([X(52.4), -0.5, 0], [X(48.27), -0.5, 0], color=PASTEL_BLUE, stroke_width=10)
        arm_r2 = Line([X(52.4), -0.5, 0], [X(56.53), -0.5, 0], color=PASTEL_BLUE, stroke_width=10)
        self.play_t(Create(arm_l2), Create(arm_r2), run_time=3.0, rate_func=ease_out_cubic)
        cap_l2 = Line([X(48.27), -0.92, 0], [X(48.27), -0.08, 0], color=PASTEL_BLUE, stroke_width=9)
        cap_r2 = Line([X(56.53), -0.92, 0], [X(56.53), -0.08, 0], color=PASTEL_BLUE, stroke_width=9)
        self.play_t(Create(cap_l2), Create(cap_r2), run_time=0.9, rate_func=smooth)
        eq = self.math(r"52.4\pm2.064\times2=(48.27,\ 56.53)", color=GOLD, scale=0.95)
        eq.move_to([0, -2.55, 0]); eq.shift(DOWN * 0.4); eq.set_opacity(0); self.add(eq)
        self.play_t(eq.animate.set_opacity(1).shift(UP * 0.4), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(eq.animate.scale(1.07), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.scale(1 / 1.07), run_time=1.5, rate_func=ease_in_out_sine)
        self.build_stage = VGroup(scheme2, dots, axis2, mid, xlab, se, se_lab,
                                  arm_l2, arm_r2, cap_l2, cap_r2, eq)
        self.end_beat()

        # ---------- B05 twenty intervals rain ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.build_stage, run_time=0.8)
        scheme3 = self.label("t interval · n=16 · μ=50, σ=10 · seed 7606", color=TEXT_MUTED, size=25)
        scheme3.move_to([-2.9, 3.55, 0]); scheme3.set_opacity(0); self.add(scheme3)
        self.play_t(scheme3.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        mu_h = DashedLine([-6.1, 0, 0], [6.1, 0, 0], color=GOLD, stroke_width=5, dash_length=0.18)
        self.play_t(Create(mu_h), run_time=1.4, rate_func=smooth)
        mu_h_lab = self.math(r"\mu=50", color=GOLD, scale=0.8).move_to([6.35, 0.42, 0])
        self.slide_in(mu_h_lab, [6.35, 0.42, 0], run_time=0.8)
        tally = self.label("captured 0 · missed 0", color=TEXT_LIGHT, size=30).move_to([3.9, 3.5, 0])
        tally.set_opacity(0); self.add(tally)
        self.play_t(tally.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        captured = missed = 0
        intervals = VGroup(); crosses = VGroup()
        for r in v["first20"]:
            x = -5.32 + (r["i"] - 1) * 0.56
            lo, hi = r["mid"] - r["half"], r["mid"] + r["half"]
            col = PASTEL_GREEN if r["cover"] else CORAL
            grp = VGroup(
                Line([x, Y(lo), 0], [x, Y(hi), 0], color=col, stroke_width=7),
                Line([x - 0.13, Y(lo), 0], [x + 0.13, Y(lo), 0], color=col, stroke_width=6),
                Line([x - 0.13, Y(hi), 0], [x + 0.13, Y(hi), 0], color=col, stroke_width=6),
                Dot([x, Y(r["mid"]), 0], color=col, radius=0.07))
            grp.shift(UP * 2.6); self.add(grp); intervals.add(grp)
            if r["cover"]:
                captured += 1
            else:
                missed += 1
            new_tally = self.label(f"captured {captured} · missed {missed}",
                                   color=PASTEL_GREEN if r["cover"] else CORAL, size=30)
            new_tally.move_to([3.9, 3.5, 0])
            self.play_t(grp.animate.shift(DOWN * 2.6),
                        ReplacementTransform(tally, new_tally),
                        run_time=0.82, rate_func=ease_in_quad)
            tally = new_tally
            if not r["cover"]:
                cross = self.label("✗", color=CORAL, size=36).move_to([x, -2.55, 0])
                cross.set_opacity(0); self.add(cross); crosses.add(cross)
                num = self.math(str(r["i"]), color=CORAL, scale=0.65).move_to([x, -3.05, 0])
                num.set_opacity(0); self.add(num); crosses.add(num)
                self.play_t(cross.animate.set_opacity(1), num.animate.set_opacity(1),
                            run_time=0.5, rate_func=ease_out_bounce)
        final_tally = self.label("18 captured · 2 missed", color=GOLD, size=34).move_to([0, -2.6, 0])
        # crosses sit at y=-2.55 for x of 4/16; place summary clear of them
        final_tally.move_to([1.9, 2.85, 0])
        self.slide_in(final_tally, [1.9, 2.85, 0], run_time=1.0)
        self.hop(list(crosses)[::2], run_time=0.6, height=0.16)
        self.rain20 = VGroup(scheme3, mu_h, mu_h_lab, tally, intervals, crosses, final_tally)
        self.end_beat()

        # ---------- B06 two thousand rain + tally ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.rain20, run_time=0.9)
        scheme4 = self.label("2,000 t intervals · same recipe · seed 7606", color=TEXT_MUTED, size=22)
        scheme4.move_to([-3.45, 3.55, 0]); scheme4.set_opacity(0); self.add(scheme4)
        self.play_t(scheme4.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        flags = v["cover_flags_t"]
        # 2000 ticks merged into 2 VMobjects per wave (subpaths), not 2000
        # Dot objects: same genuine seeded flags, renderable frame rate.
        def tick_field(idxs):
            grp = VGroup()
            for flag, col in (("1", PASTEL_GREEN), ("0", CORAL)):
                vm = VMobject(color=col, stroke_width=7)
                for k in idxs:
                    if flags[k] != flag:
                        continue
                    c, row = k % 50, k // 50
                    x, y = -5.6 + c * 0.229, 2.45 - row * 0.105
                    vm.start_new_path(np.array([x, y - 0.04, 0.0]))
                    vm.add_line_to(np.array([x, y + 0.04, 0.0]))
                grp.add(vm)
            return grp
        tally2 = self.label("captured 0 · missed 0", color=TEXT_LIGHT, size=27).move_to([3.8, 3.5, 0])
        tally2.set_opacity(0); self.add(tally2)
        self.play_t(tally2.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(self.camera.frame.animate.scale(0.97), run_time=1.2, rate_func=ease_in_out_sine)
        waves = [tick_field(range(i * 250, (i + 1) * 250)) for i in range(8)]
        for wi, wave in enumerate(waves):
            wave.shift(UP * 3.4); self.add(wave)
            cap_cum = v["cumulative_t_per250"][wi]
            miss_cum = (wi + 1) * 250 - cap_cum
            new_tally = self.label(f"captured {cap_cum} · missed {miss_cum}",
                                   color=TEXT_LIGHT, size=27).move_to([3.8, 3.5, 0])
            self.play_t(wave.animate.shift(DOWN * 3.4),
                        ReplacementTransform(tally2, new_tally),
                        run_time=1.85, rate_func=ease_in_quad)
            tally2 = new_tally
        self.play_t(self.camera.frame.animate.scale(1 / 0.97), run_time=1.2, rate_func=ease_in_out_sine)
        # proportion bar
        bar_bg = Rectangle(width=9.5, height=0.42, fill_color=SURFACE, fill_opacity=1, stroke_width=0)
        bar_bg.move_to([-0.6, -2.62, 0]); bar_bg.set_opacity(0); self.add(bar_bg)
        self.play_t(bar_bg.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        rate = v["coverage"]["t_rate"]
        bar = Rectangle(width=9.5 * rate, height=0.42, fill_color=PASTEL_GREEN,
                        fill_opacity=0.95, stroke_width=0)
        bar.move_to([-0.6 - 9.5 / 2 + 9.5 * rate / 2, -2.62, 0])
        bar.stretch_to_fit_width(0.01, about_edge=LEFT)
        self.add(bar)
        self.play_t(bar.animate.stretch_to_fit_width(9.5 * rate, about_edge=LEFT),
                    run_time=2.2, rate_func=ease_out_cubic)
        mark_x = -0.6 - 9.5 / 2 + 9.5 * 0.95
        mark = DashedLine([mark_x, -3.02, 0], [mark_x, -2.22, 0], color=GOLD, stroke_width=5, dash_length=0.1)
        self.play_t(Create(mark), run_time=0.9, rate_func=smooth)
        mark_lab = self.math("0.95", color=GOLD, scale=0.75).move_to([mark_x, -3.38, 0])
        self.slide_in(mark_lab, [mark_x, -3.38, 0], run_time=0.8)
        result = self.math(r"\frac{1908}{2000}=0.954", color=PASTEL_GREEN, scale=0.85)
        result.move_to([5.45, -2.62, 0]); result.set_opacity(0); self.add(result)
        self.play_t(result.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(result.animate.scale(1.1), run_time=1.2, rate_func=ease_in_out_sine)
        self.play_t(result.animate.scale(1 / 1.1), run_time=1.2, rate_func=ease_in_out_sine)
        self.rain2000 = VGroup(scheme4, tally2, *waves, bar_bg, bar, mark, mark_lab, result)
        self.end_beat()

        # ---------- B07 formalise ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.rain2000, run_time=0.9)
        before = self.label("before sampling · endpoints random", color=CYAN, size=30)
        self.slide_in(before, [0, 2.75, 0], run_time=1.0)
        parts = [self.math(tex, color=col, scale=1.25) for tex, col in
                 ((r"P(", TEXT_LIGHT), (r"L", PASTEL_BLUE), (r"\le", TEXT_LIGHT),
                  (r"\mu", GOLD), (r"\le", TEXT_LIGHT), (r"U", PASTEL_BLUE),
                  (r")=0.95", TEXT_LIGHT))]
        eq_group = VGroup(*parts).arrange(RIGHT, buff=0.16).move_to([0, 1.35, 0])
        for p in parts:
            p.shift(DOWN * 0.5); p.set_opacity(0); self.add(p)
        self.play_t(LaggedStart(*[p.animate.set_opacity(1).shift(UP * 0.5) for p in parts],
                                lag_ratio=0.22), run_time=3.2, rate_func=ease_out_cubic)
        for p in (parts[1], parts[3], parts[5], parts[6]):
            self.play_t(p.animate.scale(1.22), run_time=0.85, rate_func=ease_in_out_sine)
            self.play_t(p.animate.scale(1 / 1.22), run_time=0.85, rate_func=ease_in_out_sine)
        after = self.label("after sampling · plain numbers", color=TEXT_MUTED, size=30)
        self.slide_in(after, [0, -0.15, 0], run_time=1.0)
        fixed = self.hinterval(48.3, 56.5, -1.35, PASTEL_BLUE)
        fixed.shift(DOWN * 1.4); self.add(fixed)
        self.play_t(fixed.animate.shift(UP * 1.4), run_time=1.8, rate_func=ease_out_cubic)
        fixed_lab = self.math(r"(48.3,\ 56.5)", color=PASTEL_BLUE, scale=0.9).move_to([X(52.4), -2.15, 0])
        self.slide_in(fixed_lab, [X(52.4), -2.15, 0], run_time=0.9)
        self.play_t(eq_group.animate.shift(UP * 0.12), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(eq_group.animate.shift(DOWN * 0.12), run_time=1.4, rate_func=ease_in_out_sine)
        self.formal_stage = VGroup(before, eq_group, after, fixed, fixed_lab)
        self.end_beat()

        # ---------- B08 trap: single-interval interpretation ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.formal_stage, run_time=0.8)
        wrong = self.label("“95% probability μ is in here”", color=CORAL, size=40).move_to([0, 1.95, 0])
        wrong.shift(LEFT * 2.2); wrong.set_opacity(0); self.add(wrong)
        self.play_t(wrong.animate.set_opacity(1).shift(RIGHT * 2.2), run_time=1.6, rate_func=ease_out_cubic)
        strike = Line([-3.9, 1.95, 0], [3.9, 1.95, 0], color=CORAL, stroke_width=7)
        self.play_t(Create(strike), run_time=1.6, rate_func=smooth)
        pin2 = self.token("μ", GOLD, radius=0.36).move_to([-5.2, 0.7, 0]); self.add(pin2)
        self.hop([pin2], run_time=0.6, height=0.1)
        fixed_note = self.label("μ never moved", color=GOLD, size=30).move_to([-2.4, 0.25, 0])
        self.slide_in(fixed_note, [-2.4, 0.25, 0], run_time=0.9)
        right = self.label("95% t interval · n=25 · (48.3, 56.5)", color=PASTEL_GREEN, size=38)
        right.move_to([0, -0.75, 0]); right.shift(DOWN * 1.6); right.set_opacity(0); self.add(right)
        self.play_t(right.animate.set_opacity(1).shift(UP * 1.6), run_time=1.8, rate_func=ease_out_cubic)
        track = self.label("percentage = recipe's track record", color=CYAN, size=32)
        self.slide_in(track, [0, -1.85, 0], run_time=1.1)
        self.play_t(right.animate.scale(1.06), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(right.animate.scale(1 / 1.06), run_time=1.5, rate_func=ease_in_out_sine)
        self.hop([pin2], run_time=0.6, height=0.1)
        scatter = VGroup(*[Dot([-3.55 + dx, -2.75, 0], color=PASTEL_PURPLE, radius=0.09)
                           for dx in (-0.7, -0.25, 0.3, 0.75)])
        self.add(scatter)
        self.play_t(LaggedStart(*[d.animate.shift(UP * 0.55) for d in scatter], lag_ratio=0.2),
                    run_time=1.6, rate_func=ease_out_bounce)
        self.play_t(LaggedStart(*[d.animate.shift(DOWN * 0.55) for d in scatter], lag_ratio=0.2),
                    run_time=1.6, rate_func=ease_in_quad)
        scatter_lab = self.label("samples move · μ does not", color=TEXT_MUTED, size=26)
        self.slide_in(scatter_lab, [0.95, -2.75, 0], run_time=1.0)
        self.play_t(self.arc_to(pin2, [4.9, 1.15, 0], angle=-0.2), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(pin2, [-5.2, 0.7, 0], angle=0.2), run_time=1.6, rate_func=ease_in_out_sine)
        self.trap_stage = VGroup(wrong, strike, pin2, fixed_note, right, track, scatter, scatter_lab)
        self.end_beat()

        # ---------- B09 wrong critical value qualifier ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.trap_stage, run_time=0.8)
        scheme5 = self.label("same samples · multiplier swapped", color=TEXT_MUTED, size=26)
        scheme5.move_to([-3.5, 3.55, 0]); scheme5.set_opacity(0); self.add(scheme5)
        self.play_t(scheme5.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        # interval arms: t half-width vs z half-width (schematic, labelled)
        mid_x = -0.95
        t_arm = Line([mid_x - 3.4, 2.15, 0], [mid_x + 3.4, 2.15, 0], color=PASTEL_GREEN, stroke_width=10)
        self.play_t(Create(t_arm), run_time=1.8, rate_func=ease_out_cubic)
        t_lab = self.math(r"t:\ 2.13", color=PASTEL_GREEN, scale=0.9).move_to([3.95, 2.15, 0])
        t_lab.shift(DOWN * 0.35); t_lab.set_opacity(0); self.add(t_lab)
        self.play_t(t_lab.animate.set_opacity(1).shift(UP * 0.35), run_time=0.9, rate_func=ease_out_cubic)
        z_half = 3.4 * v["zcrit"] / v["tcrit16"]
        z_arm = Line([mid_x - z_half, 1.15, 0], [mid_x + z_half, 1.15, 0], color=CORAL, stroke_width=10)
        z_arm.stretch_to_fit_width(6.8); self.add(z_arm)
        self.play_t(z_arm.animate.stretch_to_fit_width(2 * z_half), run_time=2.4, rate_func=ease_in_out_sine)
        z_lab = self.math(r"z:\ 1.96\ \text{(wrong here)}", color=CORAL, scale=0.82).move_to([4.55, 1.15, 0])
        z_lab.shift(DOWN * 0.35); z_lab.set_opacity(0); self.add(z_lab)
        self.play_t(z_lab.animate.set_opacity(1).shift(UP * 0.35), run_time=0.9, rate_func=ease_out_cubic)
        # coverage bars, axis from 0.90 labelled
        base_y, scale_h = -2.35, 26.0
        axis_note = self.label("coverage · axis starts 0.90", color=TEXT_MUTED, size=24).move_to([-3.6, 0.25, 0])
        self.slide_in(axis_note, [-3.6, 0.25, 0], run_time=0.8)
        bars = VGroup(); bar_labs = VGroup()
        for (name, rate, col, x) in (("t", v["coverage"]["t_rate"], PASTEL_GREEN, -1.9),
                                     ("z with s", v["coverage"]["z_with_s_rate"], CORAL, 1.6)):
            h = (rate - 0.90) * scale_h
            bar = Rectangle(width=1.9, height=h, fill_color=col, fill_opacity=0.9, stroke_width=0)
            bar.move_to([x, base_y + h / 2, 0])
            bar.stretch_to_fit_height(0.02, about_edge=DOWN); self.add(bar); bars.add(bar)
            self.play_t(bar.animate.stretch_to_fit_height(h, about_edge=DOWN),
                        run_time=1.9, rate_func=ease_out_cubic)
            val_y = base_y + h - 0.32 if name == "z with s" else base_y + h + 0.38
            val = self.math(f"{rate:.3f}", color=INK_DARK if name == "z with s" else col,
                            scale=0.85).move_to([x, val_y, 0])
            nm = self.label(name, color=col, size=28).move_to([x, base_y - 0.42, 0])
            bar_labs.add(val, nm)
            val.shift(DOWN * 0.3); val.set_opacity(0); self.add(val)
            self.play_t(val.animate.set_opacity(1).shift(UP * 0.3), run_time=0.7, rate_func=ease_out_cubic)
            self.slide_in(nm, [x, base_y - 0.42, 0], run_time=0.7)
        adv_y = base_y + 0.05 * scale_h
        adv = DashedLine([-3.6, adv_y, 0], [3.3, adv_y, 0], color=GOLD, stroke_width=5, dash_length=0.16)
        self.play_t(Create(adv), run_time=1.2, rate_func=smooth)
        adv_lab = self.label("advertised 0.95", color=GOLD, size=26).move_to([4.85, adv_y, 0])
        adv_lab.shift(DOWN * 0.3); adv_lab.set_opacity(0); self.add(adv_lab)
        self.play_t(adv_lab.animate.set_opacity(1).shift(UP * 0.3), run_time=0.8, rate_func=ease_out_cubic)
        tag = self.label("label still says 95%", color=CORAL, size=26).move_to([4.75, -1.7, 0])
        tag.shift(DOWN * 0.3); tag.set_opacity(0); self.add(tag)
        self.play_t(tag.animate.set_opacity(1).shift(UP * 0.3), run_time=0.9, rate_func=ease_out_cubic)
        self.hop([tag], run_time=0.6, height=0.14)
        self.z_stage = VGroup(scheme5, t_arm, t_lab, z_arm, z_lab, axis_note,
                              bars, bar_labs, adv, adv_lab, tag)
        self.end_beat()

        # ---------- B10 takeaway + challenge ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.z_stage, run_time=0.9)
        take = self.label("95% counts captures across repetitions.", color=TEXT_LIGHT, size=42)
        self.slide_in(take, [0, 2.15, 0], run_time=1.3)
        sub = self.label("It never prices this single interval.", color=TEXT_MUTED, size=34)
        self.slide_in(sub, [0, 1.25, 0], run_time=1.2)
        rule = Line([-3.4, 0.72, 0], [3.4, 0.72, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        chal = self.hinterval(46, 54, -0.55, PASTEL_PURPLE)
        self.play_t(Create(chal), run_time=1.8, rate_func=ease_out_cubic)
        mu_dot = Dot([0, -0.55, 0], color=GOLD, radius=0.11)
        mu_dot.set_opacity(0); self.add(mu_dot)
        self.play_t(mu_dot.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        wide = self.hinterval(42, 58, -0.55, PASTEL_PURPLE)
        self.play_t(ReplacementTransform(chal, wide), run_time=2.6, rate_func=ease_in_out_sine)
        q2 = self.token("?", GOLD, radius=0.36).move_to([0, -1.85, 0]); self.add(q2)
        self.play_t(self.arc_to(q2, [-2.6, -1.85, 0], angle=0.45), run_time=2.2, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q2, [2.6, -1.85, 0], angle=0.45), run_time=2.2, rate_func=ease_in_out_sine)
        chal_lab = self.label("double the width — then what?", color=CYAN, size=32)
        self.slide_in(chal_lab, [0, -2.75, 0], run_time=1.1)
        self.play_t(self.arc_to(q2, [0, -1.85, 0], angle=0.45), run_time=1.6, rate_func=ease_in_out_sine)
        self.hop([q2], run_time=0.6, height=0.2)
        self.takeaway = VGroup(take, sub, rule, wide, mu_dot, q2, chal_lab)
        self.end_beat()

        # ---------- B11 credits ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6).move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40).move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32).move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong",
                             color=TEXT_MUTED, size=32).move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
