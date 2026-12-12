import pathlib, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild: ONE insight - a boxplot draws five positions built by a named
# quartile convention; fences flag values to investigate, never to delete.
SERIF = "DejaVu Serif"
BASE = -2.0
Q1_C, MED_C, Q3_C, FENCE_C, OUT_C = CYAN, PASTEL_GREEN, PASTEL_PURPLE, GOLD, CORAL

def Xp(p): return -5.6 + p * 0.112                 # percentile 0..100
def Xq(v): return -5.5 + v * 1.1                   # small example 0..10
def Xb(v): return -5.8 + (v + 2) * (11.6 / 29)     # box example -2..27
def Xj(v): return -5.8 + (v - 28) * (11.6 / 55)    # journeys 28..83
def Xs(v): return -5.8 + (v - 4.9) * (11.6 / 4.8)   # sleep 4.9..9.7

class T3_4_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":0.79,"B02":0.93,"B03":0.77,"B04":1.15,"B05":1.27,"B06":1.05,"B07":1.17,"B08":1.00,"B09":1.07,"B10":1.03,"B11":0.88,"B12":1.24}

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

    def bracket(self, x1, x2, y, color, tick=0.16):
        return VGroup(Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=4),
                      Line([x1, y - tick, 0], [x1, y + tick, 0], color=color, stroke_width=4),
                      Line([x2, y - tick, 0], [x2, y + tick, 0], color=color, stroke_width=4))

    def token(self, text, color, r=0.40, size=26):
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0),
                      self.label(text, color=INK_DARK, size=size))

    def drop_dots(self, values, xfun, base, r=0.17, color=PASTEL_BLUE, out_val=None):
        stack = Counter(); dots = []
        for val in values:
            k = stack[round(val, 1)]; stack[round(val, 1)] += 1
            d = Dot(radius=r, color=OUT_C if val == out_val else color, fill_opacity=0.95)
            d.move_to([xfun(val), 2.9, 0])
            d.target_pos = [xfun(val), base + 0.30 + k * (2 * r + 0.06), 0]
            d.val = val; dots.append(d); self.add(d)
        return dots

    def box_group(self, xfun, q1, med, q3, y, h=1.0, color=PASTEL_BLUE):
        rect = Rectangle(width=max(xfun(q3) - xfun(q1), 0.08), height=h,
                         fill_color=color, fill_opacity=0.28,
                         stroke_color=CYAN, stroke_width=4)
        rect.move_to([(xfun(q1) + xfun(q3)) / 2, y, 0])
        stripe = Line([xfun(med), y - h / 2, 0], [xfun(med), y + h / 2, 0],
                      color=MED_C, stroke_width=6)
        return VGroup(rect, stripe)

    def construct(self):
        v = self.values
        CONV, BOX, J, SL, ROB = (v["conventions"], v["box_example"], v["journeys"],
                                 v["sleep"], v["robustness"])
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Flagged, Not Deleted", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.4 · Position and the boxplot", color=TEXT_MUTED, size=28)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: score 72, place unknown ----------
        self.start_beat(beat["B01"])
        sign = self.signpost("SCORE 72 · PLACE ?")
        head = self.header("Strong, ordinary, struggling?")
        bar = RoundedRectangle(corner_radius=0.18, width=11.2, height=0.95,
                               fill_color=SURFACE, fill_opacity=0.9,
                               stroke_color=TEXT_MUTED, stroke_width=3)
        bar.move_to([0, 0.1, 0]); self.fade_in(bar, run_time=0.8)
        ax = self.axis(Xp, (0, 25, 50, 75, 100), base=-0.75, lo=0, hi=100)
        self.fade_in(ax, run_time=0.7)
        unit = self.label("class position · percentile", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [-1.35, -1.65, 0], run_time=0.9)
        tok = self.token("72", GOLD, r=0.44, size=30); tok.move_to([-4.6, 1.65, 0])
        tok.set_opacity(0); self.add(tok)
        self.play_t(tok.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.play_t(self.arc_to(tok, [1.8, 1.85, 0], angle=-0.25), run_time=2.6, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(tok, [-1.4, 1.65, 0], angle=0.25), run_time=2.6, rate_func=ease_in_out_sine)
        fill = Rectangle(width=0.08, height=0.95, fill_color=GOLD, fill_opacity=0.55, stroke_width=0)
        fill.move_to([Xp(0), 0.1, 0]); self.add(fill)
        fill_target = Rectangle(width=Xp(90) - Xp(0), height=0.95, fill_color=GOLD,
                                fill_opacity=0.55, stroke_width=0)
        fill_target.move_to([(Xp(0) + Xp(90)) / 2, 0.1, 0])
        self.play_t(fill.animate.become(fill_target), run_time=2.4, rate_func=ease_out_cubic)
        p90 = self.marker(Xp(90), CORAL, base=-0.4, top=1.15)
        self.play_t(Create(p90), run_time=1.1, rate_func=smooth)
        lab90 = self.label("90th percentile", color=CORAL, size=27)
        lab90.move_to([Xp(90) - 0.55, 1.75, 0]); self.fade_in(lab90, run_time=0.9)
        below = self.label("90% below", color=INK_DARK, size=27); below.move_to([-0.6, 0.1, 0])
        self.fade_in(below, run_time=0.8)
        q = self.label("mark = 90% ?", color=GOLD, size=32)
        self.slide_in(q, [4.65, -1.65, 0], run_time=0.9)
        self.pulse([tok, p90], run_time=1.5, factor=1.10)
        self.sway([q], run_time=1.8, dy=0.07)
        self.stage = VGroup(bar, ax, unit, tok, fill, p90, lab90, below, q)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict: three Q1 values ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PREDICT")
        head = self.header("Must two rules be wrong?")
        def Xpred(x): return -5.4 + (x - 2.0) * (10.8 / 1.1)
        ax = self.axis(Xpred, (2.25, 2.5, 2.75), base=-1.35, lo=2.05, hi=3.05, fmt="{:g}")
        self.fade_in(ax, run_time=0.8)
        toks = []
        for val, col, name in [(2.25, CORAL, "rule A"), (2.5, GOLD, "rule B"), (2.75, CYAN, "rule C")]:
            tok = self.token(f"{val:g}", col, r=0.52, size=27)
            tok.move_to([Xpred(val), 2.9, 0]); tok.target_pos = [Xpred(val), 0.35, 0]
            toks.append(tok); self.add(tok)
            lab = self.label(name, color=col, size=25); lab.move_to([Xpred(val), -0.55, 0])
            lab.set_opacity(0); self.add(lab); toks.append(lab)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks[::2]], lag_ratio=0.18),
                    run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in toks[1::2]], run_time=0.9, rate_func=smooth)
        same = self.label("same eight values · Q₁", color=TEXT_LIGHT, size=29)
        self.slide_in(same, [0, 1.75, 0], run_time=0.9)
        pause = self.label("Pause. Commit first.", color=GOLD, size=30)
        self.slide_in(pause, [-4.15, 2.55, 0], run_time=0.9)
        q_tok = self.token("?", GOLD, r=0.38, size=36); q_tok.move_to([Xpred(2.25), 1.15, 0])
        q_tok.set_opacity(0); self.add(q_tok)
        self.play_t(q_tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.play_t(self.arc_to(q_tok, [Xpred(2.75), 1.15, 0], angle=-0.35), run_time=3.2, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [Xpred(2.5), 1.35, 0], angle=0.3), run_time=2.8, rate_func=ease_in_out_sine)
        self.pulse([q_tok], run_time=1.6)
        self.sway([same, pause], run_time=2.4, dy=0.07)
        self.stage = VGroup(ax, same, pause, q_tok, *toks)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B03 build: percentile segments ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PERCENTILES")
        head = self.header("Standing, not the score")
        segs = [(0, 25, PASTEL_BLUE, "25%"), (25, 50, CYAN, "25%"), (50, 75, PASTEL_PURPLE, "25%"),
                (75, 90, GOLD, "15%"), (90, 100, CORAL, "10%")]
        seg_mobs = []
        for lo, hi, col, txt in segs:
            thin = Rectangle(width=0.08, height=1.15, fill_color=col, fill_opacity=0.75, stroke_width=0)
            thin.move_to([Xp(lo), 0.15, 0]); self.add(thin)
            full = Rectangle(width=Xp(hi) - Xp(lo) - 0.06, height=1.15, fill_color=col,
                             fill_opacity=0.75, stroke_width=0)
            full.move_to([(Xp(lo) + Xp(hi)) / 2, 0.15, 0])
            self.play_t(thin.animate.become(full), run_time=1.5, rate_func=ease_out_cubic)
            lab = self.label(txt, color=INK_DARK, size=26)
            lab.move_to([(Xp(lo) + Xp(hi)) / 2, 0.15, 0]); self.fade_in(lab, run_time=0.5)
            seg_mobs += [thin, lab]
        marks = []
        for p, txt, col in [(25, "Q₁ · 25th", Q1_C), (50, "median · 50th", MED_C),
                            (75, "Q₃ · 75th", Q3_C), (90, "90th", CORAL)]:
            m = self.marker(Xp(p), col, base=-0.45, top=1.05)
            lab = self.label(txt, color=col, size=26); lab.move_to([Xp(p), 1.55, 0])
            self.play_t(Create(m), run_time=0.9, rate_func=smooth)
            self.fade_in(lab, run_time=0.6); marks += [m, lab]
        br = self.bracket(Xp(0), Xp(90), -1.25, GOLD); self.play_t(Create(br), run_time=1.2, rate_func=smooth)
        below = self.label("90% underneath", color=GOLD, size=28)
        self.slide_in(below, [-0.6, -1.85, 0], run_time=0.9)
        above = self.label("10% above", color=CORAL, size=26)
        self.slide_in(above, [5.0, -1.85, 0], run_time=0.9)
        self.pulse([marks[-2]], run_time=1.4, factor=1.10)
        self.sway([below], run_time=1.8, dy=0.07)
        self.stage = VGroup(br, below, above, *seg_mobs, *marks)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B04 build: conventions slide ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SORTED · n = 8")
        head = self.header("Three rules, three readings")
        ax = self.axis(Xq, tuple(range(1, 10)), lo=0.4, hi=9.6)
        self.fade_in(ax, run_time=0.8)
        dots = self.drop_dots(CONV["values"], Xq, BASE, r=0.20)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.10),
                    run_time=3.0, rate_func=ease_out_bounce)
        med_m = self.marker(Xq(4), MED_C, top=1.0)
        med_lab = self.label("median 4 · fixed", color=MED_C, size=27)
        med_lab.move_to([Xq(4), 1.55, 0])
        self.play_t(Create(med_m), run_time=1.1, rate_func=smooth)
        self.fade_in(med_lab, run_time=0.8)
        q1_m = self.marker(Xq(2.25), Q1_C, top=0.55)
        q3_m = self.marker(Xq(6.75), Q3_C, top=0.55)
        q1_lab = self.label("Q₁ 2.25", color=Q1_C, size=27); q1_lab.move_to([Xq(2.25) - 0.55, 1.05, 0])
        q3_lab = self.label("Q₃ 6.75", color=Q3_C, size=27); q3_lab.move_to([Xq(6.75) + 0.55, 1.05, 0])
        rule = self.label("exclusive", color=CORAL, size=32); rule.move_to([0, 2.45, 0])
        self.play_t(Create(q1_m), Create(q3_m), run_time=1.2, rate_func=smooth)
        self.fade_in(VGroup(q1_lab, q3_lab, rule), run_time=0.9)
        for name, col, q1, q3 in [("median of halves", GOLD, 2.5, 6.5),
                                  ("inclusive", CYAN, 2.75, 6.25)]:
            new_rule = self.label(name, color=col, size=32); new_rule.move_to([0, 2.45, 0])
            new_q1 = self.label(f"Q₁ {q1:g}", color=Q1_C, size=27)
            new_q1.move_to([Xq(q1) - 0.55, 1.05, 0])
            new_q3 = self.label(f"Q₃ {q3:g}", color=Q3_C, size=27)
            new_q3.move_to([Xq(q3) + 0.55, 1.05, 0])
            for m in (new_rule, new_q1, new_q3): m.set_opacity(0); self.add(m)
            self.play_t(q1_m.animate.shift(RIGHT * (Xq(q1) - q1_m[0].get_start()[0])),
                        q3_m.animate.shift(RIGHT * (Xq(q3) - q3_m[0].get_start()[0])),
                        rule.animate.set_opacity(0), new_rule.animate.set_opacity(1),
                        q1_lab.animate.set_opacity(0), new_q1.animate.set_opacity(1),
                        q3_lab.animate.set_opacity(0), new_q3.animate.set_opacity(1),
                        run_time=3.0, rate_func=ease_in_out_sine)
            self.remove(rule, q1_lab, q3_lab); rule, q1_lab, q3_lab = new_rule, new_q1, new_q3
            self.pulse([med_m], run_time=1.1, factor=1.08)
        none = self.label("none is wrong", color=PASTEL_GREEN, size=30)
        self.slide_in(none, [4.35, 2.45, 0], run_time=0.9)
        self.sway([rule, none], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, med_m, med_lab, q1_m, q3_m, q1_lab, q3_lab, rule, none, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B05 formalise: five landmarks + IQR ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE SYNTHETIC")
        head = self.header("Five landmarks, one middle half")
        ax = self.axis(Xb, (0, 5, 10, 15, 20, 25), lo=-1, hi=26)
        self.fade_in(ax, run_time=0.8)
        band = Rectangle(width=0.08, height=3.1, fill_color=PASTEL_BLUE, fill_opacity=0.16, stroke_width=0)
        band.move_to([Xb(5), 0.35, 0]); self.add(band)
        band_t = Rectangle(width=Xb(9.25) - Xb(5), height=3.1, fill_color=PASTEL_BLUE,
                           fill_opacity=0.16, stroke_width=0)
        band_t.move_to([(Xb(5) + Xb(9.25)) / 2, 0.35, 0])
        self.play_t(band.animate.become(band_t), run_time=1.8, rate_func=ease_out_cubic)
        lands = [(2, "min 2", TEXT_LIGHT, -0.85), (5, "Q₁ 5", Q1_C, 0.55),
                 (7, "median 7", MED_C, -0.85), (9.25, "Q₃ 9.25", Q3_C, 0.55),
                 (25, "max 25", CORAL, -0.85)]
        land_mobs = []
        for val, txt, col, y in lands:
            tok = self.token(f"{val:g}", col if col != TEXT_LIGHT else PASTEL_BLUE, r=0.36, size=23)
            tok.move_to([Xb(val), 2.9, 0]); tok.target_pos = [Xb(val), y, 0]
            lab = self.label(txt, color=col, size=25); lab.move_to([Xb(val), y + 0.72, 0])
            lab.set_opacity(0); self.add(tok, lab); land_mobs += [tok, lab]
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in land_mobs[::2]], lag_ratio=0.16),
                    run_time=3.2, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in land_mobs[1::2]], run_time=0.9, rate_func=smooth)
        br = self.bracket(Xb(5), Xb(9.25), 2.15, GOLD)
        self.play_t(Create(br), run_time=1.3, rate_func=smooth)
        iqr = self.label("IQR 4.25 · middle half", color=GOLD, size=29)
        self.slide_in(iqr, [2.35, 2.15, 0], run_time=0.9)
        eq = self.label("IQR = Q₃ − Q₁", color=TEXT_LIGHT, size=30)
        self.slide_in(eq, [4.35, 1.20, 0], run_time=0.9)
        self.pulse([band], run_time=1.5, factor=1.04)
        self.pulse([br], run_time=1.6, factor=1.06)
        self.sway([iqr, eq], run_time=2.2, dy=0.07)
        self.stage = VGroup(ax, band, br, iqr, eq, *land_mobs)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B06 build: boxplot construction ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE SYNTHETIC")
        head = self.header("Draw the box, then the fences")
        ax = self.axis(Xb, (0, 5, 10, 15, 20, 25), lo=-1, hi=26)
        self.fade_in(ax, run_time=0.8)
        dots = self.drop_dots(BOX["values"], Xb, BASE, r=0.16, out_val=25)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.08),
                    run_time=3.0, rate_func=ease_out_bounce)
        thin = Rectangle(width=0.08, height=1.15, fill_color=PASTEL_BLUE, fill_opacity=0.28,
                         stroke_color=CYAN, stroke_width=4)
        thin.move_to([Xb(5), 0.75, 0]); self.add(thin)
        box = self.box_group(Xb, 5, 7, 9.25, 0.75, h=1.15)
        self.play_t(thin.animate.become(box[0]), run_time=2.2, rate_func=ease_out_cubic)
        self.play_t(Create(box[1]), run_time=1.0, rate_func=smooth)
        labs = []
        for txt, col, x, y in [("Q₁ 5", Q1_C, Xb(5) - 0.35, 1.85), ("median 7", MED_C, Xb(7), 2.45),
                               ("Q₃ 9.25", Q3_C, Xb(9.25) + 0.55, 1.85)]:
            lab = self.label(txt, color=col, size=26); lab.move_to([x, y, 0])
            self.fade_in(lab, run_time=0.6); labs.append(lab)
        fence_lo = DashedLine([Xb(5), -0.15, 0], [Xb(5), 1.65, 0], color=FENCE_C, stroke_width=5)
        fence_hi = DashedLine([Xb(9.25), -0.15, 0], [Xb(9.25), 1.65, 0], color=FENCE_C, stroke_width=5)
        self.add(fence_lo, fence_hi)
        self.play_t(fence_lo.animate.shift(LEFT * (Xb(5) - Xb(-1.375))),
                    fence_hi.animate.shift(RIGHT * (Xb(15.625) - Xb(9.25))),
                    run_time=2.6, rate_func=ease_in_out_sine)
        flo = self.label("fence −1.375", color=FENCE_C, size=25); flo.move_to([Xb(-1.375) + 0.85, 2.05, 0])
        fhi = self.label("fence 15.625", color=FENCE_C, size=25); fhi.move_to([Xb(15.625) + 0.95, 2.05, 0])
        self.fade_in(VGroup(flo, fhi), run_time=0.8)
        whisk = Line([Xb(5), 0.75, 0], [Xb(9.25), 0.75, 0], color=TEXT_LIGHT, stroke_width=4)
        self.add(whisk)
        whisk_t = VGroup(Line([Xb(2), 0.75, 0], [Xb(5), 0.75, 0], color=TEXT_LIGHT, stroke_width=4),
                         Line([Xb(9.25), 0.75, 0], [Xb(11), 0.75, 0], color=TEXT_LIGHT, stroke_width=4),
                         Line([Xb(2), 0.45, 0], [Xb(2), 1.05, 0], color=TEXT_LIGHT, stroke_width=4),
                         Line([Xb(11), 0.45, 0], [Xb(11), 1.05, 0], color=TEXT_LIGHT, stroke_width=4))
        self.play_t(whisk.animate.become(whisk_t), run_time=2.0, rate_func=ease_out_cubic)
        wlab = self.label("whiskers 2 · 11", color=TEXT_LIGHT, size=25)
        self.slide_in(wlab, [Xb(11) + 2.35, 0.30, 0], run_time=0.9)
        ring = Circle(radius=0.42, color=CORAL, stroke_width=4)
        ring.move_to([Xb(25), BASE + 0.30, 0])
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        flag = self.label("25 · flagged", color=CORAL, size=27)
        self.slide_in(flag, [Xb(25) - 0.35, 0.55, 0], run_time=0.9)
        self.pulse([ring], run_time=1.4, factor=1.18)
        self.sway([flag, wlab], run_time=1.8, dy=0.07)
        self.stage = VGroup(ax, thin, box, fence_lo, fence_hi, flo, fhi, whisk, wlab, ring, flag,
                            *labs, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B07 build: journeys compared ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · n = 12 EACH")
        head = self.header("Faster, and far more predictable")
        ax = self.axis(Xj, (30, 40, 50, 60, 70, 80), base=-2.15, lo=28, hi=83)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("door-to-door · minutes", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [0, -2.85, 0], run_time=0.8)
        rows = []
        for mode, y, col in [("MTR", 1.30, PASTEL_BLUE), ("bus", -0.75, PASTEL_PEACH)]:
            s = J[mode]
            name = self.label(mode.upper() if mode == "MTR" else "Bus", color=col, size=28)
            name.move_to([-6.35, y, 0]); self.fade_in(name, run_time=0.6)
            thin = Rectangle(width=0.08, height=0.85, fill_color=col, fill_opacity=0.30,
                             stroke_color=CYAN, stroke_width=4)
            thin.move_to([Xj(s["q1"]), y, 0]); self.add(thin)
            box = self.box_group(Xj, s["q1"], s["median"], s["q3"], y, h=0.85, color=col)
            self.play_t(thin.animate.become(box[0]), run_time=1.9, rate_func=ease_out_cubic)
            self.play_t(Create(box[1]), run_time=0.8, rate_func=smooth)
            whisk = VGroup(Line([Xj(s["whisker_lo"]), y, 0], [Xj(s["q1"]), y, 0],
                                color=TEXT_LIGHT, stroke_width=4),
                           Line([Xj(s["q3"]), y, 0], [Xj(s["whisker_hi"]), y, 0],
                                color=TEXT_LIGHT, stroke_width=4))
            whisk.set_opacity(0); self.add(whisk)
            out = Dot(radius=0.19, color=CORAL, fill_opacity=1)
            out.move_to([Xj(s["outliers"][0]), y + 1.6, 0]); self.add(out)
            self.play_t(whisk.animate.set_opacity(1),
                        out.animate.move_to([Xj(s["outliers"][0]), y, 0]),
                        run_time=1.6, rate_func=ease_out_bounce)
            med = self.label(f"median {s['median']:g}", color=MED_C, size=25)
            med.move_to([Xj(s["median"]), y - 0.78, 0]); self.fade_in(med, run_time=0.6)
            iqr = self.label(f"IQR {s['iqr']:g}" + (" · ×3.2" if mode == "bus" else ""),
                             color=GOLD, size=25)
            iqr.move_to([(Xj(s["q1"]) + Xj(s["q3"])) / 2 + (1.15 if mode == "bus" else 0.35), y + 0.78, 0])
            self.fade_in(iqr, run_time=0.6)
            flag = self.label(f"{s['outliers'][0]:g} flagged", color=CORAL, size=24)
            flag.move_to([Xj(s["outliers"][0]) - 0.15, y + 0.72, 0]); self.fade_in(flag, run_time=0.6)
            rows += [name, thin, box, whisk, out, med, iqr, flag]
        br = self.bracket(Xj(J["MTR"]["q3"]), Xj(J["bus"]["q1"]), 2.45, PASTEL_GREEN)
        self.play_t(Create(br), run_time=1.2, rate_func=smooth)
        apart = self.label("middle halves apart", color=PASTEL_GREEN, size=26)
        self.slide_in(apart, [0.65, 2.45, 0], run_time=0.9)
        self.pulse([rows[4], rows[12]], run_time=1.4, factor=1.25)
        self.sway([apart], run_time=1.8, dy=0.07)
        self.stage = VGroup(ax, unit, br, apart, *rows)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B08 formalise: fence means investigate ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("TUKEY · 1.5 × IQR")
        head = self.header("Flagged means investigate")
        box = self.box_group(Xb, 5, 7, 9.25, 1.05, h=1.1)
        box.set_opacity(0); self.add(box)
        self.play_t(box.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        fences = VGroup(DashedLine([Xb(-1.375), 0.25, 0], [Xb(-1.375), 1.85, 0],
                                   color=FENCE_C, stroke_width=5),
                        DashedLine([Xb(15.625), 0.25, 0], [Xb(15.625), 1.85, 0],
                                   color=FENCE_C, stroke_width=5))
        self.play_t(Create(fences), run_time=1.4, rate_func=smooth)
        eq = self.label("Q₃ + 1.5 IQR", color=FENCE_C, size=28)
        self.slide_in(eq, [Xb(15.625) + 0.65, 2.25, 0], run_time=0.9)
        tok = self.token("25", CORAL, r=0.42, size=26); tok.move_to([Xb(25), 1.05, 0])
        tok.set_opacity(0); self.add(tok)
        self.play_t(tok.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        cross = VGroup(Line([5.55, -0.55, 0], [6.35, 0.25, 0], color=CORAL, stroke_width=7),
                       Line([5.55, 0.25, 0], [6.35, -0.55, 0], color=CORAL, stroke_width=7))
        dellab = self.label("delete?", color=CORAL, size=27); dellab.move_to([5.95, -0.95, 0])
        self.play_t(Create(cross), run_time=1.0, rate_func=smooth)
        self.fade_in(dellab, run_time=0.7)
        self.play_t(tok.animate.move_to([5.35, 0.55, 0]), run_time=1.8, rate_func=ease_in_out_sine)
        self.play_t(tok.animate.move_to([Xb(25), 1.05, 0]), run_time=1.8, rate_func=ease_out_bounce)
        ring = Circle(radius=0.62, color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([Xb(25), 1.05, 0])
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        inv = self.label("investigate", color=PASTEL_GREEN, size=29)
        self.slide_in(inv, [Xb(25) - 0.25, 2.15, 0], run_time=0.9)
        why = self.label("skew · slip · discovery", color=TEXT_LIGHT, size=26)
        self.slide_in(why, [-3.55, 2.45, 0], run_time=0.9)
        # schematic two-hump dots: modality a box cannot show
        humps = []
        for i, x in enumerate([-4.6, -4.15, -3.7, -3.25, -2.8, -0.9, -0.45, 0.0, 0.45, 0.9]):
            lvl = [0, 1, 2, 1, 0, 0, 1, 2, 1, 0][i]
            d = Dot(radius=0.15, color=PASTEL_BLUE, fill_opacity=0.9)
            d.move_to([x, 0.4, 0]); d.target_pos = [x, -1.75 + lvl * 0.38, 0]
            humps.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in humps], lag_ratio=0.09),
                    run_time=2.6, rate_func=ease_out_bounce)
        mod = self.label("schematic dots · modality hidden", color=TEXT_MUTED, size=24)
        self.slide_in(mod, [-1.85, -2.55, 0], run_time=0.9)
        self.pulse([ring], run_time=1.4, factor=1.15)
        self.sway([inv, why], run_time=1.8, dy=0.07)
        self.stage = VGroup(box, fences, eq, tok, cross, dellab, ring, inv, why, mod, *humps)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 trap: sleep label flips ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC SLEEP · n = 56")
        head = self.header("Same sleeper, opposite label")
        ax = self.axis(Xs, (5, 6, 7, 8, 9), base=-1.05, lo=4.95, hi=9.65)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("sleep · hours", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [-4.35, -1.85, 0], run_time=0.8)
        dots = self.drop_dots([x for x in SL["values"] if x < 9.0], Xs, -1.05, r=0.095)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.035),
                    run_time=3.4, rate_func=ease_out_bounce)
        box = self.box_group(Xs, SL["q1"], SL["median"], SL["q3"], 1.35, h=0.8)
        box.set_opacity(0); self.add(box)
        self.play_t(box.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        boxlab = self.label("Q₁ 6.4 · median 7.0 · Q₃ 7.425", color=TEXT_LIGHT, size=24)
        self.slide_in(boxlab, [Xs(6.9), 2.25, 0], run_time=0.9)
        tok = self.token("9.0", CORAL, r=0.40, size=24); tok.move_to([Xs(9.0), 2.9, 0])
        self.add(tok)
        self.play_t(tok.animate.move_to([Xs(9.0), -0.55, 0]), run_time=1.8, rate_func=ease_out_bounce)
        fence1 = DashedLine([Xs(8.9625), -1.05, 0], [Xs(8.9625), 1.05, 0], color=CORAL, stroke_width=5)
        self.play_t(Create(fence1), run_time=1.1, rate_func=smooth)
        lab1 = self.label("inclusive fence 8.9625", color=CORAL, size=25)
        self.slide_in(lab1, [Xs(8.9625) - 1.85, 1.00, 0], run_time=0.9)
        flag = self.label("flagged", color=CORAL, size=27); flag.move_to([Xs(9.0) + 0.72, 0.18, 0])
        self.fade_in(flag, run_time=0.7)
        self.pulse([tok], run_time=1.3, factor=1.15)
        fence2 = DashedLine([Xs(9.025), -1.05, 0], [Xs(9.025), 1.05, 0], color=PASTEL_GREEN, stroke_width=5)
        self.play_t(Create(fence2), run_time=1.1, rate_func=smooth)
        lab2 = self.label("R hinge fence 9.025", color=PASTEL_GREEN, size=25)
        self.slide_in(lab2, [Xs(9.025) - 1.05, -1.85, 0], run_time=0.9)
        inside = self.label("inside · not flagged", color=PASTEL_GREEN, size=26)
        inside.move_to([Xs(9.0) + 0.55, 0.18, 0]); inside.set_opacity(0); self.add(inside)
        self.play_t(tok[0].animate.set_fill(PASTEL_GREEN), flag.animate.set_opacity(0),
                    inside.animate.set_opacity(1), run_time=1.6, rate_func=smooth)
        self.remove(flag)
        # zoom strip enlarging the fence gap
        def Xz(x): return -1.5 + (x - 8.85) * (7.0 / 0.3)
        zoom = VGroup(Line([Xz(8.85), -2.55, 0], [Xz(9.15), -2.55, 0], color=TEXT_MUTED, stroke_width=3),
                      DashedLine([Xz(8.9625), -2.85, 0], [Xz(8.9625), -2.25, 0], color=CORAL, stroke_width=5),
                      DashedLine([Xz(9.025), -2.85, 0], [Xz(9.025), -2.25, 0],
                                 color=PASTEL_GREEN, stroke_width=5),
                      Dot(radius=0.14, color=GOLD, fill_opacity=1).move_to([Xz(9.0), -2.55, 0]))
        zoom.set_opacity(0); self.add(zoom)
        zlab = self.label("zoom · 9.0 between fences", color=GOLD, size=24)
        zlab.move_to([0.1, -2.28, 0]); zlab.set_opacity(0); self.add(zlab)
        self.play_t(zoom.animate.set_opacity(1), zlab.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        self.sway([lab1, lab2], run_time=1.8, dy=0.06)
        self.stage = VGroup(ax, unit, box, boxlab, tok, fence1, fence2, lab1, lab2, inside,
                            zoom, zlab, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 build: range/IQR/SD robustness ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE SYNTHETIC")
        head = self.header("Range falls · IQR stands")
        ax = self.axis(Xb, (0, 5, 10, 15, 20, 25), lo=-1, hi=26)
        self.fade_in(ax, run_time=0.8)
        base_vals = [x for x in BOX["values"] if x < 25]
        dots = self.drop_dots(base_vals, Xb, BASE, r=0.16)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.09),
                    run_time=2.8, rate_func=ease_out_bounce)
        tok = self.token("25", CORAL, r=0.42, size=26); tok.move_to([Xb(25), BASE + 0.42, 0])
        tok.set_opacity(0); self.add(tok)
        self.play_t(tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        br_range = self.bracket(Xb(2), Xb(25), 2.25, CORAL)
        self.play_t(Create(br_range), run_time=1.3, rate_func=smooth)
        range_lab = self.label("range 23", color=CORAL, size=28); range_lab.move_to([0.4, 2.62, 0])
        self.fade_in(range_lab, run_time=0.7)
        br_iqr = self.bracket(Xb(5), Xb(9.25), 1.45, GOLD)
        self.play_t(Create(br_iqr), run_time=1.2, rate_func=smooth)
        iqr_lab = self.label("IQR 4.25", color=GOLD, size=27); iqr_lab.move_to([Xb(7.1), 1.85, 0])
        self.fade_in(iqr_lab, run_time=0.7)
        med_m = self.marker(Xb(7), MED_C, top=0.55)
        med_lab = self.label("median 7", color=MED_C, size=26); med_lab.move_to([Xb(7), 0.95, 0])
        self.play_t(Create(med_m), run_time=1.0, rate_func=smooth)
        self.fade_in(med_lab, run_time=0.7)
        sd_bar = Rectangle(width=5.86 * 0.52, height=0.42, fill_color=CORAL, fill_opacity=0.85, stroke_width=0)
        sd_bar.move_to([1.55 + 5.86 * 0.26, -0.55, 0]); sd_bar.set_opacity(0); self.add(sd_bar)
        sd_lab = self.label("SD 5.86", color=CORAL, size=27); sd_lab.move_to([3.1, -0.05, 0])
        self.play_t(sd_bar.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.fade_in(sd_lab, run_time=0.7)
        # the swap: 25 slides to 12; range and SD shrink, IQR/median stay
        tok12 = self.token("12", GOLD, r=0.42, size=26); tok12.move_to([Xb(12), BASE + 0.42, 0])
        tok12.set_opacity(0); self.add(tok12)
        br_range2 = self.bracket(Xb(2), Xb(12), 2.25, CORAL)
        range_lab2 = self.label("range 10", color=CORAL, size=28); range_lab2.move_to([-1.9, 2.62, 0])
        range_lab2.set_opacity(0); self.add(range_lab2)
        sd_bar2 = Rectangle(width=2.98 * 0.52, height=0.42, fill_color=GOLD, fill_opacity=0.85, stroke_width=0)
        sd_bar2.move_to([1.55 + 2.98 * 0.26, -0.55, 0])
        sd_lab2 = self.label("SD 2.98", color=GOLD, size=27); sd_lab2.move_to([2.35, -0.05, 0])
        sd_lab2.set_opacity(0); self.add(sd_lab2)
        self.play_t(range_lab.animate.set_opacity(0), sd_lab.animate.set_opacity(0),
                    run_time=0.9, rate_func=smooth)
        self.play_t(tok.animate.move_to([Xb(12), BASE + 0.42, 0]), tok.animate.set_opacity(0.25),
                    br_range.animate.become(br_range2),
                    sd_bar.animate.become(sd_bar2),
                    run_time=2.8, rate_func=ease_in_out_sine)
        self.remove(tok, range_lab, sd_lab)
        self.play_t(tok12.animate.set_opacity(1), range_lab2.animate.set_opacity(1),
                    sd_lab2.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.pulse([br_iqr, med_m], run_time=1.5, factor=1.10)
        robust = self.label("resistant · never immune", color=PASTEL_GREEN, size=28)
        self.slide_in(robust, [3.55, 1.85, 0], run_time=0.9)
        self.sway([robust, iqr_lab], run_time=1.8, dy=0.07)
        self.stage = VGroup(ax, tok12, br_range, range_lab2, br_iqr, iqr_lab, med_m, med_lab,
                            sd_bar, sd_lab2, robust, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B11 trap: harder variant, unanswered ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("UNANSWERED")
        head = self.header("Slide it out, then inward")
        ax = self.axis(Xb, (0, 5, 10, 15, 20, 25), lo=-1, hi=26)
        self.fade_in(ax, run_time=0.8)
        box = self.box_group(Xb, 5, 7, 9.25, 0.55, h=1.05)
        box.set_opacity(0); self.add(box)
        self.play_t(box.animate.set_opacity(0.55), run_time=1.1, rate_func=smooth)
        fence = DashedLine([Xb(15.625), -0.25, 0], [Xb(15.625), 1.35, 0], color=FENCE_C, stroke_width=5)
        fence.set_opacity(0.6); self.add(fence)
        flab = self.label("fence ?", color=FENCE_C, size=25); flab.move_to([Xb(15.625) + 0.75, 1.75, 0])
        self.fade_in(flab, run_time=0.7)
        tok = self.token("25", CORAL, r=0.44, size=26); tok.move_to([Xb(25), BASE + 0.45, 0])
        tok.set_opacity(0); self.add(tok)
        self.play_t(tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.play_t(tok.animate.move_to([6.35, BASE + 0.45, 0]), run_time=2.6, rate_func=ease_in_out_sine)
        far = self.label("farther out…", color=CORAL, size=27)
        self.slide_in(far, [4.9, 0.55, 0], run_time=0.9)
        self.play_t(tok.animate.move_to([Xb(8), BASE + 0.45, 0]), run_time=3.6, rate_func=ease_in_out_sine)
        cross_lab = self.label("crosses Q₃", color=Q3_C, size=27)
        self.slide_in(cross_lab, [Xb(8) - 0.35, 1.75, 0], run_time=0.9)
        asks = []
        for txt, col, x in [("median ?", MED_C, -4.35), ("IQR ?", GOLD, -2.15),
                            ("label ?", CORAL, 2.35)]:
            lab = self.label(txt, color=col, size=28); lab.move_to([x, 2.55, 0])
            self.fade_in(lab, run_time=0.6); asks.append(lab)
        q_tok = self.token("?", GOLD, r=0.38, size=36); q_tok.move_to([3.6, 1.65, 0])
        q_tok.set_opacity(0); self.add(q_tok)
        self.play_t(q_tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.pulse([q_tok], run_time=1.5)
        self.sway(asks, run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, box, fence, flab, tok, far, cross_lab, q_tok, *asks)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        box = self.box_group(Xb, 5, 7, 9.25, -1.55, h=0.95)
        fences = VGroup(DashedLine([Xb(-1.375), -2.15, 0], [Xb(-1.375), -0.95, 0],
                                   color=FENCE_C, stroke_width=4),
                        DashedLine([Xb(15.625), -2.15, 0], [Xb(15.625), -0.95, 0],
                                   color=FENCE_C, stroke_width=4),
                        Dot(radius=0.17, color=CORAL, fill_opacity=1).move_to([Xb(25), -1.55, 0]))
        for m in (box, fences): m.set_opacity(0); self.add(m)
        self.play_t(box.animate.set_opacity(0.85), fences.animate.set_opacity(0.85),
                    run_time=1.5, rate_func=smooth)
        line1 = self.label("Five positions drawn.", color=TEXT_LIGHT, size=42)
        line2 = self.label("Fences flag — never delete.", color=GOLD, size=42)
        line1.move_to([0, 2.35, 0]); line2.move_to([0, 1.45, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), line2.animate.set_opacity(1),
                    run_time=1.6, rate_func=smooth)
        rule = Line([-3.4, 0.85, 0], [-3.4, 0.85, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, 0.85, 0], [3.4, 0.85, 0],
                                             color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        line3 = self.label("Name your convention.", color=CYAN, size=34)
        line3.move_to([0, 0.15, 0]); line3.set_opacity(0); self.add(line3)
        self.play_t(line3.animate.set_opacity(1).shift(UP * 0.2), run_time=1.4, rate_func=ease_out_cubic)
        self.pulse([fences], run_time=1.5, factor=1.05)
        self.pulse([box], run_time=1.6, factor=1.06)
        self.sway([line1, line3], run_time=2.2, dy=0.07)
        self.takeaway_mobs = VGroup(box, fences, line1, line2, rule, line3)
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
