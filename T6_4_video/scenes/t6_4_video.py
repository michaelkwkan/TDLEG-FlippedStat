import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - probability is shaded area under the curve over an
# interval (height x width exact only if flat, approx. if narrow; GB-64-001);
# density height is per-unit crowding, exact instants get zero, flat and
# decaying curves differ only in how unit area is spread, exponential tail
# resets only under constant hazard. Deck examples only; B15 EXTENSION
# narrow-window variant unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T6_4_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.46,'B02':1.31,'B03':1.42,'B04':1.47,'B05':1.19,
                   'B06':1.25,'B07':1.35,'B08':1.34,'B09':1.17,'B10':1.33,
                   'B11':1.41,'B12':1.78,'B13':1.58,'B14':1.26,'B15':1.40,
                   'B16':1.52}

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
        def eq(tex, y=-2.55, size=44, color=GOLD, x=0.0):
            m = MathTex(tex, color=color).scale(size/44); m.set_color(color)
            m.move_to([x, y, 0])
            self.fade_in(m); return m
        # density plot helpers: x in [xmin,xmax] -> screen, f in [0,ymax]
        def mapper(xmin, xmax, ymax, base=-1.55, x0=-5.8, x1=5.8, h=3.3):
            def mp(x, y):
                return [x0 + (x - xmin) / (xmax - xmin) * (x1 - x0),
                        base + min(y, ymax) / ymax * h, 0]
            return mp
        def curve_mob(f, xmin, xmax, mp, color=CYAN, n=90):
            pts = [mp(xmin + (xmax - xmin) * i / n,
                      f(xmin + (xmax - xmin) * i / n)) for i in range(n + 1)]
            vm = VMobject(color=color, stroke_width=6)
            vm.set_points_smoothly(pts); vm.set_fill(opacity=0); return vm
        def shade_mob(f, a, b, mp, color=GOLD, opacity=0.45, n=60):
            pts = [mp(a, 0)] + [mp(a + (b - a) * i / n, f(a + (b - a) * i / n))
                                for i in range(n + 1)] + [mp(b, 0)]
            vm = VMobject(fill_color=color, fill_opacity=opacity,
                          stroke_width=0)
            vm.set_points_as_corners(pts + [pts[0]]); return vm
        def axis_line(base=-1.55, x0=-5.8, x1=5.8):
            ln = Line([x0, base, 0], [x1, base, 0], color=TEXT_MUTED,
                      stroke_width=3)
            self.fade_in(ln, run_time=0.5); return ln
        def tick(mp, x, text, base=-1.55, color=TEXT_MUTED):
            t = self.label(text, color=color, size=21)
            t.move_to([mp(x, 0)[0], base - 0.34, 0]); t.set_opacity(0)
            self.add(t)
            self.play_t(t.animate.set_opacity(1), run_time=0.45, rate_func=smooth)
            return t
        def grow_shade(f, a, b, mp, color=GOLD):
            seed = shade_mob(f, a, a + 1e-6, mp, color=color)
            self.add(seed)
            self.play_t(seed.animate.become(shade_mob(f, a, b, mp, color=color)),
                        run_time=1.6, rate_func=ease_out_cubic)
            return seed
        exp05 = lambda t: 0.5 * math.exp(-0.5 * t)

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Height Is Not Probability", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.4 · Continuous random variables", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative answer
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · INVENTED")
        head = self.header("Confident, twice slipped")
        c1 = place(self.chip("f(3) ~ 0.11 -> 11% exactly?", GOLD, w=5.7, h=0.95, size=24), -3.35, 1.95)
        c2 = place(self.chip("mean 2 -> half by 2?", CORAL, w=5.0, h=0.95, size=24), 3.45, 1.95)
        mp = mapper(0, 8, 0.55)
        ax = axis_line()
        cur = curve_mob(exp05, 0, 8, mp); self.fade_in(cur)
        sh = grow_shade(exp05, 0, 2, mp, color=CORAL)
        lab = place(self.label("area by 2 hours: half?", color=CORAL, size=24), 0, -2.15)
        q = place(self.token("?", GOLD, r=0.5, size=26), 5.2, 0.6)
        self.pulse([c1, c2], run_time=1.2)
        self.sway([cur, sh], run_time=1.4, dy=0.04)
        self.fade_out(sign, head, c1, c2, ax, cur, sh, lab, q); self.end_beat()

        # B02 predict synthetic platform
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT · SYNTHETIC")
        head = self.header("Trains each six minutes")
        mp = mapper(0, 6, 0.22)
        ax = axis_line()
        rect_pts = [mp(0, 0), mp(0, 1/6), mp(6, 1/6), mp(6, 0)]
        rect = VMobject(color=CYAN, stroke_width=5, fill_color=CYAN,
                        fill_opacity=0.10)
        rect.set_points_as_corners(rect_pts + [rect_pts[0]]); rect.set_fill(CYAN, opacity=0.10)
        self.fade_in(rect)
        bracket = Line(mp(1, 1/6), mp(2.5, 1/6), color=GOLD, stroke_width=8)
        bracket.shift(UP * 0.35); self.fade_in(bracket)
        blab = place(self.label("1 to 2.5 min: ?", color=GOLD, size=24),
                     mp(1.75, 0)[0], mp(0, 1/6)[1] + 0.85)
        dot = Dot(radius=0.14, color=CORAL).move_to(mp(3, 1/6))
        self.add(dot)
        self.play_t(dot.animate.shift(UP * 0.35), run_time=0.5,
                    rate_func=ease_out_bounce)
        dlab = place(self.label("exactly 3: ?", color=CORAL, size=24),
                     mp(3, 0)[0] + 1.3, mp(0, 1/6)[1] + 0.85)
        ticks = [tick(mp, x, str(x)) for x in (0, 3, 6)]
        chips = []
        for i, (txt, col) in enumerate([("both positive", PASTEL_BLUE),
                                        ("one is zero", GOLD),
                                        ("both zero", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.6, h=0.85, size=23),
                               -4.2 + 4.2 * i, -2.62))
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.sway([rect], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, ax, rect, bracket, blab, dot, dlab,
                      *ticks, *chips); self.end_beat()

        # B03 exact point zero, rounded record
        self.start_beat(beat["B03"])
        sign = self.signpost("WIDTH VANISHES")
        head = self.header("Exactly five: zero area")
        mp = mapper(3, 7, 0.3)
        f3 = lambda t: 0.22 * math.exp(-0.18 * (t - 3))
        ax = axis_line()
        cur = curve_mob(f3, 3, 7, mp); self.fade_in(cur)
        win = shade_mob(f3, 4.0, 6.0, mp, color=GOLD); self.add(win)
        for a, b in [(4.5, 5.5), (4.9, 5.1), (5.0, 5.0)]:
            self.play_t(win.animate.become(
                shade_mob(f3, a, max(b, a + 1e-6), mp, color=GOLD)),
                run_time=1.1, rate_func=ease_in_out_sine)
        line5 = Line(mp(5, 0), mp(5, f3(5)), color=CORAL, stroke_width=6)
        self.fade_in(line5)
        lab = place(self.label("width zero, area zero", color=CORAL, size=24),
                    mp(5, 0)[0] + 2.2, 0.9)
        self.play_t(win.animate.become(shade_mob(f3, 4.5, 5.5, mp,
                                                 color=PASTEL_GREEN)),
                    run_time=1.2, rate_func=ease_out_cubic)
        lab2 = place(self.label("rounded 5: 4.5 to 5.5", color=PASTEL_GREEN,
                                size=24), mp(5, 0)[0] - 2.4, 0.9)
        eqm = eq(r"P(T=5)=\int_{5}^{5}f(t)\,dt=0", y=-2.55, size=46)
        self.pulse([win, eqm], run_time=1.2)
        self.fade_out(sign, head, ax, cur, win, line5, lab, lab2, eqm)
        self.end_beat()

        # B04 area is probability, exp(0.5) shade 2-5
        self.start_beat(beat["B04"])
        sign = self.signpost("AREA IS PROBABILITY")
        head = self.header("Shade two to five hours")
        mp = mapper(0, 8, 0.55)
        ax = axis_line()
        cur = curve_mob(exp05, 0, 8, mp); self.fade_in(cur)
        sh = grow_shade(exp05, 2, 5, mp, color=GOLD)
        ticks = [tick(mp, x, str(x)) for x in (0, 2, 5, 8)]
        c1 = place(self.chip("shaded area = 0.2858", GOLD, w=5.8, h=0.9, size=25), 0.6, 1.55)
        c2 = place(self.chip("f(0)=0.5 per hour: height", CYAN, w=6.4, h=0.9, size=24), -2.6, 2.45)
        eqm = eq(r"P(a<X<b)=\int_{a}^{b}f(x)\,dx", y=-2.55, size=46,
                 color=PASTEL_GREEN)
        self.pulse([sh, c1], run_time=1.2)
        self.sway([cur], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, ax, cur, sh, c1, c2, eqm, *ticks)
        self.end_beat()

        # B05 heights above one
        self.start_beat(beat["B05"])
        sign = self.signpost("HEIGHT ABOVE ONE")
        head = self.header("Tall, narrow, legal")
        # uniform(0,0.5) f=2 rectangle left; exp rate 3 curve right
        mpL = mapper(0, 1, 2.4, x0=-5.8, x1=-0.6)
        axL = axis_line(x0=-5.8, x1=-0.6)
        pts = [mpL(0, 0), mpL(0, 2), mpL(0.5, 2), mpL(0.5, 0)]
        rect = VMobject(color=GOLD, stroke_width=5, fill_color=GOLD,
                        fill_opacity=0.4)
        rect.set_points_as_corners(pts + [pts[0]])
        seed = rect.copy(); seed.stretch(0.02, 1, about_point=mpL(0.25, 0))
        self.add(seed)
        self.play_t(seed.animate.become(rect), run_time=1.4,
                    rate_func=ease_out_cubic)
        labL = place(self.label("f = 2, width 0.5", color=GOLD, size=23),
                     -3.2, 2.35)
        mpR = mapper(0, 2, 3.4, x0=0.6, x1=5.8)
        axR = axis_line(x0=0.6, x1=5.8)
        f3r = lambda t: 3 * math.exp(-3 * t)
        cur = curve_mob(f3r, 0, 2, mpR, color=CORAL); self.fade_in(cur)
        sh = grow_shade(f3r, 0, 2, mpR, color=CORAL)
        labR = place(self.label("f(0) = 3 per unit", color=CORAL, size=23),
                     3.2, 2.35)
        seal1 = self.seal([-3.2, -2.35, 0], r=0.38); self.fade_in(seal1)
        seal2 = self.seal([3.2, -2.35, 0], r=0.38); self.fade_in(seal2)
        note = place(self.label("total area = 1 each", color=PASTEL_GREEN,
                                size=24), 0, -2.35)
        self.pulse([seed, sh], run_time=1.2)
        self.sway([cur], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, axL, axR, seed, labL, cur, sh, labR,
                      seal1, seal2, note); self.end_beat()

        # B06 triangular density
        self.start_beat(beat["B06"])
        sign = self.signpost("ILLUSTRATIVE · RISING")
        head = self.header("Midpoint, quarter area")
        mp = mapper(0, 10, 0.24)
        tri = lambda x: x / 50
        ax = axis_line()
        cur = curve_mob(tri, 0, 10, mp, color=PASTEL_PURPLE); self.fade_in(cur)
        sh = grow_shade(tri, 0, 5, mp, color=GOLD)
        rest = shade_mob(tri, 5, 10, mp, color=PASTEL_BLUE, opacity=0.3)
        self.fade_in(rest)
        ticks = [tick(mp, x, str(x)) for x in (0, 5, 10)]
        hline = Line(mp(5, 0), mp(5, 0.10), color=CORAL, stroke_width=6)
        self.fade_in(hline)
        c1 = place(self.chip("f(5)=0.10 per minute", CORAL, w=6.0, h=0.9, size=24), -2.4, 2.45)
        c2 = place(self.chip("area below 5 = 0.25", GOLD, w=5.6, h=0.9, size=24), 3.2, 1.35)
        eqm = eq(r"P(X<5)=\int_{0}^{5}\dfrac{x}{50}\,dx=\dfrac{25}{100}=0.25",
                 y=-2.6, size=42, color=PASTEL_GREEN)
        self.pulse([sh, c2], run_time=1.2)
        self.sway([cur], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, cur, sh, rest, hline, c1, c2, eqm,
                      *ticks); self.end_beat()

        # B07 uniform bus
        self.start_beat(beat["B07"])
        sign = self.signpost("ILLUSTRATIVE · FLAT")
        head = self.header("Area is length share")
        mp = mapper(0, 10, 0.14)
        ax = axis_line()
        pts = [mp(0, 0), mp(0, 0.1), mp(10, 0.1), mp(10, 0)]
        rect = VMobject(color=CYAN, stroke_width=5, fill_color=CYAN,
                        fill_opacity=0.10)
        rect.set_points_as_corners(pts + [pts[0]]); rect.set_fill(CYAN, opacity=0.10); self.fade_in(rect)
        block_pts = [mp(2, 0), mp(2, 0.1), mp(5, 0.1), mp(5, 0)]
        block = VMobject(color=GOLD, stroke_width=0, fill_color=GOLD,
                         fill_opacity=0.5)
        block.set_points_as_corners(block_pts + [block_pts[0]])
        seed = block.copy(); seed.stretch(0.02, 0, about_point=mp(2, 0))
        self.add(seed)
        self.play_t(seed.animate.become(block), run_time=1.5,
                    rate_func=ease_out_cubic)
        ticks = [tick(mp, x, str(x)) for x in (0, 2, 5, 10)]
        c1 = place(self.chip("f = 0.1 per minute", CYAN, w=5.4, h=0.9, size=24), -3.1, 2.45)
        c2 = place(self.chip("P(2<W<5) = 0.30", GOLD, w=5.2, h=0.9, size=24), 3.1, 2.45)
        eqm = eq(r"P(2<W<5)=\dfrac{5-2}{10}=0.30,\quad \mathrm{SD}\approx2.89",
                 y=-2.6, size=42, color=PASTEL_GREEN)
        self.pulse([seed, c2], run_time=1.2)
        self.sway([rect], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, rect, seed, c1, c2, eqm, *ticks)
        self.end_beat()

        # B08 HK synthetic uniform answer
        self.start_beat(beat["B08"])
        sign = self.signpost("SYNTHETIC PLATFORM")
        head = self.header("Shading answers predict")
        mp = mapper(0, 6, 0.22)
        ax = axis_line()
        pts = [mp(0, 0), mp(0, 1/6), mp(6, 1/6), mp(6, 0)]
        rect = VMobject(color=CYAN, stroke_width=5, fill_color=CYAN,
                        fill_opacity=0.10)
        rect.set_points_as_corners(pts + [pts[0]]); rect.set_fill(CYAN, opacity=0.10); self.fade_in(rect)
        block_pts = [mp(1, 0), mp(1, 1/6), mp(2.5, 1/6), mp(2.5, 0)]
        block = VMobject(color=GOLD, stroke_width=0, fill_color=GOLD,
                         fill_opacity=0.55)
        block.set_points_as_corners(block_pts + [block_pts[0]])
        seed = block.copy(); seed.stretch(0.02, 0, about_point=mp(1, 0))
        self.add(seed)
        self.play_t(seed.animate.become(block), run_time=1.5,
                    rate_func=ease_out_cubic)
        sweep = Line(mp(5, 0), mp(5, 1/6), color=PASTEL_GREEN, stroke_width=6)
        self.fade_in(sweep)
        ticks = [tick(mp, x, str(x)) for x in (0, 1, 2.5, 5, 6)]
        c1 = place(self.chip("shade = 0.2500", GOLD, w=4.8, h=0.9, size=24), -3.4, 2.45)
        c2 = place(self.chip("P(W≤5)=0.8333", PASTEL_GREEN, w=5.2, h=0.9, size=24), 2.9, 2.45)
        eqm = eq(r"f(w)=\dfrac{1}{6}\ \text{per minute},\quad P(W=3)=0",
                 y=-2.6, size=42)
        self.pulse([seed, c1], run_time=1.2)
        self.sway([rect], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, rect, seed, sweep, c1, c2, eqm,
                      *ticks); self.end_beat()

        # B09 exponential median vs mean
        self.start_beat(beat["B09"])
        sign = self.signpost("EXPONENTIAL AREA")
        head = self.header("Median left of mean")
        mp = mapper(0, 8, 0.55)
        ax = axis_line()
        cur = curve_mob(exp05, 0, 8, mp); self.fade_in(cur)
        left = grow_shade(exp05, 0, 1.386, mp, color=PASTEL_GREEN)
        tail = shade_mob(exp05, 3, 8, mp, color=CORAL, opacity=0.45)
        self.fade_in(tail)
        med = Line(mp(1.386, 0), mp(1.386, exp05(1.386)), color=PASTEL_GREEN,
                   stroke_width=6); self.fade_in(med)
        mean_l = Line(mp(2, 0), mp(2, exp05(2)), color=GOLD, stroke_width=6)
        self.fade_in(mean_l)
        ticks = [tick(mp, x, str(x)) for x in (0, 1, 3, 8)]
        c1 = place(self.chip("median 1.386 h: half area", PASTEL_GREEN, w=6.6, h=0.9, size=23), -2.6, 2.45)
        c2 = place(self.chip("mean = SD = 2 h", GOLD, w=5.0, h=0.9, size=24), 3.4, 2.45)
        eqm = eq(r"P(T\leq1)=0.3935,\quad P(T>3)=0.2231", y=-2.6, size=42)
        self.pulse([left, tail], run_time=1.2)
        self.sway([cur], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, cur, left, tail, med, mean_l, c1, c2,
                      eqm, *ticks); self.end_beat()

        # B10 rate morph
        self.start_beat(beat["B10"])
        sign = self.signpost("RATE SQUEEZES AREA")
        head = self.header("Faster rate, earlier waits")
        mp = mapper(0, 8, 1.1)
        ax = axis_line()
        slow = curve_mob(exp05, 0, 8, mp, color=PASTEL_BLUE); self.fade_in(slow)
        tail = shade_mob(exp05, 3, 8, mp, color=CORAL, opacity=0.45)
        self.fade_in(tail)
        # both curves stay displayed: the blue lambda=0.5 curve keeps its
        # tail shade underneath it while a green copy squeezes to lambda=1
        fast_f = lambda t: math.exp(-t)
        fast = curve_mob(fast_f, 0, 8, mp, color=PASTEL_GREEN)
        morph = curve_mob(exp05, 0, 8, mp, color=PASTEL_GREEN)
        self.add(morph); self.bring_to_front(slow, morph)
        self.play_t(morph.animate.become(fast), run_time=1.8,
                    rate_func=ease_in_out_sine)
        ticks = [tick(mp, x, str(x)) for x in (0, 3, 8)]
        c1 = place(self.chip("λ = 0.5: mean 2 h", PASTEL_BLUE, w=5.8, h=0.9, size=24), -3.1, 2.45)
        c2 = place(self.chip("λ = 1: mean 1 h", PASTEL_GREEN, w=5.4, h=0.9, size=24), 3.2, 2.45)
        eqm = eq(r"\text{mean}=\dfrac{1}{\lambda},\quad P(T>3)=0.2231\ (\lambda=0.5)",
                 y=-2.6, size=40)
        self.pulse([eqm], run_time=1.2)
        self.sway([c1, c2], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, slow, morph, tail, c1, c2, eqm, *ticks)
        self.end_beat()

        # B11 memoryless tail reset vs uniform
        self.start_beat(beat["B11"])
        sign = self.signpost("TAIL RESETS?")
        head = self.header("Two hours buy no progress")
        mp = mapper(0, 8, 0.55)
        ax = axis_line()
        cur = curve_mob(exp05, 0, 8, mp); self.fade_in(cur)
        tail5 = shade_mob(exp05, 5, 8, mp, color=CORAL, opacity=0.5)
        self.fade_in(tail5)
        tail3 = shade_mob(exp05, 3, 8, mp, color=GOLD, opacity=0.4)
        self.play_t(tail5.animate.become(tail3), run_time=1.6,
                    rate_func=ease_in_out_sine)
        ticks = [tick(mp, x, str(x)) for x in (0, 2, 3, 5, 8)]
        c1 = place(self.chip("uniform bus remembers: 0.40", CYAN, w=7.0, h=0.9, size=23), 0, 2.45)
        eqm = eq(r"P(T>5\mid T>2)=\dfrac{P(T>5)}{P(T>2)}=P(T>3)=0.2231",
                 y=-2.6, size=40, color=PASTEL_GREEN)
        self.pulse([tail5, eqm], run_time=1.2)
        self.sway([cur], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, cur, tail5, c1, eqm, *ticks)
        self.end_beat()

        # B12 constant hazard assumption
        self.start_beat(beat["B12"])
        sign = self.signpost("ASSUMPTION, NOT LAW")
        head = self.header("Constant hazard must earn it")
        haz = Line([-5.6, 1.55, 0], [5.6, 1.55, 0], color=GOLD,
                   stroke_width=6)
        self.fade_in(haz)
        hlab = place(self.label("hazard stays flat", color=GOLD, size=24),
                     0, 2.15)
        toks = []
        for i, (txt, col) in enumerate([("decay", PASTEL_GREEN),
                                        ("arrivals", CYAN),
                                        ("repairing", CORAL),
                                        ("wearing out", CORAL),
                                        ("recovering", CORAL)]):
            t = self.token(txt, col, r=0.62, size=16)
            t.move_to([-4.8 + 2.4 * i, 1.15, 0]); self.add(t); toks.append(t)
            self.play_t(t.animate.move_to([-4.8 + 2.4 * i, 0.45, 0]),
                        run_time=0.42, rate_func=ease_out_bounce)
        groups = []
        for i, txt in enumerate(["waited 0 h", "waited 2 h", "waited 4 h"]):
            c = place(self.chip(txt + ": remaining?", COLS[i], w=3.9, h=0.85,
                                size=22), -4.2 + 4.2 * i, -1.15)
            groups.append(c)
        note = place(self.label("same remaining shape, or reject",
                                color=PASTEL_GREEN, size=24), 0, -2.3)
        self.pulse(groups, run_time=1.2, factor=1.07)
        self.sway(toks, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, haz, hlab, note, *toks, *groups)
        self.end_beat()

        # B13 workflow generic
        self.start_beat(beat["B13"])
        sign = self.signpost("WORKFLOW · GENERIC TOOL")
        head = self.header("Diagnostics before areas")
        chat = self.window("chat (simulated)", -3.55, 0.55, w=6.1, h=3.9, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["file: synthetic wait models",
                                 "-99 = not applicable, stated",
                                 "events + units named, R + Python"],
                                -6.15, 1.55, size=19, run_time=0.7, dy=0.62)
        console = self.window("console (simulated)", 3.55, 0.55, w=6.1, h=3.9, color=PASTEL_GREEN)
        self.fade_in(console)
        out = self.type_lines(v["workflow"]["output_lines"], 0.80, 1.75,
                              color=PASTEL_GREEN, size=16, run_time=0.7, dy=0.58)
        trap = place(self.chip("R rate=0.30 · Python scale=3.3333", GOLD, w=8.2, h=0.8, size=23), 0, -2.45)
        seal = self.seal([5.1, -2.45, 0], r=0.38); self.fade_in(seal)
        self.pulse([trap], run_time=1.1)
        self.sway([chat, console], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, chat, console, trap, seal, *lines, *out)
        self.end_beat()

        # B14 CROSS audit
        self.start_beat(beat["B14"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Both slips fail")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6 + 0.85 * i, 2.25, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN * 0.18), run_time=0.4, rate_func=ease_out_bounce)
        c1 = place(self.chip("11% exactly 3 h?", CORAL, w=5.2, h=0.9, size=24), -3.3, 1.15)
        cross1 = cross_out(c1)
        good1 = place(self.chip("f(3)=0.1116 per hour", PASTEL_GREEN, w=5.8, h=0.9, size=23), -3.4, -0.15)
        c2 = place(self.chip("half by 2 h?", CORAL, w=4.8, h=0.9, size=24), 3.3, 1.15)
        cross2 = cross_out(c2)
        good2 = place(self.chip("P(T≤2) = 0.6321", GOLD, w=5.4, h=0.9, size=24), 3.3, -0.15)
        seal = self.seal([6.35, 0.55, 0], r=0.32); self.fade_in(seal)
        med = place(self.chip("median 1.386 h · P(T=3)=0", CYAN, w=7.2, h=0.85, size=23), 0, -1.55)
        self.pulse([good1, good2], run_time=1.2)
        self.sway(rail, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, c1, cross1, good1, c2, cross2, good2,
                      seal, med, *rail); self.end_beat()

        # B15 harder unanswered EXTENSION narrow window
        self.start_beat(beat["B15"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Shrink window tenfold")
        mp = mapper(0, 6, 0.34)
        hkf = lambda t: 0.30 * math.exp(-0.30 * t)
        ax = axis_line()
        cur = curve_mob(hkf, 0, 6, mp, color=CYAN); self.fade_in(cur)
        sh = grow_shade(hkf, 1.9, 2.1, mp, color=GOLD)
        self.play_t(sh.animate.become(shade_mob(hkf, 1.99, 2.01, mp,
                                                color=CORAL)),
                    run_time=1.6, rate_func=ease_in_out_sine)
        ticks = [tick(mp, x, str(x)) for x in (0, 2)]
        c1 = place(self.chip("1.9 to 2.1: area 0.0329", GOLD, w=6.4, h=0.9, size=24), 0, 2.45)
        chips = []
        for i, (txt, col) in enumerate([("stays similar", PASTEL_BLUE),
                                        ("falls ~tenfold", GOLD),
                                        ("vanishes instantly", CORAL)]):
            chips.append(place(self.chip(txt, col, w=4.0, h=0.85, size=22),
                               -4.2 + 4.2 * i, -2.45))
        q = place(self.token("?", GOLD, r=0.5, size=26), mp(2, 0)[0], 0.75)
        self.pulse(chips + [q], run_time=1.3, factor=1.07)
        self.sway([cur], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, cur, sh, c1, q, *ticks, *chips)
        self.end_beat()

        # B16 takeaway
        self.start_beat(beat["B16"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Shade the interval first")
        mpL = mapper(0, 6, 0.22, base=-0.9, x0=-5.9, x1=-0.5, h=2.4)
        axL = axis_line(base=-0.9, x0=-5.9, x1=-0.5)
        pts = [mpL(0, 0), mpL(0, 1/6), mpL(6, 1/6), mpL(6, 0)]
        rect = VMobject(color=CYAN, stroke_width=5, fill_color=CYAN,
                        fill_opacity=0.10)
        rect.set_points_as_corners(pts + [pts[0]]); rect.set_fill(CYAN, opacity=0.10); self.fade_in(rect)
        block_pts = [mpL(1, 0), mpL(1, 1/6), mpL(2.5, 1/6), mpL(2.5, 0)]
        block = VMobject(color=GOLD, stroke_width=0, fill_color=GOLD,
                         fill_opacity=0.55)
        block.set_points_as_corners(block_pts + [block_pts[0]])
        self.fade_in(block)
        mpR = mapper(0, 8, 0.55, base=-0.9, x0=0.5, x1=5.9, h=2.4)
        axR = axis_line(base=-0.9, x0=0.5, x1=5.9)
        cur = curve_mob(exp05, 0, 8, mpR, color=PASTEL_GREEN)
        self.fade_in(cur)
        sh = grow_shade(exp05, 2, 5, mpR, color=GOLD)
        eqm = eq(r"\text{area under curve over interval}=\text{probability}",
                 y=-2.05, size=40)
        qual = place(self.label("height × width: exact only if flat, ≈ if narrow",
                                color=TEXT_MUTED, size=23), 0, -2.62)
        rule = Line([-3.4, -3.0, 0], [-3.4, -3.0, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -3.0, 0], [3.4, -3.0, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        self.pulse([block, sh, eqm, qual], run_time=1.2)
        self.sway([rect, cur], run_time=0.55, dy=0.04)  # shortened: qual fade added (GB-64-001)
        self.fade_out(sign, head, axL, axR, rect, block, cur, sh, eqm, qual, rule)
        self.end_beat()

        # B17 credits
        self.start_beat(beat["B17"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.35, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -1.15, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.75, 0])
        for m in (logo, line1, line2, line3): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), line1.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(1.6)
        self.fade_out(logo, line1, line2, line3, run_time=0.9); self.end_beat()
