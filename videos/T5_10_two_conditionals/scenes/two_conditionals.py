import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, SURFACE2, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Pilot v5 rebuild: rows fixed, columns move. Workflow/audit format:
# simulated generic AI panel + morphing contingency table + verification moment.
# Deck AI summary is illustrative/invented synthetic (F2), never an authentic case.
SERIF = "Latin Modern Roman"
MONO = "DejaVu Sans Mono"

class T5_10_two_conditionals(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B00': 0.962, 'B01': 1.186, 'B02': 1.08, 'B03': 1.142, 'B04': 1.031, 'B05': 1.243, 'B06': 1.078, 'B07': 0.794, 'B08': 1.014, 'B09': 1.225, 'B10': 1.45, 'B11': 1.074, 'B12': 1.004, 'B13': 1.026}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.9):
        return MathTex(tex, color=color).scale(scale)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

    def rise_in(self, mob, target, run_time=0.9):
        mob.move_to([target[0], target[1] - 0.55, 0]); mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(1).move_to(target),
                    run_time=run_time, rate_func=ease_out_cubic)

    def fade_out(self, *mobs, run_time=0.8):
        if mobs:
            leaves = []
            def collect(m):
                if isinstance(m, VGroup):
                    for sub in m.submobjects:
                        collect(sub)
                else:
                    leaves.append(m)
            for m in mobs:
                collect(m)
            self.play_t(*[FadeOut(m) for m in leaves], run_time=run_time, rate_func=smooth)
            self.remove(*leaves)
            self.remove(*mobs)

    def hop(self, mobs, run_time=0.5, height=0.18):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def chip(self, text, color, width=3.5):
        box = RoundedRectangle(corner_radius=0.28, width=width, height=0.72,
                               fill_color=SURFACE, fill_opacity=1,
                               stroke_color=color, stroke_width=3)
        tx = self.label(text, color=color, size=27)
        if tx.width > width - 0.3:
            tx.scale((width - 0.3) / tx.width)
        return VGroup(box, tx)

    def strike(self, mob, run_time=0.8):
        c = mob.get_center()
        line = Line([c[0] - mob.width / 2 + 0.12, c[1] - 0.16, 0],
                    [c[0] + mob.width / 2 - 0.12, c[1] + 0.16, 0],
                    color=CORAL, stroke_width=6)
        self.play_t(Create(line), run_time=run_time, rate_func=smooth)
        return line

    def header(self, text, color=CYAN):
        h = self.label(text, color=color, size=38)
        self.slide_in(h, [0, 3.35, 0], run_time=0.9)
        return h

    # contingency table; returns dict of parts for morphing
    def make_table(self, pop, prev_label):
        cols = [-4.7, -1.9, 0.6, 3.0]
        rows = [2.05, 1.05, -0.05, -1.15]
        parts = {}
        head = self.label(prev_label, color=CYAN, size=36)
        head.move_to([0, 3.3, 0]); parts["head"] = head
        labels = {(0, 1): "tests +", (0, 2): "tests −", (0, 3): "row total",
                  (1, 0): "condition present", (2, 0): "condition absent", (3, 0): "column total"}
        parts["labels"] = VGroup()
        for (r, c), txt in labels.items():
            t = self.label(txt, color=TEXT_MUTED, size=27)
            t.move_to([cols[c], rows[r], 0]); parts["labels"].add(t)
        vals = {(1, 1): pop["tp"], (1, 2): pop["fn"], (1, 3): pop["d"],
                (2, 1): pop["fp"], (2, 2): pop["tn"], (2, 3): pop["nd"],
                (3, 1): pop["pos"], (3, 2): pop["neg"], (3, 3): pop["N"]}
        cell_col = {(1, 1): PASTEL_GREEN, (2, 1): CORAL, (1, 2): PASTEL_PEACH, (2, 2): PASTEL_BLUE}
        parts["cells"] = {}
        for (r, c), val in vals.items():
            bg = RoundedRectangle(corner_radius=0.16, width=2.25, height=0.92,
                                  fill_color=SURFACE, fill_opacity=0.85,
                                  stroke_color=cell_col.get((r, c), SURFACE2), stroke_width=3)
            bg.move_to([cols[c], rows[r], 0])
            tx = self.math(f"{val:,}", color=cell_col.get((r, c), TEXT_LIGHT), scale=0.95)
            tx.move_to([cols[c], rows[r], 0])
            parts["cells"][(r, c)] = VGroup(bg, tx)
        parts["cols"], parts["rows"] = cols, rows
        return parts

    def construct(self):
        v = self.values; A, B = v["A"], v["B"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Rows Fixed, Columns Move", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.10 · Audit lab: two conditionals", color=TEXT_MUTED, size=29); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: simulated generic AI panel ----------
        self.start_beat(beat["B01"])
        panel = RoundedRectangle(corner_radius=0.3, width=10.6, height=3.5,
                                 fill_color=SURFACE, fill_opacity=1,
                                 stroke_color=PASTEL_PURPLE, stroke_width=3)
        panel.move_to([0, 1.05, 0]); panel.shift(DOWN * 2.4)
        self.play_t(panel.animate.shift(UP * 2.4), run_time=1.4, rate_func=ease_out_cubic)
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to([-4.85 + 0.42 * i, 2.42, 0])
                        for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        ptitle = self.label("AI summary — illustrative, invented, synthetic", color=GOLD, size=25)
        ptitle.move_to([0.65, 2.42, 0])
        self.rise_in(dots, dots.get_center(), run_time=0.7)
        self.rise_in(ptitle, [0.65, 2.42, 0], run_time=0.8)
        lines = ["“Detects 95%, 90% specific,",
                 "so about 95% accurate.",
                 "Positive? 95% certain. Screen everyone.”"]
        line_mobs = []
        for i, txt in enumerate(lines):
            m = self.label(txt, color=TEXT_LIGHT, size=37)
            target = [0, 1.45 - 0.78 * i, 0]
            m.move_to([-5.6 + m.width / 2, target[1], 0]); m.set_opacity(0); self.add(m)
            self.play_t(m.animate.set_opacity(1).move_to(target), run_time=1.7, rate_func=ease_out_cubic)
            line_mobs.append(m)
        chips = [self.chip("accuracy 95%?", GOLD), self.chip("certain 95%?", CORAL),
                 self.chip("screen everyone?", PASTEL_PURPLE)]
        for i, ch in enumerate(chips):
            target = [-3.85 + 3.85 * i, -1.85, 0]
            ch.move_to([target[0], target[1] - 1.1, 0]); ch.set_opacity(0); self.add(ch)
            self.play_t(ch.animate.set_opacity(1).move_to(target), run_time=1.1, rate_func=ease_out_bounce)
        self.hop(chips, run_time=0.55)
        audit = self.label("Three leaps. Audit each one.", color=CYAN, size=34)
        self.slide_in(audit, [0, -2.75, 0], run_time=1.2)
        self.play_t(panel.animate.shift(UP * 0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(panel.animate.shift(DOWN * 0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.chips = chips
        self.hook_stage = VGroup(panel, dots, ptitle, *line_mobs, audit)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook_stage, *self.chips, run_time=0.9)
        head = self.header("Prevalence 1% · you test positive")
        dial_bg = RoundedRectangle(corner_radius=0.25, width=8.6, height=0.55,
                                   fill_color=SURFACE, fill_opacity=1, stroke_color=SURFACE2, stroke_width=2)
        dial_bg.move_to([0, 2.15, 0]); dial_bg.set_opacity(0); self.add(dial_bg)
        self.play_t(dial_bg.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        fill = Rectangle(width=0.086, height=0.4, fill_color=CORAL, fill_opacity=1, stroke_width=0)
        fill.move_to([-4.26, 2.15, 0])
        self.play_t(GrowFromEdge(fill, LEFT), run_time=1.2, rate_func=ease_out_cubic)
        prev_lab = self.math(r"\pi = 1\%", color=CORAL, scale=0.95)
        self.slide_in(prev_lab, [5.35, 2.15, 0], run_time=0.9)
        q = self.label("Chance you truly have it?", color=TEXT_LIGHT, size=42)
        self.slide_in(q, [0, 0.85, 0], run_time=1.2)
        opts = [self.chip("near 95%", PASTEL_GREEN, 3.1), self.chip("near 50%", GOLD, 3.1),
                self.chip("far below 50%", CORAL, 3.4)]
        for i, ch in enumerate(opts):
            target = [-3.7 + 3.7 * i, -0.45, 0]
            ch.move_to([target[0], target[1] - 1.0, 0]); ch.set_opacity(0); self.add(ch)
            self.play_t(ch.animate.set_opacity(1).move_to(target), run_time=1.0, rate_func=ease_out_bounce)
        pause = self.label("Pause. Commit first.", color=GOLD, size=34)
        self.slide_in(pause, [0, -1.7, 0], run_time=1.1)
        q_tok_c = Circle(radius=0.36, fill_color=GOLD, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
        q_tok_t = Text("?", font=SERIF, color=INK_DARK).scale(0.72)
        q_tok = VGroup(q_tok_c, q_tok_t); q_tok.move_to([-3.7, -2.65, 0]); self.add(q_tok)
        path = ArcBetweenPoints(q_tok.get_center(), np.array([0, -2.65, 0], dtype=float), angle=-0.5)
        self.play_t(MoveAlongPath(q_tok, path), run_time=2.2, rate_func=ease_in_out_sine)
        path = ArcBetweenPoints(q_tok.get_center(), np.array([3.7, -2.65, 0], dtype=float), angle=-0.5)
        self.play_t(MoveAlongPath(q_tok, path), run_time=2.2, rate_func=ease_in_out_sine)
        self.predict_stage = VGroup(head, dial_bg, fill, prev_lab, q, *opts, pause, q_tok)
        self.end_beat()

        # ---------- B03 rows vs column ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_stage, run_time=0.9)
        head = self.header("Two directions, two denominators")
        cols_x, rows_y = [-1.85, 1.85], [1.15, -0.55]
        cells = {}
        for r in range(2):
            for c in range(2):
                bg = RoundedRectangle(corner_radius=0.18, width=3.35, height=1.45,
                                      fill_color=SURFACE, fill_opacity=0.9,
                                      stroke_color=SURFACE2, stroke_width=3)
                bg.move_to([cols_x[c], rows_y[r], 0]); cells[(r, c)] = bg
        row_labs = [self.label("truly ill", color=PASTEL_GREEN, size=30),
                    self.label("truly healthy", color=PASTEL_BLUE, size=30)]
        col_labs = [self.label("tests +", color=CORAL, size=30), self.label("tests −", color=TEXT_MUTED, size=30)]
        for i, m in enumerate(row_labs):
            m.move_to([-4.85, rows_y[i], 0])
        for i, m in enumerate(col_labs):
            m.move_to([cols_x[i], 2.25, 0])
        grid = VGroup(*cells.values(), *row_labs, *col_labs)
        grid.shift(DOWN * 1.6); grid.set_opacity(0); self.add(grid)
        self.play_t(grid.animate.set_opacity(1).shift(UP * 1.6), run_time=1.6, rate_func=ease_out_cubic)
        # row sweep 1: sensitivity
        sweep = RoundedRectangle(corner_radius=0.2, width=7.15, height=1.6, fill_color=PASTEL_GREEN,
                                 fill_opacity=0.16, stroke_color=PASTEL_GREEN, stroke_width=4)
        sweep.move_to([-6.4, rows_y[0], 0]); self.add(sweep)
        self.play_t(sweep.animate.move_to([0, rows_y[0], 0]), run_time=2.0, rate_func=ease_in_out_sine)
        eq1 = self.math(r"\text{sensitivity}=P(+\mid D)=0.95", color=PASTEL_GREEN, scale=1.0)
        self.slide_in(eq1, [0, -2.05, 0], run_time=1.4)
        self.play_t(sweep.animate.move_to([0, rows_y[1], 0]).set_color(PASTEL_BLUE),
                    run_time=2.0, rate_func=ease_in_out_sine)
        eq2 = self.math(r"\text{specificity}=P(-\mid D^c)=0.90", color=PASTEL_BLUE, scale=1.0)
        eq2.move_to([0, -2.05, 0])
        self.play_t(ReplacementTransform(eq1, eq2), run_time=1.6, rate_func=smooth)
        row_tag = self.label("rows: given the truth", color=CYAN, size=30)
        self.slide_in(row_tag, [0, -2.85, 0], run_time=1.1)
        # column drop: PPV
        colbox = RoundedRectangle(corner_radius=0.2, width=3.55, height=3.35, fill_color=CORAL,
                                  fill_opacity=0.14, stroke_color=CORAL, stroke_width=5)
        colbox.move_to([cols_x[0], 3.6, 0]); self.add(colbox)
        self.play_t(sweep.animate.set_opacity(0), colbox.animate.move_to([cols_x[0], 0.3, 0]),
                    run_time=2.2, rate_func=ease_in_out_sine)
        self.remove(sweep)
        eq3 = self.math(r"\mathrm{PPV}=P(D\mid +)=\,?", color=CORAL, scale=1.05)
        eq3.move_to([0, -2.05, 0])
        self.play_t(ReplacementTransform(eq2, eq3), run_time=1.6, rate_func=smooth)
        col_tag = self.label("column: given the result", color=CORAL, size=30)
        col_tag.move_to([0, -2.85, 0])
        self.play_t(ReplacementTransform(row_tag, col_tag), run_time=1.2, rate_func=smooth)
        self.play_t(colbox.animate.scale(1.04), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(colbox.animate.scale(1 / 1.04), run_time=1.4, rate_func=ease_in_out_sine)
        self.cond_stage = VGroup(head, grid, colbox, eq3, col_tag)
        self.end_beat()

        # ---------- B04 population A table builds ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.cond_stage, run_time=0.9)
        tab = self.make_table(A, "Population A · prevalence 1% · per 10,000")
        self.rise_in(tab["head"], [0, 3.3, 0], run_time=1.0)
        self.rise_in(tab["labels"], tab["labels"].get_center(), run_time=1.2)
        order = [(1, 3), (1, 1), (1, 2), (2, 3), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3)]
        for key in order:
            cell = tab["cells"][key]
            target = cell.get_center().copy()
            cell.scale(0.15).move_to([target[0], target[1] - 0.5, 0]); cell.set_opacity(0); self.add(cell)
            self.play_t(cell.animate.set_opacity(1).scale(1 / 0.15).move_to(target),
                        run_time=1.55, rate_func=ease_out_cubic)
        lock1 = self.chip("row rate 0.95", PASTEL_GREEN, 2.6); lock1.move_to([5.5, 1.05, 0])
        lock2 = self.chip("row rate 0.90", PASTEL_BLUE, 2.6); lock2.move_to([5.5, -0.05, 0])
        lock1.scale(0.9); lock2.scale(0.9)
        self.rise_in(lock1, lock1.get_center(), run_time=1.0)
        self.rise_in(lock2, lock2.get_center(), run_time=1.0)
        note = self.label("990 false alarms, from 9,900 healthy", color=CORAL, size=32)
        self.slide_in(note, [0, -2.35, 0], run_time=1.4)
        self.hop([tab["cells"][(2, 1)]], run_time=0.6)
        self.tab, self.locks, self.note_a = tab, [lock1, lock2], note
        self.end_beat()

        # ---------- B05 read the positive column ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.note_a, run_time=0.7)
        cols, rows = self.tab["cols"], self.tab["rows"]
        colbox = RoundedRectangle(corner_radius=0.22, width=2.65, height=3.5, fill_color=CORAL,
                                  fill_opacity=0.10, stroke_color=CORAL, stroke_width=6)
        colbox.move_to([cols[1], 3.4, 0]); self.add(colbox)
        dims = [self.tab["cells"][k].animate.set_opacity(0.35)
                for k in [(1, 2), (2, 2), (3, 2), (1, 3), (2, 3), (3, 3)]]
        self.play_t(colbox.animate.move_to([cols[1], -0.05, 0]), *dims,
                    run_time=2.4, rate_func=ease_in_out_sine)
        eq = self.math(r"\mathrm{PPV}=\frac{95}{95+990}=\frac{95}{1{,}085}\approx 8.8\%",
                       color=CORAL, scale=0.82)
        self.slide_in(eq, [-2.45, -2.32, 0], run_time=1.6)
        acc = self.math(r"\text{accuracy}=90.05\%", color=GOLD, scale=0.9)
        self.slide_in(acc, [3.7, -2.32, 0], run_time=1.4)
        chips = [self.chip("accuracy 95%?", GOLD, 3.2), self.chip("certain 95%?", CORAL, 3.2)]
        for i, ch in enumerate(chips):
            ch.move_to([-2.1 + 4.2 * i, -3.3, 0]); ch.set_opacity(0); self.add(ch)
            self.play_t(ch.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        strikes = [self.strike(chips[0], 0.9), self.strike(chips[1], 0.9)]
        self.play_t(colbox.animate.scale(1.03), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(colbox.animate.scale(1 / 1.03), run_time=1.5, rate_func=ease_in_out_sine)
        self.hop([self.tab["cells"][(1, 1)], self.tab["cells"][(2, 1)]], run_time=0.7)
        self.play_t(eq.animate.scale(1.07), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.scale(1 / 1.07), run_time=1.5, rate_func=ease_in_out_sine)
        self.colbox_a, self.eq_a, self.acc_a = colbox, eq, acc
        self.chips_a = VGroup(*chips, *strikes)
        self.end_beat()

        # ---------- B06 morph to population B ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.chips_a, self.eq_a, self.acc_a, self.colbox_a, run_time=0.9)
        undims = [self.tab["cells"][k].animate.set_opacity(1) for k in self.tab["cells"]]
        self.play_t(*undims, run_time=1.0, rate_func=smooth)
        tab_b = self.make_table(B, "Population B · prevalence 20% · per 10,000")
        self.play_t(ReplacementTransform(self.tab["head"], tab_b["head"]), run_time=1.6, rate_func=smooth)
        morphs = [ReplacementTransform(self.tab["cells"][k], tab_b["cells"][k]) for k in self.tab["cells"]]
        self.play_t(LaggedStart(*morphs, lag_ratio=0.16), run_time=6.5, rate_func=ease_in_out_sine)
        tab_b["labels"] = self.tab["labels"]  # original labels still on stage; tab_b's never added
        self.tab = tab_b
        # prevalence bar grows 1% -> 20%
        bar_bg = RoundedRectangle(corner_radius=0.2, width=8.6, height=0.45, fill_color=SURFACE,
                                  fill_opacity=1, stroke_color=SURFACE2, stroke_width=2)
        bar_bg.move_to([0, -2.0, 0]); bar_bg.set_opacity(0); self.add(bar_bg)
        self.play_t(bar_bg.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        fill = Rectangle(width=0.086, height=0.32, fill_color=CORAL, fill_opacity=1, stroke_width=0)
        fill.move_to([-4.26, -2.0, 0]); self.add(fill)
        fill20 = Rectangle(width=1.72, height=0.32, fill_color=PASTEL_GREEN, fill_opacity=1, stroke_width=0)
        fill20.move_to([-3.44, -2.0, 0])
        self.play_t(ReplacementTransform(fill, fill20), run_time=2.6, rate_func=ease_in_out_sine)
        prev_lab = self.math(r"\pi:\ 1\%\ \to\ 20\%", color=PASTEL_GREEN, scale=0.85)
        self.slide_in(prev_lab, [5.35, -2.0, 0], run_time=1.0)
        eq = self.math(r"\mathrm{PPV}=\frac{1{,}900}{2{,}700}\approx 70.4\%", color=PASTEL_GREEN, scale=1.05)
        self.slide_in(eq, [0, -2.85, 0], run_time=1.6)
        self.hop(self.locks, run_time=0.6)
        lock_tag = self.label("row rates locked", color=CYAN, size=28)
        self.slide_in(lock_tag, [5.5, -0.8, 0], run_time=1.1)
        self.play_t(eq.animate.scale(1.07), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.scale(1 / 1.07), run_time=1.4, rate_func=ease_in_out_sine)
        self.eq_b, self.prev_stage = eq, VGroup(bar_bg, fill20, prev_lab, lock_tag)
        self.end_beat()

        # ---------- B07 stacked bars: what a positive is made of ----------
        self.start_beat(beat["B07"])
        table_all = VGroup(self.tab["head"], self.tab["labels"], *self.tab["cells"].values(),
                           *self.locks, self.prev_stage, self.eq_b)
        self.fade_out(table_all, run_time=0.9)
        head = self.header("What a positive is made of")
        base_y, scale = -2.05, 3.55 / 2700
        bars = {}
        for pop, x, name in ((A, -2.9, "A · prevalence 1%"), (B, 2.9, "B · prevalence 20%")):
            tp_h, fp_h = pop["tp"] * scale, pop["fp"] * scale
            tp = Rectangle(width=2.3, height=max(tp_h, 0.09), fill_color=PASTEL_GREEN,
                           fill_opacity=0.95, stroke_color=PASTEL_GREEN, stroke_width=2)
            tp.move_to([x, base_y + max(tp_h, 0.09) / 2, 0])
            fp = Rectangle(width=2.3, height=fp_h, fill_color=CORAL, fill_opacity=0.55,
                           stroke_color=CORAL, stroke_width=2)
            fp.move_to([x, base_y + max(tp_h, 0.09) + fp_h / 2, 0])
            crosses = VGroup()
            n_cross = max(2, int(fp_h / 0.42))
            for i in range(n_cross):
                cy = base_y + max(tp_h, 0.09) + (i + 0.5) * fp_h / n_cross
                for dx in (-0.55, 0.55):
                    crosses.add(VGroup(
                        Line([x + dx - 0.14, cy - 0.14, 0], [x + dx + 0.14, cy + 0.14, 0], color=CORAL, stroke_width=4),
                        Line([x + dx - 0.14, cy + 0.14, 0], [x + dx + 0.14, cy - 0.14, 0], color=CORAL, stroke_width=4)))
            lab = self.label(name, color=TEXT_LIGHT, size=30); lab.move_to([x, base_y - 0.5, 0])
            bars[name] = (tp, fp, crosses, lab, x, base_y + max(tp_h, 0.09) + fp_h)
        base = Line([-5.2, base_y, 0], [5.2, base_y, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(base), run_time=1.0, rate_func=smooth)
        for name in bars:
            tp, fp, crosses, lab, x, top = bars[name]
            self.play_t(GrowFromEdge(tp, DOWN), run_time=1.9, rate_func=ease_out_cubic)
            self.play_t(GrowFromEdge(fp, DOWN), run_time=2.2, rate_func=ease_out_cubic)
            crosses.set_opacity(0); self.add(crosses)
            self.play_t(crosses.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
            self.rise_in(lab, lab.get_center(), run_time=0.9)
        ppv_a = self.math(r"95/1{,}085=8.8\%", color=CORAL, scale=1.0)
        self.slide_in(ppv_a, [-2.9, 0.15, 0], run_time=1.2)
        ppv_b = self.math(r"1{,}900/2{,}700=70.4\%", color=PASTEL_GREEN, scale=1.0)
        self.slide_in(ppv_b, [2.9, 2.05, 0], run_time=1.2)
        leg1 = self.label("green: truly ill", color=PASTEL_GREEN, size=28)
        leg2 = self.label("crosses: false alarms", color=CORAL, size=28)
        self.slide_in(leg1, [-2.9, 2.75, 0], run_time=1.0)
        self.slide_in(leg2, [2.9, 2.75, 0], run_time=1.0)
        mix = self.label("Same test. Different mixture.", color=GOLD, size=34)
        self.slide_in(mix, [0, -3.15, 0], run_time=1.3)
        self.play_t(mix.animate.shift(UP * 0.12), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(mix.animate.shift(DOWN * 0.12), run_time=1.5, rate_func=ease_in_out_sine)
        self.bars_stage = VGroup(head, base, ppv_a, ppv_b, leg1, leg2, mix,
                                 *[m for tp, fp, cr, lab, x, top in bars.values() for m in (tp, fp, cr, lab)])
        self.end_beat()

        # ---------- B08 formalise: LR+ odds ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.bars_stage, run_time=0.9)
        head = self.header("The compact version: odds")
        neq = self.math(r"P(+\mid D)=0.95\ \neq\ P(D\mid +)", color=TEXT_LIGHT, scale=1.05)
        self.slide_in(neq, [0, 2.35, 0], run_time=1.5)
        lr = self.math(r"\mathrm{LR}_+=\frac{P(+\mid D)}{P(+\mid D^c)}=\frac{0.95}{0.10}=9.5",
                       color=GOLD, scale=1.1)
        self.rise_in(lr, [0, 1.25, 0], run_time=1.8)
        odds_eq = self.math(r"\text{posterior odds}=9.5\times\text{prior odds}",
                            color=CYAN, scale=1.0)
        self.rise_in(odds_eq, [0, 0.35, 0], run_time=1.6)
        # odds axis 0..2.5
        axis = Line([-5.2, -1.35, 0], [5.2, -1.35, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(axis), run_time=1.2, rate_func=smooth)
        def ox(odds):
            return -5.2 + (odds / 2.5) * 10.4
        ticks = VGroup()
        for val in (0, 0.5, 1.0, 1.5, 2.0, 2.5):
            ticks.add(Line([ox(val), -1.5, 0], [ox(val), -1.2, 0], color=TEXT_MUTED, stroke_width=3))
            t = self.math(f"{val:g}", color=TEXT_MUTED, scale=0.7); t.move_to([ox(val), -1.85, 0])
            ticks.add(t)
        axis_lab = self.label("odds of truly having it", color=TEXT_MUTED, size=27)
        axis_lab.move_to([0, -2.45, 0])
        ticks.set_opacity(0); axis_lab.set_opacity(0); self.add(ticks, axis_lab)
        self.play_t(ticks.animate.set_opacity(1), axis_lab.animate.set_opacity(1),
                    run_time=1.2, rate_func=smooth)
        markers = {}
        for pop, color, name, y in ((A, CORAL, "A", -0.95), (B, PASTEL_GREEN, "B", -0.95)):
            dot = Dot(radius=0.16, color=color).move_to([ox(pop["prior_odds"]), y, 0])
            lab = self.label(name, color=color, size=32); lab.move_to([ox(pop["prior_odds"]), y + 0.42, 0])
            grp = VGroup(dot, lab); grp.set_opacity(0); self.add(grp)
            self.play_t(grp.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
            markers[name] = (grp, pop, y)
        for name in ("A", "B"):
            grp, pop, y = markers[name]
            dx = ox(pop["posterior_odds"]) - ox(pop["prior_odds"])
            self.play_t(grp.animate.shift(RIGHT * dx), run_time=3.2, rate_func=ease_in_out_sine)
            self.hop([grp], run_time=0.6)
        post_a = self.math(r"A:\ 0.096\to 8.8\%", color=CORAL, scale=0.95)
        self.slide_in(post_a, [-3.4, -3.1, 0], run_time=1.3)
        post_b = self.math(r"B:\ 2.375\to 70.4\%", color=PASTEL_GREEN, scale=0.95)
        self.slide_in(post_b, [3.4, -3.1, 0], run_time=1.3)
        self.play_t(lr.animate.scale(1.08), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(lr.animate.scale(1 / 1.08), run_time=1.5, rate_func=ease_in_out_sine)
        self.odds_stage = VGroup(head, neq, lr, odds_eq, axis, ticks, axis_lab, post_a, post_b,
                                 *[g for g, p, y in markers.values()])
        self.end_beat()

        # ---------- B09 verification: generic tool panel, live typing ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.odds_stage, run_time=0.9)
        head = self.header("Verify it yourself")
        panel = RoundedRectangle(corner_radius=0.3, width=10.8, height=4.3, fill_color=SURFACE,
                                 fill_opacity=1, stroke_color=CYAN, stroke_width=3)
        panel.move_to([0, 0.15, 0]); panel.shift(DOWN * 2.2)
        self.play_t(panel.animate.shift(UP * 2.2), run_time=1.4, rate_func=ease_out_cubic)
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to([-4.95 + 0.42 * i, 1.92, 0])
                        for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        ptitle = self.label("calculator · counts only", color=TEXT_MUTED, size=28)
        ptitle.move_to([0.3, 1.92, 0])
        self.rise_in(dots, dots.get_center(), run_time=0.7)
        self.rise_in(ptitle, [0.3, 1.92, 0], run_time=0.8)
        cursor = Rectangle(width=0.09, height=0.5, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        results = []
        rows_data = [("=95/(95+990)", "0.0876", CORAL, 0.95),
                     ("=1900/(1900+800)", "0.7037", PASTEL_GREEN, -0.75)]
        for formula, result, color, y in rows_data:
            chars = VGroup()
            x0 = -4.7
            for i, ch in enumerate(formula):
                t = Text(ch, font=MONO, color=TEXT_LIGHT).scale(0.62)
                t.move_to([x0 + i * 0.37, y, 0]); t.set_opacity(0); chars.add(t)
            self.add(chars)
            cursor.move_to([x0 - 0.35, y, 0]); self.add(cursor)
            for i, t in enumerate(chars):
                self.play_t(t.animate.set_opacity(1),
                            cursor.animate.move_to([x0 + (i + 0.75) * 0.37, y, 0]),
                            run_time=0.22, rate_func=smooth)
            res = self.math(r"\to\ " + result, color=color, scale=1.05)
            res.move_to([3.35, y, 0]); res.set_opacity(0); self.add(res)
            self.play_t(res.animate.set_opacity(1).shift(LEFT * 0.25), run_time=1.1, rate_func=ease_out_cubic)
            tick = VGroup(Line([4.85, y - 0.05, 0], [5.05, y - 0.28, 0], color=PASTEL_GREEN, stroke_width=7),
                          Line([5.05, y - 0.28, 0], [5.45, y + 0.3, 0], color=PASTEL_GREEN, stroke_width=7))
            self.play_t(Create(tick), run_time=0.9, rate_func=smooth)
            results.append(VGroup(chars, res, tick))
        self.remove(cursor)
        verdict = self.label("Arithmetic fine. Interpretation failed.", color=GOLD, size=34)
        self.slide_in(verdict, [0, -2.75, 0], run_time=1.4)
        self.play_t(verdict.animate.shift(UP * 0.12), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(verdict.animate.shift(DOWN * 0.12), run_time=1.5, rate_func=ease_in_out_sine)
        self.verify_stage = VGroup(head, panel, dots, ptitle, *results, verdict)
        self.end_beat()

        # ---------- B10 trap: screen everyone + transportability ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.verify_stage, run_time=0.9)
        head = self.header("The third leap still fails")
        chip = self.chip("screen everyone?", PASTEL_PURPLE, 4.6)
        chip.scale(1.25); chip.move_to([0, 2.15, 0]); chip.set_opacity(0); self.add(chip)
        self.play_t(chip.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        strike = self.strike(chip, 1.1)
        icons = []
        specs = [("$", "costs", GOLD, -4.5), ("◷", "capacity", CYAN, -1.55),
                 ("!", "harms", CORAL, 1.55), ("+", "benefit", PASTEL_GREEN, 4.5)]
        for glyph, name, color, x in specs:
            circ = Circle(radius=0.52, fill_color=SURFACE, fill_opacity=1,
                          stroke_color=color, stroke_width=4)
            g = Text(glyph, font=SERIF, color=color).scale(0.85)
            lab = self.label(name, color=color, size=29)
            grp = VGroup(circ, g, lab)
            circ.move_to([x, 0.55, 0]); g.move_to([x, 0.55, 0]); lab.move_to([x, -0.35, 0])
            grp.shift(DOWN * 1.5); grp.set_opacity(0); self.add(grp)
            self.play_t(grp.animate.set_opacity(1).shift(UP * 1.5), run_time=1.3, rate_func=ease_out_bounce)
            icons.append(grp)
        missing = self.label("missing evidence, not in these numbers", color=TEXT_MUTED, size=30)
        self.slide_in(missing, [0, -1.25, 0], run_time=1.3)
        # transportability: row locks wobble
        locks = []
        for i, txt in enumerate(("sensitivity?", "specificity?")):
            lk = self.chip(txt, GOLD if i == 0 else CYAN, 3.6)
            lk.move_to([-2.2 + 4.4 * i, -2.35, 0]); lk.set_opacity(0); self.add(lk)
            self.play_t(lk.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
            locks.append(lk)
        for lk in locks:
            self.play_t(Rotate(lk, angle=0.06), run_time=0.55, rate_func=ease_in_out_sine)
            self.play_t(Rotate(lk, angle=-0.12), run_time=0.7, rate_func=ease_in_out_sine)
            self.play_t(Rotate(lk, angle=0.06), run_time=0.55, rate_func=ease_in_out_sine)
        transport = self.label("real case mix may shift row rates", color=GOLD, size=31)
        self.slide_in(transport, [0, -3.2, 0], run_time=1.3)
        self.trap_stage = VGroup(head, chip, strike, *icons, missing, *locks, transport)
        self.end_beat()

        # ---------- B11 harder twist, unsolved ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.trap_stage, run_time=0.9)
        head = self.header("Harder twist — yours to solve")
        toks = []
        for i, x in enumerate((-1.9, 1.9)):
            circ = Circle(radius=0.62, fill_color=CORAL, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
            tx = Text("+", font=SERIF, color=INK_DARK).scale(1.0)
            tok = VGroup(circ, tx); tok.move_to([x, 2.9, 0]); self.add(tok)
            self.play_t(tok.animate.move_to([x, 0.95, 0]), run_time=1.9, rate_func=ease_out_bounce)
            toks.append(tok)
        q = self.label("Positive twice at prevalence 1% — how confident?",
                       color=TEXT_LIGHT, size=36)
        self.slide_in(q, [0, -0.35, 0], run_time=1.4)
        warn = self.chip("independence assumed?", GOLD, 4.8)
        warn.move_to([0, -1.55, 0]); warn.set_opacity(0); self.add(warn)
        self.play_t(warn.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.hop(toks, run_time=0.65)
        self.play_t(warn.animate.shift(UP * 0.14), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(warn.animate.shift(DOWN * 0.14), run_time=1.6, rate_func=ease_in_out_sine)
        noans = self.label("No answer from me yet.", color=TEXT_MUTED, size=30)
        self.slide_in(noans, [0, -2.6, 0], run_time=1.2)
        self.twist_stage = VGroup(head, *toks, q, warn, noans)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.twist_stage, run_time=0.9)
        # mini row/column icon morph
        cells = VGroup()
        for r in range(2):
            for c in range(2):
                bg = RoundedRectangle(corner_radius=0.12, width=1.15, height=0.8,
                                      fill_color=SURFACE, fill_opacity=1,
                                      stroke_color=SURFACE2, stroke_width=3)
                bg.move_to([-0.65 + 1.3 * c, 2.15 - 0.95 * r, 0]); cells.add(bg)
        cells.set_opacity(0); self.add(cells)
        self.play_t(cells.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        rowbox = RoundedRectangle(corner_radius=0.14, width=2.6, height=0.95, fill_color=PASTEL_GREEN,
                                  fill_opacity=0.15, stroke_color=PASTEL_GREEN, stroke_width=4)
        rowbox.move_to([-3.4, 2.15, 0]); self.add(rowbox)
        self.play_t(rowbox.animate.move_to([0, 2.15, 0]), run_time=1.7, rate_func=ease_in_out_sine)
        colbox = RoundedRectangle(corner_radius=0.14, width=1.3, height=1.95, fill_color=CORAL,
                                  fill_opacity=0.15, stroke_color=CORAL, stroke_width=4)
        colbox.move_to([-0.65, 3.6, 0]); self.add(colbox)
        self.play_t(rowbox.animate.set_opacity(0), colbox.animate.move_to([-0.65, 1.68, 0]),
                    run_time=1.9, rate_func=ease_in_out_sine)
        self.remove(rowbox)
        take = self.label("Probability of what, given what?", color=TEXT_LIGHT, size=44)
        self.slide_in(take, [0, 0.15, 0], run_time=1.4)
        sub = self.label("Divided by which denominator?", color=GOLD, size=38)
        self.slide_in(sub, [0, -0.8, 0], run_time=1.3)
        rule = Line([-2.8, -0.38, 0], [2.8, -0.38, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        slogan = self.label("Rows fixed. Columns move.", color=CYAN, size=36)
        self.slide_in(slogan, [0, -1.85, 0], run_time=1.3)
        self.play_t(take.animate.shift(UP * 0.12), sub.animate.shift(UP * 0.12),
                    slogan.animate.shift(UP * 0.12), run_time=1.7, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN * 0.12), sub.animate.shift(DOWN * 0.12),
                    slogan.animate.shift(DOWN * 0.12), run_time=1.7, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(cells, colbox, take, sub, rule, slogan)
        self.end_beat()

        # ---------- B13 credits ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40); credit1.move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32); credit2.move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=32)
        credit3.move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
