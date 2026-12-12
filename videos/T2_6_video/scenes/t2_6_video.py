import pathlib, sys, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_in_sine, ease_out_bounce,
    ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Rebuild v5: ONE insight — MOE shrinks like 1/sqrt(n); quadrupling n halves it;
# the margin prices sampling scatter only, never bias.
SERIF = "DejaVu Serif"
INK_DARK = "#1e1e2e"
PHAT = "p̂"

class T2_6_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.85,"B02":1.45,"B03":1.63,"B04":1.825,"B05":1.985,"B06":1.585,
                   "B07":1.438,"B08":1.40,"B09":1.62,"B10":1.64,"B11":1.74,"B12":1.67}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def fade_out(self, *mobs, run_time=0.6):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs], run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def clear_stage(self, run_time=0.6):
        if self.mobjects:
            self.fade_out(*list(self.mobjects), run_time=run_time)

    def slide_in(self, mob, target, run_time=0.7):
        mob.move_to([-7.11 + mob.width / 2 + 0.35, target[1], 0])
        if mob.get_center()[0] > target[0]:
            mob.move_to([target[0] - 2.0, target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def rise_in(self, mob, target, run_time=0.6):
        mob.move_to([target[0], target[1] - 0.55, 0]); mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.move_to(target).set_opacity(1), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def header(self, text, color=CYAN, size=31, y=3.25):
        return self.slide_in(self.label(text, color=color, size=size), [0, y, 0], run_time=0.8)

    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def token(self, text, color, radius=0.38):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
        t = Text(str(text), font=SERIF, color=INK_DARK).scale(0.6)
        if t.width > radius * 1.7:
            t.scale(radius * 1.7 / t.width)
        return VGroup(c, t)

    def hop(self, mobs, run_time=0.6, height=0.16):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def arc(self, mob, target, run_time=1.3, angle=0.4):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        self.play_t(MoveAlongPath(mob, path), run_time=run_time, rate_func=ease_in_out_sine)

    def interval(self, xlo, xhi, y, color=CYAN, centre=None):
        line = Line([xlo, y, 0], [xhi, y, 0], color=color, stroke_width=9)
        capl = Line([xlo, y - 0.28, 0], [xlo, y + 0.28, 0], color=color, stroke_width=7)
        capr = Line([xhi, y - 0.28, 0], [xhi, y + 0.28, 0], color=color, stroke_width=7)
        parts = [line, capl, capr]
        if centre is not None:
            parts.append(Dot(radius=0.16, color=GOLD).move_to([centre, y, 0]))
        return VGroup(*parts)

    def grow_interval(self, grp, run_time=1.3):
        line, capl, capr = grp[0], grp[1], grp[2]
        self.play_t(Create(line), run_time=run_time * 0.7, rate_func=ease_out_cubic)
        rest = list(grp[1:])
        for m in rest:
            m.set_opacity(0); self.add(m)
        self.play_t(*[m.animate.set_opacity(1) for m in rest],
                    run_time=run_time * 0.3, rate_func=smooth)

    def axis_line(self, y=-1.9, xlo=-5.4, xhi=5.4, run_time=0.8):
        ax = Line([xlo, y, 0], [xhi, y, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(ax), run_time=run_time, rate_func=smooth)
        return ax

    def ticks(self, pairs, y, size=24):
        for x, lab in pairs:
            t = self.label(lab, color=TEXT_MUTED, size=size)
            t.move_to([x, y, 0]); t.set_opacity(0); self.add(t)
            self.play_t(t.animate.set_opacity(1), run_time=0.3, rate_func=smooth)

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        rng = random.Random(26)

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.85, 0])
        title = self.label("The Square-Root Exchange Rate", color=TEXT_LIGHT, size=52); title.move_to([0, 1.95, 0])
        topic = self.label("Topic 2.6 · Proportions and margin of error", color=TEXT_MUTED, size=29); topic.move_to([0, 1.05, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: Marist 66% +/- 3, n x4 ? ----------
        self.start_beat(beat["B01"])
        self.header("Marist Poll · n = 1,018 adults")
        def MX(x): return -5.2 + (x - 0.58) / 0.16 * 10.4
        self.axis_line(y=-0.55)
        self.ticks([(MX(0.60), "0.60"), (MX(0.66), "0.66"), (MX(0.72), "0.72")], y=-1.15)
        centre = self.token("66%", GOLD, radius=0.52); centre.move_to([MX(0.66), 0.75, 0])
        centre.shift(DOWN * 1.8); self.add(centre)
        self.play_t(centre.animate.shift(UP * 1.8), run_time=1.0, rate_func=ease_out_bounce)
        iv = self.interval(MX(0.631), MX(0.689), -0.55, color=CYAN, centre=MX(0.66))
        self.grow_interval(iv, run_time=1.4)
        lab = self.label("± 3 percentage points", color=CYAN, size=30)
        self.slide_in(lab, [MX(0.66), -1.95, 0], run_time=0.7)
        crowd = VGroup()
        for i in range(16):
            d = Dot(radius=0.12, color=PASTEL_BLUE)
            d.move_to([3.1 + (i % 8) * 0.38, 2.15 - (i // 8) * 0.38, 0]); crowd.add(d)
        starts = []
        for d in crowd:
            t = d.get_center().copy(); d.move_to([-4.9, 2.0, 0]); starts.append((d, t))
        self.add(crowd)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.06),
                    run_time=2.6, rate_func=ease_in_out_sine)
        nlab = self.label("sample × 4 ?", color=GOLD, size=32)
        self.slide_in(nlab, [4.35, 1.05, 0], run_time=0.8)
        q = self.token("?", GOLD, radius=0.4); q.move_to([-4.6, 0.85, 0]); self.add(q)
        self.hop([q], run_time=0.7, height=0.2)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.clear_stage()
        card_q = self.label("Half, quarter, or unchanged?", color=TEXT_LIGHT, size=40)
        card_p = self.label("Pause. Commit first.", color=GOLD, size=32)
        card_q.move_to([0, 1.7, 0]); card_p.move_to([0, 0.85, 0])
        card = VGroup(card_q, card_p); card.shift(DOWN * 2.0)
        self.play_t(card.animate.shift(UP * 2.0), run_time=1.3, rate_func=ease_out_cubic)
        opts = []
        for txt, col, x in (("½", PASTEL_GREEN, -3.6), ("¼", CYAN, 0.0), ("= ", CORAL, 3.6)):
            tok = self.token(txt.strip(), col, radius=0.55); tok.move_to([x, -0.85, 0])
            tok.shift(DOWN * 1.7); self.add(tok); opts.append(tok)
        self.play_t(*[o.animate.shift(UP * 1.7) for o in opts], run_time=1.5, rate_func=ease_out_bounce)
        for txt, col, x in (("halve", PASTEL_GREEN, -3.6), ("quarter", CYAN, 0.0), ("stay", CORAL, 3.6)):
            lab = self.label(txt, color=col, size=28)
            self.slide_in(lab, [x, -1.95, 0], run_time=0.7)
        q = self.token("?", GOLD, radius=0.36); q.move_to([-3.6, 0.05, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([3.6, 0.05, 0]), angle=-0.25)
        self.play_t(MoveAlongPath(q, path), run_time=3.0, rate_func=ease_in_out_sine)
        self.hop([opts[0]], run_time=0.6, height=0.14)
        self.end_beat()

        # ---------- B03 synthetic commute counts + 0/1 strip ----------
        self.start_beat(beat["B03"])
        self.clear_stage()
        self.header("synthetic commute survey", color=GOLD)
        base_y = -1.85
        bars = []
        for x, h, col in ((-2.9, 2.32, CYAN), (0.4, 3.2, TEXT_MUTED)):
            bar = Rectangle(width=1.7, height=h, fill_color=col, fill_opacity=0.9, stroke_color=col)
            bar.move_to([x, base_y + h / 2, 0]); bars.append(bar); self.add(bar)
        self.play_t(*[GrowFromEdge(b, DOWN) for b in bars], run_time=1.5, rate_func=ease_out_cubic)
        count_labs = []
        for txt, x, y in (("252 long", -2.9, base_y + 2.32 + 0.42), ("348 shorter", 0.4, base_y + 3.2 + 0.42)):
            lab = self.label(txt, color=TEXT_LIGHT, size=29)
            self.slide_in(lab, [x, y, 0], run_time=0.7); count_labs.append(lab)
        stream = VGroup()
        for i in range(18):
            d = Dot(radius=0.11, color=CYAN if i < 8 else TEXT_MUTED)
            d.move_to([-5.6, 2.3 - (i % 3) * 0.4, 0]); stream.add(d)
        targets = [np.array([-2.9 + rng.uniform(-0.6, 0.6), rng.uniform(-1.4, 0.1), 0]) if i < 8
                   else np.array([0.4 + rng.uniform(-0.6, 0.6), rng.uniform(-1.4, 0.9), 0]) for i in range(18)]
        self.add(stream)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in zip(stream, targets)], lag_ratio=0.05),
                    run_time=2.8, rate_func=ease_in_out_sine)
        phat = self.token("0.42", GOLD, radius=0.52); phat.move_to([3.9, 0.55, 0])
        phat.shift(DOWN * 1.7); self.add(phat)
        self.play_t(phat.animate.shift(UP * 1.7), run_time=1.0, rate_func=ease_out_bounce)
        plab = self.label(f"{PHAT} = 252 / 600", color=GOLD, size=30)
        self.slide_in(plab, [3.9, -0.55, 0], run_time=0.7)
        # act 2: synthetic 0/1 strip
        self.fade_out(*bars, *count_labs, stream, phat, plab, run_time=0.6)
        slab = self.label("synthetic strip · nine 1s in 20", color=GOLD, size=30)
        self.slide_in(slab, [0, 1.95, 0], run_time=0.7)
        strip = VGroup()
        pattern = v["strip"]["pattern"]
        for i, val in enumerate(pattern):
            tok = self.token(str(val), GOLD if val else SURFACE, radius=0.34)
            if not val:
                tok[1].set_color(TEXT_LIGHT)
            tok.move_to([-4.95 + (i % 10) * 1.1, 0.75 - (i // 10) * 1.05, 0])
            strip.add(tok)
        starts = []
        for tok in strip:
            t = tok.get_center().copy(); tok.move_to([t[0], t[1] - 0.85, 0])
            tok.set_opacity(0); starts.append((tok, t))
        self.add(strip)
        self.play_t(LaggedStart(*[tok.animate.move_to(t).set_opacity(1) for tok, t in starts],
                                lag_ratio=0.05),
                    run_time=2.6, rate_func=ease_out_bounce)
        ones = [strip[i] for i, val in enumerate(pattern) if val]
        self.play_t(*[o.animate.shift(UP * 0.18) for o in ones], run_time=0.6, rate_func=ease_out_sine)
        self.play_t(*[o.animate.shift(DOWN * 0.18) for o in ones], run_time=0.6, rate_func=ease_in_sine)
        mean_lab = self.label(f"mean of 0/1 = {PHAT} = 0.45", color=CYAN, size=31)
        self.slide_in(mean_lab, [0, -1.55, 0], run_time=0.8)
        self.end_beat()

        # ---------- B04 repeated sampling scatter ----------
        self.start_beat(beat["B04"])
        self.clear_stage()
        self.header("synthetic · hypothetical p = 0.42, n = 600", color=GOLD, size=30)
        def SX(x): return -5.2 + (x - 0.34) / 0.16 * 10.4
        self.axis_line(y=-1.95)
        self.ticks([(SX(0.36), "0.36"), (SX(0.42), "0.42"), (SX(0.48), "0.48")], y=-2.5)
        dots = VGroup(); finals = []
        for i in range(42):
            x = min(0.495, max(0.345, rng.gauss(0.42, 0.02)))
            finals.append(np.array([SX(x), -1.55 + rng.uniform(0, 0.55), 0]))
            d = Dot(radius=0.11, color=CYAN); d.move_to([rng.uniform(-5, 5), 3.7, 0]); dots.add(d)
        self.add(dots)
        self.play_t(LaggedStart(*[d.animate.move_to(f) for d, f in zip(dots, finals)], lag_ratio=0.04),
                    run_time=3.4, rate_func=ease_in_out_sine)
        xs = v["scatter"]["density_x"]; ys = v["scatter"]["density_y"]
        pts = [np.array([SX(x), -0.55 + y * 0.115, 0]) for x, y in zip(xs, ys)]
        curve = VMobject(color=PASTEL_BLUE, stroke_width=6); curve.set_points_smoothly(pts)
        self.play_t(Create(curve), run_time=2.6, rate_func=smooth)
        band_pts = [p for p, x in zip(pts, xs) if 0.381 <= x <= 0.459]
        band = VMobject(fill_color=CYAN, fill_opacity=0.28, stroke_width=0)
        band.set_points_as_corners([np.array([SX(0.381), -0.55, 0])] + band_pts +
                                   [np.array([SX(0.459), -0.55, 0])])
        band.set_fill(opacity=0); self.add(band)
        self.play_t(band.animate.set_fill(opacity=0.28), run_time=1.2, rate_func=smooth)
        centre = DashedLine([SX(0.42), -1.95, 0], [SX(0.42), 1.95, 0], color=GOLD,
                            stroke_width=4, dash_length=0.14)
        self.play_t(Create(centre), run_time=0.8, rate_func=smooth)
        for txt, col, x, y in (("centre p", GOLD, SX(0.42) + 1.15, 1.95),
                               ("central 95%: 0.381–0.459", CYAN, 2.9, 0.95),
                               ("typical miss ≈ 0.020", TEXT_LIGHT, -3.3, 0.95)):
            lab = self.label(txt, color=col, size=28)
            self.slide_in(lab, [x, y, 0], run_time=0.7)
        self.hop([curve], run_time=0.6, height=0.08)
        self.end_beat()

        # ---------- B05 formalise Wald ----------
        self.start_beat(beat["B05"])
        self.clear_stage()
        self.header("synthetic · Wald interval, normal approximation", color=GOLD, size=30)
        terms = [("MOE", GOLD, -4.7), ("=", TEXT_LIGHT, -3.35),
                 (f"√[{PHAT}(1−{PHAT})/n]", TEXT_LIGHT, -0.95), ("× 1.96", GOLD, 1.85),
                 ("≈ 0.0395", GOLD, 4.25)]
        mobs = []
        for txt, col, x in terms:
            m = self.label(txt, color=col, size=37); m.move_to([x, 1.95, 0]); m.shift(DOWN * 1.5)
            self.add(m); mobs.append(m)
            self.play_t(m.animate.shift(UP * 1.5), run_time=0.85, rate_func=ease_out_bounce)
        for txt, col, x in ((f"SE({PHAT}) ≈ 0.0201", CYAN, -0.95), ("margin of error", GOLD, 3.0)):
            n = self.label(txt, color=col, size=26); n.move_to([x, 1.2, 0]); n.set_opacity(0); self.add(n)
            self.play_t(n.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        def WX(x): return -5.2 + (x - 0.34) / 0.16 * 10.4
        self.axis_line(y=-0.75)
        iv = self.interval(WX(0.381), WX(0.459), -0.75, color=CYAN, centre=WX(0.42))
        self.grow_interval(iv, run_time=1.5)
        self.play_t(iv.animate.stretch(1.0, dim=0), run_time=0.8, rate_func=smooth)
        for txt, col, x, y in (("0.381", CYAN, WX(0.381), -1.45), ("0.42", GOLD, WX(0.42), -1.45),
                               ("0.459", CYAN, WX(0.459), -1.45)):
            lab = self.label(txt, color=col, size=27)
            self.rise_in(lab, [x, y, 0], run_time=0.6)
        check = self.label("counts 252 · 348, both ≥ 10", color=PASTEL_GREEN, size=26)
        self.slide_in(check, [-3.35, -2.35, 0], run_time=0.7)
        cov = self.label("≈95% of repeats capture p", color=TEXT_LIGHT, size=26)
        self.slide_in(cov, [3.45, -2.35, 0], run_time=0.7)
        self.hop([mobs[-1]], run_time=0.6, height=0.13)
        self.end_beat()

        # ---------- B06 Marist recompute + ceiling ----------
        self.start_beat(beat["B06"])
        self.clear_stage()
        self.header("Marist recomputed · Wald")
        def MX(x): return -5.2 + (x - 0.60) / 0.12 * 10.4
        self.axis_line(y=-0.85)
        self.ticks([(MX(0.62), "0.62"), (MX(0.66), "0.66"), (MX(0.70), "0.70")], y=-1.5)
        se_tok = self.token("SE", CYAN, radius=0.44); se_tok.move_to([-4.7, 1.55, 0])
        se_tok.shift(DOWN * 1.5); self.add(se_tok)
        self.play_t(se_tok.animate.shift(UP * 1.5), run_time=0.9, rate_func=ease_out_bounce)
        selab = self.label("≈ 0.0148", color=CYAN, size=30)
        self.slide_in(selab, [-3.15, 1.55, 0], run_time=0.7)
        self.arc(se_tok, [MX(0.66), 0.35, 0], run_time=1.3, angle=-0.35)
        iv = self.interval(MX(0.631), MX(0.689), -0.85, color=CYAN, centre=MX(0.66))
        self.grow_interval(iv, run_time=1.5)
        for txt, col, x in (("0.631", CYAN, MX(0.631)), ("0.689", CYAN, MX(0.689))):
            lab = self.label(txt, color=col, size=27)
            self.rise_in(lab, [x, -2.15, 0], run_time=0.6)
        moelab = self.label("margin ≈ 0.0291", color=GOLD, size=30)
        self.fade_out(se_tok, run_time=0.4)
        self.slide_in(moelab, [MX(0.66), 0.35, 0], run_time=0.7)
        # ceiling bars top right
        for i, (w, col, txt, val) in enumerate(((2.62, GOLD, "margin", "0.029"),
                                                (2.81, CORAL, "ceiling", "1/√n ≈ 0.031"))):
            y = 1.95 - i * 0.62
            bar = Rectangle(width=w, height=0.34, fill_color=col, fill_opacity=0.9, stroke_color=col)
            bar.move_to([0.2 + w / 2, y, 0]); self.add(bar)
            self.play_t(GrowFromEdge(bar, LEFT), run_time=0.9, rate_func=ease_out_cubic)
            lab = self.label(txt, color=INK_DARK, size=25)
            self.rise_in(lab, [0.2 + w / 2, y - 0.02, 0], run_time=0.6)
            vlab = self.label(val, color=col, size=26)
            self.rise_in(vlab, [0.2 + w + 1.45, y - 0.02, 0], run_time=0.6)
        rounded = self.label("66% rounded · exact count ?", color=TEXT_MUTED, size=27)
        self.slide_in(rounded, [-3.35, 0.72, 0], run_time=0.7)
        self.hop([se_tok], run_time=0.6, height=0.13)
        self.end_beat()

        # ---------- B07 exchange-rate curve ----------
        self.start_beat(beat["B07"])
        self.clear_stage()
        self.header("worst-case margin = 0.98 / √n")
        def CX(lx): return -5.0 + (lx - 2) / 2 * 9.9
        def CY(my): return -2.0 + my / 0.11 * 4.25
        xax = Line([CX(2), CY(0), 0], [CX(4), CY(0), 0], color=TEXT_MUTED, stroke_width=4)
        yax = Line([CX(2), CY(0), 0], [CX(2), CY(0.11), 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(xax), Create(yax), run_time=0.8, rate_func=smooth)
        self.ticks([(CX(2), "100"), (CX(math.log10(400)), "400"),
                    (CX(math.log10(1600)), "1,600"), (CX(math.log10(6400)), "6,400")], y=CY(0) - 0.45)
        xlab = self.label("sample size n (log scale)", color=TEXT_MUTED, size=25)
        self.slide_in(xlab, [0.4, -2.95, 0], run_time=0.6)
        pts = [np.array([CX(lx), CY(my), 0]) for lx, my in
               zip(v["moe_curve"]["dense_log10n"], v["moe_curve"]["dense_moe"])]
        curve = VMobject(color=CYAN, stroke_width=7); curve.set_points_smoothly(pts)
        self.play_t(Create(curve), run_time=3.0, rate_func=smooth)
        dot = Dot(radius=0.18, color=GOLD); dot.move_to(pts[0]); self.add(dot)
        stops = [(100, 0.098, "n=100 · 9.8 pts"), (400, 0.049, "n=400 · 4.9 pts"),
                 (1600, 0.0245, "n=1,600 · 2.45 pts")]
        prev_i = 0
        for n, my, txt in stops:
            target = np.array([CX(math.log10(n)), CY(my), 0])
            seg = VMobject(); seg.set_points_smoothly(
                [p for p in pts if p[0] <= target[0] + 0.01][prev_i:] + [target])
            self.play_t(MoveAlongPath(dot, seg), run_time=1.5, rate_func=ease_in_out_sine)
            prev_i = max(0, len([p for p in pts if p[0] <= target[0] + 0.01]) - 1)
            dash = DashedLine([CX(2), CY(my), 0], target, color=GOLD, stroke_width=3, dash_length=0.13)
            self.play_t(Create(dash), run_time=0.6, rate_func=smooth)
            lab = self.label(txt, color=GOLD, size=27)
            lx = min(3.9, target[0] + 1.55)
            self.slide_in(lab, [lx, target[1] + 0.42, 0], run_time=0.6)
        self.hop([dot], run_time=0.6, height=0.12)
        self.end_beat()

        # ---------- B08 why sqrt: variance quarters, SD halves; hill ----------
        self.start_beat(beat["B08"])
        self.clear_stage()
        self.header("why the square root?")
        terms = [(f"Var({PHAT})", CYAN, -3.6), ("=", TEXT_LIGHT, -1.8),
                 ("p(1−p) / n", TEXT_LIGHT, 0.35), ("→ ÷4", GOLD, 2.75)]
        for txt, col, x in terms:
            m = self.label(txt, color=col, size=42); m.move_to([x, 2.15, 0]); m.shift(DOWN * 1.4)
            self.add(m); self.play_t(m.animate.shift(UP * 1.4), run_time=0.8, rate_func=ease_out_bounce)
        var_bar = Rectangle(width=4.6, height=0.55, fill_color=CYAN, fill_opacity=0.92, stroke_color=CYAN)
        var_bar.move_to([-4.9 + 2.3, 0.95, 0]); var_bar.set_opacity(0); self.add(var_bar)
        sd_bar = Rectangle(width=4.6, height=0.55, fill_color=GOLD, fill_opacity=0.92, stroke_color=GOLD)
        sd_bar.move_to([-4.9 + 2.3, 0.05, 0]); sd_bar.set_opacity(0); self.add(sd_bar)
        self.play_t(var_bar.animate.set_opacity(1), sd_bar.animate.set_opacity(1),
                    run_time=0.8, rate_func=smooth)
        vlab = self.label("variance", color=CYAN, size=27); self.slide_in(vlab, [1.35, 0.95, 0], run_time=0.6)
        slab2 = self.label("SD · margin", color=GOLD, size=27); self.slide_in(slab2, [1.35, 0.05, 0], run_time=0.6)
        nlab = self.label("n × 4 →", color=TEXT_LIGHT, size=30)
        self.slide_in(nlab, [-3.6, -0.85, 0], run_time=0.6)
        self.play_t(var_bar.animate.stretch_to_fit_width(1.15).shift(LEFT * (4.6 - 1.15) / 2),
                    sd_bar.animate.stretch_to_fit_width(2.3).shift(LEFT * (4.6 - 2.3) / 2),
                    vlab.animate.shift(LEFT * 1.5), slab2.animate.shift(LEFT * 1.5),
                    run_time=2.4, rate_func=ease_in_out_sine)
        frac_labs = []
        for txt, col, x, y in (("¼", CYAN, -3.3, 0.95), ("½", GOLD, -2.15, 0.05)):
            lab = self.label(txt, color=col, size=34)
            self.rise_in(lab, [x, y, 0], run_time=0.6); frac_labs.append(lab)
        # act 2: p(1-p) hill
        self.fade_out(var_bar, sd_bar, vlab, slab2, nlab, *frac_labs, run_time=0.6)
        def HX(p): return -4.6 + p * 9.2
        def HY(q): return -2.15 + q / 0.25 * 1.75
        self.axis_line(y=-2.15, xlo=HX(0), xhi=HX(1), run_time=0.7)
        hill_pts = [np.array([HX(i / 40), HY((i / 40) * (1 - i / 40)), 0]) for i in range(41)]
        hill = VMobject(color=PASTEL_PURPLE, stroke_width=6); hill.set_points_smoothly(hill_pts)
        self.play_t(Create(hill), run_time=2.2, rate_func=smooth)
        peak = self.token("0.5", CORAL, radius=0.42); peak.move_to([HX(0.5), HY(0.25) + 0.62, 0])
        peak.shift(DOWN * 1.3); self.add(peak)
        self.play_t(peak.animate.shift(UP * 1.3), run_time=0.9, rate_func=ease_out_bounce)
        plab = self.label("p(1−p) peaks · close call, least precise", color=CORAL, size=27)
        self.slide_in(plab, [0, -2.75, 0], run_time=0.7)
        self.end_beat()

        # ---------- B09 thresholds: Marist inside vs transport above ----------
        self.start_beat(beat["B09"])
        self.clear_stage()
        self.header("judge the claim at its threshold")
        def MX(x): return -5.2 + (x - 0.60) / 0.12 * 10.4
        self.axis_line(y=0.55)
        iv = self.interval(MX(0.631), MX(0.689), 0.55, color=CYAN, centre=MX(0.66))
        self.grow_interval(iv, run_time=1.4)
        thr = DashedLine([MX(2 / 3), -0.15, 0], [MX(2 / 3), 1.45, 0], color=CORAL,
                         stroke_width=5, dash_length=0.14)
        self.play_t(Create(thr), run_time=0.8, rate_func=smooth)
        for txt, col, x, y in (("Marist 0.631–0.689", CYAN, MX(0.66), 1.85),
                               ("two thirds inside", CORAL, MX(2 / 3) + 0.4, -0.75)):
            lab = self.label(txt, color=col, size=28)
            self.slide_in(lab, [x, y, 0], run_time=0.7)
        notlab = self.label("“more than two thirds” unproven", color=TEXT_LIGHT, size=28)
        self.slide_in(notlab, [0, -1.55, 0], run_time=0.7)
        # act 2 synthetic transport
        self.clear_stage(run_time=0.6)
        self.header("synthetic transport survey · 744 / 1,200", color=GOLD, size=30)
        def TX(x): return -5.2 + (x - 0.45) / 0.25 * 10.4
        self.axis_line(y=0.35)
        self.ticks([(TX(0.50), "0.50"), (TX(0.62), "0.62")], y=-0.35)
        iv2 = self.interval(TX(0.593), TX(0.647), 0.35, color=PASTEL_GREEN, centre=TX(0.62))
        self.grow_interval(iv2, run_time=1.4)
        thr2 = DashedLine([TX(0.50), -0.35, 0], [TX(0.50), 1.35, 0], color=CORAL,
                          stroke_width=5, dash_length=0.14)
        self.play_t(Create(thr2), run_time=0.8, rate_func=smooth)
        for txt, col, x, y in (("0.593–0.647 wholly above", PASTEL_GREEN, TX(0.62), 1.55),
                               ("majority threshold", CORAL, TX(0.50) + 0.3, 1.55)):
            lab = self.label(txt, color=col, size=28)
            self.slide_in(lab, [x, y, 0], run_time=0.7)
        assume = self.label("if random · even response · neutral wording", color=TEXT_MUTED, size=27)
        self.slide_in(assume, [0, -1.55, 0], run_time=0.8)
        self.hop([iv2], run_time=0.6, height=0.1)
        self.end_beat()

        # ---------- B10 trap: narrow around wrong centre ----------
        self.start_beat(beat["B10"])
        self.clear_stage()
        self.header("synthetic · hypothetical, n = 10,000", color=GOLD, size=30)
        def BX(x): return -5.2 + (x - 0.46) / 0.16 * 10.4
        self.axis_line(y=-1.95)
        self.ticks([(BX(0.50), "0.50"), (BX(0.58), "0.58")], y=-2.5)
        truth = DashedLine([BX(0.50), -1.95, 0], [BX(0.50), 2.15, 0], color=PASTEL_GREEN,
                           stroke_width=5, dash_length=0.14)
        self.play_t(Create(truth), run_time=0.8, rate_func=smooth)
        tlab = self.label("true p", color=PASTEL_GREEN, size=28)
        self.slide_in(tlab, [BX(0.50) - 0.85, 2.15, 0], run_time=0.6)
        ivr = self.interval(BX(0.4902), BX(0.5098), 1.25, color=PASTEL_GREEN, centre=BX(0.50))
        self.grow_interval(ivr, run_time=1.2)
        rlab = self.label("random · centred", color=PASTEL_GREEN, size=27)
        self.slide_in(rlab, [BX(0.50) + 2.95, 1.25, 0], run_time=0.6)
        dots = VGroup(); finals = []
        for i in range(26):
            finals.append(np.array([BX(0.58) + rng.gauss(0, 0.28), -0.15 + rng.uniform(-0.3, 0.3), 0]))
            d = Dot(radius=0.11, color=CORAL); d.move_to([rng.uniform(0, 5.5), 3.7, 0]); dots.add(d)
        self.add(dots)
        self.play_t(LaggedStart(*[d.animate.move_to(f) for d, f in zip(dots, finals)], lag_ratio=0.05),
                    run_time=2.8, rate_func=ease_in_out_sine)
        ivb = self.interval(BX(0.5702), BX(0.5898), -0.15, color=CORAL, centre=BX(0.58))
        self.grow_interval(ivb, run_time=1.2)
        blab = self.label("biased · half-width ≈ 0.0098", color=CORAL, size=27)
        self.slide_in(blab, [BX(0.58) - 0.6, -1.05, 0], run_time=0.6)
        wrong = self.label("narrow, confident, wrong", color=CORAL, size=32)
        self.slide_in(wrong, [-2.9, 0.15, 0], run_time=0.8)
        opt = self.label("opt-in ±1 point", color=TEXT_MUTED, size=28)
        self.slide_in(opt, [-4.95, -2.5, 0], run_time=0.7)
        cross1 = Line([-6.1, -2.78, 0], [-3.8, -2.22, 0], color=CORAL, stroke_width=6)
        cross2 = Line([-6.1, -2.22, 0], [-3.8, -2.78, 0], color=CORAL, stroke_width=6)
        self.play_t(Create(cross1), Create(cross2), run_time=0.8, rate_func=smooth)
        self.hop([wrong], run_time=0.6, height=0.12)
        self.end_beat()

        # ---------- B11 unanswered QC variant ----------
        self.start_beat(beat["B11"])
        self.clear_stage()
        self.header("synthetic variant · unanswered", color=GOLD)
        x18 = self.token("18", CORAL, radius=0.55); x18.move_to([-3.9, 1.35, 0])
        n500 = self.token("500", CYAN, radius=0.55); n500.move_to([-1.9, 1.35, 0])
        for tok in (x18, n500):
            tok.shift(DOWN * 1.7); self.add(tok)
        self.play_t(x18.animate.shift(UP * 1.7), n500.animate.shift(UP * 1.7),
                    run_time=1.1, rate_func=ease_out_bounce)
        dlab = self.label("defective cases", color=TEXT_LIGHT, size=28)
        self.slide_in(dlab, [-2.9, 0.35, 0], run_time=0.7)
        claim = self.label("claim: below 5%", color=GOLD, size=34)
        self.slide_in(claim, [2.9, 1.35, 0], run_time=0.8)
        def QX(x): return -5.2 + x / 0.08 * 10.4
        self.axis_line(y=-0.95)
        self.ticks([(QX(0.0), "0"), (QX(0.036), "0.036"), (QX(0.05), "0.05")], y=-1.6)
        phat = Dot(radius=0.18, color=GOLD); phat.move_to([QX(0.036), -0.95, 0])
        phat.shift(UP * 1.4); self.add(phat)
        self.play_t(phat.animate.shift(DOWN * 1.4), run_time=0.9, rate_func=ease_out_bounce)
        thr = DashedLine([QX(0.05), -1.55, 0], [QX(0.05), 0.15, 0], color=CORAL,
                         stroke_width=5, dash_length=0.14)
        self.play_t(Create(thr), run_time=0.8, rate_func=smooth)
        for txt, col, x in (("sidedness?", PASTEL_PURPLE, -4.3), ("named method?", PASTEL_PEACH, -1.2)):
            lab = self.label(txt, color=col, size=25)
            self.slide_in(lab, [x, -2.45, 0], run_time=0.7)
        q = self.token("?", GOLD, radius=0.42); q.move_to([-3.2, -1.75, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([3.6, -1.75, 0]), angle=-0.22)
        self.play_t(MoveAlongPath(q, path), run_time=2.8, rate_func=ease_in_out_sine)
        ask = self.label("verdict survives both?", color=TEXT_LIGHT, size=25)
        self.slide_in(ask, [3.6, -2.45, 0], run_time=0.7)
        self.hop([claim], run_time=0.6, height=0.12)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.clear_stage()
        take = self.label("Quadruple n, halve the margin.", color=TEXT_LIGHT, size=42)
        self.slide_in(take, [0, 1.95, 0], run_time=1.0)
        sub = self.label("Uncertainty shrinks with √n.", color=GOLD, size=36)
        self.slide_in(sub, [0, 1.1, 0], run_time=1.0)
        crowd = VGroup()
        for i in range(24):
            d = Dot(radius=0.12, color=PASTEL_BLUE)
            d.move_to([-5.3 + (i % 8) * 0.4, -0.15 - (i // 8) * 0.4, 0]); crowd.add(d)
        starts = []
        for d in crowd:
            t = d.get_center().copy(); d.move_to([-5.9, 0.35, 0]); starts.append((d, t))
        self.add(crowd)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.05),
                    run_time=2.4, rate_func=ease_in_out_sine)
        bar = Rectangle(width=4.4, height=0.5, fill_color=CYAN, fill_opacity=0.92, stroke_color=CYAN)
        bar.move_to([2.55, -0.55, 0]); bar.set_opacity(0); self.add(bar)
        self.play_t(bar.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(bar.animate.stretch_to_fit_width(2.2).shift(LEFT * 1.1),
                    run_time=1.6, rate_func=ease_in_out_sine)
        blab = self.label("margin ½", color=CYAN, size=29)
        self.slide_in(blab, [2.55, -1.45, 0], run_time=0.7)
        bias = self.label("sampling scatter only · never bias", color=CORAL, size=29)
        self.slide_in(bias, [0, -2.35, 0], run_time=0.8)
        self.hop([take], run_time=0.6, height=0.1)
        self.end_beat()

        # ---------- B13 credits ----------
        self.start_beat(beat["B13"])
        self.clear_stage(run_time=0.6)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit2 = self.label("by the Department of Statistics and Data Science", color=TEXT_LIGHT, size=32)
        credit3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=32)
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
