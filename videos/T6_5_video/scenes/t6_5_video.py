import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - standardising relabels distance on an assumed bell;
# probability is shaded area (forwards Phi / backwards quantile) and no
# relabelling creates normality (spread/tail/QQ checks decide trust).
# Deck examples only; B15 sigma-doubling EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
phi = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)

class T6_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.54,'B02':1.50,'B03':1.55,'B04':1.60,'B05':1.37,
                   'B06':1.54,'B07':1.33,'B08':1.50,'B09':1.32,'B10':1.32,
                   'B11':1.67,'B12':1.55,'B13':1.71,'B14':1.77,'B15':1.25,
                   'B16':1.70}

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
    def header(self, text, color=CYAN, size=32, y=3.38):
        h = self.label(text, color=color, size=size)
        self.slide_in(h, [1.55, y, 0], run_time=0.9)
        return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-4.55, -6.55 + s.width / 2), 3.38, 0],
                      run_time=0.85)
        return s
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
    # bell on z scale: screen x = cx + z*sx, y = base + phi(z)*sy.
    # Keep sx*sy constant across morphs so shaded screen area is preserved.
    def bell(self, cx=0.0, base=-1.55, sx=1.55, sy=5.2, color=CYAN, width=6):
        pts = [[cx + z * sx, base + phi(z) * sy, 0]
               for z in [(-3.6 + 7.2 * i / 72) for i in range(73)]]
        vm = VMobject(color=color, stroke_width=width)
        vm.set_points_smoothly(pts)
        return vm
    def shade(self, a, b, cx=0.0, base=-1.55, sx=1.55, sy=5.2,
              color=CORAL, opacity=0.55):
        zs = [a + (b - a) * i / 40 for i in range(41)]
        pts = [[cx + a * sx, base, 0]] + \
              [[cx + z * sx, base + phi(z) * sy, 0] for z in zs] + \
              [[cx + b * sx, base, 0]]
        p = Polygon(*pts, fill_color=color, fill_opacity=opacity,
                    stroke_width=0)
        return p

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
        def eq(tex, y=-2.55, size=46, color=GOLD, x=0.0):
            m = MathTex(tex, color=color).scale(size/44); m.move_to([x, y, 0])
            self.fade_in(m); return m
        def axis(base=-1.55, x0=-6.1, x1=6.1):
            ln = Line([x0, base, 0], [x1, base, 0], color=TEXT_MUTED, stroke_width=3)
            self.fade_in(ln, run_time=0.5); return ln

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Standardising Is Not Normalising", color=TEXT_LIGHT, size=46); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.5 · The normal distribution", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative AI answer
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · INVENTED")
        head = self.header("Sixty heads, barely unusual?")
        ax = axis()
        wide = self.bell(sx=2.6, sy=3.1, color=CORAL)
        self.play_t(Create(wide), run_time=1.6, rate_func=ease_in_out_sine)
        sh = self.shade(0.2, 3.6, sx=2.6, sy=3.1)
        self.fade_in(sh, opacity=1.0)
        c1 = place(self.chip("mean 50", CYAN, w=2.9, h=0.85, size=25), -4.3, 1.9)
        c2 = place(self.chip("SD 50 ?", CORAL, w=2.9, h=0.85, size=25), 0, 2.15)
        c3 = place(self.chip("tail 0.42", GOLD, w=2.9, h=0.85, size=25), 4.3, 1.9)
        q = place(self.token("?", GOLD, r=0.5, size=26), 5.7, -0.4)
        self.pulse([c2, c3], run_time=1.2)
        self.sway([wide, sh], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, ax, wide, sh, c1, c2, c3, q); self.end_beat()

        # B02 predict percentile
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Your mark: 78. Underneath?")
        ax = axis(base=-0.9)
        bell = self.bell(base=-0.9, sx=1.35, sy=4.4)
        self.play_t(Create(bell), run_time=1.5, rate_func=ease_in_out_sine)
        ill = place(self.label("illustrative model", color=GOLD, size=21), -4.55, 1.95)
        mu = place(self.token("65", CYAN, r=0.48, size=21), 0, -1.55)
        you = self.token("78", GOLD, r=0.55, size=22)
        you.move_to([1.625*1.35, 1.6, 0]); self.add(you)
        self.play_t(you.animate.move_to([1.625*1.35, 0.35, 0]),
                    run_time=0.9, rate_func=ease_out_bounce)
        chips = [place(self.chip(t, c, w=3.0, h=0.9, size=26), -4.2+4.2*i, -2.55)
                 for i, (t, c) in enumerate([("80%", CORAL), ("90%", GOLD),
                                             ("95%", PASTEL_GREEN)])]
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.sway([bell], run_time=1.2, dy=0.05)
        self.fade_out(sign, head, ax, bell, ill, mu, you, *chips); self.end_beat()

        # B03 mu slides, sigma squeezes, unit area
        self.start_beat(beat["B03"])
        sign = self.signpost("CENTRE · WIDTH · AREA")
        head = self.header("Slide, stretch, same area")
        ax = axis()
        bell = self.bell(cx=-1.6, sx=1.15, sy=7.0)
        self.play_t(Create(bell), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(bell.animate.become(self.bell(cx=1.6, sx=1.15, sy=7.0)),
                    run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(bell.animate.become(self.bell(cx=0.0, sx=2.0, sy=4.025)),
                    run_time=1.5, rate_func=ease_in_out_sine)
        seal = self.seal([5.5, 1.9, 0], r=0.4); self.fade_in(seal)
        area_lab = place(self.label("total area 1", color=PASTEL_GREEN, size=23), 5.5, 1.15)
        eqm = eq(r"\phi(0)=0.3989\ \text{(height, not probability)}",
                 size=40, color=GOLD)
        cross = place(self.token("X", CORAL, r=0.34, size=20), 4.35, -2.55)
        self.sway([bell], run_time=1.2, dy=0.05)
        self.fade_out(sign, head, ax, bell, seal, area_lab, eqm, cross); self.end_beat()

        # B04 standardise + tail shade
        self.start_beat(beat["B04"])
        sign = self.signpost("STANDARDISE · SHADE")
        head = self.header("Distance, in sigma units")
        ax = axis()
        bell = self.bell()
        self.play_t(Create(bell), run_time=1.4, rate_func=ease_in_out_sine)
        sh = self.shade(1.625, 3.6)
        self.fade_in(sh)
        marker = DashedLine([1.625*1.55, -1.55, 0], [1.625*1.55, 0.35, 0],
                            color=GOLD, stroke_width=4)
        self.fade_in(marker)
        lab78 = place(self.label("78 marks", color=GOLD, size=23), 2.52, 0.75)
        tail = place(self.chip("tail 0.0521", CORAL, w=3.6, h=0.85, size=24), 4.55, 1.75)
        below = place(self.chip("below 0.9479", PASTEL_GREEN, w=3.9, h=0.85, size=24), -3.9, 1.75)
        eqm = eq(r"z=\frac{78-65}{8}=1.625,\quad P(Z>1.625)=0.0521", size=44)
        self.pulse([tail, below], run_time=1.2, factor=1.07)
        self.sway([bell, sh], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, bell, sh, marker, lab78, tail, below, eqm); self.end_beat()

        # B05 empirical bands + symmetry mirror
        self.start_beat(beat["B05"])
        sign = self.signpost("EMPIRICAL RULE")
        head = self.header("Bands widen, tails mirror")
        ax = axis()
        bell = self.bell()
        self.play_t(Create(bell), run_time=1.3, rate_func=ease_in_out_sine)
        bands = []
        for k, col, pct in [(1, PASTEL_GREEN, "68.27%"), (2, GOLD, "95.45%"),
                            (3, PASTEL_PURPLE, "99.73%")]:
            sh = self.shade(-k, k, color=col, opacity=0.30)
            self.fade_in(sh, run_time=0.8); bands.append(sh)
            lab_pos = {1: (0, 1.15), 2: (-4.75, -1.0), 3: (4.75, -1.0)}[k]
            lab = place(self.label(pct, color=col, size=25), *lab_pos)
            bands.append(lab)
        left = self.shade(-3.6, -1.96, color=CORAL, opacity=0.65)
        self.fade_in(left, run_time=0.7)
        right = self.shade(1.96, 3.6, color=CORAL, opacity=0.65)
        self.play_t(left.animate.become(right), run_time=1.4,
                    rate_func=ease_in_out_sine)
        self.bring_to_front(*[m for m in bands[1::2]])
        eqm = eq(r"\Phi(-z)=1-\Phi(z)", size=46, color=CYAN)
        self.pulse([eqm], run_time=1.0)
        self.fade_out(sign, head, ax, bell, left, eqm, *bands); self.end_beat()

        # B06 quantile backwards
        self.start_beat(beat["B06"])
        sign = self.signpost("QUANTILE · BACKWARDS")
        head = self.header("Shade first, cutoff follows")
        ax = axis()
        bell = self.bell()
        self.play_t(Create(bell), run_time=1.3, rate_func=ease_in_out_sine)
        sh = self.shade(-3.6, -1.0, color=PASTEL_GREEN, opacity=0.45)
        self.fade_in(sh, run_time=0.8)
        self.play_t(sh.animate.become(
            self.shade(-3.6, 1.2816, color=PASTEL_GREEN, opacity=0.45)),
            run_time=1.8, rate_func=ease_in_out_sine)
        marker = DashedLine([1.2816*1.55, -1.55, 0], [1.2816*1.55, 0.9, 0],
                            color=GOLD, stroke_width=4)
        self.fade_in(marker)
        cut = place(self.chip("90% below: 75.25", GOLD, w=4.6, h=0.85, size=24), 3.6, 1.85)
        trap = place(self.chip("bottom decile 54.75", CORAL, w=4.9, h=0.8, size=23), -3.7, 1.85)
        cross = cross_out(trap)
        eqm = eq(r"x_{0.90}=65+8(1.2816)=75.25", size=46)
        self.pulse([cut, eqm], run_time=1.1)
        self.fade_out(sign, head, ax, bell, sh, marker, cut, trap, cross, eqm); self.end_beat()

        # B07 bolts + returns transfers
        self.start_beat(beat["B07"])
        sign = self.signpost("TRANSFER · ILLUSTRATIVE")
        head = self.header("Same shading, shakier tail")
        ax = axis(base=-1.35)
        bell = self.bell(base=-1.35, sx=1.3, sy=4.6)
        self.play_t(Create(bell), run_time=1.3, rate_func=ease_in_out_sine)
        win = Rectangle(width=4*1.3, height=2.6, stroke_color=PASTEL_GREEN,
                        stroke_width=4, fill_color=PASTEL_GREEN, fill_opacity=0.07)
        win.move_to([0, -0.05, 0]); self.fade_in(win)
        tails = [self.shade(-3.6, -2, base=-1.35, sx=1.3, sy=4.6),
                 self.shade(2, 3.6, base=-1.35, sx=1.3, sy=4.6)]
        for t in tails: self.fade_in(t, run_time=0.6)
        bolt = place(self.chip("bolts out 0.0455 · 1 in 22", CORAL, w=6.2, h=0.85, size=24), 0, 2.05)
        self.pulse([bolt], run_time=1.0)
        self.fade_out(win, bolt, bell, *tails, run_time=0.6)
        bell = self.bell(base=-1.35, sx=1.3, sy=4.6)
        self.play_t(Create(bell), run_time=1.0, rate_func=ease_in_out_sine)
        lose = self.shade(-3.6, -0.5, base=-1.35, sx=1.3, sy=4.6, color=GOLD)
        self.fade_in(lose)
        ghost = self.bell(base=-1.35, sx=1.85, sy=3.2, color=CORAL, width=4)
        ghost.set_stroke(opacity=0.55); self.add(ghost)
        self.play_t(ghost.animate.set_stroke(opacity=0.95), run_time=0.9, rate_func=smooth)
        ret = place(self.chip("losing year 0.3085 · heavy tails!", GOLD, w=7.0, h=0.85, size=24), 0, 2.05)
        eqm = eq(r"P(R<0)=\Phi(-0.5)=0.3085", y=-2.45, size=44, color=CYAN)
        self.pulse([ret], run_time=1.0)
        self.fade_out(sign, head, ax, bell, lose, ghost, ret, eqm); self.end_beat()

        # B08 two tests morph to one z scale
        self.start_beat(beat["B08"])
        sign = self.signpost("SYNTHETIC · INVENTED TESTS")
        head = self.header("Two rulers, one z scale")
        ax = axis()
        b1 = self.bell(cx=-3.3, sx=0.72, sy=4.6, color=PASTEL_BLUE)
        b2 = self.bell(cx=3.3, sx=0.72, sy=4.6, color=PASTEL_PEACH)
        self.play_t(Create(b1), Create(b2), run_time=1.4, rate_func=ease_in_out_sine)
        mei = place(self.token("Mei", GOLD, r=0.52, size=19), -3.3+1.2*0.72, 0.15)
        jun = place(self.token("Jun", PASTEL_GREEN, r=0.52, size=19), 3.3+0.9*0.72, 0.15)
        lab1 = place(self.label("Test A: 620", color=PASTEL_BLUE, size=23), -3.3, 1.95)
        lab2 = place(self.label("Test B: 79", color=PASTEL_PEACH, size=23), 3.3, 1.95)
        target = self.bell(sx=1.35, sy=4.6)
        self.play_t(b1.animate.become(target), b2.animate.become(
            self.bell(sx=1.35, sy=4.6, color=PASTEL_PEACH)),
            mei.animate.move_to([1.2*1.35+0.35, 0.25, 0]),
            jun.animate.move_to([0.9*1.35-0.55, -0.8, 0]),
            run_time=1.9, rate_func=ease_in_out_sine)
        self.fade_out(b2, lab1, lab2, run_time=0.5)
        c1 = place(self.chip("Mei z=1.20 · 0.8849", GOLD, w=5.2, h=0.85, size=24), -3.4, 2.0)
        c2 = place(self.chip("Jun z=0.90 · 0.8159", PASTEL_GREEN, w=5.2, h=0.85, size=24), 3.4, 2.0)
        eqm = eq(r"\Phi(1.20)=0.8849>\Phi(0.90)=0.8159", size=44, color=GOLD)
        self.pulse([c1], run_time=1.0)
        self.fade_out(sign, head, ax, b1, mei, jun, c1, c2, eqm); self.end_beat()

        # B09 binomial bars + curve + half bar
        self.start_beat(beat["B09"])
        sign = self.signpost("BINOMIAL · CONTINUITY")
        head = self.header("Bar 60 owns its half")
        base = -1.6
        ax = axis(base=base)
        probs = v["binomial"]["bar_probs"]
        def bx(k): return -5.7 + (k - 35) * 0.38
        bars, seeds = [], []
        for i, p in enumerate(probs):
            h = max(p * 38, 0.04)
            r = Rectangle(width=0.34, height=h, fill_color=PASTEL_BLUE,
                          fill_opacity=0.85, stroke_width=0)
            r.move_to([bx(35+i), base+h/2, 0]); bars.append(r)
            s = Rectangle(width=0.34, height=0.04, fill_color=PASTEL_BLUE,
                          fill_opacity=0.85, stroke_width=0)
            s.move_to([bx(35+i), base+0.02, 0]); self.add(s); seeds.append(s)
        self.play_t(*[s.animate.become(b) for s, b in zip(seeds, bars)],
                    run_time=1.8, rate_func=ease_out_cubic)
        curve_pts = [[bx(50) + z*5*0.38, base + phi(z)/5*38, 0]
                     for z in [(-3.2 + 6.4*i/64) for i in range(65)]]
        curve = VMobject(color=CORAL, stroke_width=5)
        curve.set_points_smoothly(curve_pts)
        self.play_t(Create(curve), run_time=1.5, rate_func=ease_in_out_sine)
        tail_pts = [[bx(59.5), base, 0]] + \
            [[bx(50) + z*5*0.38, base + phi(z)/5*38, 0]
             for z in [(1.9 + 1.3*i/26) for i in range(27)]] + \
            [[bx(50) + 3.2*5*0.38, base, 0]]
        tail_sh = Polygon(*tail_pts, fill_color=CORAL, fill_opacity=0.45,
                          stroke_width=0)
        self.fade_in(tail_sh)
        hl = Rectangle(width=0.42, height=probs[25]*38+0.22, stroke_color=GOLD,
                       stroke_width=5, fill_color=GOLD, fill_opacity=0.04)
        hl.move_to([bx(60), base+(probs[25]*38+0.22)/2-0.08, 0])
        self.fade_in(hl)
        edge = DashedLine([bx(59.5), base, 0], [bx(59.5), 1.7, 0],
                          color=GOLD, stroke_width=4)
        self.fade_in(edge)
        lab = place(self.label("59.5", color=GOLD, size=25), bx(59.5)-0.15, 2.05)
        lab60 = place(self.label("60", color=TEXT_MUTED, size=23), bx(60), base-0.38)
        eqm = eq(r"P(X\geq 60)\approx P(Y>59.5),\quad Y\sim N(50,5^{2})",
                 y=-2.6, size=42)
        self.pulse([hl, lab], run_time=1.1)
        self.fade_out(sign, head, ax, curve, tail_sh, hl, edge, lab, lab60, eqm, *seeds); self.end_beat()

        # B10 exact / corrected / uncorrected
        self.start_beat(beat["B10"])
        sign = self.signpost("EXACT · CORRECTED · NOT")
        head = self.header("Half a bar, real difference")
        ax = axis(base=-1.35)
        items = [("exact", 0.0284, PASTEL_GREEN, -4.2),
                 ("corrected", 0.0287, GOLD, 0.0),
                 ("uncorrected", 0.0228, CORAL, 4.2)]
        mobs = []
        for name, val, col, x in items:
            h = val * 95
            r = Rectangle(width=1.7, height=h, fill_color=col, fill_opacity=0.9,
                          stroke_width=0)
            seed = Rectangle(width=1.7, height=0.05, fill_color=col,
                             fill_opacity=0.9, stroke_width=0)
            seed.move_to([x, -1.32, 0]); self.add(seed); mobs.append(seed)
            r.move_to([x, -1.35+h/2, 0])
            self.play_t(seed.animate.become(r), run_time=0.8, rate_func=ease_out_cubic)
            lab = place(self.label(f"{val:.4f}", color=col, size=27), x, -1.35+h+0.38)
            nam = place(self.label(name, color=TEXT_MUTED, size=23), x, -1.78)
            mobs += [lab, nam]
        skew = place(self.chip("skewed: exact 0.0805 vs approx 0.0938",
                               CORAL, w=8.2, h=0.85, size=24), 0, 2.52)
        eqm = eq(r"1-\Phi(1.9)=0.0287\quad\text{vs}\quad 1-\Phi(2)=0.0228",
                 y=-2.6, size=42, color=CYAN)
        self.pulse([skew], run_time=1.0)
        self.sway(mobs[::3], run_time=1.1, dy=0.04)
        self.fade_out(sign, head, ax, skew, eqm, *mobs); self.end_beat()

        # B11 workflow generic tool
        self.start_beat(beat["B11"])
        sign = self.signpost("WORKFLOW · GENERIC")
        head = self.header("Diagnostics, then direction")
        chat = self.window("chat (simulated)", -3.55, 0.55, w=6.1, h=3.9, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["file: synthetic, -99 missing",
                                 "rows + missing, then model",
                                 "upper tail + cutoff, R/Python"],
                                -6.15, 1.55, size=19, run_time=0.7, dy=0.62)
        console = self.window("console (simulated)", 3.55, 0.55, w=6.1, h=3.9,
                              color=PASTEL_GREEN)
        self.fade_in(console)
        out = self.type_lines(v["workflow"]["output_lines"], 0.95, 1.75,
                              color=PASTEL_GREEN, size=20, run_time=0.6, dy=0.52)
        trap = place(self.chip("pnorm: lower · norm.sf: upper · Excel FALSE = density!",
                               GOLD, w=10.4, h=0.8, size=23), -0.5, -2.45)
        cross = place(self.token("!", CORAL, r=0.34, size=22), 5.35, -2.45)
        seal = self.seal([6.15, -2.45, 0], r=0.34); self.fade_in(seal)
        self.pulse([trap], run_time=1.0)
        self.fade_out(sign, head, chat, console, trap, cross, seal, *lines, *out); self.end_beat()

        # B12 model versus shipped scores
        self.start_beat(beat["B12"])
        sign = self.signpost("MODEL vs DATA")
        head = self.header("Centre matches, spread doubles")
        base = -1.5
        ax = axis(base=base)
        def mx(m): return (m - 70) * 0.16
        pts = [[mx(m), base + phi((m-65)/8)/8*34, 0]
               for m in [35 + i for i in range(71)]]
        bell = VMobject(color=CYAN, stroke_width=5); bell.set_points_smoothly(pts)
        self.play_t(Create(bell), run_time=1.4, rate_func=ease_in_out_sine)
        dots = []
        for s in v["model_data"]["scores"]:
            d = Dot(point=[mx(s), base+0.28, 0], radius=0.13, color=GOLD)
            d.set_opacity(0); self.add(d); dots.append(d)
        self.play_t(*[d.animate.set_opacity(1).shift(UP*0.25) for d in dots],
                    run_time=1.2, rate_func=ease_out_bounce)
        c_mu = place(self.chip("centre 65 vs 64.67", CYAN, w=5.0, h=0.8, size=23), -3.6, 2.15)
        c_sd = place(self.chip("spread 8 vs 15.85", CORAL, w=5.0, h=0.8, size=23), 3.6, 2.15)
        c_mid = place(self.chip("middle 68.3% vs 41.7%", GOLD, w=5.6, h=0.8, size=23), -3.6, 1.15)
        c_tail = place(self.chip("above 78: 5.2% vs 16.7%", CORAL, w=5.9, h=0.8, size=23), 3.6, 1.15)
        syn = place(self.label("synthetic scores", color=GOLD, size=20), -5.15, -2.5)
        eqm = eq(r"s/\sigma = 15.85/8 \approx 1.98", y=-2.5, size=44)
        self.pulse([c_sd, c_tail], run_time=1.1)
        self.sway(dots, run_time=1.6, dy=0.09)
        self.pulse([c_mid, eqm], run_time=1.1, factor=1.07)
        self.fade_out(sign, head, ax, bell, c_mu, c_sd, c_mid, c_tail, syn, eqm, *dots); self.end_beat()

        # B13 QQ plot bend
        self.start_beat(beat["B13"])
        sign = self.signpost("QQ PLOT · SHAPE CHECK")
        head = self.header("Points bend off diagonal")
        def qx(t): return t * 2.3
        def qy(s): return -0.35 + s * 1.12
        xax = axis(base=qy(-1.8), x0=qx(-2), x1=qx(2))
        yax = Line([qx(-2), qy(-1.8), 0], [qx(-2), qy(2.4), 0],
                   color=TEXT_MUTED, stroke_width=3)
        self.fade_in(yax, run_time=0.5)
        diag = DashedLine([qx(-1.8), qy(-1.8), 0], [qx(2.1), qy(2.1), 0],
                          color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(diag), run_time=1.1, rate_func=ease_in_out_sine)
        dots = []
        for theo, sz in v["qq"]["points"]:
            d = Dot(point=[qx(theo), qy(sz), 0], radius=0.14, color=CYAN)
            d.set_opacity(0); self.add(d); dots.append(d)
        for i in range(0, 12, 4):
            self.play_t(*[d.animate.set_opacity(1) for d in dots[i:i+4]],
                        run_time=0.75, rate_func=ease_out_bounce)
        top = dots[-1]
        self.play_t(top.animate.set_color(GOLD).scale(1.5), run_time=0.7,
                    rate_func=ease_in_out_sine)
        lab = place(self.chip("98: z=2.10 vs theo 1.73", GOLD, w=5.4, h=0.8, size=23), -3.3, 2.4)
        note = place(self.label("straight = compatible, not proven",
                                color=PASTEL_GREEN, size=23), -3.2, -2.6)
        xlab = place(self.label("theoretical quantile", color=TEXT_MUTED, size=20), 2.6, qy(-1.8)-0.4)
        self.pulse([lab], run_time=1.0)
        self.fade_out(sign, head, xax, yax, diag, lab, note, xlab, *dots); self.end_beat()

        # B14 C.R.O.S.S. audit of hook
        self.start_beat(beat["B14"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Fifty was the mean")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.25, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        eqm = eq(r"\operatorname{Var}=100(0.5)(0.5)=25,\quad \operatorname{SD}=5",
                 y=1.15, size=38, color=PASTEL_GREEN, x=-2.75)
        bad = place(self.chip("SD 50 · tail 0.42", CORAL, w=4.4, h=0.9, size=25), 3.7, 1.15)
        cross1 = cross_out(bad)
        good = place(self.chip("corrected 0.0287 · exact 0.0284",
                               PASTEL_GREEN, w=7.4, h=0.9, size=25), 0, -0.55)
        seal = self.seal([4.4, -0.55, 0], r=0.42); self.fade_in(seal)
        claim = place(self.chip("exact for large n", CORAL, w=4.6, h=0.8, size=24), 0, -1.85)
        cross2 = cross_out(claim)
        self.pulse([good], run_time=1.1)
        self.fade_out(sign, head, eqm, bad, cross1, good, seal, claim, cross2, *rail); self.end_beat()

        # B15 harder unanswered EXTENSION (sigma doubled, area preserved)
        self.start_beat(beat["B15"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Double sigma, predict first")
        ax = axis()
        bell = self.bell(sx=1.15, sy=7.0)
        self.play_t(Create(bell), run_time=1.3, rate_func=ease_in_out_sine)
        sh = self.shade(1.625, 3.6, sx=1.15, sy=7.0)
        self.fade_in(sh)
        mark = DashedLine([1.625*1.15, -1.55, 0], [1.625*1.15, 0.6, 0],
                          color=GOLD, stroke_width=4)
        self.fade_in(mark)
        lab = place(self.label("78 fixed", color=GOLD, size=23), 1.87, 1.0)
        sig = place(self.chip("sigma 8 → 16", CYAN, w=3.8, h=0.85, size=25), -4.2, 2.0)
        self.play_t(bell.animate.become(self.bell(sx=2.3, sy=3.5)),
                    sh.animate.become(self.shade(0.8125, 3.6, sx=2.3, sy=3.5)),
                    run_time=2.0, rate_func=ease_in_out_sine)
        chips = [place(self.chip(t, c, w=3.2, h=0.85, size=25), -4.2+4.2*i, -2.55)
                 for i, (t, c) in enumerate([("tail grows ?", PASTEL_GREEN),
                                             ("tail shrinks ?", CORAL),
                                             ("tail stays ?", GOLD)])]
        q = place(self.token("?", GOLD, r=0.55, size=26), 5.8, 2.0)
        self.pulse(chips + [q], run_time=1.2, factor=1.07)
        self.fade_out(sign, head, ax, bell, sh, mark, lab, sig, q, *chips); self.end_beat()

        # B16 takeaway
        self.start_beat(beat["B16"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Ruler moves, shape decides")
        ax = axis(base=-0.95)
        bell = self.bell(base=-0.95, sx=1.35, sy=4.6)
        self.play_t(Create(bell), run_time=1.3, rate_func=ease_in_out_sine)
        sh = self.shade(1.2816, 3.6, base=-0.95, sx=1.35, sy=4.6)
        self.fade_in(sh)
        eqm = eq(r"z=\frac{x-\mu}{\sigma}", y=-2.0, size=48)
        rule = Line([-3.4, -2.85, 0], [-3.4, -2.85, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.85, 0], [3.4, -2.85, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        self.pulse([eqm], run_time=1.1)
        self.sway([bell, sh], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, ax, bell, sh, eqm, rule); self.end_beat()

        # B17 credits
        self.start_beat(beat["B17"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.25, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -0.95, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.45, 0])
        # IMS attribution (deck F87): B08 two-tests item is adapted, not original
        credit = [self.label(s, color=TEXT_MUTED, size=19) for s in (
            "Two tests adapted from Introduction to",
            "Modern Statistics (IMS2), Ch. 13, CC BY-SA 3.0",
            "Çetinkaya-Rundel & Hardin, OpenIntro —",
            "adaptation shared under the same licence")]
        for i, m in enumerate(credit): m.move_to([0, -2.05 - 0.4 * i, 0])
        for m in (logo, line1, line2, line3, *credit): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), line1.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1),
                    *[m.animate.set_opacity(1) for m in credit], run_time=0.9, rate_func=smooth)
        self.wait_t(1.6)
        self.fade_out(logo, line1, line2, line3, *credit, run_time=0.9); self.end_beat()
