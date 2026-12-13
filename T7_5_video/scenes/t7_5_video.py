import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - MSE = Var + Bias^2 prices aim and wobble together; a
# slightly biased rule can beat an unbiased one, but only near the truth
# it bets on; move the truth and the ranking flips.
# Deck examples only; B20 prior-guess-55 EXTENSION unanswered. IMS2-adapted
# commute framing credited B22 + description (CC BY-SA 3.0).
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T7_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {
    "B00": 1.33, "B01": 1.6, "B02": 1.54, "B03": 1.51, "B04": 1.09, "B05": 1.6,
    "B06": 1.6, "B07": 1.51, "B08": 1.38, "B09": 1.54, "B10": 1.12, "B11": 1.25,
    "B12": 1.0, "B13": 1.6, "B14": 1.35, "B15": 1.58, "B16": 1.22, "B17": 1.6,
    "B18": 1.55, "B19": 1.28, "B20": 1.6, "B21": 1.04, "B22": 1.0,
}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)
    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)
    def slide_in(self, mob, target, run_time=0.8):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return mob
    def fade_out(self, *mobs, run_time=0.7):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.65):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
        return mob
    def sway(self, mobs, run_time=1.8, dy=0.07):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
            self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
    def pulse(self, mobs, run_time=1.1, factor=1.14):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.scale(factor) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
            self.play_t(*[m.animate.scale(1 / factor) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42,
                                 fill_color="#e9ebf5", fill_opacity=0.94,
                                 stroke_width=0)
        return VGroup(plate)
    def header(self, text, color=CYAN, size=32, y=3.38, x=1.55):
        h = self.label(text, color=color, size=size)
        if h.width > 8.4: h.scale(8.4 / h.width)
        self.slide_in(h, [x, y, 0], run_time=0.9)
        return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-4.55, -6.55 + s.width / 2), 3.38, 0],
                      run_time=0.85)
        return s
    def beat_open(self, prev, sign_text, head_text):
        # Overlap transition: previous beat fades out while the new
        # signpost fades in and the header slides in, in ONE play_t.
        # Never leaves the stage empty (blank-scan gate, T6_7 QA FAIL).
        prev = [m for m in prev if m is not None]
        sg = self.label(sign_text, color=GOLD, size=20)
        sg.move_to([max(-4.55, -6.55 + sg.width / 2), 3.38, 0])
        sg.set_opacity(0); self.add(sg)
        h = self.label(head_text, color=CYAN, size=32)
        if h.width > 8.4: h.scale(8.4 / h.width)
        start_x = -7.11 + h.width / 2 + 0.35
        h.move_to([min(start_x, 1.55), 3.38, 0]); self.add(h)
        self.play_t(*[m.animate.set_opacity(0) for m in prev],
                    sg.animate.set_opacity(1),
                    h.animate.move_to([1.55, 3.38, 0]),
                    run_time=0.9, rate_func=ease_out_cubic)
        if prev: self.remove(*prev)
        return sg, h
    def token(self, text, color, r=0.52, size=19):
        t = self.label(text, color=INK_DARK, size=size)
        if t.width > 1.72 * r: t.scale(1.72 * r / t.width)
        if t.height > 1.5 * r: t.scale(1.5 * r / t.height)
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1,
                             stroke_width=0), t)
    def chip(self, text, color, w=2.5, h=0.62, size=21, fill=SURFACE):
        box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                               fill_color=fill, fill_opacity=0.92,
                               stroke_color=color, stroke_width=3)
        t = self.mono(text, color=TEXT_LIGHT, size=size)
        if t.width > w - 0.25: t.scale((w - 0.25) / t.width)
        return VGroup(box, t)
    def window(self, title, cx, cy, w=5.6, h=3.6, color=CYAN):
        win = RoundedRectangle(corner_radius=0.22, width=w, height=h,
                               fill_color=SURFACE, fill_opacity=0.55,
                               stroke_color=color, stroke_width=3)
        win.move_to([cx, cy, 0])
        bar = Line([cx - w / 2 + 0.15, cy + h / 2 - 0.55, 0],
                   [cx + w / 2 - 0.15, cy + h / 2 - 0.55, 0],
                   color=color, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.07, color=c).move_to(
            [cx - w / 2 + 0.35 + 0.3 * i, cy + h / 2 - 0.28, 0])
            for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        t = self.mono(title, color=TEXT_MUTED, size=19)
        t.move_to([cx + 0.35, cy + h / 2 - 0.28, 0])
        return VGroup(win, bar, dots, t)
    def type_lines(self, lines, x, y, color=TEXT_LIGHT, size=21,
                   run_time=0.75, dy=0.5):
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size)
            t.move_to([x + t.width / 2, y - dy * i, 0])
            t.set_opacity(0); self.add(t); texts.append(t)
        cursor = Rectangle(width=0.14, height=0.36, fill_color=GOLD,
                           fill_opacity=1, stroke_width=0)
        for t in texts:
            cursor.move_to([t.get_left()[0] + 0.08, t.get_center()[1], 0])
            self.add(cursor)
            self.play_t(t.animate.set_opacity(1),
                        cursor.animate.move_to(
                            [t.get_right()[0] + 0.2, t.get_center()[1], 0]),
                        run_time=run_time, rate_func=ease_in_out_sine)
            self.remove(cursor)
        return texts
    def seal(self, pos, r=0.42):
        ring = Circle(radius=r, fill_color=SLATE, fill_opacity=1,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * r, 0, 0], [-0.15 * r, -0.45 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * r, -0.45 * r, 0], [0.6 * r, 0.5 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        g = VGroup(ring, tick); g.move_to(pos)
        return g

    def plot(self, curves, x_range, y_max, cx=0.0, cy=0.15, w=10.8, h=3.5,
             shades=(), vlines=()):
        """True-geometry plot from values.json curve arrays.
        curves: [(pts, color, width, dashed)]; shades bounded by curve pts.
        Caller must pass y_max above every curve peak (no clamping)."""
        x0, x1 = x_range
        def mx(x): return cx - w/2 + (x - x0) / (x1 - x0) * w
        def my(y): return cy - h/2 + y / y_max * h
        mobs = []
        axis = Line([mx(x0), my(0), 0], [mx(x1), my(0), 0],
                    color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis, run_time=0.45); mobs.append(axis)
        for pts, xlo, xhi, col in shades:
            seg = [(x, y) for x, y in pts if xlo <= x <= xhi]
            poly = Polygon(*[[mx(x), my(y), 0] for x, y in seg],
                           [mx(xhi), my(0), 0], [mx(xlo), my(0), 0],
                           fill_color=col, fill_opacity=0.55, stroke_width=0)
            self.fade_in(poly, opacity=0.55, run_time=0.7); mobs.append(poly)
        for xv, col in vlines:
            ln = DashedLine([mx(xv), my(0), 0], [mx(xv), my(y_max*0.92), 0],
                            color=col, stroke_width=3, dash_length=0.12)
            self.fade_in(ln, run_time=0.5); mobs.append(ln)
        for pts, col, width, dashed in curves:
            vm = VMobject(color=col, stroke_width=width)
            vm.set_points_smoothly([[mx(x), my(min(y, y_max)), 0] for x, y in pts])
            if dashed: vm = DashedVMobject(vm, num_dashes=42)
            self.play_t(Create(vm), run_time=0.85, rate_func=ease_in_out_sine)
            mobs.append(vm)
        return mobs, mx, my
    def grow_bars(self, items, base=-1.35, scale=1.0, width=1.15, gap=2.2,
                  x_start=None, run_time=0.3):
        """True-height bars: items [(value, color, name, val_label)]."""
        n = len(items)
        if x_start is None: x_start = -(n - 1) * gap / 2
        bars, labs = [], []
        for i, (val, col, name, vlab) in enumerate(items):
            h = max(abs(val) * scale, 0.03)
            y0 = base if val >= 0 else base - h
            seed = Rectangle(width=width, height=0.03, fill_color=col,
                             fill_opacity=0.92, stroke_width=0)
            seed.move_to([x_start + gap*i, base + (0.015 if val >= 0 else -0.015), 0])
            self.add(seed); bars.append(seed)
            target = Rectangle(width=width, height=h, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x_start + gap*i, y0 + h/2, 0]); seed._target = target
            t = self.label(name, color=TEXT_MUTED, size=21)
            t.move_to([x_start + gap*i, base - 0.38 if val >= 0 else base + 0.38, 0])
            t.set_opacity(0); self.add(t); labs.append(t)
            if vlab:
                vl = self.label(vlab, color=col, size=22)
                vl.move_to([x_start + gap*i,
                            (base + h + 0.32) if val >= 0 else (base - h - 0.32), 0])
                vl.set_opacity(0); self.add(vl); labs.append(vl)
        for b in bars:
            self.play_t(b.animate.become(b._target), run_time=run_time,
                        rate_func=ease_out_cubic)
        self.play_t(*[t.animate.set_opacity(1) for t in labs],
                    run_time=0.55, rate_func=smooth)
        return bars, labs
    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0]-0.1, y, 0], [a[0]-0.1, y, 0], color=color, stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(Line([a[0]-0.1, y, 0], [b[0]+0.1, y, 0],
                        color=color, stroke_width=6)), run_time=0.75, rate_func=ease_out_cubic)
            return ln
        def place(mob, x, y, fade=True):
            mob.move_to([x, y, 0])
            if fade: self.fade_in(mob)
            else: self.add(mob)
            return mob
        def eq(tex, y=-2.45, size=44, color=GOLD, x=0.0):
            m = MathTex(tex, color=color).scale(size/44); m.move_to([x, y, 0])
            self.fade_in(m); return m

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("A Little Bias Can Win", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 7.5 · Point estimation", color=TEXT_MUTED, size=25); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        prev = [brand, title, topic, logo]; self.end_beat()

        # B01 hook illustrative AI shortcuts
        self.start_beat(beat["B01"])
        sign, head = self.beat_open(prev, "ILLUSTRATIVE · UNVERIFIED", "Confident, twice wrong")
        c1 = place(self.chip("divisor n: MLE, so unbiased", GOLD, w=6.2, h=0.95, size=24), -3.4, 1.9)
        c2 = place(self.chip("median always beats mean", CORAL, w=6.2, h=0.95, size=24), 3.4, 1.9)
        cross1 = cross_out(c1)
        cross2 = cross_out(c2)
        note = place(self.label("both sound like theorems", color=TEXT_MUTED, size=24), 0, 0.55)
        q = place(self.token("?", GOLD, r=0.62, size=26), 0, -1.6)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([note], run_time=1.5, dy=0.06)
        self.pulse([q], run_time=1.1)
        prev = [sign, head, c1, c2, cross1, cross2, note, q]; self.end_beat()

        # B02 predict mean / median / first observation
        self.start_beat(beat["B02"])
        sign, head = self.beat_open(prev, "PREDICT FIRST", "Mean, median, or first?")
        toks = []
        for i, (txt, col) in enumerate([("mean", PASTEL_BLUE), ("median", GOLD), ("first", CORAL)]):
            t = self.token(txt, col, r=0.78, size=21)
            t.move_to([-4.2 + 4.2*i, 1.85, 0]); self.add(t); toks.append(t)
            self.play_t(t.animate.shift(DOWN*0.22), run_time=0.4, rate_func=ease_out_bounce)
        lab = place(self.label("n = 25 estimates one mean", color=CYAN, size=24), 0, 0.55)
        chips = []
        for i, (txt, col) in enumerate([("average?", PASTEL_BLUE), ("median?", GOLD), ("first?", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.6, h=0.9, size=25), -4.2+4.2*i, -0.85))
        note = place(self.label("commit before the curves appear", color=TEXT_MUTED, size=23), 0, -2.0)
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.sway(toks, run_time=1.4, dy=0.05)
        prev = [sign, head, lab, note, *toks, *chips]; self.end_beat()

        # B03 estimator (rule) vs estimate (number)
        self.start_beat(beat["B03"])
        sign, head = self.beat_open(prev, "RULE, NOT NUMBER", "Estimator or estimate?")
        box_l = RoundedRectangle(corner_radius=0.2, width=5.9, height=2.5,
                                 fill_color=SURFACE, fill_opacity=0.55,
                                 stroke_color=CYAN, stroke_width=3)
        box_l.move_to([-3.4, 0.75, 0]); self.fade_in(box_l)
        m = MathTex(r"\hat\theta=\hat\theta(X_1,\dots,X_n)", color=CYAN).scale(0.72)
        m.move_to([-3.4, 1.25, 0]); self.fade_in(m)
        t_l = place(self.label("estimator: a rule", color=TEXT_LIGHT, size=23), -3.4, 0.05)
        box_r = RoundedRectangle(corner_radius=0.2, width=5.9, height=2.5,
                                 fill_color=SURFACE, fill_opacity=0.55,
                                 stroke_color=GOLD, stroke_width=3)
        box_r.move_to([3.4, 0.75, 0]); self.fade_in(box_r)
        num = place(self.label("41.56", color=GOLD, size=40), 3.4, 1.25)
        t_r = place(self.label("estimate: one number", color=TEXT_LIGHT, size=23), 3.4, 0.05)
        seal = self.seal([-3.4, -0.35, 0], r=0.36); self.fade_in(seal)
        note = place(self.label("bias lives in the rule", color=GOLD, size=24), 0, -1.9)
        self.pulse([box_l, m], run_time=1.2, factor=1.05)
        self.sway([note], run_time=1.3, dy=0.05)
        prev = [sign, head, box_l, box_r, m, t_l, num, t_r, seal, note]; self.end_beat()

        # B04 three sampling distributions, same aim, different spread
        self.start_beat(beat["B04"])
        sign, head = self.beat_open(prev, "SAME AIM", "Same centre, different spread")
        sc = v["sampling"]["curves"]
        mobs, mx, my = self.plot(
            [(sc["mean"], PASTEL_BLUE, 6, False), (sc["median"], GOLD, 5, False),
             (sc["x1"], CORAL, 5, False)],
            (-12, 12), 0.22, cy=0.35, h=3.3, vlines=[(0, TEXT_MUTED)])
        labs = []
        for txt, col, x, y in [("mean · SD 2.00", PASTEL_BLUE, -3.6, 2.5),
                               ("median · SD 2.51", GOLD, 0.6, 2.5),
                               ("X1 · SD 10.0", CORAL, 4.3, 2.5),
                               ("true μ", TEXT_MUTED, 0.95, 1.85)]:
            labs.append(place(self.label(txt, color=col, size=23), x, y))
        c1 = place(self.chip("mean 5× as precise as X1", PASTEL_GREEN, w=6.0, h=0.85, size=23), 0, -2.3)
        self.pulse(labs[:3], run_time=1.2, factor=1.06)
        self.sway([c1], run_time=1.2, dy=0.04)
        prev = [sign, head, c1, *mobs, *labs]; self.end_beat()

        # B05 bias definition
        self.start_beat(beat["B05"])
        sign, head = self.beat_open(prev, "AIM", "Bias is the systematic miss")
        eqm = eq(r"\mathrm{Bias}(\hat\theta)=E[\hat\theta]-\theta", y=1.7, size=46)
        c1 = place(self.chip("unbiased: centre right", PASTEL_GREEN, w=5.6, h=0.95, size=24), -3.2, 0.35)
        seal = self.seal([-0.15, 0.35, 0], r=0.36); self.fade_in(seal)
        c2 = place(self.chip("centred ≠ close", GOLD, w=5.2, h=0.95, size=24), 3.3, 0.35)
        tok = self.token("X1", CORAL, r=0.78, size=22); tok.move_to([0, -1.15, 0]); self.add(tok)
        self.play_t(tok.animate.shift(DOWN*0.18), run_time=0.5, rate_func=ease_out_bounce)
        note = place(self.label("X1: unbiased, yet nearly useless", color=CORAL, size=24), 0, -2.25)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([tok, note], run_time=1.3, dy=0.05)
        prev = [sign, head, eqm, c1, seal, c2, tok, note]; self.end_beat()

        # B06 why n-1
        self.start_beat(beat["B06"])
        sign, head = self.beat_open(prev, "THE DIVISOR", "Why n minus one?")
        eq1 = eq(r"E\left[\sum (X_i-\bar X)^2\right]=(n-1)\sigma^2", y=1.55, size=42)
        eq2 = eq(r"s^2=\dfrac{\sum (X_i-\bar X)^2}{n-1}", y=0.15, size=46, color=PASTEL_GREEN)
        c1 = place(self.chip("÷(n-1): centred", PASTEL_GREEN, w=5.0, h=0.9, size=24), -3.2, -1.35)
        seal = self.seal([-0.45, -1.35, 0], r=0.34); self.fade_in(seal)
        c2 = place(self.chip("÷n: shrinks by (n-1)/n", CORAL, w=5.6, h=0.9, size=24), 3.2, -1.35)
        note = place(self.label("forced by a bias calculation", color=GOLD, size=24), 0, -2.45)
        self.pulse([eq1, eq2], run_time=1.2, factor=1.04)
        self.sway([c1, c2], run_time=1.3, dy=0.04)
        prev = [sign, head, eq1, eq2, c1, seal, c2, note]; self.end_beat()

        # B07 Laplace smoothing table
        self.start_beat(beat["B07"])
        sign, head = self.beat_open(prev, "BIASED BY DESIGN", "Smoothing pulls toward one half")
        hdr1 = place(self.label("p-hat = k/20", color=PASTEL_BLUE, size=23), -3.3, 2.15)
        hdr2 = place(self.label("p-tilde = (k+1)/22", color=GOLD, size=23), 3.3, 2.15)
        rl1 = place(self.label("p = 0.1", color=TEXT_MUTED, size=21), -6.35, 1.05)
        rl2 = place(self.label("p = 0.5", color=TEXT_MUTED, size=21), -6.35, -0.05)
        row = []
        for txt, col, x, y in [("bias 0", PASTEL_BLUE, -3.3, 1.05),
                               ("bias +0.036", CORAL, 3.3, 1.05),
                               ("bias 0", PASTEL_BLUE, -3.3, -0.05),
                               ("bias 0", GOLD, 3.3, -0.05)]:
            row.append(place(self.chip(txt, col, w=3.9, h=0.85, size=23), x, y))
        v1 = place(self.chip("var 0.00450 → 0.00372", GOLD, w=5.6, h=0.85, size=22), -3.0, -1.25)
        v2 = place(self.chip("var 0.01250 → 0.01033", GOLD, w=5.6, h=0.85, size=22), 3.0, -1.25)
        note = place(self.label("36% relative bias at p = 0.1", color=CORAL, size=23), 0, -2.35)
        self.pulse(row, run_time=1.2, factor=1.05)
        self.sway([v1, v2], run_time=1.3, dy=0.04)
        prev = [sign, head, hdr1, hdr2, rl1, rl2, v1, v2, note, *row]; self.end_beat()

        # B08 SD(Xbar) curve, diminishing returns
        self.start_beat(beat["B08"])
        sign, head = self.beat_open(prev, "WOBBLE SHRINKS SLOWLY", "Quadrupling only halves it")
        eqm = eq(r"\mathrm{Var}(\bar X)=\dfrac{\sigma^2}{n}", y=2.55, size=42, color=PASTEL_BLUE)
        sd = v["sd_vs_n"]["curve"]
        pts = [(n, s) for n, s in zip(sd["n"], sd["sd"])]
        mobs, mx, my = self.plot([(pts, PASTEL_BLUE, 6, False)],
                                 (0, 400), 4.8, cy=0.35, h=3.3)
        dots, labs = [], []
        for n, s, txt in [(25, 2.0, "25 · 2.00"), (100, 1.0, "100 · 1.00"), (400, 0.5, "400 · 0.50")]:
            d = Dot(radius=0.13, color=GOLD).move_to([mx(n), my(s), 0]); self.fade_in(d); dots.append(d)
        for txt, x, y in [("25 · 2.00", mx(25)+0.7, my(2.0)+0.55),
                          ("100 · 1.00", mx(100), my(1.0)+0.55),
                          ("400 · 0.50", mx(400)-0.9, my(0.5)+0.55)]:
            labs.append(place(self.label(txt, color=GOLD, size=22), x, y))
        c1 = place(self.chip("each halving costs 4× data", GOLD, w=6.2, h=0.85, size=23), 0, -2.35)
        self.pulse(dots, run_time=1.2, factor=1.1)
        self.sway([c1], run_time=1.2, dy=0.04)
        prev = [sign, head, eqm, c1, *mobs, *dots, *labs]; self.end_beat()
        # B09 median efficiency + consistency
        self.start_beat(beat["B09"])
        sign, head = self.beat_open(prev, "RANKINGS FLIP", "Efficiency carries its distribution")
        c1 = place(self.chip("median efficiency 0.64", GOLD, w=5.6, h=0.9, size=24), -3.2, 1.9)
        c2 = place(self.chip("needs ~57% more data", CYAN, w=5.6, h=0.9, size=24), 3.2, 1.9)
        c3 = place(self.chip("heavy tails: median wins", PASTEL_PURPLE, w=6.4, h=0.9, size=24), 0, 0.75)
        tok1 = self.token("X-bar", PASTEL_GREEN, r=0.78, size=21); tok1.move_to([-3.2, -0.9, 0]); self.add(tok1)
        self.play_t(tok1.animate.shift(DOWN*0.18), run_time=0.5, rate_func=ease_out_bounce)
        seal = self.seal([-1.95, -0.9, 0], r=0.34); self.fade_in(seal)
        lab1 = place(self.label("consistent", color=PASTEL_GREEN, size=23), -3.2, -2.0)
        tok2 = self.token("X1", CORAL, r=0.78, size=22); tok2.move_to([3.2, -0.9, 0]); self.add(tok2)
        self.play_t(tok2.animate.shift(DOWN*0.18), run_time=0.5, rate_func=ease_out_bounce)
        lab2 = place(self.label("variance never dies", color=CORAL, size=23), 3.2, -2.0)
        cross = cross_out(tok2)
        self.pulse([c1, c2, c3], run_time=1.2, factor=1.05)
        self.sway([tok1, tok2], run_time=1.3, dy=0.05)
        prev = [sign, head, c1, c2, c3, tok1, seal, lab1, tok2, cross, lab2]; self.end_beat()

        # B10 sensor transfer: averaging cannot fix bias
        self.start_beat(beat["B10"])
        sign, head = self.beat_open(prev, "SYNTHETIC SENSORS", "Averaging cannot fix bias")
        dots = []
        for i in range(25):
            d = Dot(radius=0.09, color=PASTEL_BLUE).move_to([-6.0 + 0.5*i, 1.6, 0])
            self.add(d); dots.append(d)
        for grp in range(5):
            self.play_t(*[dots[j].animate.scale(1.6) for j in range(grp*5, grp*5+5)],
                        run_time=0.45, rate_func=ease_in_out_sine)
            self.play_t(*[dots[j].animate.scale(1/1.6) for j in range(grp*5, grp*5+5)],
                        run_time=0.45, rate_func=ease_in_out_sine)
        avg = Dot(radius=0.2, color=GOLD).move_to([0, 1.6, 0]); self.fade_in(avg)
        lab = place(self.label("average of 25 · SD 2", color=GOLD, size=24), 0, 2.4)
        c1 = place(self.chip("SD 10 → 2", CYAN, w=4.4, h=0.9, size=24), -3.2, -0.6)
        c2 = place(self.chip("+3 offset stays", CORAL, w=4.8, h=0.9, size=24), 3.2, -0.6)
        note = place(self.label("precise estimate of the wrong number", color=GOLD, size=24), 0, -1.8)
        self.pulse([avg, c1], run_time=1.2)
        self.sway([c2, note], run_time=1.3, dy=0.04)
        prev = [sign, head, avg, lab, c1, c2, note, *dots]; self.end_beat()

        # B11 MSE decomposition, target B blocks
        self.start_beat(beat["B11"])
        sign, head = self.beat_open(prev, "ONE PRICE", "Variance plus squared bias")
        eqm = eq(r"\mathrm{MSE}(\hat\theta)=\mathrm{Var}(\hat\theta)+\mathrm{Bias}(\hat\theta)^2", y=2.0, size=44)
        bars = []
        for (lab_txt, length, col, y) in [("Var 1.00", 1.6, PASTEL_BLUE, 0.9),
                                          ("Bias² 1.00", 1.6, GOLD, 0.0),
                                          ("MSE 2.00", 3.2, PASTEL_GREEN, -0.9)]:
            seed = Rectangle(width=0.03, height=0.5, fill_color=col, fill_opacity=0.92, stroke_width=0)
            seed.move_to([-4.5 + 0.015, y, 0]); self.add(seed); bars.append(seed)
            target = Rectangle(width=length, height=0.5, fill_color=col, fill_opacity=0.92, stroke_width=0)
            target.move_to([-4.5 + length/2, y, 0]); seed._target = target
            self.play_t(seed.animate.become(target), run_time=0.9, rate_func=ease_out_cubic)
            lb = self.label(lab_txt, color=col, size=23)
            lb.move_to([-4.5 + length + 0.35 + lb.width/2, y, 0]); self.fade_in(lb); bars.append(lb)
        note = place(self.label("target B · cross term = 0", color=TEXT_MUTED, size=23), 0, -2.2)
        self.pulse(bars[::2], run_time=1.2, factor=1.04)
        self.sway([note], run_time=1.2, dy=0.04)
        prev = [sign, head, eqm, note, *bars]; self.end_beat()

        # B12 target diagram A/B/C (schematic scatter, exact 1-D MSEs)
        self.start_beat(beat["B12"])
        sign, head = self.beat_open(prev, "SCHEMATIC TARGETS", "Three targets, three prices")
        tp = v["target"]["points"]
        cols = {"A": PASTEL_BLUE, "B": GOLD, "C": CORAL}
        all_dots = []
        for i, k in enumerate(("A", "B", "C")):
            cx = -4.5 + 4.5*i
            for r in (0.55, 1.1, 1.65):
                ring = Circle(radius=r, stroke_color=TEXT_MUTED, stroke_width=2)
                ring.move_to([cx, 0.3, 0])
                self.play_t(Create(ring), run_time=0.4, rate_func=smooth); all_dots.append(ring)
            centre = Dot(radius=0.12, color=GOLD).move_to([cx, 0.3, 0]); self.fade_in(centre); all_dots.append(centre)
            for (px, py) in tp[k]:
                d = Dot(radius=0.07, color=cols[k]).move_to([cx + 0.55*px, 0.3 + 0.55*py, 0])
                d.set_opacity(0); self.add(d); all_dots.append(d)
            self.play_t(*[d.animate.set_opacity(1) for d in all_dots[-14:]],
                        run_time=0.8, rate_func=smooth)
            lab = place(self.label(f"{k} · MSE {v['target']['mse'][k]:.2f}", color=cols[k], size=23), cx, 2.5)
            all_dots.append(lab)
        seal = self.seal([0, -1.15, 0], r=0.34); self.fade_in(seal)
        note = place(self.label("schematic scatter · exact 1-D MSEs", color=TEXT_MUTED, size=22), 0, -2.35)
        self.pulse(all_dots[-16:-14], run_time=1.2, factor=1.05)
        self.sway([note], run_time=1.2, dy=0.04)
        prev = [sign, head, seal, note, *all_dots]; self.end_beat()

        # B13 divisor MSE bars, n=5
        self.start_beat(beat["B13"])
        sign, head = self.beat_open(prev, "BEST DIVISOR?", "Unbiased loses on MSE")
        lab10 = place(self.label("n = 10:  138.9 · 118.8 · 113.6", color=TEXT_MUTED, size=23), 0, 2.55)
        lab20 = place(self.label("n = 20:  65.8 · 60.9 · 59.5", color=TEXT_MUTED, size=23), 0, 2.05)
        dm = v["divisor_mse"]["5"]
        items = [(dm["n_1"], CORAL, "n-1", "312.5"), (dm["n"], GOLD, "n", "225.0"),
                 (dm["n_1plus"], PASTEL_GREEN, "n+1", "208.3")]
        bars, labs = self.grow_bars(items, base=-1.55, scale=0.008, width=1.5, gap=3.4)
        note = place(self.label("optimal divisor n+1 under normality", color=GOLD, size=23), 0, -2.6)
        self.pulse([bars[2]], run_time=1.2)
        self.sway([note], run_time=1.2, dy=0.04)
        prev = [sign, head, lab10, lab20, note, *bars, *labs]; self.end_beat()

        # B14 MSE vs p curves + shrink 0.9 chip
        self.start_beat(beat["B14"])
        sign, head = self.beat_open(prev, "NO FREE WIN", "Winning depends on the truth")
        c0 = place(self.chip("shrink 0.9·X-bar, μ=50: 28.24 vs 4.00", CORAL, w=9.0, h=0.85, size=22), 0, 2.55)
        mp = v["mse_vs_p"]
        pts_phat = [(p, y) for p, y in zip(mp["p"], mp["phat"])]
        pts_lap = [(p, y) for p, y in zip(mp["p"], mp["laplace"])]
        mobs, mx, my = self.plot([(pts_phat, PASTEL_BLUE, 6, False),
                                  (pts_lap, GOLD, 6, False)],
                                 (0, 1), 0.014, cy=0.35, h=3.3)
        labs = []
        for txt, col, x, y in [("p-hat", PASTEL_BLUE, mx(0.5)+0.6, my(0.0125)+0.25),
                               ("p-tilde", GOLD, mx(0.5)+0.6, my(0.01033)-0.45),
                               ("0", TEXT_MUTED, mx(0), -1.75),
                               ("0.5", TEXT_MUTED, mx(0.5), -1.75),
                               ("1", TEXT_MUTED, mx(1), -1.75)]:
            labs.append(place(self.label(txt, color=col, size=22), x, y))
        c1 = place(self.chip("p=0.1: p-hat wins · p=0.5: p-tilde wins", PASTEL_GREEN, w=8.2, h=0.85, size=22), 0, -2.4)
        self.pulse(labs[:2], run_time=1.2, factor=1.06)
        self.sway([c1], run_time=1.2, dy=0.04)
        prev = [sign, head, c0, c1, *mobs, *labs]; self.end_beat()

        # B15 commute strip, synthetic
        self.start_beat(beat["B15"])
        sign, head = self.beat_open(prev, "SYNTHETIC COMMUTES", "Twenty-five invented times")
        chips = []
        for i, (txt, col) in enumerate([("mean 41.56", CORAL), ("median 40", GOLD), ("shrinkage 41.25", PASTEL_BLUE)]):
            chips.append(place(self.chip(txt, col, w=3.9, h=0.85, size=23), -4.3+4.3*i, 2.5))
        def mxc(val): return -5.4 + (val - 24) / 45 * 10.8
        axis = Line([mxc(24), -0.9, 0], [mxc(69), -0.9, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis, run_time=0.45)
        dots = []
        for (val, jit) in v["commute"]["points"]:
            d = Dot(radius=0.09, color=PASTEL_BLUE).move_to([mxc(val), -0.9 + jit*1.2, 0])
            d.set_opacity(0); self.add(d); dots.append(d)
        self.play_t(*[d.animate.set_opacity(1) for d in dots], run_time=1.1, rate_func=smooth)
        mean_ln = DashedLine([mxc(41.56), -1.9, 0], [mxc(41.56), 1.1, 0], color=CORAL, stroke_width=3, dash_length=0.12)
        self.fade_in(mean_ln, run_time=0.5)
        med_ln = DashedLine([mxc(40), -1.9, 0], [mxc(40), 1.1, 0], color=GOLD, stroke_width=3, dash_length=0.12)
        self.fade_in(med_ln, run_time=0.5)
        lab1 = place(self.label("mean 41.56", color=CORAL, size=22), mxc(41.56)+1.15, 1.55)
        lab2 = place(self.label("median 40", color=GOLD, size=22), mxc(40)-1.05, -1.95)
        note = place(self.label("n = 25 · synthetic · right tail to 65", color=TEXT_MUTED, size=22), 0, -2.6)
        self.pulse([mean_ln, med_ln], run_time=1.2, factor=1.05)
        self.sway(chips, run_time=1.2, dy=0.04)
        prev = [sign, head, axis, mean_ln, med_ln, lab1, lab2, note, *chips, *dots]; self.end_beat()

        # B16 MSE vs mu curves, win region 32.8-47.2
        self.start_beat(beat["B16"])
        sign, head = self.beat_open(prev, "PRICED EXACTLY", "Shrinkage wins only near forty")
        mm = v["mse_vs_mu"]
        pts_mean = [(mu, y) for mu, y in zip(mm["mu"], mm["mean"]) if mu <= 56]
        pts_shr = [(mu, y) for mu, y in zip(mm["mu"], mm["shrink"]) if mu <= 56]
        mobs, mx, my = self.plot([(pts_mean, PASTEL_BLUE, 5, False),
                                  (pts_shr, GOLD, 6, False)],
                                 (30, 56), 15, cy=0.35, h=3.3)
        lab0 = place(self.label("teaching model σ=12", color=TEXT_MUTED, size=22), 0, 2.55)
        d1 = Dot(radius=0.13, color=GOLD).move_to([mx(42), my(3.8464), 0]); self.fade_in(d1)
        d2 = Dot(radius=0.13, color=CORAL).move_to([mx(55), my(12.6864), 0]); self.fade_in(d2)
        labs = [place(self.label("42 · 3.85", color=GOLD, size=22), mx(42)-0.4, my(3.8464)+0.6),
                place(self.label("55 · 12.69", color=CORAL, size=22), mx(55)-1.6, my(12.6864)+0.55),
                place(self.label("mean 5.76", color=PASTEL_BLUE, size=22), mx(52), my(5.76)+0.55)]
        seg = Line([mx(32.8), -1.9, 0], [mx(32.8), -1.9, 0], color=PASTEL_GREEN, stroke_width=10)
        self.add(seg)
        self.play_t(seg.animate.become(Line([mx(32.8), -1.9, 0], [mx(47.2), -1.9, 0],
                    color=PASTEL_GREEN, stroke_width=10)), run_time=1.1, rate_func=ease_out_cubic)
        win = place(self.label("wins 32.8 – 47.2", color=PASTEL_GREEN, size=23), 0, -2.4)
        self.pulse([d1, d2], run_time=1.2, factor=1.1)
        self.sway([seg, win], run_time=1.2, dy=0.04)
        prev = [sign, head, lab0, d1, d2, seg, win, *mobs, *labs]; self.end_beat()
        # B17 workflow prompt pins
        self.start_beat(beat["B17"])
        sign, head = self.beat_open(prev, "WORKFLOW · SYNTHETIC", "Prompt with pins")
        chat = self.window("chat (simulated)", 0, 0.15, w=9.8, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["synthetic file, variables, units",
                                 "each estimator as a formula, divisors named",
                                 "model Normal(42, 12), n=25",
                                 "B=20000, seed 7505",
                                 "no best without yardstick and mu range"],
                                -4.45, 1.35, size=22, run_time=0.75, dy=0.68)
        note = place(self.label("unpinned choices invite wrong answers", color=GOLD, size=24), 0, -2.45)
        self.pulse([note], run_time=1.1)
        self.sway([chat], run_time=1.3, dy=0.04)
        prev = [sign, head, chat, note, *lines]; self.end_beat()

        # B18 verbatim console + ddof trap
        self.start_beat(beat["B18"])
        sign, head = self.beat_open(prev, "VERBATIM OUTPUT", "Run it, inspect diagnostics")
        console = self.window("console (simulated)", 0, 1.05, w=11.6, h=2.9, color=PASTEL_GREEN)
        self.fade_in(console)
        lines = self.type_lines(["rows: 25 missing cells: 0",
                                 "mean: 41.56  median: 40",
                                 "s2 divisor n-1: 73.00667  s: 8.544394",
                                 "s2 divisor n: 70.0864"],
                                -5.35, 1.58, color=PASTEL_GREEN, size=21,
                                run_time=0.75, dy=0.56)
        c1 = place(self.chip("NumPy default: 70.09", CORAL, w=5.4, h=0.9, size=24), -3.1, -1.15)
        cross = cross_out(c1)
        c2 = place(self.chip("ddof=1: 73.01", PASTEL_GREEN, w=5.6, h=0.9, size=24), 3.15, -1.15)
        seal = self.seal([6.15, -1.15, 0], r=0.32); self.fade_in(seal)
        note = place(self.label("Python sim: shrink MSE 3.81 vs exact 3.85", color=CYAN, size=23), 0, -2.25)
        self.pulse([c2, note], run_time=1.2)
        self.sway([console], run_time=1.2, dy=0.03)
        prev = [sign, head, console, c1, cross, c2, seal, note, *lines]; self.end_beat()

        # B19 CROSS audit of opening shortcuts
        self.start_beat(beat["B19"])
        sign, head = self.beat_open(prev, "C.R.O.S.S. AUDIT", "Audit the confident answer")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.35, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        c1 = place(self.chip("MLE, so unbiased", CORAL, w=5.2, h=0.9, size=24), -3.4, 1.25)
        cross1 = cross_out(c1)
        c2 = place(self.chip("median always wins", CORAL, w=5.2, h=0.9, size=24), 2.6, 1.25)
        cross2 = cross_out(c2)
        c3 = place(self.chip("count: divisor n, bias -5.76", CYAN, w=6.0, h=0.9, size=23), -3.2, 0.0)
        c4 = place(self.chip("recompute: E = (n-1)σ²/n", GOLD, w=6.0, h=0.9, size=23), 3.2, 0.0)
        e1 = place(self.chip("Excel VAR.S: n-1", CYAN, w=4.6, h=0.85, size=23), -3.4, -1.25)
        e2 = place(self.chip("Excel VAR.P: n", PASTEL_PURPLE, w=4.6, h=0.85, size=23), 1.9, -1.25)
        note = place(self.label("demand yardstick and range before best", color=GOLD, size=24), 0, -2.25)
        self.pulse([c3, c4], run_time=1.2)
        self.sway(rail, run_time=1.1, dy=0.04)
        prev = [sign, head, c1, cross1, c2, cross2, c3, c4, e1, e2, note, *rail]; self.end_beat()

        # B20 harder unanswered EXTENSION: prior guess 55
        self.start_beat(beat["B20"])
        sign, head = self.beat_open(prev, "HARDER · UNANSWERED", "Move the prior guess?")
        tok1 = self.token("prior 40", GOLD, r=0.85, size=21); tok1.move_to([-2.6, 1.8, 0]); self.add(tok1)
        tok2 = self.token("prior 55", PASTEL_BLUE, r=0.85, size=21); tok2.move_to([2.6, 1.8, 0]); self.add(tok2)
        self.play_t(tok1.animate.move_to([2.6, 1.8, 0]), tok2.animate.move_to([-2.6, 1.8, 0]),
                    run_time=1.2, rate_func=ease_in_out_sine)
        lab = place(self.chip("0.8 X-bar + 11", CYAN, w=5.6, h=0.9, size=24), 0, 0.65)
        chips = []
        for i, (txt, col) in enumerate([("wins at 42?", GOLD), ("loses at 42?", PASTEL_BLUE), ("ties at 42?", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.9, h=0.95, size=24), -4.3+4.3*i, -0.75))
        q = place(self.token("?", GOLD, r=0.5, size=26), -6.3, 2.4)
        note = place(self.label("defend with Bias² + Var", color=TEXT_MUTED, size=23), 0, -2.05)
        self.pulse([*chips, q], run_time=1.3, factor=1.06)
        self.sway([tok1, tok2], run_time=1.2, dy=0.05)
        prev = [sign, head, lab, q, note, tok1, tok2, *chips]; self.end_beat()

        # B21 takeaway
        self.start_beat(beat["B21"])
        sign, head = self.beat_open(prev, "TAKEAWAY", "Aim, wobble, price — together")
        eqm = eq(r"\mathrm{MSE}(\hat\theta)=\mathrm{Var}(\hat\theta)+\mathrm{Bias}(\hat\theta)^2", y=1.75, size=46, color=PASTEL_GREEN)
        chips = []
        for i, (txt, col) in enumerate([("bias", CYAN), ("variance", GOLD),
                                        ("MSE", PASTEL_PURPLE), ("second tool", PASTEL_GREEN)]):
            c = place(self.chip(txt, col, w=2.95, h=0.9, size=22), -4.65+3.1*i, 0.35)
            chips.append(c)
            s = self.seal([-4.65+3.1*i, -0.55, 0], r=0.32); self.fade_in(s, run_time=0.45)
            chips.append(s)
        rule = Line([-3.4, -1.5, 0], [-3.4, -1.5, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -1.5, 0], [3.4, -1.5, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        note = place(self.label("Unbiased is a centre, not a crown.", color=GOLD, size=25), 0, -2.3)
        self.pulse([eqm, note], run_time=1.2)
        self.sway(chips[::2], run_time=1.2, dy=0.04)
        prev = [sign, head, eqm, rule, note, *chips]; self.end_beat()

        # B22 credits with IMS2 CC BY-SA attribution + share-alike
        self.start_beat(beat["B22"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=36); line1.move_to([0, -0.15, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=24)
        line2.move_to([0, -0.85, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=24)
        line3.move_to([0, -1.4, 0])
        line4 = self.label("Commute framing adapted from IMS2", color=GOLD, size=21)
        line4.move_to([0, -2.05, 0])
        line5 = self.label("Cetinkaya-Rundel & Hardin, OpenIntro · CC BY-SA 3.0", color=GOLD, size=21)
        line5.move_to([0, -2.5, 0])
        line6 = self.label("adaptation shared under same licence", color=GOLD, size=21)
        line6.move_to([0, -2.95, 0])
        for m in (logo, line1, line2, line3, line4, line5, line6):
            m.set_opacity(0); self.add(m)
        self.play_t(*[m.animate.set_opacity(0) for m in prev],
                    logo.animate.set_opacity(1), line1.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.play_t(line4.animate.set_opacity(1), line5.animate.set_opacity(1),
                    line6.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(2.8)
        self.fade_out(logo, line1, line2, line3, line4, line5, line6, run_time=0.4); self.end_beat()
