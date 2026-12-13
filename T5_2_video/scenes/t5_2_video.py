import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - the overlap is one region in both margins; partitions
# cannot share people. Deck examples only; B12 third event EXTENSION.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 2.42, 'B02': 2.34, 'B03': 2.29, 'B04': 1.34, 'B05': 1.91,
                   'B06': 2.05, 'B07': 1.95, 'B08': 2.0, 'B09': 1.55, 'B10': 2.55,
                   'B11': 2.3, 'B12': 2.15, 'B13': 2.28}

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
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0],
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
    def venn(self, cx, cy, r=1.55, left="M", right="B",
             lc=PASTEL_BLUE, rc=GOLD):
        c1 = Circle(radius=r, fill_color=lc, fill_opacity=0.28,
                    stroke_color=lc, stroke_width=4).move_to([cx - 0.72 * r, cy, 0])
        c2 = Circle(radius=r, fill_color=rc, fill_opacity=0.28,
                    stroke_color=rc, stroke_width=4).move_to([cx + 0.72 * r, cy, 0])
        l1 = self.label(left, color=lc, size=26).move_to([cx - 1.55 * r, cy + 1.12 * r, 0])
        l2 = self.label(right, color=rc, size=26).move_to([cx + 1.55 * r, cy + 1.12 * r, 0])
        return VGroup(c1, c2, l1, l2)

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.75, rate_func=ease_out_cubic)
            return ln
        def drop(specs, y_from=3.0):
            toks = []
            for txt, c, x, y in specs:
                tok = self.token(txt, c, r=0.62, size=16)
                tok.move_to([x, y_from, 0]); tok.target_pos = [x, y, 0]
                self.add(tok); toks.append(tok)
            self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                        for t in toks], lag_ratio=0.2),
                        run_time=2.0, rate_func=ease_out_bounce)
            return toks
        def place(mob, x, y, fade=True):
            mob.move_to([x, y, 0])
            if fade: self.fade_in(mob)
            else: self.add(mob)
            return mob
        def venn_in(ven):
            ven.shift(DOWN * 0.35); self.add(ven)
            self.play_t(ven.animate.shift(UP * 0.35), run_time=0.9,
                        rate_func=ease_out_cubic)
            return ven
        def region_labels(cx, cy, counts, r=1.55, size=25):
            labs = []
            specs = [(f"{counts[0]}", cx - 1.28 * r, cy),
                     (f"{counts[1]}", cx, cy),
                     (f"{counts[2]}", cx + 1.28 * r, cy),
                     (f"neither {counts[3]}", cx, cy - 1.38 * r)]
            for txt, x, y in specs:
                lab = self.label(txt, color=TEXT_LIGHT, size=size)
                lab.move_to([x, y, 0]); lab.set_opacity(0)
                self.add(lab); labs.append(lab)
            self.play_t(LaggedStart(*[l.animate.set_opacity(1) for l in labs],
                        lag_ratio=0.18), run_time=1.4, rate_func=ease_out_cubic)
            return labs

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Counted Twice, Present Once", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.2 · Experiments, sample spaces and events", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · SHA TIN SURVEY")
        head = self.header("One hundred thirty people?")
        a = self.chip("MTR margin · 78", PASTEL_BLUE, w=4.2, h=0.95, size=28)
        place(a, -3.4, 1.85)
        b = self.chip("bus margin · 52", GOLD, w=4.2, h=0.95, size=28)
        place(b, 3.4, 1.85)
        plus = self.label("78 + 52 = 130", color=CORAL, size=40)
        self.slide_in(plus, [0, 0.55, 0])
        cap = self.label("students surveyed · 120", color=PASTEL_GREEN, size=28)
        self.slide_in(cap, [0, -0.45, 0])
        g1 = self.token("both\n34", CORAL, r=0.62, size=17); g1.move_to([-1.5, -1.8, 0]); self.add(g1)
        g2 = self.token("both\n34", CORAL, r=0.62, size=17); g2.move_to([1.5, -1.8, 0]); self.add(g2)
        self.play_t(g1.animate.move_to([0, -1.8, 0]), g2.animate.move_to([0, -1.8, 0]),
                    run_time=1.3, rate_func=ease_out_bounce)
        note = self.label("same 34 travellers, counted twice", color=GOLD, size=24)
        self.slide_in(note, [0, -2.75, 0])
        self.pulse([plus], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(a, b, plus, cap, g1, g2, note), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Three questions, three regions")
        toks = drop([("MTR, bus\nor both ?", PASTEL_BLUE, -4.2, 0.9),
                     ("not both ?", GOLD, 0, 0.9),
                     ("neither ?", PASTEL_PURPLE, 4.2, 0.9)], y_from=2.9)
        sub = self.label("n = 120 · both = 34 · margins 78 and 52",
                         color=TEXT_MUTED, size=25)
        self.slide_in(sub, [0, -0.75, 0])
        pause = self.label("pause · lock three guesses", color=GOLD, size=24)
        self.slide_in(pause, [0, -1.9, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(sub, pause, *toks), head, sign
        self.end_beat()

        # B03 sample space / events / partition
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SAMPLE SPACE · EVENTS")
        head = self.header("Every student, one home")
        box = RoundedRectangle(corner_radius=0.25, width=10.6, height=4.9,
                               fill_color=SURFACE, fill_opacity=0.45,
                               stroke_color=TEXT_MUTED, stroke_width=3)
        box.move_to([0, 0.1, 0]); self.fade_in(box)
        sl = self.label("S · 120 students", color=TEXT_MUTED, size=22)
        place(sl, -3.8, -1.9)
        ven = self.venn(0, 0.35, r=1.55, left="M · MTR", right="B · bus")
        ven[0].shift(LEFT * 2.2); ven[1].shift(RIGHT * 2.2)
        ven[2].shift(LEFT * 2.2); ven[3].shift(RIGHT * 2.2)
        self.add(ven)
        self.play_t(ven[0].animate.shift(RIGHT * 2.2), ven[2].animate.shift(RIGHT * 2.2),
                    ven[1].animate.shift(LEFT * 2.2), ven[3].animate.shift(LEFT * 2.2),
                    run_time=1.6, rate_func=ease_out_cubic)
        labs = []
        # "both" at size 20 (width 0.68) fits wholly inside the overlap
        # lens (x in [-0.43, 0.43] at y=0.35); size 24 touched both arcs.
        for txt, x, y, c, sz in [("M only", -2.0, 0.35, PASTEL_BLUE, 24),
                                 ("both", 0, 0.35, PASTEL_GREEN, 20),
                                 ("B only", 2.0, 0.35, GOLD, 24),
                                 ("neither", 0, -1.85, TEXT_MUTED, 24)]:
            lab = self.label(txt, color=c, size=sz); lab.move_to([x, y, 0])
            lab.set_opacity(0); self.add(lab); labs.append(lab)
        self.play_t(LaggedStart(*[l.animate.set_opacity(1) for l in labs],
                    lag_ratio=0.18), run_time=1.4, rate_func=ease_out_cubic)
        # Circle centres (-1.116, 0.35) / (1.116, 0.35), r=1.55: every dot
        # (radius 0.09) lies wholly in its named region; grey dots clear
        # the "S · 120 students" label at (-3.8, -1.9).
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to([x, y, 0])
                        for x, y, c in [(-2.05, 1.05, CYAN), (-1.85, -0.55, CYAN),
                                        (-0.18, 0.95, PASTEL_GREEN), (0.18, -0.25, PASTEL_GREEN),
                                        (1.85, 1.05, GOLD), (2.05, -0.55, GOLD),
                                        (-4.35, -0.9, TEXT_MUTED), (4.35, -0.9, TEXT_MUTED)]])
        dots.set_opacity(0); self.add(dots)
        self.play_t(dots.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        note = self.label("four regions · a partition of S", color=GOLD, size=24)
        self.slide_in(note, [0, -2.75, 0])
        self.stage, self.head, self.sign = VGroup(box, sl, ven, dots, note, *labs), head, sign
        self.end_beat()

        # B04 regions + bars
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC · FOUR REGIONS")
        head = self.header("Fill homes before answering")
        ven = self.venn(-3.55, 0.55, r=1.35, left="M", right="B")
        venn_in(ven)
        labs = region_labels(-3.55, 0.55, [44, 34, 18, 24], r=1.35, size=24)
        bars = []; base = -1.55
        for i, (val, c, nm) in enumerate([(44, PASTEL_BLUE, "M only"),
                                          (34, PASTEL_GREEN, "both"),
                                          (18, GOLD, "B only"),
                                          (24, TEXT_MUTED, "neither")]):
            x = 1.55 + 1.35 * i; h = 0.065 * val
            bar = Rectangle(width=0.85, height=0.05, fill_color=c,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x, base + 0.025, 0]); self.add(bar)
            tgt = Rectangle(width=0.85, height=h, fill_color=c,
                            fill_opacity=0.9, stroke_width=0)
            tgt.move_to([x, base + h / 2, 0])
            self.play_t(bar.animate.become(tgt), run_time=0.75,
                        rate_func=ease_out_cubic)
            vl = self.label(str(val), color=c, size=23); place(vl, x, base + h + 0.32)
            nl = self.label(nm, color=TEXT_MUTED, size=18); place(nl, x, base - 0.38)
            bars += [bar, vl, nl]
        eq = self.label("44 + 34 + 18 + 24 = 120", color=PASTEL_GREEN, size=28)
        self.slide_in(eq, [0.4, -2.75, 0])
        seal = self.seal([4.15, -2.75, 0], r=0.36); self.fade_in(seal)
        self.stage, self.head, self.sign = VGroup(ven, eq, seal, *labs, *bars), head, sign
        self.end_beat()

        # B05 dice formalise
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("FORMALISE · UNION")
        head = self.header("Subtract the overlap once")
        cells = []
        for i in range(1, 7):
            for j in range(1, 7):
                in_a, in_b = i + j >= 10, i == j
                c = PASTEL_GREEN if in_a and in_b else CORAL if in_a else GOLD if in_b else SURFACE
                sq = Square(side_length=0.52, fill_color=c,
                            fill_opacity=0.95 if in_a or in_b else 0.55,
                            stroke_color=SLATE, stroke_width=2)
                sq.move_to([-5.6 + 0.58 * i, -1.95 + 0.58 * j, 0])
                sq.set_opacity(0); self.add(sq); cells.append(sq)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1) for c in cells],
                    lag_ratio=0.02), run_time=1.8, rate_func=ease_out_cubic)
        leg = []
        for txt, c, y in [("A · total ≥ 10 · 6", CORAL, 1.95),
                          ("B · doubles · 6", GOLD, 1.15),
                          ("both · (5,5) (6,6)", PASTEL_GREEN, 0.35)]:
            lab = self.label(txt, color=c, size=25)
            self.slide_in(lab, [3.35, y, 0]); leg.append(lab)
        eq = self.label("|A ∪ B| = 6 + 6 − 2 = 10", color=TEXT_LIGHT, size=30)
        self.slide_in(eq, [3.35, -0.75, 0])
        pct = self.label("10/36 ≈ 27.8%", color=CYAN, size=28)
        self.slide_in(pct, [3.35, -1.7, 0])
        self.pulse([eq], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(eq, pct, *cells, *leg), head, sign
        self.end_beat()

        # B06 inclusive or, one die
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TRAP · INCLUSIVE OR")
        head = self.header("Both still qualifies")
        specs = [("1\nneither", TEXT_MUTED), ("2\nA only", PASTEL_BLUE),
                 ("3\nneither", TEXT_MUTED), ("4\nA only", PASTEL_BLUE),
                 ("5\nB only", GOLD), ("6\nboth", PASTEL_GREEN)]
        toks = drop([(txt, c, -5.0 + 2.0 * i, 1.35)
                     for i, (txt, c) in enumerate(specs)], y_from=2.95)
        ghost = self.token("6\nboth", CORAL, r=0.62, size=16)
        ghost.move_to([5.0, 1.35, 0]); self.add(ghost)
        self.play_t(ghost.animate.move_to([5.0, -0.15, 0]),
                    run_time=0.9, rate_func=ease_out_bounce)
        self.fade_out(ghost, run_time=0.6)
        uni = self.label("A ∪ B = {2, 4, 5, 6} · listed once",
                         color=TEXT_LIGHT, size=29)
        self.slide_in(uni, [0, -0.95, 0])
        prob = self.label("P(A ∪ B) = 4/6 = 2/3", color=PASTEL_GREEN, size=29)
        self.slide_in(prob, [0, -1.95, 0])
        self.pulse([toks[5]], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(uni, prob, *toks), head, sign
        self.end_beat()

        # B07 not both vs neither
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TRAP · NEGATION")
        head = self.header("Not both is not neither")
        ven = self.venn(-3.55, 0.55, r=1.35, left="M", right="B")
        venn_in(ven)
        labs = region_labels(-3.55, 0.55, [44, 34, 18, 24], r=1.35, size=24)
        nb = self.label("not both · 44 + 18 + 24 = 86", color=PASTEL_GREEN, size=27)
        self.slide_in(nb, [3.15, 1.75, 0])
        dm1 = self.label("(M ∩ B)ᶜ = Mᶜ ∪ Bᶜ", color=CYAN, size=25)
        self.slide_in(dm1, [3.15, 0.95, 0])
        ne = self.label("neither · 24 only", color=CORAL, size=27)
        self.slide_in(ne, [3.15, -0.15, 0])
        dm2 = self.label("(M ∪ B)ᶜ = Mᶜ ∩ Bᶜ", color=CYAN, size=25)
        self.slide_in(dm2, [3.15, -0.95, 0])
        self.pulse([nb, ne], run_time=1.0)
        note = self.label("translate first · compute second", color=GOLD, size=23)
        self.slide_in(note, [0.4, -2.75, 0])
        self.stage, self.head, self.sign = VGroup(ven, nb, dm1, ne, dm2, note, *labs), head, sign
        self.end_beat()

        # B08 transfer clubs / quadrats
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC · TRANSFER")
        head = self.header("New scenery, same regions")
        ven1 = self.venn(-3.55, 0.65, r=1.22, left="coding", right="music")
        venn_in(ven1)
        labs1 = region_labels(-3.55, 0.65, [13, 5, 7, 15], r=1.22, size=23)
        ven2 = self.venn(3.55, 0.65, r=1.22, left="species X", right="species Y",
                         lc=CYAN, rc=PASTEL_PURPLE)
        venn_in(ven2)
        labs2 = region_labels(3.55, 0.65, [13, 9, 8, 20], r=1.22, size=23)
        # y=-2.32 (not -2.55) so the thumbnail logo strip (bottom 16%,
        # y < -2.72) cannot clip these lines.
        a1 = self.label("at least one club · 25", color=PASTEL_GREEN, size=24)
        self.slide_in(a1, [-3.55, -2.32, 0])
        a2 = self.label("either species · 30", color=PASTEL_GREEN, size=24)
        self.slide_in(a2, [3.55, -2.32, 0])
        self.sway([ven1, ven2], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(ven1, ven2, a1, a2, *labs1, *labs2), head, sign
        self.end_beat()

        # B09 area / scope trap
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TRAP · AREA AND SCOPE")
        head = self.header("Labels carry the counts")
        ven = self.venn(-3.3, 0.55, r=1.35, left="M", right="B")
        venn_in(ven)
        labs = region_labels(-3.3, 0.55, [44, 34, 18, 24], r=1.35, size=24)
        # After stretching, M ellipse spans x [-6.23, -2.31] and B ellipse
        # x [-3.30, -1.36], so the overlap lens is x [-3.30, -2.31]:
        # move "34" to its centre (-2.81) and "18" to B-only centre
        # (-1.84) with the stretch, keeping both wholly in-region.
        self.play_t(ven[0].animate.stretch(1.45, 0).stretch(0.72, 1),
                    ven[1].animate.stretch(0.72, 0).stretch(1.3, 1),
                    labs[1].animate.move_to([-2.81, 0.55, 0]),
                    labs[2].animate.move_to([-1.84, 0.55, 0]),
                    run_time=1.5, rate_func=ease_in_out_sine)
        # True statement: pulse it, never strike it through.
        area = self.label("coloured area ≠ count", color=PASTEL_GREEN, size=27)
        self.slide_in(area, [3.3, 1.85, 0])
        self.pulse([area], run_time=0.75)
        toks = drop([("synthetic", GOLD, 2.0, 0.25),
                     ("fair dice", CYAN, 4.7, 0.25)], y_from=1.5)
        note = self.label("scope before probability", color=GOLD, size=24)
        self.slide_in(note, [3.3, -1.55, 0])
        self.pulse(labs, run_time=1.0)
        self.stage, self.head, self.sign = VGroup(ven, area, note, *labs, *toks), head, sign
        self.end_beat()

        # B10 workflow simulated generic
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SIMULATED GENERIC TOOL")
        head = self.header("Ask for regions, not a total")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["file + 0/1 coding + missing?",
                                  "four regions · sum to 120",
                                  "never add the margins"], -6.25, 1.55, size=20)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["both: 34  MTR only: 44",
                                  "bus only: 18  neither: 24",
                                  "regions sum to: 120"],
                                 1.15, 1.55, color=PASTEL_GREEN, size=18)
        toks = drop([('useNA="no"', CORAL, -4.6, -2.55),
                     ("dropna=True", GOLD, -0.6, -2.55),
                     ("COUNTIFS = 34", PASTEL_GREEN, 3.8, -2.55)], y_from=-1.6)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1, *lines2, *toks), head, sign
        self.end_beat()

        # B11 CROSS audit
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("ILLUSTRATIVE CLAIM · AUDIT")
        head = self.header("Vanished overlap")
        claim = self.chip("“30 at least one · 10 neither”", CORAL, w=6.4, h=0.95, size=26)
        place(claim, 0, 2.05)
        ln = cross_out(claim)
        rail = []
        for i, letter in enumerate("CROSS"):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD, PASTEL_PURPLE, PASTEL_GREEN][i],
                             r=0.42, size=24)
            tok.move_to([-4.4 + 2.2 * i, 0.75, 0]); tok.set_opacity(0)
            self.add(tok); rail.append(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in rail], lag_ratio=0.2),
                    run_time=1.6, rate_func=ease_out_bounce)
        fixes = drop([("25 · at least one", PASTEL_GREEN, -4.6, -1.15),
                      ("15 · neither", CYAN, -1.55, -1.15),
                      ("22 · not coding", GOLD, 1.55, -1.15),
                      ("both · 5 kept", CORAL, 4.6, -1.15)], y_from=-0.15)
        note = self.label("agreement between programs ≠ right regions",
                          color=TEXT_MUTED, size=23)
        self.slide_in(note, [0, -2.55, 0])
        self.sway(fixes + rail, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(claim, ln, note, *rail, *fixes), head, sign
        self.end_beat()

        # B12 extension unanswered
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Add walking as a third event")
        circles = []
        for (x, y, c, nm) in [(-1.15, 0.85, PASTEL_BLUE, "MTR"),
                              (1.15, 0.85, GOLD, "bus"),
                              (0, -0.55, PASTEL_GREEN, "walking")]:
            circ = Circle(radius=1.45, fill_color=c, fill_opacity=0.25,
                          stroke_color=c, stroke_width=4).move_to([x, y, 0])
            lab = self.label(nm, color=c, size=23).move_to([x * 1.7, y + (1.65 if y > 0 else -1.65), 0])
            g = VGroup(circ, lab); g.shift(DOWN * 0.4); self.add(g); circles.append(g)
        self.play_t(LaggedStart(*[c.animate.shift(UP * 0.4) for c in circles],
                    lag_ratio=0.2), run_time=1.7, rate_func=ease_out_cubic)
        toks = drop([("regions ?", CYAN, -4.9, -1.55),
                     ("extra count ?", PASTEL_PURPLE, 4.9, -1.55)], y_from=-0.3)
        note = self.label("predict first · no answer yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.75, 0])
        self.sway(circles, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(note, *circles, *toks), head, sign
        self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TAKEAWAY")
        head = self.header("One region first, then count")
        toks = drop([("region", PASTEL_BLUE, -5.2, 1.55), ("overlap", CORAL, -2.6, 1.55),
                     ("union", CYAN, 0, 1.55), ("negation", GOLD, 2.6, 1.55),
                     ("partition", PASTEL_GREEN, 5.2, 1.55)], y_from=2.9)
        line1 = self.label("Margins may share people · partitions cannot",
                           color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("Subtract overlap once · translate negation",
                           color=CYAN, size=27)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2, rate_func=ease_out_cubic)
        line3 = self.label("Check regions rebuild the whole.",
                           color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(line1, line2, rule, line3, *toks), head, sign
        self.end_beat()

        # B14 credits
        self.start_beat(beat["B14"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.8)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        credit = self.label("FlippedStat — by the Department of Statistics\nand Data Science, The Chinese University of Hong Kong",
                            color=TEXT_LIGHT, size=27)
        credit.move_to([0, -0.75, 0])
        for m in (logo, credit): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), credit.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.wait_t(2.3)
        self.fade_out(logo, credit, run_time=0.7); self.end_beat()
