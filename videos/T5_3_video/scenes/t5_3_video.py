import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - same number, three warrants; axioms are shared grammar
# forcing assignments into one whole, complement = exact remaining piece.
# Deck examples only; B13 EXTENSION unanswered. Synthetic/illustrative labelled.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_3_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.91, 'B02': 1.99, 'B03': 1.21, 'B04': 1.38,
                   'B05': 1.60, 'B06': 1.00, 'B07': 1.58, 'B08': 2.01,
                   'B09': 1.65, 'B10': 2.34, 'B11': 1.72, 'B12': 2.41,
                   'B13': 1.84, 'B14': 2.02}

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

    def construct(self):
        v = self.values
        COIN = v["coin"]; CAL = v["calibration"]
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
        def drop(specs, y_from=3.0, r=0.62):
            toks = []
            for txt, c, x, y in specs:
                tok = self.token(txt, c, r=r, size=16)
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
        def unit_bar(y=0.4, x0=-5.5, width=11.0):
            """Outline of the probability whole, 0 at left, 1 at right."""
            box = Rectangle(width=width, height=0.95, fill_color=SURFACE,
                            fill_opacity=0.45, stroke_color=TEXT_MUTED,
                            stroke_width=3)
            box.move_to([x0 + width / 2, y, 0])
            lo = self.label("0", color=TEXT_MUTED, size=24)
            lo.move_to([x0, y - 0.85, 0])
            hi = self.label("1", color=TEXT_MUTED, size=24)
            hi.move_to([x0 + width, y - 0.85, 0])
            whole = self.label("whole space S = 1", color=TEXT_MUTED, size=22)
            whole.move_to([x0 + width / 2, y + 0.85, 0])
            g = VGroup(box, lo, hi, whole)
            self.fade_in(g)
            return g
        def segment(frac, color, y=0.4, x0=-5.5, width=11.0, label=None,
                    grow=True, grow_time=1.2, label_time=0.65):
            w = max(frac * width, 0.04)
            rect = Rectangle(width=0.04 if grow else w, height=0.95,
                             fill_color=color, fill_opacity=0.9,
                             stroke_width=0)
            rect.move_to([x0 + (0.02 if grow else w / 2), y, 0])
            self.add(rect)
            if grow:
                target = Rectangle(width=w, height=0.95, fill_color=color,
                                   fill_opacity=0.9, stroke_width=0)
                target.move_to([x0 + w / 2, y, 0])
                self.play_t(rect.animate.become(target), run_time=grow_time,
                            rate_func=ease_out_cubic)
            parts = [rect]
            if label:
                lab = self.label(label, color=INK_DARK, size=24)
                if lab.width > w - 0.2: lab.scale((w - 0.2) / lab.width)
                lab.move_to([x0 + w / 2, y, 0]); self.fade_in(lab, run_time=label_time)
                parts.append(lab)
            return VGroup(*parts)

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("One Number, Three Warrants", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.3 · Interpretations and axioms", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: three identical 30% bars, unlike warrants
        self.start_beat(beat["B01"])
        sign = self.signpost("SAME NUMBER")
        head = self.header("Thirty percent, three claims")
        cards = []
        specs = [("tomorrow's rain", CYAN, "once"),
                 ("wheel spins → red", PASTEL_GREEN, "rerun"),
                 ("proposal passes", PASTEL_PURPLE, "belief")]
        for i, (name, col, tag) in enumerate(specs):
            x = -4.3 + 4.3 * i
            outline = Rectangle(width=3.4, height=0.8, fill_color=SURFACE,
                                fill_opacity=0.5, stroke_color=TEXT_MUTED,
                                stroke_width=3)
            outline.move_to([x, 0.55, 0]); self.add(outline)
            fill = Rectangle(width=0.04, height=0.8, fill_color=col,
                             fill_opacity=0.92, stroke_width=0)
            fill.move_to([x - 1.68, 0.55, 0]); self.add(fill)
            target = Rectangle(width=0.30 * 3.4, height=0.8, fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x - 1.7 + 0.15 * 3.4, 0.55, 0])
            pct = self.label("30%", color=col, size=40)
            pct.move_to([x, 1.75, 0]); pct.set_opacity(0); self.add(pct)
            lab = self.label(name, color=TEXT_LIGHT, size=24)
            lab.move_to([x, -0.25, 0]); lab.set_opacity(0); self.add(lab)
            cards.append((fill, target, pct, lab, tag, x, col))
        self.play_t(LaggedStart(*[c[0].animate.become(c[1]) for c in cards],
                    lag_ratio=0.25), run_time=1.8, rate_func=ease_out_cubic)
        self.play_t(LaggedStart(*[c[2].animate.set_opacity(1) for c in cards] +
                    [c[3].animate.set_opacity(1) for c in cards],
                    lag_ratio=0.15), run_time=1.4, rate_func=smooth)
        toks = drop([(c[4], c[6], c[5], -1.65) for c in cards], y_from=-0.8, r=0.58)
        note = self.label("identical arithmetic · unlike evidence",
                          color=GOLD, size=25)
        self.slide_in(note, [0, -2.65, 0])
        self.sway(toks, run_time=1.4)
        self.stage, self.head, self.sign = VGroup(note, *toks,
            *[c[0] for c in cards], *[c[2] for c in cards],
            *[c[3] for c in cards]), head, sign
        self.end_beat()

        # B02 predict: 32/50 continuing to 1000
        self.start_beat(beat["B02"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("PREDICT FIRST")
        head = self.header("64% early — where at 1,000?")
        coin_toks = []
        for i in range(20):
            is_head = i < 13  # 13/20 visual echo; label carries exact 32/50
            tok = self.token("H" if is_head else "T",
                             GOLD if is_head else PASTEL_BLUE, r=0.34, size=18)
            x = -4.5 + (i % 10) * 1.0; y = 1.95 - (i // 10) * 0.85
            tok.move_to([x, y + 1.3, 0]); tok.target_pos = [x, y, 0]
            self.add(tok); coin_toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in coin_toks], lag_ratio=0.05),
                    run_time=1.9, rate_func=ease_out_bounce)
        exact = self.label("seeded run: 32 heads of 50 = 64%",
                           color=GOLD, size=27)
        self.slide_in(exact, [0, 0.05, 0])
        opts = drop([("exactly 50% ?", CYAN, -4.0, -1.45),
                     ("near 50% ?", PASTEL_GREEN, 0, -1.45),
                     ("near 64% ?", CORAL, 4.0, -1.45)], y_from=-0.55, r=0.68)
        pause = self.label("pause · lock a choice", color=GOLD, size=24)
        self.slide_in(pause, [0, -2.65, 0])
        self.sway(opts, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(exact, pause, *coin_toks,
                                                  *opts), head, sign
        self.end_beat()

        # B03 three warrants, stage acts
        self.start_beat(beat["B03"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("THREE WARRANTS")
        head = self.header("Symmetry · repetition · belief")
        # act 1: symmetry die slices
        die = []
        for i in range(6):
            x = -4.75 + i * 1.9
            face = RoundedRectangle(corner_radius=0.16, width=1.55, height=1.55,
                                    fill_color=CYAN if i == 5 else SURFACE,
                                    fill_opacity=0.9, stroke_color=CYAN,
                                    stroke_width=3)
            face.move_to([x, 1.15, 0]); face.set_opacity(0); self.add(face)
            num = self.label(str(i + 1), color=INK_DARK if i == 5 else TEXT_LIGHT,
                             size=30)
            num.move_to([x, 1.15, 0]); num.set_opacity(0); self.add(num)
            die += [face, num]
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in die],
                    lag_ratio=0.08), run_time=1.6, rate_func=ease_out_bounce)
        sym = self.label("symmetry: favourable ÷ all equally likely",
                         color=CYAN, size=26)
        self.slide_in(sym, [0, -0.35, 0])
        self.pulse(die[10:12], run_time=0.9)
        self.fade_out(sym, *die, run_time=0.6)
        # act 2: repetition curve settling
        axis = Line([-5.6, -1.55, 0], [5.6, -1.55, 0], color=TEXT_MUTED,
                    stroke_width=3)
        self.fade_in(axis)
        def cy(prop): return -1.55 + (prop - 0.38) / 0.34 * 3.1
        fair = DashedLine([-5.6, cy(0.5), 0], [5.6, cy(0.5), 0], color=CORAL,
                          stroke_width=3)
        self.fade_in(fair)
        fl = self.label("fair 0.5", color=CORAL, size=21)
        fl.move_to([-4.9, cy(0.5) + 0.32, 0]); self.fade_in(fl)
        pts = COIN["points"]
        coords = [[-5.2 + i * (10.4 / (len(pts) - 1)), cy(p[2]), 0]
                  for i, p in enumerate(pts)]
        curve = VMobject(color=PASTEL_GREEN, stroke_width=5)
        curve.set_points_smoothly([coords[0]] * 2)
        self.add(curve)
        full = VMobject(color=PASTEL_GREEN, stroke_width=5)
        full.set_points_smoothly(coords)
        self.play_t(curve.animate.become(full), run_time=2.2,
                    rate_func=ease_in_out_sine)
        dots = []
        for idx, txt in ((3, "32/50 · 64%"), (13, "527/1000 · 52.7%")):
            d = Dot(radius=0.13, color=GOLD).move_to(coords[idx])
            lab = self.label(txt, color=GOLD, size=23)
            lab.move_to([coords[idx][0] + (0.4 if idx == 3 else -1.05),
                         coords[idx][1] + 0.45, 0])
            self.fade_in(VGroup(d, lab)); dots += [d, lab]
        rep = self.label("repetition: settles, never promises exact",
                         color=PASTEL_GREEN, size=26)
        self.slide_in(rep, [0, -2.35, 0])
        self.sway(dots, run_time=1.0)
        self.fade_out(axis, fair, fl, curve, rep, *dots, run_time=0.6)
        # act 3: belief, one calendar day
        cal = RoundedRectangle(corner_radius=0.2, width=3.2, height=2.6,
                               fill_color=SURFACE, fill_opacity=0.7,
                               stroke_color=PASTEL_PURPLE, stroke_width=4)
        cal.move_to([0, 0.85, 0])
        cal_top = Rectangle(width=3.2, height=0.6, fill_color=PASTEL_PURPLE,
                            fill_opacity=0.9, stroke_width=0)
        cal_top.move_to([0, 1.85, 0])
        cal_lab = self.label("tomorrow", color=TEXT_LIGHT, size=30)
        cal_lab.move_to([0, 0.85, 0])
        cal_pct = self.label("30% belief", color=PASTEL_PURPLE, size=28)
        cal_pct.move_to([0, 0.1, 0])
        self.fade_in(VGroup(cal, cal_top, cal_lab, cal_pct))
        bel = self.label("belief: one day · current information",
                         color=PASTEL_PURPLE, size=26)
        self.slide_in(bel, [0, -1.35, 0])
        self.sway([cal, cal_top, cal_lab, cal_pct], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(cal, cal_top, cal_lab,
                                                  cal_pct, bel), head, sign
        self.end_beat()

        # B04 calibration bars
        self.start_beat(beat["B04"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SYNTHETIC RECORDS")
        head = self.header("Calibration: many forecasts")
        base_y = -1.9
        axis = Line([-5.6, base_y, 0], [5.6, base_y, 0], color=TEXT_MUTED,
                    stroke_width=3)
        self.fade_in(axis)
        def bar(x, prop, color):
            h = prop / 0.42 * 3.4
            rect = Rectangle(width=1.7, height=0.05, fill_color=color,
                             fill_opacity=0.92, stroke_width=0)
            rect.move_to([x, base_y + 0.025, 0]); self.add(rect)
            target = Rectangle(width=1.7, height=h, fill_color=color,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x, base_y + h / 2, 0])
            self.play_t(rect.animate.become(target), run_time=1.3,
                        rate_func=ease_out_cubic)
            return rect, h
        fbar, fh = bar(-2.4, CAL["forecast"], PASTEL_PURPLE)
        flab = self.label("forecast 0.30", color=PASTEL_PURPLE, size=25)
        flab.move_to([-2.4, base_y + fh + 0.35, 0]); self.fade_in(flab)
        obar, oh = bar(2.4, CAL["obs1"], CYAN)
        olab = self.label("observed 28/100 = 0.28", color=CYAN, size=25)
        olab.move_to([2.4, base_y + oh + 0.35, 0]); self.fade_in(olab)
        self.sway([fbar, obar], run_time=1.1, dy=0.04)
        # morph observed to Hong Kong record 54/200
        h2 = CAL["obs2"] / 0.42 * 3.4
        target = Rectangle(width=1.7, height=h2, fill_color=CYAN,
                           fill_opacity=0.92, stroke_width=0)
        target.move_to([2.4, base_y + h2 / 2, 0])
        olab2 = self.label("observed 54/200 = 0.27", color=CYAN, size=25)
        olab2.move_to([2.4, base_y + h2 + 0.35, 0]); olab2.set_opacity(0)
        self.add(olab2)
        self.play_t(obar.animate.become(target), olab.animate.set_opacity(0),
                    olab2.animate.set_opacity(1), run_time=1.3,
                    rate_func=ease_out_cubic)
        self.remove(olab)
        seal = self.seal([-4.9, 1.15, 0]); self.fade_in(seal)
        cons = self.label("consistency", color=PASTEL_GREEN, size=24)
        cons.move_to([-4.9, 0.45, 0]); self.fade_in(cons)
        proof = self.chip("proof", CORAL, w=1.9, h=0.7, size=25)
        place(proof, 4.9, 1.15); ln = cross_out(proof)
        note = self.label("not rain for 30% of a day", color=GOLD, size=24)
        self.slide_in(note, [0, -2.6, 0])
        self.sway([seal, cons, proof], run_time=1.2)
        self.stage, self.head, self.sign = VGroup(axis, fbar, flab, obar,
            olab2, seal, cons, proof, ln, note), head, sign
        self.end_beat()

        # B05 axioms: unit bar grammar
        self.start_beat(beat["B05"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SHARED GRAMMAR")
        head = self.header("Three rules police every warrant")
        whole = unit_bar(y=0.75)
        seg_a = segment(0.30, CYAN, y=0.75, label="A · 0.30")
        seg_c = segment(0.70, PASTEL_PURPLE, y=0.75, x0=-5.5 + 0.30 * 11.0,
                        label="Aᶜ · 0.70")
        toks = drop([("≥ 0", PASTEL_GREEN, -4.4, -1.55),
                     ("S = 1", GOLD, -1.5, -1.55),
                     ("disjoint add", CYAN, 1.5, -1.55),
                     ("∅ = 0", PASTEL_PURPLE, 4.4, -1.55)], y_from=-0.55, r=0.6)
        note = self.label("larger event ⇒ never smaller probability",
                          color=TEXT_LIGHT, size=25)
        self.slide_in(note, [0, -2.65, 0])
        self.pulse([seg_a, seg_c], run_time=1.1, factor=1.03)
        self.sway(toks, run_time=1.2)
        self.stage, self.head, self.sign = VGroup(whole, seg_a, seg_c, note,
                                                  *toks), head, sign
        self.end_beat()

        # B06 assignments fill or overflow; dice containment
        self.start_beat(beat["B06"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("AXIOM CHECK")
        head = self.header("Fill the bar — or overflow it")
        whole = unit_bar(y=1.55, x0=-5.5, width=9.0)
        segs = []
        x = -5.5
        for i, p in enumerate(v["assignments"]["loaded_die"]):
            segs.append(segment(p, CYAN if i < 5 else GOLD, y=1.55, x0=x,
                                width=9.0, label=f"{p:.1f}", grow_time=0.55, label_time=0.3))
            x += p * 9.0
        valid = self.label("loaded die: 5×0.1 + 0.5 = 1.0 · valid",
                           color=PASTEL_GREEN, size=26)
        self.slide_in(valid, [0, 0.15, 0])
        self.sway(segs, run_time=0.9, dy=0.03)
        self.fade_out(valid, *segs, run_time=0.55)
        segs2 = []
        x = -5.5
        for p in v["assignments"]["four_quotes"]:
            segs2.append(segment(p, CORAL, y=1.55, x0=x, width=9.0, label="0.3", grow_time=0.55, label_time=0.3))
            x += p * 9.0
        over = self.label("four exhaustive 0.3 quotes = 1.2 · invalid",
                          color=CORAL, size=26)
        self.slide_in(over, [0.6, 0.15, 0])
        self.pulse(segs2[-1:], run_time=0.9, factor=1.06)
        dice = self.label("dice: total ≥ 10 is 6/36 · contains total = 12, 1/36",
                          color=GOLD, size=25)
        self.slide_in(dice, [0, -1.15, 0])
        cells = []
        for i in range(6):
            cell = self.token("12" if i == 5 else "≥10",
                              GOLD if i == 5 else CYAN, r=0.42, size=16)
            cell.move_to([-3.75 + i * 1.5, -2.15, 0]); cell.set_opacity(0)
            self.add(cell); cells.append(cell)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1) for c in cells],
                    lag_ratio=0.12), run_time=1.3, rate_func=ease_out_bounce)
        self.sway(cells, run_time=1.0)
        self.stage, self.head, self.sign = VGroup(whole, over, dice, *segs2,
                                                  *cells), head, sign
        self.end_beat()

        # B07 Dutch book tickets
        self.start_beat(beat["B07"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("COHERENT BELIEF")
        head = self.header("Two quotes, one certain loss")
        t1 = self.chip("rain ticket · 0.6", CYAN, w=4.4, h=1.0, size=27)
        place(t1, -3.2, 1.75)
        t2 = self.chip("dry ticket · 0.6", PASTEL_PURPLE, w=4.4, h=1.0, size=27)
        place(t2, 3.2, 1.75)
        two = self.label("two-sided quotes: buy or sell either",
                         color=TEXT_MUTED, size=23)
        self.slide_in(two, [0, 0.85, 0])
        pay = self.label("you pay 0.6 + 0.6 = 1.2", color=CORAL, size=32)
        self.slide_in(pay, [-2.9, -0.35, 0])
        recv = self.label("you receive exactly 1", color=PASTEL_GREEN, size=32)
        self.slide_in(recv, [3.1, -0.35, 0])
        loss = drop([("loss 0.2\ncertain", CORAL, 0, -1.85)], y_from=-0.9, r=0.72)
        self.pulse(loss, run_time=1.1)
        self.sway([t1, t2], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(t1, t2, two, pay, recv,
                                                  *loss), head, sign
        self.end_beat()

        # B08 complement: seven sequences vs TTT
        self.start_beat(beat["B08"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("COMPLEMENT")
        head = self.header("Hunt for none")
        seq_toks = []
        for i, s in enumerate(v["coins3"]["sequences"]):
            is_none = s == "TTT"
            tok = self.chip(s, CORAL if is_none else PASTEL_GREEN,
                            w=2.2, h=0.85, size=28)
            x = -4.85 + (i % 4) * 3.25; y = 1.95 - (i // 4) * 1.25
            tok.move_to([x, y + 1.2, 0]); tok.target_pos = [x, y, 0]
            self.add(tok); seq_toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                    for t in seq_toks], lag_ratio=0.09),
                    run_time=2.0, rate_func=ease_out_bounce)
        gather = self.label("7 contain a head", color=PASTEL_GREEN, size=26)
        self.slide_in(gather, [-2.6, -0.55, 0])
        none_lab = self.label("1 contains none: TTT", color=CORAL, size=26)
        self.slide_in(none_lab, [3.4, -0.55, 0])
        self.pulse(seq_toks[-1:], run_time=0.9)
        eq = self.label("P(one head or more) = 1 − 1/8 = 7/8 = 0.875",
                        color=GOLD, size=30)
        self.slide_in(eq, [0, -1.75, 0])
        self.sway(seq_toks[:7], run_time=1.1, dy=0.04)
        self.stage, self.head, self.sign = VGroup(gather, none_lab, eq,
                                                  *seq_toks), head, sign
        self.end_beat()

        # B09 reliability transfer + scope
        self.start_beat(beat["B09"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SYNTHETIC · TRANSFER")
        head = self.header("Exact conversion, uncertain trust")
        whole = unit_bar(y=1.35)
        seg_ok = segment(0.94, PASTEL_GREEN, y=1.35, label="no failure · 0.94")
        seg_bad = segment(0.06, CORAL, y=1.35, x0=-5.5 + 0.94 * 11.0)
        bad_lab = self.label("≥1 failure · 0.06", color=CORAL, size=25)
        self.slide_in(bad_lab, [3.6, 0.05, 0])
        eq = self.label("1 − 0.94 = 0.06", color=GOLD, size=30)
        self.slide_in(eq, [-3.4, 0.05, 0])
        toks = drop([("tested ?", CYAN, -4.8, -1.55),
                     ("simulated ?", PASTEL_BLUE, -1.6, -1.55),
                     ("judged ?", PASTEL_PURPLE, 1.6, -1.55),
                     ("conditions ?", GOLD, 4.8, -1.55)], y_from=-0.7, r=0.6)
        note = self.label("clustering? · arithmetic ≠ evidence",
                          color=CORAL, size=24)
        self.slide_in(note, [0, -2.65, 0])
        self.sway(toks, run_time=1.2)
        self.stage, self.head, self.sign = VGroup(whole, seg_ok, seg_bad,
            bad_lab, eq, note, *toks), head, sign
        self.end_beat()

        # B10 traps: each warrant misleads
        self.start_beat(beat["B10"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("WARRANT TRAPS")
        head = self.header("Name evidence before calculating")
        # dice totals unequal bars (counts 1..6..1 of 36)
        counts = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        base_y = -0.55; bars = []; anims = []
        axis = Line([-6.1, base_y, 0], [6.1, base_y, 0], color=TEXT_MUTED,
                    stroke_width=3)
        self.fade_in(axis)
        for i, c in enumerate(counts):
            x = -5.25 + i * 1.05; h = c / 6 * 2.2
            bar = Rectangle(width=0.82, height=0.05, fill_color=CYAN,
                            fill_opacity=0.92, stroke_width=0)
            bar.move_to([x, base_y + 0.025, 0]); self.add(bar)
            target = Rectangle(width=0.82, height=h, fill_color=CYAN,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x, base_y + h / 2, 0])
            anims.append(bar.animate.become(target)); bars.append(bar)
            lab = self.label(str(i + 2), color=TEXT_MUTED, size=19)
            lab.move_to([x, base_y - 0.32, 0]); self.add(lab); bars.append(lab)
        self.play_t(LaggedStart(*anims, lag_ratio=0.07), run_time=1.9,
                    rate_func=ease_out_cubic)
        totals = self.label("11 dice totals · not equally likely",
                            color=CYAN, size=25)
        self.slide_in(totals, [0, 2.35, 0])
        toks = drop([("which patients ?", GOLD, -4.3, -2.12),
                     ("which place ?", PASTEL_PEACH, 0, -2.12),
                     ("repeatable ? ✗", CORAL, 4.3, -2.12)], y_from=-1.3, r=0.55)
        self.sway(bars[::2], run_time=1.0, dy=0.03)
        self.stage, self.head, self.sign = VGroup(axis, totals, *bars,
                                                  *toks), head, sign
        self.end_beat()

        # B11 workflow simulated generic
        self.start_beat(beat["B11"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SIMULATED GENERIC")
        head = self.header("Ask for checkable ingredients")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["synthetic file · rain 1/0 coding",
                                  "missing count · constant 30%",
                                  "proportions · axiom checks",
                                  "no proof language"],
                                 -6.25, 1.55, size=19)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3,
                              color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["rows in file: 200",
                                  "missing values: 0",
                                  "rainy days: 54 of 200 = 0.27",
                                  "dry days:   146 of 200 = 0.73",
                                  "proportions sum to: 1.00",
                                  "complement of forecast 0.30: 0.70"],
                                 1.15, 1.55, color=PASTEL_GREEN, size=16,
                                 dy=0.42)
        toks = drop([("R → NA", CORAL, -4.6, -2.55),
                     ("pandas skipna", GOLD, -0.6, -2.55),
                     ("Excel avg 0.27", PASTEL_PURPLE, 3.8, -2.55)],
                    y_from=-1.95, r=0.58)
        self.sway(toks, run_time=1.0)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1,
                                                  *lines2, *toks), head, sign
        self.end_beat()

        # B12 CROSS audit of illustrative claim
        self.start_beat(beat["B12"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Reciprocal is not complement")
        claim = self.chip("“dry = 1/0.30 ≈ 333% · 52.7% proves bias”",
                          CORAL, w=8.6, h=0.95, size=25)
        illus = self.label("ILLUSTRATIVE · INVENTED CLAIM", color=GOLD,
                           size=22)
        illus.move_to([0, 2.86, 0]); illus.set_opacity(0); self.add(illus)
        claim.move_to([0, 2.05, 0]); claim.set_opacity(0); self.add(claim)
        self.play_t(claim.animate.set_opacity(1),
                    illus.animate.set_opacity(1), run_time=0.65,
                    rate_func=smooth)
        ln = cross_out(claim)
        rail = []; rail_labels = []
        for i, (letter, word) in enumerate(zip("CROSS",
                ["Count", "Recompute", "Other tools", "Principles", "Scope"])):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD,
                                      PASTEL_PURPLE, PASTEL_GREEN][i],
                             r=0.42, size=24)
            tok.move_to([-4.4 + 2.2 * i, 0.85, 0]); tok.set_opacity(0)
            self.add(tok); rail.append(tok)
            wl = self.label(word, color=TEXT_MUTED, size=19)
            wl.move_to([-4.4 + 2.2 * i, 0.22, 0]); wl.set_opacity(0)
            self.add(wl); rail_labels.append(wl)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1)
                    for t in rail + rail_labels], lag_ratio=0.14),
                    run_time=1.8, rate_func=ease_out_bounce)
        fixes = drop([("bounds 0–1", PASTEL_GREEN, -4.6, -1.25),
                      ("dry = 0.70", CYAN, -1.55, -1.25),
                      ("ordinary variation", GOLD, 1.55, -1.25),
                      ("synthetic only", PASTEL_PURPLE, 4.6, -1.25)],
                     y_from=-0.35)
        note = self.label("frequency near a value ≠ proof",
                          color=TEXT_MUTED, size=23)
        self.slide_in(note, [0, -2.6, 0])
        self.sway(fixes + rail, run_time=1.4)
        self.stage, self.head, self.sign = VGroup(claim, illus, ln, note,
            *rail, *rail_labels, *fixes), head, sign
        self.end_beat()

        # B13 extension unanswered: varying forecasts
        self.start_beat(beat["B13"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Forecasts now vary — group how?")
        groups = []
        for i, (pct, col) in enumerate([(10, CYAN), (30, PASTEL_GREEN),
                                        (50, GOLD)]):
            x = -4.0 + 4.0 * i
            outline = Rectangle(width=2.6, height=2.3, fill_color=SURFACE,
                                fill_opacity=0.45, stroke_color=col,
                                stroke_width=3)
            outline.move_to([x, 0.95, 0]); outline.set_opacity(0)
            self.add(outline)
            fill_h = pct / 100 * 2.3
            fill = Rectangle(width=2.6, height=0.05, fill_color=col,
                             fill_opacity=0.75, stroke_width=0)
            fill.move_to([x, -0.2, 0]); self.add(fill)
            target = Rectangle(width=2.6, height=fill_h, fill_color=col,
                               fill_opacity=0.75, stroke_width=0)
            target.move_to([x, -0.2 + fill_h / 2, 0])
            lab = self.label(f"forecast {pct}%", color=col, size=24)
            lab.move_to([x, 2.45, 0]); lab.set_opacity(0); self.add(lab)
            q = self.label("observed ?", color=TEXT_LIGHT, size=23)
            q.move_to([x, 1.62, 0]); q.set_opacity(0); self.add(q)
            groups.append((outline, fill, target, lab, q))
        self.play_t(LaggedStart(*[g[0].animate.set_opacity(1) for g in groups] +
                    [g[3].animate.set_opacity(1) for g in groups],
                    lag_ratio=0.12), run_time=1.3, rate_func=smooth)
        self.play_t(LaggedStart(*[g[1].animate.become(g[2]) for g in groups],
                    lag_ratio=0.2), run_time=1.5, rate_func=ease_out_cubic)
        self.play_t(LaggedStart(*[g[4].animate.set_opacity(1) for g in groups],
                    lag_ratio=0.15), run_time=1.0, rate_func=smooth)
        toks = drop([("grouping ?", CYAN, -4.0, -1.55),
                     ("dry complement ?", GOLD, 0, -1.55),
                     ("fields needed ?", PASTEL_PURPLE, 4.0, -1.55)],
                    y_from=-0.75, r=0.62)
        note = self.label("predict first · no answer yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.65, 0])
        self.sway(toks, run_time=1.3)
        self.stage, self.head, self.sign = VGroup(note, *toks,
            *[g[0] for g in groups], *[g[1] for g in groups],
            *[g[3] for g in groups], *[g[4] for g in groups]), head, sign
        self.end_beat()

        # B14 takeaway
        self.start_beat(beat["B14"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("TAKEAWAY")
        head = self.header("Ask the warrant, check the whole")
        toks = drop([("warrant ?", CYAN, -4.4, 1.55),
                     ("axioms", GOLD, -1.5, 1.55),
                     ("complement", PASTEL_GREEN, 1.5, 1.55),
                     ("evidence", PASTEL_PURPLE, 4.4, 1.55)], y_from=2.9)
        line1 = self.label("Symmetry, repetition, or belief?",
                           color=TEXT_LIGHT, size=28)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("Pieces within one whole · flip to none",
                           color=CYAN, size=28)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD,
                    stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2,
                    rate_func=ease_out_cubic)
        line3 = self.label("A number travels only as far as its evidence.",
                           color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
        self.sway(toks + [line1, line2], run_time=1.2)
        self.stage, self.head, self.sign = VGroup(line1, line2, rule, line3,
                                                  *toks), head, sign
        self.end_beat()

        # B15 credits
        self.start_beat(beat["B15"])
        self.fade_out(*list(self.mobjects), run_time=0.8)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        credit = self.label("FlippedStat — by the Department of Statistics\nand Data Science, The Chinese University of Hong Kong",
                            color=TEXT_LIGHT, size=27)
        credit.move_to([0, -0.75, 0])
        for m in (logo, credit): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), credit.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.wait_t(2.3)
        self.fade_out(logo, credit, run_time=0.7); self.end_beat()
