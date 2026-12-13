import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - a value counts only in proportion to its mass p(x):
# CDF jumps, balance point E(X)=1.95, squared-distance Var/SD.
# Deck examples only; B14 mass-move EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T6_1_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.52,'B02':1.52,'B03':1.55,'B04':1.95,'B05':1.38,'B06':1.38,'B07':1.58,'B08':1.40,'B09':1.58,'B10':1.40,'B11':1.42,'B12':1.72,'B13':1.58,'B14':1.28,'B15':1.48}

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
        req = v["requests"]; P = req["p"]; XS = [-4.8, -2.4, 0.0, 2.4, 4.8]
        COLS = [PASTEL_BLUE, CYAN, GOLD, PASTEL_PEACH, PASTEL_PURPLE]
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
        def eq(tex, y=-2.3, size=46, color=GOLD, x=0.0):
            m = MathTex(tex, color=color).scale(size/44); m.move_to([x, y, 0])
            self.fade_in(m); return m
        def bars(ps, base=-1.55, scale=8.0, labels=True):
            out = []
            for i, p in enumerate(ps):
                h = max(p*scale, 0.06)
                r = Rectangle(width=1.35, height=h, fill_color=COLS[i % 5],
                              fill_opacity=0.9, stroke_width=0)
                r.move_to([XS[i], base+h/2, 0]); out.append(r)
            return out
        def bar_labels(ps, base=-1.55, scale=8.0, fmt="{:.2f}"):
            labs = []
            for i, p in enumerate(ps):
                t = self.label(fmt.format(p), color=COLS[i % 5], size=24)
                t.move_to([XS[i], base+p*scale+0.32, 0]); labs.append(t)
                x = self.label(str(i), color=TEXT_MUTED, size=24)
                x.move_to([XS[i], base-0.35, 0]); labs.append(x)
            return labs
        def grow_bars(ps, base=-1.55, scale=8.0):
            bs = bars(ps, base, scale); seeds = []
            for i, b in enumerate(bs):
                s = Rectangle(width=1.35, height=0.06, fill_color=COLS[i % 5],
                              fill_opacity=0.9, stroke_width=0).move_to([XS[i], base+0.03, 0])
                self.add(s); seeds.append(s)
            self.play_t(*[s.animate.become(b) for s, b in zip(seeds, bs)],
                        run_time=1.7, rate_func=ease_out_cubic)
            labs = bar_labels(ps, base, scale)
            for t in labs: t.set_opacity(0); self.add(t)
            self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.7, rate_func=smooth)
            return seeds, labs
        def axis(base=-1.55):
            ln = Line([-6.1, base, 0], [6.1, base, 0], color=TEXT_MUTED, stroke_width=3)
            self.fade_in(ln, run_time=0.5); return ln

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Where the Mass Balances", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.1 · Discrete random variables", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative answer
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · INVENTED")
        head = self.header("A tidy answer, twice wrong")
        c1 = place(self.chip("average = 2.00", GOLD, w=4.2, h=0.95, size=27), -3.1, 1.5)
        c2 = place(self.chip("SD = 1.2475", CORAL, w=4.2, h=0.95, size=27), 3.1, 1.5)
        toks = [place(self.token(str(i), COLS[i], r=0.46, size=22), XS[i], 0.05) for i in range(5)]
        q = place(self.token("p(x)?", GOLD, r=0.62, size=20), 0, -1.55)
        self.pulse([c1, c2], run_time=1.2)
        self.sway(toks, run_time=1.6, dy=0.1)
        self.pulse([q], run_time=1.1)
        self.fade_out(sign, head, c1, c2, q, *toks); self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT FIRST · SYNTHETIC")
        head = self.header("Likeliest is two. Centre?")
        toks = []
        for i in range(5):
            t = self.token(str(i), GOLD if i == 2 else COLS[i], r=0.55 if i == 2 else 0.46, size=22)
            t.move_to([XS[i], 2.1, 0]); self.add(t); toks.append(t)
            self.play_t(t.animate.move_to([XS[i], 1.15, 0]), run_time=0.6, rate_func=ease_out_bounce)
        mode = place(self.label("mode 2 · 35%", color=GOLD, size=24), 0, 0.25)
        chips = []
        for i, (txt, col) in enumerate([("above 2", CORAL), ("exactly 2", GOLD), ("below 2", PASTEL_GREEN)]):
            c = place(self.chip(txt, col, w=3.2, h=0.9, size=26), -4.2+4.2*i, -1.25)
            chips.append(c)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway(toks, run_time=1.6, dy=0.08)
        self.fade_out(sign, head, mode, *toks, *chips); self.end_beat()

        # B03 pmf bars
        self.start_beat(beat["B03"])
        sign = self.signpost("PMF · SYNTHETIC")
        head = self.header("Mass on listed counts only")
        ax = axis(base=-1.15)
        bs, labs = grow_bars(P, base=-1.15)
        eqm = eq(r"p(x)=P(X=x),\quad \sum_x p(x)=1", y=-2.55, size=44, color=CYAN)
        ghost = place(self.token("2.5", TEXT_MUTED, r=0.42, size=19), 1.2, 0.1)
        cross = cross_out(ghost)
        seal = self.seal([5.6, 2.0, 0], r=0.4); self.fade_in(seal)
        self.pulse([bs[2]], run_time=1.1)
        self.sway(bs, run_time=1.4, dy=0.05)
        self.fade_out(sign, head, ax, eqm, ghost, cross, seal, *bs, *labs); self.end_beat()

        # B04 CDF stairs
        self.start_beat(beat["B04"])
        sign = self.signpost("CDF · STAIRS")
        head = self.header("Jumps are the mass")
        base, top = -1.7, 2.0
        def cy(f): return base + f*(top-base)
        pts = [(-6.0, cy(0))]
        cdf = req["cdf"]
        for i, f in enumerate(cdf):
            pts.append((XS[i], cy(cdf[i-1] if i else 0))); pts.append((XS[i], cy(f)))
        pts.append((6.0, cy(1.0)))
        stairs = VMobject(color=CYAN, stroke_width=6)
        stairs.set_points_as_corners([[x, y, 0] for x, y in pts])
        self.play_t(Create(stairs), run_time=2.2, rate_func=ease_in_out_sine)
        dots, labs = [], []
        for i, f in enumerate(cdf):
            d = Dot(point=[XS[i], cy(f), 0], radius=0.11, color=CORAL); self.add(d); dots.append(d)
            t = self.label(f"{f:.2f}", color=TEXT_LIGHT, size=22)
            t.move_to([XS[i]+0.55, cy(f)+0.28, 0]); t.set_opacity(0); self.add(t); labs.append(t)
            x = self.label(str(i), color=TEXT_MUTED, size=23)
            x.move_to([XS[i], base-0.35, 0]); self.add(x); labs.append(x)
        self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.7, rate_func=smooth)
        eqm = eq(r"P(X<2)=0.35,\quad P(X\leq 2)=0.70", y=-2.55, size=42)
        jump = Line([0, cy(0.35), 0], [0, cy(0.70), 0], color=GOLD, stroke_width=10)
        self.fade_in(jump)
        self.pulse([jump, dots[2]], run_time=1.2)
        self.fade_out(sign, head, stairs, jump, eqm, *dots, *labs); self.end_beat()

        # B05 interval difference
        self.start_beat(beat["B05"])
        sign = self.signpost("INTERVAL · ENDPOINTS")
        head = self.header("Above one, through three")
        ax = axis()
        bs, labs = grow_bars(P)
        hl = [Rectangle(width=1.5, height=P[i]*8+0.25, stroke_color=GOLD, stroke_width=5,
                        fill_color=GOLD, fill_opacity=0.10).move_to([XS[i], -1.55+(P[i]*8+0.25)/2-0.1, 0]) for i in (2, 3)]
        for h in hl: self.fade_in(h, run_time=0.6)
        eqm = eq(r"P(1<X\leq 3)=F(3)-F(1)=0.55", y=-2.5, size=44)
        self.pulse(hl, run_time=1.1)
        hl1 = Rectangle(width=1.5, height=P[1]*8+0.25, stroke_color=CYAN, stroke_width=5,
                        fill_color=CYAN, fill_opacity=0.10).move_to([XS[1], -1.55+(P[1]*8+0.25)/2-0.1, 0])
        self.fade_in(hl1)
        note = place(self.label("include 1: 0.80", color=CYAN, size=25), -4.6, 2.15)
        self.sway(bs, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, ax, eqm, note, hl1, *hl, *bs, *labs); self.end_beat()

        # B06 balance beam
        self.start_beat(beat["B06"])
        sign = self.signpost("BALANCE POINT")
        head = self.header("Weights pull the fulcrum")
        beam_y = 0.55
        weights = []
        for i, p in enumerate(P):
            r = 0.34 + p*1.15
            w = self.token(f"{p:.2f}", COLS[i], r=r, size=19)
            w.move_to([XS[i], beam_y+r+0.08, 0]); w.set_opacity(0); self.add(w); weights.append(w)
            x = self.label(str(i), color=TEXT_MUTED, size=23)
            x.move_to([XS[i], beam_y-1.15, 0]); self.add(x); weights.append(x)
        beam = Line([-6.0, beam_y, 0], [6.0, beam_y, 0], color=TEXT_LIGHT, stroke_width=7)
        self.add(beam)
        self.play_t(*[w.animate.set_opacity(1) for w in weights], run_time=0.9, rate_func=smooth)
        ful = Polygon([-0.45, beam_y-0.85, 0], [0.45, beam_y-0.85, 0], [0, beam_y-0.05, 0],
                      fill_color=GOLD, fill_opacity=1, stroke_width=0)
        self.fade_in(ful)
        mode_lab = place(self.label("mode 2", color=TEXT_MUTED, size=23), 1.45, beam_y-1.75)
        # tilt left-down around fulcrum at 2, then slide fulcrum to 1.95 (x=-0.12) and level
        grp = VGroup(beam, *[w for w in weights[::2]])
        self.play_t(grp.animate.rotate(0.055, about_point=[0, beam_y, 0]),
                    run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(grp.animate.rotate(-0.055, about_point=[0, beam_y, 0]),
                    ful.animate.shift(LEFT*0.12), run_time=1.6, rate_func=ease_in_out_sine)
        eqm = eq(r"E(X)=\sum_x x\,p(x)=1.95", y=-2.5, size=48)
        self.pulse([ful, eqm], run_time=1.2)
        self.sway([beam], run_time=1.2, dy=0.04)
        self.fade_out(sign, head, beam, ful, mode_lab, eqm, *weights); self.end_beat()

        # B07 contributions
        self.start_beat(beat["B07"])
        sign = self.signpost("CONTRIBUTIONS")
        head = self.header("Each count, times its mass")
        ax = axis(base=-1.35)
        bs, labs = grow_bars(P, base=-1.35, scale=6.4)
        chips = []
        for i, c in enumerate(req["contributions"]):
            ch = self.chip(f"{c:.2f}", COLS[i], w=1.7, h=0.62, size=23)
            ch.move_to([XS[i], 2.25, 0]); self.add(ch); chips.append(ch)
            self.play_t(ch.animate.move_to([XS[i], 1.85, 0]), run_time=0.55, rate_func=ease_out_bounce)
        eqm = eq(r"0+0.25+0.70+0.60+0.40=1.95", y=-2.45, size=46, color=CYAN)
        note = place(self.label("never one hour's count", color=GOLD, size=21), 4.55, -2.45)
        eqm.shift(LEFT*2.3)
        self.pulse(chips, run_time=1.2, factor=1.08)
        self.fade_out(sign, head, ax, eqm, note, *bs, *labs, *chips); self.end_beat()

        # B08 linearity profit
        self.start_beat(beat["B08"])
        sign = self.signpost("LINEARITY · SYNTHETIC")
        head = self.header("Shift, scale, done")
        base_chip = place(self.chip("base HK$50", CYAN, w=3.6, h=0.95, size=26), -3.4, 1.55)
        per_chip = place(self.chip("HK$20 / request", GOLD, w=4.2, h=0.95, size=26), 3.2, 1.55)
        toks = [place(self.token(str(i), COLS[i], r=0.44, size=21), XS[i], 0.15) for i in range(5)]
        self.play_t(*[t.animate.shift(UP*0.35) for t in toks], run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(*[t.animate.shift(DOWN*0.35) for t in toks], run_time=1.0, rate_func=ease_in_out_sine)
        eqm = eq(r"E(50+20X)=50+20(1.95)=89", y=-1.65, size=48)
        note = place(self.label("HK$89 per hour, expected", color=PASTEL_GREEN, size=25), 0, -2.5)
        self.pulse([eqm, base_chip, per_chip], run_time=1.2)
        self.fade_out(sign, head, base_chip, per_chip, eqm, note, *toks); self.end_beat()

        # B09 insurance
        self.start_beat(beat["B09"])
        sign = self.signpost("INSURANCE · SYNTHETIC")
        head = self.header("Centre nobody receives")
        items = [("HK$0", "97%", -4.4, PASTEL_BLUE, 0.95), ("HK$1,000", "2%", 0, GOLD, 0.55),
                 ("HK$10,000", "1%", 4.4, CORAL, 0.48)]
        mobs = []
        for amt, pc, x, col, r in items:
            t = self.token(pc, col, r=r, size=24); t.move_to([x, 1.35, 0]); self.add(t)
            self.play_t(t.animate.move_to([x, 0.85, 0]), run_time=0.7, rate_func=ease_out_bounce)
            lab = place(self.label(amt, color=col, size=26), x, -0.55)
            mobs += [t, lab]
        eqm = eq(r"0(0.97)+1000(0.02)+10000(0.01)=120", y=-1.7, size=42)
        nobody = place(self.chip("nobody gets HK$120", CORAL, w=4.6, h=0.8, size=24), 0, -2.6)
        self.pulse([eqm], run_time=1.1)
        self.sway(mobs[::2], run_time=1.3, dy=0.07)
        self.fade_out(sign, head, eqm, nobody, *mobs); self.end_beat()

        # B10 variance squares
        self.start_beat(beat["B10"])
        sign = self.signpost("SQUARED GAPS")
        head = self.header("Distance, squared, weighted")
        mu_x = -0.12; base = -1.15
        ax = axis(base=base)
        mu_line = DashedLine([mu_x, base, 0], [mu_x, 2.3, 0], color=GOLD, stroke_width=4)
        self.fade_in(mu_line)
        mu_lab = place(self.label("1.95", color=GOLD, size=24), mu_x+0.55, 2.25)
        # side = 3.4*sqrt(p(x))*|x-mu|, so each square's AREA is
        # proportional to its weighted contribution p(x)*(x-mu)^2
        # (x=1 and x=3 contributions 0.2256 vs 0.2205: near-equal areas).
        formula = self.label("square area = p(x) × (x − 1.95)²",
                             color=TEXT_LIGHT, size=25)
        formula.move_to([0.8, 2.62, 0]); formula.set_opacity(0); self.add(formula)
        squares, labs, notes = [], [], []
        for i, p in enumerate(P):
            contrib = p * (i - req["mean"]) ** 2
            d = 3.4 * math.sqrt(p) * abs(i - req["mean"])
            sq = Square(side_length=d, fill_color=COLS[i], fill_opacity=0.55,
                        stroke_color=COLS[i], stroke_width=3)
            sq.move_to([XS[i], base+d/2, 0])
            seed = Square(side_length=0.08, fill_color=COLS[i], fill_opacity=0.55,
                          stroke_width=0).move_to([XS[i], base+0.04, 0])
            self.add(seed); squares.append(seed)
            x = self.label(str(i), color=TEXT_MUTED, size=23)
            x.move_to([XS[i], base-0.35, 0]); self.add(x); labs.append(x)
            self.play_t(seed.animate.become(sq), run_time=0.65, rate_func=ease_out_cubic)
            lab_x = XS[i] + (0.62 if i == 2 else 0)  # keep clear of mu dashed line
            p_lab = self.label(f"p = {p:.2f}", color=TEXT_MUTED, size=20)
            p_lab.move_to([lab_x, base+d+0.30, 0])
            c_lab = self.label(f"≈ {contrib:.3f}", color=COLS[i], size=26)
            c_lab.move_to([lab_x, base+d+0.68, 0])
            for m in (p_lab, c_lab):
                m.set_opacity(0); self.add(m); notes.append(m)
            if i == 2:
                leader = Line([XS[i]+0.06, base+d+0.04, 0],
                              [lab_x-0.42, base+d+0.24, 0],
                              color=GOLD, stroke_width=2)
                leader.set_opacity(0); self.add(leader); notes.append(leader)
        self.play_t(formula.animate.set_opacity(1),
                    *[m.animate.set_opacity(1) for m in notes],
                    run_time=0.7, rate_func=smooth)
        eqm = eq(r"\operatorname{Var}(X)=1.2475", y=-2.15, size=46, color=CORAL, x=-3.0)
        eq2 = eq(r"\operatorname{SD}(X)=\sqrt{1.2475}\approx1.117", y=-2.15, size=42, color=PASTEL_GREEN, x=2.9)
        self.pulse([eq2], run_time=1.1)
        self.sway(squares + notes, run_time=1.2, dy=0.04)
        self.fade_out(sign, head, ax, mu_line, mu_lab, formula, eqm, eq2,
                      *squares, *labs, *notes); self.end_beat()

        # B11 same mean, different risk
        self.start_beat(beat["B11"])
        sign = self.signpost("SAME CENTRE · MORE RISK")
        head = self.header("Mass to the extremes")
        ax = axis()
        bs, labs = grow_bars(P)
        eqm = eq(r"E(Z)=1.95,\quad \operatorname{SD}(Z)\approx2.00", y=2.45, size=42)
        z = v["all_or_nothing"]["p"]
        targets = bars([z[0], 0, 0, 0, z[1]], scale=8.0)
        self.play_t(*[b.animate.become(t) for b, t in zip(bs, targets)],
                    run_time=1.9, rate_func=ease_in_out_sine)
        self.fade_out(*labs, run_time=0.5)
        zlabs = []
        for i, txt in [(0, "0.5125"), (4, "0.4875")]:
            t = place(self.label(txt, color=COLS[i], size=24), XS[i], -1.55+ (z[0] if i == 0 else z[1])*8+0.35)
            zlabs.append(t)
        for i in range(5):
            x = self.label(str(i), color=TEXT_MUTED, size=23)
            x.move_to([XS[i], -1.9, 0]); self.add(x); zlabs.append(x)
        ful = Polygon([-0.57, -2.75, 0], [0.33, -2.75, 0], [-0.12, -1.95, 0],
                      fill_color=GOLD, fill_opacity=1, stroke_width=0)
        self.fade_in(ful)
        gauge = place(self.chip("SD 1.117 → 2.00", CORAL, w=4.4, h=0.8, size=25), 0, 1.35)
        self.pulse([gauge, eqm], run_time=1.2)
        self.fade_out(sign, head, ax, ful, eqm, gauge, *bs, *zlabs); self.end_beat()

        # B12 workflow generic
        self.start_beat(beat["B12"])
        sign = self.signpost("WORKFLOW · GENERIC TOOL")
        head = self.header("Pin the weights first")
        chat = self.window("chat (simulated)", -3.55, 0.55, w=6.1, h=3.9, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["file: synthetic pmf", "check sum p(x) = 1 first",
                                 "weight by p(x), R + Python"],
                                -6.15, 1.55, size=21, run_time=0.7, dy=0.62)
        console = self.window("console (simulated)", 3.55, 0.55, w=6.1, h=3.9, color=PASTEL_GREEN)
        self.fade_in(console)
        out = self.type_lines(v["workflow"]["output_lines"], 0.95, 1.55,
                              color=PASTEL_GREEN, size=20, run_time=0.7, dy=0.62)
        trap = place(self.chip("var() ignores p(x)!", CORAL, w=4.6, h=0.8, size=24), 0, -2.45)
        cross = cross_out(trap)
        seal = self.seal([5.9, -2.45, 0], r=0.38); self.fade_in(seal)
        self.pulse([trap], run_time=1.0)
        self.fade_out(sign, head, chat, console, trap, cross, seal, *lines, *out); self.end_beat()

        # B13 audit
        self.start_beat(beat["B13"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Both tidy claims fail")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.25, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        eqm = eq(r"\frac{0+1+2+3+4}{5}=2.00", y=1.2, size=46, color=CORAL, x=-3.1)
        cross1 = cross_out(eqm)
        why1 = place(self.label("equal weights? bars say no", color=CORAL, size=23), -3.1, -0.25)
        c2 = place(self.chip("SD = 1.2475", CORAL, w=4.0, h=0.9, size=26), 3.3, 1.2)
        cross2 = cross_out(c2)
        why2 = place(self.label("that is Var, squared units", color=CORAL, size=23), 3.3, -0.25)
        good = place(self.chip("E = 1.95 · SD = 1.117", PASTEL_GREEN, w=5.4, h=0.95, size=26), 0, -1.55)
        seal = self.seal([3.6, -1.55, 0], r=0.42); self.fade_in(seal)
        self.pulse([good], run_time=1.2)
        self.fade_out(sign, head, eqm, cross1, why1, c2, cross2, why2, good, seal, *rail); self.end_beat()

        # B14 harder unanswered EXTENSION
        self.start_beat(beat["B14"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Move mass, predict first")
        ax = axis()
        bs, labs = grow_bars(P)
        token = self.token("0.05", GOLD, r=0.5, size=20)
        token.move_to([XS[0], 1.25, 0]); self.add(token)
        self.play_t(token.animate.move_to([XS[4], 1.25, 0]), run_time=2.0, rate_func=ease_in_out_sine)
        q1 = place(self.chip("centre → ?", GOLD, w=3.4, h=0.85, size=25), -3.7, -2.6)
        q2 = place(self.chip("spread → ?", CORAL, w=3.4, h=0.85, size=25), 3.7, -2.6)
        q = place(self.token("?", GOLD, r=0.55, size=26), -5.95, 2.1)
        self.pulse([q1, q2, q], run_time=1.3)
        self.sway(bs, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, ax, token, q1, q2, q, *bs, *labs); self.end_beat()

        # B15 takeaway
        self.start_beat(beat["B15"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Where mass balances")
        ax = axis(base=-0.9)
        bs, labs = grow_bars(P, base=-0.9, scale=5.6)
        ful = Polygon([-0.57, -2.15, 0], [0.33, -2.15, 0], [-0.12, -1.35, 0],
                      fill_color=GOLD, fill_opacity=1, stroke_width=0)
        self.fade_in(ful)
        eqm = eq(r"E(X)=1.95", y=-2.6, size=48)
        rule = Line([-3.4, -3.15, 0], [-3.4, -3.15, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -3.15, 0], [3.4, -3.15, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        self.pulse([eqm, ful], run_time=1.2)
        self.sway(bs, run_time=1.4, dy=0.05)
        self.fade_out(sign, head, ax, ful, eqm, rule, *bs, *labs); self.end_beat()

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
        self.wait_t(1.6)
        self.fade_out(logo, line1, line2, line3, run_time=0.9); self.end_beat()
