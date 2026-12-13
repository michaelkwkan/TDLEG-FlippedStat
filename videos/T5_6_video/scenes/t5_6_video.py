import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - conditioning swaps the denominator; same numerator,
# different surviving world, so P(A|B) != P(B|A), catastrophically when rare.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_6_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.15,'B02':1.69,'B03':1.41,'B04':1.86,'B05':1.66,
                   'B06':1.80,'B07':2.04,'B08':1.11,'B09':2.02,'B10':1.98,
                   'B11':2.13,'B12':1.39,'B13':1.89,'B14':2.04}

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
        self.slide_in(h, [1.9, y, 0], run_time=0.9)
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
        def eq_pieces(pieces, y=-2.2, size=44, x=0.0):
            mobs = [MathTex(tex, color=col).scale(size/44) for tex, col in pieces]
            g = VGroup(*mobs).arrange(RIGHT, buff=0.18)
            g.move_to([x, y, 0])
            return g
        def grow_line(p1, p2, color=TEXT_MUTED, width=4, run_time=0.7):
            ln = Line(p1, p1, color=color, stroke_width=width)
            self.add(ln)
            self.play_t(ln.animate.become(Line(p1, p2, color=color,
                        stroke_width=width)), run_time=run_time,
                        rate_func=ease_out_cubic)
            return ln

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Swap the Denominator", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.6 · Multiplication law and conditional probability",
                           color=TEXT_MUTED, size=25); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: synthetic factory alarm
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC FACTORY")
        head = self.header("Ninety percent faulty?")
        box = RoundedRectangle(corner_radius=0.25, width=8.6, height=2.5,
                               fill_color=SURFACE, fill_opacity=0.5,
                               stroke_color=TEXT_MUTED, stroke_width=3).move_to([-1.2, 0.85, 0])
        self.fade_in(box)
        lab = place(self.label("1,000 machines · synthetic", color=TEXT_MUTED, size=23), -1.2, 1.72)
        toks = []
        for i in range(10):
            t = self.token("", CORAL, r=0.27).move_to([-4.6 + 0.75*i, 2.6, 0])
            self.add(t)
            self.play_t(t.animate.move_to([-4.6 + 0.75*i, 0.85, 0]),
                        run_time=0.45, rate_func=ease_out_bounce)
            toks.append(t)
        flab = place(self.label("only 10 faulty", color=CORAL, size=24), -1.2, 0.05)
        dots = []
        for i in range(9):
            d = Dot(radius=0.13, color=GOLD).move_to([-4.6 + 0.75*i, 0.85, 0])
            dots.append(d)
        self.play_t(*[GrowFromCenter(d) for d in dots], run_time=0.9, rate_func=ease_out_cubic)
        alab = place(self.label("9 trigger an alarm", color=GOLD, size=24), -1.2, -0.62)
        alarm = place(self.chip("ALARM!", GOLD, w=2.3, h=0.95, size=30), 4.85, 1.35)
        arcs = VGroup(*[Ellipse(width=w, height=w*0.62, stroke_color=GOLD,
                                stroke_width=4, fill_opacity=0).move_to([4.85, 1.35, 0])
                        for w in (3.1, 3.9)])
        self.add(arcs); self.pulse([arcs], run_time=0.9, factor=1.06)
        claim = place(self.chip("90% faulty ?", CORAL, w=3.1, size=27), 4.85, -0.35)
        self.pulse([alarm, claim], run_time=1.2, factor=1.09)
        self.sway(toks, run_time=1.4, dy=0.05)
        self.fade_out(sign, head, box, lab, flab, alab, alarm, arcs, claim, *toks, *dots); self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Among sounding alarms?")
        chips = []
        for i, (txt, col) in enumerate([("near 90%", CORAL), ("near half", GOLD),
                                        ("far below half", PASTEL_GREEN)]):
            c = self.chip(txt, col, w=3.5, h=0.95, size=27)
            c.move_to([-4.3 + 4.3*i, 2.3, 0]); self.add(c); chips.append(c)
            self.play_t(c.animate.move_to([-4.3 + 4.3*i, 1.15, 0]),
                        run_time=0.85, rate_func=ease_out_bounce)
        frame = RoundedRectangle(corner_radius=0.25, width=7.6, height=1.7,
                                 fill_color=SURFACE, fill_opacity=0.45,
                                 stroke_color=GOLD, stroke_width=4).move_to([0, -1.15, 0])
        self.fade_in(frame)
        flab = place(self.label("the sounding-alarm world", color=GOLD, size=25), 0, -1.15)
        q = place(self.token("?", GOLD, r=0.42, size=26), 0, -0.05)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway([q], run_time=1.8, dy=0.12)
        self.fade_out(sign, head, frame, flab, q, *chips); self.end_beat()

        # B03 die: restrict to even world
        self.start_beat(beat["B03"])
        sign = self.signpost("EVEN NEWS")
        head = self.header("Odd faces leave the room")
        faces = []
        for i, n in enumerate(range(1, 7)):
            col = PASTEL_BLUE if n % 2 == 0 else TEXT_MUTED
            t = self.token(str(n), col, r=0.58, size=30).move_to([-5.0 + 2.0*i, 2.5, 0])
            self.add(t)
            self.play_t(t.animate.move_to([-5.0 + 2.0*i, 1.15, 0]),
                        run_time=0.6, rate_func=ease_out_bounce)
            faces.append(t)
        before = place(self.chip("pass 3:  3 of 6 = 0.50", TEXT_MUTED, w=4.6, size=24), 0, 2.35)
        odds = [faces[0], faces[2], faces[4]]
        self.play_t(*[t.animate.shift(DOWN*1.7).set_opacity(0.18) for t in odds],
                    run_time=1.2, rate_func=ease_in_out_sine)
        bracket = grow_line([-3.7, 0.25, 0], [3.7, 0.25, 0], color=CYAN, width=5)
        blab = place(self.label("surviving world {2, 4, 6}", color=CYAN, size=25), 0, -0.3)
        rings = []
        for t in (faces[3], faces[5]):
            r = Circle(radius=0.72, stroke_color=PASTEL_GREEN, stroke_width=5,
                       fill_opacity=0).move_to(t.get_center())
            rings.append(r)
        self.play_t(*[GrowFromCenter(r) for r in rings], run_time=0.9, rate_func=ease_out_cubic)
        eq = eq_pieces([(r"P(>3\mid\mathrm{even})=", TEXT_LIGHT),
                        (r"\frac{2}{3}\approx0.67", PASTEL_GREEN)], y=-1.75, size=48)
        self.fade_in(eq, run_time=0.7)
        self.pulse([eq[1]], run_time=1.1)
        self.fade_out(sign, head, before, bracket, blab, eq, *faces, *rings); self.end_beat()

        # B04 definition
        self.start_beat(beat["B04"])
        sign = self.signpost("CONDITIONING")
        head = self.header("Overlap over surviving world")
        a = Circle(radius=1.35, fill_color=PASTEL_BLUE, fill_opacity=0.30,
                   stroke_color=PASTEL_BLUE, stroke_width=4).move_to([-0.95, 1.15, 0])
        b = Circle(radius=1.35, fill_color=PASTEL_PURPLE, fill_opacity=0.30,
                   stroke_color=PASTEL_PURPLE, stroke_width=4).move_to([0.95, 1.15, 0])
        self.play_t(GrowFromCenter(a), GrowFromCenter(b), run_time=1.1, rate_func=ease_out_cubic)
        la = place(MathTex("A", color=PASTEL_BLUE).scale(1.1), -1.7, 1.15)
        lb = place(MathTex("B", color=PASTEL_PURPLE).scale(1.1), 1.7, 1.15)
        cap = place(MathTex(r"A\cap B", color=GOLD).scale(0.85), 0, 1.15)
        alab = place(self.label("A: wanted · B: news", color=TEXT_MUTED, size=23), 0, 2.75)
        eq = eq_pieces([(r"P(A\mid B)=", TEXT_LIGHT),
                        (r"\dfrac{P(A\cap B)}{P(B)}", GOLD)], y=-1.15, size=54)
        self.fade_in(eq, run_time=0.7)
        self.pulse([eq[1], cap], run_time=1.2, factor=1.12)
        note = place(self.chip("P(B) > 0, else undefined", CORAL, w=4.9, size=23), 0, -2.45)
        self.sway([a, b], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, a, b, la, lb, cap, alab, eq, note); self.end_beat()

        # B05 multiplication law, two aces
        self.start_beat(beat["B05"])
        sign = self.signpost("MULTIPLICATION LAW")
        head = self.header("Paths multiply, pack shrinks")
        law = eq_pieces([(r"P(A\cap B)=", TEXT_LIGHT), (r"P(B)", PASTEL_PURPLE),
                         (r"P(A\mid B)", PASTEL_BLUE)], y=2.45, size=46)
        for m in law: self.fade_in(m, run_time=0.5)
        cards = []
        for i in range(5):
            c = RoundedRectangle(corner_radius=0.12, width=1.15, height=1.65,
                                 fill_color=TEXT_LIGHT, fill_opacity=0.92,
                                 stroke_color=TEXT_MUTED, stroke_width=2)
            c.move_to([-4.4 + 0.22*i, 0.55 + 0.1*i, 0]); cards.append(c)
        self.play_t(*[GrowFromCenter(c) for c in cards], run_time=0.9, rate_func=ease_out_cubic)
        decklab = place(self.label("52 cards · 4 aces", color=TEXT_LIGHT, size=25), -3.9, -0.75)
        ace1 = place(self.token("A", CORAL, r=0.5, size=26), -1.2, 0.75)
        self.play_t(ace1.animate.move_to([0.4, 0.75, 0]), run_time=1.0, rate_func=ease_in_out_sine)
        deck2 = self.label("51 left · 3 aces", color=GOLD, size=25).move_to([-3.9, -0.75, 0])
        self.play_t(decklab.animate.become(deck2), run_time=0.8, rate_func=smooth)
        ace2 = place(self.token("A", CORAL, r=0.5, size=26), 2.2, 0.75)
        self.play_t(ace2.animate.move_to([3.8, 0.75, 0]), run_time=1.0, rate_func=ease_in_out_sine)
        eq = eq_pieces([(r"\frac{4}{52}", PASTEL_PURPLE), (r"\times\frac{3}{51}", PASTEL_BLUE),
                        (r"=\frac{1}{221}\approx0.0045", PASTEL_GREEN)], y=-2.0, size=46)
        self.fade_in(eq, run_time=0.7)
        self.pulse([eq[2]], run_time=1.1)
        self.fade_out(sign, head, law, decklab, ace1, ace2, eq, *cards); self.end_beat()

        # B06 tutorial table + bars
        self.start_beat(beat["B06"])
        sign = self.signpost("SYNTHETIC CLASS")
        head = self.header("Two groups, two pass rates")
        cells = []
        specs = [("attended\npass 80", PASTEL_GREEN, -4.6, 1.55),
                 ("attended\nfail 20", TEXT_MUTED, -1.9, 1.55),
                 ("not attended\npass 45", CYAN, -4.6, -0.15),
                 ("not attended\nfail 55", TEXT_MUTED, -1.9, -0.15)]
        for txt, col, x, y in specs:
            c = self.chip(txt, col, w=2.45, h=1.25, size=21).move_to([x, y, 0])
            self.add(c)
            self.play_t(c.animate.shift(UP*0.35), run_time=0.55, rate_func=ease_out_cubic)
            cells.append(c)
        bars = []
        for i, (txt, val, col) in enumerate([("attended 0.80", 0.80, PASTEL_GREEN),
                                             ("not 0.45", 0.45, CYAN)]):
            x = 2.2 + 2.7*i; h = val*3.0
            bar = Rectangle(width=1.7, height=0.05, fill_color=col, fill_opacity=0.9,
                            stroke_width=0).move_to([x, -0.85, 0])
            self.add(bar)
            target = Rectangle(width=1.7, height=h, fill_color=col, fill_opacity=0.9,
                               stroke_width=0).move_to([x, -0.85 + h/2, 0])
            self.play_t(bar.animate.become(target), run_time=0.9, rate_func=ease_out_cubic)
            lab = self.label(txt, color=col, size=22).move_to([x, -1.3, 0])
            self.fade_in(lab, run_time=0.45)
            bars += [bar, lab]
        overall_y = -0.85 + 0.625*3.0
        line = grow_line([1.1, overall_y, 0], [6.0, overall_y, 0], color=GOLD, width=4)
        olab = place(self.label("overall 0.625", color=GOLD, size=22), 5.15, overall_y + 0.45)
        note = place(self.chip("association, not causation", CORAL, w=5.0, size=23), -3.25, -1.85)
        self.pulse([olab], run_time=1.0, factor=1.08)
        self.fade_out(sign, head, line, olab, note, *cells, *bars); self.end_beat()

        # B07 same numerator, denominator morphs
        self.start_beat(beat["B07"])
        sign = self.signpost("THE SWAP")
        head = self.header("Eighty refuses to move")
        frame = RoundedRectangle(corner_radius=0.25, width=5.0, height=2.3,
                                 fill_color=SURFACE, fill_opacity=0.5,
                                 stroke_color=PASTEL_GREEN, stroke_width=4).move_to([-1.6, 0.95, 0])
        self.fade_in(frame)
        num = place(self.token("80", GOLD, r=0.62, size=30), -1.6, 0.95)
        flab = place(self.label("among 100 attenders", color=PASTEL_GREEN, size=25), -1.6, -0.55)
        pct = place(self.chip("80%", PASTEL_GREEN, w=2.2, h=1.0, size=34), 3.9, 0.95)
        self.pulse([num, pct], run_time=1.1, factor=1.1)
        frame2 = RoundedRectangle(corner_radius=0.25, width=6.25, height=2.3,
                                  fill_color=SURFACE, fill_opacity=0.5,
                                  stroke_color=CYAN, stroke_width=4).move_to([-1.6, 0.95, 0])
        flab2 = self.label("among 125 passers", color=CYAN, size=25).move_to([-1.6, -0.55, 0])
        pct2 = self.chip("64%", CYAN, w=2.2, h=1.0, size=34).move_to([3.9, 0.95, 0])
        self.play_t(frame.animate.become(frame2), flab.animate.become(flab2),
                    pct.animate.become(pct2), run_time=1.6, rate_func=ease_in_out_sine)
        self.pulse([num], run_time=1.0, factor=1.12)
        eq = eq_pieces([(r"\frac{0.80}{0.64}=1.25", GOLD),
                        (r"=\frac{0.625}{0.50}", TEXT_LIGHT)], y=-1.95, size=44)
        self.fade_in(eq, run_time=0.7)
        rlab = place(self.label("ratio = base rates", color=TEXT_MUTED, size=22), 0, -2.82)
        self.fade_out(sign, head, frame, num, flab, pct, eq, rlab); self.end_beat()

        # B08 urn tree
        self.start_beat(beat["B08"])
        sign = self.signpost("TREE · 5 RED 3 BLUE")
        head = self.header("Multiply along, add across")
        root = place(self.token("urn", GOLD, r=0.55, size=20), -5.3, 0.55)
        nodes = {}
        lines = []
        for key, txt, col, x, y in [("R", "R", CORAL, -2.9, 1.75), ("B", "B", PASTEL_BLUE, -2.9, -0.65)]:
            lines.append(grow_line([-4.7, 0.55, 0], [x - 0.5, y, 0], color=col))
            nodes[key] = place(self.token(txt, col, r=0.48, size=26), x, y)
        lab1 = place(self.label("5/8", color=CORAL, size=23), -4.25, 1.78)
        lab2 = place(self.label("3/8", color=PASTEL_BLUE, size=23), -4.25, -0.28)
        leaves = []
        leaf_specs = [("RR 20/56", PASTEL_GREEN, 1.75), ("RB 15/56", TEXT_MUTED, 0.75),
                      ("BR 15/56", PASTEL_GREEN, -0.65), ("BB 6/56", TEXT_MUTED, -1.65)]
        starts = [(-2.4, 1.75), (-2.4, 1.75), (-2.4, -0.65), (-2.4, -0.65)]
        branch_labs = ["4/7", "3/7", "5/7", "2/7"]
        for (txt, col, y), (sx, sy), bl in zip(leaf_specs, starts, branch_labs):
            lines.append(grow_line([sx, sy, 0], [1.15, y, 0], color=col, run_time=0.55))
            chip = place(self.chip(txt, col, w=2.9, size=24), 2.85, y)
            blab = place(self.label(bl, color=col, size=21), -0.55, (sy + y)/2 + 0.28)
            leaves += [chip, blab]
        eq = eq_pieces([(r"\frac{20}{56}+\frac{15}{56}", PASTEL_GREEN),
                        (r"=\frac{5}{8}=0.625", GOLD)], y=-2.55, size=42, x=1.2)
        self.fade_in(eq, run_time=0.7)
        self.pulse([leaves[0], leaves[4]], run_time=1.1, factor=1.08)
        self.fade_out(sign, head, root, lab1, lab2, eq, *nodes.values(), *lines, *leaves); self.end_beat()

        # B09 commute total probability + reverse
        self.start_beat(beat["B09"])
        sign = self.signpost("SYNTHETIC COMMUTE")
        head = self.header("Weight, then reverse")
        cells = []
        for txt, col, x, y in [("MTR late\n18 of 120", CYAN, -4.7, 1.6),
                               ("road late\n24 of 80", PASTEL_PEACH, -1.8, 1.6)]:
            c = self.chip(txt, col, w=2.6, h=1.25, size=21).move_to([x, y, 0])
            self.add(c)
            self.play_t(c.animate.shift(UP*0.35), run_time=0.6, rate_func=ease_out_cubic)
            cells.append(c)
        rates = [place(self.chip("0.15", CYAN, w=1.7, size=26), -4.7, 0.35),
                 place(self.chip("0.30", PASTEL_PEACH, w=1.7, size=26), -1.8, 0.35)]
        # weighted bar: 0.09 + 0.12 = 0.21, scale 22 units per unit prob
        x0, ybar = 0.9, 1.15
        segs = []
        for frac, col, txt in [(0.09, CYAN, "0.09"), (0.12, PASTEL_PEACH, "0.12")]:
            w = frac * 22
            seg = Rectangle(width=0.05, height=0.95, fill_color=col, fill_opacity=0.9,
                            stroke_width=0).move_to([x0 + 0.03, ybar, 0])
            self.add(seg)
            target = Rectangle(width=w, height=0.95, fill_color=col, fill_opacity=0.9,
                               stroke_width=0).move_to([x0 + w/2, ybar, 0])
            self.play_t(seg.animate.become(target), run_time=0.9, rate_func=ease_out_cubic)
            lab = self.label(txt, color=INK_DARK, size=22).move_to([x0 + w/2, ybar, 0])
            self.fade_in(lab, run_time=0.45)
            segs += [seg, lab]; x0 += w
        eq = eq_pieces([(r"0.60(0.15)+0.40(0.30)", TEXT_LIGHT),
                        (r"=0.21=\frac{42}{200}", PASTEL_GREEN)], y=0.05, size=40, x=3.2)
        self.fade_in(eq, run_time=0.7)
        rev = place(self.chip("reverse: 18/42 = 0.429", GOLD, w=5.2, size=25), 0, -1.55)
        self.pulse([rev], run_time=1.1, factor=1.07)
        note = place(self.label("among the 42 latecomers", color=TEXT_MUTED, size=22), 0, -2.3)
        self.fade_out(sign, head, eq, rev, note, *cells, *rates, *segs); self.end_beat()

        # B10 factory reveal: denominator bars
        self.start_beat(beat["B10"])
        sign = self.signpost("SYNTHETIC FACTORY")
        head = self.header("The sounding world: 108")
        # bar 1: among 10 faulty, 9 alarm (scale 0.07/unit, x0=-4.2)
        lab1 = place(self.label("among 10 faulty", color=CORAL, size=24), -4.2, 2.15)
        bar1 = Rectangle(width=0.05, height=0.85, fill_color=GOLD, fill_opacity=0.95,
                         stroke_width=0).move_to([-4.2, 1.35, 0])
        self.add(bar1)
        self.play_t(bar1.animate.become(Rectangle(width=0.63, height=0.85, fill_color=GOLD,
                    fill_opacity=0.95, stroke_width=0).move_to([-3.885, 1.35, 0])),
                    run_time=0.8, rate_func=ease_out_cubic)
        pct1 = place(self.chip("9 alarm = 90%", GOLD, w=3.4, size=24), 0.6, 1.35)
        lab2 = place(self.label("among 108 alarms", color=CYAN, size=24), -4.2, 0.35)
        seg_g = Rectangle(width=0.05, height=0.95, fill_color=PASTEL_GREEN, fill_opacity=0.95,
                          stroke_width=0).move_to([-4.2, -0.45, 0])
        self.add(seg_g)
        self.play_t(seg_g.animate.become(Rectangle(width=0.63, height=0.95,
                    fill_color=PASTEL_GREEN, fill_opacity=0.95, stroke_width=0)
                    .move_to([-3.885, -0.45, 0])), run_time=0.8, rate_func=ease_out_cubic)
        seg_f = Rectangle(width=0.05, height=0.95, fill_color=CORAL, fill_opacity=0.85,
                          stroke_width=0).move_to([-3.57, -0.45, 0])
        self.add(seg_f)
        self.play_t(seg_f.animate.become(Rectangle(width=6.93, height=0.95, fill_color=CORAL,
                    fill_opacity=0.85, stroke_width=0).move_to([-0.105, -0.45, 0])),
                    run_time=1.3, rate_func=ease_out_cubic)
        glab = place(self.label("9 genuine", color=PASTEL_GREEN, size=22), -3.9, -1.3)
        flab = place(self.label("99 false alarms", color=CORAL, size=24), 0.4, -1.3)
        eq = eq_pieces([(r"P(\mathrm{fault}\mid\mathrm{alarm})=", TEXT_LIGHT),
                        (r"\frac{9}{108}=\frac{1}{12}\approx0.083", PASTEL_GREEN)],
                       y=-2.25, size=44)
        self.fade_in(eq, run_time=0.7)
        self.pulse([eq[1], seg_g], run_time=1.1, factor=1.1)
        self.fade_out(sign, head, lab1, bar1, pct1, lab2, seg_g, seg_f, glab, flab, eq); self.end_beat()

        # B11 workflow simulated generic UI, verbatim outputs
        self.start_beat(beat["B11"])
        sign = self.signpost("WORKFLOW · SIMULATED")
        head = self.header("Name every denominator")
        win1 = self.window("generic chat", -3.45, 0.55, w=6.1, h=3.9, color=CYAN)
        self.fade_in(win1)
        lines1 = self.type_lines(
            ["synthetic commute file", "both directions, named totals",
             "diagnostics first", "no causal verbs, R + Python"],
            x=-6.15, y=1.55, size=19, run_time=0.62, dy=0.62)
        win2 = self.window("generic console", 3.55, 0.55, w=6.0, h=3.9, color=PASTEL_GREEN)
        self.fade_in(win2)
        out_lines = [v["workflow"]["output_lines"][i] for i in (0, 1, 4, 5, 6)]
        lines2 = self.type_lines(out_lines, x=0.95, y=1.7, size=17,
                                 run_time=0.55, dy=0.55)
        chips = [place(self.chip("=B2/SUM(B2:C2)  0.15", CYAN, w=4.3, size=20), -3.3, -2.05),
                 place(self.chip("=B2/SUM(B2:B3)  0.429", GOLD, w=4.5, size=20), 2.6, -2.05)]
        self.pulse(chips, run_time=1.0, factor=1.06)
        self.fade_out(sign, head, win1, win2, *lines1, *lines2, *chips); self.end_beat()

        # B12 C.R.O.S.S. audit of illustrative claim
        self.start_beat(beat["B12"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Reject the swapped claim")
        claim = place(self.chip("90% faulty — shut down!", CORAL, w=5.6, h=0.95, size=27), 0, 2.0)
        ln = cross_out(claim)
        ill = place(self.label("illustrative invented claim · synthetic", color=TEXT_MUTED, size=21), 0, 1.25)
        letters = []
        for i, (ch, col) in enumerate(zip("CROSS", [CYAN, PASTEL_BLUE, PASTEL_PURPLE, GOLD, PASTEL_GREEN])):
            t = self.token(ch, col, r=0.5, size=26).move_to([-4.4 + 2.2*i, 0.85, 0])
            self.add(t)
            self.play_t(t.animate.move_to([-4.4 + 2.2*i, 0.1, 0]),
                        run_time=0.7, rate_func=ease_out_bounce)
            letters.append(t)
        subs = [place(self.label(s, color=TEXT_MUTED, size=18), -4.4 + 2.2*i, -0.75)
                for i, s in enumerate(["count", "recompute", "other tools", "base rates", "scope"])]
        fix = [place(self.chip("0.90 detection", GOLD, w=3.6, size=23), -2.3, -1.8),
               place(self.chip("0.083 faulty", PASTEL_GREEN, w=3.6, size=23), 2.3, -1.8)]
        self.pulse(fix, run_time=1.1, factor=1.07)
        self.sway(letters, run_time=1.3, dy=0.06)
        self.fade_out(sign, head, claim, ln, ill, *letters, *subs, *fix); self.end_beat()

        # B13 harder unanswered EXTENSION
        self.start_beat(beat["B13"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Faults ten times commoner?")
        toks = []
        for i in range(10):
            t = self.token("", CORAL, r=0.27).move_to([-5.2 + 0.7*i, 1.55, 0])
            self.add(t); toks.append(t)
        self.play_t(*[GrowFromCenter(t) for t in toks], run_time=1.0, rate_func=ease_out_cubic)
        ghost = RoundedRectangle(corner_radius=0.25, width=7.4, height=1.5,
                                 fill_color=SURFACE, fill_opacity=0.08,
                                 stroke_color=CORAL, stroke_width=3).move_to([-2.05, 1.55, 0])
        self.add(ghost)
        glab = place(self.label("faulty group ×10 ?", color=CORAL, size=24), -2.05, 0.45)
        pins = [place(self.chip("same 1,000 total", CYAN, w=3.3, size=21), 4.35, 1.55),
                place(self.chip("alarm rates fixed", CYAN, w=3.3, size=21), 4.35, 0.45)]
        chips = []
        for i, (txt, col) in enumerate([("majority", PASTEL_GREEN), ("about half", CYAN),
                                        ("minority", GOLD), ("stay rare", CORAL)]):
            c = self.chip(txt, col, w=3.0, h=0.9, size=25)
            c.move_to([-4.95 + 3.3*i, -0.75, 0]); self.add(c); chips.append(c)
            self.play_t(c.animate.shift(UP*0.3), run_time=0.65, rate_func=ease_out_bounce)
        qs = [place(self.token("?", GOLD, r=0.4, size=24), -4.95 + 3.3*i, -1.95)
              for i in range(4)]
        self.pulse(qs, run_time=1.2, factor=1.15)
        self.pulse(chips, run_time=1.2, factor=1.06)
        self.sway(toks, run_time=1.5, dy=0.05)
        self.fade_out(sign, head, ghost, glab, *pins, *toks, *chips, *qs); self.end_beat()

        # B14 takeaway
        self.start_beat(beat["B14"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Say among, name the world")
        frame = RoundedRectangle(corner_radius=0.25, width=4.6, height=1.9,
                                 fill_color=SURFACE, fill_opacity=0.5,
                                 stroke_color=CYAN, stroke_width=4).move_to([0, 1.35, 0])
        self.fade_in(frame)
        num = place(self.token("9", GOLD, r=0.55, size=28), 0, 1.35)
        flab = place(self.label("among … ?", color=CYAN, size=26), 0, 0.05)
        self.pulse([num], run_time=1.0, factor=1.12)
        lines = [place(self.label("Numerator: who qualifies.", color=TEXT_LIGHT, size=27), 0, -0.95),
                 place(self.label("Denominator: which world.", color=TEXT_LIGHT, size=27), 0, -1.65)]
        rule = Line([-3.4, -2.3, 0], [-3.4, -2.3, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.3, 0], [3.4, -2.3, 0],
                    color=GOLD, stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
        self.sway([frame, num], run_time=1.4, dy=0.05)
        self.fade_out(sign, head, frame, num, flab, *lines, rule); self.end_beat()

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
