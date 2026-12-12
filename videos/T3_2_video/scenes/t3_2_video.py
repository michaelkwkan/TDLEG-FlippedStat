import math, pathlib, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_sine,
    ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild: shape = values + binning; survivors only, area not height.
SERIF = "DejaVu Serif"
BASE = -2.05
DY = 5.0            # density -> scene units (peak 0.571 -> 2.86)
def X(v): return -5.5 + (v - 5.0) * 2.2   # sleep hours 5..10 -> -5.5..5.5

class T3_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":0.97,"B02":1.12,"B03":1.17,"B04":1.31,"B05":1.22,"B06":1.09,"B07":1.22,"B08":1.33,"B09":1.33,"B10":1.14,"B11":1.16}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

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
        self.slide_in(h, [1.45, y, 0], run_time=1.1)
        return h

    def signpost(self, text="SYNTHETIC · n = 56", color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [-6.92 + s.width / 2, 3.38, 0], run_time=1.0)
        return s

    def left_label(self, text, color, size, y):
        lab = self.label(text, color=color, size=size)
        self.slide_in(lab, [-6.92 + lab.width / 2, y, 0], run_time=0.9)
        return lab

    def bar_rect(self, lo, hi, density, color, opacity=0.88, base=BASE, dy=DY, xfun=X):
        h = max(density * dy, 0.05)
        r = Rectangle(width=(hi - lo) * 2.2 - 0.05 if xfun is X else (hi - lo) * 1.08 - 0.04,
                      height=h, fill_color=color, fill_opacity=opacity,
                      stroke_color=color, stroke_width=2)
        r.move_to([(xfun(lo) + xfun(hi)) / 2, base + h / 2, 0])
        return r

    def thin(self, rect, base=BASE):
        t = rect.copy(); t.stretch_to_fit_height(0.05)
        t.move_to([rect.get_center()[0], base + 0.025, 0]); return t

    def axis(self, base=BASE, xfun=X, lo=5, hi=10, ticks=(5, 6, 7, 8, 9, 10), tick_y=None):
        g = VGroup(Line([xfun(lo) - 0.25, base, 0], [xfun(hi) + 0.25, base, 0],
                        color=TEXT_MUTED, stroke_width=3))
        for t in ticks:
            lab = self.label(f"{t:g}", color=TEXT_MUTED, size=22)
            lab.move_to([xfun(t), (tick_y if tick_y is not None else base - 0.32), 0])
            g.add(lab)
        return g

    def construct(self):
        v = self.values; S = v["sleep"]; U = v["unequal"]; C = v["counterexample"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        values = S["values"]

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Which Shape Is True?", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.2 · Distribution shapes", color=TEXT_MUTED, size=28); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: two histograms grow ----------
        self.start_beat(beat["B01"])
        sign = self.signpost()
        head = self.header("Same values, pictured twice")
        def mini_x(x0):
            return lambda val: x0 + (val - 5.0) * 1.08
        lx, rx = mini_x(-6.1), mini_x(0.7)
        left, right = [], []
        for b in S["hist_w1"]:
            left.append(self.bar_rect(b["lo"], b["hi"], b["density"], CYAN, base=-1.95, dy=4.4, xfun=lx))
        for b in S["hist_w05"]:
            right.append(self.bar_rect(b["lo"], b["hi"], b["density"], PASTEL_PURPLE, base=-1.95, dy=4.4, xfun=rx))
        axes = VGroup(self.axis(base=-1.95, xfun=lx, ticks=(5, 7, 9)),
                      self.axis(base=-1.95, xfun=rx, ticks=(5, 7, 9)))
        self.fade_in(axes, run_time=0.9)
        thin_l = [self.thin(r, base=-1.95) for r in left]
        thin_r = [self.thin(r, base=-1.95) for r in right]
        for t in thin_l + thin_r: self.add(t)
        self.play_t(LaggedStart(*[t.animate.become(r) for t, r in zip(thin_l, left)],
                                lag_ratio=0.12), run_time=3.2, rate_func=ease_out_cubic)
        lab_l = self.label("width 1.0 h · peak 0.446", color=CYAN, size=27)
        self.slide_in(lab_l, [-3.4, 1.55, 0], run_time=1.0)
        self.play_t(LaggedStart(*[t.animate.become(r) for t, r in zip(thin_r, right)],
                                lag_ratio=0.10), run_time=3.2, rate_func=ease_out_cubic)
        lab_r = self.label("width 0.5 h · peak 0.571", color=PASTEL_PURPLE, size=27)
        self.slide_in(lab_r, [3.4, 1.95, 0], run_time=1.0)
        ring_l = Circle(radius=0.55, color=GOLD, stroke_width=4)
        ring_l.move_to([(lx(7) + lx(8)) / 2, -1.95 + S["peak_w1"] * 4.4, 0])
        ring_r = Circle(radius=0.55, color=GOLD, stroke_width=4)
        ring_r.move_to([(rx(7) + rx(7.5)) / 2, -1.95 + S["peak_w05"] * 4.4, 0])
        self.play_t(Create(ring_l), Create(ring_r), run_time=1.4, rate_func=smooth)
        unit = self.label("density · share per hour", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [0, 2.55, 0], run_time=0.9)
        q = self.label("Which silhouette deserves trust?", color=TEXT_LIGHT, size=34)
        self.slide_in(q, [0, -2.72, 0], run_time=1.1)
        self.pulse([ring_l, ring_r], run_time=1.6)
        self.sway([q], run_time=2.2, dy=0.08)
        self.hook_mobs = VGroup(axes, lab_l, lab_r, ring_l, ring_r, unit, q)
        self.hook_bars = thin_l + thin_r
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.play_t(*[b.animate.set_opacity(0.30) for b in self.hook_bars],
                    self.head.animate.set_opacity(0), run_time=1.0, rate_func=smooth)
        unit_mob = self.hook_mobs[5]; self.remove(unit_mob); self.hook_mobs.remove(unit_mob)
        self.remove(self.head)
        pause = self.label("Pause. Commit first.", color=GOLD, size=32)
        self.slide_in(pause, [-4.55, 2.62, 0], run_time=1.0)
        pq = self.label("Taller peak — or flatter?", color=TEXT_LIGHT, size=32)
        self.slide_in(pq, [3.35, 2.62, 0], run_time=1.0)
        q_tok = VGroup(Circle(radius=0.36, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                       self.label("?", color=INK_DARK, size=38))
        q_tok.move_to([-3.4, 0.75, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [0, 1.15, 0], angle=-0.35), run_time=3.2, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [3.4, 1.30, 0], angle=-0.35), run_time=3.2, rate_func=ease_in_out_sine)
        self.pulse([q_tok], run_time=1.6)
        self.sway([pause, pq], run_time=2.4, dy=0.07)
        self.predict_mobs = VGroup(pause, pq, q_tok)
        self.end_beat()

        # ---------- B03 build: dots rain into one-hour bins ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_mobs, self.hook_mobs, *self.hook_bars, run_time=1.0)
        head = self.header("One-hour bins · edge goes right")
        ax = self.axis()
        self.fade_in(ax, run_time=0.8)
        # bin outlines
        outlines = VGroup()
        for b in S["hist_w1"]:
            o = Rectangle(width=2.15, height=3.1, fill_color=SURFACE, fill_opacity=0.35,
                          stroke_color=TEXT_MUTED, stroke_width=2)
            o.move_to([(X(b["lo"]) + X(b["hi"])) / 2, BASE + 1.55, 0]); outlines.add(o)
        self.fade_in(outlines, opacity=0.9, run_time=1.0)
        # dots: exact x, stack per exact value
        stack = Counter(); dots = []
        for i, val in enumerate(values):
            k = stack[val]; stack[val] += 1
            d = Dot(radius=0.13, color=CORAL if val == 7.0 else PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([X(val), 3.0, 0]); d.target_pos = [X(val), BASE + 0.24 + k * 0.30, 0]
            dots.append(d); self.add(d)
        order = sorted(range(len(dots)), key=lambda i: (i * 29) % 56)
        self.play_t(LaggedStart(*[dots[i].animate.move_to(dots[i].target_pos) for i in order],
                                lag_ratio=0.025), run_time=5.0, rate_func=ease_out_bounce)
        edge = DashedLine([X(7), BASE, 0], [X(7), BASE + 3.1, 0], color=GOLD, stroke_width=4)
        self.play_t(Create(edge), run_time=1.0, rate_func=smooth)
        edge_lab = self.label("7.0 joins [7, 8)", color=GOLD, size=25)
        self.slide_in(edge_lab, [X(7) + 1.35, 1.55, 0], run_time=0.9)
        counts = VGroup()
        for b in S["hist_w1"]:
            lab = self.label(str(b["count"]), color=CYAN, size=32)
            lab.move_to([(X(b["lo"]) + X(b["hi"])) / 2, BASE + b["density"] * DY + 0.38, 0])
            counts.add(lab)
        self.fade_in(counts, run_time=1.2)
        bars = [self.bar_rect(b["lo"], b["hi"], b["density"], CYAN, opacity=0.55) for b in S["hist_w1"]]
        thins = [self.thin(r) for r in bars]
        for t in thins: self.add(t)
        self.play_t(LaggedStart(*[t.animate.become(r) for t, r in zip(thins, bars)], lag_ratio=0.12),
                    outlines.animate.set_opacity(0), run_time=3.0, rate_func=ease_out_cubic)
        self.remove(outlines)
        total_lab = self.label("7 + 19 + 25 + 4 + 1 = 56", color=TEXT_LIGHT, size=28)
        self.slide_in(total_lab, [0, 2.45, 0], run_time=1.0)
        self.play_t(*[d.animate.set_opacity(0.25) for d in dots], run_time=1.2, rate_func=smooth)
        self.sway([total_lab, edge_lab], run_time=2.2, dy=0.07)
        self.bars, self.dots = thins, dots
        self.stage = VGroup(ax, edge, edge_lab, counts, total_lab)
        self.head = head
        self.end_beat()

        # ---------- B04 morph: split each bar in half ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, *self.dots, run_time=1.0)
        head = self.header("Split each bin · what survives?")
        ax = self.axis(); self.fade_in(ax, run_time=0.8)
        wlab = self.label("width 1.0 h", color=CYAN, size=27)
        self.slide_in(wlab, [4.55, 2.5, 0], run_time=0.9)
        # half bars starting at parent density
        halves, targets = [], []
        w05 = S["hist_w05"] + [dict(lo=9.5, hi=10.0, count=0, density=0.0)]
        for parent, pair in zip(S["hist_w1"], [w05[i:i + 2] for i in range(0, 10, 2)]):
            for b in pair:
                halves.append(self.bar_rect(b["lo"], b["hi"], parent["density"], CYAN, opacity=0.55))
                targets.append(self.bar_rect(b["lo"], b["hi"], b["density"], PASTEL_PURPLE, opacity=0.88))
        for h in halves: h.set_opacity(0); self.add(h)
        self.play_t(*[h.animate.set_opacity(0.55) for h in halves],
                    *[b.animate.set_opacity(0) for b in self.bars], run_time=1.4, rate_func=smooth)
        for b in self.bars: self.remove(b)
        self.play_t(LaggedStart(*[h.animate.become(t) for h, t in zip(halves, targets)],
                                lag_ratio=0.08), run_time=4.2, rate_func=ease_in_out_sine)
        wlab2 = self.label("width 0.5 h · peak 0.571", color=PASTEL_PURPLE, size=27)
        self.play_t(wlab.animate.become(wlab2.move_to([4.15, 2.5, 0])), run_time=1.0, rate_func=smooth)
        ring = Circle(radius=0.62, color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([(X(7) + X(7.5)) / 2, BASE + S["peak_w05"] * DY, 0])
        surv = self.label("peak near 7 survives", color=PASTEL_GREEN, size=26)
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        self.slide_in(surv, [-3.55, 1.75, 0], run_time=0.9)
        tail = Line([X(8.5), BASE + 0.55, 0], [X(10), BASE + 0.55, 0], color=PASTEL_GREEN, stroke_width=4)
        tail_lab = self.label("thin beyond 8.5 survives", color=PASTEL_GREEN, size=24)
        self.play_t(Create(tail), run_time=1.0, rate_func=smooth)
        self.slide_in(tail_lab, [3.85, 0.15, 0], run_time=0.9)
        bump = self.label("one-width bumps? interrogate", color=PASTEL_PEACH, size=25)
        self.slide_in(bump, [-3.35, 2.55, 0], run_time=0.9)
        self.pulse([ring], run_time=1.6)
        self.sway([surv, bump], run_time=2.4, dy=0.07)
        self.bars = halves
        self.stage = VGroup(ax, wlab, ring, surv, tail, tail_lab, bump)
        self.head = head
        self.end_beat()

        # ---------- B05 formalise density / area ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, run_time=1.0)
        head = self.header("Height per hour · area is share")
        ax = self.axis(); self.fade_in(ax, run_time=0.8)
        peak_i = 4  # [7,7.5) count 16
        self.play_t(*[b.animate.set_opacity(0.35 if i != peak_i else 0.95)
                      for i, b in enumerate(self.bars)], run_time=1.2, rate_func=smooth)
        self.play_t(self.bars[peak_i].animate.set_color(GOLD), run_time=1.0, rate_func=smooth)
        eq1 = MathTex(r"h_j=\frac{c_j}{n\,w_j}", color=TEXT_LIGHT).scale(1.15)
        eq1.move_to([-3.55, 2.15, 0]); eq1.set_opacity(0); self.add(eq1)
        self.play_t(eq1.animate.set_opacity(1).shift(UP * 0.25), run_time=1.6, rate_func=ease_out_cubic)
        chip = self.label("16 in [7, 7.5)", color=GOLD, size=27)
        self.slide_in(chip, [3.25, 2.15, 0], run_time=0.9)
        brace_w = Line([X(7), BASE - 0.55, 0], [X(7.5), BASE - 0.55, 0], color=GOLD, stroke_width=5)
        w_lab = self.label("width 0.5", color=GOLD, size=23); w_lab.move_to([(X(7) + X(7.5)) / 2, BASE - 0.92, 0])
        self.play_t(Create(brace_w), run_time=0.9, rate_func=smooth)
        self.fade_in(w_lab, run_time=0.7)
        eq2 = MathTex(r"\text{area}=h_j\,w_j=\frac{c_j}{n}", color=GOLD).scale(1.15)
        eq2.move_to([-3.45, 1.05, 0]); eq2.set_opacity(0); self.add(eq2)
        self.play_t(eq2.animate.set_opacity(1).shift(UP * 0.25), run_time=1.6, rate_func=ease_out_cubic)
        area_lab = self.label("area = 16/56", color=GOLD, size=29)
        self.slide_in(area_lab, [3.25, 1.05, 0], run_time=0.9)
        self.pulse([self.bars[peak_i]], run_time=1.5, factor=1.06)
        self.play_t(*[b.animate.set_opacity(0.85) for b in self.bars], run_time=1.4, rate_func=smooth)
        total = self.label("all areas sum to 1", color=PASTEL_GREEN, size=30)
        total.move_to([2.35, 2.82, 0]); self.fade_in(total, run_time=1.0)
        self.pulse([self.bars[peak_i]], run_time=1.6, factor=1.06)
        self.sway([chip, area_lab], run_time=2.2, dy=0.07)
        self.sway([eq1, eq2, total], run_time=2.6, dy=0.06)
        self.stage = VGroup(ax, eq1, eq2, chip, brace_w, w_lab, area_lab, total)
        self.head = head
        self.end_beat()

        # ---------- B06 unequal bins: merge tail ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, run_time=1.0)
        head = self.header("Unequal bins · short because wide")
        ax = self.axis(); self.fade_in(ax, run_time=0.8)
        # segment targets: each half-bar takes its unequal parent density
        seg_density = [0.125, 0.125, 19 / 56, 19 / 56, 25 / 56, 25 / 56,
                       U["last_density"], U["last_density"], U["last_density"], U["last_density"]]
        targets = []
        bounds = [(5 + 0.5 * i, 5.5 + 0.5 * i) for i in range(10)]
        for (lo, hi), d in zip(bounds, seg_density):
            targets.append(self.bar_rect(lo, hi, d, CYAN, opacity=0.88))
        self.play_t(LaggedStart(*[b.animate.become(t) for b, t in zip(self.bars, targets)],
                                lag_ratio=0.07), run_time=4.0, rate_func=ease_in_out_sine)
        # merged bins are single bars: swap half-segments for seam-free rects
        merged = [self.bar_rect(b["lo"], b["hi"], b["density"], CYAN, opacity=0.88)
                  for b in U["bins"]]
        for m in merged: self.add(m)
        self.remove(*self.bars)
        self.bars = merged
        wide = Rectangle(width=2 * 2.2 - 0.05, height=max(U["last_density"] * DY, 0.05),
                         fill_opacity=0, stroke_color=GOLD, stroke_width=5)
        wide.move_to([(X(8) + X(10)) / 2, BASE + max(U["last_density"] * DY, 0.05) / 2, 0])
        self.play_t(Create(wide), run_time=1.2, rate_func=smooth)
        dots5 = []
        for k in range(5):
            d = Dot(radius=0.13, color=GOLD, fill_opacity=0.95)
            d.move_to([X(8.35) + k * 0.55, 1.6, 0]); dots5.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to([X(8.35) + k * 0.55, BASE + 0.42, 0])
                                  for k, d in enumerate(dots5)], lag_ratio=0.15),
                    run_time=2.2, rate_func=ease_out_bounce)
        h_lab = self.label("height 0.045 per hour", color=TEXT_LIGHT, size=27)
        self.slide_in(h_lab, [3.55, 1.85, 0], run_time=0.9)
        a_lab = self.label("area 0.089 = 5/56", color=GOLD, size=29)
        self.slide_in(a_lab, [3.55, 1.05, 0], run_time=0.9)
        slot_lab = self.label("[8, 10) · five students", color=TEXT_MUTED, size=25)
        self.slide_in(slot_lab, [3.55, 2.6, 0], run_time=0.9)
        self.pulse([wide], run_time=1.6, factor=1.05)
        self.sway([h_lab, a_lab], run_time=2.2, dy=0.07)
        self.stage = VGroup(ax, wide, h_lab, a_lab, slot_lab, *dots5)
        self.head = head
        self.end_beat()

        # ---------- B07 dotplot: every value ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, run_time=1.0)
        head = self.header("Every value back on stage")
        ax = self.axis(ticks=(5, 6, 7, 8, 9)); self.fade_in(ax, run_time=0.8)
        self.play_t(*[b.animate.set_opacity(0) for b in self.bars], run_time=1.6, rate_func=smooth)
        for b in self.bars: self.remove(b)
        stack = Counter(); dots = []
        for val in values:
            k = stack[val]; stack[val] += 1
            d = Dot(radius=0.13, color=CORAL if val == 9.0 else PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([X(val), 2.9, 0]); d.target_pos = [X(val), BASE + 0.24 + k * 0.30, 0]
            dots.append(d); self.add(d)
        order = sorted(range(len(dots)), key=lambda i: (i * 31) % 56)
        self.play_t(LaggedStart(*[dots[i].animate.move_to(dots[i].target_pos) for i in order],
                                lag_ratio=0.025), run_time=5.0, rate_func=ease_out_bounce)
        ring7 = Circle(radius=0.52, color=GOLD, stroke_width=4)
        ring7.move_to([X(7.0), BASE + 0.24 + 2.5 * 0.30, 0])
        lab7 = self.label("six at 7.0 · rounding", color=GOLD, size=26)
        self.play_t(Create(ring7), run_time=1.1, rate_func=smooth)
        self.slide_in(lab7, [-3.6, 1.9, 0], run_time=0.9)
        ring9 = Circle(radius=0.42, color=CORAL, stroke_width=4)
        ring9.move_to([X(9.0), BASE + 0.24, 0])
        lab9 = self.label("lone 9.0 · inspect it", color=CORAL, size=26)
        self.play_t(Create(ring9), run_time=1.1, rate_func=smooth)
        self.slide_in(lab9, [3.9, 1.15, 0], run_time=0.9)
        med = Line([X(7.0), BASE, 0], [X(7.0), BASE + 2.35, 0], color=PASTEL_GREEN, stroke_width=4)
        mean = DashedLine([X(S["mean"]), BASE, 0], [X(S["mean"]), BASE + 2.35, 0],
                          color=PASTEL_PEACH, stroke_width=4)
        self.play_t(Create(med), Create(mean), run_time=1.4, rate_func=smooth)
        mm = self.label("median 7.0 · mean 6.91", color=TEXT_LIGHT, size=26)
        self.slide_in(mm, [2.75, 2.55, 0], run_time=0.9)
        shape = self.label("one peak · roughly symmetric", color=TEXT_MUTED, size=24)
        self.slide_in(shape, [-3.85, 2.55, 0], run_time=0.9)
        self.pulse([ring7, ring9], run_time=1.6)
        self.sway([mm, shape], run_time=2.4, dy=0.07)
        self.stage = VGroup(ax, ring7, lab7, ring9, lab9, med, mean, mm, shape, *dots)
        self.head = head
        self.end_beat()

        # ---------- B08 schematic modality / skew ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        head = self.header("Peaks, tails, shape words")
        sign = self.signpost("SCHEMATIC · not data", color=PASTEL_PEACH)
        def curve(cx, kind, color):
            pts = []
            for i in range(61):
                x = i / 60
                if kind == "uni": y = math.exp(-((x - 0.5) ** 2) / 0.03)
                elif kind == "bi": y = 0.92 * math.exp(-((x - 0.30) ** 2) / 0.012) + 0.92 * math.exp(-((x - 0.72) ** 2) / 0.012)
                else: y = (x ** 1.5) * math.exp(-x * 4.5) * 4.4 if x > 0 else 0
                pts.append([cx - 1.7 + x * 3.4, -1.25 + y * 2.2, 0])
            vm = VMobject(color=color, stroke_width=6); vm.set_points_smoothly(pts)
            base = Line([cx - 1.85, -1.25, 0], [cx + 1.85, -1.25, 0], color=TEXT_MUTED, stroke_width=3)
            return VGroup(base, vm)
        panels = []
        for cx, kind, col, lab in [(-4.25, "uni", CYAN, "unimodal"),
                                   (0, "bi", PASTEL_PURPLE, "bimodal · two groups?"),
                                   (4.25, "right", PASTEL_PEACH, "right skewed")]:
            c = curve(cx, kind, col)
            t = self.label(lab, color=col, size=25); t.move_to([cx, 1.55, 0])
            panels.append(VGroup(c, t))
        for p in panels:
            p.shift(DOWN * 0.6).set_opacity(0); self.add(p)
            self.play_t(p.animate.shift(UP * 0.6).set_opacity(1), run_time=1.8, rate_func=ease_out_cubic)
        valley = Dot(radius=0.16, color=GOLD, fill_opacity=1); valley.move_to([0.05, 0.95, 0]); self.add(valley)
        self.play_t(valley.animate.move_to([0.05, -0.95, 0]), run_time=1.8, rate_func=ease_out_bounce)
        v_lab = self.label("mean in the valley", color=GOLD, size=24)
        self.slide_in(v_lab, [0, -2.05, 0], run_time=0.9)
        wait_lab = self.label("waits stretch rightward", color=TEXT_LIGHT, size=25)
        self.slide_in(wait_lab, [4.25, 2.15, 0], run_time=0.9)
        heavy = self.label("heavy tails · extremes less surprising", color=CORAL, size=25)
        self.slide_in(heavy, [0.6, 2.72, 0], run_time=0.9)
        self.sway(panels, run_time=2.6, dy=0.06)
        self.pulse([valley], run_time=1.6, factor=1.4)
        self.sway([heavy, wait_lab], run_time=2.2, dy=0.07)
        self.stage = VGroup(valley, v_lab, wait_lab, heavy, *panels)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 trap: counterexample ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        head = self.header("The trap · usually is not always")
        sign = self.signpost("SYNTHETIC · n = 10")
        def X2(val): return -5.4 + (val - 4.0) * 0.9
        ax = Line([-5.9, BASE, 0], [5.9, BASE, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(ax, run_time=0.8)
        stack = Counter(); dots = []
        for val in C["values"]:
            k = stack[val]; stack[val] += 1
            d = Dot(radius=0.17, color=CORAL if val == 15 else PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([X2(val), 2.9, 0]); d.target_pos = [X2(val), BASE + 0.28 + k * 0.44, 0]
            dots.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.12),
                    run_time=3.4, rate_func=ease_out_bounce)
        labs = VGroup()
        for val, txt in [(5, "3 at 5"), (9, "6 at 9"), (15, "1 at 15")]:
            lab = self.label(txt, color=TEXT_MUTED, size=25); lab.move_to([X2(val), BASE - 0.42, 0]); labs.add(lab)
        self.fade_in(labs, run_time=1.0)
        tail = Line([X2(9) + 0.3, BASE + 0.28, 0], [X2(15) - 0.3, BASE + 0.28, 0],
                    color=CORAL, stroke_width=4)
        self.play_t(Create(tail), run_time=1.2, rate_func=smooth)
        tail_lab = self.label("right tail", color=CORAL, size=26)
        self.slide_in(tail_lab, [2.9, -0.55, 0], run_time=0.9)
        med = Line([X2(9.0), BASE, 0], [X2(9.0), 1.35, 0], color=PASTEL_GREEN, stroke_width=5)
        med_lab = self.label("median 9.0", color=PASTEL_GREEN, size=28); med_lab.move_to([X2(9.0) + 1.05, 1.65, 0])
        self.play_t(Create(med), run_time=1.1, rate_func=smooth)
        self.fade_in(med_lab, run_time=0.8)
        mean = DashedLine([X2(9.0), BASE, 0], [X2(9.0), 1.35, 0], color=CORAL, stroke_width=5)
        self.add(mean)
        mean_lab = self.label("mean 8.4", color=CORAL, size=28); mean_lab.move_to([X2(9.0) + 1.05, 1.65, 0])
        mean_lab.set_opacity(0); self.add(mean_lab)
        self.play_t(mean.animate.shift(LEFT * (X2(9.0) - X2(8.4))),
                    mean_lab.animate.set_opacity(1).move_to([X2(8.4) - 1.05, 1.65, 0]),
                    run_time=2.2, rate_func=ease_in_out_sine)
        mass = self.label("six nines outweigh one far value", color=TEXT_LIGHT, size=27)
        self.slide_in(mass, [1.9, 2.55, 0], run_time=1.0)
        self.pulse([dots[-1]], run_time=1.5, factor=1.35)
        self.sway([mass, tail_lab], run_time=2.4, dy=0.07)
        self.stage = VGroup(ax, labs, tail, tail_lab, med, med_lab, mean, mean_lab, mass, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 harder variant: clinic, unsolved ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC clinic · n = 48")
        head = self.header("Harder variant · left unanswered")
        def X3(minutes): return -5.8 + minutes * (11.6 / 150.0)
        ax = Line([X3(0) - 0.2, BASE, 0], [X3(150) + 0.2, BASE, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(ax, run_time=0.8)
        slots = VGroup(); count_labs = VGroup(); tick_labs = VGroup()
        for b in v["clinic"]["bins"]:
            w = X3(b["hi"]) - X3(b["lo"]) - 0.06
            last = b["lo"] == 90
            slot = Rectangle(width=w, height=2.5, fill_color=SURFACE,
                             fill_opacity=0.45,
                             stroke_color=GOLD if last else TEXT_MUTED, stroke_width=3 if last else 2)
            slot.move_to([(X3(b["lo"]) + X3(b["hi"])) / 2, BASE + 1.25, 0]); slots.add(slot)
            lab = self.label(str(b["count"]), color=GOLD if last else CYAN, size=30)
            lab.move_to([(X3(b["lo"]) + X3(b["hi"])) / 2, BASE + 2.85, 0]); count_labs.add(lab)
            tick = self.label(f"{b['lo']:g}", color=TEXT_MUTED, size=21)
            tick.move_to([X3(b["lo"]), BASE - 0.35, 0]); tick_labs.add(tick)
        tick150 = self.label("150", color=TEXT_MUTED, size=21); tick150.move_to([X3(150), BASE - 0.35, 0])
        tick_labs.add(tick150)
        for s in slots: s.shift(DOWN * 0.5).set_opacity(0)
        self.add(slots)
        self.play_t(LaggedStart(*[s.animate.shift(UP * 0.5).set_opacity(1) for s in slots],
                                lag_ratio=0.14), run_time=2.8, rate_func=ease_out_cubic)
        self.fade_in(count_labs, run_time=1.0)
        self.fade_in(tick_labs, run_time=0.9)
        unit = self.label("waiting time · minutes", color=TEXT_MUTED, size=24)
        self.slide_in(unit, [0, BASE - 0.95, 0], run_time=0.9)
        lone = Dot(radius=0.16, color=GOLD, fill_opacity=1)
        lone.move_to([(X3(90) + X3(150)) / 2, 2.6, 0]); self.add(lone)
        self.play_t(lone.animate.move_to([(X3(90) + X3(150)) / 2, BASE + 0.35, 0]),
                    run_time=1.8, rate_func=ease_out_bounce)
        q_tok = VGroup(Circle(radius=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                       self.label("?", color=INK_DARK, size=40))
        q_tok.move_to([(X3(90) + X3(150)) / 2, BASE + 1.55, 0]); q_tok.set_opacity(0); self.add(q_tok)
        self.play_t(q_tok.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        ask = self.label("How tall? What share?", color=TEXT_LIGHT, size=30)
        self.slide_in(ask, [3.45, 2.55, 0], run_time=1.0)
        self.pulse([q_tok, slots[-1]], run_time=1.8, factor=1.12)
        self.sway([ask], run_time=2.2, dy=0.08)
        self.stage = VGroup(ax, slots, count_labs, tick_labs, unit, lone, q_tok, ask)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B11 takeaway ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        # dim morphing histogram behind
        back = [self.bar_rect(b["lo"], b["hi"], b["density"], CYAN, opacity=0.20)
                for b in S["hist_w1"]]
        for r in back: r.set_opacity(0); self.add(r)
        self.play_t(*[r.animate.set_opacity(0.20) for r in back], run_time=1.4, rate_func=smooth)
        line1 = self.label("Shape belongs jointly to", color=TEXT_MUTED, size=34)
        line2 = self.label("values and binning.", color=TEXT_LIGHT, size=46)
        line1.move_to([0, 2.15, 0]); line2.move_to([0, 1.35, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), line2.animate.set_opacity(1),
                    run_time=1.6, rate_func=smooth)
        rule = Line([-3.4, 0.55, 0], [-3.4, 0.55, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, 0.55, 0], [3.4, 0.55, 0],
                                             color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        line3 = self.label("Two widths · area · survivors only", color=GOLD, size=32)
        line3.move_to([0, -0.25, 0]); line3.set_opacity(0); self.add(line3)
        self.play_t(line3.animate.set_opacity(1).shift(UP * 0.2), run_time=1.4, rate_func=ease_out_cubic)
        # background bars split-morph dimly
        halves = []
        w05 = S["hist_w05"] + [dict(lo=9.5, hi=10.0, count=0, density=0.0)]
        for b in w05:
            halves.append(self.bar_rect(b["lo"], b["hi"], b["density"], PASTEL_PURPLE, opacity=0.20))
        for h in halves: h.set_opacity(0); self.add(h)
        self.play_t(*[h.animate.set_opacity(0.20) for h in halves],
                    *[r.animate.set_opacity(0) for r in back], run_time=2.2, rate_func=smooth)
        self.sway([line2, line3], run_time=2.4, dy=0.07)
        self.takeaway_mobs = VGroup(line1, line2, rule, line3, *halves)
        self.end_beat()

        # ---------- B12 credits ----------
        self.start_beat(beat["B12"])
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
