import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - phat is an average of hit indicators, centred on p,
# wobbling by sqrt(p(1-p)/B); seeds buy repeatability, only B buys precision.
# Deck examples only; B16 hundredfold-B EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T6_6_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.74,'B02':1.64,'B03':1.46,'B04':1.50,'B05':1.27,
                   'B06':1.25,'B07':1.38,'B08':1.67,'B09':1.45,'B10':1.22,
                   'B11':1.49,'B12':1.46,'B13':1.42,'B14':1.61,'B15':1.41,
                   'B16':1.71,'B17':1.55}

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

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        COLS = [PASTEL_BLUE, CYAN, PASTEL_GREEN, GOLD, PASTEL_PEACH]
        CK = {int(k): val for k, val in v["dice"]["checkpoints"].items()}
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
        def dice_pair(x, y, a, b, col=GOLD):
            t1 = self.token(str(a), col, r=0.42, size=22); t1.move_to([x-0.5, y, 0])
            t2 = self.token(str(b), col, r=0.42, size=22); t2.move_to([x+0.5, y, 0])
            return VGroup(t1, t2)

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Seeds Buy Repeatability", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.6 · Simulation and the law of large numbers", color=TEXT_MUTED, size=24); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative answer
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · INVENTED")
        head = self.header("Confident, seed-shopped, exact?", x=2.35)
        c1 = place(self.chip("B=100: phat = 0.11", GOLD, w=4.6, h=0.95, size=26), -3.1, 1.7)
        c2 = place(self.chip("seed makes it exact", CORAL, w=4.6, h=0.95, size=26), 3.1, 1.7)
        pairs = [dice_pair(-4.4+2.2*i, 0.15, a, b, COLS[i % 5])
                 for i, (a, b) in enumerate([(2, 3), (6, 5), (1, 4), (3, 3), (5, 6)])]
        for t in pairs: t.set_opacity(0); self.add(t)
        self.play_t(*[t.animate.set_opacity(1) for t in pairs], run_time=0.9, rate_func=smooth)
        q = place(self.token("11%?", GOLD, r=0.62, size=20), 0, -1.5)
        self.pulse([c1, c2], run_time=1.2)
        self.sway(pairs, run_time=1.6, dy=0.08)
        self.pulse([q], run_time=1.1)
        self.fade_out(sign, head, c1, c2, q, *pairs); self.end_beat()

        # B02 predict dice exact referee
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT · SYNTHETIC")
        head = self.header("Totals of ten or more")
        fav = [(4, 6), (5, 5), (6, 4), (5, 6), (6, 5), (6, 6)]
        pairs = []
        for i, (a, b) in enumerate(fav):
            t = dice_pair(-5.0+2.0*i, 2.15, a, b, GOLD); self.add(t); pairs.append(t)
            self.play_t(t.animate.move_to([-5.0+2.0*i, 1.45, 0]),
                        run_time=0.4, rate_func=ease_out_bounce)
        exact = place(self.chip("6 of 36 pairs: p = 1/6", PASTEL_GREEN, w=5.4, h=0.9, size=25), 0, 0.35)
        chips = []
        for i, (txt, col) in enumerate([("B=100, 0.11: broken?", CORAL),
                                        ("or ordinary wobble?", CYAN)]):
            c = place(self.chip(txt, col, w=5.2, h=0.9, size=24), -3.0+6.0*i, -1.15)
            chips.append(c)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway(pairs, run_time=1.5, dy=0.07)
        self.fade_out(sign, head, exact, *pairs, *chips); self.end_beat()

        # B03 indicator average
        self.start_beat(beat["B03"])
        sign = self.signpost("ONE RUN, ONE SCORE")
        head = self.header("Average the hit scores")
        toks = []
        pattern = [1, 0, 0, 1, 0, 1, 0, 0, 1, 0]
        for i, s in enumerate(pattern):
            t = self.token(str(s), GOLD if s else SURFACE, r=0.42, size=20)
            if not s: t[1].set_color(TEXT_MUTED)
            t.move_to([-4.95+1.1*i, 1.9, 0]); self.add(t); toks.append(t)
            self.play_t(t.animate.move_to([-4.95+1.1*i, 1.25, 0]),
                        run_time=0.32, rate_func=ease_out_bounce)
        lab = place(self.label("hit = 1 · miss = 0 · one pair per run", color=CYAN, size=24), 0, 0.35)
        eqm = eq(r"\hat p_B=\dfrac{1}{B}\sum_{i=1}^{B} I_i=\dfrac{\text{hits}}{B}",
                 y=-1.15, size=48, color=PASTEL_GREEN)
        note = place(self.chip("B counts runs, not dice", GOLD, w=5.2, h=0.85, size=25), 0, -2.45)
        self.pulse([eqm, note], run_time=1.2)
        self.sway(toks, run_time=1.4, dy=0.06)
        self.fade_out(sign, head, lab, eqm, note, *toks); self.end_beat()

        # B04 centred, spread shrinks
        self.start_beat(beat["B04"])
        sign = self.signpost("BEFORE · AFTER")
        head = self.header("Centred, wobbling, shrinking")
        ax = Line([-6.0, -0.9, 0], [6.0, -0.9, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(ax, run_time=0.5)
        def bell(width, height, color):
            pts = []
            for k in range(41):
                x = -3.2 + 6.4*k/40
                pts.append([x, -0.9 + height*math.exp(-(x/width)**2), 0])
            vm = VMobject(color=color, stroke_width=6); vm.set_points_smoothly(pts)
            return vm
        wide = bell(2.4, 1.5, CORAL); self.fade_in(wide)
        c_wide = place(self.chip("small B: wide wobble", CORAL, w=4.8, h=0.85, size=24), -3.6, 1.85)
        narrow = bell(0.8, 2.3, PASTEL_GREEN)
        self.play_t(wide.animate.become(narrow), run_time=1.8, rate_func=ease_in_out_sine)
        c_narrow = self.chip("large B: narrow wobble", PASTEL_GREEN, w=5.0, h=0.85, size=24)
        c_narrow.move_to([-3.6, 1.85, 0])
        self.play_t(c_wide.animate.become(c_narrow), run_time=0.6, rate_func=smooth)
        centre = DashedLine([0, -0.9, 0], [0, 1.75, 0], color=GOLD, stroke_width=4)
        self.fade_in(centre)
        plab = place(self.label("centre = p", color=GOLD, size=24), 1.35, 1.55)
        schem = place(self.label("schematic spread, not to scale", color=TEXT_MUTED, size=19), 4.3, 1.9)
        eqm = eq(r"E(\hat p_B)=p,\quad \mathrm{SE}=\sqrt{\dfrac{p(1-p)}{B}}",
                 y=-2.15, size=46)
        self.pulse([eqm], run_time=1.1)
        self.sway([wide], run_time=0.8, dy=0.05)
        self.fade_out(sign, head, ax, wide, c_wide, centre, plab, schem, eqm); self.end_beat()

        # B05 seeded run interval
        self.start_beat(beat["B05"])
        sign = self.signpost("SEEDED RUN · SYNTHETIC")
        head = self.header("159 hits in 1000 pairs")
        seed = place(self.chip("seed 6606 · B = 1000", CYAN, w=5.0, h=0.9, size=26), 0, 2.15)
        counter = place(self.chip("hits: 0", GOLD, w=3.8, h=0.9, size=27), 0, 1.05)
        for n in (53, 106, 159):
            c = self.chip(f"hits: {n}", GOLD, w=3.8, h=0.9, size=27); c.move_to([0, 1.05, 0])
            self.play_t(counter.animate.become(c), run_time=0.55, rate_func=ease_out_cubic)
        # interval bar mapped 0.10..0.22 -> x -5.4..5.4
        def ix(val): return -5.4 + (val-0.10)/0.12*10.8
        bar = Line([ix(0.136), -0.55, 0], [ix(0.136), -0.55, 0], color=CYAN, stroke_width=10)
        self.add(bar)
        self.play_t(bar.animate.become(Line([ix(0.136), -0.55, 0], [ix(0.182), -0.55, 0],
                    color=CYAN, stroke_width=10)), run_time=1.2, rate_func=ease_out_cubic)
        est = Dot(radius=0.14, color=GOLD).move_to([ix(0.159), -0.55, 0]); self.fade_in(est)
        true_m = Dot(radius=0.14, color=PASTEL_GREEN).move_to([ix(0.1667), -0.55, 0]); self.fade_in(true_m)
        lab1 = place(self.label("estimate 0.159", color=GOLD, size=23), ix(0.159)-0.7, -1.25)
        lab2 = place(self.label("exact 0.1667 inside", color=PASTEL_GREEN, size=23), ix(0.1667)+1.15, 0.05)
        eqm = eq(r"\hat p=0.159,\quad \widehat{\mathrm{SE}}\approx0.0116,\quad (0.136,\ 0.182)",
                 y=-2.35, size=42)
        self.pulse([counter, eqm], run_time=1.2)
        self.sway([seed], run_time=1.3, dy=0.06)
        self.fade_out(sign, head, seed, counter, bar, est, true_m, lab1, lab2, eqm); self.end_beat()

        # B06 running path
        self.start_beat(beat["B06"])
        sign = self.signpost("RUNNING AVERAGE · SEED 6606")
        head = self.header("Settling, with wiggles", x=2.6)
        ax = Line([-5.9, -1.45, 0], [5.9, -1.45, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(ax, run_time=0.5)
        def px(B): return -5.7 + B/2100*11.4
        def py(p): return -1.45 + (p-0.09)/0.10*3.3
        exact_ln = DashedLine([px(0), py(1/6), 0], [px(2100), py(1/6), 0],
                              color=PASTEL_GREEN, stroke_width=4)
        self.fade_in(exact_ln)
        elab = place(self.label("exact p = 1/6", color=PASTEL_GREEN, size=22), 2.3, py(1/6)+0.42)
        pts = [[px(B), py(CK[B]), 0] for B in sorted(CK)]
        path = VMobject(color=CYAN, stroke_width=6); path.set_points_as_corners(pts)
        self.play_t(Create(path), run_time=2.6, rate_func=ease_in_out_sine)
        dots = VGroup(*[Dot(radius=0.09, color=GOLD).move_to(p) for p in pts[::5]])
        self.fade_in(dots)
        labs = []
        for B, txt, dy in [(100, "B=100: 0.110", -0.55), (1000, "0.159", -0.55),
                           (2000, "B=2000: 0.167", 0.62)]:
            t = place(self.label(txt, color=GOLD, size=22), px(B), py(CK[B])+dy)
            labs.append(t)
        note = place(self.label("checkpoints every 100 · axis zoomed", color=TEXT_MUTED, size=22), 0, -2.25)
        self.pulse(dots, run_time=1.1)
        self.sway([path], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, ax, exact_ln, elab, path, dots, note, *labs); self.end_beat()

        # B07 pi transfer
        self.start_beat(beat["B07"])
        sign = self.signpost("TRANSFER · SYNTHETIC")
        head = self.header("Darts estimate pi")
        sq = Square(side_length=3.6, stroke_color=CYAN, stroke_width=4,
                    fill_color=SURFACE, fill_opacity=0.45).move_to([-3.3, 0.25, 0])
        self.fade_in(sq)
        arc = VMobject(color=GOLD, stroke_width=6)
        arc.set_points_smoothly([[-5.1+3.6*math.cos(a), -1.55+3.6*math.sin(a), 0]
                                 for a in [i*PI/40 for i in range(21)]])
        arc.set_fill(opacity=0); arc.set_stroke(opacity=0); self.add(arc)
        self.play_t(arc.animate.set_stroke(opacity=1), run_time=0.65, rate_func=smooth)
        import random as _r
        rng = _r.Random(7); darts = []
        for _ in range(46):
            x = -5.01 + rng.random()*3.42; y = -1.46 + rng.random()*3.42
            inside = (x+5.1)**2 + (y+1.55)**2 <= 3.6**2
            d = Dot(radius=0.07, color=PASTEL_GREEN if inside else CORAL).move_to([x, y, 0])
            d.set_opacity(0); self.add(d); darts.append(d)
        self.play_t(*[d.animate.set_opacity(1) for d in darts], run_time=1.4, rate_func=smooth)
        lab = place(self.label("inside = hit \u00b7 46 darts shown", color=PASTEL_GREEN, size=22), -3.3, -2.25)
        c1 = place(self.chip("7919 / 10000 hits", GOLD, w=4.8, h=0.9, size=25), 3.2, 1.75)
        c2 = place(self.chip("pi-hat = 3.1676", CYAN, w=4.8, h=0.9, size=25), 3.2, 0.55)
        c3 = place(self.chip("SE 0.0162: x4 error", CORAL, w=4.8, h=0.9, size=25), 3.2, -0.65)
        eqm = eq(r"\hat\pi=4\hat p_B,\quad (3.136,\ 3.199)\ \text{contains}\ \pi",
                 y=-2.3, size=36, x=3.1)
        self.pulse([c2, eqm], run_time=1.2)
        self.sway(darts, run_time=1.3, dy=0.04)
        self.fade_out(sign, head, sq, arc, lab, c1, c2, c3, eqm, *darts); self.end_beat()

        # B08 seed semantics
        self.start_beat(beat["B08"])
        sign = self.signpost("SEED = FROZEN STREAM")
        head = self.header("Repeatable, not correct")
        rows = []
        for i, (txt, col) in enumerate([("seed 6606 again: 159 hits", PASTEL_GREEN),
                                        ("seed 6607: 171 hits", GOLD),
                                        ("other software: new stream", CYAN)]):
            c = place(self.chip(txt, col, w=5.6, h=0.9, size=25), -3.2, 1.85-1.25*i)
            rows.append(c)
        seal = self.seal([1.15, 1.85, 0], r=0.42); self.fade_in(seal)
        xl = place(self.chip("Excel: no seed, volatile", CORAL, w=4.7, h=0.9, size=24), 3.95, -0.65)
        cross = cross_out(xl)
        note = place(self.label("same seed + same code + same tool only", color=TEXT_MUTED, size=23), 0, -2.35)
        self.pulse(rows, run_time=1.3, factor=1.05)
        self.sway(rows, run_time=1.4, dy=0.05)
        self.fade_out(sign, head, seal, xl, cross, note, *rows); self.end_beat()

        # B09 seed shopping
        self.start_beat(beat["B09"])
        sign = self.signpost("SEED SHOPPING")
        head = self.header("Manufactured agreement")
        chips = []
        for i, txt in enumerate(["seed 1: 0.141", "seed 2: 0.183", "seed 3: 0.166"]):
            c = place(self.chip(txt, GOLD if i == 2 else SURFACE, w=3.9, h=0.9, size=24),
                      -4.3+4.3*i, 1.7)
            chips.append(c)
        pick = place(self.label("kept: flatters theory", color=CORAL, size=24), 4.3, 0.75)
        illus = place(self.label("illustrative seed tries", color=TEXT_MUTED, size=22), -4.3, 0.75)
        cross = cross_out(chips[2])
        bar = Rectangle(width=5.2, height=0.55, fill_color=CORAL, fill_opacity=0.9,
                        stroke_width=0).move_to([-2.6, -0.55, 0]); self.fade_in(bar)
        bar_lab = place(self.label("quoted SE ignores selection", color=CORAL, size=23), 2.9, -0.55)
        self.play_t(bar.animate.become(Rectangle(width=2.2, height=0.55, fill_color=CORAL,
                    fill_opacity=0.9, stroke_width=0).move_to([-4.1, -0.55, 0])),
                    run_time=1.2, rate_func=ease_in_out_sine)
        fix = place(self.chip("fix seed + B beforehand, log both", PASTEL_GREEN, w=7.2, h=0.9, size=25), 0, -1.85)
        seal = self.seal([4.35, -1.85, 0], r=0.4); self.fade_in(seal)
        self.pulse([fix], run_time=1.1)
        self.sway(chips, run_time=0.65, dy=0.05)
        self.fade_out(sign, head, pick, illus, cross, bar, bar_lab, fix, seal, *chips); self.end_beat()

        # B10 choosing B
        self.start_beat(beat["B10"])
        sign = self.signpost("PRECISION FIRST")
        head = self.header("Halving costs fourfold")
        blocks = []
        for i in range(4):
            b = Rectangle(width=1.15, height=1.15, fill_color=COLS[i], fill_opacity=0.9,
                          stroke_width=0).move_to([-4.9+1.45*i, 1.55, 0])
            b.set_opacity(0); self.add(b); blocks.append(b)
        self.play_t(*[b.animate.set_opacity(1) for b in blocks], run_time=0.9, rate_func=smooth)
        blab = place(self.label("B x 4", color=GOLD, size=26), -2.75, 0.55)
        gauge = Rectangle(width=4.6, height=0.55, fill_color=CYAN, fill_opacity=0.9,
                          stroke_width=0).move_to([2.9, 1.55, 0]); self.fade_in(gauge)
        glab = place(self.label("SE halves", color=CYAN, size=26), 2.9, 0.55)
        self.play_t(gauge.animate.become(Rectangle(width=2.3, height=0.55, fill_color=CYAN,
                    fill_opacity=0.9, stroke_width=0).move_to([1.75, 1.55, 0])),
                    run_time=1.3, rate_func=ease_in_out_sine)
        table = []
        for i, txt in enumerate(["SE 0.01: B=2500", "SE 0.005: B=10000", "SE 0.001: B=250000"]):
            c = place(self.chip(txt, PASTEL_PURPLE, w=4.1, h=0.85, size=23), -4.35+4.35*i, -0.85)
            table.append(c)
        note = place(self.label("worst case p = 1/2 · B=1000 buys about ±0.023", color=TEXT_MUTED, size=23), 0, -2.05)
        eqm = eq(r"B\geq\dfrac{p(1-p)}{s^2}", y=-2.85, size=40, color=GOLD)
        self.pulse(table, run_time=1.2, factor=1.05)
        self.sway(blocks, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, blab, gauge, glab, note, eqm, *blocks, *table); self.end_beat()

        # B11 rare events
        self.start_beat(beat["B11"])
        sign = self.signpost("RARE EVENTS")
        head = self.header("Judge precision relatively")
        dots = []
        import random as _r2
        rng = _r2.Random(11)
        for i in range(60):
            d = Dot(radius=0.09, color=SURFACE).move_to(
                [-5.6+rng.random()*6.4, -0.7+rng.random()*2.7, 0])
            d.set_opacity(0); self.add(d); dots.append(d)
        self.play_t(*[d.animate.set_opacity(1) for d in dots], run_time=1.1, rate_func=smooth)
        hit = Dot(radius=0.2, color=GOLD).move_to([-2.4, 0.65, 0]); self.fade_in(hit)
        self.pulse([hit], run_time=1.2, factor=1.35)
        c1 = place(self.chip("p=0.001, B=1000: ~1 hit", CORAL, w=5.4, h=0.9, size=24), 3.35, 1.75)
        c2 = place(self.chip("10% relative: B=99900", GOLD, w=5.4, h=0.9, size=24), 3.35, 0.55)
        c3 = place(self.chip("zero hits: SE = 0 trap", CORAL, w=5.4, h=0.9, size=24), 3.35, -0.65)
        cross = cross_out(c3)
        eqm = eq(r"\dfrac{\mathrm{SE}}{p}\approx\dfrac{1}{\sqrt{Bp}}",
                 y=-2.3, size=44, color=CYAN, x=-2.6)
        self.pulse([c1, c2], run_time=1.1)
        self.sway(dots, run_time=1.3, dy=0.04)
        self.fade_out(sign, head, hit, c1, c2, c3, cross, eqm, *dots); self.end_beat()

        # B12 three errors
        self.start_beat(beat["B12"])
        sign = self.signpost("THREE ERRORS")
        head = self.header("Only one error obeys B")
        bars = []
        for i, (txt, col) in enumerate([("Monte Carlo", PASTEL_GREEN),
                                        ("approximation", GOLD), ("wrong model", CORAL)]):
            b = Rectangle(width=4.8, height=0.62, fill_color=col, fill_opacity=0.9,
                          stroke_width=0).move_to([-3.4, 1.8-1.25*i, 0])
            self.fade_in(b); bars.append(b)
            t = place(self.label(txt, color=col, size=24), 1.35, 1.8-1.25*i)
            bars.append(t)
        self.play_t(bars[0].animate.become(Rectangle(width=1.2, height=0.62,
                    fill_color=PASTEL_GREEN, fill_opacity=0.9, stroke_width=0)
                    .move_to([-5.2, 1.8, 0])), run_time=1.5, rate_func=ease_in_out_sine)
        shrink = place(self.label("shrinks 1/root-B", color=PASTEL_GREEN, size=22), -3.1, 1.8)
        stays = place(self.label("stays · stays", color=CORAL, size=22), -3.4, -1.55)
        eqm = eq(r"P(|\hat p_B-p|\geq\varepsilon)\leq\dfrac{1}{4B\varepsilon^2}\to0",
                 y=-2.45, size=40, color=CYAN)
        self.pulse([eqm], run_time=1.1)
        self.sway(bars[::2], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, shrink, stays, eqm, *bars); self.end_beat()

        # B13 workflow shuffle setup
        self.start_beat(beat["B13"])
        sign = self.signpost("WORKFLOW · SYNTHETIC")
        head = self.header("Shuffle 48 synthetic files")
        toks = []
        for i in range(24):
            s = 1 if i < 21 else 0
            t = self.token(str(s), GOLD if s else SURFACE, r=0.3, size=16)
            if not s: t[1].set_color(TEXT_MUTED)
            t.move_to([-6.0+0.52*(i % 12), 1.95-0.72*(i//12), 0])
            t.set_opacity(0); self.add(t); toks.append(t)
        self.play_t(*[t.animate.set_opacity(1) for t in toks], run_time=0.9, rate_func=smooth)
        self.play_t(*[t.animate.shift(DOWN*0.55) for t in toks],
                    run_time=1.0, rate_func=ease_in_out_sine)
        lab = place(self.label("observed stack: 21 of 24 shortlisted", color=CYAN, size=22), -3.15, -0.55)
        hit = place(self.chip("hit: X >= 21 in one stack", CORAL, w=5.6, h=0.9, size=24), -3.15, -1.6)
        chat = self.window("chat (simulated)", 3.55, 0.75, w=6.1, h=3.7, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["synthetic file, diagnostics",
                                 "seed + B pinned in advance",
                                 "hit, phat, SE defined"],
                                0.95, 1.7, size=20, run_time=0.7, dy=0.62)
        note = place(self.label("adapted from IMS Ch. 11 \u00b7 CC BY-SA 3.0", color=TEXT_MUTED, size=20), 3.55, -1.6)
        self.pulse([hit], run_time=1.1)
        self.sway(toks, run_time=1.3, dy=0.04)
        self.fade_out(sign, head, lab, hit, chat, note, *toks, *lines); self.end_beat()

        # B14 workflow outputs + histogram
        # True-height bars: height = count * scale, no minimum-height
        # floor, so drawn tail proportion is exactly 232/10000 = 0.0232.
        # Console lines are the deck's shipped Python/R output verbatim
        # (values.json py_output_lines / r_output_lines, asserted in
        # verify/compute.py against outputs/shuffle_python.txt and
        # outputs/shuffle_r.txt), intervals and versions included, so
        # the narration claim that both intervals cover the exact
        # referee (shown on screen) is supported on screen.
        self.start_beat(beat["B14"])
        sign = self.signpost("VERBATIM OUTPUT \u00b7 SYNTHETIC")
        head = self.header("232 versus 244 hits", x=2.7)
        counts = {int(k): val for k, val in v["shuffle"]["counts"].items()}
        base = 0.55; scale = 1.65/2409
        bars = []; labs = []
        for i, x in enumerate(range(12, 25)):
            h = counts.get(x, 0)*scale
            col = CORAL if x >= 21 else PASTEL_BLUE
            seed_r = Rectangle(width=0.74, height=h*0.08, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            seed_r.move_to([-5.85+0.92*i, base+h*0.04, 0]); self.add(seed_r); bars.append(seed_r)
            target = Rectangle(width=0.74, height=h, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([-5.85+0.92*i, base+h/2, 0])
            seed_r._target = target
            if x % 2 == 0:
                t = self.label(str(x), color=TEXT_MUTED, size=20)
                t.move_to([-5.85+0.92*i, base-0.34, 0]); t.set_opacity(0); self.add(t); labs.append(t)
            if x >= 21:
                t = self.label(str(counts[x]), color=CORAL, size=19)
                t.move_to([-5.85+0.92*i, base+h+0.3, 0]); t.set_opacity(0); self.add(t); labs.append(t)
        self.play_t(*[b.animate.become(b._target) for b in bars],
                    run_time=1.3, rate_func=ease_out_cubic)
        self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.5, rate_func=smooth)
        row = [self.label("permute, never replace", color=GOLD, size=19),
               self.label("tail X>=21: 232/10000 = 0.0232", color=CORAL, size=19),
               self.label(f"exact referee {v['shuffle']['exact']:.4f}", color=PASTEL_GREEN, size=19)]
        for t, x in zip(row, (-4.85, 0.15, 4.85)):
            t.move_to([x, 2.62, 0]); t.set_opacity(0); self.add(t)
        self.play_t(*[t.animate.set_opacity(1) for t in row], run_time=0.65, rate_func=smooth)
        console = self.window("Python + R console (simulated)", 0, -2.02, w=11.9, h=3.05, color=PASTEL_GREEN)
        self.fade_in(console, run_time=0.5)
        out_py = self.type_lines(v["shuffle"]["py_output_lines"],
                                 -5.65, -1.3, color=PASTEL_GREEN, size=17, run_time=0.28, dy=0.29)
        out_r = self.type_lines(v["shuffle"]["r_output_lines"],
                                -5.65, -2.46, color=GOLD, size=17, run_time=0.28, dy=0.29)
        self.pulse(bars[-4:], run_time=1.0)
        self.sway(bars, run_time=1.1, dy=0.03)
        self.wait_t(1.55)
        self.fade_out(sign, head, console, *row, *bars, *labs, *out_py, *out_r); self.end_beat()

        # B15 CROSS audit
        self.start_beat(beat["B15"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Noise wearing confidence")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.25, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        eqm = eq(r"\mathrm{SE}=\sqrt{\dfrac{(1/6)(5/6)}{100}}\approx0.0373",
                 y=1.05, size=40, color=PASTEL_GREEN, x=-2.75)
        c1 = place(self.chip("0.11 is 1.5 SE low", GOLD, w=4.8, h=0.85, size=24), -3.0, -0.35)
        c2 = place(self.chip("SD 0.154 is not SE", CORAL, w=4.8, h=0.9, size=25), 3.3, 1.05)
        cross = cross_out(c2)
        why = place(self.label("SE 0.00154 at B=10000", color=PASTEL_GREEN, size=23), 3.3, -0.35)
        good = place(self.chip("exact referee: 0.0245 shuffle", CYAN, w=6.2, h=0.9, size=24), 0, -1.65)
        seal = self.seal([3.9, -1.65, 0], r=0.42); self.fade_in(seal)
        self.pulse([good, eqm], run_time=1.2)
        self.sway(rail, run_time=1.2, dy=0.05)
        self.fade_out(sign, head, eqm, c1, c2, cross, why, good, seal, *rail); self.end_beat()

        # B16 harder unanswered EXTENSION
        self.start_beat(beat["B16"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("A hundredfold more runs")
        c1 = place(self.chip("B: 1000 -> 100000", GOLD, w=5.4, h=0.95, size=26), 0, 1.85)
        pairs = [dice_pair(-4.4+2.2*i, 0.55, a, b, COLS[i % 5])
                 for i, (a, b) in enumerate([(4, 6), (2, 2), (6, 6), (1, 3), (5, 5)])]
        for t in pairs: self.add(t)
        self.play_t(*[t.animate.shift(DOWN*0.35) for t in pairs],
                    run_time=1.0, rate_func=ease_in_out_sine)
        chips = []
        for i, (txt, col) in enumerate([("SE stays put", PASTEL_BLUE),
                                        ("SE shrinks tenfold", GOLD),
                                        ("SE shrinks 100-fold", CORAL)]):
            c = place(self.chip(txt, col, w=4.1, h=0.9, size=23), -4.35+4.35*i, -1.35)
            chips.append(c)
        q = place(self.token("?", GOLD, r=0.55, size=26), -6.0, 2.15)
        self.pulse([*chips, q], run_time=1.3, factor=1.06)
        self.sway(pairs, run_time=1.4, dy=0.06)
        self.fade_out(sign, head, c1, q, *pairs, *chips); self.end_beat()

        # B17 takeaway
        self.start_beat(beat["B17"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("State how far you might miss")
        chips = []
        for i, (txt, col) in enumerate([("seed", CYAN), ("B", GOLD),
                                        ("tool", PASTEL_GREEN), ("version", PASTEL_PURPLE)]):
            c = place(self.chip(txt, col, w=2.7, h=0.9, size=25), -4.65+3.1*i, 1.75)
            chips.append(c)
            s = self.seal([-4.65+3.1*i, 0.85, 0], r=0.32); self.fade_in(s, run_time=0.45)
            chips.append(s)
        eqm = eq(r"\hat p_B\pm1.96\sqrt{\dfrac{\hat p_B(1-\hat p_B)}{B}}",
                 y=-0.55, size=50, color=PASTEL_GREEN)
        rule = Line([-3.4, -1.55, 0], [-3.4, -1.55, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -1.55, 0], [3.4, -1.55, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        note = place(self.label("repeatability from seeds · precision from B", color=GOLD, size=25), 0, -2.35)
        self.pulse([eqm, note], run_time=1.2)
        self.sway(chips[::2], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, eqm, rule, note, *chips); self.end_beat()

        # B18 credits
        self.start_beat(beat["B18"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.35, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -1.15, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.75, 0])
        line4 = self.label("Shuffle design adapted from Introduction to Modern Statistics, Ch. 11",
                           color=TEXT_MUTED, size=21)
        line4.move_to([0, -2.5, 0])
        line5 = self.label("CC BY-SA 3.0 \u00b7 shared under the same licence",
                           color=TEXT_MUTED, size=21)
        line5.move_to([0, -3.0, 0])
        for m in (logo, line1, line2, line3, line4, line5): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), line1.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1),
                    line4.animate.set_opacity(1), line5.animate.set_opacity(1),
                    run_time=0.9, rate_func=smooth)
        self.wait_t(2.7)
        self.fade_out(logo, line1, line2, line3, line4, line5, run_time=0.4); self.end_beat()
