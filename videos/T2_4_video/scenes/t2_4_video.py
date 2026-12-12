import pathlib, sys, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Rebuild-full v5: one insight — random sampling is fair only inside the
# frame it is given; missing cases have inclusion probability zero, so
# flawless samples centre on the frame value (7.0), not the target (6.8).
# No latex binary on this VM: mathematics is serif Text (DejaVu Serif,
# present on system), never stale MathTex cache.
SERIF = "DejaVu Serif"
INK_DARK = "#1e1e2e"
BASE_Y = -1.9

class T2_4_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.62,"B02":1.48,"B03":1.52,"B04":1.78,"B05":1.72,
                   "B06":1.24,"B07":1.45,"B08":1.22,"B09":1.40,"B10":1.60,
                   "B11":1.32,"B12":1.62}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def math(self, text, color=TEXT_LIGHT, size=34):
        return Text(text, font=SERIF, color=color, slant=ITALIC).scale(size / 44)

    def token(self, text, color, radius=0.38):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1,
                   stroke_color=SLATE, stroke_width=3)
        t = Text(text, font=SERIF, color=INK_DARK).scale(0.66)
        return VGroup(c, t)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        mob.move_to([min(-7.11 + mob.width / 2 + 0.35, target[0]), target[1], 0])
        if mob.get_center()[0] > target[0]:
            mob.move_to([target[0] - 2.0, target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def rise_in(self, mob, target, run_time=0.9):
        mob.move_to([target[0], target[1] - 0.45, 0]); mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(1).move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return mob

    def fade_out(self, *mobs, run_time=0.8):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def clear_stage(self, run_time=0.7):
        if self.mobjects:
            self.fade_out(*list(self.mobjects), run_time=run_time)

    def hop(self, mobs, run_time=0.5, height=0.2):
        mobs = list(mobs)
        if len(mobs) > 6:
            self.play_t(*[m.animate.shift(UP * height) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(*[m.animate.shift(DOWN * height) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_sine)
            return
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def header(self, text, color=CYAN, size=28):
        h = self.label(text, color=color, size=size); h.move_to([0, 3.35, 0])
        h.set_opacity(0); self.add(h)
        self.play_t(h.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        return h

    def swap_header(self, old, text, color=CYAN):
        self.fade_out(old, run_time=0.5)
        return self.header(text, color=color)

    def dot_field(self, y_top=1.6, dy=0.75, dx=0.95, x0=-4.5, radius=0.17):
        """50 dots = 1,000 students (each dot 20). Cols 0-7 in frame (800),
        cols 8-9 excluded (200). Returns (all, in_frame, excluded)."""
        dots, inside, outside = [], [], []
        for col in range(10):
            for row in range(5):
                d = Dot(radius=radius, color=PASTEL_BLUE, fill_opacity=1)
                d.move_to([x0 + dx * col, y_top - dy * row, 0])
                dots.append(d)
                (inside if col < 8 else outside).append(d)
        return dots, inside, outside

    def frame_boundary(self, y_top=1.6, dy=0.75):
        # around cols 0-7 of dot_field defaults
        rect = RoundedRectangle(corner_radius=0.3, width=7.7, height=4 * dy + 1.1,
                                fill_color=SURFACE, fill_opacity=0.35,
                                stroke_color=CYAN, stroke_width=3)
        rect.move_to([-1.2, y_top - 2 * dy, 0])
        return rect

    def grow_bar(self, x, height, color, width=1.6, base=BASE_Y, run_time=1.4):
        rect = Rectangle(width=width, height=max(height, 0.02), fill_color=color,
                         fill_opacity=0.9, stroke_color=color, stroke_width=2)
        rect.move_to([x, base + height / 2, 0])
        start = Rectangle(width=width, height=0.02, fill_color=color,
                          fill_opacity=0.9, stroke_color=color, stroke_width=2)
        start.move_to([x, base + 0.01, 0]); self.add(start)
        self.play_t(Transform(start, rect), run_time=run_time, rate_func=ease_out_cubic)
        return start

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title scene (logo y=-1.15, fades out completely) ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("Fair Inside the List", color=TEXT_LIGHT, size=54)
        title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.4", color=TEXT_MUTED, size=30)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: 5,000 replies, somebody outside ----------
        self.start_beat(beat["B01"])
        head = self.header("the email list")
        tray = RoundedRectangle(corner_radius=0.35, width=8.4, height=3.3,
                                fill_color=SURFACE, fill_opacity=0.45,
                                stroke_color=CYAN, stroke_width=3)
        tray.move_to([-1.3, 0.15, 0]); tray.set_opacity(0); self.add(tray)
        self.play_t(tray.animate.set_opacity(0.45), run_time=0.9, rate_func=smooth)
        rng = random.Random(24)
        rain = []
        for k in range(72):
            d = Dot(radius=0.075, color=PASTEL_BLUE, fill_opacity=0.9)
            d.move_to([-5.1 + rng.random() * 7.6, -1.15 + rng.random() * 2.5, 0])
            rain.append(d)
        waves = [VGroup(*rain[i::6]) for i in range(6)]
        for w in waves:
            w.shift(UP * 4.4); self.add(w)
        counter = self.math("5,000 replies", color=GOLD, size=40)
        counter.move_to([-1.3, 2.45, 0]); counter.set_opacity(0); self.add(counter)
        for w in waves:
            self.play_t(w.animate.shift(DOWN * 4.4), run_time=0.75, rate_func=ease_in_quad)
        self.play_t(counter.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.hop([counter], run_time=0.5, height=0.14)
        outsiders = VGroup()
        for k in range(5):
            d = Dot(radius=0.16, color=CORAL, fill_opacity=1)
            d.move_to([4.6 + 0.55 * (k % 2), 1.15 - 0.62 * k, 0]); outsiders.add(d)
        outsiders.shift(RIGHT * 1.6)
        self.play_t(outsiders.animate.shift(LEFT * 1.6), run_time=1.1, rate_func=ease_out_cubic)
        out_lab = self.label("never on the list", color=CORAL, size=27)
        self.rise_in(out_lab, [4.85, -1.95, 0], run_time=0.9)
        question = self.label("Who is never described?", color=TEXT_LIGHT, size=36)
        self.slide_in(question, [-1.3, -2.45, 0], run_time=1.1)
        self.hook = VGroup(head, tray, counter, outsiders, out_lab, question, *rain)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.play_t(*[m.animate.set_opacity(0.14) for m in self.hook],
                    run_time=0.9, rate_func=smooth)
        card_q = self.label("Bigger sample, or missing people?",
                            color=TEXT_LIGHT, size=38)
        card_p = self.label("Pause and commit.", color=GOLD, size=32)
        card_q.move_to([0, 0.55, 0]); card_p.move_to([0, -0.35, 0])
        card = VGroup(card_q, card_p); card.shift(DOWN * 2.0)
        self.play_t(card.animate.shift(UP * 2.0), run_time=1.5, rate_func=ease_out_cubic)
        q_tok = self.token("?", GOLD, radius=0.36)
        q_tok.move_to([-2.6, -1.75, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [0, -1.75, 0], angle=-0.5),
                    run_time=3.2, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [2.6, -1.75, 0], angle=-0.5),
                    run_time=3.2, rate_func=ease_in_out_sine)
        self.predict = VGroup(card, q_tok)
        self.end_beat()

        # ---------- B03 target population vs frame ----------
        self.start_beat(beat["B03"])
        self.clear_stage(run_time=0.8)
        head = self.header("target population · 1,000 students")
        dots, inside, outside = self.dot_field()
        for d in dots:
            d.shift(DOWN * 1.1); d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(UP * 1.1) for d in dots],
                                lag_ratio=0.03),
                    run_time=3.0, rate_func=ease_out_cubic)
        scale_lab = self.label("each dot = 20 students", color=TEXT_MUTED, size=25)
        self.rise_in(scale_lab, [0, -2.5, 0], run_time=0.8)
        boundary = self.frame_boundary()
        self.play_t(Create(boundary), run_time=1.8, rate_func=smooth)
        self.bring_to_front(*dots)
        self.play_t(*[d.animate.set_fill(CORAL, opacity=1) for d in outside],
                    run_time=0.9, rate_func=smooth)
        head = self.swap_header(head, "sampling frame · the actual list")
        self.fade_out(scale_lab, run_time=0.5)
        in_lab = self.label("in frame · 800", color=CYAN, size=28)
        self.rise_in(in_lab, [-1.2, -2.5, 0], run_time=0.8)
        out_lab = self.label("outside · 200", color=CORAL, size=28)
        self.rise_in(out_lab, [3.95, -2.5, 0], run_time=0.8)
        self.hop(outside, run_time=0.7, height=0.16)
        self.field = (dots, inside, outside, boundary)
        self.field_labs = VGroup(head, in_lab, out_lab)
        self.end_beat()

        # ---------- B04 stipulated sleep groups ----------
        self.start_beat(beat["B04"])
        dots, inside, outside, boundary = self.field
        self.fade_out(boundary, self.field_labs[1], self.field_labs[2], run_time=0.7)
        head = self.swap_header(self.field_labs[0], "stipulated example · mean sleep")
        # dots shrink to a strip across the top (continuity, not clutter)
        strip = []
        for i, d in enumerate(dots):
            strip.append(d.animate.scale(0.5).move_to([-4.9 + 0.2 * i, 2.6, 0]))
        self.play_t(LaggedStart(*strip, lag_ratio=0.02), run_time=2.2,
                    rate_func=ease_in_out_sine)
        base = Line([-5.2, BASE_Y, 0], [4.6, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        bar_f = self.grow_bar(-3.2, 7.0 * 0.52, PASTEL_BLUE)
        val_f = self.math("7.0 h", color=INK_DARK, size=38)
        self.rise_in(val_f, [-3.2, BASE_Y + 7.0 * 0.52 - 0.42, 0], run_time=0.8)
        bar_e = self.grow_bar(-0.4, 6.0 * 0.52, CORAL)
        val_e = self.math("6.0 h", color=INK_DARK, size=38)
        self.rise_in(val_e, [-0.4, BASE_Y + 6.0 * 0.52 - 0.42, 0], run_time=0.8)
        lab_f = self.label("frame · 800", color=CYAN, size=24)
        lab_f.move_to([-3.2, BASE_Y - 0.42, 0])
        lab_e = self.label("excluded · 200", color=CORAL, size=24)
        lab_e.move_to([-0.4, BASE_Y - 0.42, 0])
        for lab in (lab_f, lab_e):
            lab.set_opacity(0); self.add(lab)
        self.play_t(lab_f.animate.set_opacity(1), lab_e.animate.set_opacity(1),
                    run_time=0.7, rate_func=smooth)
        self.bars = VGroup(base, bar_f, bar_e, val_f, val_e, lab_f, lab_e)
        self.head = head
        self.end_beat()

        # ---------- B05 weighted target 6.8, bias +0.2 ----------
        self.start_beat(beat["B05"])
        head = self.swap_header(self.head, "undercoverage bias")
        eq1 = self.math("(800 × 7.0 + 200 × 6.0) / 1,000", color=TEXT_LIGHT, size=32)
        self.rise_in(eq1, [-2.05, -2.75, 0], run_time=1.1)
        eq2 = self.math("= 6.8 h", color=GOLD, size=40)
        self.rise_in(eq2, [3.15, -2.75, 0], run_time=1.0)
        bar_t = self.grow_bar(2.4, 6.8 * 0.52, GOLD, run_time=1.6)
        val_t = self.math("6.8 h", color=INK_DARK, size=38)
        self.rise_in(val_t, [2.4, BASE_Y + 6.8 * 0.52 - 0.42, 0], run_time=0.8)
        lab_t = self.label("target · 1,000", color=GOLD, size=24)
        lab_t.move_to([2.4, BASE_Y - 0.42, 0]); lab_t.set_opacity(0); self.add(lab_t)
        self.play_t(lab_t.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        top_f = BASE_Y + 7.0 * 0.52; top_t = BASE_Y + 6.8 * 0.52
        dashed = DashedLine([-4.1, top_t, 0], [3.3, top_t, 0], color=GOLD,
                            stroke_width=3, dash_length=0.14)
        self.play_t(Create(dashed), run_time=1.2, rate_func=smooth)
        bracket = Line([-4.35, top_t, 0], [-4.35, top_f, 0], color=CORAL, stroke_width=5)
        self.play_t(Create(bracket), run_time=0.7, rate_func=smooth)
        bias_lab = self.math("+0.2 bias", color=CORAL, size=34)
        self.slide_in(bias_lab, [-5.35, (top_t + top_f) / 2, 0], run_time=0.9)
        self.hop([bias_lab], run_time=0.6, height=0.12)
        self.play_t(eq2.animate.scale(1.15), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(eq2.animate.scale(1 / 1.15), run_time=0.9, rate_func=ease_in_out_sine)
        self.hop([val_t], run_time=0.6, height=0.14)
        self.bars.add(bar_t, val_t, lab_t, dashed, bracket, bias_lab, eq1, eq2)
        self.head = head
        self.end_beat()

        # ---------- B06 repeated samples centre on 7.0 ----------
        self.start_beat(beat["B06"])
        self.clear_stage(run_time=0.8)
        head = self.header("repeated random samples · inside the frame")
        dots, inside, outside = self.dot_field(y_top=2.45, dy=0.46, dx=0.72,
                                               x0=-4.7, radius=0.14)
        for d in outside:
            d.set_fill(CORAL, opacity=1)
        boundary = RoundedRectangle(corner_radius=0.25, width=5.85, height=2.5,
                                    fill_color=SURFACE, fill_opacity=0.35,
                                    stroke_color=CYAN, stroke_width=3)
        boundary.move_to([-2.18, 1.53, 0])
        boundary.set_opacity(0); self.add(boundary)
        for d in dots:
            d.set_opacity(0); self.add(d)
        self.play_t(boundary.animate.set_opacity(0.35),
                    *[d.animate.set_opacity(1) for d in dots],
                    run_time=1.4, rate_func=smooth)
        out_lab = self.label("excluded", color=CORAL, size=24)
        self.rise_in(out_lab, [2.8, 2.92, 0], run_time=0.7)
        # number line for estimates
        def X(val):
            return (val - 6.9) * 5.2
        line = Line([X(6.3), -1.55, 0], [X(7.5), -1.55, 0],
                    color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(line), run_time=0.9, rate_func=smooth)
        gold_tick = Line([X(6.8), -1.85, 0], [X(6.8), 0.1, 0], color=GOLD, stroke_width=4)
        blue_tick = Line([X(7.0), -1.85, 0], [X(7.0), 0.1, 0], color=PASTEL_BLUE, stroke_width=4)
        self.play_t(Create(gold_tick), Create(blue_tick), run_time=1.0, rate_func=smooth)
        lab_68 = self.math("target 6.8", color=GOLD, size=30)
        lab_68.move_to([X(6.8) - 0.85, -2.25, 0])
        lab_70 = self.math("frame 7.0", color=PASTEL_BLUE, size=30)
        lab_70.move_to([X(7.0) + 0.85, -2.25, 0])
        for lab in (lab_68, lab_70):
            lab.set_opacity(0); self.add(lab)
        self.play_t(lab_68.animate.set_opacity(1), lab_70.animate.set_opacity(1),
                    run_time=0.8, rate_func=smooth)
        offsets = [-0.26, -0.17, -0.11, -0.06, -0.02, 0.01, 0.05, 0.10, 0.16, 0.25,
                   -0.21, -0.08, 0.0, 0.08, 0.20, -0.14, 0.03, 0.13, -0.04, 0.07]
        markers = []
        rng = random.Random(68)
        for wave in range(4):
            chosen = rng.sample(inside, 8)
            rings = VGroup(*[Circle(radius=0.21, color=GOLD, stroke_width=3)
                             .move_to(d.get_center()) for d in chosen])
            self.add(rings)
            self.play_t(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.1), run_time=0.55, rate_func=smooth)
            batch = []
            for k in range(5):
                off = offsets[wave * 5 + k]
                m = Dot(radius=0.13, color=PASTEL_GREEN, fill_opacity=0.95)
                stack = sum(1 for o in offsets[:wave * 5 + k] if abs(o - off) < 0.045)
                m.move_to([X(7.0 + off), -1.32 + 0.24 * stack, 0])
                batch.append(m); markers.append((m, off))
            for m in batch:
                m.shift(UP * 2.6); self.add(m)
            self.play_t(LaggedStart(*[m.animate.shift(DOWN * 2.6) for m in batch],
                                    lag_ratio=0.18),
                        run_time=1.15, rate_func=ease_in_quad)
            self.play_t(rings.animate.set_stroke(opacity=0), run_time=0.45, rate_func=smooth)
            self.remove(rings)
        self.hop(outside, run_time=0.7, height=0.14)
        self.estimates = (dots, inside, outside, boundary, markers,
                          VGroup(head, out_lab, line, gold_tick, blue_tick, lab_68, lab_70))
        self.end_beat()

        # ---------- B07 bigger sample, same centre ----------
        self.start_beat(beat["B07"])
        dots, inside, outside, boundary, markers, stage = self.estimates
        head = stage[0]
        head = self.swap_header(head, "bigger sample · same centre")
        stage.remove(stage[0]); stage.add(head)
        rng = random.Random(70)
        for count, lab_text in ((16, "sample ×2"), (28, "sample ×4")):
            chosen = rng.sample(inside, count)
            rings = VGroup(*[Circle(radius=0.21, color=GOLD, stroke_width=3)
                             .move_to(d.get_center()) for d in chosen])
            self.add(rings)
            self.play_t(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.05), run_time=0.7, rate_func=smooth)
            size_lab = self.math(lab_text, color=GOLD, size=34)
            self.rise_in(size_lab, [3.6, 1.9, 0], run_time=0.8)
            # markers huddle tighter around 7.0, centre unmoved
            moves = []
            for m, off in markers:
                new_off = off * (0.55 if count == 16 else 0.3)
                moves.append(m.animate.move_to(
                    [(7.0 + new_off - 6.9) * 5.2, m.get_center()[1], 0]))
            self.play_t(LaggedStart(*moves, lag_ratio=0.04), run_time=1.8,
                        rate_func=ease_in_out_sine)
            self.play_t(rings.animate.set_stroke(opacity=0), run_time=0.5, rate_func=smooth)
            self.remove(rings)
            if count == 16:
                self.fade_out(size_lab, run_time=0.5)
            else:
                self.size_lab = size_lab
        gap = Line([(6.8 - 6.9) * 5.2, 0.02, 0], [(7.0 - 6.9) * 5.2, 0.02, 0],
                   color=CORAL, stroke_width=6)
        self.play_t(Create(gap), run_time=0.8, rate_func=smooth)
        gap_lab = self.math("gap stays", color=CORAL, size=30)
        self.rise_in(gap_lab, [-1.65, -0.35, 0], run_time=0.8)
        self.hop(outside, run_time=0.7, height=0.14)
        self.end_beat()

        # ---------- B08 fairness: n/N inside, zero outside ----------
        self.start_beat(beat["B08"])
        self.clear_stage(run_time=0.8)
        head = self.header("fair inside · zero outside")
        boundary = RoundedRectangle(corner_radius=0.3, width=6.2, height=3.5,
                                    fill_color=SURFACE, fill_opacity=0.35,
                                    stroke_color=CYAN, stroke_width=3)
        boundary.move_to([-1.7, 0.25, 0]); boundary.set_opacity(0); self.add(boundary)
        self.play_t(boundary.animate.set_opacity(0.35), run_time=1.0, rate_func=smooth)
        frame_lab = self.label("sampling frame", color=CYAN, size=27)
        self.rise_in(frame_lab, [-1.7, 2.35, 0], run_time=0.8)
        toks = []
        for i, letter in enumerate("ABCDEF"):
            tok = self.token(letter, PASTEL_BLUE, radius=0.42)
            tok.move_to([-3.9 + 2.2 * (i % 3), 1.15 - 1.75 * (i // 3), 0])
            tok.shift(DOWN * 1.4); tok.set_opacity(0); self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 1.4) for t in toks],
                                lag_ratio=0.15),
                    run_time=2.0, rate_func=ease_out_cubic)
        rings = VGroup(*[Circle(radius=0.58, color=PASTEL_GREEN, stroke_width=3)
                         .move_to(t.get_center()) for t in toks])
        self.play_t(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.16),
                    run_time=1.9, rate_func=smooth)
        chance = self.math("each listed:  n / N", color=PASTEL_GREEN, size=38)
        self.rise_in(chance, [-1.7, -2.35, 0], run_time=1.0)
        outsider = self.token("?", CORAL, radius=0.42)
        outsider.move_to([3.9, 0.55, 0]); outsider.shift(RIGHT * 1.8); self.add(outsider)
        self.play_t(outsider.animate.shift(LEFT * 1.8), run_time=1.1, rate_func=ease_out_cubic)
        zero = self.math("P(included) = 0", color=CORAL, size=38)
        self.rise_in(zero, [3.9, -0.75, 0], run_time=0.9)
        self.hop([outsider], run_time=0.6, height=0.18)
        self.hop(toks, run_time=0.7, height=0.14)
        self.end_beat()

        # ---------- B09 trap: duplicated name ----------
        self.start_beat(beat["B09"])
        self.clear_stage(run_time=0.8)
        head = self.header("trap · one name listed twice")
        toks = []
        for i, letter in enumerate(["A", "A", "B", "C", "D", "E", "F"]):
            col = GOLD if letter == "A" else PASTEL_BLUE
            tok = self.token(letter, col, radius=0.4)
            tok.move_to([-4.5 + 1.5 * i, 2.35, 0])
            tok.shift(UP * 1.5); self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.shift(DOWN * 1.5) for t in toks],
                                lag_ratio=0.14),
                    run_time=2.2, rate_func=ease_out_bounce)
        draw_lab = self.label("draw 2 from 7 entries", color=TEXT_MUTED, size=27)
        self.rise_in(draw_lab, [0, 1.72, 0], run_time=0.8)
        self.hop(toks[:2], run_time=0.7, height=0.2)
        base = Line([-4.6, BASE_Y, 0], [4.6, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        bar_fair = self.grow_bar(-1.9, 33.3 * 0.055, PASTEL_GREEN)
        val_fair = self.math("33.3%", color=PASTEL_GREEN, size=38)
        self.rise_in(val_fair, [-1.9, BASE_Y + 33.3 * 0.055 + 0.38, 0], run_time=0.8)
        bar_dup = self.grow_bar(1.9, 52.4 * 0.055, CORAL)
        val_dup = self.math("52.4%", color=CORAL, size=38)
        self.rise_in(val_dup, [1.9, BASE_Y + 52.4 * 0.055 + 0.38, 0], run_time=0.8)
        lab_fair = self.label("fair chance", color=PASTEL_GREEN, size=27)
        lab_fair.move_to([-1.9, BASE_Y - 0.42, 0])
        lab_dup = self.label("duplicated A", color=CORAL, size=27)
        lab_dup.move_to([1.9, BASE_Y - 0.42, 0])
        for lab in (lab_fair, lab_dup):
            lab.set_opacity(0); self.add(lab)
        self.play_t(lab_fair.animate.set_opacity(1), lab_dup.animate.set_opacity(1),
                    run_time=0.7, rate_func=smooth)
        self.play_t(val_dup.animate.scale(1.18), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(val_dup.animate.scale(1 / 1.18), run_time=0.9, rate_func=ease_in_out_sine)
        self.hop(toks[:2], run_time=0.7, height=0.2)
        self.end_beat()

        # ---------- B10 repair the frame ----------
        self.start_beat(beat["B10"])
        self.clear_stage(run_time=0.8)
        head = self.header("repair the frame")
        dots, inside, outside = self.dot_field()
        for d in outside:
            d.set_fill(CORAL, opacity=1)
        boundary = self.frame_boundary()
        boundary.set_opacity(0); self.add(boundary)
        for d in dots:
            d.set_opacity(0); self.add(d)
        self.play_t(boundary.animate.set_opacity(0.35),
                    *[d.animate.set_opacity(1) for d in dots],
                    run_time=1.5, rate_func=smooth)
        self.bring_to_front(*dots)
        # boundary expands to include the missing 200
        wide = RoundedRectangle(corner_radius=0.3, width=9.65, height=4.1,
                                fill_color=SURFACE, fill_opacity=0.35,
                                stroke_color=PASTEL_GREEN, stroke_width=3)
        wide.move_to([-0.22, 0.1, 0])
        self.play_t(Transform(boundary, wide), run_time=2.2, rate_func=ease_in_out_sine)
        self.bring_to_front(*dots)
        self.play_t(*[d.animate.set_fill(PASTEL_BLUE, opacity=1) for d in outside],
                    run_time=1.0, rate_func=smooth)
        # centre marker slides 7.0 -> 6.8
        line = Line([-1.6, -2.45, 0], [1.6, -2.45, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(line), run_time=0.8, rate_func=smooth)
        marker = Dot(radius=0.14, color=GOLD, fill_opacity=1)
        marker.move_to([0.9, -2.45, 0]); self.add(marker)
        centre_lab = self.math("centre 7.0", color=PASTEL_BLUE, size=32)
        centre_lab.move_to([0.9, -2.95, 0]); centre_lab.set_opacity(0); self.add(centre_lab)
        self.play_t(centre_lab.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(marker.animate.move_to([-0.9, -2.45, 0]),
                    centre_lab.animate.move_to([-0.9, -2.95, 0]),
                    run_time=1.8, rate_func=ease_in_out_sine)
        new_lab = self.math("centre 6.8", color=GOLD, size=32)
        new_lab.move_to([-0.9, -2.95, 0])
        self.fade_out(centre_lab, run_time=0.45)
        self.rise_in(new_lab, [-0.9, -2.95, 0], run_time=0.7)
        self.repair = (dots, inside, outside, boundary, head,
                       VGroup(line, marker, new_lab))
        self.end_beat()

        # ---------- B11 harder variant, unsolved ----------
        self.start_beat(beat["B11"])
        dots, inside, outside, boundary, head, centre_grp = self.repair
        self.fade_out(centre_grp, run_time=0.6)
        head = self.swap_header(head, "harder variant · predict first")
        # register boundary back to 80% coverage; unlisted coral again
        narrow = self.frame_boundary()
        self.play_t(Transform(boundary, narrow), run_time=1.8, rate_func=ease_in_out_sine)
        self.bring_to_front(*dots)
        self.play_t(*[d.animate.set_fill(CORAL, opacity=1) for d in outside],
                    run_time=0.9, rate_func=smooth)
        reg_lab = self.label("register covers 80%", color=CYAN, size=28)
        self.rise_in(reg_lab, [-1.2, -2.55, 0], run_time=0.8)
        rng = random.Random(80)
        for count, lab_text in ((8, "sample"), (16, "sample doubled")):
            chosen = rng.sample(inside, count)
            rings = VGroup(*[Circle(radius=0.26, color=GOLD, stroke_width=3)
                             .move_to(d.get_center()) for d in chosen])
            self.add(rings)
            self.play_t(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.08), run_time=0.8, rate_func=smooth)
            s_lab = self.math(lab_text, color=GOLD, size=32)
            self.rise_in(s_lab, [3.95, 2.45, 0], run_time=0.8)
            self.hop([s_lab], run_time=0.5, height=0.12)
            if count == 8:
                self.play_t(rings.animate.set_stroke(opacity=0), run_time=0.5, rate_func=smooth)
                self.remove(rings); self.fade_out(s_lab, run_time=0.5)
            else:
                self.variant_rings = rings
        q_tok = self.token("?", GOLD, radius=0.4)
        q_tok.move_to([3.95, 0.1, 0]); q_tok.shift(UP * 2.2); self.add(q_tok)
        self.play_t(q_tok.animate.shift(DOWN * 2.2), run_time=1.4, rate_func=ease_out_bounce)
        q_lab = self.label("Unlisted: what changes?", color=TEXT_LIGHT, size=29)
        self.rise_in(q_lab, [3.95, -2.55, 0], run_time=1.0)
        self.hop([q_tok], run_time=0.6, height=0.18)
        self.end_beat()

        # ---------- B12 takeaway, no link ----------
        self.start_beat(beat["B12"])
        self.clear_stage(run_time=0.8)
        take = self.label("Fair only inside the list.", color=TEXT_LIGHT, size=46)
        self.slide_in(take, [0, 0.75, 0], run_time=1.3)
        sub = self.label("Audit the list first: missing means probability zero.",
                         color=TEXT_MUTED, size=32)
        self.slide_in(sub, [0, -0.35, 0], run_time=1.2)
        rule = Line([-3.3, 0.22, 0], [3.3, 0.22, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        self.play_t(take.animate.shift(UP * 0.12), sub.animate.shift(UP * 0.12),
                    rule.animate.shift(UP * 0.12), run_time=1.7, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN * 0.12), sub.animate.shift(DOWN * 0.12),
                    rule.animate.shift(DOWN * 0.12), run_time=1.7, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(take, sub, rule)
        self.end_beat()

        # ---------- B13 credits (logo y=+1.35) ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit1.move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32)
        credit2.move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong",
                             color=TEXT_MUTED, size=32)
        credit3.move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
