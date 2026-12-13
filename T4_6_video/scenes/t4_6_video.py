import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - forecast rows with a ledger; grain decides meaning.
# Deck examples only; B12 double-duplication EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T4_6_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 2.11, 'B02': 1.52, 'B03': 2.15, 'B04': 1.73, 'B05': 2.22, 'B06': 2.12, 'B07': 1.43, 'B08': 1.97, 'B09': 2.1, 'B10': 2.27, 'B11': 2.35, 'B12': 2.22, 'B13': 2.23}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)
    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)
    def slide_in(self, mob, target, run_time=0.8):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return mob
    def fade_out(self, *mobs, run_time=0.7):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.65):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
        return mob
    def sway(self, mobs, run_time=1.8, dy=0.07):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
            self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
    def pulse(self, mobs, run_time=1.1, factor=1.14):
        mobs = [m for m in mobs if m is not None]
        if mobs:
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
        self.slide_in(h, [1.55, y, 0], run_time=0.9)
        return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0],
                      run_time=0.85)
        return s
    def token(self, text, color, r=0.52, size=19):
        t = self.label(text, color=INK_DARK, size=size)
        if t.width > 1.72 * r: t.scale(1.72 * r / t.width)
        if t.height > 1.5 * r: t.scale(1.5 * r / t.height)
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1,
                             stroke_width=0), t)
    def chip(self, text, color, w=2.5, h=0.62, size=21, fill=SURFACE):
        box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                               fill_color=fill, fill_opacity=0.92,
                               stroke_color=color, stroke_width=3)
        t = self.mono(text, color=TEXT_LIGHT, size=size)
        if t.width > w - 0.25: t.scale((w - 0.25) / t.width)
        return VGroup(box, t)
    def window(self, title, cx, cy, w=5.6, h=3.6, color=CYAN):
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
        t = self.mono(title, color=TEXT_MUTED, size=19)
        t.move_to([cx + 0.35, cy + h / 2 - 0.28, 0])
        return VGroup(win, bar, dots, t)
    def type_lines(self, lines, x, y, color=TEXT_LIGHT, size=21,
                   run_time=0.75, dy=0.5):
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size)
            t.move_to([x + t.width / 2, y - dy * i, 0])
            t.set_opacity(0); self.add(t); texts.append(t)
        cursor = Rectangle(width=0.14, height=0.36, fill_color=GOLD,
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
    def seal(self, pos, r=0.42):
        ring = Circle(radius=r, fill_color=SLATE, fill_opacity=1,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * r, 0, 0], [-0.15 * r, -0.45 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * r, -0.45 * r, 0], [0.6 * r, 0.5 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        g = VGroup(ring, tick); g.move_to(pos)
        return g

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.75, rate_func=ease_out_cubic)
            return ln
        def drop(specs, y_from=3.0):
            toks = []
            for txt, c, x, y in specs:
                tok = self.token(txt, c, r=0.62, size=16)
                tok.move_to([x, y_from, 0]); tok.target_pos = [x, y, 0]
                self.add(tok); toks.append(tok)
            self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                        for t in toks], lag_ratio=0.2),
                        run_time=2.0, rate_func=ease_out_bounce)
            return toks
        def place(mob, x, y, fade=True):
            mob.move_to([x, y, 0])
            if fade: self.fade_in(mob)
            else: self.add(mob)
            return mob
        def rows(specs, x, y0, dy=0.78, w=3.4):
            out = []
            for i, (txt, c) in enumerate(specs):
                ch = self.chip(txt, c, w=w)
                ch.move_to([x, y0 - dy * i, 0]); ch.set_opacity(0)
                self.add(ch); out.append(ch)
            self.play_t(LaggedStart(*[c.animate.set_opacity(1).shift(RIGHT*0.25)
                        for c in out], lag_ratio=0.16),
                        run_time=1.7, rate_func=ease_out_cubic)
            return out
        def vbar(x, base_y, height, color, width=0.95):
            bar = Rectangle(width=width, height=0.05, fill_color=color,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x, base_y + 0.025, 0]); self.add(bar)
            target = Rectangle(width=width, height=height, fill_color=color,
                               fill_opacity=0.9, stroke_width=0)
            target.move_to([x, base_y + height / 2, 0])
            self.play_t(bar.animate.become(target), run_time=1.0,
                        rate_func=ease_out_cubic)
            return bar

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Five Rows, Four Students", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.6 · Joining and reshaping tables", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · THE REPORT")
        head = self.header("Sixty percent Science?")
        report = self.chip("60% Science", CORAL, w=3.6, h=1.0, size=34)
        place(report, 0, 2.15)
        studs = drop([("101 Chan\nScience", PASTEL_BLUE, -4.8, 0.55),
                      ("102 Wong\nArts", CYAN, -1.6, 0.55),
                      ("103 Lee\nBusiness", GOLD, 1.6, 0.55),
                      ("104 Cheung\nScience", PASTEL_BLUE, 4.8, 0.55)])
        frac = self.label("2 of 4 students = 50%", color=PASTEL_GREEN, size=28)
        self.slide_in(frac, [0, -0.75, 0])
        ghost = self.token("101 Chan\nScience", CORAL, r=0.62, size=16)
        ghost.move_to([-4.8, 0.55, 0]); self.add(ghost)
        self.play_t(ghost.animate.move_to([-4.8, -1.85, 0]), run_time=1.3, rate_func=ease_out_bounce)
        frac2 = self.label("3 of 5 rows = 60%", color=CORAL, size=28)
        self.slide_in(frac2, [1.2, -1.85, 0])
        self.pulse([report], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(report, frac, frac2, ghost, *studs), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Inner? Left? Who vanishes?")
        left = rows([("students · 4 rows", PASTEL_BLUE), ("101 · 102", CYAN),
                     ("103 · 104", CYAN)], -3.9, 1.85, w=3.8)
        right = rows([("enrolments · 4 rows", GOLD), ("101 · 101 · 102", PASTEL_PEACH),
                      ("105", CORAL)], 3.9, 1.85, w=4.1)
        bridge = self.label("sid bridge", color=GOLD, size=24)
        self.slide_in(bridge, [0, 1.45, 0])
        toks = drop([("inner ?", PASTEL_PURPLE, -3.2, -1.35),
                     ("left ?", PASTEL_BLUE, 0, -1.35),
                     ("> 4 ?", CORAL, 3.2, -1.35)], y_from=-0.1)
        pause = self.label("pause · lock both guesses", color=GOLD, size=24)
        self.slide_in(pause, [0, -2.65, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(bridge, pause, *left, *right, *toks), head, sign
        self.end_beat()

        # B03 keys
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("KEYS · CHECK FIRST")
        head = self.header("Inspect the bridge")
        a = rows([("students sid", PASTEL_BLUE), ("101 102 103 104", CYAN),
                  ("distinct 4 / rows 4", PASTEL_GREEN)], -3.9, 1.95, w=4.2)
        b = rows([("enrolments sid", GOLD), ("101 101 102 105", PASTEL_PEACH),
                  ("distinct 3 / rows 4", CORAL)], 3.9, 1.95, w=4.2)
        pair = self.chip("(sid, course) distinct 4 / 4", PASTEL_GREEN, w=5.2, size=22)
        place(pair, 0, -0.75)
        seal = self.seal([3.15, -0.75, 0]); self.fade_in(seal)
        surname = self.label("surname as key?", color=CORAL, size=25)
        place(surname, [-1.4, -1.95, 0][0], -1.95)
        ln = cross_out(surname)
        chan2 = self.label("another Chan breaks it", color=TEXT_MUTED, size=22)
        self.slide_in(chan2, [2.6, -1.95, 0])
        self.stage, self.head, self.sign = VGroup(pair, seal, surname, ln, chan2, *a, *b), head, sign
        self.end_beat()

        # B04 ledger formalise
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("FORMALISE · LEDGER")
        head = self.header("Count matches first")
        names = ["101 Chan", "102 Wong", "103 Lee", "104 Cheung"]
        cols = [PASTEL_BLUE, CYAN, GOLD, PASTEL_PURPLE]
        toks = drop([(f"m = {m}", c, -4.8 + 3.2 * i, 1.15)
                     for i, (m, c) in enumerate(zip(v["ledger"]["m_i"], cols))])
        labs = []
        for i, nm in enumerate(names):
            lab = self.label(nm, color=cols[i], size=22)
            place(lab, -4.8 + 3.2 * i, 2.25); labs.append(lab)
        inner = self.label("inner = 2 + 1 + 0 + 0 = 3", color=CYAN, size=30)
        self.slide_in(inner, [0, -0.15, 0])
        # zeros upgrade to one
        self.play_t(toks[2].animate.shift(UP * 0.35), toks[3].animate.shift(UP * 0.35),
                    run_time=0.9, rate_func=ease_out_bounce)
        left = self.label("left = 2 + 1 + 1 + 1 = 5", color=PASTEL_GREEN, size=30)
        self.slide_in(left, [0, -1.25, 0])
        rule = self.label("left contribution = max(1, m)", color=GOLD, size=24)
        self.slide_in(rule, [0, -2.3, 0])
        self.pulse([inner, left], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(inner, left, rule, *toks, *labs), head, sign
        self.end_beat()

        # B05 joins build
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC · LEFT JOIN")
        head = self.header("Rows travel, orphans named")
        out = rows([("101 Chan · STAT1011", PASTEL_BLUE),
                    ("101 Chan · MATH1010", PASTEL_BLUE),
                    ("102 Wong · STAT1011", CYAN),
                    ("103 Lee · NA", GOLD),
                    ("104 Cheung · NA", GOLD)], -3.1, 2.05, dy=0.72, w=5.0)
        orphan = self.chip("105 · no student", CORAL, w=3.6)
        place(orphan, 4.1, 1.75)
        self.play_t(orphan.animate.set_opacity(0.25).shift(DOWN * 0.5),
                    run_time=1.1, rate_func=smooth)
        counts = self.label("inner 3 · left 5", color=PASTEL_GREEN, size=28)
        self.slide_in(counts, [4.1, 0.35, 0])
        stat = self.label("STAT1011: 3 → 2", color=CORAL, size=26)
        self.slide_in(stat, [4.1, -0.75, 0])
        note = self.label("left protects students only", color=TEXT_MUTED, size=22)
        self.slide_in(note, [4.1, -1.8, 0])
        self.stage, self.head, self.sign = VGroup(orphan, counts, stat, note, *out), head, sign
        self.end_beat()

        # B06 explosion
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TRAP · DUPLICATED KEY")
        head = self.header("Rows multiply: m × n")
        grid = []
        for i, course in enumerate(["STAT1011", "MATH1010"]):
            for j in range(2):
                ch = self.chip(f"Chan copy {j+1} · {course}",
                               CORAL if i == 0 else PASTEL_PEACH, w=4.3, size=20)
                ch.move_to([-3.4, 1.9 - 0.72 * (2 * i + j), 0]); ch.set_opacity(0)
                self.add(ch); grid.append(ch)
        self.play_t(LaggedStart(*[g.animate.set_opacity(1) for g in grid], lag_ratio=0.18),
                    run_time=1.8, rate_func=ease_out_cubic)
        total = self.label("2 × 2 = 4 Chan rows · inner 3 → 5", color=CORAL, size=25)
        self.slide_in(total, [-3.4, -1.55, 0])
        orders = drop([("3 orders", GOLD, 3.0, 1.65), ("4 items", CYAN, 5.3, 1.65),
                       ("12 rows", CORAL, 4.15, 0.05)], y_from=2.9)
        wrong = self.label("customer_id ✗", color=CORAL, size=24)
        place(wrong, 4.15, -1.15)
        ln = cross_out(wrong)
        right = self.label("order_id ✓ parent key", color=PASTEL_GREEN, size=24)
        self.slide_in(right, [4.15, -2.1, 0])
        self.stage, self.head, self.sign = VGroup(total, wrong, ln, right, *grid, *orders), head, sign
        self.end_beat()

        # B07 grain
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("GRAIN · NAME THE UNIT")
        head = self.header("Fifty becomes sixty")
        base = -1.75; items = []
        data = [("Science", 2, 3, PASTEL_BLUE), ("Arts", 1, 1, CYAN),
                ("Business", 1, 1, GOLD)]
        for i, (nm, s, l, c) in enumerate(data):
            x = -4.2 + 4.2 * i
            b1 = vbar(x - 0.55, base, 1.05 * s, c)
            b2 = vbar(x + 0.55, base, 1.05 * l, CORAL)
            lab = self.label(f"{nm}\nstudents {s} · rows {l}", color=c, size=21)
            place(lab, x, -2.45)
            items += [b1, b2, lab]
        f1 = self.label("2/4 students = 50%", color=PASTEL_GREEN, size=27)
        self.slide_in(f1, [-3.1, 2.45, 0])
        f2 = self.label("3/5 joined rows = 60%", color=CORAL, size=27)
        self.slide_in(f2, [3.1, 2.45, 0])
        self.pulse([f1, f2], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(f1, f2, *items), head, sign
        self.end_beat()

        # B08 reshape
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC · RESHAPE")
        head = self.header("Wide cells become long rows")
        wide = rows([("wide · Chan 7 8 6", PASTEL_BLUE),
                     ("wide · Wong 9 NA 8", GOLD)], -4.0, 1.8, w=4.4)
        longr = rows([("Chan · q1 · 7", CYAN), ("Chan · q2 · 8", CYAN),
                      ("Chan · q3 · 6", CYAN), ("Wong · q1 · 9", GOLD),
                      ("Wong · q2 · NA", CORAL), ("Wong · q3 · 8", GOLD)],
                     3.3, 2.15, dy=0.66, w=3.9)
        arrow = self.label("cells fly →", color=GOLD, size=24)
        self.slide_in(arrow, [-0.4, 1.15, 0])
        inv = self.label("2 × 3 = 6 rows · 5 scores kept", color=PASTEL_GREEN, size=25)
        self.slide_in(inv, [-3.6, -0.35, 0])
        na = self.label("NA kept · not zero, not erased", color=CORAL, size=23)
        self.slide_in(na, [-3.6, -1.35, 0])
        dots = VGroup(*[Dot(radius=0.13, color=CYAN).move_to(
            [-5.4 + 0.85 * i, -2.35, 0]) for i in range(5)])
        dots.set_opacity(0); self.add(dots)
        self.play_t(dots.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.pulse([longr[4]], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(arrow, inv, na, dots, *wide, *longr), head, sign
        self.end_beat()

        # B09 reshape then join + duplicated cell
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("RESHAPE, THEN JOIN")
        head = self.header("Six in, six out — check defaults")
        left = rows([("long marks · 6 rows", CYAN), ("quiz is a column", PASTEL_BLUE),
                     ("join max_mark = 10", GOLD)], -3.9, 1.9, w=4.4)
        seal = self.seal([-3.9, -0.55, 0], r=0.5); self.fade_in(seal)
        mean = self.label("mean percentage = 76%", color=PASTEL_GREEN, size=27)
        self.slide_in(mean, [-3.9, -1.7, 0])
        dup = drop([("score 7", GOLD, 2.6, 1.55), ("score 9", PASTEL_PEACH, 5.4, 1.55),
                    ("8.0 ?", CORAL, 4.0, 0.0)], y_from=2.9)
        warn = self.label("default averaged the duplicate", color=CORAL, size=23)
        self.slide_in(warn, [4.0, -1.25, 0])
        pivot = self.label("pivot() would error", color=TEXT_MUTED, size=22)
        self.slide_in(pivot, [4.0, -2.15, 0])
        self.stage, self.head, self.sign = VGroup(seal, mean, warn, pivot, *left, *dup), head, sign
        self.end_beat()

        # B10 workflow simulated generic
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SIMULATED GENERIC TOOL")
        head = self.header("Ask for a ledger, not a count")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["files + sid + join type", "grain + predicted ledger",
                                  "name orphans both sides"], -6.25, 1.55, size=20)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["ledger predicts inner: 3 left: 5",
                                  "left-unmatched: [103, 104]",
                                  "right-unmatched: [105]"], 1.15, 1.55,
                                 color=PASTEL_GREEN, size=17)
        toks = drop([("validate=", PASTEL_GREEN, -4.6, -2.55),
                     ("indicator=", CYAN, -0.6, -2.55),
                     ("exact FALSE", GOLD, 3.8, -2.55)], y_from=-1.6)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1, *lines2, *toks), head, sign
        self.end_beat()

        # B11 CROSS audit
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("ILLUSTRATIVE CLAIM · AUDIT")
        head = self.header("Fluent, but wrong grain")
        claim = self.chip("“5 students · 60% Science”", CORAL, w=6.2, h=0.95, size=27)
        place(claim, 0, 2.05)
        ln = cross_out(claim)
        rail = []
        for i, letter in enumerate("CROSS"):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD, PASTEL_PURPLE, PASTEL_GREEN][i],
                             r=0.42, size=24)
            tok.move_to([-4.4 + 2.2 * i, 0.75, 0]); tok.set_opacity(0)
            self.add(tok); rail.append(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in rail], lag_ratio=0.2),
                    run_time=1.6, rate_func=ease_out_bounce)
        fixes = drop([("2/4 = 50%", PASTEL_GREEN, -4.6, -1.15),
                      ("distinct sid", CYAN, -1.55, -1.15),
                      ("105 dropped", CORAL, 1.55, -1.15),
                      ("synthetic scope", GOLD, 4.6, -1.15)], y_from=-0.15)
        note = self.label("program agreement ≠ right join", color=TEXT_MUTED, size=23)
        self.slide_in(note, [0, -2.55, 0])
        self.sway(fixes + rail, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(claim, ln, note, *rail, *fixes), head, sign
        self.end_beat()

        # B12 extension unanswered
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Duplicate both sides?")
        toks = drop([("Chan row\n×2", CORAL, -4.4, 1.15),
                     ("Chan enrolment\n×2", GOLD, 0, 1.15),
                     ("alarm ?", PASTEL_PURPLE, 4.4, 1.15)], y_from=2.9)
        guesses = drop([("inner ?", CYAN, -4.4, -1.25),
                        ("left ?", PASTEL_BLUE, 0, -1.25),
                        ("Science % ?", PASTEL_GREEN, 4.4, -1.25)], y_from=-0.2)
        note = self.label("predict first · no answer yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.65, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(note, *toks, *guesses), head, sign
        self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Forecast rows before trusting them")
        toks = drop([("key", PASTEL_BLUE, -5.2, 1.55), ("ledger", CYAN, -2.6, 1.55),
                     ("orphans", CORAL, 0, 1.55), ("grain", GOLD, 2.6, 1.55),
                     ("invariants", PASTEL_GREEN, 5.2, 1.55)], y_from=2.9)
        line1 = self.label("Verify identifiers · count matches · name orphans",
                           color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("State the grain · preserve missing occasions",
                           color=CYAN, size=27)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2, rate_func=ease_out_cubic)
        line3 = self.label("Rearrange evidence — never manufacture people.",
                           color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(line1, line2, rule, line3, *toks), head, sign
        self.end_beat()

        # B14 credits
        self.start_beat(beat["B14"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.8)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        credit = self.label("FlippedStat — by the Department of Statistics\nand Data Science, The Chinese University of Hong Kong",
                            color=TEXT_LIGHT, size=27)
        credit.move_to([0, -0.75, 0])
        for m in (logo, credit): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), credit.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.wait_t(2.3)
        self.fade_out(logo, credit, run_time=0.7); self.end_beat()
