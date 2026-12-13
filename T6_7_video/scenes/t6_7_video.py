import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - closeness to the exact answer proves nothing; audit
# code against fingerprints and judge the gap in Monte Carlo SE units.
# Deck examples only; B17 at-least-five EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T6_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    # Rescaled 2026-12-13 S2 fix: each beat's animation now fills its
    # narration (underfilled beats stretched + hold_motion highlight
    # before fade; overfilled B05/B06/B08/B11/B16/B18 sped up to fit),
    # so end_beat never waits on a blank canvas.
    TIME_SCALES = {'B01':1.428,'B02':1.475,'B03':1.665,'B04':1.337,'B05':1.229,
                   'B06':1.321,'B07':1.325,'B08':1.341,'B09':1.618,'B10':1.422,
                   'B11':1.210,'B12':1.278,'B13':1.413,'B14':1.456,'B15':1.621,
                   'B16':1.204,'B17':1.445,'B18':1.390}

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
    def fade_out(self, *mobs, run_time=0.4):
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
    def hold_motion(self, mobs, dy=0.05):
        """Purposeful highlight motion filling the beat until just
        before the closing fade, so narration never plays over a
        blank/static canvas. Adaptive: reads actual elapsed beat
        time, so rounding/scale drift cannot create a blank tail."""
        mobs = [m for m in mobs if m is not None]
        if not mobs:
            return
        dur = float(self.beats[self._beat_i]["duration_s"])
        cycle = 0
        while True:
            rem = dur - (self.time - self._beat_start_time)
            budget = rem - 0.4 * self._scale - 0.08  # closing fade + margin
            if budget <= 0.12:
                break
            step = min(budget, 1.5)
            nominal = step / self._scale
            if cycle % 2 == 0:
                self.pulse(mobs, run_time=nominal, factor=1.06)
            else:
                self.sway(mobs, run_time=nominal, dy=dy)
            cycle += 1
    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42,
                                 fill_color="#e9ebf5", fill_opacity=0.94,
                                 stroke_width=0)
        return VGroup(plate)
    def header(self, text, color=CYAN, size=32, y=3.38, x=1.55):
        h = self.label(text, color=color, size=size)
        self.slide_in(h, [x, y, 0], run_time=0.65)
        return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-4.55, -6.55 + s.width / 2), 3.38, 0],
                      run_time=0.6)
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

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        COLS = [PASTEL_BLUE, CYAN, PASTEL_GREEN, GOLD, PASTEL_PEACH]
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
        def dot_grid(cx, cy, cols, rows, dx, dy, lit, r=0.09):
            dots = []
            for i in range(cols * rows):
                d = Dot(radius=r, color=GOLD if i in lit else SURFACE)
                d.move_to([cx + (i % cols - (cols - 1) / 2) * dx,
                           cy + ((rows - 1) / 2 - i // cols) * dy, 0])
                d.set_opacity(0); self.add(d); dots.append(d)
            return dots

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Close Is Not Correct", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.7 · Copilot lab: rare-event risk by simulation", color=TEXT_MUTED, size=24); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative flawed answer
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · INVENTED")
        head = self.header("Exactly, safely, seedless?", x=2.35)
        c1 = place(self.chip("B=1000: phat = 0.019", GOLD, w=4.6, h=0.95, size=26), -3.1, 1.85)
        c2 = place(self.chip("1.9% exactly", CORAL, w=4.6, h=0.95, size=26), 3.1, 1.85)
        c3 = place(self.chip("estimate below invented 2% line", CORAL, w=7.4, h=0.95, size=24), 0, 0.65)
        cross = cross_out(c3)
        note = place(self.label("no seed · no code · true risk unknown", color=TEXT_MUTED, size=24), 0, -0.55)
        q = place(self.token("proof?", GOLD, r=0.62, size=19), 0, -1.75)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([c3, note], run_time=1.5, dy=0.06)
        self.pulse([q], run_time=1.1)
        self.hold_motion([q, c1, c2])
        self.fade_out(sign, head, c1, c2, c3, cross, note, q); self.end_beat()

        # B02 predict rare per batch
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT · SYNTHETIC")
        head = self.header("Rare per item, rare per batch?", x=2.2)
        dots = dot_grid(0, 1.15, 20, 4, 0.52, 0.52, lit={7, 33, 58, 71})
        self.play_t(*[d.animate.set_opacity(1) for d in dots], run_time=1.2, rate_func=smooth)
        lab = place(self.label("1000 items · each chance 0.001 · gold = event", color=CYAN, size=23), 0, -0.15)
        chips = []
        for i, (txt, col) in enumerate([("million-to-one?", PASTEL_BLUE),
                                        ("a few percent?", GOLD),
                                        ("better than even?", CORAL)]):
            c = place(self.chip(txt, col, w=3.9, h=0.9, size=24), -4.3+4.3*i, -1.45)
            chips.append(c)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway(dots, run_time=1.5, dy=0.05)
        self.hold_motion(chips)
        self.fade_out(sign, head, lab, *dots, *chips); self.end_beat()

        # B03 synthetic model
        self.start_beat(beat["B03"])
        sign = self.signpost("SYNTHETIC MODEL")
        head = self.header("One expected event per batch", x=2.1)
        dots = dot_grid(-3.6, 0.85, 10, 10, 0.42, 0.36, lit={23, 67})
        self.play_t(*[d.animate.set_opacity(1) for d in dots], run_time=1.2, rate_func=smooth)
        lab = place(self.label("one batch, scaled down", color=TEXT_MUTED, size=22), -3.6, -1.55)
        rows = []
        for i, (txt, col) in enumerate([("n = 1000 items", CYAN),
                                        ("p = 0.001 each", GOLD),
                                        ("independent items", PASTEL_GREEN)]):
            c = place(self.chip(txt, col, w=4.6, h=0.9, size=25), 3.3, 1.95-1.2*i)
            rows.append(c)
        eqm = eq(r"X\sim\mathrm{Binomial}(1000,0.001),\quad E(X)=1",
                 y=-2.35, size=42, color=PASTEL_GREEN, x=0.85)
        self.pulse(rows, run_time=1.3, factor=1.05)
        self.sway(dots, run_time=1.5, dy=0.04)
        self.hold_motion(rows + [eqm])
        self.fade_out(sign, head, lab, eqm, *dots, *rows); self.end_beat()

        # B04 exact referee bars
        self.start_beat(beat["B04"])
        sign = self.signpost("EXACT REFEREE FIRST")
        head = self.header("Subtract zero through three", x=2.35)
        terms = v["model"]["terms"]; exact = v["model"]["exact"]
        probs = terms + [exact]; names = ["0", "1", "2", "3", "4+"]
        base = -1.25; scale = 2.9 / max(probs)
        bars = []; labs = []
        for i, (pr, nm) in enumerate(zip(probs, names)):
            col = CORAL if i == 4 else PASTEL_BLUE
            h = pr * scale
            seed_r = Rectangle(width=1.25, height=0.03, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            seed_r.move_to([-4.6+2.3*i, base+0.015, 0]); self.add(seed_r); bars.append(seed_r)
            target = Rectangle(width=1.25, height=max(h, 0.03), fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([-4.6+2.3*i, base+max(h, 0.03)/2, 0])
            seed_r._target = target
            t = self.label(nm, color=TEXT_MUTED, size=22)
            t.move_to([-4.6+2.3*i, base-0.35, 0]); t.set_opacity(0); self.add(t); labs.append(t)
            val = self.label(f"{pr:.4f}" if i < 4 else "0.01893",
                             color=CORAL if i == 4 else CYAN, size=21)
            val.move_to([-4.6+2.3*i, base+max(h, 0.03)+0.32, 0])
            val.set_opacity(0); self.add(val); labs.append(val)
        for b in bars:
            self.play_t(b.animate.become(b._target),
                        run_time=0.28, rate_func=ease_out_cubic)
        self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.6, rate_func=smooth)
        note = place(self.label("events k · bar areas sum to 1", color=TEXT_MUTED, size=22), 0, 2.55)
        eqm = eq(r"P(X\ge4)=1-\sum_{k=0}^{3}\binom{1000}{k}(0.001)^k(0.999)^{1000-k}\approx0.01893",
                 y=-2.35, size=34)
        self.pulse([bars[4], eqm], run_time=1.2)
        self.sway(bars, run_time=1.2, dy=0.03)
        self.hold_motion([bars[4], eqm])
        self.fade_out(sign, head, note, eqm, *bars, *labs); self.end_beat()

        # B05 Poisson approximation separate
        self.start_beat(beat["B05"])
        sign = self.signpost("APPROXIMATION ≠ NOISE")
        head = self.header("Poisson shortcut, kept separate", x=2.35)
        def ax_x(val): return -5.4 + (val - 0.016) / 0.006 * 10.8
        axis = Line([-5.6, 0.9, 0], [5.6, 0.9, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis, run_time=0.5)
        exact_m = Dot(radius=0.16, color=PASTEL_GREEN).move_to([ax_x(0.01893), 0.9, 0])
        pois_m = Dot(radius=0.16, color=GOLD).move_to([ax_x(0.01899), 0.9, 0])
        self.fade_in(exact_m); self.fade_in(pois_m)
        l1 = place(self.label("exact 0.01893", color=PASTEL_GREEN, size=24), ax_x(0.01893)-1.95, 1.8)
        l2 = place(self.label("Poisson 0.01899", color=GOLD, size=24), ax_x(0.01899)+1.95, 1.3)
        gap = Line([ax_x(0.01893), 0.45, 0], [ax_x(0.01893), 0.45, 0], color=CORAL, stroke_width=7)
        self.add(gap)
        self.play_t(gap.animate.become(Line([ax_x(0.01893), 0.45, 0], [ax_x(0.01899), 0.45, 0],
                    color=CORAL, stroke_width=7)), run_time=1.0, rate_func=ease_out_cubic)
        glab = place(self.label("gap 0.000061", color=CORAL, size=23), 0.4, 0.02)
        c1 = place(self.chip("approximation error", GOLD, w=4.8, h=0.9, size=24), -3.1, -1.25)
        c2 = place(self.chip("Monte Carlo error", CYAN, w=4.8, h=0.9, size=24), 3.1, -1.25)
        note = place(self.label("axis zoomed 0.016 to 0.022", color=TEXT_MUTED, size=21), 0, -2.2)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([exact_m, pois_m], run_time=1.3, dy=0.05)
        self.hold_motion([c1, c2, glab])
        self.fade_out(sign, head, axis, exact_m, pois_m, l1, l2, gap, glab, c1, c2, note); self.end_beat()

        # B06 design B for relative SE
        self.start_beat(beat["B06"])
        sign = self.signpost("DESIGN BEFORE RUNNING")
        head = self.header("Precision chosen in advance", x=2.35)
        seed = place(self.chip("seed 6707 · B = 100000", CYAN, w=5.6, h=0.95, size=26), -2.6, 2.05)
        seal = self.seal([1.35, 2.05, 0], r=0.42); self.fade_in(seal)
        bar1 = Rectangle(width=5.0, height=0.6, fill_color=CORAL, fill_opacity=0.92,
                         stroke_width=0).move_to([-3.3, 0.75, 0]); self.fade_in(bar1)
        lab1 = place(self.label("B=1000: 23% relative SE", color=CORAL, size=23), 2.6, 0.75)
        bar2 = Rectangle(width=5.0, height=0.6, fill_color=PASTEL_GREEN, fill_opacity=0.92,
                         stroke_width=0).move_to([-3.3, -0.55, 0]); self.fade_in(bar2)
        self.play_t(bar2.animate.become(Rectangle(width=0.5, height=0.6,
                    fill_color=PASTEL_GREEN, fill_opacity=0.92, stroke_width=0)
                    .move_to([-5.55, -0.55, 0])), run_time=1.5, rate_func=ease_in_out_sine)
        lab2 = place(self.label("B=100000: 2.3% relative SE", color=PASTEL_GREEN, size=23), 0.9, -0.55)
        eqm = eq(r"\dfrac{\mathrm{SE}}{p}\approx0.023", y=-2.0, size=44, color=GOLD)
        self.pulse([seed, eqm], run_time=1.2)
        self.sway([bar1], run_time=1.3, dy=0.04)
        self.hold_motion([seed, eqm])
        self.fade_out(sign, head, seed, seal, bar1, bar2, lab1, lab2, eqm); self.end_beat()

        # B07 fingerprints
        self.start_beat(beat["B07"])
        sign = self.signpost("FINGERPRINTS")
        head = self.header("Wrong code betrays itself")
        rows = []
        for i, (txt, col) in enumerate([("intended  X >= 4 : 0.01893", PASTEL_GREEN),
                                        ("off by one  X >= 3 : 0.08021", CORAL),
                                        ("strict  X > 4 : 0.00364", GOLD)]):
            c = place(self.chip(txt, col, w=7.4, h=0.95, size=26), -1.4, 1.95-1.3*i)
            rows.append(c)
        seal = self.seal([3.35, 1.95, 0], r=0.42); self.fade_in(seal)
        cross1 = cross_out(rows[1]); cross2 = cross_out(rows[2])
        note = place(self.label("compute referees first, then compare", color=CYAN, size=24), 0, -2.15)
        self.pulse(rows, run_time=1.3, factor=1.04)
        self.sway(rows, run_time=1.4, dy=0.05)
        self.hold_motion([rows[0], seal, note])
        self.fade_out(sign, head, seal, cross1, cross2, note, *rows); self.end_beat()

        # B08 dangerous same-mean model
        self.start_beat(beat["B08"])
        sign = self.signpost("DANGEROUS ROW")
        head = self.header("Same mean, wrong model", x=2.2)
        c1 = place(self.chip("n=1000, p=0.001", PASTEL_GREEN, w=4.8, h=0.95, size=26), -3.1, 2.0)
        c2 = place(self.chip("n=100, p=0.01", CORAL, w=4.8, h=0.95, size=26), 3.1, 2.0)
        mean = place(self.chip("both mean = 1", GOLD, w=4.2, h=0.9, size=25), 0, 0.98)
        def bx(val): return -5.4 + (val - 0.016) / 0.006 * 10.8
        axis = Line([-5.6, -0.35, 0], [5.6, -0.35, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis, run_time=0.5)
        m1 = Dot(radius=0.16, color=PASTEL_GREEN).move_to([bx(0.01893), -0.35, 0]); self.fade_in(m1)
        m2 = Dot(radius=0.16, color=CORAL).move_to([bx(0.01837), -0.35, 0]); self.fade_in(m2)
        l1 = place(self.label("0.01893 intended", color=PASTEL_GREEN, size=22), bx(0.01893)+1.45, 0.15)
        l2 = place(self.label("0.01837 wrong", color=CORAL, size=22), bx(0.01837)-0.7, -1.0)
        code = place(self.chip("rng.binomial(100, 0.01, size=B)", CORAL, w=7.6, h=0.85, size=24), 0, -1.95)
        cross = cross_out(code)
        self.pulse([c2, code], run_time=1.2)
        self.sway([mean], run_time=1.3, dy=0.05)
        self.hold_motion([mean, c1])
        self.fade_out(sign, head, c1, c2, mean, axis, m1, m2, l1, l2, code, cross); self.end_beat()

        # B09 workflow prompt
        self.start_beat(beat["B09"])
        sign = self.signpost("WORKFLOW · SYNTHETIC")
        head = self.header("Prompt like an auditor", x=2.35)
        chat = self.window("chat (simulated)", 0, 0.15, w=9.6, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["synthetic parameters, no real batch",
                                 "pin n, p, threshold, seed, B",
                                 "print hits, phat, Monte Carlo SE",
                                 "state whether you executed it"],
                                -4.35, 1.35, size=22, run_time=0.75, dy=0.68)
        note = place(self.label("unpinned inputs drift silently", color=GOLD, size=24), 0, -2.45)
        self.pulse([note], run_time=1.1)
        self.sway([chat], run_time=1.3, dy=0.04)
        self.hold_motion([note] + lines)
        self.fade_out(sign, head, chat, note, *lines); self.end_beat()

        # B10 code audit three numbers
        self.start_beat(beat["B10"])
        sign = self.signpost("READ THE CODE")
        head = self.header("Three numbers to verify", x=2.2)
        console = self.window("console (simulated)", 0, 1.05, w=11.4, h=2.9, color=PASTEL_GREEN)
        self.fade_in(console)
        lines = self.type_lines(["rng = default_rng(6707)",
                                 "x = rng.binomial(1000, 0.001, size=100000)",
                                 "hits = (x >= 4).sum()"],
                                -5.25, 1.58, color=PASTEL_GREEN, size=21,
                                run_time=0.75, dy=0.56)
        chips = []
        for i, (txt, col) in enumerate([("1000", CYAN), ("0.001", GOLD), (">= 4", CORAL)]):
            t = self.token(txt, col, r=0.52, size=19)
            t.move_to([-3.2+3.2*i, -1.05, 0]); self.add(t)
            self.play_t(t.animate.shift(UP*0.22), run_time=0.45, rate_func=ease_out_bounce)
            chips.append(t)
        c1 = place(self.chip("R: rbinom(B, size, prob)", PASTEL_PURPLE, w=5.4, h=0.85, size=23), -3.0, -2.25)
        c2 = place(self.chip("Python: binomial(n, p, size)", CYAN, w=5.6, h=0.85, size=23), 3.05, -2.25)
        self.pulse(chips, run_time=1.2, factor=1.1)
        self.sway([console], run_time=1.2, dy=0.03)
        self.hold_motion(chips)
        self.fade_out(sign, head, console, c1, c2, *lines, *chips); self.end_beat()

        # B11 seeded run interval
        self.start_beat(beat["B11"])
        sign = self.signpost("RECORDED · SYNTHETIC")
        head = self.header("1851 hits in 100000 batches", x=2.35)
        seed = place(self.chip("seed 6707 · B = 100000", CYAN, w=5.6, h=0.9, size=26), 0, 2.15)
        counter = place(self.chip("hits: 0", GOLD, w=3.8, h=0.9, size=27), 0, 1.05)
        for num in (617, 1234, 1851):
            c = self.chip(f"hits: {num}", GOLD, w=3.8, h=0.9, size=27); c.move_to([0, 1.05, 0])
            self.play_t(counter.animate.become(c), run_time=0.55, rate_func=ease_out_cubic)
        def ix(val): return -5.4 + (val - 0.0165) / 0.0045 * 10.8
        bar = Line([ix(0.01767), -0.55, 0], [ix(0.01767), -0.55, 0], color=CYAN, stroke_width=10)
        self.add(bar)
        self.play_t(bar.animate.become(Line([ix(0.01767), -0.55, 0], [ix(0.01935), -0.55, 0],
                    color=CYAN, stroke_width=10)), run_time=1.2, rate_func=ease_out_cubic)
        est = Dot(radius=0.15, color=GOLD).move_to([ix(0.01851), -0.55, 0]); self.fade_in(est)
        true_m = Dot(radius=0.15, color=PASTEL_GREEN).move_to([ix(0.01893), -0.55, 0]); self.fade_in(true_m)
        lab1 = place(self.label("estimate 0.01851", color=GOLD, size=23), ix(0.01851)-1.15, -1.3)
        lab2 = place(self.label("exact 0.01893 inside", color=PASTEL_GREEN, size=23), ix(0.01893)+1.15, 0.12)
        eqm = eq(r"\hat p=0.01851,\quad \widehat{\mathrm{SE}}\approx0.00043,\quad (0.01767,\ 0.01935)",
                 y=-2.35, size=40)
        self.pulse([counter, eqm], run_time=1.2)
        self.sway([seed], run_time=1.3, dy=0.05)
        self.hold_motion([counter, eqm])
        self.fade_out(sign, head, seed, counter, bar, est, true_m, lab1, lab2, eqm); self.end_beat()

        # B12 whole distribution bars
        self.start_beat(beat["B12"])
        sign = self.signpost("WHOLE DISTRIBUTION")
        head = self.header("Every bar, not merely tail", x=2.35)
        counts = {int(k): val for k, val in v["run"]["counts"].items()}
        expected = {int(k): val for k, val in v["run"]["expected_counts"].items()}
        base = -1.45; scale = 3.1 / max(counts.values())
        bars = []; labs = []; diamonds = []
        for i, kk in enumerate(range(9)):
            h = counts[kk] * scale
            col = CORAL if kk >= 4 else PASTEL_BLUE
            # true height, no min-height floor (S3 fix): tiny tail bars
            # k>=5 are hairlines at exact scale; seed never taller.
            seed_h = min(0.03, h)
            seed_r = Rectangle(width=0.95, height=seed_h, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            seed_r.move_to([-5.2+1.3*i, base+seed_h/2, 0]); self.add(seed_r); bars.append(seed_r)
            target = Rectangle(width=0.95, height=h, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([-5.2+1.3*i, base+h/2, 0])
            seed_r._target = target
            t = self.label(str(kk), color=TEXT_MUTED, size=21)
            t.move_to([-5.2+1.3*i, base-0.34, 0]); t.set_opacity(0); self.add(t); labs.append(t)
            d = Dot(radius=0.09, color=GOLD).move_to(
                [-5.2+1.3*i, base + expected[kk] * scale, 0])
            d.set_opacity(0); self.add(d); diamonds.append(d)
        for b in bars:
            self.play_t(b.animate.become(b._target),
                        run_time=0.28, rate_func=ease_out_cubic)
        self.play_t(*[t.animate.set_opacity(1) for t in labs + diamonds],
                    run_time=0.6, rate_func=smooth)
        tail = place(self.label("tail k>=4 sums to 1851 hits", color=CORAL, size=23), 3.55, 2.35)
        note = place(self.label("gold dots: exact expected", color=TEXT_MUTED, size=21), -3.55, 2.35)
        eqm = eq(r"\hat p=\dfrac{1851}{100000}=0.01851", y=-2.5, size=40, color=PASTEL_GREEN)
        self.pulse(bars[4:], run_time=1.1)
        self.sway(bars, run_time=1.2, dy=0.03)
        self.hold_motion([eqm, tail])
        self.fade_out(sign, head, tail, note, eqm, *bars, *labs, *diamonds); self.end_beat()

        # B13 discrepancy in SE units
        self.start_beat(beat["B13"])
        sign = self.signpost("SE UNITS")
        head = self.header("Gap measured with a ruler")
        axis = Line([-5.7, 0.75, 0], [5.7, 0.75, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis, run_time=0.5)
        ticks = []
        for zval in range(-3, 4):
            x = zval * 1.75
            tick = Line([x, 0.5, 0], [x, 1.0, 0], color=TEXT_MUTED, stroke_width=3)
            self.add(tick); ticks.append(tick)
            t = self.label(str(zval), color=TEXT_MUTED, size=21)
            t.move_to([x, 0.12, 0]); self.add(t); ticks.append(t)
        exact_m = Dot(radius=0.16, color=PASTEL_GREEN).move_to([0, 0.75, 0]); self.fade_in(exact_m)
        est_m = Dot(radius=0.18, color=GOLD).move_to([-0.98 * 1.75, 0.75, 0]); self.fade_in(est_m)
        l1 = place(self.label("exact", color=PASTEL_GREEN, size=23), 0.6, 1.32)
        l2 = place(self.label("estimate -0.98 SE", color=GOLD, size=23), -0.98 * 1.75 - 0.35, 1.85)
        bracket = Line([-0.98 * 1.75, 1.08, 0], [-0.98 * 1.75, 1.08, 0], color=CORAL, stroke_width=6)
        self.add(bracket)
        self.play_t(bracket.animate.become(Line([-0.98 * 1.75, 1.08, 0], [0, 1.08, 0],
                    color=CORAL, stroke_width=6)), run_time=1.0, rate_func=ease_out_cubic)
        eqm = eq(r"\dfrac{\hat p-p}{\widehat{\mathrm{SE}}}=\dfrac{-0.00042}{0.00043}\approx-0.98",
                 y=-1.35, size=46, color=PASTEL_GREEN)
        note = place(self.label("ordinary wobble, not a bug signal", color=CYAN, size=24), 0, -2.4)
        self.pulse([est_m, eqm], run_time=1.2)
        self.sway([axis], run_time=1.2, dy=0.03)
        self.hold_motion([est_m, eqm])
        self.fade_out(sign, head, axis, exact_m, est_m, l1, l2, bracket, eqm, note, *ticks); self.end_beat()

        # B14 R vs Python same seed
        self.start_beat(beat["B14"])
        sign = self.signpost("RECORDED · VERBATIM")
        head = self.header("Same seed, different streams", x=2.7)
        console = self.window("console (simulated)", 0, 1.15, w=11.6, h=2.7, color=PASTEL_GREEN)
        self.fade_in(console)
        out = self.type_lines(["seed=6707 B=100000 hits=1851 phat=0.01851 MC_SE=0.00043",
                               "seed=6707 B=100000 hits=1906 phat=0.01906 MC_SE=0.00043"],
                              -5.55, 1.65, color=PASTEL_GREEN, size=18, run_time=0.75, dy=0.55)
        c1 = place(self.chip("Python PCG64: 1851", GOLD, w=4.8, h=0.9, size=24), -3.1, -0.85)
        c2 = place(self.chip("R Mersenne-Twister: 1906", PASTEL_PURPLE, w=5.6, h=0.9, size=24), 3.15, -0.85)
        note = place(self.label("both within one SE of exact 0.01893", color=PASTEL_GREEN, size=24), 0, -2.0)
        seal = self.seal([4.15, -2.0, 0], r=0.38); self.fade_in(seal)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([console], run_time=1.2, dy=0.03)
        self.hold_motion([c1, c2, note])
        self.fade_out(sign, head, console, c1, c2, note, seal, *out); self.end_beat()

        # B15 decision order
        self.start_beat(beat["B15"])
        sign = self.signpost("IF IT DISAGREES")
        head = self.header("Investigate in this order", x=2.2)
        steps = []
        for i, (num, txt, col) in enumerate([("1", "reproducibility", CYAN),
                                             ("2", "read code", GOLD),
                                             ("3", "noise last", PASTEL_GREEN)]):
            t = self.token(num, col, r=0.5, size=24)
            t.move_to([-4.3+4.3*i, 1.75, 0]); self.add(t)
            self.play_t(t.animate.shift(DOWN*0.22), run_time=0.5, rate_func=ease_out_bounce)
            steps.append(t)
            c = place(self.chip(txt, col, w=3.9, h=0.9, size=24), -4.3+4.3*i, 0.55)
            steps.append(c)
        hunt = place(self.chip("hunting seeds for agreement", CORAL, w=6.4, h=0.95, size=25), 0, -0.95)
        cross = cross_out(hunt)
        note = place(self.label("beyond ~3 SE: investigate — not proof of a bug", color=CYAN, size=23), 0, -2.1)
        self.pulse(steps[::2], run_time=1.2, factor=1.1)
        self.sway(steps[1::2], run_time=1.3, dy=0.05)
        self.hold_motion(steps[::2] + [note])
        self.fade_out(sign, head, hunt, cross, note, *steps); self.end_beat()

        # B16 CROSS scope wrong p
        self.start_beat(beat["B16"])
        sign = self.signpost("C.R.O.S.S. · SCOPE")
        head = self.header("Wrong p defeats large B", x=2.2)
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.3, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        bar1 = Rectangle(width=0.75, height=0.6, fill_color=PASTEL_GREEN, fill_opacity=0.92,
                         stroke_width=0).move_to([-5.4, 0.95, 0]); self.fade_in(bar1)
        lab1 = place(self.label("p=0.001: 0.01893", color=PASTEL_GREEN, size=23), -2.9, 0.95)
        bar2 = Rectangle(width=0.75, height=0.6, fill_color=CORAL, fill_opacity=0.92,
                         stroke_width=0).move_to([-5.4, -0.15, 0]); self.fade_in(bar2)
        self.play_t(bar2.animate.become(Rectangle(width=5.65, height=0.6,
                    fill_color=CORAL, fill_opacity=0.92, stroke_width=0)
                    .move_to([-2.95, -0.15, 0])), run_time=1.4, rate_func=ease_in_out_sine)
        lab2 = place(self.label("p=0.002: 0.14270", color=CORAL, size=23), 2.6, -0.15)
        c1 = place(self.chip("synthetic model only", GOLD, w=4.8, h=0.9, size=24), -3.1, -1.55)
        c2 = place(self.chip("2% threshold invented", CORAL, w=4.8, h=0.9, size=24), 3.1, -1.55)
        cross = cross_out(c2)
        self.pulse([bar2, c1], run_time=1.2)
        self.sway(rail, run_time=1.2, dy=0.05)
        self.hold_motion([c1, lab2])
        self.fade_out(sign, head, bar1, bar2, lab1, lab2, c1, c2, cross, *rail); self.end_beat()

        # B17 harder unanswered EXTENSION
        self.start_beat(beat["B17"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("At least five instead?", x=2.2)
        c1 = place(self.chip("same n=1000, p=0.001", CYAN, w=5.6, h=0.95, size=25), -2.55, 1.9)
        tok4 = self.token(">=4", PASTEL_GREEN, r=0.58, size=20); tok4.move_to([2.2, 1.9, 0]); self.add(tok4)
        tok5 = self.token(">=5", CORAL, r=0.58, size=20); tok5.move_to([4.3, 1.9, 0]); self.add(tok5)
        self.play_t(tok4.animate.shift(DOWN*0.25), tok5.animate.shift(DOWN*0.25),
                    run_time=0.9, rate_func=ease_in_out_sine)
        chips = []
        for i, (txt, col) in enumerate([("near 0.0036", PASTEL_BLUE),
                                        ("near 0.019", GOLD),
                                        ("near 0.080", CORAL)]):
            c = place(self.chip(txt, col, w=3.9, h=0.95, size=25), -4.3+4.3*i, -0.35)
            chips.append(c)
        q = place(self.token("?", GOLD, r=0.5, size=26), -6.4, 2.45)
        note = place(self.label("defend with fingerprints", color=CYAN, size=24), 0, -1.65)
        self.pulse([*chips, q], run_time=1.3, factor=1.06)
        self.sway([tok4, tok5], run_time=1.3, dy=0.06)
        self.hold_motion(chips + [q])
        self.fade_out(sign, head, c1, tok4, tok5, q, note, *chips); self.end_beat()

        # B18 takeaway
        self.start_beat(beat["B18"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Close is not correct")
        chips = []
        for i, (txt, col) in enumerate([("seed", CYAN), ("B", GOLD),
                                        ("tool", PASTEL_GREEN), ("version", PASTEL_PURPLE)]):
            c = place(self.chip(txt, col, w=2.7, h=0.9, size=25), -4.65+3.1*i, 1.9)
            chips.append(c)
            s = self.seal([-4.65+3.1*i, 1.0, 0], r=0.32); self.fade_in(s, run_time=0.45)
            chips.append(s)
        eqm = eq(r"\hat p\pm1.96\sqrt{\dfrac{\hat p(1-\hat p)}{B}}",
                 y=-0.45, size=50, color=PASTEL_GREEN)
        rule = Line([-3.4, -1.45, 0], [-3.4, -1.45, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -1.45, 0], [3.4, -1.45, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        note = place(self.label("fingerprints audit · SE judges · scope limits", color=GOLD, size=24), 0, -2.25)
        self.pulse([eqm, note], run_time=1.2)
        self.sway(chips[::2], run_time=1.3, dy=0.05)
        self.hold_motion([eqm, note])
        self.fade_out(sign, head, eqm, rule, note, *chips); self.end_beat()

        # B19 credits
        self.start_beat(beat["B19"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.35, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -1.15, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.75, 0])
        for m in (logo, line1, line2, line3): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), line1.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(2.7)
        self.fade_out(logo, line1, line2, line3, run_time=0.4); self.end_beat()
