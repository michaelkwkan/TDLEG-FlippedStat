import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - binomial probability = patterns x price of one pattern;
# indicator sum gives mean np and (independence) Var np(1-p).
# Deck examples only; B14 doubling EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T6_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':2.01,'B02':1.42,'B03':1.78,'B04':1.66,'B05':1.82,
                   'B06':1.67,'B07':2.17,'B08':1.47,'B09':1.73,'B10':1.12,
                   'B11':1.33,'B12':1.74,'B13':1.69,'B14':1.96,'B15':1.51}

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
        PMF = v["survey"]["pmf"]; PMF05 = v["survey"]["pmf_p05"]
        XS = [-5.5 + 1.1 * i for i in range(11)]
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
        def bar_rects(ps, base=-1.55, scale=9.0, peak=None):
            out = []
            for i, p in enumerate(ps):
                h = max(p*scale, 0.05)
                col = GOLD if i == peak else PASTEL_BLUE
                r = Rectangle(width=0.82, height=h, fill_color=col,
                              fill_opacity=0.9, stroke_width=0)
                r.move_to([XS[i], base+h/2, 0]); out.append(r)
            return out
        def grow_bars(ps, base=-1.55, scale=9.0, peak=None, labels=()):
            targets = bar_rects(ps, base, scale, peak); seeds = []
            for i, b in enumerate(targets):
                s = Rectangle(width=0.82, height=0.05,
                              fill_color=GOLD if i == peak else PASTEL_BLUE,
                              fill_opacity=0.9, stroke_width=0)
                s.move_to([XS[i], base+0.025, 0]); self.add(s); seeds.append(s)
            self.play_t(*[s.animate.become(b) for s, b in zip(seeds, targets)],
                        run_time=1.7, rate_func=ease_out_cubic)
            labs = []
            for i in range(11):
                x = self.label(str(i), color=TEXT_MUTED, size=21)
                x.move_to([XS[i], base-0.34, 0]); x.set_opacity(0); self.add(x); labs.append(x)
            for i in labels:
                t = self.label(f"{ps[i]:.4f}", color=GOLD if i == peak else CYAN, size=21)
                t.move_to([XS[i], base+ps[i]*scale+0.3, 0]); t.set_opacity(0); self.add(t); labs.append(t)
            self.play_t(*[t.animate.set_opacity(1) for t in labs], run_time=0.7, rate_func=smooth)
            return seeds, labs
        def seats(pattern, y=0.9, r=0.42):
            """Row of 10 seat tokens; pattern = set of success indices."""
            toks = []
            for i in range(10):
                on = i in pattern
                t = self.token("1" if on else "0",
                               GOLD if on else SURFACE, r=r, size=20)
                if not on:
                    t[1].set_color(TEXT_MUTED)
                t.move_to([-4.95 + 1.1*i, y, 0]); toks.append(t)
            return toks

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("One Pattern Is Cheap", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 6.2 · Binomial distribution", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative answer
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · INVENTED")
        head = self.header("Confident, twice shortcut")
        c1 = place(self.chip("P = 0.027", GOLD, w=4.2, h=0.95, size=27), -3.1, 1.7)
        c2 = place(self.chip("SD = 2.1", CORAL, w=4.2, h=0.95, size=27), 3.1, 1.7)
        toks = seats(set(), y=0.15)
        for t in toks: t.set_opacity(0); self.add(t)
        self.play_t(*[t.animate.set_opacity(1) for t in toks], run_time=0.9, rate_func=smooth)
        q = place(self.token("patterns?", GOLD, r=0.68, size=18), 0, -1.5)
        self.pulse([c1, c2], run_time=1.2)
        self.sway(toks, run_time=1.6, dy=0.08)
        self.pulse([q], run_time=1.1)
        self.fade_out(sign, head, c1, c2, q, *toks); self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT · SYNTHETIC")
        head = self.header("Ten invitations, chance 0.3")
        toks = []
        for i in range(10):
            t = self.token("?", COLS[i % 5], r=0.42, size=20)
            t.move_to([-4.95 + 1.1*i, 2.2, 0]); self.add(t); toks.append(t)
            self.play_t(t.animate.move_to([-4.95 + 1.1*i, 1.25, 0]),
                        run_time=0.45, rate_func=ease_out_bounce)
        p_lab = place(self.label("each replies with p = 0.3, independently",
                                 color=CYAN, size=24), 0, 0.35)
        chips = []
        for i, (txt, col) in enumerate([("mean = ?", PASTEL_GREEN),
                                        ("exactly 2 wins", PASTEL_BLUE),
                                        ("exactly 3 wins", GOLD)]):
            c = place(self.chip(txt, col, w=3.6, h=0.9, size=24), -4.2+4.2*i, -1.15)
            chips.append(c)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway(toks, run_time=1.6, dy=0.08)
        self.fade_out(sign, head, p_lab, *toks, *chips); self.end_beat()

        # B03 four condition locks
        self.start_beat(beat["B03"])
        sign = self.signpost("CONDITIONS FIRST")
        head = self.header("Four locks, then pricing")
        locks = []
        for i, (txt, col) in enumerate([("n fixed first", GOLD),
                                        ("two outcomes", CYAN),
                                        ("independent", PASTEL_GREEN),
                                        ("same p", PASTEL_PURPLE)]):
            c = self.chip(txt, col, w=2.95, h=1.05, size=22)
            c.move_to([-4.65 + 3.1*i, 1.35, 0]); c.set_opacity(0); self.add(c)
            self.play_t(c.animate.set_opacity(1), run_time=0.55, rate_func=smooth)
            s = self.seal([-4.65 + 3.1*i, 0.35, 0], r=0.34); self.fade_in(s, run_time=0.5)
            locks += [c, s]
        warn = place(self.chip("send until 3 replies?", CORAL, w=5.2, h=0.9, size=25), 0, -1.25)
        cross = cross_out(locks[0])
        note = place(self.label("stopping rule breaks lock one", color=CORAL, size=24), 0, -2.25)
        self.pulse([warn], run_time=1.1)
        self.fade_out(sign, head, warn, cross, note, *locks); self.end_beat()

        # B04 one indicator
        self.start_beat(beat["B04"])
        sign = self.signpost("ONE TRIAL")
        head = self.header("Reply scores one")
        big = self.token("1", GOLD, r=0.95, size=34); big.move_to([-2.6, 0.85, 0])
        self.add(big)
        self.play_t(big.animate.move_to([-2.6, 0.45, 0]), run_time=0.8, rate_func=ease_out_bounce)
        lab1 = place(self.label("reply = success (our label)", color=GOLD, size=24), -2.6, -0.95)
        small = self.token("0", SURFACE, r=0.95, size=34); small[1].set_color(TEXT_MUTED)
        small.move_to([2.6, 0.85, 0]); self.add(small)
        self.play_t(small.animate.move_to([2.6, 0.45, 0]), run_time=0.8, rate_func=ease_out_bounce)
        lab0 = place(self.label("silence = failure", color=TEXT_MUTED, size=24), 2.6, -0.95)
        p1 = place(self.chip("p = 0.3", GOLD, w=2.6, h=0.75, size=25), -2.6, 1.95)
        p0 = place(self.chip("1 - p = 0.7", CYAN, w=3.2, h=0.75, size=25), 2.6, 1.95)
        eqm = eq(r"E(I)=0.3,\quad \operatorname{Var}(I)=0.3(0.7)=0.21", y=-2.15, size=44)
        self.pulse([big, eqm], run_time=1.2)
        self.sway([big, small], run_time=1.4, dy=0.07)
        self.fade_out(sign, head, big, small, lab1, lab0, p1, p0, eqm); self.end_beat()

        # B05 count is sum of indicators, mean
        self.start_beat(beat["B05"])
        sign = self.signpost("COUNT = SUM")
        head = self.header("Ten indicators stack up")
        toks = seats({0, 3, 6}, y=1.55)
        for t in toks: t.set_opacity(0); self.add(t)
        self.play_t(*[t.animate.set_opacity(1) for t in toks], run_time=0.9, rate_func=smooth)
        self.play_t(*[t.animate.shift(DOWN*0.55) for t in toks],
                    run_time=1.1, rate_func=ease_in_out_sine)
        xchip = place(self.chip("X = 3 replies here", GOLD, w=4.6, h=0.9, size=25), 0, -0.35)
        eqm = eq(r"X=I_1+\cdots+I_{10},\quad E(X)=10(0.3)=3", y=-1.65, size=46, color=CYAN)
        note = place(self.label("expected, never guaranteed", color=CORAL, size=24), 0, -2.55)
        self.pulse([xchip, eqm], run_time=1.2)
        self.sway(toks, run_time=1.4, dy=0.06)
        self.fade_out(sign, head, xchip, eqm, note, *toks); self.end_beat()

        # B06 variance adds under independence
        self.start_beat(beat["B06"])
        sign = self.signpost("SPREAD · INDEPENDENCE")
        head = self.header("Variances add, then root")
        blocks = []
        for i in range(10):
            b = Rectangle(width=0.92, height=0.62, fill_color=PASTEL_PEACH,
                          fill_opacity=0.9, stroke_width=0)
            b.move_to([-4.95 + 1.1*i, 1.7, 0]); b.set_opacity(0); self.add(b); blocks.append(b)
            t = self.label("0.21", color=INK_DARK, size=18); t.move_to(b.get_center())
            t.set_opacity(0); self.add(t); blocks.append(t)
        self.play_t(*[b.animate.set_opacity(1) for b in blocks], run_time=0.9, rate_func=smooth)
        self.play_t(*[b.animate.shift(DOWN*0.5) for b in blocks],
                    run_time=1.0, rate_func=ease_in_out_sine)
        eqm = eq(r"\operatorname{Var}(X)=10(0.21)=2.1,\quad \operatorname{SD}(X)=\sqrt{2.1}\approx1.449",
                 y=-0.75, size=42)
        gauge = place(self.chip("SD 1.449 replies", PASTEL_GREEN, w=4.6, h=0.85, size=25), -2.7, -2.05)
        wide = place(self.chip("p=0.5 widest: SD 1.581", PASTEL_PURPLE, w=5.4, h=0.85, size=24), 2.9, -2.05)
        self.pulse([gauge, eqm], run_time=1.2)
        self.sway(blocks[::2], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, eqm, gauge, wide, *blocks); self.end_beat()

        # B07 price of one named pattern
        self.start_beat(beat["B07"])
        sign = self.signpost("ONE PATTERN")
        head = self.header("Three replies, seven silences")
        toks = seats({0, 1, 2}, y=1.5)
        for t in toks: self.add(t)
        self.play_t(*[t.animate.shift(DOWN*0.45) for t in toks],
                    run_time=1.0, rate_func=ease_in_out_sine)
        f1 = place(self.chip("0.3 x 0.3 x 0.3", GOLD, w=4.4, h=0.85, size=25), -3.0, -0.15)
        f2 = place(self.chip("0.7 seven times", CYAN, w=4.4, h=0.85, size=25), 3.0, -0.15)
        eqm = eq(r"(0.3)^3(0.7)^7\approx0.0022236", y=-1.55, size=50)
        note = place(self.label("order specified: tiny price", color=CORAL, size=24), 0, -2.55)
        self.pulse([f1, f2], run_time=1.2)
        self.pulse([eqm], run_time=1.1)
        self.fade_out(sign, head, f1, f2, eqm, note, *toks); self.end_beat()

        # B08 120 patterns multiply
        self.start_beat(beat["B08"])
        sign = self.signpost("PATTERNS x PRICE")
        head = self.header("120 equally priced twins")
        patterns = [{0,1,2}, {0,4,7}, {2,5,9}, {1,6,8}]
        toks = seats(patterns[0], y=1.65)
        for t in toks: self.add(t)
        counter = place(self.chip("patterns: 1", GOLD, w=3.8, h=0.85, size=26), 0, 0.55)
        for j, pat in enumerate(patterns[1:], start=2):
            new = seats(pat, y=1.65)
            self.play_t(*[a.animate.become(b) for a, b in zip(toks, new)],
                        run_time=0.85, rate_func=ease_in_out_sine)
            cnt = self.chip(f"patterns: {j*30}", GOLD, w=3.8, h=0.85, size=26)
            cnt.move_to([0, 0.55, 0])
            self.play_t(counter.animate.become(cnt), run_time=0.5, rate_func=smooth)
        cnt = self.chip("patterns: 120", GOLD, w=3.8, h=0.85, size=26); cnt.move_to([0, 0.55, 0])
        self.play_t(counter.animate.become(cnt), run_time=0.6, rate_func=smooth)
        eqm = eq(r"\binom{10}{3}(0.3)^3(0.7)^7=120(0.0022236)\approx0.2668",
                 y=-1.35, size=44, color=PASTEL_GREEN)
        seal = self.seal([5.9, -1.35, 0], r=0.4); self.fade_in(seal)
        self.pulse([counter, eqm], run_time=1.2)
        self.sway(toks, run_time=1.3, dy=0.06)
        self.fade_out(sign, head, counter, eqm, seal, *toks); self.end_beat()

        # B09 whole pmf
        self.start_beat(beat["B09"])
        sign = self.signpost("PMF · SYNTHETIC")
        head = self.header("Tallest bar, quarter share")
        ax = axis()
        bs, labs = grow_bars(PMF, peak=3, labels=(2, 3, 4))
        eqm = eq(r"X\sim\operatorname{Bin}(10,0.3),\quad \sum_k P(X=k)=1",
                 y=-2.6, size=42, color=CYAN)
        seal = self.seal([6.0, 1.9, 0], r=0.4); self.fade_in(seal)
        self.pulse([bs[3]], run_time=1.1)
        self.sway(bs, run_time=1.4, dy=0.04)
        self.fade_out(sign, head, ax, eqm, seal, *bs, *labs); self.end_beat()

        # B10 cumulative and tail
        self.start_beat(beat["B10"])
        sign = self.signpost("RANGES · ENDPOINTS")
        head = self.header("Neighbouring bars add")
        ax = axis()
        bs, labs = grow_bars(PMF, peak=3)
        # True-height outlines only (no fill, no minimum-height floor, no pad):
        # height is exactly PMF[i]*9, the bar's own scale, so the decaying
        # tail k=7..10 stays visibly decaying; range brackets under the
        # k labels mark endpoint inclusion where bars are near zero.
        def outline(i, color):
            h = Rectangle(width=0.98, height=PMF[i]*9, stroke_color=color,
                          stroke_width=5, fill_opacity=0)
            h.move_to([XS[i], -1.55+PMF[i]*9/2, 0])
            h.set_stroke(opacity=0); self.add(h)
            self.play_t(h.animate.set_stroke(opacity=1),
                        run_time=0.35, rate_func=smooth)
            return h
        def range_bracket(i0, i1, color):
            y = -2.22; x0, x1 = XS[i0]-0.49, XS[i1]+0.49
            br = VGroup(Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=5),
                        Line([x0, y, 0], [x0, y+0.14, 0], color=color, stroke_width=5),
                        Line([x1, y, 0], [x1, y+0.14, 0], color=color, stroke_width=5))
            self.fade_in(br, run_time=0.4)
            return br
        hl = [outline(i, CYAN) for i in (0, 1, 2)]
        br1 = range_bracket(0, 2, CYAN)
        c1 = place(self.chip("at most 2: 0.3828", CYAN, w=4.8, h=0.85, size=25), -3.4, 1.85)
        self.pulse([c1], run_time=1.1)
        hl2 = [outline(i, CORAL) for i in range(5, 11)]
        br2 = range_bracket(5, 10, CORAL)
        c2 = place(self.chip("at least 5: 0.1503", CORAL, w=4.8, h=0.85, size=25), 3.4, 1.85)
        eqm = eq(r"P(X\leq2)=0.3828,\quad P(X\geq5)=0.1503", y=-2.6, size=42)
        self.pulse([c1, c2], run_time=1.2)
        self.fade_out(sign, head, ax, c1, c2, eqm, br1, br2, *hl, *hl2, *bs, *labs); self.end_beat()

        # B11 shape morph p 0.3 -> 0.5
        self.start_beat(beat["B11"])
        sign = self.signpost("SHAPE FOLLOWS p")
        head = self.header("Fair chances rebalance")
        ax = axis()
        bs, labs = grow_bars(PMF, peak=3)
        c1 = place(self.chip("p = 0.3, centre 3", PASTEL_BLUE, w=4.6, h=0.85, size=25), -3.4, 1.9)
        targets = bar_rects(PMF05, peak=5)
        self.play_t(*[b.animate.become(t) for b, t in zip(bs, targets)],
                    run_time=2.0, rate_func=ease_in_out_sine)
        c2 = self.chip("p = 0.5, centre 5", GOLD, w=4.6, h=0.85, size=25); c2.move_to([-3.4, 1.9, 0])
        self.play_t(c1.animate.become(c2), run_time=0.7, rate_func=smooth)
        sym = DashedLine([XS[5], -1.55, 0], [XS[5], 1.35, 0], color=GOLD, stroke_width=4)
        self.fade_in(sym)
        eqm = eq(r"E(X)=5,\quad P(X=5)=0.2461", y=-2.6, size=44, color=PASTEL_GREEN)
        self.pulse([bs[5], eqm], run_time=1.2)
        self.sway(bs, run_time=1.3, dy=0.04)
        self.fade_out(sign, head, ax, c1, sym, eqm, *bs, *labs); self.end_beat()

        # B12 workflow generic
        self.start_beat(beat["B12"])
        sign = self.signpost("WORKFLOW · GENERIC TOOL")
        head = self.header("Endpoints in software")
        chat = self.window("chat (simulated)", -3.55, 0.55, w=6.1, h=3.9, color=CYAN)
        self.fade_in(chat)
        lines = self.type_lines(["file: synthetic tutorial", "p = 0.4 assumed, stated",
                                 "diagnostics first, R + Python"],
                                -6.15, 1.55, size=20, run_time=0.7, dy=0.62)
        console = self.window("console (simulated)", 3.55, 0.55, w=6.1, h=3.9, color=PASTEL_GREEN)
        self.fade_in(console)
        out = self.type_lines(v["workflow"]["output_lines"], 0.95, 1.75,
                              color=PASTEL_GREEN, size=19, run_time=0.7, dy=0.58)
        trap = place(self.chip("sf(5) shifts question!", CORAL, w=5.0, h=0.8, size=24), 0, -2.45)
        cross = cross_out(trap)
        seal = self.seal([5.9, -2.45, 0], r=0.38); self.fade_in(seal)
        self.pulse([trap], run_time=1.0)
        self.fade_out(sign, head, chat, console, trap, cross, seal, *lines, *out); self.end_beat()

        # B13 audit
        self.start_beat(beat["B13"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Both shortcuts fail")
        rail = []
        for i, ch in enumerate("CROSS"):
            t = self.token(ch, PASTEL_GREEN, r=0.34, size=20)
            t.move_to([-5.6+0.85*i, 2.25, 0]); self.add(t); rail.append(t)
            self.play_t(t.animate.shift(DOWN*0.18), run_time=0.4, rate_func=ease_out_bounce)
        eqm = eq(r"120(0.3)^3(0.7)^7\approx0.2668", y=1.15, size=44, color=PASTEL_GREEN, x=-3.0)
        c1 = place(self.chip("not 0.027", CORAL, w=3.4, h=0.8, size=25), -3.0, -0.15)
        cross1 = cross_out(c1)
        c2 = place(self.chip("SD = 2.1 ?", CORAL, w=3.8, h=0.9, size=26), 3.3, 1.15)
        cross2 = cross_out(c2)
        why = place(self.label("2.1 is Var, squared units", color=CORAL, size=23), 3.3, -0.15)
        good = place(self.chip("clustered? independence fails", GOLD, w=6.2, h=0.9, size=24), 0, -1.55)
        seal = self.seal([4.1, -1.55, 0], r=0.42); self.fade_in(seal)
        self.pulse([good, eqm], run_time=1.2)
        self.fade_out(sign, head, eqm, c1, cross1, c2, cross2, why, good, seal, *rail); self.end_beat()

        # B14 harder unanswered EXTENSION
        self.start_beat(beat["B14"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Double the mailing")
        toks = []
        for row in range(2):
            for i in range(10):
                t = self.token("?", COLS[i % 5], r=0.4, size=19)
                t.move_to([-4.95 + 1.1*i, 1.75 - 1.05*row, 0]); self.add(t); toks.append(t)
        self.play_t(*[t.animate.shift(DOWN*0.35) for t in toks],
                    run_time=1.1, rate_func=ease_in_out_sine)
        q1 = place(self.chip("peak share -> ?", GOLD, w=4.2, h=0.85, size=25), -2.9, -1.55)
        q2 = place(self.chip("spread x ?", CORAL, w=3.8, h=0.85, size=25), 2.9, -1.55)
        q = place(self.token("?", GOLD, r=0.55, size=26), -6.0, 2.15)
        self.pulse([q1, q2, q], run_time=1.3)
        self.sway(toks, run_time=1.4, dy=0.06)
        self.fade_out(sign, head, q1, q2, q, *toks); self.end_beat()

        # B15 takeaway
        self.start_beat(beat["B15"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Count collects its twins")
        ax = axis(base=-0.9)
        bs, labs = grow_bars(PMF, base=-0.9, scale=6.2, peak=3)
        eqm = eq(r"P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}", y=-2.35, size=48)
        rule = Line([-3.4, -3.1, 0], [-3.4, -3.1, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -3.1, 0], [3.4, -3.1, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        self.pulse([eqm, bs[3]], run_time=1.2)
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
        # Hold, then fade plate+lines in the final 0.4s, exactly matching the
        # ffmpeg logo-overlay fade-out (build_video.py: st=end-0.4, d=0.4),
        # so dark logo text never sits on the bare slate (QA S3).
        self.wait_t(2.7)
        self.fade_out(logo, line1, line2, line3, run_time=0.4); self.end_beat()
