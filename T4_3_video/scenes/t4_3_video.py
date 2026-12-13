import pathlib, sys, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_in_quad,
    ease_out_bounce, ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - a transformation bends the ruler, not the households:
# equal ratios become equal steps, order survives, centres must be named
# on the way back. Deck examples only; B11 variant EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T4_3_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.14, 'B02': 1.23, 'B03': 1.16, 'B04': 1.19, 'B05': 1.10, 'B06': 1.53, 'B07': 1.30, 'B08': 1.32, 'B09': 1.41, 'B10': 1.57, 'B11': 1.37, 'B12': 1.57}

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
        inc = v["income"]["values"]; lg = v["income"]["log10"]

        def axis_line(y, x0=-5.9, x1=5.9, color=TEXT_MUTED):
            return Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=3)

        def ticks(y, pairs, size=21):
            g = VGroup()
            for x, txt in pairs:
                lab = self.label(txt, color=TEXT_MUTED, size=size)
                lab.move_to([x, y - 0.36, 0]); g.add(lab)
                g.add(Line([x, y - 0.09, 0], [x, y + 0.09, 0],
                           color=TEXT_MUTED, stroke_width=3))
            return g

        def rain(ds, run_time=3.2):
            starts = []
            for d in ds:
                starts.append(d.get_center().copy())
                d.move_to([d.get_center()[0], 3.0, 0]); d.set_opacity(0)
                self.add(d)
            self.play_t(LaggedStart(*[d.animate.set_opacity(1).move_to(s)
                        for d, s in zip(ds, starts)], lag_ratio=0.025),
                        run_time=run_time, rate_func=ease_out_cubic)

        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0]-0.1, y, 0], [a[0]-0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0]-0.1, y, 0], [b[0]+0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
            return ln

        def stack_pos(vals, binw, xfun, base_y, dy=0.30):
            seen = {}; out = []
            for val in vals:
                k = int(val // binw); j = seen.get(k, 0); seen[k] = j + 1
                out.append([xfun(val), base_y + j * dy, 0])
            return out

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("Bend the Ruler, Not the Households",
                           color=TEXT_LIGHT, size=44); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.3 · Transformations",
                           color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1),
                    title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1),
                    logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: squeezed crowd, one far household
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · n = 40")
        head = self.header("One household far away")
        xmap = lambda x: -5.9 + 11.8 * x / 185.0
        shade = Rectangle(width=xmap(40)-xmap(0), height=3.1,
                          fill_color=PASTEL_BLUE, fill_opacity=0.13,
                          stroke_width=0)
        shade.move_to([(xmap(0)+xmap(40))/2, 0.15, 0])
        self.fade_in(shade, opacity=0.16, run_time=0.8)
        ax = axis_line(-1.55); self.fade_in(ax, run_time=0.7)
        tk = ticks(-1.55, [(xmap(t), str(t)) for t in (0, 40, 80, 120, 160)])
        self.fade_in(tk, run_time=0.7)
        unit = self.label("monthly income · HK$ thousand", color=TEXT_MUTED,
                          size=21); unit.move_to([0, -2.25, 0])
        self.fade_in(unit, run_time=0.6)
        pos = stack_pos(inc, 10, xmap, -1.22, dy=0.30)
        ds = []
        for (x, p) in zip(inc, pos):
            d = Dot(radius=0.115, color=CORAL if x > 100 else PASTEL_BLUE)
            d.move_to(p); ds.append(d)
        rain(ds, run_time=4.2)
        crowd = self.label("30 below HK$40k", color=PASTEL_BLUE, size=25)
        self.slide_in(crowd, [-4.75, 2.5, 0], run_time=0.9)
        far = self.label("176.5", color=CORAL, size=27)
        self.slide_in(far, [xmap(176.5), -0.55, 0], run_time=0.9)
        marks = []
        for val, txt, col, y, lx_ in [(28.55, "median 28.55", PASTEL_GREEN, 2.02, -2.55),
                                 (34.09, "mean 34.09", GOLD, 1.42, -2.35)]:
            ln = Line([xmap(val), -1.55, 0], [xmap(val), -1.55, 0],
                      color=col, stroke_width=5); self.add(ln)
            self.play_t(ln.animate.become(
                Line([xmap(val), -1.55, 0], [xmap(val), y-0.35, 0],
                     color=col, stroke_width=5)),
                run_time=1.0, rate_func=ease_out_cubic)
            lab = self.label(txt, color=col, size=23)
            self.slide_in(lab, [lx_, y, 0], run_time=0.8)
            marks += [ln, lab]
        q = self.label("crowd + outlier, one picture?", color=GOLD, size=25)
        self.slide_in(q, [1.8, -2.95, 0], run_time=0.9)
        self.pulse([ds[-1]], run_time=1.5)
        self.sway(ds[:14], run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(
            shade, ax, tk, unit, crowd, far, q, *ds, *marks), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Log every income. Then what?")
        crowd = VGroup(*[Dot(radius=0.13, color=PASTEL_BLUE).move_to(
            [-4.9 + 0.42*(i % 6), 0.9 - 0.45*(i//6), 0]) for i in range(18)])
        for d in crowd:
            d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1) for d in crowd],
                    lag_ratio=0.05), run_time=2.4, rate_func=ease_out_cubic)
        clab = self.label("the crowd", color=PASTEL_BLUE, size=24)
        clab.move_to([-3.85, 1.75, 0]); self.fade_in(clab, run_time=0.7)
        far = Dot(radius=0.19, color=CORAL); far.move_to([0.6, 0.55, 0])
        far.set_opacity(0); self.add(far)
        self.play_t(far.animate.set_opacity(1).move_to([0.9, 0.55, 0]),
                    run_time=1.2, rate_func=ease_out_bounce)
        flab = self.label("176.5", color=CORAL, size=25)
        flab.move_to([0.9, 1.2, 0]); self.fade_in(flab, run_time=0.7)
        loglab = self.label("y = log₁₀ x", color=CYAN, size=30)
        self.slide_in(loglab, [-2.2, -1.15, 0], run_time=0.9)
        toks = []
        for txt, col, y in [("nearer", PASTEL_GREEN, 1.75),
                            ("farther", CORAL, 0.55), ("same gap", GOLD, -0.65)]:
            tok = self.token(txt, col, r=0.62, size=17)
            tok.move_to([4.4, 3.0, 0]); tok.target_pos = [4.4, y, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in toks], lag_ratio=0.25),
                    run_time=2.6, rate_func=ease_out_bounce)
        queue = self.label("poorest → richest: shuffle, reverse, stay?",
                           color=TEXT_LIGHT, size=24)
        self.slide_in(queue, [-2.55, -2.15, 0], run_time=0.9)
        pause = self.label("pause · commit to a guess", color=GOLD, size=24)
        self.slide_in(pause, [4.55, -2.15, 0], run_time=0.9)
        self.sway(toks, run_time=2.4); self.pulse([far], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(
            crowd, clab, far, flab, loglab, queue, pause, *toks), head, sign
        self.end_beat()

        # B03 migration to log histogram
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC · SAME 40")
        head = self.header("Same households, bent ruler")
        xmap = lambda x: -5.9 + 11.8 * x / 185.0
        ax = axis_line(-2.0); self.fade_in(ax, run_time=0.7)
        tk1 = ticks(-2.0, [(xmap(t), str(t)) for t in (0, 40, 80, 120, 160)])
        self.fade_in(tk1, run_time=0.7)
        pos = stack_pos(inc, 10, xmap, -1.68, dy=0.28)
        ds = []
        for (x, p) in zip(inc, pos):
            d = Dot(radius=0.11, color=CORAL if x > 100 else PASTEL_BLUE)
            d.move_to(p); d.set_opacity(0); self.add(d); ds.append(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1) for d in ds],
                    lag_ratio=0.02), run_time=2.6, rate_func=ease_out_cubic)
        # targets: stacked inside log10 bins 0.8-2.4
        centres = [0.9+0.2*i for i in range(8)]
        lx = lambda z: -5.25 + 10.5 * (z - 0.8) / 1.6
        seen = {}; targets = []
        for z in lg:
            k = min(7, int((z-0.8)//0.2)); j = seen.get(k, 0)
            seen[k] = j + 1
            targets.append([lx(centres[k]), -1.68 + j*0.28, 0])
        self.play_t(LaggedStart(*[d.animate.move_to(t)
                    for d, t in zip(ds, targets)], lag_ratio=0.02),
                    run_time=4.6, rate_func=ease_in_out_sine)
        self.fade_out(tk1, run_time=0.7)
        tk2 = ticks(-2.0, [(lx(c), f"{c:.1f}") for c in centres])
        self.fade_in(tk2, run_time=0.7)
        unit = self.label("log₁₀ income · order unchanged", color=CYAN, size=23)
        unit.move_to([0, -2.72, 0]); self.fade_in(unit, run_time=0.7)
        counts = v["income"]["hist_log"]; clabs = []
        for c, n in zip(centres, counts):
            lab = self.label(str(n), color=GOLD, size=23)
            lab.move_to([lx(c), -1.68 + max(n, 1)*0.28 + 0.28, 0])
            lab.set_opacity(0); self.add(lab); clabs.append(lab)
        self.play_t(LaggedStart(*[l.animate.set_opacity(1) for l in clabs],
                    lag_ratio=0.12), run_time=2.2, rate_func=smooth)
        mm = self.label("log mean 1.441 · median 1.456", color=PASTEL_GREEN,
                        size=24)
        self.slide_in(mm, [3.15, 2.55, 0], run_time=0.9)
        self.pulse([ds[-1]], run_time=1.4)
        self.sway(ds[10:24], run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(
            ax, tk2, unit, mm, *ds, *clabs), head, sign
        self.end_beat()

        # B04 compression, sqrt, reciprocal flip
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("FORMALISE")
        head = self.header("Equal ratios, equal steps")
        xs = [-4.6, -2.3, 0.0, 2.3, 4.6]
        rows = []
        # log row
        lab = self.label("log₁₀", color=CYAN, size=24); lab.move_to([-6.05, 1.85, 0])
        self.fade_in(lab, run_time=0.6); rows.append(lab)
        ax = axis_line(1.45, -5.2, 5.2); self.fade_in(ax, run_time=0.6); rows.append(ax)
        toks = []
        for x, val in zip(xs, (10, 20, 40, 80, 160)):
            tok = self.token(str(val), PASTEL_BLUE, r=0.42, size=20)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 1.85, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in toks], lag_ratio=0.15),
                    run_time=2.6, rate_func=ease_out_bounce)
        gaps = []
        for a, b in zip(xs, xs[1:]):
            g = self.label("+0.301", color=GOLD, size=19)
            g.move_to([(a+b)/2, 1.08, 0]); g.set_opacity(0); self.add(g)
            gaps.append(g)
        self.play_t(*[g.animate.set_opacity(1) for g in gaps],
                    run_time=1.2, rate_func=smooth)
        rows += toks + gaps
        # sqrt row: positions by sqrt value
        lab2 = self.label("√x", color=PASTEL_GREEN, size=24)
        lab2.move_to([-6.05, 0.15, 0]); self.fade_in(lab2, run_time=0.6)
        ax2 = axis_line(-0.25, -5.2, 5.2); self.fade_in(ax2, run_time=0.6)
        sx = [-4.6 + 9.2*(math.sqrt(val)-math.sqrt(10)) /
              (math.sqrt(160)-math.sqrt(10)) for val in (10, 20, 40, 80, 160)]
        stoks = []
        for x, val in zip(sx, (10, 20, 40, 80, 160)):
            tok = self.token(str(val), PASTEL_GREEN, r=0.38, size=18)
            tok.move_to([x, 1.0, 0]); tok.target_pos = [x, 0.15, 0]
            self.add(tok); stoks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in stoks], lag_ratio=0.15),
                    run_time=2.4, rate_func=ease_out_bounce)
        note = self.label("gentler · √0 = 0 allowed", color=PASTEL_GREEN, size=21)
        self.slide_in(note, [2.6, -0.78, 0], run_time=0.8)
        rows += [lab2, ax2, note] + stoks
        # reciprocal flip
        lab3 = self.label("1/x", color=CORAL, size=24)
        lab3.move_to([-6.05, -1.75, 0]); self.fade_in(lab3, run_time=0.6)
        ax3 = axis_line(-2.15, -5.2, 5.2); self.fade_in(ax3, run_time=0.6)
        rtoks = []
        for x, txt in zip([-4.2, -1.4, 1.4, 4.2],
                          ("7.1", "28.55", "83.0", "176.5")):
            tok = self.token(txt, CORAL, r=0.46, size=15)
            tok.move_to([x, -1.75, 0]); tok.set_opacity(0); self.add(tok)
            rtoks.append(tok)
        self.play_t(*[t.animate.set_opacity(1) for t in rtoks],
                    run_time=1.0, rate_func=smooth)
        self.play_t(*[t.animate.move_to([-t.get_center()[0], -1.75, 0])
                      for t in rtoks], run_time=2.6, rate_func=ease_in_out_sine)
        rnote = self.label("176.5 → 0.0057 smallest · 7.1 → 0.1408 largest",
                           color=CORAL, size=21)
        self.slide_in(rnote, [0.4, -2.85, 0], run_time=0.8)
        rows += [lab3, ax3, rnote] + rtoks
        self.sway(toks, run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(*rows), head, sign
        self.end_beat()

        # B05 log difference = ratio
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("RATIOS, NOT AMOUNTS")
        head = self.header("A step means multiply")
        items = []
        for y, a, b, col in [(1.7, "10", "20", PASTEL_BLUE),
                             (0.55, "100", "200", PASTEL_GREEN)]:
            t1 = self.token(a, col, r=0.48, size=19); t1.move_to([-4.6, y, 0])
            t2 = self.token(b, col, r=0.48, size=19); t2.move_to([-4.6, y, 0])
            self.add(t1, t2)
            self.play_t(t1.animate.set_opacity(1), run_time=0.5, rate_func=smooth)
            endx = -2.3 if a == "10" else 1.6
            ln = Line([-4.0, y, 0], [-4.0, y, 0], color=col, stroke_width=7)
            self.add(ln)
            self.play_t(ln.animate.become(Line([-4.0, y, 0], [endx-0.55, y, 0],
                        color=col, stroke_width=7)),
                        t2.animate.move_to([endx, y, 0]),
                        run_time=1.8, rate_func=ease_out_cubic)
            items += [t1, t2, ln]
        orig = self.label("original ruler: gaps 10 vs 100", color=TEXT_MUTED,
                          size=22)
        self.slide_in(orig, [-1.2, 2.45, 0], run_time=0.8); items.append(orig)
        # equalise on log ruler
        self.play_t(items[2].animate.become(
                        Line([-4.0, 1.7, 0], [-1.55, 1.7, 0],
                             color=PASTEL_BLUE, stroke_width=7)),
                    items[1].animate.move_to([-0.9, 1.7, 0]),
                    items[5].animate.become(
                        Line([-4.0, 0.55, 0], [-1.55, 0.55, 0],
                             color=PASTEL_GREEN, stroke_width=7)),
                    items[4].animate.move_to([-0.9, 0.55, 0]),
                    run_time=2.6, rate_func=ease_in_out_sine)
        loglab = self.label("log ruler: both +0.301", color=CYAN, size=24)
        self.slide_in(loglab, [3.1, 1.15, 0], run_time=0.8); items.append(loglab)
        step = self.token("+0.1", GOLD, r=0.58, size=20)
        step.move_to([-3.6, -1.35, 0]); step.set_opacity(0); self.add(step)
        self.play_t(step.animate.set_opacity(1).move_to([-2.6, -1.35, 0]),
                    run_time=1.2, rate_func=ease_out_bounce)
        conv = self.label("× 1.259  ·  +25.9%", color=GOLD, size=30)
        self.slide_in(conv, [1.3, -1.35, 0], run_time=0.9)
        base = self.label("any starting level", color=TEXT_MUTED, size=22)
        self.slide_in(base, [1.3, -2.2, 0], run_time=0.8)
        items += [step, conv, base]
        self.pulse([conv], run_time=1.5)
        self.sway(items[:6], run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B06 workflow simulated generic
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SIMULATED · GENERIC")
        head = self.header("Name the base, or it decides")
        win = self.window("generic chat · simulated", -3.55, 0.15, w=6.3,
                          h=4.5, color=PASTEL_PURPLE)
        self.fade_in(win, run_time=0.8)
        lines = self.type_lines(["file + units + synthetic",
                                 "state base: log10, not log",
                                 "name every centre",
                                 "no causal verbs"],
                                x=-6.35, y=1.55, size=23, run_time=1.0, dy=0.72)
        con = self.window("script console · simulated", 3.55, 0.15, w=6.3,
                          h=4.5, color=CYAN)
        self.fade_in(con, run_time=0.8)
        out = self.type_lines(["rows=40 missing=0 valid n=40",
                               "log10 mean=1.4413 med=1.4556",
                               "ln mean=3.3186 default base e",
                               "hist counts sum 40 and 40"],
                              x=0.75, y=1.55, size=21, run_time=1.0, dy=0.72)
        seal = self.seal([5.9, -2.35, 0], r=0.42); self.fade_in(seal, run_time=0.8)
        warn = self.label("unqualified log = natural log", color=GOLD, size=25)
        self.slide_in(warn, [-1.2, -2.75, 0], run_time=0.9)
        self.pulse([seal], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(
            win, con, seal, warn, *lines, *out), head, sign
        self.end_beat()

        # B07 zeros and added constants
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("TRAP · SYNTHETIC n = 24")
        head = self.header("Zeros break the log ruler")
        ret = sorted(v["returns"]["values"])
        ds = []
        for i, val in enumerate(ret):
            d = Dot(radius=0.13, color=CORAL if val == 0 else PASTEL_BLUE)
            d.move_to([-5.5 + 0.48*i, 1.55, 0]); ds.append(d)
        rain(ds, run_time=3.4)
        zlab = self.label("4 genuine zeros · log 0 undefined", color=CORAL,
                          size=24)
        self.slide_in(zlab, [-2.6, 2.35, 0], run_time=0.8)
        # gap bar morphs with c
        gaplab = self.label("gap: 0 versus 10", color=TEXT_LIGHT, size=24)
        gaplab.move_to([-4.3, 0.35, 0]); self.fade_in(gaplab, run_time=0.7)
        bar = Rectangle(width=0.1, height=0.52, fill_color=GOLD,
                        fill_opacity=0.85, stroke_width=0)
        bar.move_to([-1.9, 0.35, 0]); self.add(bar)
        items = [zlab, gaplab, bar]
        for c, gap, col in [(0.1, 2.004, CORAL), (1, 1.041, GOLD),
                            (10, 0.301, PASTEL_GREEN)]:
            target = Rectangle(width=gap*2.6, height=0.52, fill_color=col,
                               fill_opacity=0.85, stroke_width=0)
            target.move_to([-1.9 + gap*1.3, 0.35, 0])
            clab = self.label(f"c = {c:g}   gap {gap:.3f}", color=col, size=25)
            clab.move_to([3.6, 0.35, 0]); clab.set_opacity(0); self.add(clab)
            self.play_t(bar.animate.become(target),
                        clab.animate.set_opacity(1),
                        run_time=1.9, rate_func=ease_in_out_sine)
            self.wait_t(0.55)
            if c != 10:
                self.fade_out(clab, run_time=0.5)
            items.append(clab)
        sqrtlab = self.label("√0 = 0 · but the zero spike stays",
                             color=PASTEL_GREEN, size=24)
        self.slide_in(sqrtlab, [-0.6, -1.35, 0], run_time=0.9)
        honest = self.label("report c · test sensitivity", color=GOLD, size=24)
        self.slide_in(honest, [-0.6, -2.25, 0], run_time=0.9)
        items += [sqrtlab, honest]
        self.pulse(ds[:4], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(*items, *ds), head, sign
        self.end_beat()

        # B08 purpose + colony staircase
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC COLONY")
        head = self.header("Declare the job first")
        purposes = []
        for txt, col, x in [("reveal", PASTEL_BLUE, -4.9),
                            ("tame skew", PASTEL_GREEN, -2.2),
                            ("steady", GOLD, 0.4),
                            ("straighten", PASTEL_PURPLE, 3.1)]:
            t = self.label(txt, color=col, size=22); t.move_to([x, 2.5, 0])
            t.set_opacity(0); self.add(t); purposes.append(t)
            self.play_t(t.animate.set_opacity(1).shift(UP*0.12),
                        run_time=0.85, rate_func=smooth)
        # axes: hour 0-4, log2 1.585-5.585
        ax = VGroup(Line([-4.6, -2.0, 0], [3.4, -2.0, 0], color=TEXT_MUTED,
                        stroke_width=3),
                    Line([-4.6, -2.0, 0], [-4.6, 1.7, 0], color=TEXT_MUTED,
                        stroke_width=3))
        self.fade_in(ax, run_time=0.8)
        xlab = self.label("hour", color=TEXT_MUTED, size=21)
        xlab.move_to([-0.6, -2.45, 0]); self.fade_in(xlab, run_time=0.6)
        ylab = self.label("log₂ cells", color=TEXT_MUTED, size=21)
        ylab.rotate(PI/2); ylab.move_to([-5.15, -0.15, 0])
        self.fade_in(ylab, run_time=0.6)
        pts = [[-4.2 + 1.8*i, -1.55 + 0.78*i, 0] for i in range(5)]
        curve = VMobject(color=PASTEL_GREEN, stroke_width=6)
        curve.set_points_as_corners(pts)
        self.play_t(Create(curve), run_time=3.0, rate_func=ease_in_out_sine)
        ds = []
        for p, cells in zip(pts, (3, 6, 12, 24, 48)):
            d = Dot(radius=0.14, color=GOLD); d.move_to(p)
            d.set_opacity(0); self.add(d); ds.append(d)
            lab = self.label(f"{cells}k", color=GOLD, size=20)
            lab.move_to([p[0], p[1]-0.42, 0]); lab.set_opacity(0)
            self.add(lab); ds.append(lab)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1) for d in ds],
                    lag_ratio=0.12), run_time=2.4, rate_func=smooth)
        step = self.label("steps of exactly +1", color=CYAN, size=25)
        self.slide_in(step, [4.55, 1.45, 0], run_time=0.9)
        dbl = self.label("steady doubling", color=PASTEL_GREEN, size=24)
        self.slide_in(dbl, [4.55, 0.6, 0], run_time=0.9)
        self.pulse([step], run_time=1.4)
        self.sway(purposes, run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(
            ax, xlab, ylab, curve, step, dbl, *purposes, *ds), head, sign
        self.end_beat()

        # B09 return trip: three centres
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("RETURN TRIP")
        head = self.header("Which centre came home?")
        logtok = self.token("1.4413", CYAN, r=0.62, size=17)
        logtok.move_to([-4.4, 2.0, 0]); logtok.set_opacity(0); self.add(logtok)
        self.play_t(logtok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        arrowlab = self.label("10^mean(log₁₀ x)", color=CYAN, size=24)
        self.slide_in(arrowlab, [-1.7, 2.0, 0], run_time=0.9)
        ax = axis_line(-0.9, -5.6, 5.6); self.fade_in(ax, run_time=0.7)
        cmap = lambda x: -5.6 + 11.2 * (x - 20) / 20.0
        tk = ticks(-0.9, [(cmap(t), str(t)) for t in (20, 25, 30, 35, 40)])
        self.fade_in(tk, run_time=0.7)
        unit = self.label("HK$ thousand", color=TEXT_MUTED, size=21)
        unit.move_to([0, -1.85, 0]); self.fade_in(unit, run_time=0.6)
        items = [logtok, arrowlab, ax, tk, unit]
        for val, txt, col, y, lx_ in [(27.62, "geometric 27.62", PASTEL_GREEN, 0.62, -2.6),
                                 (28.55, "median 28.55", PASTEL_BLUE, -0.12, 0.15),
                                 (34.09, "arithmetic 34.09", GOLD, 0.62, 2.75)]:
            d = Dot(radius=0.16, color=col); d.move_to([cmap(val), 1.6, 0])
            self.add(d)
            self.play_t(d.animate.move_to([cmap(val), -0.9, 0]),
                        run_time=1.5, rate_func=ease_out_bounce)
            lab = self.label(txt, color=col, size=22)
            lab.move_to([lx_, y, 0]); lab.set_opacity(0); self.add(lab)
            self.play_t(lab.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
            items += [d, lab]
        back = self.label("back-median 28.548 · close, not exact",
                          color=CORAL, size=23)
        self.slide_in(back, [-1.4, -2.7, 0], run_time=0.9)
        jen = self.label("10 & 40: GM 20 < AM 25", color=TEXT_MUTED, size=22)
        self.slide_in(jen, [3.9, 2.0, 0], run_time=0.9)
        items += [back, jen]
        self.pulse(items[5:6], run_time=1.4)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B10 AI audit CROSS
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ILLUSTRATIVE CLAIM")
        head = self.header("Right digits, wrong units")
        card = RoundedRectangle(corner_radius=0.25, width=7.6, height=3.5,
                                fill_color=SURFACE, fill_opacity=0.65,
                                stroke_color=PASTEL_PURPLE, stroke_width=3)
        card.move_to([-2.55, 0.45, 0]); self.fade_in(card, run_time=0.8)
        claim1 = self.label("“average log 1.44”", color=TEXT_LIGHT, size=27)
        claim1.move_to([-2.55, 1.35, 0])
        claim2 = self.label("“so earnings HK$1,440”", color=TEXT_LIGHT, size=27)
        claim2.move_to([-2.55, 0.45, 0])
        claim3 = self.label("“symmetry: means equal”", color=TEXT_LIGHT, size=27)
        claim3.move_to([-2.55, -0.45, 0])
        for c in (claim1, claim2, claim3):
            self.fade_in(c, run_time=0.7)
        rail = []
        for i, ch in enumerate("CROSS"):
            tok = self.token(ch, PASTEL_BLUE, r=0.36, size=22)
            tok.move_to([4.35, 2.15-0.92*i, 0]); tok.set_opacity(0.35)
            self.add(tok); rail.append(tok)
            self.play_t(tok.animate.set_opacity(1), run_time=0.65, rate_func=smooth)
        ln1 = cross_out(claim2); ln2 = cross_out(claim3)
        fix = self.label("27.62 is geometric · HK$ thousand",
                         color=PASTEL_GREEN, size=24)
        self.slide_in(fix, [-1.6, -2.35, 0], run_time=0.9)
        scope = self.label("sd divisor: 0.6340 vs 0.6260 · synthetic scope",
                           color=GOLD, size=22)
        self.slide_in(scope, [-1.6, -3.15, 0], run_time=0.9)
        self.pulse(rail, run_time=1.4)
        self.stage, self.head, self.sign = VGroup(
            card, claim1, claim2, claim3, ln1, ln2, fix, scope, *rail), head, sign
        self.end_beat()

        # B11 unanswered doubling variant (EXTENSION)
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("UNANSWERED")
        head = self.header("Every income doubles overnight")
        counts = v["income"]["hist_log"]; bars = []
        for i, n in enumerate(counts):
            h = n * 0.24  # zero count: no bar, baseline tick only
            bar = Rectangle(width=0.72, height=0.1, fill_color=PASTEL_BLUE,
                            fill_opacity=0.8, stroke_width=0)
            bar.move_to([-5.4 + 1.05*i, -1.9, 0]); self.add(bar)
            tick_h = h if n else 0.04
            target = Rectangle(width=0.72, height=tick_h,
                               fill_color=PASTEL_BLUE,
                               fill_opacity=0.8, stroke_width=0)
            target.move_to([-5.4 + 1.05*i, -1.9 + tick_h/2, 0])
            bars.append((bar, target))
        self.play_t(LaggedStart(*[b.animate.become(t) for b, t in bars],
                    lag_ratio=0.1), run_time=3.0, rate_func=ease_out_cubic)
        ax = axis_line(-1.95, -6.1, 2.4); self.fade_in(ax, run_time=0.7)
        xlab = self.label("log₁₀ income histogram", color=TEXT_MUTED, size=21)
        xlab.move_to([-1.85, -2.5, 0]); self.fade_in(xlab, run_time=0.6)
        dbl = self.token("×2", GOLD, r=0.62, size=24)
        dbl.move_to([4.3, 3.0, 0]); self.add(dbl)
        self.play_t(dbl.animate.move_to([4.3, 1.8, 0]),
                    run_time=1.6, rate_func=ease_out_bounce)
        qs = []
        for txt, col, y in [("shape?", PASTEL_BLUE, 0.75),
                            ("centre?", PASTEL_GREEN, -0.15),
                            ("geometric?", GOLD, -1.05)]:
            q = self.label(txt, color=col, size=26)
            self.slide_in(q, [4.3, y, 0], run_time=0.8); qs.append(q)
        sketch = self.label("sketch first · calculate second", color=CORAL,
                            size=23)
        self.slide_in(sketch, [0.6, -3.05, 0], run_time=0.9)
        self.pulse([dbl], run_time=1.4)
        self.sway([b for b, _ in bars], run_time=2.2, dy=0.05)
        self.stage, self.head, self.sign = VGroup(
            ax, xlab, dbl, sketch, *qs, *[b for b, _ in bars]), head, sign
        self.end_beat()

        # B12 takeaway
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        toks = []
        for txt, col, x in [("ruler", PASTEL_BLUE, -4.5),
                            ("ratios", PASTEL_GREEN, -1.5),
                            ("order", GOLD, 1.5),
                            ("name it", CORAL, 4.5)]:
            tok = self.token(txt, col, r=0.82, size=18)
            tok.move_to([x, 3.0, 0]); tok.target_pos = [x, 0.75, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in toks], lag_ratio=0.2),
                    run_time=2.8, rate_func=ease_out_bounce)
        line1 = self.label("Bend the ruler, not the households.",
                           color=TEXT_LIGHT, size=37); line1.move_to([0, 2.5, 0])
        line2 = self.label("Name the centre. Carry it home.", color=CYAN,
                           size=33); line2.move_to([0, -1.35, 0])
        for m in (line1, line2):
            m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        rule = Line([-3.4, -2.05, 0], [-3.4, -2.05, 0], color=GOLD,
                    stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(
            Line([-3.4, -2.05, 0], [3.4, -2.05, 0], color=GOLD,
                 stroke_width=5)), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(line2.animate.set_opacity(1).shift(UP*0.15),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(toks, run_time=1.6, factor=1.12)
        self.sway(toks, run_time=2.6, dy=0.06)
        self.takeaway_mobs = VGroup(line1, line2, rule, *toks); self.end_beat()

        # B13 credits
        self.start_beat(beat["B13"])
        self.fade_out(self.takeaway_mobs, run_time=0.9)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        c1 = self.label("FlippedStat — by the Department of",
                        color=TEXT_LIGHT, size=30); c1.move_to([0, -0.55, 0])
        c2 = self.label("Statistics and Data Science", color=TEXT_LIGHT,
                        size=30); c2.move_to([0, -1.25, 0])
        c3 = self.label("The Chinese University of Hong Kong",
                        color=TEXT_MUTED, size=27); c3.move_to([0, -1.95, 0])
        for m in (logo, c1, c2, c3):
            m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(c1.animate.set_opacity(1), c2.animate.set_opacity(1),
                    c3.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        self.wait_t(0.7)
        self.fade_out(logo, c1, c2, c3, run_time=0.9); self.end_beat()
