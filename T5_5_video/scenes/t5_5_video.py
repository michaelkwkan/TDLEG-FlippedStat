import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - adding "or" counts the overlap twice; correction counts
# every region exactly once. Deck examples only; B13 EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.57,'B02':1.53,'B03':1.18,'B04':1.43,'B05':1.38,'B06':1.56,'B07':1.62,'B08':1.55,'B09':1.52,'B10':1.46,'B11':1.80,'B12':1.37,'B13':1.90,'B14':1.90}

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
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.75, rate_func=ease_out_cubic)
            return ln
        def place(mob, x, y, fade=True):
            mob.move_to([x, y, 0])
            if fade: self.fade_in(mob)
            else: self.add(mob)
            return mob
        def venn2(cx=0.0, cy=0.45, r=1.55, gap=1.05, c1=CORAL, c2=CYAN):
            a = Circle(radius=r, fill_color=c1, fill_opacity=0.32,
                       stroke_color=c1, stroke_width=4).move_to([cx-gap, cy, 0])
            b = Circle(radius=r, fill_color=c2, fill_opacity=0.32,
                       stroke_color=c2, stroke_width=4).move_to([cx+gap, cy, 0])
            return a, b
        def eq_pieces(pieces, y=-2.25, size=44):
            """pieces: list of (tex, color); returns group centred, not added."""
            mobs = []
            for tex, col in pieces:
                m = MathTex(tex, color=col).scale(size/44)
                mobs.append(m)
            g = VGroup(*mobs).arrange(RIGHT, buff=0.18)
            g.move_to([0, y, 0])
            return g

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Counted Twice", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.5 · Addition law", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: red 26 + face 12 -> naive 38
        self.start_beat(beat["B01"])
        sign = self.signpost("RED OR FACE?")
        head = self.header("Twenty-six plus twelve?")
        a, b = venn2(cy=0.55)
        a.shift(LEFT*2.6); b.shift(RIGHT*2.6)
        self.add(a, b)
        self.play_t(a.animate.shift(RIGHT*2.6), b.animate.shift(LEFT*2.6),
                    run_time=1.6, rate_func=ease_in_out_sine)
        la = place(self.label("red 26", color=CORAL, size=26), -2.7, 2.35)
        lb = place(self.label("face 12", color=CYAN, size=26), 2.7, 2.35)
        naive = place(self.chip("26 + 12 = 38 ?", GOLD, w=3.4, size=26), 0, -1.85)
        self.pulse([naive], run_time=1.2)
        glow = Circle(radius=0.62, fill_color=GOLD, fill_opacity=0.55,
                      stroke_width=0).move_to([0, 0.55, 0])
        self.fade_in(glow, opacity=0.55)
        self.pulse([glow], run_time=1.3, factor=1.25)
        q = place(self.token("?", GOLD, r=0.42, size=26), 0, 0.55)
        self.sway([a, b, la, lb], run_time=1.6)
        self.fade_out(sign, head, a, b, la, lb, naive, glow, q); self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Thirty-eight, fewer, or more?")
        chips = []
        for i, (txt, col) in enumerate([("38 cards", CORAL), ("fewer", PASTEL_GREEN), ("more", PASTEL_PURPLE)]):
            c = self.chip(txt, col, w=3.0, h=0.95, size=27)
            c.move_to([-4.2 + 4.2*i, 2.2, 0]); self.add(c); chips.append(c)
            self.play_t(c.animate.move_to([-4.2 + 4.2*i, 0.75, 0]),
                        run_time=0.85, rate_func=ease_out_bounce)
        a, b = venn2(cy=-1.35, r=1.05, gap=0.72)
        self.play_t(GrowFromCenter(a), GrowFromCenter(b), run_time=1.1, rate_func=ease_out_cubic)
        q = place(self.token("?", GOLD, r=0.4, size=24), 0, -1.35)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway([q], run_time=1.8, dy=0.12)
        self.fade_out(sign, head, *chips, a, b, q); self.end_beat()

        # B03 overlap counted twice -> 32
        self.start_beat(beat["B03"])
        sign = self.signpost("THE OVERLAP")
        head = self.header("Six cards, counted twice")
        a, b = venn2(cy=0.75)
        self.play_t(GrowFromCenter(a), GrowFromCenter(b), run_time=1.1, rate_func=ease_out_cubic)
        labs = [place(self.label("only red 20", color=CORAL, size=23), -2.15, 0.75),
                place(self.label("both 6", color=GOLD, size=25), 0, 0.75),
                place(self.label("only face 6", color=CYAN, size=23), 2.15, 0.75),
                place(self.label("neither 20", color=TEXT_MUTED, size=22), 5.15, 0.75)]
        tally = place(self.chip("tally: x1", GOLD, w=2.6, size=24), 0, 2.55)
        self.pulse([labs[1]], run_time=1.0)
        tally2 = self.chip("tally: x2 !", CORAL, w=2.6, size=24).move_to([0, 2.55, 0])
        self.play_t(tally.animate.become(tally2), run_time=0.8, rate_func=smooth)
        eq = eq_pieces([("26+12", TEXT_LIGHT), ("-6", CORAL), ("=32", PASTEL_GREEN),
                        (r"=\frac{8}{13}\approx0.62", GOLD)], y=-1.95)
        for m in eq: self.fade_in(m, run_time=0.55)
        self.pulse([eq[1]], run_time=1.0)
        tally3 = self.chip("tally: x1", PASTEL_GREEN, w=2.6, size=24).move_to([0, 2.55, 0])
        self.play_t(tally.animate.become(tally3), run_time=0.8, rate_func=smooth)
        self.sway([a, b], run_time=1.4)
        self.fade_out(sign, head, a, b, *labs, tally, eq); self.end_beat()

        # B04 addition law formalise
        self.start_beat(beat["B04"])
        sign = self.signpost("ADDITION LAW")
        head = self.header("Subtract the duplicate once")
        a, b = venn2(cy=1.05, r=1.25, gap=0.85, c1=PASTEL_BLUE, c2=PASTEL_PURPLE)
        self.play_t(GrowFromCenter(a), GrowFromCenter(b), run_time=1.1, rate_func=ease_out_cubic)
        la = place(MathTex("A", color=PASTEL_BLUE).scale(1.1), -1.75, 1.05)
        lb = place(MathTex("B", color=PASTEL_PURPLE).scale(1.1), 1.75, 1.05)
        cap = place(MathTex(r"A\cap B", color=GOLD).scale(0.85), 0, 1.05)
        eq = eq_pieces([(r"P(A\cup B)=", TEXT_LIGHT), ("P(A)", PASTEL_BLUE),
                        ("+P(B)", PASTEL_PURPLE), (r"-P(A\cap B)", GOLD)], y=-1.55, size=50)
        for m in eq: self.fade_in(m, run_time=0.6)
        self.pulse([eq[1], a], run_time=1.0)
        self.pulse([eq[2], b], run_time=1.0)
        self.pulse([eq[3], cap], run_time=1.2, factor=1.18)
        note = place(self.label("inclusive or: both allowed", color=TEXT_MUTED, size=23), 0, -2.55)
        self.sway([a, b, la, lb], run_time=1.4)
        self.fade_out(sign, head, a, b, la, lb, cap, eq, note); self.end_beat()

        # B05 subjects synthetic
        self.start_beat(beat["B05"])
        sign = self.signpost("SYNTHETIC SURVEY")
        head = self.header("Maths or statistics?")
        specs = [("maths only\n50", PASTEL_BLUE, 50), ("both\n40", GOLD, 40),
                 ("stats only\n30", PASTEL_PURPLE, 30), ("neither\n80", TEXT_MUTED, 80)]
        bars = []
        for i, (txt, col, val) in enumerate(specs):
            x = -4.8 + 3.2*i; h = 0.35 + val/80*2.1
            bar = Rectangle(width=2.2, height=0.05, fill_color=col,
                            fill_opacity=0.85, stroke_width=0).move_to([x, -0.55, 0])
            self.add(bar)
            target = Rectangle(width=2.2, height=h, fill_color=col,
                               fill_opacity=0.85, stroke_width=0).move_to([x, -0.55+h/2, 0])
            self.play_t(bar.animate.become(target), run_time=0.85, rate_func=ease_out_cubic)
            lab = self.label(txt, color=TEXT_LIGHT, size=21)
            lab.move_to([x, -1.05, 0]); self.fade_in(lab, run_time=0.45)
            bars += [bar, lab]
        eq = eq_pieces([("90+70", TEXT_LIGHT), ("-40", CORAL), ("=120", PASTEL_GREEN),
                        (r"\Rightarrow 0.60", GOLD)], y=2.35, size=42)
        for m in eq: self.fade_in(m, run_time=0.5)
        self.pulse([eq[1]], run_time=0.9)
        self.sway(bars[::2], run_time=1.4, dy=0.05)
        self.fade_out(sign, head, *bars, eq); self.end_beat()

        # B06 disjoint die
        self.start_beat(beat["B06"])
        sign = self.signpost("MUTUALLY EXCLUSIVE")
        head = self.header("Circles that never touch")
        faces = []
        for i, (txt, col, x) in enumerate([("2", PASTEL_GREEN, -4.6), ("4", PASTEL_GREEN, -3.3),
                                           ("6", PASTEL_GREEN, -2.0), ("1", GOLD, 2.6)]):
            t = self.token(txt, col, r=0.55, size=28).move_to([x, 2.4, 0])
            self.add(t)
            self.play_t(t.animate.move_to([x, 0.85, 0]), run_time=0.8,
                        rate_func=ease_out_bounce)
            faces.append(t)
        a = Circle(radius=1.55, fill_color=PASTEL_GREEN, fill_opacity=0.18,
                   stroke_color=PASTEL_GREEN, stroke_width=4).move_to([-3.3, 0.85, 0])
        b = Circle(radius=1.05, fill_color=GOLD, fill_opacity=0.18,
                   stroke_color=GOLD, stroke_width=4).move_to([2.6, 0.85, 0])
        self.play_t(GrowFromCenter(a), GrowFromCenter(b), run_time=1.1, rate_func=ease_out_cubic)
        la = place(self.label("even", color=PASTEL_GREEN, size=24), -3.3, -1.05)
        lb = place(self.label("equals 1", color=GOLD, size=24), 2.6, -1.05)
        eq = eq_pieces([(r"\frac36+\frac16", TEXT_LIGHT), (r"-0", CORAL),
                        (r"=\frac46", PASTEL_GREEN)], y=-2.05, size=46)
        for m in eq: self.fade_in(m, run_time=0.55)
        self.play_t(eq[1].animate.scale(0.55).set_opacity(0.45), run_time=0.9,
                    rate_func=ease_in_out_sine)
        note = place(self.chip("exclusive, not independent", CORAL, w=4.6, size=22), 0, 2.55)
        self.pulse([note], run_time=1.0, factor=1.06)
        self.fade_out(sign, head, *faces, a, b, la, lb, eq, note); self.end_beat()

        # B07 triage partition
        self.start_beat(beat["B07"])
        sign = self.signpost("SYNTHETIC TRIAGE")
        head = self.header("A partition fills one whole")
        x0, width, y = -5.5, 11.0, 0.55
        outline = Rectangle(width=width, height=1.15, fill_color=SURFACE,
                            fill_opacity=0.45, stroke_color=TEXT_MUTED,
                            stroke_width=3).move_to([0, y, 0])
        self.fade_in(outline)
        segs = []; x = x0
        for txt, frac, col in [("routine 0.50", 0.50, PASTEL_GREEN),
                               ("urgent 0.30", 0.30, GOLD),
                               ("critical 0.20", 0.20, CORAL)]:
            w = frac*width
            seg = Rectangle(width=0.05, height=1.15, fill_color=col,
                            fill_opacity=0.9, stroke_width=0).move_to([x+0.03, y, 0])
            self.add(seg)
            target = Rectangle(width=w, height=1.15, fill_color=col,
                               fill_opacity=0.9, stroke_width=0).move_to([x+w/2, y, 0])
            self.play_t(seg.animate.become(target), run_time=1.0, rate_func=ease_out_cubic)
            lab = self.label(txt, color=INK_DARK, size=23).move_to([x+w/2, y, 0])
            self.fade_in(lab, run_time=0.5)
            segs += [seg, lab]; x += w
        eq = eq_pieces([("0.50+0.30+0.20=1.00", TEXT_LIGHT)], y=2.15, size=44)
        self.fade_in(eq)
        bracket = Line([-5.5, -0.45, 0], [3.3, -0.45, 0], color=CYAN, stroke_width=5)
        self.add(bracket)
        self.play_t(bracket.animate.become(
            Line([-5.5, -0.45, 0], [3.3, -0.45, 0], color=CYAN, stroke_width=5)),
            run_time=0.7, rate_func=ease_out_cubic)
        blab = place(self.label("routine or urgent = 0.80", color=CYAN, size=25), -1.1, -1.15)
        self.pulse([blab], run_time=1.0, factor=1.07)
        self.sway(segs[::2], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, outline, *segs, eq, bracket, blab); self.end_beat()

        # B08 three clubs 105%
        self.start_beat(beat["B08"])
        sign = self.signpost("SYNTHETIC CLUBS")
        head = self.header("One hundred five percent?")
        bars = []
        for i, (txt, val, col) in enumerate([("A 40", 40, PASTEL_BLUE),
                                             ("B 35", 35, PASTEL_GREEN),
                                             ("C 30", 30, CORAL)]):
            x = -4.2 + 3.4*i; h = val/40*2.3
            bar = Rectangle(width=2.3, height=0.05, fill_color=col,
                            fill_opacity=0.88, stroke_width=0).move_to([x, -1.15, 0])
            self.add(bar)
            target = Rectangle(width=2.3, height=h, fill_color=col,
                               fill_opacity=0.88, stroke_width=0).move_to([x, -1.15+h/2, 0])
            self.play_t(bar.animate.become(target), run_time=0.9, rate_func=ease_out_cubic)
            lab = self.label(txt, color=col, size=26).move_to([x, -1.62, 0])
            self.fade_in(lab, run_time=0.45)
            bars += [bar, lab]
        ceil = Line([-6.2, 1.95, 0], [4.6, 1.95, 0], color=TEXT_MUTED, stroke_width=3)
        clab = self.label("100 students", color=TEXT_MUTED, size=21).move_to([-4.9, 2.3, 0])
        self.fade_in(VGroup(ceil, clab))
        claim = place(self.chip("40+35+30 = 105%", CORAL, w=4.2, size=27), 1.6, 2.55)
        ln = cross_out(claim)
        qs = [place(self.token("?", GOLD, r=0.38, size=22), x, 0.15)
              for x in (-2.5, 0.9)]
        self.pulse(qs, run_time=1.1)
        self.sway(bars[::2], run_time=1.3, dy=0.04)
        self.fade_out(sign, head, *bars, ceil, clab, claim, ln, *qs); self.end_beat()

        # B09 inclusion-exclusion tally
        self.start_beat(beat["B09"])
        sign = self.signpost("INCLUSION-EXCLUSION")
        head = self.header("Every region, exactly once")
        circles = []
        for (cx, cy, col) in [(-1.05, 1.15, PASTEL_BLUE), (1.05, 1.15, PASTEL_GREEN),
                              (0, -0.15, CORAL)]:
            c = Circle(radius=1.45, fill_color=col, fill_opacity=0.26,
                       stroke_color=col, stroke_width=4).move_to([cx, cy, 0])
            circles.append(c)
        self.play_t(*[GrowFromCenter(c) for c in circles], run_time=1.1, rate_func=ease_out_cubic)
        centre = place(self.token("ABC", GOLD, r=0.46, size=17), 0, 0.62)
        steps = []
        for i, txt in enumerate(["+3 singles", "-3 pairs", "+1 triple", "= 1"]):
            col = [PASTEL_BLUE, CORAL, GOLD, PASTEL_GREEN][i]
            chip = self.chip(txt, col, w=2.35, size=22).move_to([4.55, 1.95-0.95*i, 0])
            self.slide_in(chip, [4.55, 1.95-0.95*i, 0], run_time=0.7)
            steps.append(chip)
            self.pulse([centre], run_time=0.75, factor=1.13)
        others = place(self.label("pair-only +2-1 · single-only +1", color=TEXT_MUTED, size=22), -1.6, -2.15)
        eq = eq_pieces([(r"P(A\cup B\cup C)", TEXT_LIGHT)], y=2.62, size=38)
        eq.move_to([-3.6, 2.62, 0]); self.fade_in(eq)
        self.sway(circles, run_time=1.3, dy=0.05)
        self.fade_out(sign, head, *circles, centre, *steps, others, eq); self.end_beat()

        # B10 eight regions + bounds
        self.start_beat(beat["B10"])
        sign = self.signpost("EIGHT REGIONS")
        head = self.header("Seventy-three inside, bounds agree")
        regions = v["clubs"]["regions"]
        names = ["A only", "B only", "C only", "AB only", "AC only",
                 "BC only", "ABC", "none"]
        cols = [PASTEL_BLUE, PASTEL_GREEN, CORAL, CYAN, PASTEL_PURPLE,
                PASTEL_PEACH, GOLD, TEXT_MUTED]
        bars = []
        for i, (val, nm, col) in enumerate(zip(regions, names, cols)):
            x = -5.6 + 1.6*i; h = 0.25 + val/27*1.9
            bar = Rectangle(width=1.15, height=0.05, fill_color=col,
                            fill_opacity=0.9, stroke_width=0).move_to([x, -0.75, 0])
            self.add(bar)
            target = Rectangle(width=1.15, height=h, fill_color=col,
                               fill_opacity=0.9, stroke_width=0).move_to([x, -0.75+h/2, 0])
            self.play_t(bar.animate.become(target), run_time=0.55, rate_func=ease_out_cubic)
            lab = self.label(f"{nm}\n{val}", color=TEXT_LIGHT, size=18).move_to([x, -1.3, 0])
            self.fade_in(lab, run_time=0.35)
            bars += [bar, lab]
        rail = Line([-5.5, -2.35, 0], [5.5, -2.35, 0], color=TEXT_MUTED, stroke_width=4)
        self.fade_in(rail)
        lo = place(self.token("0.40", CYAN, r=0.42, size=17), -1.1, -2.35)
        act = place(self.token("0.73", PASTEL_GREEN, r=0.46, size=17), 2.53, -2.35)
        hi = place(self.token("1", TEXT_LIGHT, r=0.42, size=19), 5.5, -2.35)
        # crossed 1.05 sits beyond/above the "1" rail token, clear of the
        # "none / 27" bar label at (5.6, -1.3) (QA S2 fix)
        bad = place(self.chip("1.05", CORAL, w=1.02, size=23), 6.46, -1.82)
        ln = cross_out(bad)
        self.pulse([act], run_time=1.0)
        self.fade_out(sign, head, *bars, rail, lo, act, hi, bad, ln); self.end_beat()

        # B11 workflow simulated generic UI
        self.start_beat(beat["B11"])
        sign = self.signpost("WORKFLOW · SIMULATED")
        head = self.header("Ingredients in, two routes out")
        win1 = self.window("generic chat", -3.45, 0.35, w=6.1, h=3.9, color=CYAN)
        self.fade_in(win1)
        lines1 = self.type_lines(
            ["synthetic clubs, 0/1 coding", "missing -99, diagnostics first",
             "singles, pairs, triple, bounds", "formula + direct row count"],
            x=-6.15, y=1.35, size=19, run_time=0.62, dy=0.62)
        win2 = self.window("generic console", 3.55, 0.35, w=6.0, h=3.9, color=PASTEL_GREEN)
        self.fade_in(win2)
        out_lines = v["workflow"]["output_lines"][:2] + v["workflow"]["output_lines"][4:7]
        lines2 = self.type_lines(out_lines, x=0.95, y=1.5, size=18,
                                 run_time=0.55, dy=0.55)
        chips = [place(self.chip("R: na.strings", PASTEL_BLUE, w=2.9, size=19), -3.4, -2.25),
                 place(self.chip("Python: na_values", PASTEL_PURPLE, w=3.3, size=19), 1.6, -2.25),
                 place(self.chip("73 = 73", PASTEL_GREEN, w=2.2, size=21), 4.9, -2.25)]
        self.pulse([chips[2]], run_time=1.0)
        self.fade_out(sign, head, win1, win2, *lines1, *lines2, *chips); self.end_beat()

        # B12 C.R.O.S.S. audit
        self.start_beat(beat["B12"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Reject the impossible headline")
        claim = place(self.chip("105% in a club", CORAL, w=4.4, h=0.95, size=28), 0, 1.85)
        ln = cross_out(claim)
        ill = place(self.label("illustrative invented claim", color=TEXT_MUTED, size=21), 0, 1.05)
        letters = []
        for i, (ch, col) in enumerate(zip("CROSS", [CYAN, PASTEL_BLUE, PASTEL_PURPLE, GOLD, PASTEL_GREEN])):
            t = self.token(ch, col, r=0.5, size=26).move_to([-4.4 + 2.2*i, 2.6, 0])
            self.add(t)
            self.play_t(t.animate.move_to([-4.4 + 2.2*i, 0.05, 0]), run_time=0.75,
                        rate_func=ease_out_bounce)
            letters.append(t)
        subs = [place(self.label(s, color=TEXT_MUTED, size=18), -4.4 + 2.2*i, -0.85)
                for i, s in enumerate(["count", "recompute", "other tools", "principles", "scope"])]
        fix = [place(self.chip("0.73 somewhere", PASTEL_GREEN, w=3.6, size=23), -2.3, -1.95),
               place(self.chip("0.27 nowhere", CYAN, w=3.6, size=23), 2.3, -1.95)]
        self.pulse(fix, run_time=1.1, factor=1.07)
        self.sway(letters, run_time=1.3, dy=0.06)
        self.fade_out(sign, head, claim, ln, ill, *letters, *subs, *fix); self.end_beat()

        # B13 harder unanswered EXTENSION
        self.start_beat(beat["B13"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Add a fourth club, D")
        # True four-set Venn: congruent ellipses (semi-axes 2.1 x 1.25),
        # centres (+-0.55, 0.65/-0.45), major axes radial. All 15 non-empty
        # membership regions exist (grid-checked); the ABCD token disc
        # (r=0.52, even pulsed x1.16) lies wholly inside all four ellipses,
        # unlike the previous four circles, which had no common region.
        circles, labels = [], []
        for (cx, cy, ang, col, letter, lx, ly) in [
                (-0.55, 0.65, 135, PASTEL_BLUE, "A", -1.77, 1.87),
                (0.55, 0.65, 45, PASTEL_GREEN, "B", 1.77, 1.87),
                (-0.55, -0.45, -135, CORAL, "C", -1.77, -1.67),
                (0.55, -0.45, -45, PASTEL_PURPLE, "D", 1.77, -1.67)]:
            e = Ellipse(width=4.2, height=2.5, fill_color=col,
                        fill_opacity=0.22, stroke_color=col, stroke_width=4)
            e.rotate(ang * DEGREES).move_to([cx, cy, 0])
            circles.append(e)
            labels.append(self.label(letter, color=col, size=27)
                          .move_to([lx, ly, 0]))
        self.play_t(*[GrowFromCenter(m) for m in circles + labels],
                    run_time=1.1, rate_func=ease_out_cubic)
        centre = place(self.token("ABCD", GOLD, r=0.52, size=16), 0, 0.1)
        slots = []
        for i, txt in enumerate(["singles ?", "pairs ?", "triples ?", "quadruple ?"]):
            chip = self.chip(txt, GOLD, w=2.7, size=21).move_to([4.9, 1.8-0.95*i, 0])
            self.slide_in(chip, [4.9, 1.8-0.95*i, 0], run_time=0.7)
            slots.append(chip)
        self.pulse([centre], run_time=1.2, factor=1.16)
        self.sway(circles + labels + [centre], run_time=1.6, dy=0.05)
        self.fade_out(sign, head, *circles, *labels, centre, *slots); self.end_beat()

        # B14 takeaway
        self.start_beat(beat["B14"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Count people once, then divide")
        a, b = venn2(cy=1.15, r=1.2, gap=0.82)
        self.play_t(GrowFromCenter(a), GrowFromCenter(b), run_time=1.1, rate_func=ease_out_cubic)
        dup = place(self.token("x2", CORAL, r=0.44, size=20), 0, 1.15)
        self.pulse([dup], run_time=0.9)
        once = self.token("x1", PASTEL_GREEN, r=0.44, size=20).move_to([0, 1.15, 0])
        self.play_t(dup.animate.become(once), run_time=0.85, rate_func=smooth)
        lines = [place(self.label("Sketch regions. Find duplicates.", color=TEXT_LIGHT, size=27), 0, -0.85),
                 place(self.label("Subtract once. Check bounds.", color=TEXT_LIGHT, size=27), 0, -1.6)]
        rule = Line([-3.4, -2.25, 0], [-3.4, -2.25, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.25, 0], [3.4, -2.25, 0],
                    color=GOLD, stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
        self.sway([a, b], run_time=1.4, dy=0.05)
        self.fade_out(sign, head, a, b, dup, *lines, rule); self.end_beat()

        # B15 credits
        self.start_beat(beat["B15"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        brand = self.label("FlippedStat", color=CYAN, size=40); brand.move_to([0, -0.35, 0])
        dept = self.label("by the Department of Statistics and Data Science",
                          color=TEXT_LIGHT, size=25); dept.move_to([0, -1.25, 0])
        uni = self.label("The Chinese University of Hong Kong",
                         color=TEXT_MUTED, size=25); uni.move_to([0, -1.95, 0])
        for m in (logo, brand, dept, uni): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), brand.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.play_t(dept.animate.set_opacity(1), uni.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.wait_t(1.6)
        self.fade_out(logo, brand, dept, uni, run_time=0.8); self.end_beat()
