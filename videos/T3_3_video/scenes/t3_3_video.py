import pathlib, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_sine,
    ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild: ONE insight - mean balances totals (dragged without limit),
# median splits counts (resists extremes); choose by question.
SERIF = "DejaVu Serif"
BASE = -2.05
MEAN_C, MED_C, TRIM_C = CORAL, PASTEL_GREEN, PASTEL_PURPLE

def Xc(v): return -5.6 + (v - 10) * (11.2 / 72)      # commute minutes 10..82
def Xs(v): return -5.5 + v * 1.1                       # small example 0..10
def Xa(v): return -5.5 + v * (11.0 / 65)               # added value 0..65
def Xm(s): return -5.5 + (s - 5) * (11.0 / 7.5)        # statistic 5..12.5
def Xassay(v): return -5.5 + (v - 40) * (11.0 / 20)    # assays 40..60 mg
def Xd(v): return -5.6 + v * (11.2 / 380)              # districts 0..380k

class T3_3_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":0.91,"B02":1.15,"B03":0.99,"B04":0.80,"B05":0.91,"B06":1.00,"B07":1.13,"B08":1.29,"B09":1.18,"B10":1.20,"B11":1.15,"B12":1.16}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def fade_out(self, *mobs, run_time=0.8):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def fade_in(self, mob, opacity=1.0, run_time=0.8):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time, rate_func=smooth)
        return mob

    def sway(self, mobs, run_time=2.4, dy=0.07):
        mobs = [m for m in mobs if m is not None]
        if not mobs: return
        self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)

    def pulse(self, mobs, run_time=1.4, factor=1.15):
        mobs = [m for m in mobs if m is not None]
        if not mobs: return
        self.play_t(*[m.animate.scale(factor) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(*[m.animate.scale(1 / factor) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)

    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def header(self, text, color=CYAN, size=32, y=3.38):
        h = self.label(text, color=color, size=size)
        self.slide_in(h, [1.55, y, 0], run_time=1.1)
        return h

    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0], run_time=1.0)
        return s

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

    def marker(self, x, color, base=BASE, top=0.9, dashed=False):
        cls = DashedLine if dashed else Line
        line = cls([x, base, 0], [x, top, 0], color=color, stroke_width=5)
        tri = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.16)
        tri.rotate(PI).move_to([x, base - 0.02, 0])
        return VGroup(line, tri)

    def commute_dots(self, values, y=BASE + 0.30, r=0.17):
        dots = []
        for val in values:
            d = Dot(radius=r, color=CORAL if val >= 48 else PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([Xc(val), 2.9, 0]); d.target_pos = [Xc(val), y, 0]; d.val = val
            dots.append(d); self.add(d)
        return dots

    def construct(self):
        v = self.values
        C, S, SEN, A, H, D = (v["commute"], v["small"], v["sensitivity"],
                              v["assays"], v["halls"], v["districts"])
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Dragged or Standing Still?", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.3 · Measures of centre", color=TEXT_MUTED, size=28); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: synthetic commutes, one runaway ----------
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · n = 12")
        head = self.header("One trip runs away")
        ax = self.axis(Xc, (15, 30, 45, 60, 75), lo=10, hi=82)
        self.fade_in(ax, run_time=0.8)
        dots = self.commute_dots(C["values"])
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.10),
                    run_time=3.4, rate_func=ease_out_bounce)
        unit = self.label("commute · minutes", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [0, BASE - 0.95, 0], run_time=0.9)
        ring = Circle(radius=0.42, color=GOLD, stroke_width=4)
        ring.move_to([Xc(75), BASE + 0.30, 0])
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        lab75 = self.label("75 minutes", color=GOLD, size=28)
        self.slide_in(lab75, [Xc(75) - 0.2, 0.55, 0], run_time=0.9)
        mean_m = self.marker(Xc(C["mean"]), MEAN_C, top=0.75)
        med_m = self.marker(Xc(C["median"]), MED_C, top=0.75, dashed=True)
        self.play_t(Create(mean_m), Create(med_m), run_time=1.4, rate_func=smooth)
        mean_lab = self.label("mean", color=MEAN_C, size=26); mean_lab.move_to([Xc(C["mean"]) + 0.85, 1.05, 0])
        med_lab = self.label("median", color=MED_C, size=26); med_lab.move_to([Xc(C["median"]) - 1.0, 1.05, 0])
        self.fade_in(VGroup(mean_lab, med_lab), run_time=1.0)
        q = self.label("Stretch it further — who chases?", color=TEXT_LIGHT, size=32)
        self.slide_in(q, [0.6, 2.35, 0], run_time=1.0)
        self.play_t(dots[-1].animate.shift(RIGHT * 0.55), ring.animate.shift(RIGHT * 0.55),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(dots[-1].animate.shift(LEFT * 0.55), ring.animate.shift(LEFT * 0.55),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.pulse([mean_m, med_m], run_time=1.5, factor=1.08)
        self.sway([q], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, unit, ring, lab75, mean_m, med_m, mean_lab, med_lab, *dots)
        self.hook_q = q
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.play_t(self.stage.animate.set_opacity(0.35), self.head.animate.set_opacity(0),
                    self.hook_q.animate.set_opacity(0), run_time=1.0, rate_func=smooth)
        self.remove(self.head, self.hook_q)
        pause = self.label("Pause. Commit first.", color=GOLD, size=32)
        self.slide_in(pause, [-4.3, 2.62, 0], run_time=1.0)
        pq = self.label("Both follow — or one stays?", color=TEXT_LIGHT, size=32)
        self.slide_in(pq, [3.1, 2.62, 0], run_time=1.0)
        q_tok = VGroup(Circle(radius=0.36, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                       self.label("?", color=INK_DARK, size=38))
        q_tok.move_to([Xc(C["median"]), 1.55, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [Xc(C["mean"]), 1.75, 0], angle=-0.4),
                    run_time=3.0, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [Xc(75), 1.35, 0], angle=-0.25),
                    run_time=3.4, rate_func=ease_in_out_sine)
        self.pulse([q_tok], run_time=1.6)
        self.sway([pause, pq], run_time=2.6, dy=0.07)
        self.predict_mobs = VGroup(pause, pq, q_tok)
        self.end_beat()

        # ---------- B03 build: balance vs split, small example ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_mobs, self.stage, self.sign, run_time=1.0)
        sign = self.signpost("toy example · n = 8")
        head = self.header("Weights balance · counts split")
        ax = self.axis(Xs, tuple(range(0, 11)), lo=0, hi=10)
        self.fade_in(ax, run_time=0.8)
        stack = Counter(); dots = []
        for val in S["values"]:
            k = stack[val]; stack[val] += 1
            d = Dot(radius=0.20, color=GOLD if val == 3 else PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([Xs(val), 2.9, 0]); d.target_pos = [Xs(val), BASE + 0.32 + k * 0.48, 0]
            dots.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.12),
                    run_time=3.2, rate_func=ease_out_bounce)
        # fulcrum slides in and beam levels
        ful = Triangle(fill_color=MEAN_C, fill_opacity=1, stroke_width=0).scale(0.34)
        ful.move_to([Xs(1), BASE - 0.55, 0]); self.add(ful)
        self.play_t(ful.animate.move_to([Xs(S["mean"]), BASE - 0.55, 0]),
                    run_time=2.4, rate_func=ease_in_out_sine)
        mean_line = DashedLine([Xs(S["mean"]), BASE, 0], [Xs(S["mean"]), 1.15, 0],
                               color=MEAN_C, stroke_width=4)
        self.play_t(Create(mean_line), run_time=1.0, rate_func=smooth)
        mean_lab = self.label("mean 4.5 · balances", color=MEAN_C, size=28)
        self.slide_in(mean_lab, [Xs(S["mean"]) + 1.9, 1.55, 0], run_time=0.9)
        dev = self.label("deviations cancel", color=TEXT_MUTED, size=24)
        self.slide_in(dev, [Xs(S["mean"]) + 1.9, 0.95, 0], run_time=0.9)
        # median split recolours halves
        med_line = Line([Xs(S["median"]), BASE, 0], [Xs(S["median"]), 1.15, 0],
                        color=MED_C, stroke_width=5)
        self.play_t(Create(med_line),
                    *[d.animate.set_color(MED_C if val < S["median"] else PASTEL_PEACH)
                      for d, val in zip(dots, S["values"])],
                    run_time=1.8, rate_func=smooth)
        med_lab = self.label("median 4 · four | four", color=MED_C, size=28)
        self.slide_in(med_lab, [Xs(S["median"]) - 2.35, 1.55, 0], run_time=0.9)
        ring = Circle(radius=0.55, color=GOLD, stroke_width=4)
        ring.move_to([Xs(3), BASE + 0.56, 0])
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        mode_lab = self.label("mode 3 · repeats", color=GOLD, size=26)
        self.slide_in(mode_lab, [Xs(3) - 1.55, -0.35, 0], run_time=0.9)
        self.pulse([ful], run_time=1.4, factor=1.18)
        self.sway([mean_lab, med_lab], run_time=2.2, dy=0.07)
        self.stage = VGroup(ax, ful, mean_line, mean_lab, dev, med_line, med_lab,
                            ring, mode_lab, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B04 build: drag the twelfth value ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE SYNTHETIC")
        head = self.header("Drag one value · watch both")
        # upper track: added value
        up_y, lo_y = 1.55, -1.55
        ax_up = self.axis(Xa, (0, 15, 25, 45, 60), base=up_y, lo=0, hi=65)
        ax_lo = self.axis(Xm, (6, 7, 8, 9, 10, 11, 12), base=lo_y, lo=5, hi=12.5)
        self.fade_in(VGroup(ax_up, ax_lo), run_time=0.9)
        up_lab = self.label("added value x12", color=GOLD, size=24)
        self.slide_in(up_lab, [1.9, 2.55, 0], run_time=0.9)
        lo_lab = self.label("statistic", color=TEXT_MUTED, size=24)
        self.slide_in(lo_lab, [-4.85, -0.45, 0], run_time=0.9)
        base_dots = []
        for val in SEN["base"]:
            d = Dot(radius=0.13, color=PASTEL_BLUE, fill_opacity=0.9)
            d.move_to([Xa(val), 2.9, 0]); base_dots.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to([Xa(val), up_y + 0.28, 0])
                                  for d, val in zip(base_dots, SEN["base"])], lag_ratio=0.08),
                    run_time=2.6, rate_func=ease_out_bounce)
        fixed = self.label("eleven fixed", color=PASTEL_BLUE, size=23)
        self.slide_in(fixed, [Xa(6.5), up_y + 0.85, 0], run_time=0.9)
        drag = VGroup(Circle(radius=0.34, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("x12", color=INK_DARK, size=24))
        drag.move_to([Xa(11), up_y + 0.30, 0]); drag.set_opacity(0); self.add(drag)
        mean_m = self.marker(Xm(SEN["points"][0]["mean"]), MEAN_C, base=lo_y, top=lo_y + 1.15)
        med_m = self.marker(Xm(7), MED_C, base=lo_y, top=lo_y + 1.15, dashed=True)
        mean_lab = self.label("mean 7.08", color=MEAN_C, size=27)
        mean_lab.move_to([Xm(SEN["points"][0]["mean"]) + 1.05, lo_y + 1.45, 0])
        med_lab = self.label("median 7", color=MED_C, size=27)
        med_lab.move_to([Xm(7) - 1.15, lo_y + 1.45, 0])
        self.play_t(drag.animate.set_opacity(1), Create(mean_m), Create(med_m),
                    run_time=1.4, rate_func=smooth)
        self.fade_in(VGroup(mean_lab, med_lab), run_time=0.9)
        # drag through deck points 25 -> 45 -> 60; mean chases, median stays
        for pt, txt in [(SEN["points"][1], "mean 8.25"), (SEN["points"][2], "mean 9.92"),
                        (SEN["points"][3], "mean 11.17")]:
            new_lab = self.label(txt, color=MEAN_C, size=27)
            new_lab.move_to([Xm(pt["mean"]) + 1.05, lo_y + 1.45, 0])
            new_lab.set_opacity(0); self.add(new_lab)
            self.play_t(drag.animate.move_to([Xa(pt["added"]), up_y + 0.30, 0]),
                        mean_m.animate.shift(RIGHT * (Xm(pt["mean"]) - mean_m[0].get_start()[0])),
                        mean_lab.animate.set_opacity(0), new_lab.animate.set_opacity(1),
                        run_time=3.0, rate_func=ease_in_out_sine)
            self.remove(mean_lab); mean_lab = new_lab
            self.pulse([med_m], run_time=0.9, factor=1.07)
        ceil = self.label("no ceiling on the mean", color=MEAN_C, size=27)
        # y=0.62 (between tracks), not 2.55: avoids striking through up_lab
        self.slide_in(ceil, [3.55, 0.62, 0], run_time=0.9)
        self.sway([ceil, fixed], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax_up, ax_lo, up_lab, lo_lab, fixed, drag, mean_m, med_m,
                            mean_lab, med_lab, ceil, *base_dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B05 formalise: total shares vs positions ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, run_time=1.0)
        head = self.header("Totals share · positions count")
        eq = self.label("x̄ = (x₁ + ⋯ + x₁₂) / 12", color=TEXT_LIGHT, size=40)
        eq.move_to([-3.3, 1.95, 0]); eq.set_opacity(0); self.add(eq)
        self.play_t(eq.animate.set_opacity(1).shift(UP * 0.25), run_time=1.7, rate_func=ease_out_cubic)
        plus = VGroup(Circle(radius=0.34, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("+1", color=INK_DARK, size=26))
        plus.move_to([1.55, 2.15, 0]); plus.set_opacity(0); self.add(plus)
        self.play_t(plus.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        chips = []
        for i in range(12):
            ch = RoundedRectangle(corner_radius=0.08, width=0.52, height=0.34,
                                  fill_color=MEAN_C, fill_opacity=0.9, stroke_width=0)
            ch.move_to([1.55, 2.15, 0]); chips.append(ch); self.add(ch)
        targets = [[-0.4 + (i % 6) * 0.72, 1.25 - (i // 6) * 0.52, 0] for i in range(12)]
        self.play_t(LaggedStart(*[c.animate.move_to(t) for c, t in zip(chips, targets)],
                                lag_ratio=0.07),
                    plus.animate.set_opacity(0), run_time=2.8, rate_func=ease_out_cubic)
        self.remove(plus)
        chip_lab = self.label("each unit adds 1/12", color=MEAN_C, size=27)
        self.slide_in(chip_lab, [4.55, 1.75, 0], run_time=0.9)
        # ordered slots: middle two ringed, dragged slot far right travels on
        slots = VGroup()
        for i in range(12):
            x = -5.5 + i * 0.82 if i < 11 else 4.9
            box = RoundedRectangle(corner_radius=0.09, width=0.68, height=0.62,
                                   fill_color=SURFACE, fill_opacity=0.9,
                                   stroke_color=MED_C if i in (5, 6) else TEXT_MUTED,
                                   stroke_width=4 if i in (5, 6) else 2)
            box.move_to([x, -1.15, 0]); slots.add(box)
        for s in slots: s.shift(DOWN * 0.5).set_opacity(0)
        self.add(slots)
        self.play_t(LaggedStart(*[s.animate.shift(UP * 0.5).set_opacity(1) for s in slots],
                                lag_ratio=0.08), run_time=2.6, rate_func=ease_out_cubic)
        mid_lab = self.label("middle two decide", color=MED_C, size=27)
        self.slide_in(mid_lab, [-5.5 + 5.5 * 0.82, -0.25, 0], run_time=0.9)
        drag_lab = self.label("x12 travels on", color=GOLD, size=25)
        self.slide_in(drag_lab, [4.75, -0.25, 0], run_time=0.9)
        self.play_t(slots[-1].animate.shift(RIGHT * 0.75), run_time=1.8, rate_func=ease_in_out_sine)
        self.play_t(slots[-1].animate.shift(LEFT * 0.75), run_time=1.8, rate_func=ease_in_out_sine)
        self.pulse([slots[5], slots[6]], run_time=1.5, factor=1.12)
        self.sway([chip_lab, mid_lab], run_time=2.0, dy=0.07)
        self.stage = VGroup(eq, chip_lab, slots, mid_lab, drag_lab, *chips)
        self.head = head
        self.end_beat()

        # ---------- B06 build: commute centres in order ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · n = 12")
        head = self.header("Three centres, one ruler")
        ax = self.axis(Xc, (15, 30, 45, 60, 75), lo=10, hi=82)
        self.fade_in(ax, run_time=0.8)
        dots = self.commute_dots(C["values"])
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.10),
                    run_time=3.2, rate_func=ease_out_bounce)
        total_lab = self.label("total 390 minutes", color=TEXT_LIGHT, size=28)
        self.slide_in(total_lab, [3.85, 2.35, 0], run_time=0.9)
        marks = []
        for val, col, txt, lab_x, lab_y, dash in [
                (C["median"], MED_C, "median 27.5", -4.55, 1.35, True),
                (C["trimmed1"], TRIM_C, "trimmed 29.7", -2.45, 2.05, False),
                (C["mean"], MEAN_C, "mean 32.5", -0.15, 1.35, False)]:
            m = self.marker(Xc(val), col, top=0.95, dashed=dash)
            lab = self.label(txt, color=col, size=28); lab.move_to([lab_x, lab_y, 0])
            lead = Line([Xc(val), 0.95, 0], [lab_x, lab_y - 0.32, 0], color=col, stroke_width=3)
            self.play_t(Create(m), Create(lead), run_time=1.2, rate_func=smooth)
            self.fade_in(lab, run_time=0.8)
            marks += [m, lead, lab]
        pull = Line([Xc(48), BASE + 0.30, 0], [Xc(C["mean"]) + 0.25, BASE + 0.30, 0],
                    color=CORAL, stroke_width=4)
        self.play_t(Create(pull), run_time=1.3, rate_func=smooth)
        pull_lab = self.label("48 and 75 pull", color=CORAL, size=26)
        self.slide_in(pull_lab, [3.35, 0.95, 0], run_time=0.9)
        self.pulse([dots[-2], dots[-1]], run_time=1.5, factor=1.35)
        self.sway([total_lab, pull_lab], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, total_lab, pull, pull_lab, *marks, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B07 formalise: total vs typical ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, run_time=1.0)
        head = self.header("Which question are you asking?")
        # twelve mean-blocks rebuild the total
        blocks = []
        for i in range(12):
            b = RoundedRectangle(corner_radius=0.07, width=0.78, height=0.85,
                                 fill_color=MEAN_C, fill_opacity=0.88, stroke_width=0)
            b.move_to([-5.55 + i * 0.86, 2.95, 0]); blocks.append(b); self.add(b)
        self.play_t(LaggedStart(*[b.animate.move_to([-5.55 + i * 0.86, 1.55, 0])
                                  for i, b in enumerate(blocks)], lag_ratio=0.08),
                    run_time=3.2, rate_func=ease_out_bounce)
        eq = self.label("12 × 32.5 = 390", color=MEAN_C, size=40)
        eq.move_to([0, 2.55, 0]); eq.set_opacity(0); self.add(eq)
        self.play_t(eq.animate.set_opacity(1), run_time=1.3, rate_func=smooth)
        tot_lab = self.label("total burden · mean", color=MEAN_C, size=27)
        self.slide_in(tot_lab, [-3.9, 0.75, 0], run_time=0.9)
        # typical: dots split at median
        ax = self.axis(Xc, (15, 30, 45, 60, 75), lo=10, hi=82)
        self.fade_in(ax, run_time=0.8)
        dots = self.commute_dots(C["values"])
        for d in dots: d.move_to([d.target_pos[0], -0.15, 0])
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.07),
                    run_time=2.8, rate_func=ease_out_bounce)
        med_m = self.marker(Xc(C["median"]), MED_C, top=-0.55, dashed=True)
        self.play_t(Create(med_m),
                    *[d.animate.set_color(MED_C) for d in dots if d.val <= C["median"]],
                    run_time=1.6, rate_func=smooth)
        typ_lab = self.label("typical trip · median", color=MED_C, size=27)
        self.slide_in(typ_lab, [3.55, 0.75, 0], run_time=0.9)
        six = self.label("six at most 27.5", color=MED_C, size=25)
        self.slide_in(six, [-5.05, -0.85, 0], run_time=0.9)
        both = self.label("report both · name the disruption", color=GOLD, size=28)
        both.move_to([0, -3.05, 0]); self.fade_in(both, run_time=1.0)
        self.pulse([dots[-1]], run_time=1.4, factor=1.35)
        self.sway([tot_lab, typ_lab], run_time=2.0, dy=0.07)
        self.stage = VGroup(eq, tot_lab, ax, med_m, typ_lab, six, both, *blocks, *dots)
        self.head = head
        self.end_beat()

        # ---------- B08 build: trimmed mean, assays ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC assays · mg")
        head = self.header("Trimming limits the pull")
        ax = self.axis(Xassay, (40, 45, 50, 55, 60), lo=40, hi=60)
        self.fade_in(ax, run_time=0.8)
        tokens = []
        for val in A["values"]:
            tok = VGroup(Circle(radius=0.34, fill_color=CORAL if val == 58 else PASTEL_BLUE,
                                fill_opacity=1, stroke_width=0),
                         self.label(f"{val:g}", color=INK_DARK, size=24))
            lift = 0.62 if val in (45.0, 47.0) else 0.0
            tok.move_to([Xassay(val), 2.9, 0]); tok.target_pos = [Xassay(val), BASE + 0.55 + lift, 0]
            tokens.append(tok); self.add(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in tokens], lag_ratio=0.14),
                    run_time=3.0, rate_func=ease_out_bounce)
        mean_m = self.marker(Xassay(A["mean"]), MEAN_C, top=0.55)
        mean_lab = self.label("mean 47.6", color=MEAN_C, size=28)
        mean_lab.move_to([Xassay(A["mean"]) + 1.35, 1.05, 0])
        self.play_t(Create(mean_m), run_time=1.2, rate_func=smooth)
        self.fade_in(mean_lab, run_time=0.8)
        crosses = VGroup()
        for tok in (tokens[0], tokens[-1]):
            x, y = tok.target_pos[0], tok.target_pos[1]
            crosses.add(Line([x - 0.42, y - 0.42, 0], [x + 0.42, y + 0.42, 0],
                             color=CORAL, stroke_width=6),
                        Line([x - 0.42, y + 0.42, 0], [x + 0.42, y - 0.42, 0],
                             color=CORAL, stroke_width=6))
        self.play_t(Create(crosses),
                    tokens[0].animate.set_opacity(0.35), tokens[-1].animate.set_opacity(0.55),
                    run_time=1.8, rate_func=smooth)
        trim_m = self.marker(Xassay(A["trimmed1"]), TRIM_C, top=0.55)
        trim_lab = self.label("trimmed 46.0", color=TRIM_C, size=28)
        trim_lab.move_to([Xassay(A["trimmed1"]) - 1.55, 1.85, 0])
        self.play_t(Create(trim_m), run_time=1.2, rate_func=smooth)
        self.fade_in(trim_lab, run_time=0.8)
        mid = self.label("middle three average", color=TEXT_LIGHT, size=26)
        self.slide_in(mid, [-2.35, 2.55, 0], run_time=0.9)
        ring = Circle(radius=0.62, color=GOLD, stroke_width=4)
        ring.move_to(tokens[-1].target_pos)
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        inv = self.label("still investigate 58", color=GOLD, size=27)
        self.slide_in(inv, [Xassay(58) - 0.55, 0.55, 0], run_time=0.9)
        self.pulse([ring], run_time=1.4, factor=1.12)
        self.sway([mid, inv], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, mean_m, mean_lab, crosses, trim_m, trim_lab, mid,
                            ring, inv, *tokens)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 build: weighted mean, halls ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC halls")
        head = self.header("Pooling rebuilds the total")
        # bars: width = residents, height = mean sleep
        bars = []
        for (res, mean, col, cx) in [(200, 6.5, PASTEL_BLUE, -3.35), (50, 7.5, PASTEL_PEACH, 1.85)]:
            h = mean * 0.34
            bar = Rectangle(width=res * 0.022, height=h, fill_color=col,
                            fill_opacity=0.88, stroke_color=col, stroke_width=2)
            bar.move_to([cx, -0.55 + h / 2, 0]); bars.append(bar)
        thins = []
        for bar in bars:
            t = bar.copy(); t.stretch_to_fit_height(0.05)
            t.move_to([bar.get_center()[0], -0.525, 0]); thins.append(t); self.add(t)
        self.play_t(LaggedStart(*[t.animate.become(b) for t, b in zip(thins, bars)],
                                lag_ratio=0.25), run_time=2.8, rate_func=ease_out_cubic)
        lab_a = self.label("Hall A · 200 · 6.5 h", color=PASTEL_BLUE, size=27)
        self.slide_in(lab_a, [-3.35, 2.15, 0], run_time=0.9)
        lab_b = self.label("Hall B · 50 · 7.5 h", color=PASTEL_PEACH, size=27)
        self.slide_in(lab_b, [1.85, 2.55, 0], run_time=0.9)
        base_line = Line([-6.1, -0.55, 0], [4.4, -0.55, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(base_line, run_time=0.7)
        # number line for combined mean
        def Xh(s): return -5.5 + (s - 6.3) * (11.0 / 1.4)
        ax = self.axis(Xh, (6.5, 7.0, 7.5), base=-2.35, lo=6.3, hi=7.7)
        self.fade_in(ax, run_time=0.8)
        naive = self.marker(Xh(H["unweighted"]), CORAL, base=-2.35, top=-1.45)
        naive_lab = self.label("7.0 · wrong", color=CORAL, size=27)
        naive_lab.move_to([Xh(7.0) + 0.75, -1.12, 0])
        self.play_t(Create(naive), run_time=1.1, rate_func=smooth)
        self.fade_in(naive_lab, run_time=0.8)
        cross = VGroup(Line([Xh(7.0) - 0.32, -1.95, 0], [Xh(7.0) + 0.32, -1.35, 0],
                            color=CORAL, stroke_width=6),
                       Line([Xh(7.0) - 0.32, -1.35, 0], [Xh(7.0) + 0.32, -1.95, 0],
                            color=CORAL, stroke_width=6))
        comb = self.marker(Xh(H["unweighted"]), PASTEL_GREEN, base=-2.35, top=-1.45)
        comb_lab = self.label("combined 6.7", color=PASTEL_GREEN, size=28)
        comb_lab.move_to([Xh(H["unweighted"]), -1.12, 0]); comb_lab.set_opacity(0); self.add(comb_lab)
        self.add(comb)
        self.play_t(Create(cross), run_time=1.0, rate_func=smooth)
        # comb_lab stays invisible while travelling (would cross naive_lab);
        # it fades in at its final position with the equation below.
        self.play_t(comb.animate.shift(LEFT * (Xh(7.0) - Xh(H["weighted"]))),
                    comb_lab.animate.move_to([Xh(H["weighted"]) - 1.05, -1.12, 0]),
                    naive_lab.animate.set_opacity(0.45),
                    run_time=2.6, rate_func=ease_in_out_sine)
        eq = VGroup(self.label("(200·6.5 + 50·7.5) / 250", color=TEXT_LIGHT, size=24),
                    self.label("= 6.7", color=PASTEL_GREEN, size=26))
        eq.arrange(DOWN, buff=0.18)
        eq.move_to([4.65, 0.85, 0]); eq.set_opacity(0); self.add(eq)
        self.play_t(eq.animate.set_opacity(1), comb_lab.animate.set_opacity(1),
                    run_time=1.4, rate_func=smooth)
        self.sway([lab_a, lab_b], run_time=2.0, dy=0.07)
        self.stage = VGroup(lab_a, lab_b, base_line, ax, naive, naive_lab, cross,
                            comb, comb_lab, eq, *thins)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 trap: Excel TRIMMEAN removes nobody ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · n = 12")
        head = self.header("The quiet software trap")
        ax = self.axis(Xc, (15, 30, 45, 60, 75), lo=10, hi=82)
        self.fade_in(ax, run_time=0.8)
        dots = self.commute_dots(C["values"])
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.08),
                    run_time=2.8, rate_func=ease_out_bounce)
        tool = self.label("Excel TRIMMEAN · 10%", color=GOLD, size=29)
        self.slide_in(tool, [-3.15, 2.35, 0], run_time=0.9)
        brackets = []
        for val, side in [(18, -1), (75, 1)]:
            br = VGroup(Line([Xc(val) + side * 0.55, BASE - 0.05, 0],
                             [Xc(val) + side * 0.55, BASE + 0.85, 0], color=GOLD, stroke_width=6),
                        Line([Xc(val) + side * 0.55, BASE + 0.85, 0],
                             [Xc(val) + side * 0.15, BASE + 0.85, 0], color=GOLD, stroke_width=6))
            br.shift(RIGHT * side * 1.1); br.set_opacity(0); brackets.append(br); self.add(br)
        self.play_t(*[b.animate.set_opacity(1).shift(LEFT * s * 0.75)
                      for b, s in zip(brackets, (-1, 1))],
                    run_time=2.2, rate_func=ease_in_out_sine)
        removed = self.label("removed: 0", color=CORAL, size=40)
        removed.move_to([1.65, 1.85, 0]); removed.set_opacity(0); self.add(removed)
        self.play_t(removed.animate.set_opacity(1).shift(UP * 0.2), run_time=1.5,
                    rate_func=ease_out_cubic)
        mean_m = self.marker(Xc(C["mean"]), MEAN_C, top=0.85)
        mean_lab = self.label("still 32.5 · ordinary mean", color=MEAN_C, size=28)
        mean_lab.move_to([Xc(C["mean"]) + 1.85, 1.15, 0])
        self.play_t(Create(mean_m), run_time=1.2, rate_func=smooth)
        self.fade_in(mean_lab, run_time=0.8)
        state = self.label("state convention + count removed", color=PASTEL_GREEN, size=28)
        self.slide_in(state, [0.4, -3.02, 0], run_time=0.9)
        self.pulse([removed], run_time=1.5, factor=1.14)
        self.sway([tool, state], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, tool, removed, mean_m, mean_lab, state, *brackets, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B11 trap/variant: districts, doubling unsolved ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC fictional · n = 20")
        head = self.header("Harder variant · unanswered")
        ax = self.axis(Xd, (0, 100, 200, 300), lo=0, hi=380)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("district population · thousands", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [0, BASE - 0.95, 0], run_time=0.9)
        dots = []
        for val in D["values"]:
            d = Dot(radius=0.16, color=CORAL if val == D["largest"] else PASTEL_BLUE,
                    fill_opacity=0.95)
            d.move_to([Xd(val), 2.9, 0]); d.target_pos = [Xd(val), BASE + 0.30, 0]
            dots.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.07),
                    run_time=3.2, rate_func=ease_out_bounce)
        marks = []
        for val, col, txt, lab_x, lab_y, dash in [
                (D["median"], MED_C, "median 39", -5.15, 1.15, True),
                (D["trimmed10"], TRIM_C, "trimmed 44", -3.15, 1.95, False),
                (D["mean"], MEAN_C, "mean 61.65", -1.05, 1.15, False)]:
            m = self.marker(Xd(val), col, top=0.8, dashed=dash)
            lab = self.label(txt, color=col, size=27); lab.move_to([lab_x, lab_y, 0])
            lead = Line([Xd(val), 0.8, 0], [lab_x, lab_y - 0.32, 0], color=col, stroke_width=3)
            self.play_t(Create(m), Create(lead), run_time=1.1, rate_func=smooth)
            self.fade_in(lab, run_time=0.7)
            marks += [m, lead, lab]
        lab360 = self.label("largest 360", color=CORAL, size=28)
        self.slide_in(lab360, [Xd(360) - 0.55, 0.55, 0], run_time=0.9)
        ghost = Circle(radius=0.34, color=GOLD, stroke_width=4)
        ghost.move_to([Xd(360), BASE + 0.30, 0]); ghost.set_opacity(0); self.add(ghost)
        self.play_t(ghost.animate.set_opacity(1).scale(1.45), run_time=2.2, rate_func=ease_in_out_sine)
        q_tok = VGroup(Circle(radius=0.36, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                       self.label("?", color=INK_DARK, size=38))
        q_tok.move_to([3.15, 1.95, 0]); q_tok.set_opacity(0); self.add(q_tok)
        ask = self.label("Double it — who moves?", color=TEXT_LIGHT, size=30)
        self.slide_in(ask, [3.15, 2.62, 0], run_time=0.9)
        self.play_t(q_tok.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.pulse([q_tok], run_time=1.6)
        self.sway([ask], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, unit, lab360, ghost, q_tok, ask, *marks, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        # dim balance beam + count split behind text
        beam = Line([-4.6, -1.55, 0], [4.6, -1.55, 0], color=TEXT_MUTED, stroke_width=4)
        ful = Triangle(fill_color=MEAN_C, fill_opacity=0.85, stroke_width=0).scale(0.32)
        ful.move_to([-0.55, -1.95, 0])
        weights = VGroup(*[Dot(radius=0.15, color=PASTEL_BLUE, fill_opacity=0.75)
                           .move_to([Xs(val), -1.28, 0]) for val in S["values"]])
        for m in (beam, ful, weights): m.set_opacity(0); self.add(m)
        self.play_t(beam.animate.set_opacity(0.8), ful.animate.set_opacity(0.85),
                    weights.animate.set_opacity(0.75), run_time=1.5, rate_func=smooth)
        line1 = self.label("Mean balances totals —", color=MEAN_C, size=40)
        line2 = self.label("median splits counts.", color=MED_C, size=40)
        line1.move_to([0, 2.25, 0]); line2.move_to([0, 1.40, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), line2.animate.set_opacity(1),
                    run_time=1.6, rate_func=smooth)
        rule = Line([-3.4, 0.75, 0], [-3.4, 0.75, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, 0.75, 0], [3.4, 0.75, 0],
                                             color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        line3 = self.label("Choose by question · report both", color=GOLD, size=32)
        line3.move_to([0, 0.05, 0]); line3.set_opacity(0); self.add(line3)
        self.play_t(line3.animate.set_opacity(1).shift(UP * 0.2), run_time=1.4,
                    rate_func=ease_out_cubic)
        self.play_t(beam.animate.rotate(0.035, about_point=[-0.55, -1.55, 0]),
                    weights.animate.shift(UP * 0.10), run_time=2.0, rate_func=ease_in_out_sine)
        self.play_t(beam.animate.rotate(-0.035, about_point=[-0.55, -1.55, 0]),
                    weights.animate.shift(DOWN * 0.10), run_time=2.0, rate_func=ease_in_out_sine)
        self.sway([line1, line3], run_time=2.2, dy=0.07)
        self.takeaway_mobs = VGroup(beam, ful, weights, line1, line2, rule, line3)
        self.end_beat()

        # ---------- B13 credits ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.takeaway_mobs, run_time=0.9)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        c1 = self.label("FlippedStat — by the Department of", color=TEXT_LIGHT, size=30)
        c1.move_to([0, -0.55, 0])
        c2 = self.label("Statistics and Data Science", color=TEXT_LIGHT, size=30)
        c2.move_to([0, -1.25, 0])
        c3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=27)
        c3.move_to([0, -1.95, 0])
        for m in (logo, c1, c2, c3): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(c1.animate.set_opacity(1), c2.animate.set_opacity(1),
                    c3.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        self.wait_t(0.7)
        self.fade_out(logo, c1, c2, c3, run_time=0.9)
        self.end_beat()
