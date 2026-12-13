import pathlib, sys, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - the mark is the claim: the question chooses the most
# accurate encoding it allows, and zero/denominator/base stay visible.
# Deck examples only; B12 rebase-to-2026 variant EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T4_4_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.24, 'B02': 1.36, 'B03': 1.08, 'B04': 1.20,
                   'B05': 1.21, 'B06': 1.25, 'B07': 1.25, 'B08': 1.08,
                   'B09': 1.50, 'B10': 1.35, 'B11': 1.57, 'B12': 1.28,
                   'B13': 1.36}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)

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

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        shares = v["delay"]["shares"]; angles = v["delay"]["angles"]
        cols = [PASTEL_BLUE, CYAN, GOLD, PASTEL_GREEN, CORAL]
        names = ["Congestion", "Connections", "Overslept", "Weather", "Other"]

        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
            return ln

        def polyline(pts, color, width=6):
            vm = VMobject(color=color, stroke_width=width)
            vm.set_points_as_corners(pts)
            return vm

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("The Mark Is the Claim", color=TEXT_LIGHT, size=48)
        title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.4 · Visual encoding and chart choice",
                           color=TEXT_MUTED, size=26)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1),
                    title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1),
                    logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: sorted bars grow from zero
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · n = 400")
        head = self.header("Length ranks instantly")
        x0 = -2.1; scale = 5.4 / 45.0
        zero = Line([x0, 2.35, 0], [x0, -2.15, 0], color=TEXT_MUTED,
                    stroke_width=4)
        self.fade_in(zero, run_time=0.7)
        zlab = self.label("0", color=TEXT_MUTED, size=22)
        zlab.move_to([x0, -2.5, 0]); self.fade_in(zlab, run_time=0.6)
        items = [zero, zlab]
        for i, (nm, s, c) in enumerate(zip(names, shares, cols)):
            y = 1.95 - 0.92 * i
            lab = self.label(nm, color=TEXT_LIGHT, size=24)
            lab.move_to([x0 - 0.25 - lab.width / 2, y, 0])
            self.fade_in(lab, run_time=0.55)
            bar = Rectangle(width=0.05, height=0.54, fill_color=c,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x0 + 0.025, y, 0]); self.add(bar)
            target = Rectangle(width=s * scale, height=0.54, fill_color=c,
                               fill_opacity=0.9, stroke_width=0)
            target.move_to([x0 + s * scale / 2, y, 0])
            self.play_t(bar.animate.become(target), run_time=1.15,
                        rate_func=ease_out_cubic)
            val = self.label(f"{s:.1f}%", color=c, size=25)
            val.move_to([x0 + s * scale + 0.55, y, 0])
            self.fade_in(val, run_time=0.55)
            items += [lab, bar, val]
        top = self.label("top two · 71.5%", color=GOLD, size=26)
        self.slide_in(top, [3.4, -2.55, 0], run_time=0.9)
        unit = self.label("% of late students", color=TEXT_MUTED, size=21)
        self.slide_in(unit, [-4.6, -2.55, 0], run_time=0.9)
        items += [top, unit]
        self.pulse([items[2]], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Bars, slices, circles?")
        pie = Circle(radius=1.15, color=CYAN, stroke_width=5)
        pie.move_to([-4.2, 0.85, 0]); self.fade_in(pie, run_time=0.8)
        wedge = Line([-4.2, 0.85, 0], [-4.2, 2.0, 0], color=CYAN,
                     stroke_width=4)
        self.fade_in(wedge, run_time=0.6)
        plab = self.label("same shares, as slices", color=CYAN, size=23)
        plab.move_to([-4.2, -0.75, 0]); self.fade_in(plab, run_time=0.7)
        small = Circle(radius=0.42, color=PASTEL_BLUE, stroke_width=5)
        small.move_to([0.2, 0.85, 0]); self.fade_in(small, run_time=0.7)
        slab = self.label("25", color=PASTEL_BLUE, size=24)
        slab.move_to([0.2, 0.05, 0]); self.fade_in(slab, run_time=0.6)
        big = Circle(radius=1.15, color=GOLD, stroke_width=5)
        big.move_to([3.3, 0.85, 0]); big.set_opacity(0); self.add(big)
        self.play_t(big.animate.set_opacity(1).scale(1.12), run_time=1.2,
                    rate_func=ease_out_bounce)
        blab = self.label("100 · radius?", color=GOLD, size=24)
        blab.move_to([3.3, -0.75, 0]); self.fade_in(blab, run_time=0.7)
        toks = []
        for txt, c, x in [("double", PASTEL_GREEN, -3.2),
                          ("quadruple", CORAL, 0.2),
                          ("other rule", PASTEL_PURPLE, 3.6)]:
            tok = self.token(txt, c, r=0.72, size=17)
            tok.move_to([x, 3.0, 0]); tok.target_pos = [x, -1.95, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in toks], lag_ratio=0.25),
                    run_time=2.6, rate_func=ease_out_bounce)
        pause = self.label("pause · lock both guesses", color=GOLD, size=24)
        self.slide_in(pause, [0.2, -2.85, 0], run_time=0.9)
        self.sway(toks, run_time=2.2)
        self.stage, self.head, self.sign = VGroup(
            pie, wedge, plab, small, slab, big, blab, pause, *toks), head, sign
        self.end_beat()

        # B03 pie angles sweep
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SAME SHARES · ANGLES")
        head = self.header("No shared baseline")
        centre = [-2.25, 0.15, 0]; R = 1.95
        start = 90.0; items = []
        for nm, ang, s, c in zip(names, angles, shares, cols):
            end = start - ang
            sec = Sector(radius=R, angle=math.radians(2),
                         start_angle=math.radians(start), color=c,
                         fill_opacity=0.85, stroke_color=SLATE,
                         stroke_width=3)
            sec.shift(centre); self.add(sec)
            target = Sector(radius=R, angle=math.radians(ang),
                            start_angle=math.radians(end), color=c,
                            fill_opacity=0.85, stroke_color=SLATE,
                            stroke_width=3)
            target.shift(centre)
            self.play_t(sec.animate.become(target), run_time=1.25,
                        rate_func=ease_out_cubic)
            lab = self.label(f"{nm} {ang:.1f}°", color=c, size=22)
            lab_pos = {"Congestion": [0.15, 2.35], "Connections": [-2.25, -2.45],
                       "Overslept": [-5.50, 0.55], "Weather": [-5.35, 1.65],
                       "Other": [-3.55, 2.55]}[nm]
            lab.move_to([lab_pos[0], lab_pos[1], 0])
            self.fade_in(lab, run_time=0.55)
            items += [sec, lab]
            start = end
        note1 = self.label("overslept nearer connections", color=GOLD, size=24)
        self.slide_in(note1, [3.9, 1.55, 0], run_time=0.9)
        note2 = self.label("gap 30.6° vs 55.8°", color=TEXT_LIGHT, size=24)
        self.slide_in(note2, [3.9, 0.75, 0], run_time=0.9)
        note3 = self.label("eye cannot prove it", color=CORAL, size=24)
        self.slide_in(note3, [3.9, -0.05, 0], run_time=0.9)
        note4 = self.label("part-to-whole only", color=TEXT_MUTED, size=22)
        self.slide_in(note4, [3.9, -0.85, 0], run_time=0.9)
        items += [note1, note2, note3, note4]
        self.pulse([note1], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B04 encoding ladder + colour
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("FORMALISE · HEURISTIC")
        head = self.header("Spend accuracy wisely")
        items = []
        steps = [("position", PASTEL_GREEN), ("length", CYAN),
                 ("angle", GOLD), ("area", PASTEL_PEACH), ("shade", CORAL)]
        for i, (txt, c) in enumerate(steps):
            x = -4.9 + 2.45 * i; y = 1.95 - 0.42 * i
            step = Rectangle(width=2.1, height=0.16, fill_color=c,
                             fill_opacity=0.85, stroke_width=0)
            step.move_to([x, y - 0.55, 0]); self.fade_in(step, run_time=0.5)
            tok = self.token(txt, c, r=0.58, size=16)
            tok.move_to([x, 3.05, 0]); self.add(tok)
            self.play_t(tok.animate.move_to([x, y, 0]), run_time=1.05,
                        rate_func=ease_out_bounce)
            items += [step, tok]
        rank = self.label("most accurate → least", color=TEXT_MUTED, size=22)
        self.slide_in(rank, [-0.8, -0.28, 0], run_time=0.9)
        items.append(rank)
        chips = []
        for i, (c, txt) in enumerate([(PASTEL_BLUE, "group A"),
                                      (GOLD, "group B"),
                                      (PASTEL_GREEN, "group C")]):
            chip = RoundedRectangle(corner_radius=0.16, width=2.0,
                                    height=0.72, fill_color=c,
                                    fill_opacity=0.9, stroke_width=0)
            chip.move_to([-3.4 + 2.5 * i, -1.05, 0])
            lab = self.label(txt, color=INK_DARK, size=21)
            lab.move_to(chip.get_center())
            g = VGroup(chip, lab); g.set_opacity(0); self.add(g)
            chips.append(g)
        self.play_t(LaggedStart(*[g.animate.set_opacity(1) for g in chips],
                    lag_ratio=0.25), run_time=1.8, rate_func=smooth)
        hue = self.label("hue groups · labels quantify", color=CYAN, size=24)
        self.slide_in(hue, [-1.9, -2.05, 0], run_time=0.9)
        grey = self.label("survives greyscale", color=TEXT_MUTED, size=22)
        self.slide_in(grey, [3.3, -2.05, 0], run_time=0.9)
        items += chips + [hue, grey]
        self.sway(chips, run_time=2.0, dy=0.05)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B05 radius trap
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("TRAP · AREA")
        head = self.header("Circles hide a square")
        formula = self.label("A = πr²", color=CYAN, size=30)
        self.slide_in(formula, [0, 2.55, 0], run_time=0.9)
        items = [formula]
        specs = [(-4.7, 0.5, PASTEL_BLUE, "25", "value 25"),
                 (-1.5, 1.0, PASTEL_GREEN, "100", "honest · r ×2 · area ×4"),
                 (3.55, 1.95, CORAL, "trap", "r ×4 · area ×16")]
        circles = []
        for x, r, c, inner, cap in specs:
            circ = Circle(radius=0.08, fill_color=c, fill_opacity=0.75,
                          stroke_color=c, stroke_width=4)
            circ.move_to([x, 0.25, 0]); self.add(circ)
            target = Circle(radius=r, fill_color=c, fill_opacity=0.75,
                            stroke_color=c, stroke_width=4)
            target.move_to([x, 0.25, 0])
            self.play_t(circ.animate.become(target), run_time=1.6,
                        rate_func=ease_out_cubic)
            lab = self.label(inner, color=INK_DARK, size=24)
            lab.move_to([x, 1.05 if inner == "trap" else 0.25, 0])
            self.fade_in(lab, run_time=0.6)
            caplab = self.label(cap, color=c, size=22)
            caplab.move_to([x, -2.25, 0]); self.fade_in(caplab, run_time=0.6)
            items += [circ, lab, caplab]; circles.append(circ)
        cross = VGroup(
            Line([2.2, -1.1, 0], [4.9, 1.6, 0], color=CORAL, stroke_width=7),
            Line([2.2, 1.6, 0], [4.9, -1.1, 0], color=CORAL, stroke_width=7))
        cross.set_opacity(0); self.add(cross)
        self.play_t(cross.animate.set_opacity(1), run_time=1.0,
                    rate_func=smooth)
        ask = self.label("radius, or area?", color=GOLD, size=25)
        self.slide_in(ask, [-3.1, -2.9, 0], run_time=0.9)
        items += [cross, ask]
        self.pulse([circles[1]], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B06 question / task chooses tool
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ONE QUESTION PER CHART")
        head = self.header("Reader's job first")
        items = []
        pairs = [("rank?", PASTEL_BLUE, "sorted bars"),
                 ("quote exactly?", GOLD, "table"),
                 ("see pattern?", PASTEL_GREEN, "chart · often both")]
        for i, (task, c, tool) in enumerate(pairs):
            y = 2.0 - 1.05 * i
            pill = RoundedRectangle(corner_radius=0.3, width=2.35,
                                    height=0.78, fill_color=c,
                                    fill_opacity=1, stroke_width=0)
            tlab = self.label(task, color=INK_DARK, size=19)
            t1 = VGroup(pill, tlab)
            t1.move_to([-6.3, y, 0]); self.add(t1)
            self.play_t(t1.animate.move_to([-4.6, y, 0]), run_time=1.0,
                        rate_func=ease_out_bounce)
            ln = Line([-3.35, y, 0], [-3.35, y, 0], color=c, stroke_width=5)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([-3.35, y, 0], [0.4, y, 0], color=c, stroke_width=5)),
                run_time=0.95, rate_func=ease_out_cubic)
            out = self.label(tool, color=c, size=26)
            out.move_to([2.6, y, 0]); self.fade_in(out, run_time=0.65)
            items += [t1, ln, out]
        weak = self.label("“Late students”", color=TEXT_MUTED, size=26)
        weak.move_to([-2.6, -1.75, 0]); self.fade_in(weak, run_time=0.7)
        self.fade_out(weak, run_time=0.7)
        strong = self.label("“Congestion led · 42.0%”", color=GOLD, size=28)
        strong.move_to([-2.6, -1.75, 0]); self.fade_in(strong, run_time=0.8)
        claim = self.label("claim stated · checkable", color=CYAN, size=23)
        self.slide_in(claim, [3.6, -1.75, 0], run_time=0.9)
        sortn = self.label("sort when ranking", color=TEXT_MUTED, size=22)
        self.slide_in(sortn, [0.4, -2.65, 0], run_time=0.9)
        items += [strong, claim, sortn]
        self.pulse([strong], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B07 workflow simulated generic
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SIMULATED · GENERIC")
        head = self.header("Name denominator and base")
        win = self.window("generic chat · simulated", -3.55, 0.15, w=6.3,
                          h=4.5, color=PASTEL_PURPLE)
        self.fade_in(win, run_time=0.8)
        lines = self.type_lines(["files + units + synthetic",
                                 "denominator n stated",
                                 "missing code -99 named",
                                 "base years stated"],
                                x=-6.35, y=1.55, size=23, run_time=1.0, dy=0.72)
        con = self.window("script console · simulated", 3.55, 0.15, w=6.3,
                          h=4.5, color=CYAN)
        self.fade_in(con, run_time=0.8)
        out = self.type_lines(["total late students: 400",
                               "shares sum (%): 100.0",
                               "top two share (%): 71.5",
                               "75.60000000000001"],
                              x=0.75, y=1.55, size=21, run_time=1.0, dy=0.72)
        ln = cross_out(out[3])
        fix = self.label("report 75.6°", color=PASTEL_GREEN, size=24)
        self.slide_in(fix, [3.9, -1.55, 0], run_time=0.9)
        seal = self.seal([5.9, -1.55, 0], r=0.42); self.fade_in(seal, run_time=0.8)
        warn = self.label("artefact is not precision", color=GOLD, size=24)
        self.slide_in(warn, [-1.6, -2.75, 0], run_time=0.9)
        self.pulse([seal], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(
            win, con, seal, warn, fix, ln, *lines, *out), head, sign
        self.end_beat()

        # B08 index fee/enrolment
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC · INDEX")
        head = self.header("Unlike units, common scale")
        raw1 = self.label("fee HK$40k → 46k", color=PASTEL_BLUE, size=23)
        self.slide_in(raw1, [-3.7, 2.6, 0], run_time=0.85)
        raw2 = self.label("enrolment 800 → 720", color=GOLD, size=23)
        self.slide_in(raw2, [2.2, 2.6, 0], run_time=0.85)
        xmap = lambda yr: -4.9 + 8.6 * (yr - 2022) / 4.0
        ymap = lambda z: -1.95 + 3.9 * (z - 80) / 42.0
        ax = VGroup(Line([-4.9, -1.95, 0], [4.1, -1.95, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([-4.9, -1.95, 0], [-4.9, 2.05, 0],
                         color=TEXT_MUTED, stroke_width=3))
        self.fade_in(ax, run_time=0.8)
        base = DashedLine([-4.9, ymap(100), 0], [4.1, ymap(100), 0],
                          color=TEXT_MUTED, stroke_width=3)
        self.fade_in(base, run_time=0.7)
        blab = self.label("2022 = 100", color=TEXT_MUTED, size=21)
        blab.move_to([-3.55, ymap(100) + 0.52, 0]); self.fade_in(blab, run_time=0.6)
        items = [raw1, raw2, ax, base, blab]
        fee_i = v["fee_enrolment"]["fee_index"]
        enr_i = v["fee_enrolment"]["enrolment_index"]
        years = v["fee_enrolment"]["years"]
        for series, c, nm in [(fee_i, PASTEL_BLUE, "fee 115"),
                              (enr_i, GOLD, "enrolment 90")]:
            pts = [[xmap(y), ymap(z), 0] for y, z in zip(years, series)]
            line = polyline(pts, c)
            self.play_t(Create(line), run_time=2.4, rate_func=ease_in_out_sine)
            ds = VGroup(*[Dot(radius=0.11, color=c).move_to(p) for p in pts])
            ds.set_opacity(0); self.add(ds)
            self.play_t(ds.animate.set_opacity(1), run_time=0.8,
                        rate_func=smooth)
            lab = self.label(nm, color=c, size=24)
            lab.move_to([5.15, ymap(series[-1]), 0])
            self.fade_in(lab, run_time=0.65)
            items += [line, ds, lab]
        gap = Line([4.22, ymap(90), 0], [4.22, ymap(90), 0], color=CORAL,
                   stroke_width=6)
        self.add(gap)
        self.play_t(gap.animate.become(
            Line([4.22, ymap(90), 0], [4.22, ymap(115), 0], color=CORAL,
                 stroke_width=6)), run_time=1.1, rate_func=ease_out_cubic)
        glab = self.label("25 points", color=CORAL, size=23)
        glab.move_to([5.40, ymap(102.5), 0]); self.fade_in(glab, run_time=0.65)
        note = self.label("axis from 80 · lines only · bars from zero",
                          color=TEXT_MUTED, size=21)
        self.slide_in(note, [-0.4, -2.7, 0], run_time=0.9)
        items += [gap, glab, note]
        self.pulse([glab], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B09 rebasing
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("REBASE · 2024 = 100")
        head = self.header("Rescale, never rewrite")
        xmap = lambda yr: -4.9 + 8.6 * (yr - 2022) / 4.0
        ymap = lambda z: -1.85 + 3.7 * (z - 85) / 35.0
        ax = VGroup(Line([-4.9, -1.85, 0], [4.1, -1.85, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([-4.9, -1.85, 0], [-4.9, 1.95, 0],
                         color=TEXT_MUTED, stroke_width=3))
        self.fade_in(ax, run_time=0.8)
        years = v["fee_enrolment"]["years"]
        fee_i = v["fee_enrolment"]["fee_index"]
        reb = v["fee_enrolment"]["fee_rebased_2024"]
        pts_old = [[xmap(y), ymap(z), 0] for y, z in zip(years, fee_i)]
        line = polyline(pts_old, PASTEL_BLUE)
        self.play_t(Create(line), run_time=2.2, rate_func=ease_in_out_sine)
        oldlab = self.label("2022 base · ends 115", color=PASTEL_BLUE, size=22)
        self.slide_in(oldlab, [-2.8, 2.55, 0], run_time=0.85)
        factor = self.token("×0.930", GOLD, r=0.62, size=17)
        factor.move_to([2.8, 3.0, 0]); self.add(factor)
        self.play_t(factor.animate.move_to([2.8, 2.45, 0]), run_time=1.2,
                    rate_func=ease_out_bounce)
        pts_new = [[xmap(y), ymap(z), 0] for y, z in zip(years, reb)]
        self.play_t(line.animate.become(polyline(pts_new, PASTEL_GREEN)),
                    run_time=2.6, rate_func=ease_in_out_sine)
        ds = VGroup(*[Dot(radius=0.11, color=PASTEL_GREEN).move_to(p)
                      for p in pts_new])
        ds.set_opacity(0); self.add(ds)
        self.play_t(ds.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        newlab = self.label("93.0 → 107.0", color=PASTEL_GREEN, size=24)
        newlab.move_to([5.1, ymap(107), 0]); self.fade_in(newlab, run_time=0.65)
        ratio = self.label("every ratio unchanged", color=CYAN, size=24)
        self.slide_in(ratio, [-2.9, -2.6, 0], run_time=0.9)
        level = self.label("levels beside index · HK$46k", color=GOLD, size=22)
        self.slide_in(level, [3.0, -2.6, 0], run_time=0.9)
        self.pulse([factor], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(
            ax, line, oldlab, factor, ds, newlab, ratio, level), head, sign
        self.end_beat()

        # B10 library transfer
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC · TRANSFER")
        head = self.header("Faster, or bigger?")
        xmap = lambda yr: -4.9 + 8.6 * (yr - 1) / 4.0
        ymap = lambda z: -1.95 + 3.9 * (z - 80) / 135.0
        ax = VGroup(Line([-4.9, -1.95, 0], [4.1, -1.95, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([-4.9, -1.95, 0], [-4.9, 2.05, 0],
                         color=TEXT_MUTED, stroke_width=3))
        self.fade_in(ax, run_time=0.8)
        base = DashedLine([-4.9, ymap(100), 0], [4.1, ymap(100), 0],
                          color=TEXT_MUTED, stroke_width=3)
        self.fade_in(base, run_time=0.7)
        blab = self.label("year 1 = 100", color=TEXT_MUTED, size=21)
        blab.move_to([-3.55, ymap(100) + 0.52, 0]); self.fade_in(blab, run_time=0.6)
        items = [ax, base, blab]
        for series, c, nm, raw in [
                (v["library"]["visits_index"], PASTEL_BLUE,
                 "visits 125", "120k → 150k"),
                (v["library"]["downloads_index"], PASTEL_GREEN,
                 "downloads 200", "300k → 600k")]:
            pts = [[xmap(y), ymap(z), 0] for y, z in zip(range(1, 6), series)]
            line = polyline(pts, c)
            self.play_t(Create(line), run_time=2.4, rate_func=ease_in_out_sine)
            ds = VGroup(*[Dot(radius=0.11, color=c).move_to(p) for p in pts])
            ds.set_opacity(0); self.add(ds)
            self.play_t(ds.animate.set_opacity(1), run_time=0.8,
                        rate_func=smooth)
            lab = self.label(nm, color=c, size=23)
            lab.move_to([5.25, ymap(series[-1]), 0])
            self.fade_in(lab, run_time=0.65)
            rawlab = self.label(raw, color=TEXT_MUTED, size=20)
            rawlab.move_to([5.25, ymap(series[-1]) - 0.5, 0])
            self.fade_in(rawlab, run_time=0.6)
            items += [line, ds, lab, rawlab]
        note = self.label("relative speed ≠ size", color=GOLD, size=25)
        self.slide_in(note, [-0.4, -2.7, 0], run_time=0.9)
        items.append(note)
        self.pulse([note], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B11 audit CROSS
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ILLUSTRATIVE CLAIM")
        head = self.header("Polished, yet wrong")
        card = RoundedRectangle(corner_radius=0.25, width=7.6, height=3.5,
                                fill_color=SURFACE, fill_opacity=0.65,
                                stroke_color=PASTEL_PURPLE, stroke_width=3)
        card.move_to([-2.55, 0.45, 0]); self.fade_in(card, run_time=0.8)
        claims = []
        for txt, y in [("“3-D rainbow pie”", 1.35),
                       ("“congestion ≈ 3× overslept”", 0.45),
                       ("“gap 25, so 25%”", -0.45)]:
            c = self.label(txt, color=TEXT_LIGHT, size=27)
            c.move_to([-2.55, y, 0]); self.fade_in(c, run_time=0.7)
            claims.append(c)
        rail = []
        for i, ch in enumerate("CROSS"):
            tok = self.token(ch, PASTEL_BLUE, r=0.36, size=22)
            tok.move_to([4.35, 2.15 - 0.92 * i, 0]); tok.set_opacity(0.35)
            self.add(tok); rail.append(tok)
            self.play_t(tok.animate.set_opacity(1), run_time=0.65,
                        rate_func=smooth)
        ln1 = cross_out(claims[1]); ln2 = cross_out(claims[2])
        fix = self.label("42.0 / 21.0 = 2.0", color=PASTEL_GREEN, size=25)
        self.slide_in(fix, [-3.4, -2.35, 0], run_time=0.9)
        scope = self.label("+15% · −10% · synthetic", color=GOLD, size=23)
        self.slide_in(scope, [1.6, -2.35, 0], run_time=0.9)
        self.pulse(rail, run_time=1.3)
        self.stage, self.head, self.sign = VGroup(
            card, ln1, ln2, fix, scope, *claims, *rail), head, sign
        self.end_beat()

        # B12 extension unanswered
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Rebase to 2026?")
        xmap = lambda yr: -4.9 + 8.6 * (yr - 2022) / 4.0
        ymap = lambda z: -1.85 + 3.7 * (z - 80) / 42.0
        ax = VGroup(Line([-4.9, -1.85, 0], [4.1, -1.85, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([-4.9, -1.85, 0], [-4.9, 1.95, 0],
                         color=TEXT_MUTED, stroke_width=3))
        self.fade_in(ax, run_time=0.8)
        items = [ax]
        years = v["fee_enrolment"]["years"]
        for series, c, nm in [(v["fee_enrolment"]["fee_index"],
                               PASTEL_BLUE, "fee"),
                              (v["fee_enrolment"]["enrolment_index"],
                               GOLD, "enrolment")]:
            pts = [[xmap(y), ymap(z), 0] for y, z in zip(years, series)]
            line = polyline(pts, c)
            line.set_opacity(0.55)
            self.play_t(Create(line), run_time=2.0, rate_func=ease_in_out_sine)
            lab = self.label(nm, color=c, size=23)
            lab.move_to([5.0, ymap(series[-1]), 0])
            self.fade_in(lab, run_time=0.6)
            items += [line, lab]
        q = self.token("2026 = 100?", PASTEL_PURPLE, r=0.85, size=16)
        q.move_to([0, 3.0, 0]); self.add(q)
        self.play_t(q.animate.move_to([-3.9, 2.3, 0]), run_time=1.3,
                    rate_func=ease_out_bounce)
        toks = []
        for txt, c, x in [("starts?", PASTEL_BLUE, -3.6),
                          ("gap survives?", CORAL, 0.0),
                          ("ratios fixed?", PASTEL_GREEN, 3.6)]:
            tok = self.token(txt, c, r=0.75, size=13)
            tok.move_to([x, -3.1, 0]); tok.target_pos = [x, -2.68, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in toks], lag_ratio=0.25),
                    run_time=2.4, rate_func=ease_out_bounce)
        items += [q] + toks
        self.sway(toks, run_time=2.2, dy=0.04)
        self.pulse([q], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Let the question choose")
        toks = []
        for txt, c, x in [("question", PASTEL_BLUE, -4.5),
                          ("mark", CYAN, -1.5),
                          ("label", GOLD, 1.5),
                          ("base", PASTEL_GREEN, 4.5)]:
            tok = self.token(txt, c, r=0.68, size=16)
            tok.move_to([x, 3.0, 0]); tok.target_pos = [x, 1.55, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in toks], lag_ratio=0.2),
                    run_time=2.6, rate_func=ease_out_bounce)
        line1 = self.label("The mark is the claim.",
                           color=TEXT_LIGHT, size=37)
        line1.move_to([0, 0.35, 0])
        line2 = self.label("State zero, denominator, base.", color=CYAN,
                           size=33)
        line2.move_to([0, -1.35, 0])
        for m in (line1, line2):
            m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        rule = Line([-3.4, -2.05, 0], [-3.4, -2.05, 0], color=GOLD,
                    stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(
            Line([-3.4, -2.05, 0], [3.4, -2.05, 0], color=GOLD,
                 stroke_width=5)), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(line2.animate.set_opacity(1).shift(UP * 0.15),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(toks, run_time=1.6, factor=1.12)
        self.sway(toks, run_time=2.6, dy=0.06)
        self.takeaway_mobs = VGroup(line1, line2, rule, *toks)
        self.stage, self.head, self.sign = self.takeaway_mobs, head, sign
        self.end_beat()

        # B14 credits
        self.start_beat(beat["B14"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        c1 = self.label("FlippedStat — by the Department of",
                        color=TEXT_LIGHT, size=30)
        c1.move_to([0, -0.55, 0])
        c2 = self.label("Statistics and Data Science", color=TEXT_LIGHT,
                        size=30)
        c2.move_to([0, -1.25, 0])
        c3 = self.label("The Chinese University of Hong Kong",
                        color=TEXT_MUTED, size=27)
        c3.move_to([0, -1.95, 0])
        for m in (logo, c1, c2, c3):
            m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(c1.animate.set_opacity(1), c2.animate.set_opacity(1),
                    c3.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        self.wait_t(0.7)
        self.fade_out(logo, c1, c2, c3, run_time=0.9); self.end_beat()
