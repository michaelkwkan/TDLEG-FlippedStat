import pathlib, sys, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - a chart misleads by hiding its reference points
# (origin, spread/n, second scale, sole colour code, missing words,
# tiny group size); audit what it hides. Deck examples only;
# B12 origin-sliding variant EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T4_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.118, 'B02': 1.401, 'B03': 0.977, 'B04': 0.936, 'B05': 1.233, 'B06': 1.03, 'B07': 1.215, 'B08': 1.172, 'B09': 1.178, 'B10': 1.225, 'B11': 1.403, 'B12': 0.87, 'B13': 1.338}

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

        def cross_out(mob, color=CORAL, run_time=0.9):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=run_time,
                        rate_func=ease_out_cubic)
            return ln

        def polyline(pts, color, width=6):
            vm = VMobject(color=color, stroke_width=width)
            vm.set_points_as_corners(pts)
            return vm

        def vbar(x, base_y, height, color, width=1.1):
            bar = Rectangle(width=width, height=0.05, fill_color=color,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x, base_y + 0.025, 0]); self.add(bar)
            target = Rectangle(width=width, height=height, fill_color=color,
                               fill_opacity=0.9, stroke_width=0)
            target.move_to([x, base_y + height / 2, 0])
            self.play_t(bar.animate.become(target), run_time=1.25,
                        rate_func=ease_out_cubic)
            return bar

        def hbar(x0, y, length, color, height=0.54):
            bar = Rectangle(width=0.05, height=height, fill_color=color,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x0 + 0.025, y, 0]); self.add(bar)
            target = Rectangle(width=length, height=height, fill_color=color,
                               fill_opacity=0.9, stroke_width=0)
            target.move_to([x0 + length / 2, y, 0])
            self.play_t(bar.animate.become(target), run_time=1.1,
                        rate_func=ease_out_cubic)
            return bar

        def drop_tokens(specs, y_from=3.0):
            toks = []
            for spec in specs:
                txt, c, x, y = spec[:4]
                tok = self.token(txt, c, r=0.66,
                                 size=spec[4] if len(spec) > 4 else 15)
                tok.move_to([x, y_from, 0]); tok.target_pos = [x, y, 0]
                self.add(tok); toks.append(tok)
            self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                        for t in toks], lag_ratio=0.22),
                        run_time=2.5, rate_func=ease_out_bounce)
            return toks

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("What the Chart Hides", color=TEXT_LIGHT, size=48)
        title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.5 · Misleading and accessible charts",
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

        # B01 hook: truncated vs honest bars
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC")
        head = self.header("Four times taller?")
        base_y = -1.85
        items = []
        for x0, origin, heights, cols, cap in [
                (-4.55, "axis starts 81", [0.85, 3.4], [CORAL, CORAL], "looks 4×"),
                (1.85, "axis starts 0", [3.28, 3.4], [PASTEL_BLUE, PASTEL_GREEN],
                 "3 points")]:
            axis = Line([x0 - 1.15, base_y, 0], [x0 + 1.75, base_y, 0],
                        color=TEXT_MUTED, stroke_width=4)
            self.fade_in(axis, run_time=0.6); items.append(axis)
            for i, (h, c, val) in enumerate(zip(heights, cols, ["82%", "85%"])):
                bar = vbar(x0 - 0.55 + 1.35 * i, base_y, h, c)
                lab = self.label(val, color=c, size=25)
                lab.move_to([x0 - 0.55 + 1.35 * i, base_y + h + 0.38, 0])
                self.fade_in(lab, run_time=0.55)
                items += [bar, lab]
            olab = self.label(origin, color=TEXT_MUTED, size=22)
            olab.move_to([x0 + 0.25, base_y - 0.42, 0])
            self.fade_in(olab, run_time=0.6); items.append(olab)
            clab = self.label(cap, color=GOLD if x0 < 0 else PASTEL_GREEN,
                              size=26)
            self.slide_in(clab, [x0 + 0.25, 2.62, 0], run_time=0.9)
            items.append(clab)
        divider = DashedLine([-0.85, -2.1, 0], [-0.85, 2.3, 0],
                             color=TEXT_MUTED, stroke_width=3)
        self.fade_in(divider, run_time=0.7); items.append(divider)
        self.pulse([items[6]], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Strongest? Everybody?")
        toks = drop_tokens([("A 63.7", PASTEL_BLUE, -4.4, 1.55),
                            ("B 66.7", GOLD, -1.5, 1.55),
                            ("C 59.8", PASTEL_GREEN, 1.4, 1.55),
                            ("100% failed", CORAL, 4.5, 1.55, 11)])
        q1 = self.label("plainly strongest?", color=CYAN, size=24)
        self.slide_in(q1, [-1.5, 0.35, 0], run_time=0.9)
        q2 = self.label("how few students?", color=CORAL, size=24)
        self.slide_in(q2, [4.5, 0.35, 0], run_time=0.9)
        guesses = drop_tokens([("n = 1?", PASTEL_PURPLE, -3.4, -1.55),
                               ("n = 10?", PASTEL_BLUE, 0.0, -1.55),
                               ("n = 100?", GOLD, 3.4, -1.55)], y_from=-0.3)
        pause = self.label("pause · lock both guesses", color=GOLD, size=24)
        self.slide_in(pause, [0, -2.7, 0], run_time=0.9)
        self.sway(toks, run_time=2.2)
        self.stage, self.head, self.sign = VGroup(
            q1, q2, pause, *toks, *guesses), head, sign
        self.end_beat()

        # B03 formalise: origin slider + dot zoom + Celsius
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ORIGIN c")
        head = self.header("Length encodes value")
        items = []
        slider = Line([-6.1, 2.45, 0], [-1.7, 2.45, 0], color=TEXT_MUTED,
                      stroke_width=4)
        self.fade_in(slider, run_time=0.6)
        knob = Dot(radius=0.17, color=GOLD).move_to([-6.1, 2.45, 0])
        self.fade_in(knob, run_time=0.5)
        clab = self.label("c = 0", color=GOLD, size=23)
        clab.move_to([-3.9, 2.85, 0]); self.fade_in(clab, run_time=0.55)
        bars = []
        for y, length, c, nm in [(1.35, 4.55, PASTEL_BLUE, "Sec 1 · 82"),
                                 (0.35, 4.72, PASTEL_GREEN, "Sec 2 · 85")]:
            bar = hbar(-6.1, y, length, c, height=0.5)
            lab = self.label(nm, color=c, size=22)
            lab.move_to([-5.15, y + 0.52, 0]); self.fade_in(lab, run_time=0.5)
            bars.append(bar); items += [bar, lab]
        targets = []
        for y, length, c in [(1.35, 0.7, CORAL), (0.35, 2.8, CORAL)]:
            t = Rectangle(width=length, height=0.5, fill_color=c,
                          fill_opacity=0.9, stroke_width=0)
            t.move_to([-6.1 + length / 2, y, 0]); targets.append(t)
        self.play_t(knob.animate.move_to([-2.15, 2.45, 0]),
                    *[b.animate.become(t) for b, t in zip(bars, targets)],
                    run_time=2.6, rate_func=ease_in_out_sine)
        clab2 = self.label("c = 81", color=CORAL, size=23)
        clab2.move_to([-3.9, 2.85, 0])
        self.fade_out(clab, run_time=0.5); self.fade_in(clab2, run_time=0.55)
        formula = self.label("(85 − c) / (82 − c) = 4", color=CYAN, size=26)
        self.slide_in(formula, [-3.9, -0.75, 0], run_time=0.9)
        true = self.label("true ratio 1.037", color=PASTEL_GREEN, size=24)
        self.slide_in(true, [-3.9, -1.55, 0], run_time=0.9)
        items += [slider, knob, clab2, formula, true]
        # dot trend, labelled zoom
        xmap = lambda term: 1.15 + 1.35 * (term - 1)
        ymap = lambda z: -1.15 + 0.38 * (z - 80)
        ax = VGroup(Line([1.0, -1.15, 0], [5.75, -1.15, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([1.0, -1.15, 0], [1.0, 2.15, 0],
                         color=TEXT_MUTED, stroke_width=3))
        self.fade_in(ax, run_time=0.7)
        pts = [[xmap(t), ymap(z), 0] for t, z in
               zip(v["pass_trend"]["terms"], v["pass_trend"]["rates"])]
        line = polyline(pts, CYAN)
        self.play_t(Create(line), run_time=2.0, rate_func=ease_in_out_sine)
        ds = VGroup(*[Dot(radius=0.13, color=CYAN).move_to(p) for p in pts])
        ds.set_opacity(0); self.add(ds)
        self.play_t(ds.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        zoom = self.label("dots · axis 80–88, labelled", color=CYAN, size=22)
        self.slide_in(zoom, [3.4, 2.55, 0], run_time=0.9)
        ends = self.label("82% → 85%", color=TEXT_LIGHT, size=23)
        ends.move_to([3.4, -1.6, 0]); self.fade_in(ends, run_time=0.6)
        cel = self.label("°C as bars?", color=CORAL, size=23)
        cel.move_to([3.4, -2.35, 0]); self.fade_in(cel, run_time=0.6)
        ln = cross_out(cel)
        items += [ax, line, ds, zoom, ends, cel, ln]
        self.pulse([formula], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B04 points rain behind means
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC · n=15")
        head = self.header("Rain every student")
        ymap = lambda s: -2.0 + 0.065 * (s - 35)
        cols = [PASTEL_BLUE, GOLD, PASTEL_GREEN]
        items = []; mean_bars = []
        for i, name in enumerate("ABC"):
            x = -4.0 + 4.0 * i; mean = v["groups"][name]["mean"]
            bar = vbar(x, -2.0, ymap(mean) + 2.0, cols[i], width=1.7)
            mean_bars.append(bar)
            lab = self.label(f"{name} · mean {mean}", color=cols[i], size=23)
            lab.move_to([x, -2.5, 0]); self.fade_in(lab, run_time=0.55)
            items += [bar, lab]
        self.play_t(*[b.animate.set_opacity(0.14) for b in mean_bars],
                    run_time=1.0, rate_func=smooth)
        dots = []
        for i, name in enumerate("ABC"):
            x = -4.0 + 4.0 * i; g = v["groups"][name]
            for score, px in zip(g["scores"], g["plot_x"]):
                d = Dot(radius=0.115, color=cols[i])
                d.move_to([x + (px - (i + 1)) * 2.4, ymap(score) + 2.6, 0])
                d.target_pos = [x + (px - (i + 1)) * 2.4, ymap(score), 0]
                self.add(d); dots.append(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos)
                    for d in dots], lag_ratio=0.035),
                    run_time=3.4, rate_func=ease_out_bounce)
        items += dots
        for i, name in enumerate("ABC"):
            x = -4.0 + 4.0 * i; g = v["groups"][name]
            ml = Line([x - 0.85, ymap(g["mean"]), 0],
                      [x - 0.85, ymap(g["mean"]), 0], color=CORAL,
                      stroke_width=6)
            self.add(ml)
            self.play_t(ml.animate.become(
                Line([x - 0.85, ymap(g["mean"]), 0],
                     [x + 0.85, ymap(g["mean"]), 0], color=CORAL,
                     stroke_width=6)), run_time=0.9, rate_func=ease_out_cubic)
            sd = self.label(f"SD {g['sd_n_1']}", color=cols[i], size=23)
            sd.move_to([x, 2.62, 0]); self.fade_in(sd, run_time=0.55)
            items += [ml, sd]
        brace = Line([1.15, ymap(43), 0], [1.15, ymap(43), 0], color=CORAL,
                     stroke_width=5)
        self.add(brace)
        self.play_t(brace.animate.become(
            Line([1.15, ymap(43), 0], [1.15, ymap(85), 0], color=CORAL,
                 stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        blab = self.label("B: 43–85", color=CORAL, size=22)
        blab.move_to([1.95, ymap(64), 0]); self.fade_in(blab, run_time=0.55)
        items += [brace, blab]
        self.pulse([blab], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B05 identical means, different classes
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("TRANSFER")
        head = self.header("Twin bars, opposite classes")
        ymap = lambda s: -2.0 + 0.065 * (s - 30)
        items = []; bars = []
        for x, name, c in [(-3.4, "P", PASTEL_BLUE), (3.4, "Q", GOLD)]:
            bar = vbar(x, -2.0, ymap(62) + 2.0, c, width=1.9)
            bars.append(bar)
            lab = self.label(f"Class {name} · mean 62", color=c, size=24)
            lab.move_to([x, -2.55, 0]); self.fade_in(lab, run_time=0.55)
            items += [bar, lab]
        twin = self.label("identical bars", color=TEXT_MUTED, size=23)
        self.slide_in(twin, [0, 2.6, 0], run_time=0.9); items.append(twin)
        self.play_t(*[b.animate.set_opacity(0.13) for b in bars],
                    run_time=1.0, rate_func=smooth)
        dots = []
        for x, name, c in [(-3.4, "P", PASTEL_BLUE), (3.4, "Q", GOLD)]:
            for j, score in enumerate(v["classes_pq"][name]["scores"]):
                d = Dot(radius=0.16, color=c)
                dx = x + (-0.45 if j % 2 == 0 else 0.45)
                d.move_to([dx, ymap(score) + 2.4, 0])
                d.target_pos = [dx, ymap(score), 0]
                self.add(d); dots.append(d)
                lab = self.label(str(score), color=c, size=20)
                lab.move_to([dx + (0.55 if j % 2 else -0.55), ymap(score), 0])
                lab.set_opacity(0); self.add(lab); items.append(lab)
                d.lab = lab if score in (min(v["classes_pq"][name]["scores"]),
                                         max(v["classes_pq"][name]["scores"])) else None
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos)
                    for d in dots], lag_ratio=0.12),
                    run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[d.lab.animate.set_opacity(1) for d in dots if d.lab],
                    run_time=0.8, rate_func=smooth)
        items += dots
        mean_line = DashedLine([-5.2, ymap(62), 0], [5.2, ymap(62), 0],
                               color=CORAL, stroke_width=5)
        self.fade_in(mean_line, run_time=0.8)
        mlab = self.label("mean = median = 62", color=CORAL, size=23)
        mlab.move_to([0, ymap(62) + 0.42, 0]); self.fade_in(mlab, run_time=0.55)
        sd_p = self.label("SD 3.16 · extension", color=PASTEL_BLUE, size=23)
        self.slide_in(sd_p, [-3.4, 1.95, 0], run_time=0.9)
        sd_q = self.label("SD 16.32 · help both ends", color=GOLD, size=23)
        self.slide_in(sd_q, [2.75, 2.15, 0], run_time=0.9)
        items += [mean_line, mlab, sd_p, sd_q]
        self.pulse([mlab], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B06 dual axes stretch, then index
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("DUAL AXES")
        head = self.header("Two free knobs")
        xmap = lambda p: -5.0 + 2.05 * (p - 1)
        ymap = lambda z: -1.9 + 3.9 * (z - 88) / 76.0
        ax = VGroup(Line([-5.0, -1.9, 0], [3.6, -1.9, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([-5.0, -1.9, 0], [-5.0, 2.15, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([3.6, -1.9, 0], [3.6, 2.15, 0],
                         color=GOLD, stroke_width=3))
        self.fade_in(ax, run_time=0.7)
        items = [ax]
        a_pts = [[xmap(p), ymap(z), 0] for p, z in
                 zip(v["dual"]["periods"], v["dual"]["series_a"])]
        line_a = polyline(a_pts, PASTEL_BLUE)
        self.play_t(Create(line_a), run_time=2.2, rate_func=ease_in_out_sine)
        lab_a = self.label("A +46%", color=PASTEL_BLUE, size=24)
        lab_a.move_to([4.85, ymap(146), 0]); self.fade_in(lab_a, run_time=0.55)
        b_flat = [[xmap(p), -1.35 + 0.09 * (z - 50), 0] for p, z in
                  zip(v["dual"]["periods"], v["dual"]["series_b"])]
        line_b = polyline(b_flat, GOLD)
        self.play_t(Create(line_b), run_time=2.0, rate_func=ease_in_out_sine)
        lab_b = self.label("B +8%", color=GOLD, size=24)
        lab_b.move_to([4.85, -1.0, 0]); self.fade_in(lab_b, run_time=0.55)
        knobs = drop_tokens([("α −475", PASTEL_PURPLE, -4.3, 2.45),
                             ("β 11.5", PASTEL_PURPLE, -2.2, 2.45)],
                            y_from=3.1)
        items += [line_a, lab_a, line_b, lab_b] + knobs
        b_rescaled = [[xmap(p), ymap(z), 0] for p, z in
                      zip(v["dual"]["periods"], v["dual"]["rescaled_b"])]
        self.play_t(line_b.animate.become(polyline(b_rescaled, CORAL)),
                    lab_b.animate.move_to([4.85, ymap(146) - 0.55, 0]),
                    run_time=2.6, rate_func=ease_in_out_sine)
        glue = self.label("endpoints glued · wiggle ×11.5", color=CORAL,
                          size=23)
        self.slide_in(glue, [-0.7, -2.6, 0], run_time=0.9); items.append(glue)
        b_index = [[xmap(p), ymap(z), 0] for p, z in
                   zip(v["dual"]["periods"], v["dual"]["index_b"])]
        self.fade_out(glue, *knobs, run_time=0.8)
        self.play_t(line_b.animate.become(polyline(b_index, GOLD)),
                    lab_b.animate.move_to([4.85, ymap(108), 0]),
                    run_time=2.4, rate_func=ease_in_out_sine)
        idx = self.label("indexed · 146 vs 108 · one axis",
                         color=PASTEL_GREEN, size=24)
        self.slide_in(idx, [-0.7, -2.6, 0], run_time=0.9); items.append(idx)
        self.pulse([idx], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B07 colour + shape, greyscale drain
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ENCODE TWICE")
        head = self.header("Survive greyscale")
        xmap = lambda w: -4.9 + 2.0 * (w - 1)
        ymap = lambda s: -1.85 + 0.15 * (s - 52)
        ax = VGroup(Line([-4.9, -1.85, 0], [3.9, -1.85, 0],
                         color=TEXT_MUTED, stroke_width=3),
                    Line([-4.9, -1.85, 0], [-4.9, 2.1, 0],
                         color=TEXT_MUTED, stroke_width=3))
        self.fade_in(ax, run_time=0.7)
        items = [ax]
        a_pts = [[xmap(w), ymap(s), 0] for w, s in
                 zip(v["colour"]["weeks"], v["colour"]["group_a"])]
        b_pts = [[xmap(w), ymap(s), 0] for w, s in
                 zip(v["colour"]["weeks"], v["colour"]["group_b"])]
        line_a = polyline(a_pts, PASTEL_BLUE)
        self.play_t(Create(line_a), run_time=2.2, rate_func=ease_in_out_sine)
        dots_a = VGroup(*[Dot(radius=0.15, color=PASTEL_BLUE).move_to(p)
                          for p in a_pts])
        dots_a.set_opacity(0); self.add(dots_a)
        self.play_t(dots_a.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        line_b = DashedVMobject(polyline(b_pts, GOLD), num_dashes=26)
        self.play_t(Create(line_b), run_time=2.2, rate_func=ease_in_out_sine)
        sq_b = VGroup(*[Square(side_length=0.27, fill_color=GOLD,
                               fill_opacity=1, stroke_width=0).move_to(p)
                        for p in b_pts])
        sq_b.set_opacity(0); self.add(sq_b)
        self.play_t(sq_b.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        lab_a = self.label("A · circles", color=PASTEL_BLUE, size=24)
        lab_a.move_to([5.35, ymap(68), 0]); self.fade_in(lab_a, run_time=0.55)
        lab_b = self.label("B · squares", color=GOLD, size=24)
        lab_b.move_to([5.35, ymap(60), 0]); self.fade_in(lab_b, run_time=0.55)
        items += [line_a, dots_a, line_b, sq_b, lab_a, lab_b]
        grey_a = polyline(a_pts, "#c9ced6"); grey_b = DashedVMobject(
            polyline(b_pts, "#7d8590"), num_dashes=26)
        self.play_t(line_a.animate.become(grey_a),
                    line_b.animate.become(grey_b),
                    *[d.animate.set_color("#c9ced6") for d in dots_a],
                    *[s.animate.set_fill("#7d8590") for s in sq_b],
                    lab_a.animate.set_color("#c9ced6"),
                    lab_b.animate.set_color("#9aa3ad"),
                    run_time=2.4, rate_func=ease_in_out_sine)
        lum = self.label("luminance 0.156 vs 0.200 · lightness differs",
                         color=CYAN, size=23)
        self.slide_in(lum, [-0.5, -2.6, 0], run_time=0.9); items.append(lum)
        test = self.label("greyscale test passed", color=PASTEL_GREEN, size=24)
        self.slide_in(test, [-0.5, 2.6, 0], run_time=0.9); items.append(test)
        self.pulse([test], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B08 alt text rebuilds the chart in words
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SYNTHETIC · 200")
        head = self.header("Words rebuild the picture")
        items = []
        cols = [PASTEL_BLUE, CYAN, GOLD, PASTEL_GREEN, PASTEL_PURPLE]
        for i, (reason, share, c) in enumerate(zip(
                v["alt_reasons"]["reasons"], v["alt_reasons"]["shares"], cols)):
            y = 1.95 - 0.72 * i
            lab = self.label(reason, color=TEXT_LIGHT, size=22)
            lab.move_to([-2.05 - lab.width / 2, y, 0])
            self.fade_in(lab, run_time=0.5)
            bar = hbar(-1.85, y, share * 0.165, c, height=0.46)
            val = self.label(f"{share:.0f}%", color=c, size=23)
            val.move_to([-1.85 + share * 0.165 + 0.55, y, 0])
            self.fade_in(val, run_time=0.5)
            items += [lab, bar, val]
        bad = self.label("“Chart of reasons.”", color=CORAL, size=24)
        bad.move_to([4.3, -1.25, 0]); self.fade_in(bad, run_time=0.65)
        ln = cross_out(bad); items += [bad, ln]
        toks = drop_tokens([("type", PASTEL_BLUE, -4.9, -2.05),
                            ("quantity", CYAN, -1.65, -2.05),
                            ("takeaway", GOLD, 1.65, -2.05),
                            ("key values", PASTEL_GREEN, 4.9, -2.05)],
                           y_from=-1.45)
        items += toks
        self.sway(toks, run_time=2.0)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B09 small-group suppression
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SMALL GROUPS")
        head = self.header("One student, 100%")
        items = []; med_bar = None
        order = [v["faculty"][0], v["faculty"][1], v["faculty"][2]]
        cols = [PASTEL_BLUE, CYAN, CORAL]
        for i, (f, c) in enumerate(zip(order, cols)):
            y = 1.75 - 1.05 * i
            lab = self.label(f"{f['faculty']} · n={f['n']}",
                             color=TEXT_LIGHT, size=23)
            lab.move_to([-2.35 - lab.width / 2, y, 0])
            self.fade_in(lab, run_time=0.5)
            bar = hbar(-2.15, y, max(f["rate_pct"] * 0.052, 0.3), c,
                       height=0.58)
            val = self.label(f"{f['rate_pct']:.1f}% failed", color=c, size=23)
            val.move_to([-2.15 + max(f["rate_pct"] * 0.052, 0.3) + 0.18 + val.width / 2, y, 0])
            self.fade_in(val, run_time=0.5)
            items += [lab, bar, val]
            if f["faculty"] == "Medicine":
                med_bar = bar
        grey = Rectangle(width=5.2, height=0.58, fill_color="#7d8590",
                         fill_opacity=0.85, stroke_width=0)
        grey.move_to([-2.15 + 2.6, -0.35, 0])
        self.play_t(med_bar.animate.become(grey), run_time=1.4,
                    rate_func=ease_in_out_sine)
        stamp = self.label("DO NOT PUBLISH", color=CORAL, size=27)
        stamp.move_to([0.45, -0.35, 0]); stamp.set_opacity(0); self.add(stamp)
        self.play_t(stamp.animate.set_opacity(1).scale(1.12), run_time=1.1,
                    rate_func=ease_out_bounce)
        items.append(stamp)
        toks = drop_tokens([("100/n", CORAL, -4.6, -2.15),
                            ("SE 0.0", GOLD, -1.55, -2.15),
                            ("suppress", PASTEL_GREEN, 1.75, -2.15),
                            ("privacy", PASTEL_PURPLE, 4.85, -2.15)],
                           y_from=-1.55)
        items += toks
        note = self.label("complementary suppression too", color=TEXT_MUTED,
                          size=21)
        self.slide_in(note, [0, 2.68, 0], run_time=0.9); items.append(note)
        self.pulse([stamp], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B10 workflow simulated generic
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("SIMULATED · GENERIC")
        head = self.header("Name origin, n, method")
        win = self.window("generic chat · simulated", -3.55, 0.15, w=6.3,
                          h=4.5, color=PASTEL_PURPLE)
        self.fade_in(win, run_time=0.8)
        lines = self.type_lines(["files + axis origin 81",
                                 "group sizes + denominator",
                                 "SD denominator stated",
                                 "synthetic scope named"],
                                x=-6.35, y=1.55, size=23, run_time=1.0, dy=0.72)
        con = self.window("script console · simulated", 3.55, 0.15, w=6.3,
                          h=4.5, color=CYAN)
        self.fade_in(con, run_time=0.8)
        out = self.type_lines(["true ratio: 1.037",
                               "visible ratio, axis from 81: 4.0",
                               "B sd (ddof=1): 10.6",
                               "B growth: 8.000000000000007"],
                              x=0.75, y=1.55, size=19, run_time=1.0, dy=0.72)
        ln = cross_out(out[3])
        fix = self.label("report 8%", color=PASTEL_GREEN, size=24)
        self.slide_in(fix, [3.9, -1.55, 0], run_time=0.9)
        seal = self.seal([5.9, -2.35, 0], r=0.42); self.fade_in(seal, run_time=0.8)
        warn = self.label("defaults interrogated", color=GOLD, size=24)
        self.slide_in(warn, [-1.6, -2.75, 0], run_time=0.9)
        self.pulse([seal], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(
            win, con, seal, warn, fix, ln, *lines, *out), head, sign
        self.end_beat()

        # B11 audit CROSS
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("ILLUSTRATIVE CLAIM")
        head = self.header("Confident, yet wrong")
        card = RoundedRectangle(corner_radius=0.25, width=7.6, height=3.7,
                                fill_color=SURFACE, fill_opacity=0.65,
                                stroke_color=PASTEL_PURPLE, stroke_width=3)
        card.move_to([-2.55, 0.55, 0]); self.fade_in(card, run_time=0.8)
        claims = []
        for txt, y in [("“pass rate 4×”", 1.75),
                       ("“B clearly best”", 0.95),
                       ("“Medicine all fail”", 0.15),
                       ("“crossing proves interaction”", -0.65)]:
            c = self.label(txt, color=TEXT_LIGHT, size=25)
            c.move_to([-2.55, y, 0]); self.fade_in(c, run_time=0.65)
            claims.append(c)
        rail = []
        for i, ch in enumerate("CROSS"):
            tok = self.token(ch, PASTEL_BLUE, r=0.36, size=22)
            tok.move_to([4.35, 2.15 - 0.92 * i, 0]); tok.set_opacity(0.35)
            self.add(tok); rail.append(tok)
            self.play_t(tok.animate.set_opacity(1), run_time=0.6,
                        rate_func=smooth)
        # all four claims crossed in turn; 4 x 0.45 keeps the beat
        # timing of the previous 2 x 0.9 (no narration shift)
        lns = [cross_out(c, run_time=0.45) for c in claims]
        fix = self.label("1.037 · SD 10.6 · n=1 suppressed",
                         color=PASTEL_GREEN, size=23)
        self.slide_in(fix, [-2.9, -2.05, 0], run_time=0.9)
        scope = self.label("index 146 vs 108 · synthetic", color=GOLD, size=23)
        self.slide_in(scope, [-2.9, -2.7, 0], run_time=0.9)
        self.pulse(rail, run_time=1.3)
        self.stage, self.head, self.sign = VGroup(
            card, fix, scope, *claims, *rail, *lns), head, sign
        self.end_beat()

        # B12 extension unanswered: slide origin toward 82
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("UNANSWERED")
        head = self.header("Slide c toward 82?")
        items = []
        slider = Line([-5.6, 2.45, 0], [-0.6, 2.45, 0], color=TEXT_MUTED,
                      stroke_width=4)
        self.fade_in(slider, run_time=0.6)
        knob = Dot(radius=0.17, color=GOLD).move_to([-4.6, 2.45, 0])
        self.fade_in(knob, run_time=0.5)
        c81 = self.label("c = 81", color=GOLD, size=22)
        c81.move_to([-4.6, 2.08, 0]); self.fade_in(c81, run_time=0.5)
        c82 = self.label("c → 82", color=CORAL, size=22)
        c82.move_to([-0.7, 2.08, 0]); self.fade_in(c82, run_time=0.5)
        base_y = -1.85
        axis = Line([-5.9, base_y, 0], [-0.3, base_y, 0], color=TEXT_MUTED,
                    stroke_width=4)
        self.fade_in(axis, run_time=0.6)
        bar1 = vbar(-4.7, base_y, 0.85, CORAL)
        bar2 = vbar(-2.4, base_y, 3.4, CORAL)
        lab1 = self.label("82%", color=CORAL, size=24)
        lab1.move_to([-4.7, base_y + 1.25, 0]); self.fade_in(lab1, run_time=0.5)
        lab2 = self.label("85%", color=CORAL, size=24)
        lab2.move_to([-2.4, base_y + 3.8, 0]); self.fade_in(lab2, run_time=0.5)
        items += [slider, knob, c81, c82, axis, bar1, bar2, lab1, lab2]
        shrink = Rectangle(width=1.1, height=0.16, fill_color=CORAL,
                           fill_opacity=0.9, stroke_width=0)
        shrink.move_to([-4.7, base_y + 0.08, 0])
        self.play_t(knob.animate.move_to([-0.85, 2.45, 0]),
                    bar1.animate.become(shrink),
                    lab1.animate.move_to([-4.7, base_y + 0.55, 0]),
                    run_time=3.0, rate_func=ease_in_out_sine)
        q = self.token("ratio → ?", PASTEL_PURPLE, r=0.85, size=16)
        q.move_to([3.6, 3.0, 0]); self.add(q)
        self.play_t(q.animate.move_to([3.6, 1.7, 0]), run_time=1.3,
                    rate_func=ease_out_bounce)
        toks = drop_tokens([("behaviour?", PASTEL_BLUE, 1.9, -0.6),
                            ("limit?", CORAL, 3.9, -0.6),
                            ("encoding?", PASTEL_GREEN, 5.7, -0.6)],
                           y_from=0.6)
        note = self.label("values untouched · gap still 3 points",
                          color=TEXT_MUTED, size=22)
        self.slide_in(note, [-3.1, -2.6, 0], run_time=0.9)
        items += [q, note] + toks
        self.sway(toks, run_time=2.2)
        self.pulse([q], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(*items), head, sign
        self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.9)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Audit the hiding places")
        toks = drop_tokens([("zero", PASTEL_BLUE, -5.0, 1.55),
                            ("points", CYAN, -3.0, 1.55),
                            ("scale", GOLD, -1.0, 1.55),
                            ("labels", PASTEL_GREEN, 1.0, 1.55),
                            ("words", PASTEL_PURPLE, 3.0, 1.55),
                            ("n", CORAL, 5.0, 1.55)])
        line1 = self.label("Audit what it hides.", color=TEXT_LIGHT, size=37)
        line1.move_to([0, 0.35, 0])
        line2 = self.label("Digits right ≠ story honest.", color=CYAN, size=33)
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
        self.stage, self.head, self.sign = VGroup(
            line1, line2, rule, *toks), head, sign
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
