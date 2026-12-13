import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_in_quad,
    ease_out_bounce, ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5 rebuild, workflow archetype: ONE insight - disagreement between tools
# is diagnosable evidence when judged counts-first against an independent
# recomputation: a named convention is clarified, manufactured values or a
# swallowed missing code are logged errors. Simulated generic interfaces
# only (no proprietary UI/logos); verified outputs verbatim from the deck;
# illustrative outputs labelled illustrative, as the deck labels them.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"
BASE = -2.0

class T3_8_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01": 1.09, "B02": 0.86, "B03": 1.29, "B04": 1.06,
                   "B05": 1.47, "B06": 1.08, "B07": 0.90, "B08": 1.12,
                   "B09": 1.40, "B10": 1.38, "B11": 0.92, "B12": 1.09,
                   "B13": 1.02}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(),
                                np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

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
        """Stream mono lines one by one with a travelling cursor block."""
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

    def stamp(self, text, color, pos, angle=-0.14):
        t = self.label(text, color=color, size=40)
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5,
                               height=0.95, fill_opacity=0,
                               stroke_color=color, stroke_width=4)
        g = VGroup(box, t); g.move_to([pos[0], pos[1], 0]); g.rotate(angle)
        g.scale(2.2); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(1 / 2.2).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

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
        tri = Triangle(fill_color=color, fill_opacity=1,
                       stroke_width=0).scale(0.16)
        tri.rotate(PI).move_to([x, base - 0.02, 0])
        return VGroup(line, tri)

    def grow_bar(self, x0, x1, y, color, height=0.55, run_time=2.0):
        bar = Rectangle(width=0.08, height=height, fill_color=color,
                        fill_opacity=0.78, stroke_width=0)
        bar.move_to([x0, y, 0]); self.add(bar)
        target = Rectangle(width=abs(x1 - x0), height=height,
                           fill_color=color, fill_opacity=0.78,
                           stroke_width=0)
        target.move_to([(x0 + x1) / 2, y, 0])
        self.play_t(bar.animate.become(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return bar

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("Disagreement Is Evidence", color=TEXT_LIGHT,
                           size=52)
        title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.8 · Copilot lab: summaries from three tools",
                           color=TEXT_MUTED, size=26)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1),
                    title.animate.set_opacity(1), run_time=1.1,
                    rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1),
                    logo.animate.set_opacity(1), run_time=1.0,
                    rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: three windows, three spreads ----------
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE · SYNTHETIC")
        head = self.header("Same file. Three spreads.")
        mobs = []
        specs = [("generic chat", "0.83", PASTEL_BLUE, -4.35),
                 ("spreadsheet", "0.82", GOLD, 0.0),
                 ("console", "0.80", CORAL, 4.35)]
        for name, sd, col, x in specs:
            win = self.window(name, x, 0.15, color=col)
            self.fade_in(win, run_time=0.8)
            tok = self.token(sd, col, r=0.62, size=30)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.35, 0]
            self.add(tok)
            lab = self.label("sleep SD · hours", color=col, size=24)
            lab.move_to([x, -0.85, 0]); self.fade_in(lab, run_time=0.7)
            mobs += [win, tok, lab]
        self.play_t(LaggedStart(
            *[t.animate.move_to(t.target_pos) for t in mobs[1::3]],
            lag_ratio=0.22), run_time=3.0, rate_func=ease_out_bounce)
        file_lab = self.label("one synthetic file · 60 rows", color=TEXT_LIGHT,
                              size=28)
        self.slide_in(file_lab, [0, -2.35, 0], run_time=0.9)
        self.pulse([mobs[1]], run_time=1.5, factor=1.16)
        self.pulse([mobs[4]], run_time=1.5, factor=1.16)
        self.pulse([mobs[7]], run_time=1.6, factor=1.16)
        self.sway([file_lab], run_time=2.4, dy=0.07)
        self.stage = VGroup(file_lab, *mobs); self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PREDICT")
        head = self.header("Commit before any reveal")
        choices = []
        for txt, col, x in [("0.83", PASTEL_BLUE, -4.1), ("0.82", GOLD, 0.0),
                            ("0.80", CORAL, 4.1)]:
            tok = self.token(txt, col, r=0.58, size=30)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.75, 0]
            self.add(tok); choices.append(tok)
        self.play_t(LaggedStart(
            *[t.animate.move_to(t.target_pos) for t in choices],
            lag_ratio=0.18), run_time=2.8, rate_func=ease_out_bounce)
        pause = self.label("Pause. Choose one.", color=GOLD, size=31)
        self.slide_in(pause, [-4.2, 2.35, 0], run_time=0.9)
        ev = self.label("what evidence separates them?", color=TEXT_LIGHT,
                        size=28)
        self.slide_in(ev, [1.8, -1.55, 0], run_time=0.9)
        q = self.token("?", PASTEL_PURPLE, r=0.42, size=34)
        q.move_to([-4.1, -0.35, 0]); self.add(q)
        for x in (0.0, 4.1, -4.1):
            self.play_t(self.arc_to(q, [x, -0.35, 0], angle=-0.4),
                        run_time=2.6, rate_func=ease_in_out_sine)
        self.pulse(choices, run_time=1.6, factor=1.12)
        self.sway([pause, ev], run_time=2.4, dy=0.07)
        self.stage = VGroup(pause, ev, q, *choices)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B03 build: three independent routes, prompt typed ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SIMULATED · GENERIC")
        head = self.header("Three routes, kept apart")
        win = self.window("generic chat · simulated", -3.1, -0.1, w=7.4,
                          h=4.6, color=CYAN)
        self.fade_in(win, run_time=0.9)
        lines = self.type_lines(
            ["60 rows · synthetic file",
             "sleep missing: blank / unknown",
             "commute missing: code -99",
             "name rule · divisor · bins",
             "counts first, then summaries"],
            x=-6.35, y=1.35, size=24, run_time=1.05, dy=0.62)
        routes = []
        for txt, col, y in [("fresh chat", PASTEL_BLUE, 1.55),
                            ("your formulas", GOLD, 0.35),
                            ("your script", PASTEL_GREEN, -0.85)]:
            tok = self.token("✓", col, r=0.34, size=28)
            tok.move_to([2.0, y, 0]); tok.set_opacity(0); self.add(tok)
            lab = self.label(txt, color=col, size=27)
            lab.move_to([4.2, y, 0]); lab.set_opacity(0); self.add(lab)
            self.play_t(tok.animate.set_opacity(1),
                        lab.animate.set_opacity(1), run_time=0.9,
                        rate_func=smooth)
            routes += [tok, lab]
        save = self.label("save before peeking", color=CORAL, size=28)
        self.slide_in(save, [4.2, -2.8, 0], run_time=0.9)
        self.pulse([routes[0], routes[2], routes[4]], run_time=1.6,
                   factor=1.2)
        self.sway([save], run_time=2.4, dy=0.07)
        self.stage = VGroup(win, save, *lines, *routes)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B04 formalise: judging order, rounding vs count ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("JUDGING ORDER")
        head = self.header("Counts before digits")
        toks = []
        specs = [("rows", PASTEL_BLUE), ("codes", PASTEL_PEACH),
                  ("n used", PASTEL_GREEN), ("method", GOLD),
                  ("claim", PASTEL_PURPLE)]
        for i, (txt, col) in enumerate(specs):
            x = -5.0 + 2.5 * i
            tok = self.token(str(i + 1), col, r=0.42, size=30)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 1.75, 0]
            lab = self.label(txt, color=col, size=26)
            lab.move_to([x, 1.0, 0]); lab.set_opacity(0)
            self.add(tok, lab); toks += [tok, lab]
        self.play_t(LaggedStart(
            *[t.animate.move_to(t.target_pos) for t in toks[::2]],
            lag_ratio=0.16), run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in toks[1::2]],
                    run_time=0.9, rate_func=smooth)
        for i in range(5):
            self.pulse([toks[2 * i]], run_time=1.0, factor=1.22)
        round_lab = self.label("6.91 vs 6.9071 · rounding",
                               color=PASTEL_GREEN, size=27)
        self.slide_in(round_lab, [-3.3, -0.55, 0], run_time=0.9)
        band = Line([-5.6, -1.35, 0], [-0.2, -1.35, 0], color=PASTEL_GREEN,
                    stroke_width=10)
        band.set_opacity(0.4); self.fade_in(band, opacity=0.4, run_time=0.8)
        m1 = self.marker(-3.4, PASTEL_BLUE, base=-1.35, top=-0.85)
        m2 = self.marker(-2.4, GOLD, base=-1.35, top=-0.85)
        self.play_t(Create(m1), Create(m2), run_time=1.2, rate_func=smooth)
        n_lab = self.label("n = 60 vs 56 recorded", color=CORAL,
                           size=27)
        self.slide_in(n_lab, [4.0, -0.55, 0], run_time=0.9)
        cross = VGroup(Line([2.2, -1.75, 0], [5.0, -0.95, 0], color=CORAL,
                            stroke_width=6),
                       Line([2.2, -0.95, 0], [5.0, -1.75, 0], color=CORAL,
                            stroke_width=6))
        self.play_t(Create(cross), run_time=1.2, rate_func=smooth)
        self.sway([round_lab, n_lab], run_time=2.4, dy=0.07)
        self.stage = VGroup(round_lab, band, m1, m2, n_lab, cross, *toks)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B05 build: verified console output streams ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("VERIFIED OUTPUT")
        head = self.header("Diagnostics stream first")
        win = self.window("script console · simulated", -2.2, -0.15, w=9.2,
                          h=4.9, color=PASTEL_GREEN)
        self.fade_in(win, run_time=0.9)
        lines = self.type_lines(
            ["rows read: 60",
             "sleep missing: blank 3  unknown 1",
             "commute missing: -99 code 2",
             "sleep: n=56 mean=6.9071 median=7.00",
             "sd(n-1)=0.8307  sd(n)=0.8233",
             "commute: n=58 mean=45.4483"],
            x=-6.35, y=1.55, size=23, run_time=1.05, dy=0.6)
        seal = self.seal([4.85, 1.15, 0], r=0.55)
        self.fade_in(seal, run_time=0.8)
        seal_lab = self.label("checked by running", color=PASTEL_GREEN,
                              size=23)
        seal_lab.move_to([4.85, 0.25, 0]); self.fade_in(seal_lab,
                                                        run_time=0.8)
        counts_lab = self.label("counts first", color=GOLD, size=28)
        self.slide_in(counts_lab, [4.85, -1.15, 0], run_time=0.9)
        self.pulse([seal], run_time=1.6, factor=1.18)
        self.sway([counts_lab, seal_lab], run_time=2.4, dy=0.07)
        self.stage = VGroup(win, seal, seal_lab, counts_lab, *lines)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B06 formalise: divisor fingerprint ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("CONVENTION · CLARIFY")
        head = self.header("Fingerprint: the divisor")
        formula = self.label("s²  =  SS / (n − 1)     ·     n = 56 genuine",
                             color=TEXT_LIGHT, size=34)
        formula.move_to([0, 2.35, 0]); self.fade_in(formula, run_time=0.9)
        div = self.token("55", PASTEL_BLUE, r=0.52, size=30)
        div.move_to([-2.6, 1.05, 0]); self.fade_in(div, run_time=0.8)
        div_lab = self.label("requested divisor", color=TEXT_MUTED, size=25)
        div_lab.move_to([-2.6, 0.25, 0]); self.fade_in(div_lab, run_time=0.7)
        self.play_t(self.arc_to(div, [2.6, 1.05, 0], angle=-0.35),
                    div_lab.animate.set_opacity(0),
                    run_time=2.8, rate_func=ease_in_out_sine)
        self.remove(div_lab)
        div56 = self.token("56", GOLD, r=0.52, size=30)
        div56.move_to([2.6, 1.05, 0]); div56.set_opacity(0); self.add(div56)
        used_lab = self.label("divisor used", color=GOLD, size=25)
        used_lab.move_to([2.6, 0.25, 0]); used_lab.set_opacity(0)
        self.add(used_lab)
        self.play_t(div.animate.set_opacity(0), div56.animate.set_opacity(1),
                    used_lab.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(div)
        def Xsd(sd):
            return -5.2 + (sd - 0.79) * (10.4 / 0.07)
        ax = self.axis(Xsd, (0.80, 0.82, 0.84), base=-1.7, lo=0.79, hi=0.86,
                       fmt="{:.2f} h")
        self.fade_in(ax, run_time=0.8)
        mark = self.marker(Xsd(v["sd_variants"]["sd_n_1"]), PASTEL_BLUE,
                           base=-1.7, top=-0.55)
        self.play_t(Create(mark), run_time=1.1, rate_func=smooth)
        mlab = self.label("0.831 requested", color=PASTEL_BLUE, size=26)
        mlab.move_to([Xsd(0.8307) - 0.8, -0.25, 0])
        self.fade_in(mlab, run_time=0.8)
        shift = Xsd(0.8307) - Xsd(0.8233)
        self.play_t(mark.animate.shift(LEFT * shift),
                    mlab.animate.shift(LEFT * shift), run_time=2.8,
                    rate_func=ease_in_out_sine)
        glab = self.label("0.823 · divisor changed", color=GOLD, size=26)
        glab.move_to([Xsd(0.8233) - 0.8, -0.25, 0]); glab.set_opacity(0)
        self.add(glab)
        self.play_t(mlab.animate.set_opacity(0), glab.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(mlab)
        self.pulse([div56], run_time=1.6, factor=1.16)
        self.sway([formula, glab], run_time=2.4, dy=0.06)
        self.stage = VGroup(formula, div56, used_lab, ax, mark, glab)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B07 trap: mean-filling manufactures values ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE · H1")
        head = self.header("Darker story: invented rows")
        dots = []
        for i in range(60):
            x = -5.9 + (i % 15) * 0.62
            y = 1.85 - (i // 15) * 0.62
            if i in (7, 23, 38, 51):
                d = Circle(radius=0.19, color=CORAL, stroke_width=4)
            else:
                d = Dot(radius=0.19, color=PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([x, y + 2.6, 0]); d.target_pos = [x, y, 0]
            dots.append(d); self.add(d)
        self.play_t(LaggedStart(
            *[d.animate.move_to(d.target_pos) for d in dots],
            lag_ratio=0.02), run_time=3.0, rate_func=ease_out_bounce)
        gap_lab = self.label("4 sleep gaps", color=CORAL, size=27)
        self.slide_in(gap_lab, [4.65, 1.85, 0], run_time=0.9)
        invented = []
        for i in (7, 23, 38, 51):
            blk = Dot(radius=0.19, color=CORAL, fill_opacity=1)
            blk.move_to([4.9, 2.9, 0]); blk.target_pos = dots[i].target_pos
            invented.append(blk); self.add(blk)
        self.play_t(LaggedStart(
            *[b.animate.move_to(b.target_pos) for b in invented],
            lag_ratio=0.2), run_time=2.8, rate_func=ease_out_bounce)
        n_lab = self.label("n 56 → 60", color=GOLD, size=27)
        self.slide_in(n_lab, [4.65, 0.85, 0], run_time=0.9)
        def Xsd2(sd):
            return -5.55 + sd * (8.3 / 0.95)
        rows = []
        for name, sd, col, y in [("honest", 0.8307, PASTEL_BLUE, -1.15),
                                 ("filled", 0.8021, CORAL, -2.05)]:
            lab = self.label(name, color=col, size=25)
            lab.move_to([-6.4, y, 0]); self.fade_in(lab, run_time=0.7)
            bar = self.grow_bar(Xsd2(0), Xsd2(sd), y, col, height=0.5,
                                run_time=2.0)
            vlab = self.label(f"{sd:.3f} h", color=col, size=26)
            vlab.move_to([Xsd2(sd) + 0.85, y, 0])
            self.fade_in(vlab, run_time=0.7)
            rows += [lab, bar, vlab]
        stamp = self.stamp("H1", CORAL, [5.1, -1.55])
        self.pulse(invented, run_time=1.6, factor=1.35)
        self.sway([gap_lab, n_lab], run_time=2.4, dy=0.07)
        self.stage = VGroup(gap_lab, n_lab, stamp, *rows, *dots, *invented)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B08 build: quartile rules slide Q3 ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("CONVENTION · RECORD RULE")
        head = self.header("Quartiles slide by rule")
        def Xq(val):
            return -5.6 + (val - 6.25) * (11.2 / 1.4)
        ax = self.axis(Xq, (6.4, 6.8, 7.2, 7.6), base=-1.7, lo=6.3, hi=7.65,
                       fmt="{:.1f} h")
        self.fade_in(ax, run_time=0.8)
        q1 = self.marker(Xq(6.40), PASTEL_GREEN, base=-1.7, top=0.65)
        self.play_t(Create(q1), run_time=1.1, rate_func=smooth)
        q1_lab = self.label("Q1 = 6.40 · every rule", color=PASTEL_GREEN,
                            size=26)
        q1_lab.move_to([Xq(6.40) + 0.7, 1.05, 0])
        self.fade_in(q1_lab, run_time=0.8)
        mobs = [ax, q1, q1_lab]
        for val, name, col, y in [(7.425, "inclusive", PASTEL_BLUE, 2.0),
                                  (7.450, "halves", GOLD, 1.15),
                                  (7.475, "exclusive", CORAL, 0.3)]:
            tok = self.token(f"{val:.3f}", col, r=0.42, size=20)
            tok.move_to([Xq(6.40), y, 0]); self.add(tok)
            self.play_t(tok.animate.move_to([Xq(val), y, 0]), run_time=2.2,
                        rate_func=ease_in_out_sine)
            lab = self.label(name, color=col, size=25)
            lab.move_to([Xq(val) - 1.55, y, 0]); self.fade_in(lab,
                                                              run_time=0.7)
            mobs += [tok, lab]
        iqr = self.label("IQR 1.025 inclusive · 1.075 exclusive",
                         color=TEXT_LIGHT, size=27)
        self.slide_in(iqr, [0, -2.75, 0], run_time=0.9)
        self.pulse([q1], run_time=1.5, factor=1.08)
        self.sway([iqr, q1_lab], run_time=2.4, dy=0.07)
        self.stage = VGroup(iqr, *mobs)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B09 build: histogram counts audit ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · SPECIFIED BINS")
        head = self.header("Bars must sum to n")
        bars, labels = [], []
        counts = v["hist"]["sleep_counts"]
        for i, (count, lab_txt) in enumerate(
                zip(counts, ["[5,6)", "[6,7)", "[7,8)", "[8,9)", "[9,10)"])):
            x = -4.8 + i * 2.4
            h = count * 0.145
            bar = Rectangle(width=1.55, height=0.08, fill_color=PASTEL_BLUE,
                            fill_opacity=0.78, stroke_width=0)
            bar.move_to([x, BASE + 0.04, 0]); self.add(bar)
            target = Rectangle(width=1.55, height=h, fill_color=PASTEL_BLUE,
                               fill_opacity=0.78, stroke_width=0)
            target.move_to([x, BASE + h / 2, 0])
            lab = self.label(lab_txt, color=TEXT_MUTED, size=23)
            lab.move_to([x, BASE - 0.38, 0]); lab.set_opacity(0)
            self.add(lab)
            clab = self.label(str(count), color=TEXT_LIGHT, size=28)
            clab.move_to([x, BASE + h + 0.35, 0]); clab.set_opacity(0)
            self.add(clab)
            bars.append((bar, target)); labels += [lab, clab]
        self.play_t(LaggedStart(
            *[b.animate.become(t) for b, t in bars], lag_ratio=0.15),
            run_time=3.0, rate_func=ease_out_cubic)
        self.play_t(*[l.animate.set_opacity(1) for l in labels],
                    run_time=0.9, rate_func=smooth)
        sum_lab = self.label("sleep 7+19+25+4+1 = 56", color=PASTEL_GREEN,
                             size=26)
        self.slide_in(sum_lab, [-3.65, 2.45, 0], run_time=0.9)
        comm_lab = self.label("commute 6+16+21+13+2 = 58", color=GOLD,
                              size=26)
        self.slide_in(comm_lab, [3.65, 2.45, 0], run_time=0.9)
        mis = self.label("illustrative: “most 60–80”", color=CORAL, size=26)
        self.slide_in(mis, [0, -2.85, 0], run_time=0.9)
        cross = VGroup(Line([-1.9, -3.05, 0], [1.9, -2.65, 0], color=CORAL,
                            stroke_width=5))
        self.play_t(Create(cross), run_time=1.0, rate_func=smooth)
        self.pulse([sum_lab, comm_lab], run_time=1.6, factor=1.1)
        self.sway([mis], run_time=2.4, dy=0.06)
        self.stage = VGroup(sum_lab, comm_lab, mis, cross, *labels,
                            *[b for b, _ in bars])
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B10 trap: -99 swallowed as data ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE · H1")
        head = self.header("The minimum betrays it")
        def Xc(val):
            return -5.6 + (val - 38.0) * (11.2 / 10.0)
        ax = self.axis(Xc, (40, 42, 44, 46), base=-1.7, lo=38.5, hi=47.5,
                       fmt="{:g} min")
        self.fade_in(ax, run_time=0.8)
        mark = self.marker(Xc(45.45), PASTEL_GREEN, base=-1.7, top=0.35)
        self.play_t(Create(mark), run_time=1.1, rate_func=smooth)
        mlab = self.label("verified 45.45 · n = 58", color=PASTEL_GREEN,
                          size=27)
        mlab.move_to([Xc(45.45) - 0.9, 0.85, 0])
        self.fade_in(mlab, run_time=0.8)
        codes = []
        for i in range(2):
            tok = self.token("-99", CORAL, r=0.5, size=24)
            tok.move_to([5.6, 2.9, 0])
            tok.target_pos = [Xc(40.63) + (i - 0.5) * 1.3, 1.85, 0]
            codes.append(tok); self.add(tok)
        self.play_t(LaggedStart(
            *[t.animate.move_to(t.target_pos) for t in codes],
            lag_ratio=0.25), run_time=2.8, rate_func=ease_out_bounce)
        shift = Xc(45.45) - Xc(40.63)
        self.play_t(mark.animate.shift(LEFT * shift),
                    mlab.animate.shift(LEFT * shift), run_time=2.8,
                    rate_func=ease_in_out_sine)
        bad = self.label("reported 40.63 · n = 60 · min -99", color=CORAL,
                         size=27)
        bad.move_to([Xc(40.63) + 0.6, 0.85, 0]); bad.set_opacity(0)
        self.add(bad)
        self.play_t(mlab.animate.set_opacity(0), bad.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(mlab)
        scope = self.label("synthetic rows ≠ a university", color=GOLD,
                           size=27)
        self.slide_in(scope, [0, -2.75, 0], run_time=0.9)
        stamp = self.stamp("H1", CORAL, [5.3, -0.75])
        self.pulse(codes, run_time=1.6, factor=1.2)
        self.sway([bad, scope], run_time=2.4, dy=0.07)
        self.stage = VGroup(ax, mark, bad, scope, stamp, *codes)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B11 build: discrepancy log + cross-check rail ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("DISCREPANCY LOG")
        head = self.header("Log it, then cross-check")
        panel = RoundedRectangle(corner_radius=0.22, width=8.6, height=4.4,
                                 fill_color=SURFACE, fill_opacity=0.55,
                                 stroke_color=CYAN, stroke_width=3)
        panel.move_to([-2.3, -0.1, 0]); self.fade_in(panel, run_time=0.9)
        rows = self.type_lines(
            ["SD 0.823 · divisor · convention",
             "SD 0.802 · filled gaps · H1",
             "mean 40.63 · code kept · H1",
             "Q3 7.475 · exclusive · kept"],
            x=-6.15, y=1.35, size=23, run_time=1.05, dy=0.78)
        rail = []
        for i, ch in enumerate("CROSS"):
            col = TEXT_MUTED
            circ = Circle(radius=0.34, fill_color=SURFACE, fill_opacity=1,
                          stroke_color=col, stroke_width=2)
            circ.move_to([5.5, 2.15 - 1.05 * i, 0])
            lt = self.label(ch, color=col, size=30)
            lt.move_to(circ.get_center())
            g = VGroup(circ, lt); g.set_opacity(0); self.add(g)
            rail.append(g)
        self.play_t(LaggedStart(
            *[g.animate.set_opacity(1) for g in rail], lag_ratio=0.15),
            run_time=2.2, rate_func=smooth)
        names = ["Count", "Recompute", "Other tools", "Principles", "Scope"]
        name_mobs = []
        for i, nm in enumerate(names):
            lab = self.label(nm, color=GOLD, size=23)
            lab.move_to([5.5 - 0.55 - lab.width / 2, 2.15 - 1.05 * i, 0])
            lab.set_opacity(0); self.add(lab); name_mobs.append(lab)
            self.play_t(rail[i][0].animate.set_stroke(color=GOLD, width=4),
                        rail[i][1].animate.set_color(GOLD),
                        lab.animate.set_opacity(1), run_time=0.9,
                        rate_func=smooth)
            self.pulse([rail[i]], run_time=0.9, factor=1.18)
        agree = self.label("agreement ≠ proof", color=CORAL, size=27)
        self.slide_in(agree, [-2.3, -2.75, 0], run_time=0.9)
        self.sway([agree], run_time=2.4, dy=0.07)
        self.stage = VGroup(panel, agree, *rows, *rail, *name_mobs)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B12 trap: harder variant, unanswered ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("UNANSWERED")
        head = self.header("A fourth summary arrives")
        win = self.window("generic tool · simulated", -3.4, -0.1, w=6.4,
                          h=4.4, color=PASTEL_PURPLE)
        self.fade_in(win, run_time=0.9)
        lines = self.type_lines(
            ["mean matches yours exactly",
             "usable count differs",
             "quartile rule unstated",
             "confident population claim"],
            x=-6.15, y=1.25, size=24, run_time=1.05, dy=0.78)
        toks = []
        for txt, col, y in [("✓", PASTEL_GREEN, 1.55), ("n?", CORAL, 0.35),
                            ("rule?", GOLD, -0.85)]:
            tok = self.token(txt, col, r=0.48, size=24)
            tok.move_to([3.6, 2.9, 0]); tok.target_pos = [3.6, y, 0]
            toks.append(tok); self.add(tok)
        self.play_t(LaggedStart(
            *[t.animate.move_to(t.target_pos) for t in toks],
            lag_ratio=0.2), run_time=2.8, rate_func=ease_out_bounce)
        q = self.label("which checks fire first?", color=GOLD, size=29)
        self.slide_in(q, [4.0, -2.15, 0], run_time=0.9)
        self.pulse(toks, run_time=1.6, factor=1.16)
        self.sway([q], run_time=2.4, dy=0.07)
        self.stage = VGroup(win, q, *lines, *toks)
        self.head, self.sign = head, sign
        self.end_beat()

        # ---------- B13 takeaway ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        toks = []
        for txt, col, x in [("count", PASTEL_BLUE, -4.2),
                            ("convention", GOLD, 0.0),
                            ("log", PASTEL_GREEN, 4.2)]:
            tok = self.token(txt, col, r=0.82, size=18)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.55, 0]
            self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(
            *[t.animate.move_to(t.target_pos) for t in toks],
            lag_ratio=0.2), run_time=2.8, rate_func=ease_out_bounce)
        line1 = self.label("Never vote. Audit.", color=TEXT_LIGHT, size=40)
        line1.move_to([0, 2.45, 0])
        line2 = self.label("Disagreement is evidence.", color=CORAL, size=38)
        line2.move_to([0, -1.55, 0])
        for m in (line1, line2):
            m.set_opacity(0); self.add(m)
        self.play_t(line1.animate.set_opacity(1), run_time=1.4,
                    rate_func=smooth)
        rule = Line([-3.4, -2.15, 0], [-3.4, -2.15, 0], color=GOLD,
                    stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(
            Line([-3.4, -2.15, 0], [3.4, -2.15, 0], color=GOLD,
                 stroke_width=5)), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(line2.animate.set_opacity(1).shift(UP * 0.15),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(toks, run_time=1.6, factor=1.12)
        self.sway(toks, run_time=2.6, dy=0.06)
        self.sway([line1, line2], run_time=2.6, dy=0.06)
        self.takeaway_mobs = VGroup(line1, line2, rule, *toks)
        self.end_beat()

        # ---------- B14 credits ----------
        self.start_beat(beat["B14"])
        self.fade_out(self.takeaway_mobs, run_time=0.9)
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
        self.play_t(logo.animate.set_opacity(1), run_time=1.1,
                    rate_func=smooth)
        self.play_t(c1.animate.set_opacity(1), c2.animate.set_opacity(1),
                    c3.animate.set_opacity(1), run_time=1.2,
                    rate_func=smooth)
        self.wait_t(0.7)
        self.fade_out(logo, c1, c2, c3, run_time=0.9)
        self.end_beat()
