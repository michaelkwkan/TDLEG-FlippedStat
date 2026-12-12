import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild: ONE insight - a missing-data choice decides who a mean
# describes: dropping narrows who speaks, bounds price the silent rows,
# filling invents speakers and manufactures precision.
SERIF = "DejaVu Serif"
BASE = -2.0
SEEN_C, MISS_C, MEAN_C, WARN_C = PASTEL_BLUE, CORAL, PASTEL_GREEN, GOLD

def Xsleep(v): return -5.6 + (v - 6.4) * (11.2 / 1.0)      # 6.4..7.4 h
def Xclinic(v): return -5.6 + (v - 4.4) * (11.2 / 5.6)     # 4.4..10.0 mmHg
def Xhist(i): return -4.8 + i * 2.4

class T3_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.20,"B02":0.94,"B03":1.07,"B04":1.19,"B05":1.20,
                   "B06":1.09,"B07":1.14,"B08":1.07,"B09":1.11,"B10":1.25,
                   "B11":1.10,"B12":1.09}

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

    def token(self, text, color, r=0.40, size=26):
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0),
                      self.label(text, color=INK_DARK, size=size))

    def hollow(self, x, y, r=0.17, color=MISS_C):
        return Circle(radius=r, color=color, stroke_width=4)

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

    def marker(self, x, color, base=BASE, top=0.9):
        line = Line([x, base, 0], [x, top, 0], color=color, stroke_width=5)
        tri = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.16)
        tri.rotate(PI).move_to([x, base - 0.02, 0])
        return VGroup(line, tri)

    def bracket(self, x1, x2, y, color, tick=0.16):
        return VGroup(Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=4),
                      Line([x1, y - tick, 0], [x1, y + tick, 0], color=color, stroke_width=4),
                      Line([x2, y - tick, 0], [x2, y + tick, 0], color=color, stroke_width=4))

    def dot_grid(self, n, cols, cx, cy, dx=0.52, dy=0.52, r=0.17,
                 color=SEEN_C, hollow_idx=(), hollow_color=MISS_C):
        dots = []
        rows = (n + cols - 1) // cols
        for i in range(n):
            x = cx + (i % cols - (cols - 1) / 2) * dx
            y = cy + ((rows - 1) / 2 - i // cols) * dy
            if i in hollow_idx:
                d = self.hollow(x, y, r=r, color=hollow_color)
            else:
                d = Dot(radius=r, color=color, fill_opacity=0.95)
            d.move_to([x, y + 3.2, 0]); d.target_pos = [x, y, 0]
            dots.append(d); self.add(d)
        return dots

    def drop(self, dots, run_time=2.6):
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots],
                                lag_ratio=0.03), run_time=run_time, rate_func=ease_out_bounce)

    def grow_bar(self, x0, x1, y, color, height=0.62, run_time=2.0):
        bar = Rectangle(width=0.08, height=height, fill_color=color,
                        fill_opacity=0.78, stroke_width=0)
        bar.move_to([x0, y, 0]); self.add(bar)
        target = Rectangle(width=abs(x1 - x0), height=height, fill_color=color,
                           fill_opacity=0.78, stroke_width=0)
        target.move_to([(x0 + x1) / 2, y, 0])
        self.play_t(bar.animate.become(target), run_time=run_time, rate_func=ease_out_cubic)
        return bar

    def construct(self):
        v = self.values
        S, BND, MF = v["survey"], v["bounds_sleep"], v["mean_fill"]
        CON, CL, FIN = v["constructed"], v["clinic"], v["finance"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Who Does the Mean Describe?", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.7 · Missing data as a decision", color=TEXT_MUTED, size=28)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: 60 rows, 4 sleep gaps ----------
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · 60 ROWS")
        head = self.header("Mean sleep 6.91 h — who?")
        dots = self.dot_grid(60, 12, -1.4, -0.35, dx=0.58, dy=0.58, r=0.19,
                             hollow_idx=(7, 23, 38, 51))
        self.drop(dots, run_time=3.0)
        gap_lab = self.label("sleep missing · 4", color=MISS_C, size=27)
        self.slide_in(gap_lab, [4.55, 1.55, 0], run_time=0.9)
        code_lab = self.label("commute −99 · 2", color=GOLD, size=27)
        self.slide_in(code_lab, [4.55, 0.75, 0], run_time=0.9)
        tok = self.token("6.91", MEAN_C, r=0.52, size=28)
        tok.move_to([4.55, 2.9, 0]); self.add(tok)
        self.play_t(tok.animate.move_to([4.55, -0.55, 0]), run_time=1.8, rate_func=ease_out_bounce)
        who = self.label("describes whom?", color=CORAL, size=30)
        self.slide_in(who, [4.55, -1.65, 0], run_time=0.9)
        self.pulse([dots[7], dots[23], dots[38], dots[51]], run_time=1.6, factor=1.35)
        self.sway([who, tok], run_time=2.4, dy=0.07)
        self.pulse([tok], run_time=1.5, factor=1.14)
        self.stage = VGroup(gap_lab, code_lab, tok, who, *dots); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PREDICT")
        head = self.header("Commit before we count")
        choices = []
        for txt, col, x in [("all sixty", PASTEL_BLUE, -4.1), ("answerers only", CORAL, 0.0),
                            ("cannot tell yet", GOLD, 4.1)]:
            tok = self.token("?", col, r=0.42, size=34)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.75, 0]
            lab = self.label(txt, color=col, size=27); lab.move_to([x, -0.15, 0])
            lab.set_opacity(0); self.add(tok, lab); choices += [tok, lab]
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in choices[::2]],
                                lag_ratio=0.18), run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in choices[1::2]], run_time=0.9, rate_func=smooth)
        pause = self.label("Pause. Choose one.", color=GOLD, size=31)
        self.slide_in(pause, [-4.2, 2.35, 0], run_time=0.9)
        fill = self.label("fill gaps = harmless?", color=TEXT_LIGHT, size=28)
        self.slide_in(fill, [1.8, -1.55, 0], run_time=0.9)
        self.play_t(self.arc_to(choices[0], [0.0, 1.65, 0], angle=-0.35),
                    run_time=3.0, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(choices[0], [-4.1, 0.75, 0], angle=0.3),
                    run_time=2.6, rate_func=ease_in_out_sine)
        self.pulse([choices[2]], run_time=1.6)
        self.sway([pause, fill], run_time=2.4, dy=0.07)
        self.stage = VGroup(pause, fill, *choices); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B03 build: analysed n per statistic ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC SURVEY")
        head = self.header("Every statistic, its own n")
        codes = self.label("codes declared: blank · unknown · −99", color=GOLD, size=26)
        self.slide_in(codes, [0, 2.45, 0], run_time=0.9)
        rows = []
        def Xn(n): return -4.6 + n * (9.2 / 64)
        for name, n, col, y in [("sleep", 56, PASTEL_BLUE, 1.25),
                                ("commute", 58, PASTEL_PEACH, 0.05),
                                ("both", 54, PASTEL_GREEN, -1.15)]:
            lab = self.label(name, color=col, size=27); lab.move_to([-5.85, y, 0])
            self.fade_in(lab, run_time=0.7)
            bar = self.grow_bar(Xn(0), Xn(n), y, col, run_time=2.2)
            nlab = self.label(f"n = {n}", color=col, size=29)
            nlab.move_to([Xn(n) + 0.85, y, 0]); self.fade_in(nlab, run_time=0.7)
            rows += [lab, bar, nlab]
        note = self.label("file rows = 60 · none uses all", color=TEXT_MUTED, size=26)
        self.slide_in(note, [0, -2.35, 0], run_time=0.9)
        self.pulse([rows[7]], run_time=1.5, factor=1.06)
        self.sway([codes, note], run_time=2.4, dy=0.07)
        self.stage = VGroup(codes, note, *rows); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B04 build: constructed complete cases ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("CONSTRUCTED · SYNTHETIC")
        head = self.header("Deletion chooses its audience")
        dots = self.dot_grid(100, 20, 0, 1.15, dx=0.56, dy=0.44, r=0.16,
                             hollow_idx=tuple(range(80, 100)), hollow_color=TEXT_MUTED)
        self.drop(dots, run_time=3.0)
        lab80 = self.label("80 report · mean 7.0 h", color=PASTEL_BLUE, size=27)
        self.slide_in(lab80, [-3.4, 2.62, 0], run_time=0.9)
        lab20 = self.label("20 silent · secretly 5.5 h", color=TEXT_MUTED, size=27)
        self.slide_in(lab20, [3.6, 2.62, 0], run_time=0.9)
        def Xc(v): return -5.2 + (v - 5.0) * (10.4 / 2.6)
        ax = self.axis(Xc, (5, 6, 7), base=-1.55, lo=5.0, hi=7.6, fmt="{:g} h")
        self.fade_in(ax, run_time=0.8)
        mark = self.marker(Xc(7.0), CORAL, base=-1.55, top=-0.35)
        self.play_t(Create(mark), run_time=1.1, rate_func=smooth)
        mlab = self.label("complete cases 7.0", color=CORAL, size=26)
        mlab.move_to([Xc(7.0) - 0.9, -0.18, 0]); self.fade_in(mlab, run_time=0.8)
        self.play_t(mark.animate.shift(LEFT * (Xc(7.0) - Xc(6.7))),
                    mlab.animate.shift(LEFT * (Xc(7.0) - Xc(6.7))),
                    run_time=2.8, rate_func=ease_in_out_sine)
        elab = self.label("everyone 6.7 · bias +0.3", color=PASTEL_GREEN, size=27)
        elab.move_to([Xc(6.7) - 0.7, -0.18, 0]); elab.set_opacity(0); self.add(elab)
        self.play_t(mlab.animate.set_opacity(0), elab.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(mlab)
        self.pulse(dots[80:], run_time=1.6, factor=1.3)
        self.sway([lab80, lab20, elab], run_time=2.4, dy=0.07)
        self.stage = VGroup(lab80, lab20, ax, mark, elab, *dots); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B05 formalise: mechanism ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("MECHANISM")
        head = self.header("Seen rows versus everybody")
        formula = VGroup(self.label("complete cases:  E(Y | R = 1)", color=CORAL, size=36),
                         self.label("target:  E(Y)", color=PASTEL_GREEN, size=36))
        formula.arrange(DOWN, buff=0.35); formula.move_to([0, 1.75, 0])
        for m in formula: m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in formula], lag_ratio=0.3),
                    run_time=2.4, rate_func=smooth)
        self.pulse([formula[0]], run_time=1.5, factor=1.10)
        toks = []
        for name, dep, col, x in [("MCAR", "depends on nothing", PASTEL_GREEN, -4.2),
                                  ("MAR", "observed variables", GOLD, 0.0),
                                  ("MNAR", "Y itself", CORAL, 4.2)]:
            tok = self.token(name, col, r=0.54, size=21)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, -0.35, 0]
            lab = self.label(dep, color=col, size=25); lab.move_to([x, -1.25, 0])
            lab.set_opacity(0); self.add(tok, lab); toks += [tok, lab]
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks[::2]],
                                lag_ratio=0.2), run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in toks[1::2]], run_time=0.9, rate_func=smooth)
        warn = self.label("independence cannot be verified", color=CORAL, size=28)
        self.slide_in(warn, [0, -2.35, 0], run_time=0.9)
        self.pulse([toks[0]], run_time=1.5, factor=1.16)
        self.pulse([toks[2]], run_time=1.5, factor=1.16)
        self.pulse([toks[4]], run_time=1.6, factor=1.16)
        self.sway([formula, warn], run_time=2.6, dy=0.06)
        self.sway([toks[1], toks[3], toks[5]], run_time=2.4, dy=0.06)
        self.stage = VGroup(formula, warn, *toks); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B06 build: sleep sensitivity bounds ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC SLEEP · BOUNDS")
        head = self.header("Price the missing rows")
        total = self.label("observed total 386.8 h · n = 56", color=PASTEL_BLUE, size=27)
        self.slide_in(total, [0, 2.45, 0], run_time=0.9)
        ax = self.axis(Xsleep, (6.5, 6.75, 7.0, 7.25), lo=6.45, hi=7.3, fmt="{:.2f} h")
        self.fade_in(ax, run_time=0.8)
        centre = self.marker(Xsleep(S["sleep_mean"]), PASTEL_BLUE, top=0.75)
        self.play_t(Create(centre), run_time=1.1, rate_func=smooth)
        clab = self.label("available-case 6.91", color=PASTEL_BLUE, size=26)
        clab.move_to([Xsleep(S["sleep_mean"]), 1.25, 0]); self.fade_in(clab, run_time=0.8)
        interval = Line([Xsleep(S["sleep_mean"]), -0.55, 0],
                        [Xsleep(S["sleep_mean"]), -0.55, 0], color=GOLD, stroke_width=16)
        interval.set_opacity(0.55); self.add(interval)
        target = Line([Xsleep(BND["low"]), -0.55, 0], [Xsleep(BND["high"]), -0.55, 0],
                      color=GOLD, stroke_width=16)
        target.set_opacity(0.55)
        self.play_t(interval.animate.become(target), run_time=3.2, rate_func=ease_in_out_sine)
        lo_lab = self.label("6.71 · all four at 4 h", color=GOLD, size=25)
        lo_lab.move_to([Xsleep(BND["low"]) - 0.55, 0.15, 0]); self.fade_in(lo_lab, run_time=0.8)
        hi_lab = self.label("7.11 · all four at 10 h", color=GOLD, size=25)
        hi_lab.move_to([Xsleep(BND["high"]) + 0.55, 0.15, 0]); self.fade_in(hi_lab, run_time=0.8)
        notci = self.label("assumption-driven · not a confidence interval", color=CORAL, size=27)
        self.slide_in(notci, [0, -2.85, 0], run_time=0.9)
        self.pulse([lo_lab], run_time=1.5, factor=1.14)
        self.pulse([hi_lab], run_time=1.5, factor=1.14)
        self.pulse([interval], run_time=1.6, factor=1.03)
        self.sway([total, notci, clab], run_time=2.4, dy=0.07)
        self.stage = VGroup(total, ax, centre, clab, interval, lo_lab, hi_lab, notci)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B07 build: clinic bounds ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC CLINIC · SHA TIN")
        head = self.header("One in five missing: wider")
        dots = self.dot_grid(120, 24, 0, 1.30, dx=0.48, dy=0.42, r=0.14,
                             hollow_idx=tuple(range(96, 120)))
        self.drop(dots, run_time=3.0)
        lab = self.label("96 return · 24 do not", color=TEXT_LIGHT, size=27)
        self.slide_in(lab, [0, 2.62, 0], run_time=0.9)
        ax = self.axis(Xclinic, (5, 7, 9), base=-1.7, lo=4.6, hi=9.8, fmt="{:g} mmHg")
        self.fade_in(ax, run_time=0.8)
        centre = self.marker(Xclinic(8.0), CORAL, base=-1.7, top=-0.55)
        self.play_t(Create(centre), run_time=1.1, rate_func=smooth)
        clab = self.label("returners 8.0", color=CORAL, size=26)
        clab.move_to([Xclinic(8.0), -0.15, 0]); self.fade_in(clab, run_time=0.8)
        interval = Line([Xclinic(8.0), -1.05, 0], [Xclinic(8.0), -1.05, 0],
                        color=GOLD, stroke_width=16)
        interval.set_opacity(0.55); self.add(interval)
        target = Line([Xclinic(CL["bounds"][0]), -1.05, 0],
                      [Xclinic(CL["bounds"][1]), -1.05, 0], color=GOLD, stroke_width=16)
        target.set_opacity(0.55)
        self.play_t(interval.animate.become(target), run_time=3.2, rate_func=ease_in_out_sine)
        lo_lab = self.label("5.4", color=GOLD, size=28)
        lo_lab.move_to([Xclinic(5.4), -0.45, 0]); self.fade_in(lo_lab, run_time=0.8)
        hi_lab = self.label("9.4", color=GOLD, size=28)
        hi_lab.move_to([Xclinic(9.4), -0.45, 0]); self.fade_in(hi_lab, run_time=0.8)
        assume = self.label("missing assumed −5 to 15 mmHg", color=TEXT_MUTED, size=25)
        self.slide_in(assume, [0, -2.85, 0], run_time=0.9)
        self.pulse(dots[96:], run_time=1.6, factor=1.3)
        self.sway([lab, assume], run_time=2.4, dy=0.07)
        self.stage = VGroup(lab, ax, centre, clab, interval, lo_lab, hi_lab, assume, *dots)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B08 trap: manufactured spike ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC SLEEP · MEAN-FILL")
        head = self.header("Four invented students")
        bars = []; labels = []
        for i, (count, lab_txt) in enumerate(zip(S["hist_observed"],
                                                 ["[5,6)", "[6,7)", "[7,8)", "[8,9)", "[9,10)"])):
            h = count * 0.145
            bar = Rectangle(width=1.55, height=0.08, fill_color=PASTEL_BLUE,
                            fill_opacity=0.78, stroke_width=0)
            bar.move_to([Xhist(i), BASE + 0.04, 0]); self.add(bar)
            target = Rectangle(width=1.55, height=h, fill_color=PASTEL_BLUE,
                               fill_opacity=0.78, stroke_width=0)
            target.move_to([Xhist(i), BASE + h / 2, 0])
            lab = self.label(lab_txt, color=TEXT_MUTED, size=23)
            lab.move_to([Xhist(i), BASE - 0.38, 0]); lab.set_opacity(0); self.add(lab)
            bars.append((bar, target)); labels.append(lab)
        self.play_t(LaggedStart(*[b.animate.become(t) for b, t in bars], lag_ratio=0.15),
                    run_time=3.0, rate_func=ease_out_cubic)
        self.play_t(*[l.animate.set_opacity(1) for l in labels], run_time=0.8, rate_func=smooth)
        unit = self.label("sleep hours · students per bin", color=TEXT_MUTED, size=24)
        self.slide_in(unit, [0, -2.85, 0], run_time=0.9)
        invented = []
        for k in range(4):
            blk = Rectangle(width=1.55, height=0.145, fill_color=CORAL,
                            fill_opacity=0.9, stroke_width=0)
            blk.move_to([Xhist(1), 2.9, 0])
            blk.target_pos = [Xhist(1), BASE + 19 * 0.145 + 0.0725 + k * 0.145, 0]
            invented.append(blk); self.add(blk)
        self.play_t(LaggedStart(*[b.animate.move_to(b.target_pos) for b in invented],
                                lag_ratio=0.2), run_time=2.8, rate_func=ease_out_bounce)
        spike = self.label("bin [6,7): 19 → 23 invented", color=CORAL, size=27)
        self.slide_in(spike, [2.9, 2.45, 0], run_time=0.9)
        nlab = self.label("n 56 → 60 · mean stays 6.91", color=GOLD, size=27)
        self.slide_in(nlab, [-3.3, 2.45, 0], run_time=0.9)
        self.pulse(invented, run_time=1.6, factor=1.08)
        self.pulse([bars[1][0]], run_time=1.5, factor=1.05)
        self.sway([spike, nlab, unit], run_time=2.4, dy=0.07)
        self.stage = VGroup(unit, spike, nlab, *labels, *[b for b, _ in bars], *invented)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 formalise: shrinkage mechanism ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("WHY SPREAD SHRINKS")
        head = self.header("Same numerator, bigger divisor")
        formula = VGroup(self.label("s²  =  SS / (n − 1)", color=TEXT_LIGHT, size=42),
                         self.label("SS stays 37.96 · deviation 0 each", color=CYAN, size=28))
        formula.arrange(DOWN, buff=0.35); formula.move_to([0, 1.95, 0])
        for m in formula: m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in formula], lag_ratio=0.3),
                    run_time=2.4, rate_func=smooth)
        div = self.token("55", PASTEL_BLUE, r=0.52, size=30)
        div.move_to([-2.6, 0.55, 0]); div.set_opacity(0); self.add(div)
        self.play_t(div.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        div_lab = self.label("divisor", color=TEXT_MUTED, size=25)
        div_lab.move_to([-2.6, -0.25, 0]); self.fade_in(div_lab, run_time=0.7)
        self.play_t(self.arc_to(div, [2.6, 0.55, 0], angle=-0.35),
                    run_time=2.8, rate_func=ease_in_out_sine)
        div59 = self.token("59", CORAL, r=0.52, size=30)
        div59.move_to([2.6, 0.55, 0]); div59.set_opacity(0); self.add(div59)
        self.play_t(div.animate.set_opacity(0), div59.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(div)
        rows = []
        def Xsd(sd): return -4.6 + sd * (9.2 / 0.95)
        for name, sd, col, y in [("honest s", MF["sd_observed"], PASTEL_BLUE, -1.15),
                                 ("filled s", MF["sd_filled"], CORAL, -2.05)]:
            lab = self.label(name, color=col, size=25); lab.move_to([-5.85, y, 0])
            self.fade_in(lab, run_time=0.7)
            bar = self.grow_bar(Xsd(0), Xsd(sd), y, col, height=0.5, run_time=2.0)
            vlab = self.label(f"{sd:.3f} h", color=col, size=26)
            vlab.move_to([Xsd(sd) + 0.85, y, 0]); self.fade_in(vlab, run_time=0.7)
            rows += [lab, bar, vlab]
        factor = self.label("factor √(55/59) ≈ 0.966", color=GOLD, size=28)
        self.slide_in(factor, [2.6, -0.25, 0], run_time=0.9)
        self.pulse([div59, factor], run_time=1.6, factor=1.14)
        self.sway([formula], run_time=2.4, dy=0.06)
        self.stage = VGroup(formula, div59, div_lab, factor, *rows)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 trap: finance suspensions ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC STOCK · HONG KONG")
        head = self.header("Filling flatters risk")
        days = self.dot_grid(50, 25, 0, 1.70, dx=0.48, dy=0.5, r=0.15,
                             hollow_idx=tuple(range(40, 50)))
        self.drop(days, run_time=2.8)
        dlab = self.label("40 traded · 10 suspended", color=TEXT_LIGHT, size=27)
        self.slide_in(dlab, [0, 2.62, 0], run_time=0.9)
        rows = []
        def Xpct(p): return -4.6 + p * (7.6 / 1.35)
        for name, val, col, y, fmt in [("SD honest", 1.20, PASTEL_BLUE, 0.55, "1.20%"),
                                       ("SD filled", FIN["sd_filled_pct"], CORAL, -0.35, "1.07%"),
                                       ("naive SE", FIN["se_filled_naive_pct"], GOLD, -1.25, "0.151%")]:
            lab = self.label(name, color=col, size=25); lab.move_to([-5.9, y, 0])
            self.fade_in(lab, run_time=0.7)
            bar = self.grow_bar(Xpct(0), Xpct(val), y, col, height=0.52, run_time=2.0)
            vlab = self.label(fmt, color=col, size=26)
            vlab.move_to([Xpct(val) + 0.85, y, 0]); self.fade_in(vlab, run_time=0.7)
            rows += [lab, bar, vlab]
        se_note = self.label("naive SE 0.190% → 0.151% · about −20%", color=GOLD, size=26)
        self.slide_in(se_note, [0.4, -2.25, 0], run_time=0.9)
        mnar = self.label("suspension may signal bad news", color=CORAL, size=26)
        self.slide_in(mnar, [0.4, -2.85, 0], run_time=0.9)
        self.pulse(days[40:], run_time=1.6, factor=1.3)
        self.sway([dlab, se_note], run_time=2.4, dy=0.07)
        self.stage = VGroup(dlab, se_note, mnar, *rows, *days)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B11 trap: unanswered variant ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("UNANSWERED")
        head = self.header("Same report, same truth?")
        mobs = []
        for y, col, name, gaps in [(1.15, PASTEL_BLUE, "gaps random · schematic", (3, 9, 14, 18)),
                                   (-0.85, CORAL, "shortest sleepers refuse · schematic", (0, 1, 2, 3))]:
            dots = []
            for i in range(20):
                x = -5.4 + i * 0.57
                d = self.hollow(x, y, r=0.17, color=col) if i in gaps else \
                    Dot(radius=0.17, color=col, fill_opacity=0.95)
                d.move_to([x, y + 2.6, 0]); d.target_pos = [x, y, 0]
                dots.append(d); self.add(d)
            self.drop(dots, run_time=2.4)
            lab = self.label(name, color=col, size=25); lab.move_to([0, y - 0.55, 0])
            self.fade_in(lab, run_time=0.8)
            mobs += dots + [lab]
        same = self.label("both: 6.91 h · n = 56 of 60", color=TEXT_LIGHT, size=28)
        self.slide_in(same, [0, 2.45, 0], run_time=0.9)
        q = self.label("full-file means must agree?", color=GOLD, size=30)
        self.slide_in(q, [0, -2.55, 0], run_time=0.9)
        self.pulse([same], run_time=1.6, factor=1.10)
        self.sway([q], run_time=2.4, dy=0.07)
        self.pulse([q], run_time=1.5, factor=1.12)
        self.sway([same], run_time=2.4, dy=0.06)
        self.stage = VGroup(same, q, *mobs); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        toks = []
        for txt, col, x in [("6.91 h", PASTEL_BLUE, -4.2), ("56 / 60", PASTEL_GREEN, 0.0),
                            ("6.71–7.11", GOLD, 4.2)]:
            tok = self.token(txt, col, r=0.82, size=23)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.55, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks],
                                lag_ratio=0.2), run_time=2.8, rate_func=ease_out_bounce)
        labs = []
        for txt, col, x in [("estimate", PASTEL_BLUE, -4.2), ("analysed n", PASTEL_GREEN, 0.0),
                            ("assumption", GOLD, 4.2)]:
            lab = self.label(txt, color=col, size=27); lab.move_to([x, -0.55, 0])
            self.fade_in(lab, run_time=0.7); labs.append(lab)
        line1 = self.label("Dropping chooses who speaks.", color=TEXT_LIGHT, size=38)
        line2 = self.label("Filling invents speakers.", color=CORAL, size=38)
        line1.move_to([0, 2.45, 0]); line2.move_to([0, -1.55, 0])
        for m in (line1, line2): m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        rule = Line([-3.4, -2.15, 0], [-3.4, -2.15, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.15, 0], [3.4, -2.15, 0],
                                             color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(line2.animate.set_opacity(1).shift(UP * 0.15), run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(toks, run_time=1.6, factor=1.12)
        self.pulse([labs[0]], run_time=1.4, factor=1.16)
        self.pulse([labs[1]], run_time=1.4, factor=1.16)
        self.pulse([labs[2]], run_time=1.4, factor=1.16)
        self.sway(toks, run_time=2.6, dy=0.06)
        self.sway([line1, line2], run_time=2.6, dy=0.06)
        self.takeaway_mobs = VGroup(line1, line2, rule, *toks, *labs)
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
