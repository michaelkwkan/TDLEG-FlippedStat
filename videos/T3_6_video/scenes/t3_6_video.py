import pathlib, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild: ONE insight - standardising is shift then scale: centre 0,
# spread 1, order and shape unchanged, so unlike scores become comparable.
SERIF = "DejaVu Serif"
BASE = -2.0
MEAN_C, Z_C, RAW_C, WARN_C = CORAL, PASTEL_GREEN, PASTEL_BLUE, GOLD

def Xx(v): return -5.5 + v * 1.1            # small data x 0..10
def Xd(d): return d * 1.1                   # deviations, same scale
def Xz(z): return z * 2.6                   # z -2..2
def Xe(v): return -5.8 + (v - 55) * (11.6 / 30)   # exam A marks 55..85
def Xzc(z): return -5.2 + z * 3.4           # common z 0..3.2
def Xr(v): return -5.8 + v * (11.6 / 72)    # rainfall mm 0..72
def Xrz(z): return -5.2 + (z + 0.7) * (11.0 / 4.2)  # rainfall z

class T3_6_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.03,"B02":0.98,"B03":1.10,"B04":1.25,"B05":1.16,"B06":0.88,"B07":1.08,"B08":1.07,"B09":1.18,"B10":1.12,"B11":1.08,"B12":1.30}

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

    def drop_dots(self, positions, base, r=0.17, color=PASTEL_BLUE, special=None):
        """positions: list of x-coords (already mapped); stacks duplicates."""
        stack = Counter(); dots = []
        for i, px in enumerate(positions):
            k = stack[round(px, 2)]; stack[round(px, 2)] += 1
            col = CORAL if special is not None and i == special else color
            d = Dot(radius=r, color=col, fill_opacity=0.95)
            d.move_to([px, 2.9, 0])
            d.target_pos = [px, base + 0.30 + k * (2 * r + 0.06), 0]
            dots.append(d); self.add(d)
        return dots

    def ghost_curve(self, cx, y, color, width=4.6, height=1.5, skew=0.0):
        pts = []
        for i in range(41):
            u = i / 40
            peak = np.exp(-((u - 0.38) ** 2) / 0.035) + skew * np.exp(-((u - 0.75) ** 2) / 0.06)
            pts.append([cx - width / 2 + u * width, y + peak * height / 1.35, 0])
        vm = VMobject(color=color, stroke_width=5); vm.set_points_smoothly(pts)
        return vm

    def construct(self):
        v = self.values
        S, SM, R, D = v["summary"], v["small"], v["rainfall"], v["density"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Shift, Scale, Same Shape", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.6 · z-scores and standardising", color=TEXT_MUTED, size=28)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: 78 vs 82, centre/spread unknown ----------
        self.start_beat(beat["B01"])
        sign = self.signpost("78 · 82 · WHO WINS?")
        head = self.header("Surely eighty-two is stronger?")
        mobs = []
        for cx, col, name, score in [(-3.3, PASTEL_BLUE, "Exam A", "78"),
                                     (3.3, PASTEL_PEACH, "Exam B", "82")]:
            curve = self.ghost_curve(cx, -1.15, col)
            curve.set_opacity(0); self.add(curve)
            self.play_t(curve.animate.set_opacity(0.85), run_time=1.4, rate_func=smooth)
            lab = self.label(name, color=col, size=28); lab.move_to([cx, -1.85, 0])
            self.fade_in(lab, run_time=0.7)
            unk = self.label("centre ? · spread ?", color=TEXT_MUTED, size=24)
            unk.move_to([cx, 1.15, 0]); self.fade_in(unk, run_time=0.7)
            tok = self.token(score, GOLD if score == "82" else CYAN, r=0.46, size=30)
            tok.move_to([cx - 1.6, 2.15, 0]); tok.set_opacity(0); self.add(tok)
            self.play_t(tok.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
            self.play_t(self.arc_to(tok, [cx + 0.9, 1.95, 0], angle=-0.3),
                        run_time=2.4, rate_func=ease_in_out_sine)
            mobs += [curve, lab, unk, tok]
        q = self.label("comparison = guesswork", color=CORAL, size=30)
        self.slide_in(q, [0, 2.45, 0], run_time=0.9)
        self.pulse([mobs[3], mobs[7]], run_time=1.6, factor=1.12)
        self.sway([q], run_time=2.2, dy=0.07)
        self.stage = VGroup(q, *mobs); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PREDICT")
        head = self.header("Commit before we compute")
        choices = []
        for txt, col, x in [("82 wins", PASTEL_PEACH, -4.1), ("78 could win", CYAN, 0.0),
                            ("need centre + spread", GOLD, 4.1)]:
            tok = self.token("?", col, r=0.42, size=34)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.75, 0]
            lab = self.label(txt, color=col, size=27); lab.move_to([x, -0.15, 0])
            lab.set_opacity(0); self.add(tok, lab); choices += [tok, lab]
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in choices[::2]],
                                lag_ratio=0.18), run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in choices[1::2]], run_time=0.9, rate_func=smooth)
        pause = self.label("Pause. Choose one.", color=GOLD, size=31)
        self.slide_in(pause, [-4.2, 2.35, 0], run_time=0.9)
        info = self.label("what would change your mind?", color=TEXT_LIGHT, size=28)
        self.slide_in(info, [1.8, -1.55, 0], run_time=0.9)
        self.play_t(self.arc_to(choices[0], [0.0, 1.65, 0], angle=-0.35),
                    run_time=3.0, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(choices[0], [-4.1, 0.75, 0], angle=0.3),
                    run_time=2.6, rate_func=ease_in_out_sine)
        self.pulse([choices[2]], run_time=1.6)
        self.sway([pause, info], run_time=2.4, dy=0.07)
        self.stage = VGroup(pause, info, *choices); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B03 build: shift by the mean ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("STEP 1 · SHIFT")
        head = self.header("Slide everything left by x̄")
        ax = self.axis(Xx, tuple(range(0, 11, 2)), lo=0, hi=10)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("raw values x", color=TEXT_MUTED, size=24)
        self.slide_in(unit, [4.6, -2.85, 0], run_time=0.8)
        dots = self.drop_dots([Xx(val) for val in SM["values"]], BASE, r=0.20)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.10),
                    run_time=2.4, rate_func=ease_out_bounce)
        vals = self.label("1 · 2 · 3 · 3 · 5 · 6 · 7 · 9", color=TEXT_LIGHT, size=28)
        self.slide_in(vals, [0, 2.35, 0], run_time=0.9)
        mean_m = self.marker(Xx(4.5), MEAN_C, top=0.85)
        mean_lab = self.label("x̄ = 4.5", color=MEAN_C, size=29)
        mean_lab.move_to([Xx(4.5), 1.45, 0])
        self.play_t(Create(mean_m), run_time=1.1, rate_func=smooth)
        self.fade_in(mean_lab, run_time=0.8)
        self.pulse([mean_m], run_time=1.0, factor=1.08)
        # the shift: every dot and the mean marker travel left together
        ax2 = self.axis(Xd, (-4, -2, 0, 2, 4), lo=-4.2, hi=5.0)
        ax2.set_opacity(0); self.add(ax2)
        dev_lab = self.label("deviations x − x̄ · centre 0", color=PASTEL_GREEN, size=27)
        dev_lab.move_to([0.6, -2.85, 0]); dev_lab.set_opacity(0); self.add(dev_lab)
        shift = Xd(0) - Xx(4.5)
        zero_lab = self.label("centre now 0", color=MEAN_C, size=28)
        zero_lab.move_to([1.55, 1.45, 0]); zero_lab.set_opacity(0); self.add(zero_lab)
        self.play_t(*[d.animate.shift(RIGHT * shift) for d in dots],
                    mean_m.animate.shift(RIGHT * shift),
                    mean_lab.animate.shift(RIGHT * shift).set_opacity(0),
                    zero_lab.animate.set_opacity(1),
                    ax.animate.set_opacity(0), unit.animate.set_opacity(0),
                    run_time=3.4, rate_func=ease_in_out_sine)
        self.remove(ax, unit, mean_lab)
        self.play_t(ax2.animate.set_opacity(1), dev_lab.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        order = self.label("nobody overtakes anybody", color=CYAN, size=27)
        self.slide_in(order, [-3.4, 2.35, 0], run_time=0.9)
        self.pulse([mean_m], run_time=1.4, factor=1.10)
        self.sway([vals, order], run_time=2.2, dy=0.07)
        self.stage = VGroup(ax2, dev_lab, vals, mean_m, zero_lab, order, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B04 build: scale by s ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("STEP 2 · SCALE")
        head = self.header("Squeeze by s = 2.73")
        ax = self.axis(Xd, (-4, -2, 0, 2, 4), lo=-4.2, hi=5.0)
        self.fade_in(ax, run_time=0.8)
        dots = self.drop_dots([Xd(d) for d in SM["deviations"]], BASE, r=0.20)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.08),
                    run_time=2.2, rate_func=ease_out_bounce)
        mean_m = self.marker(0, MEAN_C, top=0.85)
        self.play_t(Create(mean_m), run_time=1.0, rate_func=smooth)
        br = self.bracket(0, Xd(SM["sd_sample"]), 1.55, GOLD)
        self.play_t(Create(br), run_time=1.3, rate_func=smooth)
        br_lab = self.label("one s = 2.73", color=GOLD, size=27)
        br_lab.move_to([Xd(SM["sd_sample"]) / 2 + 0.4, 2.05, 0])
        self.fade_in(br_lab, run_time=0.8)
        # the squeeze: deviations -> z, proportionally
        ax2 = self.axis(Xz, (-2, -1, 0, 1, 2), lo=-2.1, hi=2.1)
        ax2.set_opacity(0); self.add(ax2)
        z_lab = self.label("z-scores · spread 1", color=PASTEL_GREEN, size=27)
        z_lab.move_to([0, -2.85, 0]); z_lab.set_opacity(0); self.add(z_lab)
        targets = []
        stack = Counter()
        for zv in SM["z"]:
            k = stack[round(zv, 2)]; stack[round(zv, 2)] += 1
            targets.append([Xz(zv), BASE + 0.30 + k * 0.46, 0])
        br2 = self.bracket(0, Xz(1), 1.55, PASTEL_GREEN)
        self.play_t(*[d.animate.move_to(t) for d, t in zip(dots, targets)],
                    br.animate.become(br2),
                    ax.animate.set_opacity(0),
                    run_time=3.4, rate_func=ease_in_out_sine)
        self.remove(ax)
        self.play_t(ax2.animate.set_opacity(1), z_lab.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        sd_lab = self.label("SD of z = 1", color=PASTEL_GREEN, size=28)
        sd_lab.move_to([Xz(0.5), 2.05, 0]); sd_lab.set_opacity(0); self.add(sd_lab)
        self.play_t(br_lab.animate.set_opacity(0), sd_lab.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(br_lab)
        lo_lab = self.label("1 → z −1.28", color=CYAN, size=26)
        lo_lab.move_to([Xz(-1.28) - 0.5, 0.75, 0]); self.fade_in(lo_lab, run_time=0.8)
        hi_lab = self.label("9 → z 1.65", color=CORAL, size=26)
        hi_lab.move_to([Xz(1.65) + 0.35, 0.75, 0]); self.fade_in(hi_lab, run_time=0.8)
        dbl = self.label("doubled 3 stays doubled", color=TEXT_LIGHT, size=26)
        self.slide_in(dbl, [-3.55, 2.35, 0], run_time=0.9)
        self.pulse([dots[2], dots[3]], run_time=1.5, factor=1.25)
        self.sway([dbl, sd_lab], run_time=2.2, dy=0.07)
        self.stage = VGroup(ax2, z_lab, mean_m, br, sd_lab, lo_lab, hi_lab, dbl, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B05 formalise: the formula ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("STANDARDISING")
        head = self.header("Two moves, one formula")
        parts = [("z", PASTEL_GREEN), ("  =  ", TEXT_LIGHT), ("( x − x̄ )", CYAN),
                 ("  /  ", TEXT_LIGHT), ("s", GOLD)]
        formula = VGroup(*[self.label(t, color=c, size=54) for t, c in parts])
        formula.arrange(RIGHT, buff=0.08); formula.move_to([0, 1.35, 0])
        for m in formula: m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in formula], lag_ratio=0.25),
                    run_time=2.6, rate_func=smooth)
        self.pulse([formula[2]], run_time=1.5, factor=1.14)
        shift_lab = self.label("shift: subtract centre", color=CYAN, size=27)
        self.slide_in(shift_lab, [-3.3, 0.35, 0], run_time=0.9)
        self.pulse([formula[4]], run_time=1.5, factor=1.25)
        scale_lab = self.label("scale: divide by s", color=GOLD, size=27)
        self.slide_in(scale_lab, [3.35, 0.35, 0], run_time=0.9)
        notes = []
        for txt, col, x in [("sign → side", CORAL, -4.2), ("size → SDs away", PASTEL_GREEN, 0.0),
                            ("no unit", CYAN, 4.2)]:
            lab = self.label(txt, color=col, size=28); lab.move_to([x, -0.85, 0])
            self.fade_in(lab, run_time=0.7); notes.append(lab)
        pop = self.label("population:  z = ( x − μ ) / σ", color=TEXT_MUTED, size=30)
        self.slide_in(pop, [0, -1.95, 0], run_time=0.9)
        self.pulse([formula[0]], run_time=1.5, factor=1.2)
        self.sway(notes, run_time=2.4, dy=0.07)
        self.pulse([notes[0]], run_time=1.4, factor=1.18)
        self.pulse([notes[1]], run_time=1.4, factor=1.18)
        self.pulse([notes[2]], run_time=1.4, factor=1.18)
        self.sway([formula, pop], run_time=2.6, dy=0.06)
        self.stage = VGroup(formula, shift_lab, scale_lab, pop, *notes)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B06 build: Exam A ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · EXAM A")
        head = self.header("Seventy-eight, measured properly")
        ea = S["exam_a"]
        ax = self.axis(Xe, (55, 65, 75, 85), base=0.55, lo=55, hi=85)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("marks", color=TEXT_MUTED, size=23)
        self.slide_in(unit, [-6.35, 0.95, 0], run_time=0.8)
        mean_m = self.marker(Xe(65), MEAN_C, base=0.55, top=1.95)
        mean_lab = self.label("mean 65 · s 8", color=MEAN_C, size=27)
        mean_lab.move_to([Xe(65) - 0.6, 2.45, 0])
        self.play_t(Create(mean_m), run_time=1.1, rate_func=smooth)
        self.fade_in(mean_lab, run_time=0.8)
        tok = self.token("78", CYAN, r=0.46, size=30)
        tok.move_to([Xe(78), 2.9, 0]); self.add(tok)
        self.play_t(tok.animate.move_to([Xe(78), 1.55, 0]), run_time=1.6, rate_func=ease_out_bounce)
        br = self.bracket(Xe(65), Xe(78), 0.95, GOLD)
        self.play_t(Create(br), run_time=1.1, rate_func=smooth)
        dev_lab = self.label("13 above centre", color=GOLD, size=27)
        dev_lab.move_to([(Xe(65) + Xe(78)) / 2, 1.35, 0])
        self.fade_in(dev_lab, run_time=0.8)
        axz = self.axis(Xzc, (0, 1, 2, 3), base=-2.0, lo=0, hi=3.2)
        self.fade_in(axz, run_time=0.8)
        zunit = self.label("z · SDs above mean", color=TEXT_MUTED, size=23)
        self.slide_in(zunit, [1.2, -2.85, 0], run_time=0.8)
        ztok = self.token("1.63", PASTEL_GREEN, r=0.46, size=26)
        ztok.move_to([Xe(78), 1.55, 0]); ztok.set_opacity(0); self.add(ztok)
        self.play_t(ztok.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(self.arc_to(ztok, [Xzc(ea["z"]), -1.15, 0], angle=0.35),
                    run_time=2.6, rate_func=ease_in_out_sine)
        calc = self.label("13 / 8 = 1.63", color=PASTEL_GREEN, size=30)
        self.slide_in(calc, [Xzc(ea["z"]) + 2.75, -1.15, 0], run_time=0.9)
        self.pulse([ztok], run_time=1.5, factor=1.15)
        self.sway([calc, dev_lab], run_time=2.2, dy=0.07)
        self.stage = VGroup(ax, unit, mean_m, mean_lab, tok, br, dev_lab, axz, zunit, ztok, calc)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B07 build: Exam B on the shared scale ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · SHARED z SCALE")
        head = self.header("The lower mark wins")
        axz = self.axis(Xzc, (0, 1, 2, 3), lo=0, hi=3.2)
        self.fade_in(axz, run_time=0.8)
        zunit = self.label("z · SDs above own mean", color=TEXT_MUTED, size=24)
        self.slide_in(zunit, [0.4, -2.85, 0], run_time=0.8)
        rows = []
        for key, y, col, name in [("exam_a", 1.15, CYAN, "A · 78"),
                                  ("exam_b", -0.55, PASTEL_PEACH, "B · 82")]:
            e = S[key]
            name_lab = self.label(name, color=col, size=27)
            name_lab.move_to([-6.25, y, 0]); self.fade_in(name_lab, run_time=0.7)
            bar = Rectangle(width=0.08, height=0.62, fill_color=col, fill_opacity=0.75, stroke_width=0)
            bar.move_to([Xzc(0), y, 0]); self.add(bar)
            bar_t = Rectangle(width=Xzc(e["z"]) - Xzc(0), height=0.62, fill_color=col,
                              fill_opacity=0.75, stroke_width=0)
            bar_t.move_to([(Xzc(0) + Xzc(e["z"])) / 2, y, 0])
            self.play_t(bar.animate.become(bar_t), run_time=2.2, rate_func=ease_out_cubic)
            zdisp = "1.63" if key == "exam_a" else f"{e['z']:.2f}"
            zlab = self.label(f"z = {zdisp}", color=col, size=29)
            zlab.move_to([Xzc(e["z"]) + 1.05, y, 0]); self.fade_in(zlab, run_time=0.7)
            detail = self.label(f"mean {e['mean']:g} · s {e['sd']:g} · +{e['deviation']:g}",
                                color=TEXT_MUTED, size=23)
            detail.move_to([(Xzc(0) + Xzc(e["z"])) / 2, y + 0.62, 0])
            self.fade_in(detail, run_time=0.7)
            rows += [name_lab, bar, zlab, detail]
        ring = Circle(radius=0.42, color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([-6.25, 1.15, 0])
        self.play_t(Create(ring), run_time=1.2, rate_func=smooth)
        wins = self.label("78 wins — if shapes are similar", color=PASTEL_GREEN, size=28)
        self.slide_in(wins, [1.4, 2.45, 0], run_time=0.9)
        self.pulse([ring], run_time=1.5, factor=1.18)
        self.sway([wins], run_time=2.2, dy=0.07)
        self.stage = VGroup(axz, zunit, ring, wins, *rows)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B08 build: journeys ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC JOURNEYS")
        head = self.header("Reliability changes unusual")
        axz = self.axis(Xzc, (0, 1, 2, 3), lo=0, hi=3.2)
        self.fade_in(axz, run_time=0.8)
        zunit = self.label("z · SDs above route mean", color=TEXT_MUTED, size=24)
        self.slide_in(zunit, [0.4, -2.85, 0], run_time=0.8)
        rows = []
        for key, y, col, name in [("journey_a", 1.15, PASTEL_BLUE, "A · 38 min"),
                                  ("journey_b", -0.55, CORAL, "B · 45 min")]:
            e = S[key]
            name_lab = self.label(name, color=col, size=22)
            name_lab.move_to([-6.18, y, 0]); self.fade_in(name_lab, run_time=0.7)
            bar = Rectangle(width=0.08, height=0.62, fill_color=col, fill_opacity=0.75, stroke_width=0)
            bar.move_to([Xzc(0), y, 0]); self.add(bar)
            bar_t = Rectangle(width=Xzc(e["z"]) - Xzc(0), height=0.62, fill_color=col,
                              fill_opacity=0.75, stroke_width=0)
            bar_t.move_to([(Xzc(0) + Xzc(e["z"])) / 2, y, 0])
            self.play_t(bar.animate.become(bar_t), run_time=2.2, rate_func=ease_out_cubic)
            zlab = self.label(f"z = {e['z']:.2f}", color=col, size=29)
            zlab.move_to([Xzc(e["z"]) + 1.0, y, 0]); self.fade_in(zlab, run_time=0.7)
            detail = self.label(f"mean {e['mean']:g} · s {e['sd']:g}",
                                color=TEXT_MUTED, size=23)
            detail.move_to([(Xzc(0) + Xzc(e["z"])) / 2, y + 0.62, 0])
            self.fade_in(detail, run_time=0.7)
            rows += [name_lab, bar, zlab, detail]
        note = self.label("reliable route · delay more unusual", color=CORAL, size=28)
        self.slide_in(note, [1.2, 2.45, 0], run_time=0.9)
        self.pulse([rows[6]], run_time=1.5, factor=1.15)
        self.sway([note], run_time=2.2, dy=0.07)
        self.stage = VGroup(axz, zunit, note, *rows)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 formalise: shape preserved (density morph) ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SHAPE CHECK")
        head = self.header("Location and scale move; shape stays")
        def Xdens_x(x): return -5.6 + x * 1.12
        def Xdens_z(z): return z * 2.35
        ax = self.axis(Xdens_x, (0, 3, 6, 9), lo=0, hi=10)
        self.fade_in(ax, run_time=0.8)
        xlab = self.label("original values x", color=PASTEL_BLUE, size=25)
        self.slide_in(xlab, [-3.6, -2.85, 0], run_time=0.8)
        pts = [[Xdens_x(x), BASE + y * 8.2, 0] for x, y in zip(D["x"], D["original"])]
        curve = VMobject(color=PASTEL_BLUE, stroke_width=6); curve.set_points_smoothly(pts)
        curve.set_opacity(0); self.add(curve)
        self.play_t(curve.animate.set_opacity(1), run_time=1.6, rate_func=smooth)
        tail = self.label("right tail", color=PASTEL_BLUE, size=27)
        tail.move_to([2.6, 0.9, 0]); self.fade_in(tail, run_time=0.8)
        ax2 = self.axis(Xdens_z, (-1, 0, 1, 2, 3), lo=-1.8, hi=3.4)
        ax2.set_opacity(0); self.add(ax2)
        zlab = self.label("standardised z · mean 0 · s 1", color=PASTEL_GREEN, size=25)
        zlab.move_to([0.4, -2.85, 0]); zlab.set_opacity(0); self.add(zlab)
        pts2 = [[Xdens_z(z), BASE + y * 4.6, 0] for z, y in zip(D["z"], D["standardised"])]
        curve2 = VMobject(color=PASTEL_GREEN, stroke_width=6); curve2.set_points_smoothly(pts2)
        tail2 = self.label("same right tail", color=PASTEL_GREEN, size=27)
        tail2.move_to([3.4, 0.9, 0]); tail2.set_opacity(0); self.add(tail2)
        self.play_t(curve.animate.become(curve2), ax.animate.set_opacity(0),
                    xlab.animate.set_opacity(0), tail.animate.set_opacity(0),
                    run_time=3.6, rate_func=ease_in_out_sine)
        self.remove(ax, xlab, tail)
        self.play_t(ax2.animate.set_opacity(1), zlab.animate.set_opacity(1),
                    tail2.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        notnorm = self.label("not symmetric · not normal", color=CORAL, size=29)
        self.slide_in(notnorm, [-3.2, 2.35, 0], run_time=0.9)
        self.pulse([curve], run_time=1.6, factor=1.04)
        self.sway([notnorm, tail2], run_time=2.4, dy=0.07)
        self.pulse([tail2], run_time=1.5, factor=1.15)
        self.sway([curve], run_time=2.6, dy=0.05)
        self.stage = VGroup(ax2, zlab, curve, tail2, notnorm)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 trap: rainfall stays skewed ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC RAINFALL · n = 12")
        head = self.header("Standardised is not normal")
        ax = self.axis(Xr, (0, 20, 40, 60), lo=0, hi=72)
        self.fade_in(ax, run_time=0.8)
        unit = self.label("daily rainfall · mm", color=TEXT_MUTED, size=24)
        self.slide_in(unit, [-4.2, -2.85, 0], run_time=0.8)
        dots = self.drop_dots([Xr(val) for val in R["values"]], BASE, r=0.17,
                              special=len(R["values"]) - 1)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.07),
                    run_time=2.4, rate_func=ease_out_bounce)
        storm = self.label("storm day · 68 mm", color=CORAL, size=27)
        storm.move_to([Xr(68) - 1.1, 0.85, 0]); self.fade_in(storm, run_time=0.8)
        cluster = self.label("eleven low days", color=PASTEL_BLUE, size=26)
        self.slide_in(cluster, [-4.3, 1.65, 0], run_time=0.9)
        ax2 = self.axis(Xrz, (-0.5, 0, 1, 2, 3), lo=-0.7, hi=3.5)
        ax2.set_opacity(0); self.add(ax2)
        zlab = self.label("rainfall z-scores", color=PASTEL_GREEN, size=25)
        zlab.move_to([-4.0, -2.85, 0]); zlab.set_opacity(0); self.add(zlab)
        targets = []
        stack = Counter()
        for zv in R["z"]:
            k = stack[round(zv, 2)]; stack[round(zv, 2)] += 1
            targets.append([Xrz(zv), BASE + 0.30 + k * 0.40, 0])
        storm2 = self.label("storm z = 3.12", color=CORAL, size=28)
        storm2.move_to([Xrz(R["storm_z"]) - 0.9, 0.85, 0]); storm2.set_opacity(0); self.add(storm2)
        self.play_t(*[d.animate.move_to(t) for d, t in zip(dots, targets)],
                    ax.animate.set_opacity(0), unit.animate.set_opacity(0),
                    storm.animate.set_opacity(0),
                    run_time=3.6, rate_func=ease_in_out_sine)
        self.remove(ax, unit, storm)
        self.play_t(ax2.animate.set_opacity(1), zlab.animate.set_opacity(1),
                    storm2.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        ring = Circle(radius=0.42, color=CORAL, stroke_width=4)
        ring.move_to(targets[-1])
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        pattern = self.label("cluster + outlier · pattern survives", color=GOLD, size=27)
        self.slide_in(pattern, [0.6, 2.35, 0], run_time=0.9)
        self.pulse([ring], run_time=1.5, factor=1.2)
        self.sway([pattern, cluster], run_time=2.4, dy=0.07)
        self.stage = VGroup(ax2, zlab, storm2, cluster, ring, pattern, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B11 trap: same z, different shape (unanswered) ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("UNANSWERED")
        head = self.header("Same z, same percentile?")
        mobs = []
        for cx, col, name, skew in [(-3.3, CORAL, "strongly skewed · schematic", 0.55),
                                    (3.3, CYAN, "nearly symmetric · schematic", 0.0)]:
            curve = self.ghost_curve(cx, -1.35, col, skew=skew)
            curve.set_opacity(0); self.add(curve)
            self.play_t(curve.animate.set_opacity(0.9), run_time=1.4, rate_func=smooth)
            lab = self.label(name, color=col, size=24); lab.move_to([cx, -2.05, 0])
            self.fade_in(lab, run_time=0.7)
            tok = self.token("z", GOLD, r=0.42, size=32)
            tok.move_to([cx + 0.85, 2.9, 0]); self.add(tok)
            self.play_t(tok.animate.move_to([cx + 0.85, 0.85, 0]),
                        run_time=1.8, rate_func=ease_out_bounce)
            mobs += [curve, lab, tok]
        same = self.label("identical z-scores", color=TEXT_LIGHT, size=28)
        self.slide_in(same, [0, 2.35, 0], run_time=0.9)
        q = self.label("percentiles match?", color=GOLD, size=30)
        self.slide_in(q, [0, -2.75, 0], run_time=0.9)
        self.pulse([mobs[2], mobs[5]], run_time=1.6, factor=1.15)
        self.sway([same, q], run_time=2.4, dy=0.07)
        self.stage = VGroup(same, q, *mobs); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        dots = self.drop_dots([Xz(zv) for zv in SM["z"]], -2.35, r=0.16)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.09),
                    run_time=2.6, rate_func=ease_out_bounce)
        line1 = self.label("Shift by centre. Scale by s.", color=TEXT_LIGHT, size=42)
        line2 = self.label("Shape stays itself.", color=GOLD, size=42)
        line1.move_to([0, 2.35, 0]); line2.move_to([0, 1.45, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), line2.animate.set_opacity(1),
                    run_time=1.6, rate_func=smooth)
        rule = Line([-3.4, 0.85, 0], [-3.4, 0.85, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, 0.85, 0], [3.4, 0.85, 0],
                                             color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        line3 = self.label("Centre 0 · spread 1 · compare fairly", color=CYAN, size=32)
        line3.move_to([0, 0.15, 0]); line3.set_opacity(0); self.add(line3)
        self.play_t(line3.animate.set_opacity(1).shift(UP * 0.2), run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(dots, run_time=1.6, factor=1.2)
        self.sway([line1, line3], run_time=2.4, dy=0.07)
        self.pulse([line2], run_time=1.6, factor=1.10)
        self.sway(dots, run_time=2.6, dy=0.06)
        self.takeaway_mobs = VGroup(line1, line2, rule, line3, *dots)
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
