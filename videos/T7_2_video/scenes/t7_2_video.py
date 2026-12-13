import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - an average wobbles on its own ruler: SE = SD of the
# statistic = sigma/sqrt(n); halving costs 4x data; repeats smooth, n
# narrows; bias/dependence not measured. B15 EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T7_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.24,'B02':1.22,'B03':0.95,'B04':1.20,'B05':1.75,'B06':1.05,'B07':1.13,'B08':0.92,'B09':1.13,'B10':1.05,'B11':1.28,'B12':1.13,'B13':1.65,'B14':1.15,'B15':1.20,'B16':1.25}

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
    def fade_out(self, *mobs, run_time=0.55):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.65):
        keep_fill = mob.fill_opacity if isinstance(mob, VMobject) \
            and not isinstance(mob, VGroup) else None
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
        if keep_fill is not None and keep_fill < opacity:
            mob.set_fill(opacity=keep_fill)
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
        s.move_to([max(-4.55, -6.55 + s.width / 2), 3.38, 0])
        self.fade_in(s, run_time=0.4)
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

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        COLS = [PASTEL_BLUE, CYAN, PASTEL_GREEN, GOLD, PASTEL_PEACH, CORAL, PASTEL_PURPLE]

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
        def eq(tex, y=-2.55, size=42, color=GOLD, x=0.0):
            m = MathTex(tex, color=color).scale(size/44); m.set_color(color)
            m.move_to([x, y, 0]); self.fade_in(m); return m
        def mapper(xmin, xmax, ymax, base=-1.55, x0=-5.8, x1=5.8, h=3.3):
            def mp(x, y):
                return [x0 + (x - xmin) / (xmax - xmin) * (x1 - x0),
                        base + min(y, ymax) / ymax * h, 0]
            return mp
        def curve_mob(f, xmin, xmax, mp, color=CYAN, n=100):
            pts = [mp(xmin + (xmax - xmin) * i / n,
                      f(xmin + (xmax - xmin) * i / n)) for i in range(n + 1)]
            vm = VMobject(color=color, stroke_width=6)
            vm.set_points_smoothly(pts); vm.set_fill(opacity=0); return vm
        def axis_line(base=-1.55, x0=-5.8, x1=5.8):
            ln = Line([x0, base, 0], [x1, base, 0], color=TEXT_MUTED, stroke_width=3)
            self.fade_in(ln, run_time=0.5); return ln
        def tick(mp, x, text, base=-1.55, color=TEXT_MUTED):
            t = self.label(text, color=color, size=21)
            t.move_to([mp(x, 0)[0], base - 0.34, 0]); t.set_opacity(0); self.add(t)
            self.play_t(t.animate.set_opacity(1), run_time=0.4, rate_func=smooth)
            return t
        def bar(x, base, w, h, color):
            r = Rectangle(width=w, height=max(h, 0.001), fill_color=color,
                          fill_opacity=0.85, stroke_color=color, stroke_width=2)
            r.move_to([x, base + max(h, 0.001) / 2, 0]); return r
        def grow_bar(x, base, w, h, color, run_time=0.9):
            seed = bar(x, base, w, 0.001, color); self.add(seed)
            self.play_t(seed.animate.become(bar(x, base, w, h, color)),
                        run_time=run_time, rate_func=ease_out_cubic)
            return seed
        def bracket(xa, xb, y, color=GOLD):
            return VGroup(Line([xa, y, 0], [xb, y, 0], color=color, stroke_width=5),
                       Line([xa, y-0.14, 0], [xa, y+0.14, 0], color=color, stroke_width=5),
                       Line([xb, y-0.14, 0], [xb, y+0.14, 0], color=color, stroke_width=5))
        def grow_bracket(xa, xb, y, color=GOLD, run_time=1.0):
            seed = bracket(xa, xa + 0.01, y, color); self.add(seed)
            self.play_t(seed.animate.become(bracket(xa, xb, y, color)),
                        run_time=run_time, rate_func=ease_out_cubic)
            return seed
        def target_icon(x, y, r=0.42):
            g = VGroup(Circle(radius=r, stroke_color=CORAL, stroke_width=4),
                       Circle(radius=r*0.55, stroke_color=GOLD, stroke_width=3),
                       Dot(radius=0.07, color=CORAL))
            g.move_to([x, y, 0]); return g

        # B00 title
        prev = []
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Wobble Has a Ruler", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 7.2 · Sampling distributions", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        prev = [brand, title, topic, logo]; self.end_beat()

        # B01 hook illustrative answer
        self.start_beat(beat["B01"])
        sign, head = self.beat_open(prev, "ILLUSTRATIVE · INVENTED", "Confident, twice slipped")
        c1 = place(self.chip("53 ± 20 ?", GOLD, w=3.6, h=0.95, size=26), -3.4, 1.95)
        c2 = place(self.chip("double n → half ?", CORAL, w=4.4, h=0.95, size=24), 3.3, 1.95)
        mp = mapper(25, 81, 1, base=-1.2)
        ax = axis_line(base=-1.2)
        br = grow_bracket(mp(33, 0)[0], mp(73, 0)[0], 0.35, color=GOLD, run_time=1.6)
        dot = Dot(radius=0.15, color=CYAN).move_to([mp(53, 0)[0], -1.2, 0]); self.fade_in(dot)
        lab = place(self.label("mean 53 · spread 20", color=TEXT_MUTED, size=24), 0, -1.95)
        q = place(self.token("?", GOLD, r=0.5, size=26), 5.4, 0.9)
        self.pulse([c1, c2], run_time=1.4)
        self.sway([br, dot], run_time=1.6, dy=0.05)
        self.pulse([q], run_time=1.2)
        prev = [sign, head, c1, c2, ax, br, dot, lab, q]; self.end_beat()

        # B02 predict five means
        self.start_beat(beat["B02"])
        sign, head = self.beat_open(prev, "PREDICT · SYNTHETIC", "Five samples, five means")
        mp = mapper(25, 65, 1, base=-0.9)
        ax = axis_line(base=-0.9)
        mu_line = Line([mp(45, 0)[0], -0.9, 0], [mp(45, 0)[0], 2.0, 0], color=CORAL, stroke_width=4)
        self.fade_in(mu_line)
        mulab = place(self.label("μ = 45", color=CORAL, size=24), mp(45, 0)[0] + 0.95, 1.85)
        toks = []
        levels = [0.55, -0.25, 0.55, -0.25, 1.3]
        for i, m in enumerate(v["sim"]["first_five"]):
            tk = self.token(f"{m:.1f}", COLS[i], r=0.44, size=17)
            tk.move_to([mp(m, 0)[0], 2.7, 0]); self.add(tk)
            self.play_t(tk.animate.move_to([mp(m, 0)[0], levels[i], 0]),
                        run_time=0.85, rate_func=ease_out_bounce)
            toks.append(tk)
        lab = place(self.label("n = 25 each · σ = 20", color=TEXT_MUTED, size=24), 0, -1.55)
        chips = []
        for i, (txt, col) in enumerate([("scatter ≈ 20", PASTEL_BLUE),
                                        ("scatter ≈ 4", GOLD),
                                        ("scatter ≈ 0.8", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.7, h=0.85, size=23),
                               -4.2 + 4.2 * i, -2.62))
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway(toks, run_time=1.6, dy=0.06)
        self.wait_t(1.2)
        prev = [sign, head, ax, mu_line, mulab, lab, *toks, *chips]; self.end_beat()

        # B03 exact pairs with replacement
        self.start_beat(beat["B03"])
        sign, head = self.beat_open(prev, "EXACT · WITH REPLACEMENT", "Sixteen pairs pile up")
        pop_toks = []
        for i, x in enumerate((2, 4, 6, 8)):
            pop_toks.append(place(self.token(str(x), COLS[i], r=0.44, size=22),
                                  -4.5 + 1.5 * i, 2.15))
        poplab = place(self.label("population {2, 4, 6, 8}", color=TEXT_MUTED, size=23), 2.6, 2.15)
        base = -1.55; bars = []; labs = []
        counts = v["exact"]["counts"]
        for i, c in enumerate(counts):
            x = -4.8 + 1.6 * i
            bars.append(grow_bar(x, base, 1.05, 2.4 * c / 4, PASTEL_BLUE, run_time=0.75))
            labs.append(place(self.label(str(c), color=GOLD, size=24), x, base + 2.4 * c / 4 + 0.32))
            labs.append(place(self.label(str(2 + i), color=TEXT_MUTED, size=21), x, base - 0.34))
        ax = axis_line(base=base)
        e = eq(r"\mathrm{Var}(\bar X)=2.5=\dfrac{5}{2}", y=-2.62, size=40)
        self.pulse(bars[3:4], run_time=1.2)
        self.sway(pop_toks, run_time=1.4, dy=0.05)
        prev = [sign, head, poplab, ax, e, *pop_toks, *bars, *labs]; self.end_beat()

        # B04 simulated histogram
        self.start_beat(beat["B04"])
        sign, head = self.beat_open(prev, "SYNTHETIC · SIMULATED", "10,000 means cluster")
        centres = v["sim"]["centres"]; hcounts = v["sim"]["counts"]
        mp = mapper(28, 66, 1, base=-1.55)
        bars = []
        for cen, c in zip(centres, hcounts):
            bars.append(grow_bar(mp(cen, 0)[0], -1.55, 0.95,
                                 2.9 * c / max(hcounts), CYAN, run_time=0.55))
        ax = axis_line(base=-1.55)
        mu_line = Line([mp(45, 0)[0], -1.55, 0], [mp(45, 0)[0], 1.75, 0], color=CORAL, stroke_width=4)
        self.fade_in(mu_line)
        mulab = place(self.label("μ = 45", color=CORAL, size=24), mp(45, 0)[0] + 0.9, 1.6)
        br = grow_bracket(mp(41, 0)[0], mp(49, 0)[0], 2.15, color=GOLD, run_time=1.2)
        brlab = place(self.label("SD of means ≈ 4", color=GOLD, size=24), 0, 2.55)
        ticks = [tick(mp, x, str(x)) for x in (31, 39, 47, 55, 63)]
        e = eq(r"\bar x\ \mathrm{SD}=4.005\ \text{vs}\ \sigma=20", y=-2.62, size=40)
        self.sway(bars, run_time=1.4, dy=0.03)
        prev = [sign, head, ax, mu_line, mulab, br, brlab, e, *bars, *ticks]; self.end_beat()

        # B05 SE definition + derivation
        self.start_beat(beat["B05"])
        sign, head = self.beat_open(prev, "DEFINITION", "Spread of the statistic")
        blocks = []
        for i in range(5):
            b = RoundedRectangle(corner_radius=0.12, width=1.15, height=1.15,
                                 fill_color=PASTEL_BLUE, fill_opacity=0.85, stroke_width=0)
            b.move_to([-4.6 + 1.45 * i, 1.55, 0]); blocks.append(b)
        for b in blocks: self.fade_in(b, run_time=0.45)
        blab = place(self.label("n variance blocks, σ² each", color=TEXT_MUTED, size=24), -1.7, 2.45)
        self.play_t(*[b.animate.move_to([-3.5 + 1.0 * i, 1.55, 0]).scale(0.62) for i, b in enumerate(blocks)],
                    run_time=1.6, rate_func=ease_in_out_sine)
        arrow_lab = place(self.label("÷ n²", color=GOLD, size=30), 1.5, 1.55)
        small = RoundedRectangle(corner_radius=0.12, width=1.5, height=0.62,
                                 fill_color=PASTEL_GREEN, fill_opacity=0.9, stroke_width=0)
        small.move_to([2.9, 1.55, 0]); self.fade_in(small)
        slab = place(self.label("σ²/n", color=INK_DARK, size=24), 2.9, 1.55)
        e1 = eq(r"\mathrm{Var}(\bar X)=\dfrac{n\sigma^2}{n^2}=\dfrac{\sigma^2}{n}", y=-0.55, size=44)
        e2 = eq(r"\mathrm{SE}(\bar X)=\dfrac{\sigma}{\sqrt{n}}", y=-1.85, size=48, color=CYAN)
        warn = place(self.chip("independent · equal variance", CORAL, w=5.2, h=0.8, size=22), 0, -2.85)
        self.pulse([small, slab], run_time=1.2)
        self.sway([e1, e2], run_time=1.4, dy=0.04)
        prev = [sign, head, blab, arrow_lab, small, slab, e1, e2, warn, *blocks]; self.end_beat()

        # B06 two scales for 53
        self.start_beat(beat["B06"])
        sign, head = self.beat_open(prev, "TWO RULERS", "Judge 53 twice")
        mp1 = mapper(33, 61, 1, base=1.15)
        ax1 = axis_line(base=1.15)
        ticks1 = [tick(mp1, x, str(x), base=1.15) for x in (37, 41, 45, 49, 53, 57)]
        lab1 = place(self.label("mean ruler · SE = 4", color=GOLD, size=24), -3.6, 2.15)
        dot1 = Dot(radius=0.16, color=GOLD).move_to([mp1(53, 0)[0], 1.15, 0]); self.fade_in(dot1)
        br1 = grow_bracket(mp1(45, 0)[0], mp1(53, 0)[0], 1.62, color=GOLD, run_time=1.2)
        zlab = place(self.label("2 SE high", color=GOLD, size=25), mp1(49, 0)[0], 2.05)
        mp2 = mapper(5, 85, 1, base=-1.35)
        ax2 = axis_line(base=-1.35)
        ticks2 = [tick(mp2, x, str(x), base=-1.35) for x in (25, 45, 65)]
        lab2 = place(self.label("person ruler · σ = 20", color=CYAN, size=24), -3.6, -0.35)
        dot2 = Dot(radius=0.16, color=CYAN).move_to([mp1(53, 0)[0], 1.15, 0]); self.add(dot2)
        self.play_t(dot2.animate.move_to([mp2(53, 0)[0], -1.35, 0]),
                    run_time=1.5, rate_func=ease_in_out_sine)
        br2 = grow_bracket(mp2(45, 0)[0], mp2(53, 0)[0], -0.88, color=CYAN, run_time=1.0)
        ilab = place(self.label("0.4 σ high", color=CYAN, size=25), mp2(49, 0)[0] + 0.9, -0.45)
        e = eq(r"z=\dfrac{53-45}{4}=2\quad\text{vs}\quad\dfrac{53-45}{20}=0.4", y=-2.7, size=40)
        self.pulse([dot1, zlab], run_time=1.1)
        prev = [sign, head, ax1, ax2, lab1, lab2, dot1, dot2, br1, br2,
                      zlab, ilab, e, *ticks1, *ticks2]; self.end_beat()

        # B07 ecology transfer
        self.start_beat(beat["B07"])
        sign, head = self.beat_open(prev, "TRANSFER · SYNTHETIC", "Quadrats, ordinary wobble")
        cells = []
        for r in range(3):
            for c in range(4):
                cell = RoundedRectangle(corner_radius=0.1, width=1.05, height=1.05,
                                        fill_color=PASTEL_GREEN, fill_opacity=0.35,
                                        stroke_color=PASTEL_GREEN, stroke_width=2)
                cell.move_to([-5.2 + 1.25 * c, 1.7 - 1.25 * r, 0]); cells.append(cell)
        for cell in cells: self.fade_in(cell, run_time=0.28)
        glab = place(self.label("36 quadrats", color=TEXT_MUTED, size=23), -3.35, -1.55)
        mp = mapper(8, 16, 1, base=-0.2, x0=0.6, x1=6.1)
        ax = axis_line(base=-0.2, x0=0.6, x1=6.1)
        ticks = [tick(mp, x, str(x), base=-0.2) for x in (10, 12, 14)]
        dot = Dot(radius=0.16, color=GOLD).move_to([mp(13.4, 0)[0], -0.2, 0]); self.fade_in(dot)
        br = grow_bracket(mp(12, 0)[0], mp(13.4, 0)[0], 0.45, color=GOLD, run_time=1.1)
        zlab = place(self.label("1.4 SE", color=GOLD, size=25), mp(12.7, 0)[0], 1.05)
        chips = [place(self.chip("random?", CYAN, w=2.6, h=0.8, size=22), 1.9, 2.2),
                 place(self.chip("apart?", CORAL, w=2.6, h=0.8, size=22), 4.9, 2.2)]
        e = eq(r"\mathrm{SE}=\dfrac{6}{\sqrt{36}}=1\ \text{plant}", y=-2.62, size=42)
        self.sway(cells, run_time=1.4, dy=0.04)
        self.pulse(chips, run_time=1.1)
        prev = [sign, head, glab, ax, dot, br, zlab, e, *cells, *ticks, *chips]; self.end_beat()

        # B08 1/sqrt(n) curve + costs
        self.start_beat(beat["B08"])
        sign, head = self.beat_open(prev, "PRECISION IS EXPENSIVE", "Square-root prices")
        mp = mapper(0, 420, 11, base=-1.35, x0=-6.1, x1=1.6, h=3.6)
        ax = axis_line(base=-1.35, x0=-6.1, x1=1.6)
        cur = curve_mob(lambda n: 20 / math.sqrt(max(n, 4)), 4, 420, mp, color=CYAN)
        self.fade_in(cur)
        pts = []
        for n, se in ((25, 4), (100, 2), (400, 1)):
            d = Dot(radius=0.13, color=CORAL).move_to(mp(n, se)); self.fade_in(d, run_time=0.4)
            pts.append(d)
            pts.append(place(self.label(f"n={n} · {se}", color=TEXT_LIGHT, size=21),
                             mp(n, se)[0] + (0.75 if n < 400 else -0.55),
                             mp(n, se)[1] + 0.38))
        ticks = [tick(mp, x, str(x), base=-1.35) for x in (0, 100, 200, 300, 400)]
        ylab = place(self.label("SE (min)", color=TEXT_MUTED, size=22), -5.3, 2.55)
        b1 = grow_bar(3.4, -1.35, 1.15, 3.0 * 75 / 300, GOLD, run_time=0.9)
        b2 = grow_bar(5.3, -1.35, 1.15, 3.0, CORAL, run_time=1.3)
        clabs = [place(self.label("+75", color=GOLD, size=24), 3.4, -0.15),
                 place(self.label("+300", color=CORAL, size=24), 5.3, 1.95),
                 place(self.label("extra per halving", color=TEXT_MUTED, size=22), 4.35, -1.95)]
        e = eq(r"\mathrm{SE}=\dfrac{20}{\sqrt{n}}", y=-2.72, size=42, x=-2.2)
        self.sway([cur], run_time=1.3, dy=0.03)
        self.pulse([b1, b2], run_time=1.1)
        prev = [sign, head, ax, cur, ylab, b1, b2, e, *pts, *ticks, *clabs]; self.end_beat()

        # B09 same centre narrower (schematic bells)
        self.start_beat(beat["B09"])
        sign, head = self.beat_open(prev, "SCHEMATIC · APPROXIMATION", "Same centre, narrower")
        mp = mapper(25, 65, 0.22, base=-1.45, h=3.4)
        ax = axis_line(base=-1.45)
        bell = lambda sd: (lambda x: math.exp(-0.5 * ((x - 45) / sd) ** 2)
                           / (sd * math.sqrt(2 * math.pi)))
        wide = curve_mob(bell(4), 25, 65, mp, color=PASTEL_BLUE); self.fade_in(wide)
        narrow = curve_mob(bell(2), 25, 65, mp, color=CORAL); self.fade_in(narrow)
        mu_line = Line([mp(45, 0)[0], -1.45, 0], [mp(45, 0)[0], 2.15, 0],
                       color=TEXT_MUTED, stroke_width=3)
        self.fade_in(mu_line)
        chips = [place(self.chip("n=25 · SE 4", PASTEL_BLUE, w=3.4, h=0.85, size=23), -3.9, 2.25),
                 place(self.chip("n=100 · SE 2", CORAL, w=3.6, h=0.85, size=23), 3.9, 2.25)]
        brw = grow_bracket(mp(41, 0)[0], mp(49, 0)[0], -1.88, color=PASTEL_BLUE, run_time=1.0)
        brn = grow_bracket(mp(43, 0)[0], mp(47, 0)[0], -2.2, color=CORAL, run_time=1.0)
        ticks = [tick(mp, x, str(x), base=-1.45) for x in (25, 35, 55, 65)]  # 45 omitted: centre line marks it; brackets cross that slot
        lab = place(self.label("shape justified next topic", color=TEXT_MUTED, size=23), 0, -2.85)
        self.pulse([narrow], run_time=1.2, factor=1.04)
        self.sway([wide, narrow], run_time=1.4, dy=0.03)
        prev = [sign, head, ax, wide, narrow, mu_line, brw, brn, lab,
                      *chips, *ticks]; self.end_beat()

        # B10 proportions are means
        self.start_beat(beat["B10"])
        sign, head = self.beat_open(prev, "PROPORTIONS", "Averages of zeros, ones")
        toks = []
        for i in range(10):
            tk = self.token("1" if i < 5 else "0",
                            PASTEL_GREEN if i < 5 else PASTEL_PURPLE, r=0.4, size=20)
            tk.move_to([-5.4 + 1.05 * i, 2.1, 0]); toks.append(tk)
        for tk in toks: self.fade_in(tk, run_time=0.3)
        self.play_t(*[tk.animate.move_to([0, 2.1, 0]).scale(0.55) for tk in toks],
                    run_time=1.4, rate_func=ease_in_out_sine)
        plab = place(self.token("p̂", GOLD, r=0.46, size=24), 0, 2.1)
        mp = mapper(0, 1, 0.055, base=-1.45, h=2.6)
        ax = axis_line(base=-1.45)
        cur = curve_mob(lambda p: math.sqrt(max(p * (1 - p), 0) / 100), 0.01, 0.99, mp, color=CYAN)
        self.fade_in(cur)
        pts = []
        for p, se, txt in ((0.5, 0.05, "5 pts"), (0.2, 0.04, "4 pts")):
            d = Dot(radius=0.13, color=CORAL).move_to(mp(p, se)); self.fade_in(d, run_time=0.4)
            pts += [d, place(self.label(txt, color=TEXT_LIGHT, size=22),
                             mp(p, se)[0] + 0.8, mp(p, se)[1] + 0.3)]
        ticks = [tick(mp, x, t, base=-1.45) for x, t in ((0, "0"), (0.5, "0.5"), (1, "1"))]
        e = eq(r"\mathrm{SE}(\hat p)=\sqrt{\dfrac{p(1-p)}{n}}\le\dfrac{1}{2\sqrt{n}}",
               y=-2.68, size=40)
        self.sway([cur], run_time=1.3, dy=0.03)
        prev = [sign, head, plab, ax, cur, e, *toks, *pts, *ticks]; self.end_beat()

        # B11 water repeats vs n (IMS-adapted, synthetic)
        self.start_beat(beat["B11"])
        sign, head = self.beat_open(prev, "SYNTHETIC · ADAPTED", "Repeats smooth, n narrows")
        lab_l = place(self.label("1,000 repeats · n=800", color=CYAN, size=23), -3.4, 2.3)
        heights_l = [0.25, 0.8, 1.7, 2.4, 1.7, 0.8, 0.25]
        bars_l = []
        for i, h in enumerate(heights_l):
            bars_l.append(grow_bar(-5.9 + 0.85 * i, -1.2, 0.68, h, CYAN, run_time=0.5))
        axl = axis_line(base=-1.2, x0=-6.3, x1=-0.5)
        lab_r = place(self.label("n=250 · wider ×1.79", color=CORAL, size=23), 3.4, 2.3)
        heights_r = [0.18, 0.45, 0.95, 1.35, 1.5, 1.35, 0.95, 0.45, 0.18]
        bars_r = []
        for i, h in enumerate(heights_r):
            bars_r.append(grow_bar(0.7 + 0.68 * i, -1.2, 0.54, h, CORAL, run_time=0.5))
        axr = axis_line(base=-1.2, x0=0.3, x1=6.4)
        chip = place(self.chip("SE 0.77–1.62 pts", GOLD, w=4.0, h=0.85, size=23), 0, -2.05)
        lab = place(self.label("schematic shapes · centre stays at p", color=TEXT_MUTED, size=22), 0, -2.85)
        self.sway(bars_l, run_time=1.3, dy=0.03)
        self.pulse([chip], run_time=1.1)
        self.sway(bars_r, run_time=1.3, dy=0.03)
        prev = [sign, head, lab_l, lab_r, axl, axr, chip, lab, *bars_l, *bars_r]; self.end_beat()

        # B12 what SE does not measure
        self.start_beat(beat["B12"])
        sign, head = self.beat_open(prev, "LIMITS", "What the ruler ignores")
        tgt = target_icon(-4.4, 1.15, r=0.85); self.fade_in(tgt)
        cluster = []
        for dx, dy in ((0, 0), (0.28, 0.18), (-0.24, 0.22), (0.15, -0.26), (-0.28, -0.15)):
            d = Dot(radius=0.11, color=GOLD).move_to([-2.2 + dx, 1.15 + dy, 0])
            cluster.append(d); self.fade_in(d, run_time=0.3)
        blab = place(self.label("bias: tight, wrong target", color=GOLD, size=23), -3.3, 0.05)
        copies = []
        for i in range(5):
            tk = self.token("X", CORAL, r=0.42, size=20)
            tk.move_to([1.2 + 1.05 * i, 1.55, 0]); copies.append(tk); self.fade_in(tk, run_time=0.3)
        clab = place(self.label("copies never calm", color=CORAL, size=23), 3.3, 0.75)
        groups = []
        for gx in (-3.6, 0.0, 3.6):
            ring = Circle(radius=0.85, stroke_color=PASTEL_PURPLE, stroke_width=3)
            ring.move_to([gx, -1.35, 0]); groups.append(ring); self.fade_in(ring, run_time=0.4)
            for dx, dy in ((0, 0.25), (0.35, -0.2), (-0.35, -0.2)):
                d = Dot(radius=0.1, color=PASTEL_PURPLE).move_to([gx + dx, -1.35 + dy, 0])
                groups.append(d); self.fade_in(d, run_time=0.25)
        glab = place(self.label("clustering inflates true SE", color=PASTEL_PURPLE, size=23), 0, -2.65)
        self.pulse(cluster, run_time=1.1)
        self.sway(copies, run_time=1.3, dy=0.05)
        prev = [sign, head, tgt, blab, clab, glab, *cluster, *copies, *groups]; self.end_beat()

        # B13 workflow generic simulated tools
        self.start_beat(beat["B13"])
        sign, head = self.beat_open(prev, "SIMULATED · SYNTHETIC", "Diagnostics first, then theory")
        chat = self.window("generic chat", -3.55, 0.85, w=5.5, h=4.0, color=CYAN)
        self.fade_in(chat)
        chat_lines = self.type_lines(
            ["file + missing code", "seed fixed", "R + Python code",
             "assumptions stated"], -6.0, 1.75, size=21, run_time=0.65, dy=0.58)
        console = self.window("generic console", 3.45, 0.85, w=5.9, h=4.0, color=PASTEL_GREEN)
        self.fade_in(console)
        out_lines = self.type_lines(v["workflow"]["output_lines"][:4],
                                    0.75, 2.05, size=15, run_time=0.6, dy=0.44)
        out2 = self.type_lines(v["workflow"]["output_lines"][4:],
                               0.75, 0.29, size=15, run_time=0.6, dy=0.44)
        chip = place(self.chip("s: 20.254 vs 20.079 default", CORAL, w=5.6, h=0.8, size=21), 0, -2.0)
        self.pulse([chip], run_time=1.1)
        self.sway([chat, console], run_time=1.3, dy=0.03)
        prev = [sign, head, chat, console, chip, *chat_lines, *out_lines, *out2]; self.end_beat()

        # B14 CROSS audit
        self.start_beat(beat["B14"])
        sign, head = self.beat_open(prev, "C.R.O.S.S. AUDIT", "Right ruler, right price")
        rail = VGroup(*[self.token(ch, COLS[i], r=0.4, size=19)
                        for i, ch in enumerate("CROSS")])
        for i, tk in enumerate(rail): tk.move_to([-5.6 + 0.95 * i, 2.25, 0])
        for tk in rail: tk.set_opacity(0); self.add(tk)
        self.play_t(*[tk.animate.set_opacity(1) for tk in rail], run_time=0.5, rate_func=smooth)
        c1 = place(self.chip("53 ± 20", CORAL, w=3.4, h=0.95, size=26), -3.6, 0.95)
        x1 = cross_out(c1)
        r1 = place(self.chip("53 ± 8  (2 SE)", PASTEL_GREEN, w=4.4, h=0.95, size=24), 2.6, 0.95)
        c2 = place(self.chip("double → n=50", CORAL, w=4.2, h=0.95, size=24), -3.6, -0.55)
        x2 = cross_out(c2)
        r2 = place(self.chip("quadruple → n=100", PASTEL_GREEN, w=5.0, h=0.95, size=24), 2.6, -0.55)
        seal = self.seal([5.5, 2.15, 0]); self.fade_in(seal)
        e = eq(r"\mathrm{SE}=\dfrac{20}{\sqrt{25}}=4", y=-2.15, size=44)
        self.pulse([r1, r2], run_time=1.2)
        self.sway([seal], run_time=1.2, dy=0.05)
        prev = [sign, head, c1, c2, x1, x2, r1, r2, seal, e, *rail]; self.end_beat()

        # B15 harder unanswered EXTENSION
        self.start_beat(beat["B15"])
        sign, head = self.beat_open(prev, "HARDER · UNANSWERED", "Both change at once")
        t1 = place(self.token("σ ×2", CORAL, r=0.78, size=24), -3.2, 1.35)
        t2 = place(self.token("n ×4", CYAN, r=0.78, size=24), 0.2, 1.35)
        q = place(self.token("SE ?", GOLD, r=0.78, size=24), 3.6, 1.35)
        self.play_t(t1.animate.scale(1.18), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(t1.animate.scale(1 / 1.18), t2.animate.scale(1.18),
                    run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(t2.animate.scale(1 / 1.18), run_time=0.7, rate_func=ease_in_out_sine)
        chips = []
        for i, (txt, col) in enumerate([("stays put", PASTEL_BLUE),
                                        ("halves", GOLD),
                                        ("doubles", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.7, h=0.9, size=24),
                               -4.2 + 4.2 * i, -0.85))
        lab = place(self.label("commit before formulas", color=TEXT_MUTED, size=24), 0, -2.15)
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.sway([t1, t2, q], run_time=1.4, dy=0.06)
        prev = [sign, head, t1, t2, q, lab, *chips]; self.end_beat()

        # B16 takeaway
        self.start_beat(beat["B16"])
        sign, head = self.beat_open(prev, "TAKEAWAY", "Ask whose spread")
        mp = mapper(5, 85, 1, base=-0.55)
        ax = axis_line(base=-0.55)
        dot = Dot(radius=0.16, color=CYAN).move_to([mp(45, 0)[0], -0.55, 0]); self.fade_in(dot)
        br_wide = grow_bracket(mp(25, 0)[0], mp(65, 0)[0], 0.85, color=CYAN, run_time=1.3)
        lab_w = place(self.label("individuals · σ = 20", color=CYAN, size=25), 0, 1.45)
        br_narrow = grow_bracket(mp(41, 0)[0], mp(49, 0)[0], -1.25, color=GOLD, run_time=1.1)
        lab_n = place(self.label("averages · SE = 4", color=GOLD, size=25), -2.2, -1.85)
        e = eq(r"\sigma\quad\longrightarrow\quad\dfrac{\sigma}{\sqrt{n}}",
               y=2.35, size=44, color=TEXT_LIGHT)
        rule = Line([-3.4, -2.75, 0], [-3.4, -2.75, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.75, 0], [3.4, -2.75, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        chip = place(self.chip("honest design required", PASTEL_GREEN, w=4.6, h=0.8, size=22), 3.9, -1.85)
        self.pulse([br_narrow, lab_n], run_time=1.2)
        self.sway([br_wide], run_time=1.3, dy=0.04)
        prev = [sign, head, ax, dot, br_wide, br_narrow, lab_w, lab_n, e, rule, chip]; self.end_beat()

        # B17 credits (incl. IMS CC BY-SA attribution)
        self.start_beat(beat["B17"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.25, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -1.0, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.55, 0])
        line4 = self.label("Water scenario adapted from IMS Ch.13 Ex.15 · CC BY-SA 3.0",
                           color=GOLD, size=20)
        line4.move_to([0, -2.35, 0])
        line5 = self.label("Adaptation shared under CC BY-SA 3.0", color=TEXT_MUTED, size=20)
        line5.move_to([0, -2.85, 0])
        for m in (logo, line1, line2, line3, line4, line5): m.set_opacity(0); self.add(m)
        self.play_t(*[m.animate.set_opacity(0) for m in prev],
                    logo.animate.set_opacity(1), line1.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(*prev)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.play_t(line4.animate.set_opacity(1), line5.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(1.2)
        self.fade_out(logo, line1, line2, line3, line4, line5, run_time=0.9); self.end_beat()
