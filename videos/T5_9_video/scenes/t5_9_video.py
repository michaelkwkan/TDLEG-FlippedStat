import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - PPV is a prevalence curve far below the Se=0.90 line
# at low prevalence; NPV erodes the other way. Deck examples only;
# B13 threshold EXTENSION unanswered. Distinct from T5_10 two-table audit.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_9_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01':1.56,'B02':1.72,'B03':1.70,'B04':1.90,'B05':1.45,'B06':1.43,'B07':1.37,'B08':1.45,'B09':1.58,'B10':1.70,'B11':1.35,'B12':1.45,'B13':1.43,'B14':1.55}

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
        def eq_pieces(pieces, y=-2.25, size=44):
            mobs = []
            for tex, col in pieces:
                mobs.append(MathTex(tex, color=col).scale(size/44))
            g = VGroup(*mobs).arrange(RIGHT, buff=0.38)
            g.move_to([0, y, 0])
            return g
        def dial(cx, cy, frac, label_text, color=GOLD):
            ring = Circle(radius=0.85, fill_color=SURFACE, fill_opacity=0.9,
                          stroke_color=color, stroke_width=4).move_to([cx, cy, 0])
            import math
            ang = math.radians(225 - 270*frac)
            needle = Line([cx, cy, 0], [cx+0.62*math.cos(ang), cy+0.62*math.sin(ang), 0],
                          color=color, stroke_width=7)
            lab = self.label(label_text, color=color, size=24).move_to([cx, cy-1.25, 0])
            return VGroup(ring, needle, lab)
        def stack_bar(cx, cy, w, tp, fp, h=1.05):
            tot = tp+fp; tw = w*tp/tot
            a = Rectangle(width=max(tw,0.06), height=h, fill_color=PASTEL_GREEN,
                          fill_opacity=0.92, stroke_width=0).move_to([cx-w/2+tw/2, cy, 0])
            b = Rectangle(width=w-tw, height=h, fill_color=CORAL,
                          fill_opacity=0.85, stroke_width=0).move_to([cx-w/2+tw+(w-tw)/2, cy, 0])
            return a, b

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Curve Below Ninety", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.9 · Screening and base rates", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook illustrative 92%
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE")
        head = self.header("Ninety-two percent?")
        se = place(self.chip("catches 90%", PASTEL_GREEN, w=3.2, h=0.85, size=25), -3.6, 1.55)
        sp = place(self.chip("clears 95%", CYAN, w=3.2, h=0.85, size=25), 3.6, 1.55)
        claim = place(self.chip("positive = 92% ?", GOLD, w=4.6, h=1.0, size=29), 0, 0.15)
        self.pulse([claim], run_time=1.2)
        d = dial(0, -1.75, 0.05, "prevalence dial")
        self.fade_in(d)
        self.play_t(d[1].animate.rotate(-1.9, about_point=d[0].get_center()), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(d[1].animate.rotate(1.9, about_point=d[0].get_center()), run_time=1.4, rate_func=ease_in_out_sine)
        self.sway([se, sp], run_time=1.5)
        self.fade_out(sign, head, se, sp, claim, d); self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        sign = self.signpost("PREDICT FIRST")
        head = self.header("One percent, positive result")
        chips = []
        for i, (txt, col) in enumerate([("near 90", CORAL), ("about 50", GOLD), ("far lower", PASTEL_GREEN)]):
            c = self.chip(txt, col, w=3.0, h=0.95, size=27)
            c.move_to([-4.2+4.2*i, 2.2, 0]); self.add(c); chips.append(c)
            self.play_t(c.animate.move_to([-4.2+4.2*i, 0.85, 0]), run_time=0.85, rate_func=ease_out_bounce)
        d = dial(0, -1.55, 0.05, "prevalence 1%")
        self.fade_in(d)
        q = place(self.token("?", GOLD, r=0.4, size=24), 3.9, -1.55)
        self.pulse(chips, run_time=1.5, factor=1.07)
        self.sway([q], run_time=1.8, dy=0.12)
        self.fade_out(sign, head, *chips, d, q); self.end_beat()

        # B03 directions
        self.start_beat(beat["B03"])
        sign = self.signpost("TWO DIRECTIONS")
        head = self.header("Truth first, or result first?")
        eq1 = eq_pieces([(r"P(+\mid D)=0.90", PASTEL_GREEN), (r"P(-\mid D^c)=0.95", CYAN)], y=1.55, size=46)
        for m in eq1: self.fade_in(m, run_time=0.6)
        l1 = place(self.label("starts from truth", color=TEXT_MUTED, size=23), 0, 0.75)
        eq2 = eq_pieces([(r"\mathrm{PPV}=P(D\mid +)", GOLD), (r"\mathrm{NPV}=P(D^c\mid -)", PASTEL_PURPLE)], y=-0.35, size=46)
        for m in eq2: self.fade_in(m, run_time=0.6)
        l2 = place(self.label("starts from your result", color=GOLD, size=23), 0, -1.2)
        self.pulse([eq2[0]], run_time=1.1)
        self.sway([eq1, eq2], run_time=1.5, dy=0.05)
        self.fade_out(sign, head, eq1, eq2, l1, l2); self.end_beat()

        # B04 counts 1%
        self.start_beat(beat["B04"])
        sign = self.signpost("COUNT · 1%")
        head = self.header("Ninety genuine, 495 false")
        ill = place(self.chip("ill 100", PASTEL_GREEN, w=2.8, size=24), -3.8, 2.05)
        healthy = place(self.chip("healthy 9,900", CORAL, w=3.6, size=24), 3.4, 2.05)
        a, b = stack_bar(0, 0.55, 9.6, 90, 495)
        a2 = Rectangle(width=0.06, height=1.05, fill_color=PASTEL_GREEN, fill_opacity=0.92, stroke_width=0).move_to([-4.77, 0.55, 0])
        b2 = Rectangle(width=0.06, height=1.05, fill_color=CORAL, fill_opacity=0.85, stroke_width=0).move_to([4.77, 0.55, 0])
        self.add(a2, b2)
        self.play_t(a2.animate.become(a), b2.animate.become(b), run_time=1.7, rate_func=ease_out_cubic)
        la = place(self.label("TP 90", color=PASTEL_GREEN, size=24), -3.9, -0.35)
        lb = place(self.label("FP 495  x x x", color=CORAL, size=24), 1.6, -0.35)
        eq = eq_pieces([(r"\frac{90}{585}\approx0.154", GOLD)], y=-1.65, size=50)
        self.fade_in(eq)
        self.pulse([eq, a2], run_time=1.2)
        self.sway([ill, healthy], run_time=1.4)
        self.fade_out(sign, head, ill, healthy, a2, b2, la, lb, eq); self.end_beat()

        # B05 NPV mirror
        self.start_beat(beat["B05"])
        sign = self.signpost("NEGATIVES · 1%")
        head = self.header("Reassurance from rarity")
        a, b = stack_bar(0, 0.75, 9.6, 9405, 10)
        a2 = Rectangle(width=0.06, height=1.05, fill_color=PASTEL_GREEN, fill_opacity=0.92, stroke_width=0).move_to([-4.77, 0.75, 0])
        self.add(a2)
        self.play_t(a2.animate.become(a), run_time=1.6, rate_func=ease_out_cubic)
        self.fade_in(b)
        la = place(self.label("TN 9,405", color=PASTEL_GREEN, size=25), -2.2, -0.15)
        lb = place(self.label("FN 10", color=CORAL, size=23), 4.35, -0.15)
        eq = eq_pieces([(r"\frac{9405}{9415}\approx0.9989", CYAN)], y=-1.45, size=48)
        self.fade_in(eq)
        seal = self.seal([4.6, 1.95, 0], r=0.42); self.fade_in(seal)
        note = place(self.label("rare before testing", color=TEXT_MUTED, size=23), -3.4, 1.95)
        self.pulse([eq], run_time=1.1)
        self.sway([la, note], run_time=1.4)
        self.fade_out(sign, head, a2, b, la, lb, eq, seal, note); self.end_beat()

        # B06 dial to 10%
        self.start_beat(beat["B06"])
        sign = self.signpost("DIAL · 10%")
        head = self.header("Same kit, new population")
        d = dial(-5.1, 0.85, 0.05, "1% to 10%")
        self.fade_in(d)
        a, b = stack_bar(1.15, 0.85, 7.4, 90, 495)
        self.fade_in(VGroup(a, b))
        la = place(self.label("TP 90 · FP 495", color=TEXT_MUTED, size=23), 1.15, -0.05)
        self.play_t(d[1].animate.rotate(-1.25, about_point=d[0].get_center()), run_time=1.8, rate_func=ease_in_out_sine)
        a3, b3 = stack_bar(1.15, 0.85, 7.4, 900, 450)
        self.play_t(a.animate.become(a3), b.animate.become(b3), run_time=1.8, rate_func=ease_in_out_sine)
        self.fade_out(la, run_time=0.45)
        la = place(self.label("TP 900 · FP 450", color=TEXT_LIGHT, size=24), 1.15, -0.05)
        eq = eq_pieces([(r"\frac{900}{1350}\approx0.667", GOLD)], y=-1.7, size=50)
        eq.move_to([1.15, -1.7, 0]); self.fade_in(eq)
        self.pulse([eq, a], run_time=1.2)
        self.fade_out(sign, head, d, a, b, la, eq); self.end_beat()

        # B07 curve sweep
        self.start_beat(beat["B07"])
        sign = self.signpost("THE CURVE")
        head = self.header("Below ninety, climbing")
        x0, x1, y0, y1 = -4.9, 4.9, -1.85, 2.25
        def pt(pi, val): return [x0+(x1-x0)*pi/0.20, y0+(y1-y0)*val, 0]
        axis_x = Line([x0, y0, 0], [x1, y0, 0], color=TEXT_MUTED, stroke_width=3)
        axis_y = Line([x0, y0, 0], [x0, y1, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(VGroup(axis_x, axis_y))
        se_y = pt(0, 0.90)[1]
        dashed = VGroup(*[Line([x0+0.55*i, se_y, 0], [x0+0.55*i+0.32, se_y, 0],
                               color=CORAL, stroke_width=4) for i in range(18)])
        self.fade_in(dashed)
        selab = place(self.label("sensitivity 0.90", color=CORAL, size=22), 3.15, se_y+0.32)
        pts = [pt(p/1000, 0.9*(p/1000)/(0.9*(p/1000)+0.05*(1-p/1000))) for p in range(1, 201, 4)]
        curve = VMobject(color=CYAN, stroke_width=7); curve.set_points_smoothly(pts)
        self.play_t(Create(curve), run_time=2.2, rate_func=ease_in_out_sine)
        xlab = place(self.label("prevalence", color=TEXT_MUTED, size=22), 3.9, y0-0.38)
        marks = []
        for pi, val, txt in [(0.001, 0.0177, "0.1% · 1.8%"), (0.01, 0.1538, "1% · 15%"),
                             (0.10, 0.6667, "10% · 67%"), (0.20, 0.8182, "20% · 82%")]:
            dot = Dot(radius=0.13, color=GOLD).move_to(pt(pi, val))
            off = {0.001:(1.05,0.18),0.01:(0.95,0.55),0.10:(0.55,0.45),0.20:(-0.85,0.42)}[pi]
            lab = self.label(txt, color=GOLD, size=21).move_to([pt(pi, val)[0]+off[0],
                                                                pt(pi, val)[1]+off[1], 0])
            self.fade_in(VGroup(dot, lab), run_time=0.55); marks += [dot, lab]
            self.pulse([dot], run_time=0.7, factor=1.3)
        self.sway(marks[::2], run_time=1.3, dy=0.05)
        self.fade_out(sign, head, axis_x, axis_y, dashed, selab, curve, xlab, *marks); self.end_beat()

        # B08 why + Bayes
        self.start_beat(beat["B08"])
        sign = self.signpost("WHY SO LOW?")
        head = self.header("Five percent of a crowd")
        crowd = place(self.chip("healthy 9,900", CORAL, w=3.8, h=0.9, size=25), -3.5, 1.7)
        tiny = place(self.chip("ill 100", PASTEL_GREEN, w=2.6, h=0.9, size=25), 3.9, 1.7)
        leak = place(self.chip("5% leak = 495", CORAL, w=3.8, size=24), -3.5, 0.55)
        gain = place(self.chip("90% catch = 90", PASTEL_GREEN, w=3.8, size=24), 3.5, 0.55)
        self.pulse([leak], run_time=1.1)
        eq = eq_pieces([(r"\mathrm{PPV}=", TEXT_LIGHT),
                        (r"\frac{\mathrm{Se}\,\pi}{\mathrm{Se}\,\pi+(1-\mathrm{Sp})(1-\pi)}", CYAN)], y=-1.25, size=46)
        for m in eq: self.fade_in(m, run_time=0.65)
        odds = place(self.chip("odds x 18", GOLD, w=2.7, size=24), 0, -2.45)
        self.pulse([eq[1], odds], run_time=1.2)
        self.sway([crowd, tiny], run_time=1.3)
        self.fade_out(sign, head, crowd, tiny, leak, gain, eq, odds); self.end_beat()

        # B09 NPV erodes + report
        self.start_beat(beat["B09"])
        sign = self.signpost("NPV MIRROR")
        head = self.header("Reassurance erodes")
        g1 = place(self.chip("NPV 0.9989", PASTEL_GREEN, w=3.6, h=0.9, size=26), -3.4, 1.45)
        arrow = place(self.label("prevalence up  ->", color=GOLD, size=24), 0, 1.45)
        g2 = place(self.chip("NPV 0.9884", GOLD, w=3.6, h=0.9, size=26), 3.4, 1.45)
        self.pulse([g2], run_time=1.1)
        toks = []
        for i, (txt, col) in enumerate([("prevalence", CYAN), ("population", PASTEL_PURPLE),
                                        ("PPV + NPV", GOLD), ("counts", PASTEL_GREEN)]):
            c = self.chip(txt, col, w=2.85, size=22)
            place(c, -4.65+3.1*i, 0.15); toks.append(c)
        note = place(self.label("report all four, every time", color=TEXT_MUTED, size=24), 0, -1.15)
        self.sway(toks, run_time=1.4, dy=0.05)
        self.pulse([note], run_time=1.0, factor=1.06)
        self.fade_out(sign, head, g1, arrow, g2, *toks, note); self.end_beat()

        # B10 fare-gate transfer
        self.start_beat(beat["B10"])
        sign = self.signpost("SYNTHETIC TRANSFER")
        head = self.header("A flag is not proof")
        gate = place(self.chip("fare gate ?", CYAN, w=3.4, h=0.95, size=26), -3.9, 1.6)
        syn = place(self.label("invented · not an MTR figure", color=GOLD, size=22), 2.6, 1.6)
        a, b = stack_bar(0, 0.45, 9.2, 92, 398)
        a2 = Rectangle(width=0.06, height=1.05, fill_color=PASTEL_GREEN, fill_opacity=0.92, stroke_width=0).move_to([-4.57, 0.45, 0])
        b2 = Rectangle(width=0.06, height=1.05, fill_color=CORAL, fill_opacity=0.85, stroke_width=0).move_to([4.57, 0.45, 0])
        self.add(a2, b2)
        self.play_t(a2.animate.become(a), b2.animate.become(b), run_time=1.6, rate_func=ease_out_cubic)
        la = place(self.label("genuine 92", color=PASTEL_GREEN, size=23), -3.6, -0.4)
        lb = place(self.label("false 398", color=CORAL, size=23), 1.8, -0.4)
        eq = eq_pieces([(r"\frac{92}{490}\approx0.188", GOLD)], y=-1.65, size=48)
        self.fade_in(eq)
        self.pulse([eq, gate], run_time=1.15)
        self.sway([syn], run_time=1.3)
        self.fade_out(sign, head, gate, syn, a2, b2, la, lb, eq); self.end_beat()

        # B11 workflow generic simulated
        self.start_beat(beat["B11"])
        sign = self.signpost("WORKFLOW · SIMULATED")
        head = self.header("Counts before ratios")
        win1 = self.window("generic chat", -3.45, 0.35, w=6.1, h=3.9, color=CYAN)
        self.fade_in(win1)
        lines1 = self.type_lines(
            ["synthetic scenarios file", "prevalence + population size",
             "counts first, PPV second", "direction named explicitly"],
            x=-6.15, y=1.35, size=19, run_time=0.62, dy=0.62)
        win2 = self.window("generic console", 3.55, 0.35, w=6.0, h=3.9, color=PASTEL_GREEN)
        self.fade_in(win2)
        lines2 = self.type_lines(v["workflow"]["output_lines"], x=0.95, y=1.5,
                                 size=18, run_time=0.5, dy=0.5)
        chips = [place(self.chip("R: NA", PASTEL_BLUE, w=2.2, size=20), -4.2, -2.25),
                 place(self.chip("Python: NaN", PASTEL_PURPLE, w=3.0, size=20), -0.9, -2.25),
                 place(self.chip("// floors!", CORAL, w=2.6, size=20), 2.6, -2.25),
                 place(self.chip("checks True", PASTEL_GREEN, w=2.7, size=20), 5.15, -2.25)]
        self.pulse([chips[3]], run_time=1.0)
        self.fade_out(sign, head, win1, win2, *lines1, *lines2, *chips); self.end_beat()

        # B12 audit 92%
        self.start_beat(beat["B12"])
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Reject the average")
        claim = place(self.chip("positive = 92%", CORAL, w=4.4, h=0.95, size=28), 0, 1.95)
        ln = cross_out(claim)
        ill = place(self.label("illustrative invented claim", color=TEXT_MUTED, size=21), 0, 1.2)
        eq = eq_pieces([(r"\frac{0.90+0.95}{2}=0.925", GOLD)], y=0.25, size=46)
        self.fade_in(eq)
        acc = place(self.chip("accuracy 0.9495", CYAN, w=3.9, size=24), -3.2, -1.05)
        ppv = place(self.chip("PPV 0.154 at 1%", PASTEL_GREEN, w=3.9, size=24), 3.2, -1.05)
        letters = []
        for i, (ch, col) in enumerate(zip("CROSS", [CYAN, PASTEL_BLUE, PASTEL_PURPLE, GOLD, PASTEL_GREEN])):
            t = self.token(ch, col, r=0.42, size=23).move_to([-3.6+1.8*i, -2.15, 0])
            self.add(t); letters.append(t)
            self.play_t(t.animate.shift(UP*0.35), run_time=0.45, rate_func=ease_out_bounce)
            self.play_t(t.animate.shift(DOWN*0.35), run_time=0.4, rate_func=ease_in_out_sine)
        self.pulse([ppv], run_time=1.0)
        self.fade_out(sign, head, claim, ln, ill, eq, acc, ppv, *letters); self.end_beat()

        # B13 harder unanswered threshold EXTENSION
        self.start_beat(beat["B13"])
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Move the cut-off")
        healthy = Ellipse(width=4.6, height=2.2, fill_color=CYAN, fill_opacity=0.28,
                          stroke_color=CYAN, stroke_width=4).move_to([-2.2, 0.55, 0])
        ill = Ellipse(width=4.6, height=2.2, fill_color=CORAL, fill_opacity=0.28,
                      stroke_color=CORAL, stroke_width=4).move_to([2.2, 0.55, 0])
        self.play_t(GrowFromCenter(healthy), GrowFromCenter(ill), run_time=1.1, rate_func=ease_out_cubic)
        lh = place(self.label("healthy", color=CYAN, size=23), -3.6, 0.55)
        li = place(self.label("ill", color=CORAL, size=23), 3.7, 0.55)
        cut = Line([0.9, -0.9, 0], [0.9, 2.0, 0], color=GOLD, stroke_width=6)
        self.fade_in(cut)
        self.play_t(cut.animate.shift(LEFT*1.7), run_time=1.6, rate_func=ease_in_out_sine)
        clab = place(self.label("cut-off", color=GOLD, size=23), -0.8, 2.3)
        toks = [place(self.chip("Se up", PASTEL_GREEN, w=2.4, size=23), -3.4, -1.55),
                place(self.chip("Sp down", CORAL, w=2.6, size=23), 0, -1.55),
                place(self.token("?", GOLD, r=0.42, size=24), 3.4, -1.55)]
        self.pulse([toks[2]], run_time=1.15)
        self.sway([healthy, ill], run_time=1.4, dy=0.05)
        self.fade_out(sign, head, healthy, ill, lh, li, cut, clab, *toks); self.end_beat()

        # B14 takeaway
        self.start_beat(beat["B14"])
        sign = self.signpost("TAKEAWAY")
        head = self.header("Read your place on the curve")
        x0, x1, y0, y1 = -4.6, 4.6, -0.55, 2.15
        def pt(pi, val): return [x0+(x1-x0)*pi/0.20, y0+(y1-y0)*val, 0]
        pts = [pt(p/1000, 0.9*(p/1000)/(0.9*(p/1000)+0.05*(1-p/1000))) for p in range(1, 201, 4)]
        curve = VMobject(color=CYAN, stroke_width=7); curve.set_points_smoothly(pts)
        self.play_t(Create(curve), run_time=1.7, rate_func=ease_in_out_sine)
        dot = Dot(radius=0.15, color=GOLD).move_to(pt(0.01, 0.1538))
        self.fade_in(dot)
        self.play_t(dot.animate.move_to(pt(0.10, 0.6667)), run_time=1.5, rate_func=ease_in_out_sine)
        lines = [place(self.label("State prevalence. Count positives.", color=TEXT_LIGHT, size=27), 0, -1.35),
                 place(self.label("Sensitivity is not PPV.", color=GOLD, size=27), 0, -2.05)]
        rule = Line([-3.4, -2.55, 0], [-3.4, -2.55, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.55, 0], [3.4, -2.55, 0],
                    color=GOLD, stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
        self.pulse([dot], run_time=1.0, factor=1.3)
        self.fade_out(sign, head, curve, dot, *lines, rule); self.end_beat()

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
