import pathlib, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild: ONE insight - signed deviations always cancel, so square them,
# accumulate, divide by n-1 for a sample, and name the divisor.
SERIF = "DejaVu Serif"
BASE = -2.0
MEAN_C, NEG_C, POS_C, SQ_C = GOLD, CORAL, PASTEL_GREEN, CYAN

def Xg(v): return -5.8 + (v - 40) * (11.6 / 50)   # scores 40..90
def Xe(v): return -5.5 + v * 1.1                   # eight values 0..10
def Xh(v): return -5.8 + (v - 40) * (11.6 / 62)   # harder 40..102

class T3_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {f'B{i:02d}': 0.905 for i in range(1, 11)}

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

    def bracket(self, x1, x2, y, color, tick=0.16, width=4):
        return VGroup(Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=width),
                      Line([x1, y - tick, 0], [x1, y + tick, 0], color=color, stroke_width=width),
                      Line([x2, y - tick, 0], [x2, y + tick, 0], color=color, stroke_width=width))

    def token(self, text, color, r=0.40, size=26):
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0),
                      self.label(text, color=INK_DARK, size=size))

    def drop_dots(self, values, xfun, base, r=0.17, color=PASTEL_BLUE):
        stack = Counter(); dots = []
        for val in values:
            k = stack[round(val, 1)]; stack[round(val, 1)] += 1
            d = Dot(radius=r, color=color, fill_opacity=0.95)
            d.move_to([xfun(val), 2.9, 0])
            d.target_pos = [xfun(val), base + 0.30 + k * (2 * r + 0.06), 0]
            d.val = val; dots.append(d); self.add(d)
        return dots

    def construct(self):
        v = self.values
        G1, G2, E, CORR = (v["groups"]["group1"], v["groups"]["group2"],
                           v["eight"], v["correction_pct"])
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Deviations Cancel. Square Them.", color=TEXT_LIGHT, size=46); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.5 · Measures of spread", color=TEXT_MUTED, size=28)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: same mean, huddle vs sprawl ----------
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · MEAN 65")
        head = self.header("Same centre, different spread")
        ax = self.axis(Xg, (45, 55, 65, 75, 85), base=-2.15, lo=40, hi=90)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("score · marks (synthetic)", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [-3.6, -2.85, 0], run_time=0.8)
        rows = []
        for grp, y, col, name in [(G1, 1.15, PASTEL_BLUE, "group 1"),
                                  (G2, -1.05, PASTEL_PEACH, "group 2")]:
            lab = self.label(name, color=col, size=27); lab.move_to([-6.3, y, 0])
            self.fade_in(lab, run_time=0.6)
            dots = []
            for val in grp["values"]:
                d = Dot(radius=0.19, color=col, fill_opacity=0.95)
                d.move_to([Xg(val), 2.9, 0]); d.target_pos = [Xg(val), y, 0]
                dots.append(d); self.add(d)
            self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.14),
                        run_time=3.0, rate_func=ease_out_bounce)
            br = self.bracket(Xg(min(grp["values"])), Xg(max(grp["values"])), y + 0.62, col)
            self.play_t(Create(br), run_time=1.3, rate_func=smooth)
            span = self.label(f"{min(grp['values']):g}–{max(grp['values']):g}", color=col, size=27)
            span.move_to([(Xg(min(grp["values"])) + Xg(max(grp["values"]))) / 2 + 1.55, y + 1.02, 0])
            self.fade_in(span, run_time=0.7)
            rows += [lab, br, span, *dots]
        mean_line = DashedLine([Xg(65), -1.75, 0], [Xg(65), 2.35, 0], color=MEAN_C, stroke_width=5)
        self.play_t(Create(mean_line), run_time=1.4, rate_func=smooth)
        mean_lab = self.label("mean 65 · both", color=MEAN_C, size=28)
        mean_lab.move_to([Xg(65) + 2.35, 2.55, 0]); self.fade_in(mean_lab, run_time=0.8)
        self.pulse([mean_line], run_time=1.5, factor=1.04)
        q = self.label("what else must we ask?", color=GOLD, size=30)
        self.slide_in(q, [4.15, -2.85, 0], run_time=0.9)
        self.sway([q, mean_lab], run_time=2.2, dy=0.07)
        self.pulse([rows[3], rows[11]], run_time=1.6, factor=1.25)
        self.stage = VGroup(ax, unit, mean_line, mean_lab, q, *rows)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict: typical distance guess ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PREDICT")
        head = self.header("Typical distance: guess first")
        toks = []; seen = Counter()
        for val in E["values"]:
            k = seen[val]; seen[val] += 1
            tok = self.token(f"{val:g}", PASTEL_BLUE, r=0.42, size=28)
            tok.move_to([Xe(val), 2.9, 0])
            tok.target_pos = [Xe(val) + k * 0.45, 0.55 + k * 0.78, 0]
            toks.append(tok); self.add(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks], lag_ratio=0.12),
                    run_time=3.2, rate_func=ease_out_bounce)
        mean_line = DashedLine([Xe(4.5), -0.35, 0], [Xe(4.5), 1.55, 0], color=MEAN_C, stroke_width=5)
        self.play_t(Create(mean_line), run_time=1.2, rate_func=smooth)
        zero = self.label("signed gaps sum to 0", color=MEAN_C, size=29)
        self.slide_in(zero, [Xe(4.5) + 1.15, 1.95, 0], run_time=0.9)
        guesses = []
        for txt, col, x in [("1", CORAL, -3.6), ("2.7", GOLD, 0.0), ("5", CYAN, 3.6)]:
            tok = self.token(txt, col, r=0.52, size=30); tok.move_to([x, -1.35, 0])
            tok.set_opacity(0); self.add(tok); guesses.append(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in guesses], lag_ratio=0.25),
                    run_time=2.0, rate_func=smooth)
        pause = self.label("Pause. Commit first.", color=GOLD, size=30)
        self.slide_in(pause, [-4.75, 2.55, 0], run_time=0.9)
        q_tok = self.token("?", GOLD, r=0.38, size=36); q_tok.move_to([-3.6, -0.35, 0])
        q_tok.set_opacity(0); self.add(q_tok)
        self.play_t(q_tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.play_t(self.arc_to(q_tok, [3.6, -0.35, 0], angle=-0.3), run_time=3.4, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [0.0, -0.2, 0], angle=0.3), run_time=3.0, rate_func=ease_in_out_sine)
        self.pulse([q_tok], run_time=1.6)
        self.sway([zero, pause], run_time=2.4, dy=0.07)
        self.stage = VGroup(mean_line, zero, pause, q_tok, *toks, *guesses)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B03 build: range vs IQR ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("MEDIAN OF HALVES")
        head = self.header("Range vs middle half")
        ax = self.axis(Xg, (45, 55, 65, 75, 85), base=-2.15, lo=40, hi=90)
        self.fade_in(ax, run_time=0.8)
        rows = []
        for grp, y, col, name in [(G1, 1.15, PASTEL_BLUE, "group 1"),
                                  (G2, -1.05, PASTEL_PEACH, "group 2")]:
            lab = self.label(name, color=col, size=27); lab.move_to([-6.3, y, 0])
            self.fade_in(lab, run_time=0.6)
            thin = Line([Xg(min(grp["values"])), y + 0.55, 0],
                        [Xg(min(grp["values"])), y + 0.55, 0], color=col, stroke_width=4)
            self.add(thin)
            thin_t = self.bracket(Xg(min(grp["values"])), Xg(max(grp["values"])), y + 0.55, col)
            self.play_t(thin.animate.become(thin_t), run_time=1.8, rate_func=ease_out_cubic)
            rlab = self.label(f"range {grp['range']:g}", color=col, size=26)
            rlab.move_to([(Xg(min(grp["values"])) + Xg(max(grp["values"]))) / 2, y + 0.98, 0])
            self.fade_in(rlab, run_time=0.6)
            thick = Rectangle(width=0.08, height=0.52, fill_color=GOLD, fill_opacity=0.85, stroke_width=0)
            thick.move_to([Xg(grp["q1_halves"]), y - 0.25, 0]); self.add(thick)
            thick_t = Rectangle(width=Xg(grp["q3_halves"]) - Xg(grp["q1_halves"]), height=0.52,
                                fill_color=GOLD, fill_opacity=0.85, stroke_width=0)
            thick_t.move_to([(Xg(grp["q1_halves"]) + Xg(grp["q3_halves"])) / 2, y - 0.25, 0])
            self.play_t(thick.animate.become(thick_t), run_time=1.8, rate_func=ease_out_cubic)
            ilab = self.label(f"IQR {grp['iqr_halves']:g}", color=GOLD, size=27)
            ilab.move_to([Xg(grp["q3_halves"]) + 0.95, y - 0.25, 0])
            self.fade_in(ilab, run_time=0.6)
            dots = []
            for val in grp["values"]:
                d = Dot(radius=0.15, color=col, fill_opacity=0.9)
                d.move_to([Xg(val), y + 0.55, 0]); dots.append(d); self.add(d)
            rows += [lab, thin, rlab, thick, ilab, *dots]
        note = self.label("neither hears every distance", color=TEXT_MUTED, size=27)
        self.slide_in(note, [0, -2.85, 0], run_time=0.9)
        self.pulse([rows[3], rows[13]], run_time=1.6, factor=1.08)
        self.sway([note], run_time=2.0, dy=0.07)
        self.stage = VGroup(ax, note, *rows)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B04 build: deviations cancel ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("n = 8 · MEAN 4.5")
        head = self.header("Signed gaps cancel exactly")
        ax = self.axis(Xe, tuple(range(0, 11)), lo=0, hi=10)
        self.fade_in(ax, run_time=0.8)
        dots = self.drop_dots(E["values"], Xe, BASE, r=0.20)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.10),
                    run_time=3.0, rate_func=ease_out_bounce)
        mean_line = DashedLine([Xe(4.5), BASE, 0], [Xe(4.5), 2.15, 0], color=MEAN_C, stroke_width=5)
        self.play_t(Create(mean_line), run_time=1.2, rate_func=smooth)
        mean_lab = self.label("x-bar 4.5", color=MEAN_C, size=28)
        mean_lab.move_to([Xe(4.5), 2.55, 0]); self.fade_in(mean_lab, run_time=0.7)
        segs, labs = [], []
        levels = [1.55, 0.95, 0.35, -0.25, -0.25, 0.35, 0.95, 1.55]
        for val, dev, y in zip(E["values"], E["deviations"], levels):
            col = NEG_C if dev < 0 else POS_C
            seg = Line([Xe(val), y, 0], [Xe(val), y, 0], color=col, stroke_width=7)
            self.add(seg)
            seg_t = Line([Xe(val), y, 0], [Xe(4.5), y, 0], color=col, stroke_width=7)
            self.play_t(seg.animate.become(seg_t), run_time=1.15, rate_func=ease_out_cubic)
            lab = self.label(f"{dev:+g}", color=col, size=25)
            lab.move_to([(Xe(val) + Xe(4.5)) / 2, y + 0.32, 0])
            self.fade_in(lab, run_time=0.45)
            segs.append(seg); labs.append(lab)
        total = self.label("sum = 0 · always", color=GOLD, size=32)
        self.slide_in(total, [4.15, 2.55, 0], run_time=0.9)
        self.pulse([total], run_time=1.6, factor=1.12)
        self.sway(labs[::2], run_time=2.0, dy=0.06)
        self.stage = VGroup(ax, mean_line, mean_lab, total, *dots, *segs, *labs)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B05 build: squares accumulate to 52 ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SQUARE EACH GAP")
        head = self.header("Gaps become areas")
        base_y = -1.85
        axis_line = Line([-6.1, base_y, 0], [6.1, base_y, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis_line, run_time=0.7)
        squares, labs = [], []
        running = 0.0
        total_lab = self.label("total 0", color=GOLD, size=32)
        total_lab.move_to([4.6, 2.55, 0]); self.fade_in(total_lab, run_time=0.7)
        for i, (dev, sq) in enumerate(zip(E["deviations"], E["squares"])):
            side = abs(dev) * 0.40
            x = -5.25 + i * 1.5
            col = NEG_C if dev < 0 else POS_C
            thin = Rectangle(width=0.08, height=0.08, fill_color=col, fill_opacity=0.85, stroke_width=0)
            thin.move_to([x, base_y + 0.04, 0]); self.add(thin)
            full = Rectangle(width=side, height=side, fill_color=col, fill_opacity=0.85, stroke_width=0)
            full.move_to([x, base_y + side / 2, 0])
            self.play_t(thin.animate.become(full), run_time=1.35, rate_func=ease_out_cubic)
            lab = self.label(f"{sq:g}", color=col, size=24)
            lab.move_to([x, base_y + side + 0.34, 0]); self.fade_in(lab, run_time=0.4)
            dlab = self.label(f"{dev:+g}", color=TEXT_MUTED, size=22)
            dlab.move_to([x, base_y - 0.36, 0]); self.fade_in(dlab, run_time=0.4)
            running += sq
            new_total = self.label(f"total {running:g}", color=GOLD, size=32)
            new_total.move_to([4.6, 2.55, 0]); new_total.set_opacity(0); self.add(new_total)
            self.play_t(total_lab.animate.set_opacity(0), new_total.animate.set_opacity(1),
                        run_time=0.55, rate_func=smooth)
            self.remove(total_lab); total_lab = new_total
            squares.append(thin); labs += [lab, dlab]
        ss = self.label("Σ(x − x-bar)² = 52", color=TEXT_LIGHT, size=34)
        self.slide_in(ss, [-2.6, 2.55, 0], run_time=0.9)
        self.pulse([squares[-1], total_lab], run_time=1.7, factor=1.10)
        self.sway([ss], run_time=2.0, dy=0.07)
        self.stage = VGroup(axis_line, total_lab, ss, *squares, *labs)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B06 formalise: divide, root, population contrast ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SAMPLE vs POPULATION")
        head = self.header("Share 52 — watch the divisor")
        left = []
        for txt, col, y, size in [("sample", CYAN, 2.15, 30),
                                  ("s² = 52 / 7 = 7.43", TEXT_LIGHT, 1.25, 40),
                                  ("s = √7.43 = 2.73", PASTEL_GREEN, 0.25, 40),
                                  ("original units", TEXT_MUTED, -0.65, 26)]:
            lab = self.label(txt, color=col, size=size); lab.move_to([-3.1, y, 0])
            self.fade_in(lab, run_time=0.85); left.append(lab)
            self.pulse([lab], run_time=0.9, factor=1.06)
        div = Line([0, 2.45, 0], [0, -1.15, 0], color=SURFACE, stroke_width=4)
        self.play_t(Create(div), run_time=1.0, rate_func=smooth)
        right = []
        for txt, col, y, size in [("population", PASTEL_PEACH, 2.15, 30),
                                  ("σ² = 52 / 8 = 6.5", TEXT_LIGHT, 1.25, 40),
                                  ("σ = √6.5 = 2.55", PASTEL_PEACH, 0.25, 40),
                                  ("whole population", TEXT_MUTED, -0.65, 26)]:
            lab = self.label(txt, color=col, size=size); lab.move_to([3.1, y, 0])
            lab.set_opacity(0); self.add(lab); right.append(lab)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in right], lag_ratio=0.3),
                    run_time=2.6, rate_func=smooth)
        seven = self.token("÷7", GOLD, r=0.46, size=28); seven.move_to([-3.1, -1.75, 0])
        eight = self.token("÷8", CORAL, r=0.46, size=28); eight.move_to([3.1, -1.75, 0])
        for tok in (seven, eight): tok.set_opacity(0); self.add(tok)
        self.play_t(seven.animate.set_opacity(1), eight.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.pulse([seven], run_time=1.5, factor=1.18)
        self.pulse([eight], run_time=1.5, factor=1.18)
        note = self.label("same 52 · different question", color=GOLD, size=28)
        self.slide_in(note, [0, -2.75, 0], run_time=0.9)
        self.sway([note], run_time=2.0, dy=0.07)
        self.stage = VGroup(div, seven, eight, note, *left, *right)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B07 formalise: why n-1, correction fades ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("x-bar FITTED CLOSEST")
        head = self.header("Why seven? The correction fades")
        fit = self.label("one constraint spent · 7 free gaps", color=TEXT_LIGHT, size=29)
        self.slide_in(fit, [0, 2.45, 0], run_time=0.9)
        base_y = -1.85
        axis_line = Line([-5.9, base_y, 0], [5.9, base_y, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis_line, run_time=0.7)
        bars, labs = [], []
        for i, n in enumerate((2, 4, 8, 20, 100)):
            pct = CORR[str(n)]
            h = 0.35 + (pct ** 0.5) * 0.42
            x = -4.6 + i * 2.3
            col = GOLD if n == 8 else (PASTEL_GREEN if n == 100 else PASTEL_BLUE)
            thin = Rectangle(width=1.15, height=0.08, fill_color=col, fill_opacity=0.88, stroke_width=0)
            thin.move_to([x, base_y + 0.04, 0]); self.add(thin)
            full = Rectangle(width=1.15, height=h, fill_color=col, fill_opacity=0.88, stroke_width=0)
            full.move_to([x, base_y + h / 2, 0])
            self.play_t(thin.animate.become(full), run_time=1.5, rate_func=ease_out_cubic)
            lab = self.label(f"+{pct:.1f}%", color=col, size=27)
            lab.move_to([x, base_y + h + 0.36, 0]); self.fade_in(lab, run_time=0.5)
            nlab = self.label(f"n = {n}", color=TEXT_MUTED, size=25)
            nlab.move_to([x, base_y - 0.38, 0]); self.fade_in(nlab, run_time=0.5)
            bars.append(thin); labs += [lab, nlab]
        note = self.label("extra in s from ÷(n−1)", color=TEXT_MUTED, size=26)
        self.slide_in(note, [0, -2.85, 0], run_time=0.9)
        self.pulse([bars[2]], run_time=1.6, factor=1.10)
        self.pulse([bars[4]], run_time=1.6, factor=1.25)
        self.sway([fit, note], run_time=2.2, dy=0.07)
        self.stage = VGroup(fit, axis_line, note, *bars, *labs)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B08 trap: software default ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("AI / SOFTWARE TRAP")
        head = self.header("2.55 is not sample s")
        panel = RoundedRectangle(corner_radius=0.3, width=10.6, height=2.5,
                                 fill_color=SURFACE, fill_opacity=0.95,
                                 stroke_color=TEXT_MUTED, stroke_width=3)
        panel.move_to([0, 1.15, 0]); self.fade_in(panel, run_time=0.9)
        code = self.label("np.std([1,2,3,3,5,6,7,9])  →  2.55", color=TEXT_LIGHT, size=34)
        code.move_to([0, 1.65, 0]); self.fade_in(code, run_time=0.9)
        claim = self.label("“sample s” ?", color=CORAL, size=32)
        claim.move_to([0, 0.65, 0]); self.fade_in(claim, run_time=0.8)
        cross = VGroup(Line([-1.55, 0.35, 0], [1.55, 0.95, 0], color=CORAL, stroke_width=7),
                       Line([-1.55, 0.95, 0], [1.55, 0.35, 0], color=CORAL, stroke_width=7))
        self.play_t(Create(cross), run_time=1.2, rate_func=smooth)
        self.pulse([claim], run_time=1.4, factor=1.10)
        repair = self.label("ddof=1  →  s = 2.73  ✓", color=PASTEL_GREEN, size=34)
        self.slide_in(repair, [0, -0.85, 0], run_time=0.9)
        chips = []
        for txt, col, x in [("NumPy ÷n", CORAL, -4.55), ("R · pandas ÷(n−1)", CYAN, -0.75),
                            ("Excel STDEV.S ÷(n−1)", PASTEL_GREEN, 3.75)]:
            chip = self.label(txt, color=col, size=24); chip.move_to([x, -1.95, 0])
            chip.set_opacity(0); self.add(chip); chips.append(chip)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in chips], lag_ratio=0.3),
                    run_time=2.4, rate_func=smooth)
        note = self.label("always name your divisor", color=GOLD, size=30)
        self.slide_in(note, [0, -2.8, 0], run_time=0.9)
        self.pulse([repair], run_time=1.6, factor=1.08)
        self.sway([note], run_time=2.0, dy=0.07)
        self.stage = VGroup(panel, code, claim, cross, repair, note, *chips)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 trap: harder variant, unanswered ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("UNANSWERED")
        head = self.header("68 jumps to 98?")
        ax = self.axis(Xh, (45, 55, 65, 75, 85, 95), base=-2.15, lo=40, hi=102)
        self.fade_in(ax, run_time=0.8)
        dots = []
        for val in G1["values"][:-1]:
            d = Dot(radius=0.19, color=PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([Xh(val), 2.9, 0]); d.target_pos = [Xh(val), -0.55, 0]
            dots.append(d); self.add(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.14),
                    run_time=2.6, rate_func=ease_out_bounce)
        tok = self.token("68", GOLD, r=0.46, size=28); tok.move_to([Xh(68), -0.55, 0])
        tok.set_opacity(0); self.add(tok)
        self.play_t(tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.play_t(self.arc_to(tok, [Xh(98), -0.55, 0], angle=-0.22),
                    run_time=3.4, rate_func=ease_in_out_sine)
        tok98 = self.token("98", CORAL, r=0.46, size=28); tok98.move_to([Xh(98), -0.55, 0])
        tok98.set_opacity(0); self.add(tok98)
        self.play_t(tok.animate.set_opacity(0), tok98.animate.set_opacity(1),
                    run_time=0.9, rate_func=smooth)
        self.remove(tok)
        asks = []
        for txt, col, x in [("range ?", CORAL, -3.4), ("IQR ?", GOLD, 0.2), ("by how much ?", CYAN, 3.9)]:
            lab = self.label(txt, color=col, size=30); lab.move_to([x, 1.85, 0])
            self.fade_in(lab, run_time=0.7); asks.append(lab)
        q_tok = self.token("?", GOLD, r=0.40, size=36); q_tok.move_to([Xh(98), 0.75, 0])
        q_tok.set_opacity(0); self.add(q_tok)
        self.play_t(q_tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.pulse([q_tok, tok98], run_time=1.6, factor=1.15)
        self.sway(asks, run_time=2.2, dy=0.07)
        self.stage = VGroup(ax, tok98, q_tok, *dots, *asks)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 takeaway ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        mini = []
        for i, dev in enumerate(E["deviations"]):
            side = abs(dev) * 0.30
            col = NEG_C if dev < 0 else POS_C
            sq = Rectangle(width=side, height=side, fill_color=col, fill_opacity=0.55, stroke_width=0)
            sq.move_to([-4.9 + i * 1.4, -2.05 + side / 2, 0])
            sq.set_opacity(0); self.add(sq); mini.append(sq)
        self.play_t(LaggedStart(*[t.animate.set_opacity(0.85) for t in mini], lag_ratio=0.12),
                    run_time=2.4, rate_func=smooth)
        line1 = self.label("Signed gaps cancel.", color=TEXT_LIGHT, size=44)
        line2 = self.label("Square them. Name the divisor.", color=GOLD, size=44)
        line1.move_to([0, 2.35, 0]); line2.move_to([0, 1.4, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), line2.animate.set_opacity(1),
                    run_time=1.6, rate_func=smooth)
        rule = Line([-3.6, 0.8, 0], [-3.6, 0.8, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.6, 0.8, 0], [3.6, 0.8, 0],
                                             color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        line3 = self.label("s = typical distance · ÷(n−1)", color=CYAN, size=34)
        line3.move_to([0, 0.1, 0]); line3.set_opacity(0); self.add(line3)
        self.play_t(line3.animate.set_opacity(1).shift(UP * 0.2), run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(mini[-1:], run_time=1.5, factor=1.15)
        self.sway([line1, line3], run_time=2.4, dy=0.07)
        self.takeaway_mobs = VGroup(line1, line2, rule, line3, *mini)
        self.end_beat()

        # ---------- B11 credits ----------
        self.start_beat(beat["B11"])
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
