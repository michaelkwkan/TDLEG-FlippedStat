import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)

# Workflow format (pilot v5 standard): simulated generic editor + console,
# live typing, run sweep, verbatim deck code/output, animated verification.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"

R_CODE = [
    'd <- read.csv("data/w01_quiz_synthetic.csv")',
    "print(names(d))",
    "s <- d$quiz_score",
    'cat("rows read:", nrow(d), " blanks:", sum(is.na(s)),',
    '    " used:", sum(!is.na(s)), "\\n")',
    'cat("mean:", mean(s, na.rm = TRUE), "\\n")',
    'cat("median:", median(s, na.rm = TRUE), "\\n")',
    'cat("sd (n-1):", sd(s, na.rm = TRUE), "\\n")',
]
R_OUT = [
    '[1] "id"          "quiz_score"  "study_hours"',
    "rows read: 20  blanks: 2  used: 18",
    "mean: 60.16667",
    "median: 61",
    "sd (n-1): 10.46141",
]
PY_CODE = [
    "import pandas as pd",
    'd = pd.read_csv("data/w01_quiz_synthetic.csv")',
    "print(list(d.columns))",
    "s = d.quiz_score",
    'print("rows read:", len(d), "blanks:", int(s.isna().sum()),',
    '      "used:", int(s.count()))',
    'print("mean:", s.mean())',
    'print("median:", s.median())',
    'print("std (ddof=1):", s.std())',
]
PY_OUT = [
    "['id', 'quiz_score', 'study_hours']",
    "rows read: 20 blanks: 2 used: 18",
    "mean: 60.166666666666664",
    "median: 61.0",
    "std (ddof=1): 10.46141369369304",
]


class T1_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01": 1.16, "B02": 1.13, "B03": 1.61, "B04": 1.27,
                   "B05": 1.22, "B06": 1.62, "B07": 1.55, "B08": 1.58,
                   "B09": 1.75, "B10": 1.31, "B11": 1.60, "B12": 1.45,
                   "B13": 1.05}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=21):
        return Text(text, font=MONO, color=color).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.9):
        return MathTex(tex, color=color).scale(scale)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

    def fade_out(self, *mobs, run_time=0.8):
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def rise_in(self, mob, target, run_time=0.9, drop=1.6):
        mob.move_to([target[0], target[1] - drop, 0]); mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(1).move_to(target),
                    run_time=run_time, rate_func=ease_out_cubic)

    def hop(self, mobs, run_time=0.5, height=0.16):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def pill(self, text, color, size=22, width=None):
        t = self.label(text, color=color, size=size)
        w = max(width or 0, t.width + 0.55)
        box = RoundedRectangle(corner_radius=0.28, width=w, height=0.62,
                               fill_color=SURFACE, fill_opacity=0.95,
                               stroke_color=color, stroke_width=2.5)
        t.move_to(box.get_center())
        return VGroup(box, t)

    def header(self, text, color=CYAN):
        h = self.label(text, color=color, size=36)
        self.slide_in(h, [0, 3.45, 0], run_time=0.9)
        return h

    def seal_icon(self, radius=0.5):
        ring = Circle(radius=radius, fill_color=SLATE, fill_opacity=1,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * radius, 0, 0], [-0.15 * radius, -0.45 * radius, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * radius, -0.45 * radius, 0], [0.6 * radius, 0.5 * radius, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        return VGroup(ring, tick)

    def stamp(self, text, color, pos, angle=-0.14):
        t = self.label(text, color=color, size=36)
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=0.9,
                               fill_opacity=0, stroke_color=color, stroke_width=4)
        g = VGroup(box, t); g.move_to(pos); g.rotate(angle)
        g.scale(2.0); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(0.5).set_opacity(1), run_time=0.55, rate_func=ease_in_quad)
        return g

    # --- simulated generic editor + console ---
    def editor(self, tab):
        win = RoundedRectangle(corner_radius=0.3, width=9.7, height=5.9,
                               fill_color=SURFACE, fill_opacity=0.55,
                               stroke_color=CYAN, stroke_width=3)
        win.move_to([-1.55, -0.05, 0])
        bar = Line([-6.25, 2.42, 0], [3.15, 2.42, 0], color=CYAN, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to([-5.95 + 0.38 * i, 2.65, 0])
                        for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        title = self.mono(tab, color=TEXT_MUTED, size=21)
        title.move_to([-4.55 + title.width / 2, 2.65, 0])
        run_tri = Polygon([2.55, 2.82, 0], [2.55, 2.48, 0], [2.88, 2.65, 0],
                          fill_color=PASTEL_GREEN, fill_opacity=1, stroke_width=0)
        divider = Line([-6.25, -0.92, 0], [3.15, -0.92, 0], color=TEXT_MUTED, stroke_width=2)
        con = self.mono("console", color=TEXT_MUTED, size=19)
        con.move_to([-5.95 + con.width / 2, -1.12, 0])
        return VGroup(win, bar, dots, title, run_tri, divider, con)

    def type_code(self, lines, y0=2.02, step=0.38, size=20, run_time=0.72, color=TEXT_LIGHT):
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size)
            t.move_to([-6.0 + t.width / 2, y0 - step * i, 0])
            num = self.mono(str(i + 1), color=TEXT_MUTED, size=15)
            num.move_to([-6.2, y0 - step * i, 0])
            grp = VGroup(num, t)
            grp.set_opacity(0); self.add(grp)
            cursor = Rectangle(width=0.14, height=0.36, fill_color=GOLD,
                               fill_opacity=1, stroke_width=0)
            cursor.move_to([t.get_left()[0] + 0.08, t.get_center()[1], 0])
            self.add(cursor)
            self.play_t(grp.animate.set_opacity(1),
                        cursor.animate.move_to([t.get_right()[0] + 0.2,
                                                t.get_center()[1], 0]),
                        run_time=run_time, rate_func=ease_in_out_sine)
            self.remove(cursor)
            texts.append(grp)
        return texts

    def run_sweep(self, texts, run_time=0.34):
        bar = Rectangle(width=9.3, height=0.4, fill_color=GOLD, fill_opacity=0.16,
                        stroke_color=GOLD, stroke_width=1.5)
        bar.move_to([-1.55, texts[0].get_center()[1], 0]); self.add(bar)
        for t in texts[1:]:
            self.play_t(bar.animate.move_to([-1.55, t.get_center()[1], 0]),
                        run_time=run_time, rate_func=ease_in_out_sine)
        self.play_t(bar.animate.set_opacity(0), run_time=0.4, rate_func=smooth)
        self.remove(bar)

    def stream_console(self, lines, y0=-1.48, step=0.34, size=20, run_time=0.62,
                       color=PASTEL_GREEN):
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size)
            t.move_to([-6.0 + t.width / 2, y0 - step * i, 0])
            t.shift(LEFT * 0.7); t.set_opacity(0); self.add(t)
            self.play_t(t.animate.set_opacity(1).shift(RIGHT * 0.7),
                        run_time=run_time, rate_func=ease_out_cubic)
            texts.append(t)
        return texts

    def tile(self, text, x, y, color=CYAN, blank=False, w=0.92, h=0.98, size=28):
        box = RoundedRectangle(corner_radius=0.14, width=w, height=h,
                               fill_color=SLATE if blank else SURFACE2,
                               fill_opacity=0.45 if blank else 0.95,
                               stroke_color=CORAL if blank else color,
                               stroke_width=3 if blank else 2)
        box.move_to([x, y, 0])
        txt = self.label(text, color=CORAL if blank else TEXT_LIGHT,
                         size=18 if blank else size)
        txt.move_to([x, y, 0])
        return VGroup(box, txt)

    def construct(self):
        v = self.values; q = v["quiz"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Fresh Run, Honest Mean", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 1.7 · Running code in R or Python", color=TEXT_MUTED, size=29)
        topic.move_to([0, 0.72, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: stale console ----------
        self.start_beat(beat["B01"])
        head = self.header("Sixty... but whose data?")
        win = self.editor("scores · simulated")
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.1, drop=2.0)
        code = self.type_code(["scores = [50, 60, 70]", "print(mean(scores))"],
                              y0=1.75, step=0.55, size=24, run_time=1.5)
        self.run_sweep(code, run_time=0.7)
        out = self.stream_console(["60"], y0=-1.6, size=30, run_time=0.9)
        pill_old = self.pill("page says 60", GOLD, size=22, width=3.1)
        self.rise_in(pill_old, [5.0, 1.9, 0], run_time=0.85, drop=0.7)
        self.hop([pill_old], run_time=0.55)
        # edit data line only, rerun only that line
        self.fade_out(code[0], run_time=0.7)
        code_new = self.type_code(["scores = [50, 60, 70, 100]"],
                                  y0=1.75, step=0.55, size=24, run_time=1.7)
        hl = Rectangle(width=9.3, height=0.55, fill_color=GOLD, fill_opacity=0.16,
                       stroke_color=GOLD, stroke_width=1.5)
        hl.move_to([-1.55, 1.75, 0]); self.add(hl)
        self.play_t(hl.animate.set_opacity(0.35), run_time=0.9, rate_func=smooth)
        self.play_t(hl.animate.set_opacity(0), run_time=0.7, rate_func=smooth)
        self.remove(hl)
        pill_mem = self.pill("memory: n = 4", CORAL, size=22, width=3.1)
        self.rise_in(pill_mem, [5.0, 0.75, 0], run_time=0.85, drop=0.7)
        self.hop(out, run_time=0.6, height=0.14)
        qtok = VGroup(Circle(radius=0.4, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=40))
        qtok[1].move_to(qtok[0].get_center())
        self.rise_in(qtok, [5.0, -0.75, 0], run_time=0.9, drop=1.0)
        self.hop([qtok], run_time=0.6, height=0.16)
        self.play_t(win[0].animate.set_stroke(color=GOLD, width=4), run_time=0.9, rate_func=smooth)
        self.hook = VGroup(head, win, code[1], *code_new, *out, pill_old, pill_mem, qtok)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook, run_time=0.9)
        head = self.header("Pause. Commit first.", color=GOLD)
        choices = []
        specs = [("60", "still correct", CYAN), ("70", "already there", PASTEL_GREEN),
                 ("?", "nothing new", PASTEL_PURPLE)]
        for i, (big, name, col) in enumerate(specs):
            x = -4.2 + 4.2 * i
            card = RoundedRectangle(corner_radius=0.3, width=3.5, height=2.9,
                                    fill_color=SURFACE, fill_opacity=0.8,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.35, 0])
            num = self.label(big, color=col, size=64); num.move_to([x, 0.95, 0])
            lab = self.label(name, color=TEXT_LIGHT, size=30); lab.move_to([x, -0.72, 0])
            grp = VGroup(card, num, lab); choices.append(grp)
            self.rise_in(grp, [x, 0.35, 0], run_time=1.0, drop=2.4)
        qtok = VGroup(Circle(radius=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=38))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([-4.2, -2.15, 0]); self.add(qtok)
        for x in (0, 4.2, -4.2):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -2.15, 0.0]), angle=-0.45)
            self.play_t(MoveAlongPath(qtok, path), run_time=2.4, rate_func=ease_in_out_sine)
        self.hop(choices, run_time=0.5, height=0.1)
        self.predict = VGroup(head, *choices, qtok)
        self.end_beat()

        # ---------- B03 trap: page history vs kernel present ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict, run_time=0.9)
        head = self.header("The page is history")
        page = RoundedRectangle(corner_radius=0.28, width=3.6, height=2.7,
                                fill_color=SURFACE, fill_opacity=0.85,
                                stroke_color=GOLD, stroke_width=3)
        page.move_to([-4.35, 1.05, 0])
        page_lab = self.label("displayed output", color=GOLD, size=26); page_lab.move_to([-4.35, 1.95, 0])
        page_val = self.math("60", color=CORAL, scale=1.7); page_val.move_to([-4.35, 1.05, 0])
        page_sub = self.label("stale · n = 3", color=TEXT_MUTED, size=25); page_sub.move_to([-4.35, 0.15, 0])
        page_grp = VGroup(page, page_lab, page_val, page_sub)
        self.rise_in(page_grp, [-4.35, 1.05, 0], run_time=1.1, drop=1.8)
        mem_lab = self.label("memory now holds", color=CYAN, size=28)
        self.slide_in(mem_lab, [1.9, 2.35, 0], run_time=0.9)
        tiles = [self.tile(str(s), 0.15 + 1.18 * i, 1.25, color=CYAN, size=30)
                 for i, s in enumerate((50, 60, 70, 100))]
        for t in tiles:
            t.shift(DOWN * 2.2); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.2) for t in tiles],
                                lag_ratio=0.14), run_time=2.2, rate_func=ease_out_cubic)
        neq = self.math(r"\text{page}\;\neq\;\text{memory}", color=CORAL, scale=1.05)
        self.slide_in(neq, [-0.45, 0.32, 0], run_time=1.0)
        self.hop([page_grp], run_time=0.55, height=0.12)
        eq = self.math(r"\frac{280}{4}=70\ \text{if rerun}", color=PASTEL_GREEN, scale=1.25)
        self.rise_in(eq, [2.35, -0.75, 0], run_time=1.2, drop=1.2)
        warn = self.pill("no warning appears", CORAL, size=22, width=3.7)
        self.rise_in(warn, [-4.35, -1.35, 0], run_time=0.85, drop=0.7)
        self.hop([warn], run_time=0.55)
        cure = self.pill("restart · run every line in order", PASTEL_GREEN, size=23, width=6.4)
        self.rise_in(cure, [0.4, -2.35, 0], run_time=0.95, drop=0.8)
        sweep = Line([-2.7, -1.95, 0], [3.5, -1.95, 0], color=PASTEL_GREEN, stroke_width=4)
        self.play_t(Create(sweep), run_time=1.4, rate_func=ease_in_out_sine)
        self.hop(tiles, run_time=0.5, height=0.1)
        self.trap = VGroup(head, page_grp, mem_lab, *tiles, neq, eq, warn, cure, sweep)
        self.end_beat()

        # ---------- B04 R workflow ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.trap, run_time=0.9)
        head = self.header("R: counts before any result")
        win = self.editor("analysis.R · simulated")
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.0, drop=1.8)
        code = self.type_code(R_CODE, y0=2.02, step=0.38, size=19, run_time=0.78)
        self.run_sweep(code, run_time=0.3)
        out = self.stream_console(R_OUT, size=20, run_time=0.62)
        ring = RoundedRectangle(corner_radius=0.22, width=out[1].width + 0.4,
                                height=0.52, fill_opacity=0,
                                stroke_color=PASTEL_GREEN, stroke_width=3.5)
        ring.move_to(out[1].get_center())
        self.play_t(Create(ring), run_time=1.0, rate_func=smooth)
        pills = []
        for i, (txt, col) in enumerate((("names first", CYAN),
                                        ("counts first", PASTEL_GREEN),
                                        ("na.rm explicit", GOLD))):
            p = self.pill(txt, col, size=21, width=3.45)
            self.rise_in(p, [5.12, 1.95 - 1.12 * i, 0], run_time=0.8, drop=0.7)
            pills.append(p)
        tag = self.pill("synthetic quiz file", TEXT_MUTED, size=20, width=3.3)
        self.rise_in(tag, [5.02, -1.55, 0], run_time=0.8, drop=0.7)
        self.hop(pills, run_time=0.45, height=0.1)
        self.r_stage = VGroup(head, win, *code, *out, ring, *pills, tag)
        self.end_beat()

        # ---------- B05 Python workflow ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.r_stage, run_time=0.9)
        head = self.header("Python: same job, same order")
        win = self.editor("analysis.py · simulated")
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.0, drop=1.8)
        code = self.type_code(PY_CODE, y0=2.08, step=0.36, size=19, run_time=0.72)
        self.run_sweep(code, run_time=0.3)
        out = self.stream_console(PY_OUT, size=20, run_time=0.62)
        ring = RoundedRectangle(corner_radius=0.22, width=out[1].width + 0.4,
                                height=0.52, fill_opacity=0,
                                stroke_color=PASTEL_GREEN, stroke_width=3.5)
        ring.move_to(out[1].get_center())
        self.play_t(Create(ring), run_time=1.0, rate_func=smooth)
        pills = []
        for i, (txt, col) in enumerate((("same order", CYAN),
                                        ("default made visible", GOLD),
                                        ("one denominator", PASTEL_GREEN))):
            p = self.pill(txt, col, size=21, width=3.45)
            self.rise_in(p, [5.12, 1.95 - 1.12 * i, 0], run_time=0.8, drop=0.7)
            pills.append(p)
        seal = self.seal_icon(0.46)
        self.rise_in(seal, [5.02, -1.6, 0], run_time=0.85, drop=0.9)
        self.hop([seal], run_time=0.55, height=0.14)
        self.hop(pills, run_time=0.45, height=0.1)
        self.py_stage = VGroup(head, win, *code, *out, ring, *pills, seal)
        self.end_beat()

        # ---------- B06 verification moment ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.py_stage, run_time=0.9)
        head = self.header("Verify: count, then recompute")
        tiles = []
        scores_iter = iter(q["scores"])
        for i in range(20):
            x = -5.9 + 1.0 * (i % 10); y = 1.9 - 1.18 * (i // 10)
            blank = (i + 1) in q["blank_ids"]
            tiles.append(self.tile("blank" if blank else str(int(next(scores_iter))),
                                   x, y, blank=blank, w=0.88, h=0.95, size=28))
        for row in (tiles[:10], tiles[10:]):
            for t in row:
                t.shift(DOWN * 2.4); t.set_opacity(0); self.add(t)
            self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.4) for t in row],
                                    lag_ratio=0.09), run_time=2.0, rate_func=ease_out_cubic)
        blanks = [tiles[i] for i in range(20) if (i + 1) in q["blank_ids"]]
        self.play_t(blanks[0].animate.move_to([4.35, 1.9, 0]),
                    blanks[1].animate.move_to([5.55, 1.9, 0]),
                    run_time=1.5, rate_func=ease_in_out_sine)
        blab = self.label("2 blank", color=CORAL, size=28)
        self.slide_in(blab, [4.95, 1.05, 0], run_time=0.85)
        eq = self.math(r"20\ \text{rows}\;-\;2\ \text{blank}\;=\;n=18",
                       color=PASTEL_GREEN, scale=1.0)
        self.slide_in(eq, [-1.7, -0.55, 0], run_time=1.0)
        self.fade_out(*[t for t in tiles if t not in blanks], run_time=0.8)
        good = self.math(r"\frac{1083}{18}=60.17", color=PASTEL_GREEN, scale=1.3)
        self.rise_in(good, [-3.6, -1.85, 0], run_time=1.2, drop=1.1)
        bad = self.math(r"\frac{1083}{20}=54.15", color=CORAL, scale=1.3)
        self.rise_in(bad, [0.95, -1.85, 0], run_time=1.2, drop=1.1)
        cross = VGroup(Line(bad.get_corner(UL), bad.get_corner(DR), color=CORAL, stroke_width=6),
                       Line(bad.get_corner(UR), bad.get_corner(DL), color=CORAL, stroke_width=6))
        self.play_t(Create(cross), run_time=1.1, rate_func=smooth)
        rej = self.pill("reject that denominator", CORAL, size=20, width=3.7)
        self.rise_in(rej, [5.1, -1.85, 0], run_time=0.85, drop=0.7)
        self.hop([good], run_time=0.55, height=0.13)
        self.verify_stage = VGroup(head, *blanks, blab, eq, good, bad, cross, rej)
        self.end_beat()

        # ---------- B07 hand check ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.verify_stage, run_time=0.9)
        head = self.header("Check the machine by hand, once")
        def X(s):
            return -5.9 + (s - 44) * 11.8 / 30
        axis = Line([X(44), -1.35, 0], [X(74), -1.35, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(axis), run_time=1.0, rate_func=smooth)
        ticks = []
        for s in (45, 50, 55, 60, 65, 70):
            tk = self.label(str(s), color=TEXT_MUTED, size=23); tk.move_to([X(s), -1.85, 0])
            tk.set_opacity(0); self.add(tk); ticks.append(tk)
        self.play_t(*[t.animate.set_opacity(1) for t in ticks], run_time=0.8, rate_func=smooth)
        dots, labs = [], []
        for s in v["hand"]["scores"]:
            d = Dot(radius=0.21, color=CYAN); d.move_to([X(s), -0.55, 0]); dots.append(d)
            lb = self.label(str(s), color=TEXT_LIGHT, size=27); lb.move_to([X(s), 0.05, 0])
            labs.append(lb)
        for d, lb in zip(dots, labs):
            d.shift(UP * 3.0); d.set_opacity(0); self.add(d)
            lb.set_opacity(0); self.add(lb)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(DOWN * 3.0) for d in dots],
                                lag_ratio=0.14), run_time=2.6, rate_func=ease_out_bounce)
        self.play_t(*[lb.animate.set_opacity(1) for lb in labs], run_time=0.8, rate_func=smooth)
        mean_line = DashedLine([X(58.8), 1.55, 0], [X(58.8), -1.35, 0],
                               color=PASTEL_GREEN, stroke_width=4, dash_length=0.16)
        med_line = Line([X(60), 1.55, 0], [X(60), -1.35, 0], color=PASTEL_PURPLE, stroke_width=4)
        self.play_t(Create(mean_line), run_time=1.0, rate_func=smooth)
        self.play_t(Create(med_line), run_time=1.0, rate_func=smooth)
        mlab = self.label("mean 58.8", color=PASTEL_GREEN, size=28)
        self.slide_in(mlab, [X(53.5), 1.95, 0], run_time=0.85)
        dlab = self.label("median 60", color=PASTEL_PURPLE, size=28)
        self.slide_in(dlab, [X(64.5), 1.95, 0], run_time=0.85)
        pills = []
        for i, txt in enumerate(("58.8", "60", "s = 8.32")):
            p = self.pill(txt, PASTEL_GREEN, size=24, width=2.2)
            self.rise_in(p, [-3.4 + 3.4 * i, -2.65, 0], run_time=0.8, drop=0.6)
            pills.append(p)
        seal = self.seal_icon(0.44)
        self.rise_in(seal, [5.55, -2.6, 0], run_time=0.85, drop=0.9)
        self.hop(pills, run_time=0.45, height=0.1)
        self.hand_stage = VGroup(head, axis, *ticks, *dots, *labs, mean_line, med_line,
                                 mlab, dlab, *pills, seal)
        self.end_beat()

        # ---------- B08 blank defaults ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.hand_stage, run_time=0.9)
        head = self.header("Same blank, different default")
        tiles = [self.tile("60", -1.25, 2.05), self.tile("70", 0.0, 2.05),
                 self.tile("blank", 1.25, 2.05, blank=True)]
        for t in tiles:
            t.shift(DOWN * 1.8); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 1.8) for t in tiles],
                                lag_ratio=0.16), run_time=1.9, rate_func=ease_out_cubic)
        # R panel
        rpan = RoundedRectangle(corner_radius=0.28, width=5.4, height=3.3,
                                fill_color=SURFACE, fill_opacity=0.8,
                                stroke_color=CYAN, stroke_width=3)
        rpan.move_to([-3.55, -0.55, 0])
        rlab = self.label("R", color=CYAN, size=36); rlab.move_to([-3.55, 0.75, 0])
        rna = self.mono("mean(s)  ->  NA", color=CORAL, size=25); rna.move_to([-3.55, 0.05, 0])
        rfix = self.mono("na.rm = TRUE", color=GOLD, size=24); rfix.move_to([-3.55, -0.75, 0])
        rval = self.math(r"65.0\ \text{on}\ n=2", color=PASTEL_GREEN, scale=1.15)
        rval.move_to([-3.55, -1.6, 0])
        rgrp = VGroup(rpan, rlab)
        self.rise_in(rgrp, [-3.55, -0.55, 0], run_time=1.0, drop=1.6)
        for m in (rna, rfix, rval):
            m.set_opacity(0); self.add(m)
            self.play_t(m.animate.set_opacity(1), run_time=0.95, rate_func=smooth)
            self.hop([m], run_time=0.45, height=0.09)
        # pandas panel
        ppan = RoundedRectangle(corner_radius=0.28, width=5.4, height=3.3,
                                fill_color=SURFACE, fill_opacity=0.8,
                                stroke_color=PASTEL_PURPLE, stroke_width=3)
        ppan.move_to([3.55, -0.55, 0])
        plab = self.label("pandas", color=PASTEL_PURPLE, size=36); plab.move_to([3.55, 0.75, 0])
        pskip = self.mono("s.mean()  # skips blank", color=TEXT_LIGHT, size=23)
        pskip.move_to([3.55, 0.05, 0])
        pval = self.math(r"65.0\ \text{on}\ n=2", color=PASTEL_GREEN, scale=1.15)
        pval.move_to([3.55, -1.15, 0])
        pgrp = VGroup(ppan, plab)
        self.rise_in(pgrp, [3.55, -0.55, 0], run_time=1.0, drop=1.6)
        for m in (pskip, pval):
            m.set_opacity(0); self.add(m)
            self.play_t(m.animate.set_opacity(1), run_time=0.95, rate_func=smooth)
            self.hop([m], run_time=0.45, height=0.09)
        danger = self.pill("danger: invisible decision", GOLD, size=23, width=5.2)
        self.rise_in(danger, [0, -2.7, 0], run_time=0.9, drop=0.7)
        self.hop(tiles, run_time=0.5, height=0.1)
        self.blank_stage = VGroup(head, *tiles, rgrp, rna, rfix, rval,
                                  pgrp, pskip, pval, danger)
        self.end_beat()

        # ---------- B09 seed trap ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.blank_stage, run_time=0.9)
        head = self.header("Reproducible is not right")
        rows = []
        for r, (name, draws, col) in enumerate((("R · seed 42", v["seed"]["r42"], CYAN),
                                                ("Python · seed 42", v["seed"]["python42"],
                                                 PASTEL_PURPLE))):
            y = 1.75 - 1.55 * r
            lab = self.label(name, color=col, size=28)
            self.slide_in(lab, [-5.25, y + 0.62, 0], run_time=0.85)
            axis = Line([-5.9, y - 0.45, 0], [2.6, y - 0.45, 0], color=SURFACE2, stroke_width=3)
            self.play_t(Create(axis), run_time=0.8, rate_func=smooth)
            dots = []
            for i, dval in enumerate(draws):
                d = Dot(radius=0.19, color=col)
                d.move_to([-4.45 + 1.6 * i, y - 0.45 + dval * 0.95, 0]); dots.append(d)
            for d in dots:
                d.shift(UP * 1.6); d.set_opacity(0); self.add(d)
            self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(DOWN * 1.6) for d in dots],
                                    lag_ratio=0.13), run_time=1.9, rate_func=ease_out_bounce)
            rows += [lab, axis, *dots]
        neq = self.math(r"\text{same seed}\;\neq\;\text{same stream}", color=GOLD, scale=1.0)
        self.slide_in(neq, [-1.65, -1.85, 0], run_time=1.0)
        wrong = self.math("54.15", color=CORAL, scale=1.5)
        self.rise_in(wrong, [4.7, 1.35, 0], run_time=1.1, drop=1.2)
        wlab = self.label("every single time", color=CORAL, size=26)
        self.slide_in(wlab, [4.7, 0.45, 0], run_time=0.85)
        st = self.stamp("WRONG n", CORAL, [4.55, -0.85, 0])
        pill = self.pill("procedure ≠ denominator", GOLD, size=22, width=4.3)
        self.rise_in(pill, [4.35, -2.35, 0], run_time=0.85, drop=0.7)
        self.hop([wrong], run_time=0.55, height=0.12)
        self.seed_stage = VGroup(head, *rows, neq, wrong, wlab, st, pill)
        self.end_beat()

        # ---------- B10 formalise: procedural trust replay ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.seed_stage, run_time=0.9)
        head = self.header("Make trust procedural")
        win = self.editor("analysis.R · simulated")
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.0, drop=1.8)
        code = self.type_code([R_CODE[0], R_CODE[1], R_CODE[3], R_CODE[4], R_CODE[5]],
                              y0=1.95, step=0.46, size=19, run_time=0.8)
        self.run_sweep(code, run_time=0.42)
        out = self.stream_console([R_OUT[0], R_OUT[1], R_OUT[2]], size=20, run_time=0.7)
        pills = []
        for i, (txt, col) in enumerate((("1 · restart clean", CYAN),
                                        ("2 · counts first", PASTEL_GREEN),
                                        ("3 · blank rule stated", GOLD),
                                        ("4 · recompute", PASTEL_PURPLE))):
            p = self.pill(txt, col, size=20, width=3.5)
            self.rise_in(p, [5.12, 2.15 - 1.02 * i, 0], run_time=0.75, drop=0.6)
            self.hop([p], run_time=0.45, height=0.1)
            pills.append(p)
        quot = self.math(r"60.17\ \text{on}\ n=18", color=PASTEL_GREEN, scale=1.05)
        self.rise_in(quot, [5.0, -2.4, 0], run_time=1.0, drop=0.9)
        seal = self.seal_icon(0.4)
        self.rise_in(seal, [5.0, -1.6, 0], run_time=0.8, drop=0.8)
        self.hop([quot], run_time=0.55, height=0.12)
        self.formal_stage = VGroup(head, win, *code, *out, *pills, quot, seal)
        self.end_beat()

        # ---------- B11 sensor variant, unanswered ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.formal_stage, run_time=0.9)
        head = self.header("Your turn — unanswered", color=GOLD)
        tiles = []
        for i in range(10):
            x = -5.9 + 1.06 * (i % 5); y = 1.7 - 1.3 * (i // 5)
            offline = i in (3, 7)
            tiles.append(self.tile("offline" if offline else f"h{i + 1}", x, y,
                                   blank=offline, w=0.94, h=1.0, size=26))
        for t in tiles:
            t.shift(DOWN * 2.2); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.2) for t in tiles],
                                lag_ratio=0.09), run_time=2.6, rate_func=ease_out_cubic)
        offs = [tiles[3], tiles[7]]
        self.hop(offs, run_time=0.6, height=0.16)
        tag = self.pill("synthetic sensor · 10 hours", GOLD, size=21, width=4.4)
        self.rise_in(tag, [-3.8, -1.55, 0], run_time=0.85, drop=0.7)
        qs = []
        for i, name in enumerate(("print what first?", "when were the gaps?",
                                  "fresh run?")):
            p = self.pill(name, GOLD, size=22, width=3.7)
            self.rise_in(p, [4.85, 1.85 - 1.08 * i, 0], run_time=0.8, drop=0.7)
            qs.append(p)
        self.hop(qs, run_time=0.5, height=0.12)
        decide = self.label("Decide before consulting the deck.", color=TEXT_LIGHT, size=31)
        self.slide_in(decide, [-1.6, -2.6, 0], run_time=1.0)
        self.sensor_stage = VGroup(head, *tiles, tag, *qs, decide)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.sensor_stage, run_time=0.9)
        seal = self.seal_icon(0.62)
        self.rise_in(seal, [0, 2.15, 0], run_time=1.1, drop=1.6)
        take = self.label("Counts first. Result second.", color=TEXT_LIGHT, size=50)
        self.slide_in(take, [0, 0.85, 0], run_time=1.2)
        sub = self.label("Fresh run, visible denominator: that earns trust.",
                         color=TEXT_MUTED, size=33)
        self.slide_in(sub, [0, -0.05, 0], run_time=1.1)
        rule = Line([-3.1, 0.42, 0], [3.1, 0.42, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        grp = VGroup(seal, take, sub, rule)
        self.play_t(grp.animate.shift(UP * 0.13), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(grp.animate.shift(DOWN * 0.13), run_time=1.6, rate_func=ease_in_out_sine)
        self.hop([seal], run_time=0.55, height=0.14)
        self.takeaway = grp
        self.end_beat()

        # ---------- B13 credits ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40); credit1.move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32); credit2.move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong",
                             color=TEXT_MUTED, size=32); credit3.move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
