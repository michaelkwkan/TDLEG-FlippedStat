import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_in_quad,
    ease_out_bounce, ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - correlation is only a caption; the scatterplot
# (shape, groups, unusual points) is the analysis. Deck examples only.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"
BASE = -2.0

class T4_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.11, 'B02': 1.4, 'B03': 1.51, 'B04': 1.41, 'B05': 1.36, 'B06': 1.77, 'B07': 1.27, 'B08': 1.51, 'B09': 1.70, 'B10': 1.55, 'B11': 1.49, 'B12': 1.45}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(),
                                np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return mob

    def fade_out(self, *mobs, run_time=0.8):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def fade_in(self, mob, opacity=1.0, run_time=0.8):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
        return mob

    def sway(self, mobs, run_time=2.4, dy=0.07):
        mobs = [m for m in mobs if m is not None]
        if not mobs:
            return
        self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)

    def pulse(self, mobs, run_time=1.4, factor=1.15):
        mobs = [m for m in mobs if m is not None]
        if not mobs:
            return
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
        self.slide_in(h, [1.55, y, 0], run_time=1.1)
        return h

    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0],
                      run_time=1.0)
        return s

    def token(self, text, color, r=0.40, size=26):
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1,
                             stroke_width=0),
                      self.label(text, color=INK_DARK, size=size))

    def window(self, title, cx, cy, w=3.7, h=3.3, color=CYAN):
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
        t = self.mono(title, color=TEXT_MUTED, size=20)
        t.move_to([cx + 0.35, cy + h / 2 - 0.28, 0])
        return VGroup(win, bar, dots, t)

    def type_lines(self, lines, x, y, color=TEXT_LIGHT, size=24,
                   run_time=1.0, dy=0.52):
        """Stream mono lines one by one with a travelling cursor block."""
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size)
            t.move_to([x + t.width / 2, y - dy * i, 0])
            t.set_opacity(0); self.add(t); texts.append(t)
        cursor = Rectangle(width=0.15, height=0.4, fill_color=GOLD,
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

    def stamp(self, text, color, pos, angle=-0.14):
        t = self.label(text, color=color, size=40)
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5,
                               height=0.95, fill_opacity=0,
                               stroke_color=color, stroke_width=4)
        g = VGroup(box, t); g.move_to([pos[0], pos[1], 0]); g.rotate(angle)
        g.scale(2.2); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(1 / 2.2).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

    def seal(self, pos, r=0.5):
        ring = Circle(radius=r, fill_color=SLATE, fill_opacity=1,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * r, 0, 0], [-0.15 * r, -0.45 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * r, -0.45 * r, 0], [0.6 * r, 0.5 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        g = VGroup(ring, tick); g.move_to(pos)
        return g

    def axis(self, xfun, ticks, base=BASE, lo=None, hi=None, fmt="{:g}"):
        lo = ticks[0] if lo is None else lo
        hi = ticks[-1] if hi is None else hi
        g = VGroup(Line([xfun(lo) - 0.3, base, 0], [xfun(hi) + 0.3, base, 0],
                        color=TEXT_MUTED, stroke_width=3))
        for t in ticks:
            lab = self.label(fmt.format(t), color=TEXT_MUTED, size=22)
            lab.move_to([xfun(t), base - 0.34, 0])
            g.add(lab)
        return g

    def marker(self, x, color, base=BASE, top=0.9):
        line = Line([x, base, 0], [x, top, 0], color=color, stroke_width=5)
        tri = Triangle(fill_color=color, fill_opacity=1,
                       stroke_width=0).scale(0.16)
        tri.rotate(PI).move_to([x, base - 0.02, 0])
        return VGroup(line, tri)

    def grow_bar(self, x0, x1, y, color, height=0.55, run_time=2.0):
        bar = Rectangle(width=0.08, height=height, fill_color=color,
                        fill_opacity=0.78, stroke_width=0)
        bar.move_to([x0, y, 0]); self.add(bar)
        target = Rectangle(width=abs(x1 - x0), height=height,
                           fill_color=color, fill_opacity=0.78,
                           stroke_width=0)
        target.move_to([(x0 + x1) / 2, y, 0])
        self.play_t(bar.animate.become(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return bar

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        def mapper(cx, cy, w, h, xr, yr):
            return lambda x, y: [cx - w/2 + w*(x-xr[0])/(xr[1]-xr[0]),
                                 cy - h/2 + h*(y-yr[0])/(yr[1]-yr[0]), 0]
        def axes(cx, cy, w, h, xr, yr, xlab, ylab, color=TEXT_MUTED):
            g = VGroup(
                Line([cx-w/2, cy-h/2, 0], [cx+w/2, cy-h/2, 0], color=color, stroke_width=3),
                Line([cx-w/2, cy-h/2, 0], [cx-w/2, cy+h/2, 0], color=color, stroke_width=3))
            xl = self.label(xlab, color=TEXT_MUTED, size=20); xl.move_to([cx, cy-h/2-0.32, 0])
            yl = self.label(ylab, color=TEXT_MUTED, size=20); yl.rotate(PI/2); yl.move_to([cx-w/2-0.38, cy, 0])
            return VGroup(g, xl, yl)
        def dots(points, mp, color, r=0.085, shape="dot"):
            out = []
            for x, y in points:
                if shape == "square":
                    d = Square(side_length=2*r, fill_color=color, fill_opacity=1, stroke_width=0)
                elif shape == "tri":
                    d = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(r*1.5)
                else:
                    d = Dot(radius=r, color=color)
                d.move_to(mp(x, y)); out.append(d)
            return out
        def rain(ds, run_time=3.2):
            starts = []
            for i, d in enumerate(ds):
                starts.append(d.get_center().copy())
                d.move_to([d.get_center()[0], 3.1, 0]); d.set_opacity(0); self.add(d)
            self.play_t(LaggedStart(*[d.animate.set_opacity(1).move_to(s)
                        for d, s in zip(ds, starts)], lag_ratio=0.03),
                        run_time=run_time, rate_func=ease_out_cubic)
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0]-0.1, y, 0], [a[0]-0.1, y, 0], color=color, stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(Line([a[0]-0.1, y, 0], [b[0]+0.1, y, 0],
                        color=color, stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
            return ln

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Caption Is Not the Analysis", color=TEXT_LIGHT, size=46); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.2 · Two numerical variables", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9); self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook trio
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · n = 12 each"); head = self.header("Same r. Different worlds.")
        stage = []
        specs = [("linear", PASTEL_BLUE, -4.35, "r = 0.85"), ("curved", PASTEL_GREEN, 0.0, "r = 0.85"),
                 ("outlier", GOLD, 4.35, "r = 0.82")]
        for key, col, cx, rtxt in specs:
            ax = axes(cx, 0.45, 3.5, 3.4, (0, 15), (0, 17), "x", "y")
            self.fade_in(ax, run_time=0.7); stage.append(ax)
            mp = mapper(cx, 0.45, 3.5, 3.4, (0, 15), (0, 17))
            ds = dots(v["trio"][key]["points"], mp, col)
            if key == "outlier": ds += dots(v["trio"]["far"], mp, CORAL, r=0.13)
            rain(ds, run_time=2.6); stage += ds
            lab = self.label(key, color=col, size=24); lab.move_to([cx, 2.55, 0])
            tok = self.token(rtxt, col, r=0.62, size=17); tok.move_to([cx, -2.45, 0])
            self.fade_in(lab, run_time=0.6); self.slide_in(tok, [cx, -2.45, 0], run_time=0.8)
            stage += [lab, tok]
        q = self.label("one sentence for all three?", color=CORAL, size=24); q.move_to([0, -3.3, 0])
        self.fade_in(q, run_time=0.8); self.pulse(stage[-1:], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(*stage, q), head, sign; self.end_beat()

        # B02 predict parabola
        self.start_beat(beat["B02"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("PREDICT FIRST"); head = self.header("An exact arch. Guess r.")
        ax = axes(-2.6, 0.1, 6.6, 4.6, (-0.5, 10.5), (-2, 28), "x", "y = 25 - (x-5)²")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-2.6, 0.1, 6.6, 4.6, (-0.5, 10.5), (-2, 28))
        curve_pts = [mp(x, 25-(x-5)**2) for x in [i*0.25 for i in range(41)]]
        curve = VMobject(color=PASTEL_BLUE, stroke_width=5); curve.set_points_smoothly(curve_pts)
        self.play_t(Create(curve), run_time=2.6, rate_func=ease_in_out_sine)
        ds = dots(v["parabola"]["points"], mp, CORAL); rain(ds, run_time=2.8)
        toks = []
        for txt, col, y in [("+1", PASTEL_GREEN, 1.7), ("0", GOLD, 0.35), ("-1", CORAL, -1.0)]:
            tok = self.token(txt, col, r=0.55, size=26); tok.move_to([4.3, 3.0, 0])
            tok.target_pos = [4.3, y, 0]; self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks], lag_ratio=0.25),
                    run_time=2.6, rate_func=ease_out_bounce)
        pause = self.label("pause · commit to a guess", color=GOLD, size=25)
        self.slide_in(pause, [4.3, -2.2, 0], run_time=0.9); self.sway(toks, run_time=2.4)
        self.stage, self.head, self.sign = VGroup(ax, curve, pause, *ds, *toks), head, sign; self.end_beat()

        # B03 study scatter
        self.start_beat(beat["B03"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC · n = 45"); head = self.header("Hours against marks: a wide cloud")
        ax = axes(-1.9, 0.15, 7.6, 4.7, (0, 10), (38, 90), "study hours / week (self-reported)", "test score")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-1.9, 0.15, 7.6, 4.7, (0, 10), (38, 90))
        ds = dots(v["study"]["points"], mp, PASTEL_BLUE); rain(ds, run_time=4.2)
        mx, my, _ = mp(v["study"]["mean_hours"], v["study"]["mean_score"])
        vline = Line([mx, -2.2, 0], [mx, -2.2, 0], color=CYAN, stroke_width=4)
        hline = Line([-5.7, my, 0], [-5.7, my, 0], color=CYAN, stroke_width=4)
        self.add(vline, hline)
        self.play_t(vline.animate.become(Line([mx, -2.2, 0], [mx, 2.5, 0], color=CYAN, stroke_width=4)),
                    hline.animate.become(Line([-5.7, my, 0], [1.9, my, 0], color=CYAN, stroke_width=4)),
                    run_time=1.8, rate_func=ease_out_cubic)
        mlab = self.label("means 4.82 h · 63.38", color=CYAN, size=22); mlab.move_to([-1.9, 2.75, 0])
        self.fade_in(mlab, run_time=0.7)
        same = self.label("same sign: 25", color=PASTEL_GREEN, size=27); same.move_to([4.55, 3.0, 0])
        opp = self.label("opposite: 20", color=CORAL, size=27); opp.move_to([4.55, 3.0, 0])
        self.add(same, opp)
        self.play_t(same.animate.move_to([4.55, 1.55, 0]), opp.animate.move_to([4.55, -0.15, 0]),
                    run_time=2.2, rate_func=ease_out_bounce)
        rtok = self.label("r = 0.49", color=GOLD, size=36); self.slide_in(rtok, [4.6, -1.9, 0], run_time=0.9)
        self.pulse([rtok], run_time=1.5); self.sway(ds[:12], run_time=2.2, dy=0.05)
        self.study_ds, self.study_mp = ds, mp
        self.stage, self.head, self.sign = VGroup(ax, vline, hline, mlab, same, opp, rtok, *ds), head, sign
        self.end_beat()

        # B04 vocab + subgroups (reuse cloud: fade extras, recolour by group)
        self.start_beat(beat["B04"])
        extras = [m for m in self.stage if m not in self.study_ds]
        self.fade_out(VGroup(*extras), self.head, self.sign, run_time=0.9)
        sign = self.signpost("DESCRIBE FIRST"); head = self.header("Describe, then colour by group")
        ax = axes(-1.9, 0.15, 7.6, 4.7, (0, 10), (38, 90), "study hours / week", "test score")
        self.fade_in(ax, run_time=0.7)
        words = []
        for txt, col, x in [("positive →", PASTEL_BLUE, -4.9), ("roughly straight", PASTEL_GREEN, -2.3),
                            ("weak–moderate", GOLD, 0.3)]:
            w = self.label(txt, color=col, size=20); w.move_to([x, 2.62, 0]); w.set_opacity(0); self.add(w); words.append(w)
            self.play_t(w.animate.set_opacity(1).shift(UP*0.12), run_time=0.9, rate_func=smooth)
        # recolour: replace dots groupwise with shapes
        group_ds = []
        for g, col, shape in [("A", PASTEL_BLUE, "dot"), ("B", GOLD, "square"), ("C", PASTEL_GREEN, "tri")]:
            group_ds += dots(v["study"]["groups"][g], self.study_mp, col, shape=shape)
        for d in group_ds: d.set_opacity(0); self.add(d)
        self.play_t(*[d.animate.set_opacity(0) for d in self.study_ds],
                    *[d.animate.set_opacity(1) for d in group_ds], run_time=2.0, rate_func=smooth)
        self.remove(*self.study_ds)
        toks = []
        for txt, col, y in [("A  r=-0.06", PASTEL_BLUE, 1.8), ("B  r=0.70", GOLD, 0.55),
                            ("C  r=0.63", PASTEL_GREEN, -0.7), ("pooled 0.49", TEXT_MUTED, -1.95)]:
            t = self.label(txt, color=col, size=27); self.slide_in(t, [4.55, y, 0], run_time=0.85); toks.append(t)
        self.pulse(toks[:3], run_time=1.5); self.sway(group_ds[:15], run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(ax, *words, *group_ds, *toks), head, sign; self.end_beat()

        # B05 formalise hand example
        self.start_beat(beat["B05"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("FORMALISE"); head = self.header("Centre, multiply, add")
        ax = axes(-3.4, 0.2, 5.2, 4.4, (0, 6), (0, 7), "x", "y")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-3.4, 0.2, 5.2, 4.4, (0, 6), (0, 7))
        cx, cy, _ = mp(3, 4)
        cl = VGroup(Line([cx, -2.0, 0], [cx, 2.4, 0], color=CYAN, stroke_width=3),
                    Line([-6.0, cy, 0], [-0.8, cy, 0], color=CYAN, stroke_width=3))
        self.fade_in(cl, run_time=0.9)
        ds = dots(v["hand"]["points"], mp, GOLD, r=0.12); rain(ds, run_time=2.6)
        prods = []
        for (x, y), p in zip(v["hand"]["points"], v["hand"]["products"]):
            t = self.token(f"{p:g}", PASTEL_GREEN if p else TEXT_MUTED, r=0.34, size=22)
            px, py, _ = mp(x, y); t.move_to([px+0.42, py+0.42, 0]); t.set_opacity(0); self.add(t); prods.append(t)
            self.play_t(t.animate.set_opacity(1), run_time=0.65, rate_func=smooth)
        formula = self.label("r = 9 / √(10 × 10) = 0.90", color=TEXT_LIGHT, size=34)
        self.slide_in(formula, [3.3, 1.55, 0], run_time=1.0)
        units = self.label("hours → minutes: r unchanged", color=CYAN, size=25)
        self.slide_in(units, [3.3, 0.35, 0], run_time=0.9)
        note = self.label("units cancel", color=GOLD, size=25)
        self.slide_in(note, [3.3, -0.75, 0], run_time=0.9)
        self.pulse([formula], run_time=1.5); self.sway(prods, run_time=2.2, dy=0.06)
        self.stage, self.head, self.sign = VGroup(ax, cl, formula, units, note, *ds, *prods), head, sign; self.end_beat()

        # B06 workflow simulated generic
        self.start_beat(beat["B06"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SIMULATED · GENERIC"); head = self.header("Ask for code, not just a number")
        win = self.window("generic chat · simulated", -3.55, 0.15, w=6.3, h=4.5, color=PASTEL_PURPLE)
        self.fade_in(win, run_time=0.8)
        lines = self.type_lines(["file + units + groups named",
                                 "describe shape before r",
                                 "Pearson pooled + by group",
                                 "no causal verbs"],
                                x=-6.35, y=1.55, size=23, run_time=1.0, dy=0.72)
        con = self.window("script console · simulated", 3.55, 0.15, w=6.3, h=4.5, color=CYAN)
        self.fade_in(con, run_time=0.8)
        out = self.type_lines(["rows 45 missing 0 0",
                               "groups A 15 B 15 C 15",
                               "Pearson r pooled 0.4878",
                               "Spearman rho pooled 0.4005"],
                              x=0.75, y=1.55, size=23, run_time=1.0, dy=0.72)
        seal = self.seal([5.9, -2.35, 0], r=0.42); self.fade_in(seal, run_time=0.8)
        warn = self.label("name the default, or it decides", color=GOLD, size=25)
        self.slide_in(warn, [-1.2, -2.75, 0], run_time=0.9); self.pulse([seal], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(win, con, seal, warn, *lines, *out), head, sign; self.end_beat()

        # B07 parabola cancellation
        self.start_beat(beat["B07"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("REVEAL"); head = self.header("Mirror pairs cancel: r = 0")
        ax = axes(-1.9, 0.1, 7.6, 4.6, (-0.5, 10.5), (-2, 28), "x", "y")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-1.9, 0.1, 7.6, 4.6, (-0.5, 10.5), (-2, 28))
        curve = VMobject(color=PASTEL_BLUE, stroke_width=5)
        curve.set_points_smoothly([mp(x, 25-(x-5)**2) for x in [i*0.25 for i in range(41)]])
        self.play_t(Create(curve), run_time=2.2, rate_func=ease_in_out_sine)
        ds = dots(v["parabola"]["points"], mp, CORAL); rain(ds, run_time=2.6)
        axis_x, _y, _ = mp(5, 0)
        sym = Line([axis_x, -2.2, 0], [axis_x, 2.4, 0], color=CYAN, stroke_width=3)
        self.fade_in(sym, run_time=0.8)
        plus = self.token("+", PASTEL_GREEN, r=0.42, size=28); plus.move_to(mp(2, 16))
        minus = self.token("-", CORAL, r=0.42, size=28); minus.move_to(mp(8, 16))
        self.add(plus, minus)
        self.play_t(plus.animate.move_to([4.35, 1.5, 0]), minus.animate.move_to([5.45, 1.5, 0]),
                    run_time=2.0, rate_func=ease_in_out_sine)
        zero = self.label("r = 0.00", color=GOLD, size=38); self.slide_in(zero, [4.9, 0.25, 0], run_time=0.9)
        exact = self.label("yet x fixes y exactly", color=CORAL, size=23)
        self.slide_in(exact, [4.7, -0.95, 0], run_time=0.9)
        self.pulse([zero], run_time=1.5); self.sway(ds[::4], run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(ax, curve, sym, plus, minus, zero, exact, *ds), head, sign; self.end_beat()

        # B08 trio + monotone
        self.start_beat(beat["B08"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC"); head = self.header("One point can manufacture r")
        ax = axes(-3.3, 0.2, 5.6, 4.4, (0, 15), (0, 17), "x", "y")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-3.3, 0.2, 5.6, 4.4, (0, 15), (0, 17))
        ds = dots(v["trio"]["outlier"]["points"], mp, GOLD); rain(ds, run_time=2.4)
        far = dots(v["trio"]["far"], mp, CORAL, r=0.15)[0]
        far.move_to([3.5, 3.0, 0]); self.add(far)
        self.play_t(far.animate.move_to(mp(14, 16)), run_time=1.8, rate_func=ease_out_bounce)
        r1 = self.label("r = 0.82", color=GOLD, size=32); self.slide_in(r1, [3.6, 1.9, 0], run_time=0.9)
        self.play_t(far.animate.move_to([6.6, 3.2, 0]).set_opacity(0), run_time=1.8, rate_func=ease_in_out_sine)
        r2 = self.label("without it: -0.09", color=CORAL, size=30); self.slide_in(r2, [3.6, 0.85, 0], run_time=0.9)
        mono_lab = self.label("y = x² : r = 0.97, ρ = 1.00", color=PASTEL_GREEN, size=26)
        self.slide_in(mono_lab, [3.6, -0.35, 0], run_time=0.9)
        tight = self.label("tight + rising ≠ straight", color=CYAN, size=25)
        self.slide_in(tight, [3.6, -1.45, 0], run_time=0.9)
        self.pulse([r2], run_time=1.5); self.sway(ds, run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(ax, far, r1, r2, mono_lab, tight, *ds), head, sign; self.end_beat()

        # B09 AI audit CROSS
        self.start_beat(beat["B09"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ILLUSTRATIVE SUMMARY"); head = self.header("Right number, wrong sentences")
        card = RoundedRectangle(corner_radius=0.25, width=7.6, height=3.5, fill_color=SURFACE,
                                fill_opacity=0.65, stroke_color=PASTEL_PURPLE, stroke_width=3)
        card.move_to([-2.55, 0.45, 0]); self.fade_in(card, run_time=0.8)
        claim1 = self.label("“r = 0.49, so 49% explained”", color=TEXT_LIGHT, size=27); claim1.move_to([-2.55, 1.35, 0])
        claim2 = self.label("“extra hours cause marks”", color=TEXT_LIGHT, size=27); claim2.move_to([-2.55, 0.45, 0])
        claim3a = self.label("“strong", color=TEXT_LIGHT, size=27)
        claim3b = self.label(" and linear”", color=TEXT_LIGHT, size=27)
        _gap3 = 0.20  # Text trims the leading space in claim3b
        _w3 = claim3a.width + _gap3 + claim3b.width
        claim3a.move_to([-2.55 - _w3/2 + claim3a.width/2, -0.45, 0])
        claim3b.move_to([-2.55 + _w3/2 - claim3b.width/2, -0.45, 0])
        claim3 = VGroup(claim3a, claim3b)
        for c in (claim1, claim2, claim3a, claim3b): self.fade_in(c, run_time=0.7)
        rail = []
        for i, ch in enumerate("CROSS"):
            tok = self.token(ch, PASTEL_BLUE, r=0.36, size=22); tok.move_to([4.35, 2.15-0.92*i, 0])
            tok.set_opacity(0.35); self.add(tok); rail.append(tok)
            self.play_t(tok.animate.set_opacity(1), run_time=0.65, rate_func=smooth)
        ln1 = cross_out(claim1); ln2 = cross_out(claim2); ln3 = cross_out(claim3a)
        fix = self.label("r² = 0.24 · variance share, not a cause", color=PASTEL_GREEN, size=25)
        self.slide_in(fix, [-1.6, -2.35, 0], run_time=0.9)
        scope = self.label("observational · self-reported · groups mixed", color=GOLD, size=23)
        self.slide_in(scope, [-1.6, -3.15, 0], run_time=0.9)
        self.pulse(rail, run_time=1.4)
        self.stage, self.head, self.sign = VGroup(card, claim1, claim2, claim3, ln1, ln2, ln3, fix, scope, *rail), head, sign
        self.end_beat()

        # B10 steepness trap
        self.start_beat(beat["B10"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("TRAP"); head = self.header("Steepness is not strength")
        ax = axes(-3.2, 0.1, 5.4, 4.5, (0, 7), (0, 7), "x", "y")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-3.2, 0.1, 5.4, 4.5, (0, 7), (0, 7))
        ds = dots(v["rescale"]["points"], mp, PASTEL_BLUE, r=0.11); rain(ds, run_time=2.4)
        rtok = self.label("r = 0.97", color=GOLD, size=34); self.slide_in(rtok, [3.7, 1.9, 0], run_time=0.9)
        starts = [d.get_center().copy() for d in ds]
        # y in tens divides values and slope by 10: cloud flattens toward
        # the x-axis, staying inside the axes (schematic flattening).
        self.play_t(*[d.animate.move_to([s[0], -2.15+(s[1]+2.15)*0.45, 0]) for d, s in zip(ds, starts)],
                    run_time=2.4, rate_func=ease_in_out_sine)
        ylab2 = self.label("y in tens: slope ÷ 10", color=CORAL, size=26)
        self.slide_in(ylab2, [3.7, 0.8, 0], run_time=0.9)
        still = self.label("tightness unchanged", color=PASTEL_GREEN, size=26)
        self.slide_in(still, [3.7, -0.25, 0], run_time=0.9)
        self.pulse([rtok], run_time=1.5)
        self.play_t(*[d.animate.move_to(s) for d, s in zip(ds, starts)], run_time=2.0, rate_func=ease_in_out_sine)
        self.stage, self.head, self.sign = VGroup(ax, rtok, ylab2, still, *ds), head, sign; self.end_beat()

        # B11 unanswered horseshoe
        self.start_beat(beat["B11"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("UNANSWERED"); head = self.header("Health against water intake")
        ax = axes(-2.6, 0.1, 6.6, 4.6, (-0.5, 10.5), (-2, 28), "water intake", "health")
        self.fade_in(ax, run_time=0.8)
        mp = mapper(-2.6, 0.1, 6.6, 4.6, (-0.5, 10.5), (-2, 28))
        curve = VMobject(color=PASTEL_GREEN, stroke_width=6)
        curve.set_points_smoothly([mp(x, 25-(x-5)**2) for x in [i*0.25 for i in range(41)]])
        self.play_t(Create(curve), run_time=2.6, rate_func=ease_in_out_sine)
        ds = dots(v["parabola"]["points"], mp, GOLD); rain(ds, run_time=2.6)
        claim = self.label("tool: “r ≈ 0, no relationship”", color=CORAL, size=22)
        self.slide_in(claim, [3.95, 1.45, 0], run_time=0.9)
        q = self.label("what do you write instead?", color=GOLD, size=27)
        self.slide_in(q, [3.95, 0.25, 0], run_time=0.9)
        self.pulse([q], run_time=1.5); self.sway(ds[::3], run_time=2.4, dy=0.06)
        self.stage, self.head, self.sign = VGroup(ax, curve, claim, q, *ds), head, sign; self.end_beat()

        # B12 takeaway
        self.start_beat(beat["B12"]); self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        toks = []
        for txt, col, x in [("plot", PASTEL_BLUE, -4.5), ("shape", PASTEL_GREEN, -1.5),
                            ("groups", GOLD, 1.5), ("caption r", CORAL, 4.5)]:
            tok = self.token(txt, col, r=0.82, size=18); tok.move_to([x, 3.0, 0])
            tok.target_pos = [x, 0.75, 0]; self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks], lag_ratio=0.2),
                    run_time=2.8, rate_func=ease_out_bounce)
        line1 = self.label("Plot first. Describe. Then caption.", color=TEXT_LIGHT, size=38); line1.move_to([0, 2.5, 0])
        line2 = self.label("The picture does the analysing.", color=CYAN, size=34); line2.move_to([0, -1.35, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        rule = Line([-3.4, -2.05, 0], [-3.4, -2.05, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.05, 0], [3.4, -2.05, 0], color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(line2.animate.set_opacity(1).shift(UP*0.15), run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(toks, run_time=1.6, factor=1.12); self.sway(toks, run_time=2.6, dy=0.06)
        self.takeaway_mobs = VGroup(line1, line2, rule, *toks); self.end_beat()

        # B13 credits
        self.start_beat(beat["B13"]); self.fade_out(self.takeaway_mobs, run_time=0.9)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        c1 = self.label("FlippedStat — by the Department of", color=TEXT_LIGHT, size=30); c1.move_to([0, -0.55, 0])
        c2 = self.label("Statistics and Data Science", color=TEXT_LIGHT, size=30); c2.move_to([0, -1.25, 0])
        c3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=27); c3.move_to([0, -1.95, 0])
        for m in (logo, c1, c2, c3): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(c1.animate.set_opacity(1), c2.animate.set_opacity(1), c3.animate.set_opacity(1),
                    run_time=1.2, rate_func=smooth)
        self.wait_t(0.7); self.fade_out(logo, c1, c2, c3, run_time=0.9); self.end_beat()
