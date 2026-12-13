import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - estimating sigma makes the denominator random; that
# randomness fattens t tails, skews chi-square/F, forces df+tail discipline.
# Deck examples only; B18 reciprocal-swap EXTENSION unanswered. IMS2-adapted
# waiting-time structure credited B20 + description (CC BY-SA 3.0).
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T7_4_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.42, 'B02': 1.39, 'B03': 1.2, 'B04': 1.52, 'B05': 0.86, 'B06': 1.18, 'B07': 1.58, 'B08': 1.13, 'B09': 1.1, 'B10': 2.15, 'B11': 1.11, 'B12': 1.27, 'B13': 1.39, 'B14': 1.58, 'B15': 1.29, 'B16': 1.42, 'B17': 1.39, 'B18': 1.36, 'B19': 1.08}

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
        """True-geometry density plot from values.json curve arrays.
        curves: [(pts, color, width, dashed)]; shades bounded by curve pts."""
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
        title = self.label("The Denominator Is Random", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 7.4 · t, chi-square and F distributions", color=TEXT_MUTED, size=25); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative AI shortcuts
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · UNVERIFIED")
        head = self.header("Confident shortcuts?", x=2.9)
        c1 = place(self.chip("n = 16, so crit = 1.96", GOLD, w=5.6, h=0.95, size=26), -2.9, 1.8)
        c2 = place(self.chip("chi-square: 10 ± 2√20", CORAL, w=5.6, h=0.95, size=26), 2.9, 1.8)
        c3 = place(self.chip("estimated spread treated as fixed", CORAL, w=7.6, h=0.95, size=24), 0, 0.55)
        cross = cross_out(c3)
        note = place(self.label("both ignore denominator randomness", color=TEXT_MUTED, size=24), 0, -0.6)
        q = place(self.token("really?", GOLD, r=0.62, size=19), 0, -1.8)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([c3, note], run_time=1.5, dy=0.06)
        self.pulse([q], run_time=1.1)
        self.fade_out(sign, head, c1, c2, c3, cross, note, q); self.end_beat()

        # B02 predict tail growth
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Beyond two units: grow or shrink?", x=2.55)
        toks = []
        for i in range(4):
            t = self.token(f"x{i+1}", PASTEL_BLUE, r=0.55, size=20)
            t.move_to([-3.3 + 2.2*i, 1.85, 0]); self.add(t); toks.append(t)
            self.play_t(t.animate.shift(DOWN*0.22), run_time=0.4, rate_func=ease_out_bounce)
        lab = place(self.label("n = 4 estimates sigma · normal tail 0.046", color=CYAN, size=24), 0, 0.55)
        chips = []
        for i, (txt, col) in enumerate([("grow?", GOLD), ("shrink?", PASTEL_BLUE), ("stay put?", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.6, h=0.9, size=25), -4.2+4.2*i, -0.85))
        note = place(self.label("commit before curves appear", color=TEXT_MUTED, size=23), 0, -2.0)
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.sway(toks, run_time=1.4, dy=0.05)
        self.fade_out(sign, head, lab, note, *toks, *chips); self.end_beat()

        # B03 three jobs
        self.start_beat(beat["B03"])
        sign = self.signpost("THREE JOBS")
        head = self.header("One curve per quantity", x=2.6)
        panels = []
        for i, (tex, txt, col) in enumerate([
                (r"t:\ \dfrac{\bar X-\mu}{s/\sqrt{n}}", "standardised mean", CYAN),
                (r"\chi^2_\nu:\ \sum Z_i^2", "squared deviations", GOLD),
                (r"F_{d_1,d_2}:\ \dfrac{U/d_1}{V/d_2}", "variance ratio", PASTEL_PURPLE)]):
            x = -4.35 + 4.35*i
            box = RoundedRectangle(corner_radius=0.2, width=3.9, height=2.5,
                                   fill_color=SURFACE, fill_opacity=0.55,
                                   stroke_color=col, stroke_width=3)
            box.move_to([x, 0.75, 0]); self.fade_in(box); panels.append(box)
            m = MathTex(tex, color=col).scale(0.82); m.move_to([x, 1.25, 0])
            self.fade_in(m); panels.append(m)
            t = place(self.label(txt, color=TEXT_LIGHT, size=23), x, 0.05); panels.append(t)
        df = place(self.chip("df = independent information", PASTEL_GREEN, w=6.2, h=0.9, size=24), 0, -1.55)
        self.pulse(panels[1::3], run_time=1.2, factor=1.06)
        self.sway([df], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, df, *panels); self.end_beat()

        # B04 wobbling denominator
        self.start_beat(beat["B04"])
        sign = self.signpost("THE MECHANISM")
        head = self.header("Normal noise, wobbling denominator", x=2.45)
        num = place(self.chip("Z: ordinary normal noise", CYAN, w=6.4, h=0.95, size=25), 0, 2.0)
        den = place(self.token("s / σ", GOLD, r=0.85, size=24), -3.2, 0.55)
        self.play_t(den.animate.scale(0.72), run_time=0.8, rate_func=ease_in_out_sine)
        c1 = place(self.chip("s underestimates σ", CORAL, w=5.2, h=0.9, size=24), 1.6, 0.85)
        c2 = place(self.chip("|T| inflates", CORAL, w=4.2, h=0.9, size=25), 1.6, -0.35)
        self.play_t(den.animate.scale(1.35), run_time=0.8, rate_func=ease_in_out_sine)
        eqm = eq(r"T=\dfrac{Z}{\sqrt{V/\nu}}=\dfrac{\bar X-\mu}{s/\sqrt{n}}", y=-2.15, size=46)
        self.pulse([num, c2], run_time=1.2)
        self.sway([den], run_time=1.3, dy=0.06)
        self.fade_out(sign, head, num, den, c1, c2, eqm); self.end_beat()

        # B05 true t densities + bounded tail shades
        self.start_beat(beat["B05"])
        sign = self.signpost("TRUE DENSITIES")
        head = self.header("Less information, heavier tails", x=2.45)
        tc = v["curves"]["t"]
        mobs, mx, my = self.plot(
            [(tc["normal"], TEXT_MUTED, 4, True), (tc["t10"], PASTEL_BLUE, 5, False),
             (tc["t3"], GOLD, 6, False), (tc["t1"], CORAL, 5, False)],
            (-4, 4), 0.45, cy=0.35, h=3.3,
            shades=[(tc["normal"], 2, 4, TEXT_MUTED), (tc["normal"], -4, -2, TEXT_MUTED),
                    (tc["t3"], 2, 4, GOLD), (tc["t3"], -4, -2, GOLD)],
            vlines=[(-2, CORAL), (2, CORAL)])
        labs = []
        for txt, col, x, y in [("t1: 0.295", CORAL, -4.9, 2.35), ("t3: 0.139", GOLD, -4.9, 1.8),
                               ("t10: 0.073", PASTEL_BLUE, 4.9, 2.35), ("normal: 0.046", TEXT_MUTED, 4.9, 1.8),
                               ("P(|T| > 2)", TEXT_LIGHT, 0, 2.5), ("-2", CORAL, mx(-2), -1.75),
                               ("2", CORAL, mx(2), -1.75)]:
            labs.append(place(self.label(txt, color=col, size=23), x, y))
        note = place(self.label("shades bounded by curves", color=TEXT_MUTED, size=21), 0, -2.35)
        self.pulse(labs[:4], run_time=1.2, factor=1.06)
        self.fade_out(sign, head, note, *mobs, *labs); self.end_beat()

        # B06 residuals force n-1 (true synthetic peak residuals)
        self.start_beat(beat["B06"])
        sign = self.signpost("SYNTHETIC WAITS")
        head = self.header("Residuals must cancel", x=2.6)
        res = v["waits"]["residuals"]
        items = [(r, GOLD if i == 15 else (PASTEL_BLUE if r >= 0 else CORAL), "", "")
                 for i, r in enumerate(res)]
        bars, labs = self.grow_bars(items, base=0.35, scale=0.62, width=0.42,
                                    gap=0.72, run_time=0.16)
        zero = Line([-5.9, 0.35, 0], [5.9, 0.35, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(zero, run_time=0.45)
        lab = place(self.label("16 peak residuals · last one forced", color=GOLD, size=24), 0, 2.45)
        eqm = eq(r"\sum (X_i-\bar X)=0,\quad \nu=n-1", y=-2.2, size=44, color=PASTEL_GREEN)
        seal = self.seal([5.4, 0.35, 0], r=0.36); self.fade_in(seal)
        zlab = place(self.label("0", color=GOLD, size=22), 5.4, 1.0)
        self.pulse([bars[15], eqm], run_time=1.2)
        self.sway(bars[:8], run_time=1.2, dy=0.03)
        self.fade_out(sign, head, zero, lab, eqm, seal, zlab, *bars, *labs); self.end_beat()

        # B07 quantile ladder true-height bars
        self.start_beat(beat["B07"])
        sign = self.signpost("MORE FREEDOM")
        head = self.header("Cutoff falls toward normal", x=2.55)
        q = v["quantiles_975"]
        items = [(q["1"], CORAL, "ν=1", "12.71"), (q["5"], GOLD, "ν=5", "2.57"),
                 (q["10"], PASTEL_BLUE, "ν=10", "2.23"), (q["30"], CYAN, "ν=30", "2.04"),
                 (q["z"], PASTEL_GREEN, "normal", "1.96")]
        bars, labs = self.grow_bars(items, base=-1.55, scale=0.27, width=1.25, gap=2.35)
        note = place(self.label("97.5 percentile · true bar heights", color=TEXT_MUTED, size=23), 0, 2.5)
        c1 = place(self.chip("ν=30 still ~4% high", GOLD, w=5.4, h=0.85, size=24), 2.9, 1.55)
        self.pulse([bars[0], c1], run_time=1.2)
        self.sway(bars[1:], run_time=1.2, dy=0.03)
        self.fade_out(sign, head, note, c1, *bars, *labs); self.end_beat()

        # B08 chi-square true curves
        self.start_beat(beat["B08"])
        sign = self.signpost("SUM OF SQUARES")
        head = self.header("Chi-square leans rightward", x=2.55)
        cc = v["curves"]["chi2"]
        mobs, mx, my = self.plot(
            [(cc["chi2_2"], CORAL, 5, False), (cc["chi2_5"], GOLD, 5, False),
             (cc["chi2_10"], PASTEL_BLUE, 6, False)],
            (0, 24), 0.55, cy=0.35, h=3.3)
        labs = []
        for txt, col, x, y in [("ν=2, mean 2", CORAL, -4.6, 2.4), ("ν=5, mean 5", GOLD, -1.2, 2.4),
                               ("ν=10, mean 10", PASTEL_BLUE, 3.4, 2.4),
                               ("0", TEXT_MUTED, mx(0), -1.75), ("support x ≥ 0", CYAN, 3.9, -1.75)]:
            labs.append(place(self.label(txt, color=col, size=23), x, y))
        eqm = eq(r"V=Z_1^2+\cdots+Z_\nu^2\sim\chi^2_\nu", y=-2.6, size=40, x=2.6)
        pm = place(self.chip("± language misleads", CORAL, w=5.2, h=0.85, size=24), -3.4, -2.3)
        cross = cross_out(pm)
        self.pulse(labs[:3], run_time=1.2, factor=1.06)
        self.fade_out(sign, head, pm, cross, eqm, *mobs, *labs); self.end_beat()

        # B09 F true curves near one
        self.start_beat(beat["B09"])
        sign = self.signpost("VARIANCE RATIO")
        head = self.header("Centred near, not at, one", x=2.55)
        fc = v["curves"]["f"]
        mobs, mx, my = self.plot(
            [(fc["f_5_10"], GOLD, 5, False), (fc["f_10_30"], PASTEL_BLUE, 6, False)],
            (0, 5), 0.95, cy=0.35, h=3.3, vlines=[(1, TEXT_MUTED)])
        labs = []
        for txt, col, x, y in [("F5,10 mean 1.25", GOLD, -3.6, 2.45),
                               ("F10,30 mean 1.07", PASTEL_BLUE, 3.2, 2.45),
                               ("ratio 1", TEXT_MUTED, mx(1)+0.85, 1.55),
                               ("0", TEXT_MUTED, mx(0), -1.62), ("5", TEXT_MUTED, mx(5), -1.62)]:
            labs.append(place(self.label(txt, color=col, size=23), x, y))
        c1 = place(self.chip("numerator df first", CYAN, w=5.0, h=0.85, size=23), -3.2, -2.40)
        c2 = place(self.chip("denominator df second", PASTEL_PURPLE, w=5.6, h=0.85, size=23), 3.2, -2.40)
        self.pulse(labs[:2], run_time=1.2, factor=1.06)
        self.sway([c1, c2], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, c1, c2, *mobs, *labs); self.end_beat()

        # B10 Cauchy no mean + variance bars
        self.start_beat(beat["B10"])
        sign = self.signpost("MOMENTS CAN FAIL")
        head = self.header("Symmetry does not guarantee a mean", x=2.45)
        c1 = place(self.chip("t1 Cauchy: mean exists?", CORAL, w=6.2, h=0.95, size=25), -2.9, 2.3)
        cross = cross_out(c1)
        note = place(self.label("average never settles", color=CORAL, size=24), 3.4, 2.3)
        tv = v["t_variances"]
        items = [(tv["3"], GOLD, "Var t3", "3.00"), (tv["5"], PASTEL_BLUE, "Var t5", "1.67"),
                 (tv["10"], CYAN, "Var t10", "1.25")]
        bars, labs = self.grow_bars(items, base=-1.7, scale=0.95, width=1.5, gap=3.4)
        self.pulse([c1, note], run_time=1.2)
        self.sway(bars, run_time=1.2, dy=0.03)
        self.fade_out(sign, head, c1, cross, note, *bars, *labs); self.end_beat()

        # B11 critical values: t10 tail shades + lopsided chi-square range
        self.start_beat(beat["B11"])
        sign = self.signpost("CRITICAL VALUES")
        head = self.header("Cutoffs are chosen quantiles", x=2.45)
        tc = v["curves"]["t"]; crit = v["quantiles_975"]["10"]
        mobs, mx, my = self.plot(
            [(tc["t10"], PASTEL_BLUE, 6, False)], (-4, 4), 0.45,
            cy=0.95, h=2.6,
            shades=[(tc["t10"], crit, 4, CORAL), (tc["t10"], -4, -crit, CORAL)],
            vlines=[(-crit, CORAL), (crit, CORAL)])
        labs = []
        for txt, col, x, y in [("2.5%", CORAL, mx(-crit)-0.7, 1.15), ("2.5%", CORAL, mx(crit)+0.7, 1.15),
                               ("-2.23", CORAL, mx(-crit), -0.55), ("2.23", CORAL, mx(crit), -0.55),
                               ("central 95%", PASTEL_GREEN, 0, 0.75)]:
            labs.append(place(self.label(txt, color=col, size=23), x, y))
        c1 = place(self.chip("state convention: cumulative or upper-tail", CYAN, w=8.6, h=0.8, size=22), 0, 2.62)
        # chi-square central range segment, true positions on 0..24 scale
        def sx(x): return -5.4 + x / 24 * 10.8
        l1 = place(self.label("χ²10 range 3.25 to 20.48 · mean 10", color=GOLD, size=23), 0, -2.25)
        seg = Line([sx(3.25), -1.55, 0], [sx(3.25), -1.55, 0], color=GOLD, stroke_width=10)
        self.add(seg)
        self.play_t(seg.animate.become(Line([sx(3.25), -1.55, 0], [sx(20.48), -1.55, 0],
                    color=GOLD, stroke_width=10)), run_time=1.1, rate_func=ease_out_cubic)
        mean_m = Dot(radius=0.14, color=PASTEL_GREEN).move_to([sx(10), -1.55, 0]); self.fade_in(mean_m)
        self.pulse([seg, c1], run_time=1.1)
        self.fade_out(sign, head, seg, mean_m, l1, c1, *mobs, *labs); self.end_beat()

        # B12 synthetic waits t calculation
        self.start_beat(beat["B12"])
        sign = self.signpost("SYNTHETIC WAITS")
        head = self.header("Peak mean versus reference", x=2.55)
        chips = []
        for i, (txt, col) in enumerate([("n = 16", CYAN), ("mean 4.8 min", GOLD), ("s = 1.6 min", PASTEL_PURPLE)]):
            chips.append(place(self.chip(txt, col, w=3.7, h=0.9, size=24), -4.3+4.3*i, 2.05))
        eqm = eq(r"t=\dfrac{4.8-4.0}{1.6/\sqrt{16}}=2.00", y=0.95, size=48)
        c1 = place(self.chip("crit 2.131 · p = 0.064 · compatible, not proven", PASTEL_GREEN, w=9.2, h=0.85, size=23), 0, -2.2)
        def ix(x): return -5.4 + (x - 3.6) / 2.4 * 10.8
        seg = Line([ix(3.95), -0.55, 0], [ix(3.95), -0.55, 0], color=CYAN, stroke_width=10)
        self.add(seg)
        self.play_t(seg.animate.become(Line([ix(3.95), -0.55, 0], [ix(5.65), -0.55, 0],
                    color=CYAN, stroke_width=10)), run_time=1.1, rate_func=ease_out_cubic)
        ref = Dot(radius=0.15, color=CORAL).move_to([ix(4.0), -0.55, 0]); self.fade_in(ref)
        mean_m = Dot(radius=0.15, color=GOLD).move_to([ix(4.8), -0.55, 0]); self.fade_in(mean_m)
        labs = [place(self.label("95% interval 3.95 to 5.65", color=CYAN, size=23), 0.6, -1.25),
                place(self.label("reference 4.0", color=CORAL, size=22), ix(4.0)-0.4, 0.05)]
        self.pulse([eqm, c1], run_time=1.2)
        self.sway(chips, run_time=1.2, dy=0.04)
        self.fade_out(sign, head, eqm, seg, ref, mean_m, c1, *chips, *labs); self.end_beat()

        # B13 sigma interval + F ratio bars
        self.start_beat(beat["B13"])
        sign = self.signpost("SYNTHETIC WAITS")
        head = self.header("Spread questions, lopsided answers", x=2.35)
        def sx(x): return -5.6 + (x - 0.8) / 2.2 * 6.4
        seg = Line([sx(1.18), 1.65, 0], [sx(1.18), 1.65, 0], color=GOLD, stroke_width=10)
        self.add(seg)
        self.play_t(seg.animate.become(Line([sx(1.18), 1.65, 0], [sx(2.48), 1.65, 0],
                    color=GOLD, stroke_width=10)), run_time=1.1, rate_func=ease_out_cubic)
        est = Dot(radius=0.15, color=PASTEL_GREEN).move_to([sx(1.6), 1.65, 0]); self.fade_in(est)
        labs = [place(self.label("σ interval 1.18 to 2.48", color=GOLD, size=24), -2.4, 2.35),
                place(self.label("s = 1.60", color=PASTEL_GREEN, size=22), sx(1.6), 1.05)]
        items = [(2.56, CORAL, "peak var", "2.56"), (0.64, PASTEL_BLUE, "off-peak var", "0.64")]
        bars, blabs = self.grow_bars(items, base=-1.85, scale=0.85, width=1.5, gap=3.2,
                                     x_start=2.2)
        eqm = eq(r"F=\dfrac{2.56}{0.64}=4.00\ \text{on }(15,15)", y=-0.55, size=42, x=-3.1)
        c1 = place(self.chip("two-sided p = 0.011", PASTEL_GREEN, w=5.2, h=0.85, size=24), -3.1, -1.85)
        self.pulse([seg, eqm], run_time=1.2)
        self.sway(bars, run_time=1.1, dy=0.03)
        self.fade_out(sign, head, seg, est, eqm, c1, *labs, *bars, *blabs); self.end_beat()

        # B14 workflow prompt pins
        self.start_beat(beat["B14"])
        sign = self.signpost("WORKFLOW · SYNTHETIC")
        head = self.header("Prompt with pins", x=2.9)
        chat = self.window("chat (simulated)", 0, 0.15, w=9.8, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["synthetic file, variables, units",
                                 "diagnostics first: n, missing",
                                 "pin df, tails, quantile convention",
                                 "separate result, interpretation, assumptions"],
                                -4.45, 1.35, size=22, run_time=0.75, dy=0.68)
        note = place(self.label("unpinned choices invite wrong answers", color=GOLD, size=24), 0, -2.45)
        self.pulse([note], run_time=1.1)
        self.sway([chat], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, chat, note, *lines); self.end_beat()

        # B15 verbatim console + ddof trap
        self.start_beat(beat["B15"])
        sign = self.signpost("VERBATIM OUTPUT")
        head = self.header("Run it, inspect diagnostics", x=2.55)
        console = self.window("console (simulated)", 0, 1.05, w=11.6, h=2.9, color=PASTEL_GREEN)
        self.fade_in(console)
        lines = self.type_lines(["rows: 32  missing wait_min: 0",
                                 "t statistic (df = 15): 2.0000",
                                 "t_15,0.975: 2.13145  two-sided p: 0.06394"],
                                -5.35, 1.58, color=PASTEL_GREEN, size=21,
                                run_time=0.75, dy=0.56)
        c1 = place(self.chip("numpy default sd 1.549", CORAL, w=5.4, h=0.9, size=24), -3.1, -1.15)
        cross = cross_out(c1)
        c2 = place(self.chip("ddof=1 gives s = 1.600", PASTEL_GREEN, w=5.6, h=0.9, size=24), 3.15, -1.15)
        seal = self.seal([6.15, -1.15, 0], r=0.32); self.fade_in(seal)
        note = place(self.label("R agrees on shown digits", color=CYAN, size=23), 0, -2.25)
        self.pulse([c2, note], run_time=1.2)
        self.sway([console], run_time=1.2, dy=0.03)
        self.fade_out(sign, head, console, c1, cross, c2, seal, note, *lines); self.end_beat()

        # B16 one-sided trap flips verdict
        self.start_beat(beat["B16"])
        sign = self.signpost("DEFAULT TRAP")
        head = self.header("One tail flips the verdict", x=2.55)
        c1 = place(self.chip("one-sided: crit 1.753, p = 0.032", CORAL, w=7.4, h=0.95, size=25), -2.2, 1.85)
        cross = cross_out(c1)
        c2 = place(self.chip("two-sided: crit 2.131, p = 0.064", PASTEL_GREEN, w=7.4, h=0.95, size=25), -2.2, 0.55)
        seal = self.seal([2.05, 0.55, 0], r=0.36); self.fade_in(seal)
        chips = [place(self.chip("Excel T.INV.2T", CYAN, w=4.6, h=0.85, size=23), -3.4, -0.95),
                 place(self.chip("R qt(0.975, 15)", PASTEL_PURPLE, w=4.8, h=0.85, size=23), 1.9, -0.95)]
        note = place(self.label("same statistic, different question", color=GOLD, size=24), 0, -2.1)
        self.pulse([c2, note], run_time=1.2)
        self.sway(chips, run_time=1.2, dy=0.04)
        self.fade_out(sign, head, c1, cross, c2, seal, note, *chips); self.end_beat()

        # B17 CROSS audit of opening shortcuts
        self.start_beat(beat["B17"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Audit both shortcuts", x=2.7)
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.35, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        chips = [place(self.chip("count: df = 15", CYAN, w=4.4, h=0.9, size=24), -3.6, 1.25),
                 place(self.chip("recompute: 2.131", GOLD, w=4.6, h=0.9, size=24), 1.2, 1.25)]
        def sx(x): return -5.4 + (x + 2) / 24 * 10.8
        true_seg = Line([sx(3.25), 0.15, 0], [sx(20.48), 0.15, 0], color=PASTEL_GREEN, stroke_width=10)
        self.fade_in(true_seg, run_time=0.6)
        trap_seg = Line([sx(1.06), -0.75, 0], [sx(18.94), -0.75, 0], color=CORAL, stroke_width=10)
        self.fade_in(trap_seg, run_time=0.6)
        cross = cross_out(trap_seg)
        scope = place(self.chip("normality? independence? skew?", CYAN, w=6.4, h=0.85, size=23), 3.3, -2.15)
        labs = [place(self.label("true χ²10 range", color=PASTEL_GREEN, size=22), sx(20.48)-1.1, 0.62),
                place(self.label("symmetric recipe", color=CORAL, size=22), sx(18.94)-1.1, -1.25),
                place(self.label("ν=5 recipe: -1.32 impossible", color=CORAL, size=23), -2.6, -2.15)]
        self.pulse([true_seg, scope], run_time=1.2)
        self.sway(rail, run_time=1.1, dy=0.04)
        self.fade_out(sign, head, true_seg, trap_seg, cross, scope, *rail, *chips, *labs); self.end_beat()

        # B18 harder unanswered EXTENSION reciprocal swap
        self.start_beat(beat["B18"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Swap the variances?", x=2.7)
        tok1 = self.token("F=4.00", CORAL, r=0.72, size=19); tok1.move_to([-2.6, 1.8, 0]); self.add(tok1)
        tok2 = self.token("F=0.25", PASTEL_BLUE, r=0.72, size=19); tok2.move_to([2.6, 1.8, 0]); self.add(tok2)
        self.play_t(tok1.animate.move_to([2.6, 1.8, 0]), tok2.animate.move_to([-2.6, 1.8, 0]),
                    run_time=1.2, rate_func=ease_in_out_sine)
        lab = place(self.label("peak and off-peak swapped · df (15, 15)", color=CYAN, size=24), 0, 0.65)
        chips = []
        for i, (txt, col) in enumerate([("p stays equal?", GOLD), ("p halves?", PASTEL_BLUE), ("p doubles?", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.9, h=0.95, size=24), -4.3+4.3*i, -0.75))
        q = place(self.token("?", GOLD, r=0.5, size=26), -6.3, 2.4)
        note = place(self.label("defend with reciprocal symmetry", color=TEXT_MUTED, size=23), 0, -2.05)
        self.pulse([*chips, q], run_time=1.3, factor=1.06)
        self.sway([tok1, tok2], run_time=1.2, dy=0.05)
        self.fade_out(sign, head, lab, q, note, tok1, tok2, *chips); self.end_beat()

        # B19 takeaway
        self.start_beat(beat["B19"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Denominator randomness travels", x=2.45)
        eqm = eq(r"T=\dfrac{\bar X-\mu}{s/\sqrt{n}},\quad \nu=n-1", y=1.75, size=48, color=PASTEL_GREEN)
        chips = []
        for i, (txt, col) in enumerate([("quantity", CYAN), ("df", GOLD),
                                        ("tail/convention", PASTEL_PURPLE), ("second tool", PASTEL_GREEN)]):
            c = place(self.chip(txt, col, w=2.95, h=0.9, size=22), -4.65+3.1*i, 0.35)
            chips.append(c)
            s = self.seal([-4.65+3.1*i, -0.55, 0], r=0.32); self.fade_in(s, run_time=0.45)
            chips.append(s)
        rule = Line([-3.4, -1.5, 0], [-3.4, -1.5, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -1.5, 0], [3.4, -1.5, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        note = place(self.label("estimated spread is never fixed", color=GOLD, size=25), 0, -2.3)
        self.pulse([eqm, note], run_time=1.2)
        self.sway(chips[::2], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, eqm, rule, note, *chips); self.end_beat()

        # B20 credits with IMS2 CC BY-SA attribution + share-alike
        self.start_beat(beat["B20"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=36); line1.move_to([0, -0.15, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=24)
        line2.move_to([0, -0.85, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=24)
        line3.move_to([0, -1.4, 0])
        line4 = self.label("Waiting-time structure adapted from IMS2", color=GOLD, size=21)
        line4.move_to([0, -2.05, 0])
        line5 = self.label("Cetinkaya-Rundel & Hardin, OpenIntro · CC BY-SA 3.0", color=GOLD, size=21)
        line5.move_to([0, -2.5, 0])
        line6 = self.label("adaptation shared under same licence", color=GOLD, size=21)
        line6.move_to([0, -2.95, 0])
        for m in (logo, line1, line2, line3, line4, line5, line6):
            m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), line1.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.play_t(line4.animate.set_opacity(1), line5.animate.set_opacity(1),
                    line6.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(2.8)
        self.fade_out(logo, line1, line2, line3, line4, line5, line6, run_time=0.4); self.end_beat()
