import pathlib, sys, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Rebuild v5: ONE insight — measurement bias displaces the centre; repetition
# tightens scatter around the wrong value, RMSE flattens at the bias floor.
SERIF = "DejaVu Serif"
INK_DARK = "#1e1e2e"

class T2_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.475,"B02":1.828,"B03":1.570,"B04":1.450,"B05":1.771,"B06":1.969,
                   "B07":1.579,"B08":1.519,"B09":1.457,"B10":1.265,"B11":1.652,"B12":1.556,"B13":1.813}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def fade_out(self, *mobs, run_time=0.6):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs], run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def clear_stage(self, run_time=0.6):
        if self.mobjects:
            self.fade_out(*list(self.mobjects), run_time=run_time)

    def slide_in(self, mob, target, run_time=0.8):
        mob.move_to([-7.11 + mob.width / 2 + 0.35, target[1], 0])
        if mob.get_center()[0] > target[0]:
            mob.move_to([target[0] - 2.0, target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def header(self, text, color=CYAN, size=32, y=3.25):
        return self.slide_in(self.label(text, color=color, size=size), [0, y, 0], run_time=0.8)

    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def token(self, text, color, radius=0.36):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
        t = Text(str(text), font=SERIF, color=INK_DARK).scale(0.62)
        if t.width > radius * 1.7:
            t.scale(radius * 1.7 / t.width)
        return VGroup(c, t)

    def hop(self, mobs, run_time=0.6, height=0.18):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def arc(self, mob, target, run_time=1.4, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        self.play_t(MoveAlongPath(mob, path), run_time=run_time, rate_func=ease_in_out_sine)

    def wrench(self, pos, color=GOLD, scale=1.0):
        ring = Circle(radius=0.30, stroke_color=color, stroke_width=9, fill_opacity=0)
        notch = Rectangle(width=0.34, height=0.30, fill_color=SLATE, fill_opacity=1, stroke_width=0)
        notch.move_to([0.22, 0.22, 0])
        handle = RoundedRectangle(corner_radius=0.09, width=0.20, height=0.85,
                                  fill_color=color, fill_opacity=1, stroke_width=0)
        handle.move_to([-0.28, -0.55, 0]); handle.rotate(0.6)
        g = VGroup(handle, ring, notch); g.scale(scale); g.move_to(pos)
        return g

    def sensor_gate(self, pos, color=CYAN):
        box = RoundedRectangle(corner_radius=0.18, width=1.7, height=2.2,
                               fill_color=SURFACE, fill_opacity=1, stroke_color=color, stroke_width=4)
        eye = Circle(radius=0.34, stroke_color=color, stroke_width=5, fill_opacity=0)
        pupil = Dot(radius=0.13, color=color)
        lab = self.label("sensor", color=color, size=26)
        g = VGroup(box, eye, pupil, lab)
        eye.move_to([0, 0.45, 0]); pupil.move_to([0, 0.45, 0]); lab.move_to([0, -0.65, 0])
        g.move_to(pos)
        return g

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        rng = random.Random(25)

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Precisely Wrong", color=TEXT_LIGHT, size=56); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.5 · Bias", color=TEXT_MUTED, size=30); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: true 20, sensor says 29 ----------
        self.start_beat(beat["B01"])
        self.header("synthetic sensor · µg/m³", color=GOLD, size=30)
        gate = self.sensor_gate([-3.6, 0.35, 0]); gate.shift(DOWN * 2.2)
        self.play_t(gate.animate.shift(UP * 2.2), run_time=1.1, rate_func=ease_out_bounce)
        true_tok = self.token("20", PASTEL_GREEN, radius=0.46); true_tok.move_to([-5.9, 0.35, 0])
        self.add(true_tok); self.arc(true_tok, [-4.85, 0.35, 0], run_time=1.2)
        true_lab = self.label("true level", color=PASTEL_GREEN, size=27)
        self.slide_in(true_lab, [-5.35, -0.75, 0], run_time=0.7)
        rec_tok = self.token("29", CORAL, radius=0.46); rec_tok.move_to([-2.35, 0.35, 0])
        self.add(rec_tok); self.arc(rec_tok, [-0.6, 0.35, 0], run_time=1.3, angle=-0.4)
        rec_lab = self.label("sensor reports", color=CORAL, size=27)
        self.slide_in(rec_lab, [-0.6, -0.75, 0], run_time=0.7)
        # stream of further readings piling at 29
        pile = VGroup()
        for i in range(14):
            d = Dot(radius=0.13, color=CORAL)
            d.move_to([2.6 + (i % 5) * 0.42, 1.15 - (i // 5) * 0.42, 0]); pile.add(d)
        starts = []
        for d in pile:
            t = d.get_center().copy(); d.move_to([-2.35, 0.35, 0]); starts.append((d, t))
        self.add(pile)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.07),
                    run_time=3.0, rate_func=ease_in_out_sine)
        many = self.label("10,000 readings…", color=TEXT_LIGHT, size=30)
        self.slide_in(many, [3.45, -0.75, 0], run_time=0.8)
        q = self.token("?", GOLD, radius=0.4); q.move_to([3.45, -1.85, 0]); self.add(q)
        self.hop([q, rec_tok], run_time=0.7, height=0.22)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.clear_stage()
        card_q = self.label("Repair the instrument, or repeat its shift?", color=TEXT_LIGHT, size=38)
        card_p = self.label("Pause. Commit first.", color=GOLD, size=32)
        card_q.move_to([0, 1.35, 0]); card_p.move_to([0, 0.5, 0])
        card = VGroup(card_q, card_p); card.shift(DOWN * 2.0)
        self.play_t(card.animate.shift(UP * 2.0), run_time=1.3, rate_func=ease_out_cubic)
        wr = self.wrench([-2.8, -1.15, 0], scale=1.15); wr.shift(DOWN * 1.7)
        stack = VGroup(*[self.token("29", CORAL, radius=0.34).move_to([2.8 + dx, -1.35 + dy, 0])
                         for dx, dy in ((-0.4, 0), (0.4, 0), (0, 0.62))])
        stack.shift(DOWN * 1.7)
        self.play_t(wr.animate.shift(UP * 1.7), stack.animate.shift(UP * 1.7),
                    run_time=1.5, rate_func=ease_out_bounce)
        lab1 = self.label("recalibrate", color=GOLD, size=27); self.slide_in(lab1, [-2.8, -2.35, 0], run_time=0.7)
        lab2 = self.label("just add readings", color=CORAL, size=27); self.slide_in(lab2, [2.8, -2.35, 0], run_time=0.7)
        q = self.token("?", GOLD, radius=0.34); q.move_to([-2.8, -0.15, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([2.8, -0.15, 0]), angle=-0.3)
        self.play_t(MoveAlongPath(q, path), run_time=3.0, rate_func=ease_in_out_sine)
        self.hop([wr], run_time=0.6, height=0.16)
        self.end_beat()

        # ---------- B03 calibration shift ----------
        self.start_beat(beat["B03"])
        self.clear_stage()
        self.header("synthetic rule · recorded = 1.2 × true + 5", color=GOLD, size=31)
        # axes: x true 0..40 -> -5.2..4.6 ; y value 0..50 -> -2.2..2.3
        def PX(x): return -5.2 + x / 40 * 9.8
        def PY(y): return -2.2 + y / 50 * 4.5
        xax = Line([PX(0), PY(0), 0], [PX(40), PY(0), 0], color=TEXT_MUTED, stroke_width=4)
        yax = Line([PX(0), PY(0), 0], [PX(0), PY(50), 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(xax), Create(yax), run_time=0.9, rate_func=smooth)
        perfect = DashedLine([PX(0), PY(0), 0], [PX(40), PY(40), 0], color=PASTEL_GREEN,
                             stroke_width=5, dash_length=0.16)
        self.play_t(Create(perfect), run_time=1.2, rate_func=smooth)
        plab = self.label("perfect", color=PASTEL_GREEN, size=26)
        self.slide_in(plab, [PX(35.5), PY(29), 0], run_time=0.7)
        sensor_line = Line([PX(0), PY(5), 0], [PX(37.5), PY(50), 0], color=CORAL, stroke_width=6)
        self.play_t(Create(sensor_line), run_time=1.4, rate_func=smooth)
        slab = self.label("this sensor", color=CORAL, size=26)
        self.slide_in(slab, [PX(24), PY(43), 0], run_time=0.7)
        for tv, rv in zip(v["sensor"]["true"], v["sensor"]["recorded"]):
            tok = self.token(str(tv), PASTEL_GREEN, radius=0.36)
            tok.move_to([PX(tv), PY(tv), 0]); tok.set_opacity(0); self.add(tok)
            self.play_t(tok.animate.set_opacity(1), run_time=0.45, rate_func=smooth)
            seg = Line([PX(tv), PY(tv), 0], [PX(tv), PY(rv), 0], color=GOLD, stroke_width=5)
            self.add(seg)
            self.play_t(Create(seg), tok.animate.move_to([PX(tv), PY(rv), 0]),
                        run_time=1.15, rate_func=ease_in_out_sine)
            new = self.token(str(int(rv)), CORAL, radius=0.36); new.move_to([PX(tv), PY(rv), 0])
            self.play_t(ReplacementTransform(tok, new), run_time=0.45, rate_func=smooth)
        xlab = self.label("true concentration", color=TEXT_MUTED, size=26)
        self.slide_in(xlab, [0.6, -2.62, 0], run_time=0.7)
        self.end_beat()

        # ---------- B04 mean inherits +9 ----------
        self.start_beat(beat["B04"])
        self.clear_stage()
        self.header("the mean inherits the shift", size=33)
        axis = Line([-5.8, -0.9, 0], [5.8, -0.9, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(axis), run_time=0.8, rate_func=smooth)
        def AX(x): return -5.2 + (x - 5) / 40 * 10.4
        for val in (10, 20, 30, 40):
            tick = self.label(str(val), color=TEXT_MUTED, size=24)
            tick.move_to([AX(val), -1.45, 0]); tick.set_opacity(0); self.add(tick)
            self.play_t(tick.animate.set_opacity(1), run_time=0.3, rate_func=smooth)
        toks = []
        for rv in v["sensor"]["recorded"]:
            tok = self.token(str(int(rv)), CORAL, radius=0.42)
            tok.move_to([AX(rv), 1.55, 0]); tok.shift(UP * 1.6); self.add(tok)
            self.play_t(tok.animate.shift(DOWN * 1.6), run_time=0.8, rate_func=ease_out_bounce)
            toks.append(tok)
        mean_tok = self.token("29", GOLD, radius=0.5); mean_tok.move_to([AX(29), 0.35, 0])
        for tok in toks:
            self.arc(tok, [AX(29), 0.35, 0], run_time=1.0, angle=0.35)
        self.play_t(ReplacementTransform(VGroup(*toks), mean_tok), run_time=0.6, rate_func=smooth)
        mlab = self.label("recorded mean", color=GOLD, size=27)
        self.slide_in(mlab, [AX(29), 1.35, 0], run_time=0.7)
        true_mark = Line([AX(20), -1.15, 0], [AX(20), 0.1, 0], color=PASTEL_GREEN, stroke_width=6)
        self.play_t(Create(true_mark), run_time=0.8, rate_func=smooth)
        tlab = self.label("true mean 20", color=PASTEL_GREEN, size=27)
        self.slide_in(tlab, [AX(20), 0.55, 0], run_time=0.7)
        bracket = Line([AX(20), -0.45, 0], [AX(29), -0.45, 0], color=CORAL, stroke_width=7)
        self.play_t(Create(bracket), run_time=1.0, rate_func=ease_out_cubic)
        blab = self.label("bias +9", color=CORAL, size=30)
        self.slide_in(blab, [(AX(20) + AX(29)) / 2, -2.05, 0], run_time=0.7)
        self.hop([mean_tok], run_time=0.6, height=0.16)
        self.end_beat()

        # ---------- B05 schematic target, contracting cluster ----------
        self.start_beat(beat["B05"])
        self.clear_stage()
        self.header("schematic · not to scale", color=GOLD, size=30)
        centre = np.array([-1.6, 0.1, 0]); shifted = np.array([1.15, 1.05, 0])
        rings = VGroup(*[Circle(radius=r, stroke_color=TEXT_MUTED, stroke_width=3,
                                 fill_opacity=0).move_to(centre)
                         for r in (0.75, 1.45, 2.15)])
        for ring in rings: ring.set_stroke(opacity=0)
        self.add(rings)
        self.play_t(*[ring.animate.set_stroke(opacity=0.8) for ring in rings],
                    run_time=0.9, rate_func=smooth)
        theta = self.token("θ", PASTEL_GREEN, radius=0.4); theta.move_to(centre); self.add(theta)
        self.hop([theta], run_time=0.6, height=0.14)
        tlab = self.label("target θ", color=PASTEL_GREEN, size=27)
        self.slide_in(tlab, [-1.6, -2.5, 0], run_time=0.7)
        dots = VGroup()
        finals = []
        for i in range(26):
            ang = rng.uniform(0, 2 * math.pi); rad = rng.uniform(0.15, 1.05)
            finals.append(shifted + np.array([rad * math.cos(ang), rad * math.sin(ang) * 0.8, 0]))
            d = Dot(radius=0.12, color=CORAL); d.move_to([rng.uniform(-4, 5), 3.8, 0]); dots.add(d)
        self.add(dots)
        self.play_t(LaggedStart(*[d.animate.move_to(f) for d, f in zip(dots, finals)], lag_ratio=0.05),
                    run_time=3.2, rate_func=ease_in_out_sine)
        scat = self.label("scatter = spread", color=TEXT_LIGHT, size=28)
        self.slide_in(scat, [3.9, 2.35, 0], run_time=0.7)
        # contract around displaced centre
        self.play_t(*[d.animate.move_to(shifted + (f - shifted) * 0.55) for d, f in zip(dots, finals)],
                    run_time=2.2, rate_func=ease_in_out_sine)
        bias_lab = self.label("bias = displaced centre", color=CORAL, size=28)
        self.slide_in(bias_lab, [3.35, -0.55, 0], run_time=0.7)
        gap = DashedLine(centre, shifted, color=GOLD, stroke_width=5, dash_length=0.13)
        self.play_t(Create(gap), run_time=1.0, rate_func=smooth)
        self.hop([bias_lab], run_time=0.6, height=0.13)
        self.end_beat()

        # ---------- B06 formalise bias ----------
        self.start_beat(beat["B06"])
        self.clear_stage()
        self.header("bias, formally", size=34)
        terms = [("Bias(θ̂)", CORAL), ("=", TEXT_LIGHT), ("E(θ̂)", CYAN), ("−", TEXT_LIGHT), ("θ", PASTEL_GREEN)]
        mobs = []
        xs = [-3.55, -1.95, -0.55, 0.95, 1.95]
        for (txt, col), x in zip(terms, xs):
            m = self.label(txt, color=col, size=52); m.move_to([x, 1.45, 0]); m.shift(DOWN * 1.7)
            self.add(m); mobs.append(m)
            self.play_t(m.animate.shift(UP * 1.7), run_time=0.85, rate_func=ease_out_bounce)
        notes = [("process centre\nabove target", CORAL, -3.55),
                 ("average over\nrepetitions", CYAN, -0.55),
                 ("fixed\ntarget", PASTEL_GREEN, 1.95)]
        for txt, col, x in notes:
            n = self.label(txt, color=col, size=27); n.move_to([x, 0.15, 0]); n.set_opacity(0); self.add(n)
            self.play_t(n.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        # centre marker above theta line
        line = Line([-4.6, -1.55, 0], [4.6, -1.55, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(line), run_time=0.8, rate_func=smooth)
        th = self.token("θ", PASTEL_GREEN, radius=0.36); th.move_to([-1.2, -1.55, 0]); self.add(th)
        cen = self.token("E(θ̂)", CYAN, radius=0.46); cen.move_to([1.7, -1.55, 0]); self.add(cen)
        self.arc(cen, [1.7, -0.95, 0], run_time=0.9, angle=0.3)
        pos = self.label("positive bias", color=CORAL, size=28)
        self.slide_in(pos, [3.6, -2.25, 0], run_time=0.7)
        self.hop([mobs[0]], run_time=0.6, height=0.14)
        self.end_beat()

        # ---------- B07 stream through gate, repair ----------
        self.start_beat(beat["B07"])
        self.clear_stage()
        self.header("synthetic · true level stays 20", color=GOLD, size=31)
        gate = self.sensor_gate([-0.4, 0.55, 0]); gate.shift(DOWN * 2.0)
        self.play_t(gate.animate.shift(UP * 2.0), run_time=1.0, rate_func=ease_out_bounce)
        stream = VGroup()
        for i in range(16):
            d = Dot(radius=0.13, color=PASTEL_GREEN)
            d.move_to([-5.6, 1.35 - (i % 4) * 0.5, 0]); stream.add(d)
        self.add(stream)
        self.play_t(LaggedStart(*[d.animate.move_to([-1.55, d.get_center()[1], 0]) for d in stream],
                                lag_ratio=0.06), run_time=2.2, rate_func=ease_in_out_sine)
        outs = []
        for i, d in enumerate(stream):
            t = np.array([2.3 + (i % 4) * 0.45, 1.5 - (i // 4) * 0.45, 0])
            outs.append(t)
        self.play_t(LaggedStart(*[d.animate.set_color(CORAL).move_to(t) for d, t in zip(stream, outs)],
                                lag_ratio=0.06), run_time=2.4, rate_func=ease_in_out_sine)
        avg = self.token("29", GOLD, radius=0.48); avg.move_to([3.0, -1.15, 0]); avg.shift(DOWN * 1.5)
        self.add(avg); self.play_t(avg.animate.shift(UP * 1.5), run_time=1.0, rate_func=ease_out_bounce)
        alab = self.label("average settles here", color=GOLD, size=27)
        self.slide_in(alab, [3.0, -2.1, 0], run_time=0.7)
        in_lab = self.label("true 20 in", color=PASTEL_GREEN, size=27)
        self.slide_in(in_lab, [-4.4, -1.15, 0], run_time=0.7)
        wr = self.wrench([-3.3, -2.0, 0], scale=0.95); wr.shift(DOWN * 1.4)
        self.play_t(wr.animate.shift(UP * 1.4), run_time=1.0, rate_func=ease_out_bounce)
        self.play_t(wr.animate.rotate(0.55), run_time=0.8, rate_func=ease_in_out_sine)
        self.play_t(wr.animate.rotate(-0.55), run_time=0.8, rate_func=ease_in_out_sine)
        rlab = self.label("recalibrate", color=GOLD, size=27)
        self.slide_in(rlab, [-1.55, -2.1, 0], run_time=0.7)
        self.end_beat()

        # ---------- B08 MSE two budgets ----------
        self.start_beat(beat["B08"])
        self.clear_stage()
        self.header("two error budgets", size=34)
        eq = [("E[(θ̂−θ)²]", TEXT_LIGHT, -3.3), ("=", TEXT_LIGHT, -1.35),
              ("Var(θ̂)", CYAN, 0.15), ("+", TEXT_LIGHT, 1.65), ("Bias(θ̂)²", CORAL, 3.15)]
        for txt, col, x in eq:
            m = self.label(txt, color=col, size=44); m.move_to([x, 2.15, 0]); m.shift(DOWN * 1.5)
            self.add(m); self.play_t(m.animate.shift(UP * 1.5), run_time=0.75, rate_func=ease_out_bounce)
        # stacked bar: variance shrinks, bias^2 fixed
        y = 0.55
        var_bar = Rectangle(width=4.6, height=0.72, fill_color=CYAN, fill_opacity=0.92, stroke_color=CYAN)
        var_bar.move_to([-4.9 + 2.3, y, 0]); var_bar.set_opacity(0); self.add(var_bar)
        self.play_t(var_bar.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        bias_bar = Rectangle(width=2.3, height=0.72, fill_color=CORAL, fill_opacity=0.92, stroke_color=CORAL)
        bias_bar.move_to([-0.3 + 1.15, y, 0]); bias_bar.set_opacity(0); self.add(bias_bar)
        self.play_t(bias_bar.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        vlab = self.label("variance", color=CYAN, size=28); self.slide_in(vlab, [-2.6, 1.35, 0], run_time=0.7)
        blab = self.label("bias²", color=CORAL, size=28); self.slide_in(blab, [0.85, 1.35, 0], run_time=0.7)
        nlab = self.label("n grows →", color=TEXT_LIGHT, size=30)
        self.slide_in(nlab, [-3.4, -0.65, 0], run_time=0.7)
        self.play_t(var_bar.animate.stretch_to_fit_width(0.85).shift(LEFT * (4.6 - 0.85) / 2),
                    bias_bar.animate.shift(LEFT * 3.75), blab.animate.shift(LEFT * 3.75),
                    vlab.animate.set_opacity(0),
                    run_time=2.6, rate_func=ease_in_out_sine)
        note = self.label("bias² untouched", color=CORAL, size=30)
        self.slide_in(note, [1.9, -0.65, 0], run_time=0.7)
        self.hop([bias_bar], run_time=0.6, height=0.13)
        note2 = self.label("same process, same floor", color=TEXT_MUTED, size=27)
        self.slide_in(note2, [0, -1.7, 0], run_time=0.7)
        self.end_beat()

        # ---------- B09/B10 RMSE curves ----------
        def curve_axes():
            # log10 n 2..6 -> x -5.0..4.9 ; rmse 0..0.065 -> y -2.1..2.25
            def CX(lx): return -5.0 + (lx - 2) / 4 * 9.9
            def CY(ry): return -2.1 + ry / 0.065 * 4.35
            xax = Line([CX(2), CY(0), 0], [CX(6), CY(0), 0], color=TEXT_MUTED, stroke_width=4)
            yax = Line([CX(2), CY(0), 0], [CX(2), CY(0.065), 0], color=TEXT_MUTED, stroke_width=4)
            self.play_t(Create(xax), Create(yax), run_time=0.8, rate_func=smooth)
            for lx, lab in ((2, "100"), (4, "10,000"), (6, "1,000,000")):
                t = self.label(lab, color=TEXT_MUTED, size=24)
                t.move_to([CX(lx), CY(0) - 0.42, 0]); t.set_opacity(0); self.add(t)
                self.play_t(t.animate.set_opacity(1), run_time=0.3, rate_func=smooth)
            xlab = self.label("sample size n (log scale)", color=TEXT_MUTED, size=25)
            self.slide_in(xlab, [0, -2.95, 0], run_time=0.6)
            return CX, CY

        self.start_beat(beat["B09"])
        self.clear_stage()
        self.header("synthetic · bias = 0.03", color=GOLD, size=31)
        CX, CY = curve_axes()
        floor = DashedLine([CX(2), CY(0.03), 0], [CX(6), CY(0.03), 0], color=CORAL,
                           stroke_width=4, dash_length=0.15)
        self.play_t(Create(floor), run_time=1.0, rate_func=smooth)
        flab = self.label("bias floor 0.03", color=CORAL, size=27)
        self.slide_in(flab, [3.35, CY(0.03) - 0.48, 0], run_time=0.7)
        pts = [np.array([CX(lx), CY(ry), 0]) for lx, ry in zip(v["mse"]["dense_log10n"], v["mse"]["dense_biased"])]
        curve = VMobject(color=CORAL, stroke_width=7); curve.set_points_smoothly(pts)
        self.play_t(Create(curve), run_time=3.4, rate_func=smooth)
        dot = Dot(radius=0.17, color=GOLD); dot.move_to(pts[0]); self.add(dot)
        path = VMobject(); path.set_points_smoothly(pts)
        self.play_t(MoveAlongPath(dot, path), run_time=3.2, rate_func=ease_in_out_sine)
        start_lab = self.label("n=100 · 0.058", color=TEXT_LIGHT, size=27)
        self.slide_in(start_lab, [-3.15, CY(0.058) + 0.42, 0], run_time=0.7)
        end_lab = self.label("n=1,000,000 · 0.030", color=GOLD, size=27)
        self.slide_in(end_lab, [3.15, CY(0.03) + 0.55, 0], run_time=0.7)
        ylab = self.label("RMSE", color=TEXT_MUTED, size=26)
        self.slide_in(ylab, [-5.5, 2.45, 0], run_time=0.6)
        self.hop([dot], run_time=0.6, height=0.12)
        self.end_beat()

        self.start_beat(beat["B10"])
        self.clear_stage()
        self.header("synthetic · unbiased rival", color=PASTEL_GREEN, size=31)
        CX, CY = curve_axes()
        floor = DashedLine([CX(2), CY(0.03), 0], [CX(6), CY(0.03), 0], color=CORAL,
                           stroke_width=3, dash_length=0.15)
        floor.set_opacity(0.45); self.add(floor)
        self.play_t(floor.animate.set_opacity(0.45), run_time=0.6, rate_func=smooth)
        flab = self.label("biased floor (ghost)", color=CORAL, size=25)
        self.slide_in(flab, [3.3, CY(0.03) + 0.45, 0], run_time=0.7)
        pts = [np.array([CX(lx), CY(ry), 0]) for lx, ry in zip(v["mse"]["dense_log10n"], v["mse"]["dense_unbiased"])]
        curve = VMobject(color=PASTEL_GREEN, stroke_width=7); curve.set_points_smoothly(pts)
        self.play_t(Create(curve), run_time=3.2, rate_func=smooth)
        dot = Dot(radius=0.17, color=GOLD); dot.move_to(pts[0]); self.add(dot)
        path = VMobject(); path.set_points_smoothly(pts)
        self.play_t(MoveAlongPath(dot, path), run_time=3.2, rate_func=ease_in_out_sine)
        mid = self.token("0.005", PASTEL_GREEN, radius=0.44)
        mid.move_to([CX(4), CY(0.005) + 0.85, 0]); mid.shift(DOWN * 1.3)
        self.add(mid); self.play_t(mid.animate.shift(UP * 1.3), run_time=1.0, rate_func=ease_out_bounce)
        mlab = self.label("by n=10,000", color=PASTEL_GREEN, size=27)
        self.slide_in(mlab, [CX(4) - 0.4, CY(0.005) + 2.0, 0], run_time=0.7)
        zero_lab = self.label("keeps falling to 0", color=TEXT_LIGHT, size=27)
        self.slide_in(zero_lab, [3.6, -1.15, 0], run_time=0.7)
        self.hop([mid], run_time=0.6, height=0.14)
        self.end_beat()

        # ---------- B11 trap: precisely wrong ----------
        self.start_beat(beat["B11"])
        self.clear_stage()
        self.header("the trap", color=CORAL, size=34)
        theta = self.token("θ", PASTEL_GREEN, radius=0.42); theta.move_to([-3.4, 0.3, 0])
        theta.shift(DOWN * 1.8); self.add(theta)
        self.play_t(theta.animate.shift(UP * 1.8), run_time=1.0, rate_func=ease_out_bounce)
        tlab = self.label("target", color=PASTEL_GREEN, size=27)
        self.slide_in(tlab, [-3.4, -0.65, 0], run_time=0.7)
        shifted = np.array([2.2, 0.85, 0])
        dots = VGroup(); finals = []
        for i in range(30):
            ang = rng.uniform(0, 2 * math.pi); rad = rng.uniform(0.1, 1.25)
            finals.append(shifted + np.array([rad * math.cos(ang), rad * math.sin(ang) * 0.75, 0]))
            d = Dot(radius=0.12, color=CORAL); d.move_to([rng.uniform(-1, 5), 3.8, 0]); dots.add(d)
        self.add(dots)
        self.play_t(LaggedStart(*[d.animate.move_to(f) for d, f in zip(dots, finals)], lag_ratio=0.04),
                    run_time=2.8, rate_func=ease_in_out_sine)
        self.play_t(*[d.animate.move_to(shifted + (f - shifted) * 0.45) for d, f in zip(dots, finals)],
                    run_time=2.2, rate_func=ease_in_out_sine)
        dec = self.label("29.0000", color=GOLD, size=40)
        self.slide_in(dec, [2.2, -0.85, 0], run_time=0.8)
        wrong = self.label("precisely wrong", color=CORAL, size=34)
        self.slide_in(wrong, [0.4, -1.95, 0], run_time=0.8)
        gap = DashedLine([-2.95, 0.3, 0], [1.75, 0.8, 0], color=GOLD, stroke_width=5, dash_length=0.13)
        self.play_t(Create(gap), run_time=1.0, rate_func=smooth)
        leak = self.label("which stage shifted it?", color=TEXT_LIGHT, size=28)
        self.slide_in(leak, [-2.9, 1.95, 0], run_time=0.7)
        self.hop([wrong], run_time=0.6, height=0.13)
        self.end_beat()

        # ---------- B12 unanswered variant ----------
        self.start_beat(beat["B12"])
        self.clear_stage()
        self.header("your variant · unanswered", color=GOLD, size=32)
        floor = DashedLine([-5.4, -0.35, 0], [5.4, -0.35, 0], color=CORAL, stroke_width=5, dash_length=0.16)
        self.play_t(Create(floor), run_time=1.0, rate_func=smooth)
        flab = self.label("bias floor 0.04", color=CORAL, size=29)
        self.slide_in(flab, [3.55, -0.95, 0], run_time=0.7)
        n1 = self.token("400", CYAN, radius=0.52); n1.move_to([-3.6, 1.35, 0]); n1.shift(DOWN * 1.7)
        self.add(n1); self.play_t(n1.animate.shift(UP * 1.7), run_time=1.0, rate_func=ease_out_bounce)
        nlab1 = self.label("n = 400", color=CYAN, size=27); self.slide_in(nlab1, [-3.6, 0.35, 0], run_time=0.7)
        crowd = VGroup()
        for i in range(24):
            d = Dot(radius=0.12, color=CYAN)
            d.move_to([1.55 + (i % 6) * 0.42, 1.95 - (i // 6) * 0.42, 0]); crowd.add(d)
        starts = []
        for d in crowd:
            t = d.get_center().copy(); d.move_to([-3.6, 1.35, 0]); starts.append((d, t))
        self.add(crowd)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.05),
                    run_time=2.8, rate_func=ease_in_out_sine)
        n2 = self.token("10k", CYAN, radius=0.52); n2.move_to([4.85, 1.35, 0]); n2.shift(DOWN * 1.7)
        self.add(n2); self.play_t(n2.animate.shift(UP * 1.7), run_time=1.0, rate_func=ease_out_bounce)
        q = self.token("?", GOLD, radius=0.42); q.move_to([-3.6, -1.85, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([3.6, -1.85, 0]), angle=-0.28)
        self.play_t(MoveAlongPath(q, path), run_time=2.8, rate_func=ease_in_out_sine)
        ask = self.label("RMSE below 0.04?", color=TEXT_LIGHT, size=30)
        self.slide_in(ask, [0, -2.55, 0], run_time=0.7)
        self.hop([q], run_time=0.6, height=0.16)
        self.end_beat()

        # ---------- B13 takeaway ----------
        self.start_beat(beat["B13"])
        self.clear_stage()
        take = self.label("Repetition shrinks scatter.", color=TEXT_LIGHT, size=42)
        self.slide_in(take, [0, 1.55, 0], run_time=1.0)
        sub = self.label("Repair moves the centre.", color=GOLD, size=42)
        self.slide_in(sub, [0, 0.65, 0], run_time=1.0)
        rule = Line([-2.8, 0.08, 0], [2.8, 0.08, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.0, rate_func=smooth)
        theta = self.token("θ", PASTEL_GREEN, radius=0.38); theta.move_to([-1.7, -1.15, 0])
        cen = self.token("29", CORAL, radius=0.42); cen.move_to([1.15, -0.75, 0])
        for m in (theta, cen):
            m.shift(DOWN * 1.4); self.add(m)
        self.play_t(theta.animate.shift(UP * 1.4), cen.animate.shift(UP * 1.4),
                    run_time=1.1, rate_func=ease_out_bounce)
        wr = self.wrench([2.85, -1.25, 0], scale=0.9); wr.shift(DOWN * 1.3)
        self.play_t(wr.animate.shift(UP * 1.3), run_time=0.9, rate_func=ease_out_bounce)
        self.play_t(cen.animate.move_to([-0.55, -1.0, 0]),
                    wr.animate.rotate(0.5), run_time=1.6, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B14 credits ----------
        self.start_beat(beat["B14"])
        self.clear_stage(run_time=0.6)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit2 = self.label("by the Department of Statistics and Data Science", color=TEXT_LIGHT, size=32)
        credit3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=32)
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
