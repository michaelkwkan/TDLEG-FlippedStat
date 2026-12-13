import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - lambda is the expected count in a stated window and
# fixes centre AND variance together (E=Var=lambda); variance far above
# the mean fingerprints a wandering rate. Deck examples only;
# B14 two-hour variant EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T6_3_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.58,'B02':1.53,'B03':1.54,'B04':1.44,'B05':1.31,
                   'B06':1.37,'B07':1.50,'B08':1.38,'B09':1.68,'B10':1.79,
                   'B11':1.31,'B12':1.96,'B13':1.48,'B14':1.33,'B15':1.61}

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

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        PMF = v["clinic"]["pmf"]; PMF2 = v["pmf_lambda2"]; PMF4 = v["pmf_lambda4"]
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
        def axis(base=-1.55):
            ln = Line([-6.3, base, 0], [6.3, base, 0], color=TEXT_MUTED, stroke_width=3)
            self.fade_in(ln, run_time=0.5); return ln
        def grow_bars(ps, xs, base=-1.55, scale=8.5, width=0.8, colors=None,
                      labels=True, value_labels=()):
            colors = colors or [PASTEL_BLUE] * len(ps)
            seeds, targets = [], []
            for i, p in enumerate(ps):
                h = max(p * scale, 0.05)
                t = Rectangle(width=width, height=h, fill_color=colors[i],
                              fill_opacity=0.9, stroke_width=0)
                t.move_to([xs[i], base + h / 2, 0]); targets.append(t)
                s = Rectangle(width=width, height=0.05, fill_color=colors[i],
                              fill_opacity=0.9, stroke_width=0)
                s.move_to([xs[i], base + 0.025, 0]); self.add(s); seeds.append(s)
            self.play_t(*[s.animate.become(t) for s, t in zip(seeds, targets)],
                        run_time=1.7, rate_func=ease_out_cubic)
            labs = []
            if labels:
                for i in range(len(ps)):
                    x = self.label(str(i), color=TEXT_MUTED, size=21)
                    x.move_to([xs[i], base - 0.34, 0]); x.set_opacity(0)
                    self.add(x); labs.append(x)
            for i in value_labels:
                t = self.label(f"{ps[i]:.4f}", color=GOLD, size=21)
                t.move_to([xs[i], base + ps[i] * scale + 0.3, 0])
                t.set_opacity(0); self.add(t); labs.append(t)
            if labs:
                self.play_t(*[t.animate.set_opacity(1) for t in labs],
                            run_time=0.7, rate_func=smooth)
            return seeds, labs
        def hour_window(cx=0.0, cy=0.55, w=9.6, h=1.7, color=CYAN):
            box = RoundedRectangle(corner_radius=0.2, width=w, height=h,
                                   fill_color=SURFACE, fill_opacity=0.5,
                                   stroke_color=color, stroke_width=3)
            box.move_to([cx, cy, 0]); return box

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("One Rate, Two Jobs", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.3 · Poisson distribution and rare events", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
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
        c1 = place(self.chip("lambda = 0.01", GOLD, w=4.2, h=0.95, size=27), -3.1, 1.9)
        c2 = place(self.chip("1 - P(X<=6) ~ 0", CORAL, w=4.6, h=0.95, size=27), 3.1, 1.9)
        win = hour_window(cy=0.35); self.fade_in(win)
        dots = []
        for i, dx in enumerate((-3.6, -2.2, -0.7, 0.9, 2.4, 3.8)):
            d = self.token("call", COLS[i % 5], r=0.42, size=16)
            d.move_to([dx, 1.35, 0]); self.add(d); dots.append(d)
            self.play_t(d.animate.move_to([dx, 0.35, 0]), run_time=0.42,
                        rate_func=ease_out_bounce)
        q = place(self.token("busy?", GOLD, r=0.62, size=18), 0, -1.45)
        self.pulse([c1, c2], run_time=1.2)
        self.sway(dots, run_time=1.5, dy=0.06)
        self.pulse([q], run_time=1.1)
        self.fade_out(sign, head, c1, c2, win, q, *dots); self.end_beat()

        # B02 predict clinic
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT · ILLUSTRATIVE")
        head = self.header("Average 3.2 calls hourly")
        win = hour_window(cy=1.15); self.fade_in(win)
        dots = []
        for i, dx in enumerate((-4.0, -2.9, -1.5, -0.2, 1.2, 2.6, 4.0)):
            d = Dot(radius=0.17, color=COLS[i % 5]); d.move_to([dx, 2.25, 0])
            self.add(d); dots.append(d)
            self.play_t(d.animate.move_to([dx, 1.15, 0]), run_time=0.4,
                        rate_func=ease_out_bounce)
        lab = place(self.label("one operator copes below six", color=CYAN, size=24), 0, -0.12)
        chips = []
        for i, (txt, col) in enumerate([("under 2%", PASTEL_BLUE),
                                        ("near 10%", GOLD),
                                        ("over 25%", CORAL)]):
            c = place(self.chip(txt, col, w=3.4, h=0.9, size=25), -4.2 + 4.2 * i, -1.15)
            chips.append(c)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway(dots, run_time=1.5, dy=0.06)
        self.fade_out(sign, head, win, lab, *dots, *chips); self.end_beat()

        # B03 conditions + window
        self.start_beat(beat["B03"])
        sign = self.signpost("CONDITIONS FIRST")
        head = self.header("Three locks, one window")
        locks = []
        for i, (txt, col) in enumerate([("steady pace", GOLD),
                                        ("independent", CYAN),
                                        ("no pile-ups", PASTEL_GREEN)]):
            c = self.chip(txt, col, w=3.6, h=1.0, size=23)
            c.move_to([-4.2 + 4.2 * i, 1.55, 0]); c.set_opacity(0); self.add(c)
            self.play_t(c.animate.set_opacity(1), run_time=0.55, rate_func=smooth)
            s = self.seal([-4.2 + 4.2 * i, 0.55, 0], r=0.34); self.fade_in(s, run_time=0.5)
            locks += [c, s]
        w1 = place(self.chip("3.2 per hour", PASTEL_GREEN, w=4.2, h=0.9, size=25), -3.1, -1.15)
        w2 = place(self.chip("3.2 per day", CORAL, w=4.2, h=0.9, size=25), 3.1, -1.15)
        note = place(self.label("same number, different model", color=CORAL, size=24), 0, -2.2)
        self.pulse([w1, w2], run_time=1.2)
        self.sway(locks[::2], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, w1, w2, note, *locks); self.end_beat()

        # B04 pmf fraction
        self.start_beat(beat["B04"])
        sign = self.signpost("PRICING EACH COUNT")
        head = self.header("One rule, every count")
        eqm = eq(r"P(X=k)=\dfrac{e^{-\lambda}\,\lambda^{k}}{k!},\quad k=0,1,2,\ldots",
                 y=1.35, size=54, color=TEXT_LIGHT)
        chips = []
        for i, (txt, col) in enumerate([("decay", CYAN), ("rate power", GOLD),
                                        ("factorial", PASTEL_PURPLE)]):
            c = place(self.chip(txt, col, w=3.4, h=0.85, size=23), -4.2 + 4.2 * i, -0.15)
            chips.append(c)
        big = place(self.chip("lambda > 1 allowed", PASTEL_GREEN, w=5.2, h=0.9, size=25), 0, -1.45)
        seal = self.seal([3.6, -1.45, 0], r=0.38); self.fade_in(seal)
        note = place(self.label("expected arrivals, never a probability", color=GOLD, size=24), 0, -2.45)
        self.pulse(chips, run_time=1.3, factor=1.08)
        self.pulse([eqm], run_time=1.2, factor=1.06)
        self.sway(chips, run_time=1.4, dy=0.05)
        self.fade_out(sign, head, eqm, big, seal, note, *chips); self.end_beat()

        # B05 clinic bars + red tail
        self.start_beat(beat["B05"])
        sign = self.signpost("CLINIC · ILLUSTRATIVE")
        head = self.header("Red tail: six or more")
        ax = axis()
        xs = [-5.61 + 1.02 * i for i in range(12)]
        colors = [PASTEL_BLUE] * 6 + [CORAL] * 6
        bs, labs = grow_bars(PMF, xs, scale=8.5, width=0.8, colors=colors,
                             value_labels=(3,))
        c1 = place(self.chip("P(X=0) = 0.0408", CYAN, w=4.2, h=0.85, size=24), -4.3, 1.95)
        c2 = place(self.chip("P(X<=2) = 0.3799", PASTEL_GREEN, w=4.4, h=0.85, size=24), 0.0, 1.95)
        c3 = place(self.chip("tail = 0.1054", CORAL, w=3.8, h=0.85, size=24), 4.3, 1.95)
        eqm = eq(r"P(X\geq6)=1-P(X\leq5)=0.1054", y=-2.6, size=44)
        self.pulse(bs[6:], run_time=1.2, factor=1.08)
        self.pulse([c3, eqm], run_time=1.2)
        self.sway(bs, run_time=1.4, dy=0.04)
        self.fade_out(sign, head, ax, c1, c2, c3, eqm, *bs, *labs); self.end_beat()

        # B06 mean = variance = lambda, morph 2 -> 4
        self.start_beat(beat["B06"])
        sign = self.signpost("THE FINGERPRINT")
        head = self.header("Centre and spread share")
        ax = axis()
        xs = [-5.5 + 1.1 * i for i in range(11)]
        bs, labs = grow_bars(PMF2, xs, scale=7.0, width=0.82)
        c1 = place(self.chip("lambda=2: mean 2, var 2", CYAN, w=6.0, h=0.85, size=24), -2.9, 1.95)
        targets = []
        for i, p in enumerate(PMF4):
            h = max(p * 7.0, 0.05)
            t = Rectangle(width=0.82, height=h, fill_color=PASTEL_GREEN,
                          fill_opacity=0.9, stroke_width=0)
            t.move_to([xs[i], -1.55 + h / 2, 0]); targets.append(t)
        self.play_t(*[b.animate.become(t) for b, t in zip(bs, targets)],
                    run_time=2.0, rate_func=ease_in_out_sine)
        c2 = self.chip("lambda=4: mean 4, var 4", PASTEL_GREEN, w=6.0, h=0.85, size=24)
        c2.move_to([-2.9, 1.95, 0])
        self.play_t(c1.animate.become(c2), run_time=0.7, rate_func=smooth)
        sd = place(self.chip("SD = sqrt(3.2) ~ 1.79", GOLD, w=5.4, h=0.85, size=24), 3.6, 1.95)
        eqm = eq(r"E(X)=\operatorname{Var}(X)=\lambda", y=-2.6, size=48, color=PASTEL_GREEN)
        self.pulse([sd, eqm], run_time=1.2)
        self.sway(bs, run_time=1.4, dy=0.04)
        self.fade_out(sign, head, ax, c1, sd, eqm, *bs, *labs); self.end_beat()

        # B07 halving the window
        self.start_beat(beat["B07"])
        sign = self.signpost("WINDOW RESCALES")
        head = self.header("Half hour, half lambda")
        win = hour_window(cy=1.35, w=10.4, h=1.5); self.fade_in(win)
        lab1 = place(self.label("one hour", color=CYAN, size=24), 0, 2.35)
        half = hour_window(cx=-2.6, cy=1.35, w=5.2, h=1.5, color=GOLD)
        self.play_t(win.animate.become(half), run_time=1.6, rate_func=ease_in_out_sine)
        lab2 = self.label("thirty minutes", color=GOLD, size=24); lab2.move_to([-2.6, 2.35, 0])
        self.play_t(lab1.animate.become(lab2), run_time=0.7, rate_func=smooth)
        c1 = place(self.chip("lambda: 3.2 -> 1.6", GOLD, w=5.4, h=0.9, size=25), 2.9, 1.35)
        c2 = place(self.chip("P(X=0) = 0.2019", CYAN, w=4.8, h=0.85, size=24), -3.1, -0.55)
        c3 = place(self.chip("P(X>=4) = 0.0788", CORAL, w=4.8, h=0.85, size=24), 3.1, -0.55)
        note = place(self.label("rescale first, calculate second", color=PASTEL_GREEN, size=24), 0, -1.75)
        self.pulse([c1], run_time=1.2)
        self.pulse([c2, c3], run_time=1.2)
        self.sway([win], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, win, lab1, c1, c2, c3, note); self.end_beat()

        # B08 slicing limit
        self.start_beat(beat["B08"])
        sign = self.signpost("MANY RARE SLOTS")
        head = self.header("Binomial approaches Poisson")
        win = hour_window(cy=1.55, w=10.4, h=1.3); self.fade_in(win)
        divs = []
        for n_slots in (8, 24, 60):
            new = []
            for i in range(1, n_slots):
                x = -5.2 + 10.4 * i / n_slots
                ln = Line([x, 0.95, 0], [x, 2.15, 0], color=TEXT_MUTED, stroke_width=2)
                ln.set_opacity(0); self.add(ln); new.append(ln)
            self.play_t(*[ln.animate.set_opacity(0.85) for ln in new],
                        run_time=0.8, rate_func=smooth)
            if divs:
                self.fade_out(*divs, run_time=0.4)
            divs = new
        chips = []
        for i, txt in enumerate(["n=20: 0.1216", "n=200: 0.1340", "n=2000: 0.1352"]):
            c = place(self.chip(txt, COLS[i + 1], w=3.9, h=0.85, size=23),
                      -4.2 + 4.2 * i, 0.05)
            chips.append(c)
        eqm = eq(r"\left(1-\dfrac{2}{n}\right)^{n}\longrightarrow e^{-2}=0.1353",
                 y=-1.35, size=46, color=PASTEL_GREEN)
        note = place(self.label("mean np = lambda stays fixed", color=GOLD, size=24), 0, -2.45)
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.pulse([eqm], run_time=1.2, factor=1.06)
        self.fade_out(sign, head, win, eqm, note, *divs, *chips); self.end_beat()

        # B09 approximation quality paired bars
        self.start_beat(beat["B09"])
        sign = self.signpost("APPROXIMATION QUALITY")
        head = self.header("Small p governs error")
        # S2 fix: name the event before any bar/value appears, keep it up all beat
        ev_box = RoundedRectangle(corner_radius=0.16, width=3.1, height=0.8,
                                  fill_color=SURFACE, fill_opacity=0.92,
                                  stroke_color=GOLD, stroke_width=3)
        ev_tex = MathTex(r"\mathrm{event:}\;P(X\geq5)", color=GOLD).scale(0.92)
        if ev_tex.width > 2.85: ev_tex.scale(2.85 / ev_tex.width)
        ev = VGroup(ev_box, ev_tex)
        place(ev, 4.85, 1.95)
        ax = axis()
        approx = v["approx"]; bars = []; labs = []
        for gi, a in enumerate(approx):
            gx = -4.2 + 4.2 * gi
            for j, (key, col) in enumerate([("exact", PASTEL_BLUE),
                                            ("poisson", PASTEL_GREEN)]):
                h = max(a[key] * 3.4, 0.05)
                r = Rectangle(width=0.95, height=h, fill_color=col,
                              fill_opacity=0.9, stroke_width=0)
                r.move_to([gx - 0.55 + 1.1 * j, -1.55 + h / 2, 0])
                s = Rectangle(width=0.95, height=0.05, fill_color=col,
                              fill_opacity=0.9, stroke_width=0)
                s.move_to([gx - 0.55 + 1.1 * j, -1.525, 0]); self.add(s)
                bars.append((s, r))
                t = self.label(f"{a[key]:.4f}", color=col, size=18)
                t.move_to([gx - 0.55 + 1.1 * j, -1.55 + h + 0.28, 0])
                t.set_opacity(0); self.add(t); labs.append(t)
            gl = self.label(f"n={a['n']}, p={a['p']:.2f}", color=TEXT_MUTED, size=21)
            gl.move_to([gx, -1.92, 0]); gl.set_opacity(0); self.add(gl); labs.append(gl)
        self.play_t(*[s.animate.become(r) for s, r in bars], run_time=1.7,
                    rate_func=ease_out_cubic)
        self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.7, rate_func=smooth)
        leg1 = place(self.chip("exact binomial", PASTEL_BLUE, w=4.2, h=0.8, size=23), -3.7, 1.95)
        leg2 = place(self.chip("Poisson(np)", PASTEL_GREEN, w=4.2, h=0.8, size=23), 0.7, 1.95)
        err = place(self.chip("error 0.001 -> 0.026", CORAL, w=5.0, h=0.8, size=23), 0, -2.65)
        self.pulse([err, ev], run_time=1.2)
        self.sway([s for s, _ in bars], run_time=1.4, dy=0.04)
        self.fade_out(sign, head, ax, leg1, leg2, err, ev,
                      *[s for s, _ in bars], *labs); self.end_beat()

        # B10 overdispersion bins
        self.start_beat(beat["B10"])
        sign = self.signpost("SYNTHETIC DAILY COUNTS")
        head = self.header("Too quiet, too extreme")
        ax = axis()
        daily = v["daily"]; bars = []; labs = []
        for gi in range(5):
            gx = -4.8 + 2.4 * gi
            for j, (val, col) in enumerate([(daily["obs"][gi], CORAL),
                                            (daily["exp"][gi], PASTEL_BLUE)]):
                h = max(val * 0.32, 0.05)
                r = Rectangle(width=0.9, height=h, fill_color=col,
                              fill_opacity=0.9, stroke_width=0)
                r.move_to([gx - 0.5 + 1.0 * j, -1.55 + h / 2, 0])
                s = Rectangle(width=0.9, height=0.05, fill_color=col,
                              fill_opacity=0.9, stroke_width=0)
                s.move_to([gx - 0.5 + 1.0 * j, -1.525, 0]); self.add(s)
                bars.append((s, r))
            gl = self.label(daily["bin_labels"][gi], color=TEXT_MUTED, size=21)
            gl.move_to([gx, -1.92, 0]); gl.set_opacity(0); self.add(gl); labs.append(gl)
        self.play_t(*[s.animate.become(r) for s, r in bars], run_time=1.7,
                    rate_func=ease_out_cubic)
        self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.7, rate_func=smooth)
        leg1 = place(self.chip("observed days", CORAL, w=4.0, h=0.8, size=23), -3.6, 2.05)
        leg2 = place(self.chip("expected Poisson(6.1)", PASTEL_BLUE, w=5.6, h=0.8, size=23), 2.2, 2.05)
        ratio = place(self.chip("mean 6.1 · var 26.9 · ratio 4.42", GOLD, w=7.4, h=0.85, size=24), 0, -2.65)
        self.pulse([bars[0][0], bars[8][0]], run_time=1.2, factor=1.1)
        self.pulse([ratio], run_time=1.2)
        self.fade_out(sign, head, ax, leg1, leg2, ratio,
                      *[s for s, _ in bars], *labs); self.end_beat()

        # B11 varying rate two-rate example
        self.start_beat(beat["B11"])
        sign = self.signpost("RATE ITSELF WANDERS")
        head = self.header("Half quiet, half busy")
        toks = []
        for row, (lam_txt, col, y) in enumerate([("1", CYAN, 1.75), ("7", CORAL, 0.55)]):
            lab = place(self.label(f"lambda = {lam_txt}", color=col, size=24), -5.1, y)
            toks.append(lab)
            for i in range(5):
                t = self.token(lam_txt, col, r=0.42, size=20)
                t.move_to([-3.2 + 1.35 * i, y + 0.45, 0]); self.add(t); toks.append(t)
                self.play_t(t.animate.move_to([-3.2 + 1.35 * i, y, 0]),
                            run_time=0.38, rate_func=ease_out_bounce)
        eqm = eq(r"\operatorname{Var}(X)=\mu+\tau^{2}=4+9=13,\quad \dfrac{13}{4}=3.25",
                 y=-0.95, size=40, color=GOLD)
        bad = place(self.chip("inflate lambda? centre moves too", CORAL, w=7.2, h=0.85, size=23), 0, -2.15)
        cross = cross_out(bad)
        self.pulse([eqm], run_time=1.2, factor=1.06)
        self.sway(toks[1:], run_time=1.4, dy=0.05)
        self.fade_out(sign, head, eqm, bad, cross, *toks); self.end_beat()

        # B12 workflow generic
        self.start_beat(beat["B12"])
        sign = self.signpost("WORKFLOW · GENERIC TOOL")
        head = self.header("Diagnostics before tails")
        chat = self.window("chat (simulated)", -3.55, 0.55, w=6.1, h=3.9, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["file: synthetic clinic hours",
                                 "-99 = missing, stated",
                                 "endpoint named, R + Python"],
                                -6.15, 1.55, size=20, run_time=0.7, dy=0.62)
        console = self.window("console (simulated)", 3.55, 0.55, w=6.1, h=3.9, color=PASTEL_GREEN)
        self.fade_in(console)
        out = self.type_lines(v["workflow"]["output_lines"], 0.95, 1.75,
                              color=PASTEL_GREEN, size=19, run_time=0.7, dy=0.58)
        trap = place(self.chip("sf(5) = P(X>=6), ddof=1 named", GOLD, w=7.0, h=0.8, size=23), 0, -2.45)
        seal = self.seal([4.4, -2.45, 0], r=0.38); self.fade_in(seal)
        self.pulse([trap], run_time=1.1)
        self.sway([chat, console], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, chat, console, trap, seal, *lines, *out); self.end_beat()

        # B13 CROSS audit
        self.start_beat(beat["B13"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Both slips fail")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6 + 0.85 * i, 2.25, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN * 0.18), run_time=0.4, rate_func=ease_out_bounce)
        c1 = place(self.chip("lambda = 0.01 ?", CORAL, w=4.4, h=0.9, size=25), -3.3, 1.15)
        cross1 = cross_out(c1)
        good1 = place(self.chip("lambda = 3.2 / hour", PASTEL_GREEN, w=5.2, h=0.9, size=25), -3.3, -0.15)
        c2 = place(self.chip("1 - P(X<=6) = P(X>=7)", CORAL, w=6.0, h=0.9, size=24), 3.3, 1.15)
        cross2 = cross_out(c2)
        good2 = place(self.chip("P(X>=6) = 0.1054", GOLD, w=5.0, h=0.9, size=25), 3.3, -0.15)
        seal = self.seal([6.15, -0.15, 0], r=0.38); self.fade_in(seal)
        rush = place(self.chip("rush-hour clustering breaks steadiness", GOLD, w=8.2, h=0.85, size=23), 0, -1.55)
        self.pulse([good1, good2], run_time=1.2)
        self.sway(rail, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, c1, cross1, good1, c2, cross2, good2, seal, rush, *rail); self.end_beat()

        # B14 harder unanswered EXTENSION
        self.start_beat(beat["B14"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Two hours, threshold twelve")
        wins = []
        for i, cx in enumerate((-3.3, 3.3)):
            win = hour_window(cx=cx, cy=1.15, w=5.8, h=1.7,
                              color=CYAN if i == 0 else GOLD)
            self.fade_in(win); wins.append(win)
            lab = place(self.label(f"hour {i + 1}", color=TEXT_MUTED, size=23), cx, 2.35)
            wins.append(lab)
            for j, dx in enumerate((-1.8, -0.6, 0.7, 1.9)):
                d = Dot(radius=0.16, color=COLS[(i + j) % 5])
                d.move_to([cx + dx, 2.0, 0]); self.add(d); wins.append(d)
                self.play_t(d.animate.move_to([cx + dx, 1.15, 0]), run_time=0.38,
                            rate_func=ease_out_bounce)
        chips = []
        for i, (txt, col) in enumerate([("stays near 10%", PASTEL_BLUE),
                                        ("shrinks", PASTEL_GREEN),
                                        ("grows", CORAL)]):
            c = place(self.chip(txt, col, w=3.8, h=0.9, size=24), -4.2 + 4.2 * i, -0.75)
            chips.append(c)
        q = place(self.token("?", GOLD, r=0.55, size=26), 0, -2.0)
        self.pulse(chips + [q], run_time=1.3, factor=1.07)
        self.sway(wins[::3], run_time=1.4, dy=0.05)
        self.fade_out(sign, head, q, *wins, *chips); self.end_beat()

        # B15 takeaway
        self.start_beat(beat["B15"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("One rate, two jobs")
        ax = axis(base=-0.9)
        xs = [-5.61 + 1.02 * i for i in range(12)]
        colors = [PASTEL_BLUE] * 6 + [CORAL] * 6
        bs, labs = grow_bars(PMF, xs, base=-0.9, scale=6.2, width=0.8, colors=colors)
        eqm = eq(r"E(X)=\operatorname{Var}(X)=\lambda\ \text{per stated window}",
                 y=-2.35, size=44)
        rule = Line([-3.4, -3.1, 0], [-3.4, -3.1, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -3.1, 0], [3.4, -3.1, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        self.pulse([eqm], run_time=1.2, factor=1.06)
        self.sway(bs, run_time=1.4, dy=0.04)
        self.fade_out(sign, head, ax, eqm, rule, *bs, *labs); self.end_beat()

        # B16 credits
        self.start_beat(beat["B16"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.35, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -1.15, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.75, 0])
        for m in (logo, line1, line2, line3): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), line1.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(2.05)
        self.fade_out(logo, line1, line2, line3, run_time=0.9); self.end_beat()
