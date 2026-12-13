import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - reconstruct executed defaults; n-ledger exposes traps.
# Deck examples only; B11 overlap-missing EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T4_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 2.52, 'B02': 2.34, 'B03': 2.61, 'B04': 2.55, 'B05': 2.36, 'B06': 1.84, 'B07': 1.91, 'B08': 2.27, 'B09': 1.9, 'B10': 2.11, 'B11': 2.23, 'B12': 2.54}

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
        title = self.label("The Minus-Ninety-Nine-Minute Commute", color=TEXT_LIGHT, size=42); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.7 · Reading AI-written code", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · RAW OUTPUT")
        head = self.header("Runs clean. Answers wrong?")
        toks = drop([("mean\n40.63", CORAL, -4.4, 1.35),
                     ("spread\n32.54", GOLD, 0, 1.35),
                     ("Q1\n30.75", PASTEL_PEACH, 4.4, 1.35)])
        warn = self.label("no error · no warning · n = 60", color=CORAL, size=26)
        self.slide_in(warn, [0, 0.05, 0])
        ghosts = drop([("-99 min", CORAL, -2.2, -1.45),
                       ("-99 min", CORAL, 2.2, -1.45)], y_from=-0.35)
        note = self.label("missing codes counted as journeys", color=GOLD, size=24)
        self.slide_in(note, [0, -2.6, 0])
        self.pulse(ghosts, run_time=1.0)
        self.stage, self.head, self.sign = VGroup(warn, note, *toks, *ghosts), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("What did defaults decide?")
        code = rows([("x = commute.dropna()", PASTEL_BLUE),
                     ("mean · np.std(x)", CYAN),
                     ("quantile(0.25)", GOLD)], -3.7, 1.8, w=5.0)
        toks = drop([("n = ?", PASTEL_PURPLE, 3.9, 1.65),
                     ("÷ n or n−1 ?", PASTEL_BLUE, 3.9, 0.15),
                     ("shortest 5 ?", CORAL, 3.9, -1.35)], y_from=2.9)
        pause = self.label("pause · lock three guesses", color=GOLD, size=24)
        self.slide_in(pause, [-3.7, -1.35, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(pause, *code, *toks), head, sign
        self.end_beat()

        # B03 written vs executed
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("WRITTEN ≠ EXECUTED")
        head = self.header("Every call has a shadow")
        written = self.chip("written · np.std(x)", PASTEL_BLUE, w=4.2, h=0.9, size=24)
        place(written, -4.25, 1.55)
        fill = self.label("fills in →", color=GOLD, size=24)
        self.slide_in(fill, [0, 1.55, 0])
        executed = self.chip("executed · np.std(x, ddof=0)", CORAL, w=4.9, h=0.9, size=23)
        place(executed, 4.05, 1.55)
        denom = self.label("denominator: n, not n − 1", color=CORAL, size=26)
        self.slide_in(denom, [0, 0.35, 0])
        undecl = rows([("-99 · still a number", CORAL),
                       ("unknown · still text", GOLD)], 0, -0.75, w=5.2)
        note = self.label("until somebody declares otherwise", color=TEXT_MUTED, size=23)
        self.slide_in(note, [0, -2.6, 0])
        self.stage, self.head, self.sign = VGroup(written, fill, executed, denom, note, *undecl), head, sign
        self.end_beat()

        # B04 formalise defaults
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("FORMALISE · NAME THEM")
        head = self.header("Five choices to document")
        toks = drop([("recode\nmissing", CORAL, -5.2, 1.25),
                     ("denominator\nintent", GOLD, -2.6, 1.25),
                     ("quartile\nrule", CYAN, 0, 1.25),
                     ("deletion\ncolumns", PASTEL_PURPLE, 2.6, 1.25),
                     ("sort keys\n+ ties", PASTEL_BLUE, 5.2, 1.25)])
        rule = self.label("explicit first · judge second", color=PASTEL_GREEN, size=28)
        self.slide_in(rule, [0, -0.35, 0])
        seal = self.seal([3.6, -0.35, 0], r=0.45); self.fade_in(seal)
        note = self.label("undocumented ≠ automatically wrong", color=TEXT_MUTED, size=24)
        self.slide_in(note, [0, -1.55, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(rule, seal, note, *toks), head, sign
        self.end_beat()

        # B05 three wrong numbers
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TRAP · CONTAMINATION")
        head = self.header("Raw sixty, correct fifty-eight")
        fix = rows([("mean 40.63 → 45.45", PASTEL_GREEN),
                    ("spread 32.54 → 20.18", CYAN),
                    ("Q1 30.75 → 32.50", GOLD)], -3.4, 1.85, w=5.4)
        ntok = drop([("n = 60", CORAL, 3.9, 1.7),
                     ("n = 58", PASTEL_GREEN, 3.9, 0.2)], y_from=2.9)
        ghosts = drop([("-99", CORAL, 2.7, -1.5),
                       ("-99", CORAL, 5.1, -1.5)], y_from=-0.6)
        self.play_t(*[g.animate.set_opacity(0.22).shift(DOWN * 0.45) for g in ghosts],
                    run_time=1.0, rate_func=smooth)
        note = self.label("expel codes · state ddof=1", color=GOLD, size=24)
        self.slide_in(note, [-3.4, -1.6, 0])
        self.stage, self.head, self.sign = VGroup(note, *fix, *ntok, *ghosts), head, sign
        self.end_beat()

        # B06 silent deletion
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC · DELETION")
        head = self.header("Which sample survived?")
        base = -1.7; items = []
        for i, (lab, n, c) in enumerate([("sleep\n56", 56, CYAN),
                                         ("commute\n58", 58, PASTEL_BLUE),
                                         ("both\n54", 54, CORAL)]):
            x = -5.0 + 2.5 * i
            b = vbar(x, base, 0.04 * n, c)
            t = self.label(lab, color=c, size=23); place(t, x, -2.35)
            items += [b, t]
        lost = drop([("sleep ✓", GOLD, 3.1, 1.7),
                     ("sleep ✓", GOLD, 5.5, 1.7)], y_from=2.9)
        self.play_t(*[g.animate.set_opacity(0.25).shift(DOWN * 0.7) for g in lost],
                    run_time=1.0, rate_func=smooth)
        means = self.label("6.91 (n=56) · 6.93 (n=54)", color=PASTEL_GREEN, size=25)
        self.slide_in(means, [4.3, -0.35, 0])
        note = self.label("similar mean · different students", color=CORAL, size=23)
        self.slide_in(note, [4.3, -1.45, 0])
        self.stage, self.head, self.sign = VGroup(means, note, *items, *lost), head, sign
        self.end_beat()

        # B07 sorting trap
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TRAP · SORTING")
        head = self.header("Shortest commutes?")
        raw = rows([("-99", CORAL), ("-99", CORAL), ("5", CYAN),
                    ("6", CYAN), ("9", CYAN)], -4.9, 1.95, dy=0.72, w=2.2)
        lab1 = self.label("raw ascending head", color=CORAL, size=23)
        self.slide_in(lab1, [-4.9, -2.05, 0])
        good = rows([("5", PASTEL_GREEN), ("6", PASTEL_GREEN), ("9", PASTEL_GREEN),
                     ("12", PASTEL_GREEN), ("17", PASTEL_GREEN)], 1.2, 1.95, dy=0.72, w=2.2)
        lab2 = self.label("after recode · minutes", color=PASTEL_GREEN, size=23)
        self.slide_in(lab2, [1.2, -2.05, 0])
        tie = drop([("34 × 4\nties", GOLD, 5.0, 0.9)], y_from=2.6)
        note = self.label("state tie-break", color=GOLD, size=23)
        self.slide_in(note, [5.0, -0.75, 0])
        self.pulse(tie, run_time=1.0)
        self.stage, self.head, self.sign = VGroup(lab1, lab2, note, *raw, *good, *tie), head, sign
        self.end_beat()

        # B08 tri-tool formalise
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("EXPECTED FIRST")
        head = self.header("Agreement is evidence")
        exp = rows([("expected n = 58", PASTEL_GREEN),
                    ("45.45 · 20.18 · 32.50", CYAN)], -3.9, 1.8, w=5.0)
        routes = drop([("Excel", GOLD, 2.2, 1.85),
                       ("R", PASTEL_BLUE, 4.1, 1.85),
                       ("Python", PASTEL_PURPLE, 6.0, 1.85)], y_from=2.9)
        self.play_t(*[r.animate.move_to([2.8 + 1.3 * i, 0.45, 0]) for i, r in enumerate(routes)],
                    run_time=1.1, rate_func=ease_out_cubic)
        seal = self.seal([4.1, -0.75, 0], r=0.5); self.fade_in(seal)
        warn = self.label("shared -99 ⇒ shared mistake", color=CORAL, size=25)
        self.slide_in(warn, [0, -1.95, 0])
        note = self.label("evidence, never proof", color=GOLD, size=24)
        self.slide_in(note, [-3.9, -0.55, 0])
        self.stage, self.head, self.sign = VGroup(seal, warn, note, *exp, *routes), head, sign
        self.end_beat()

        # B09 workflow simulated generic
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SIMULATED GENERIC TOOL")
        head = self.header("Ask for an audit trail")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["file + missing codes", "explicit ddof / na.rm",
                                  "counts before summaries"], -6.25, 1.55, size=20)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["rows in file: 60",
                                  "missing sleep_hours: 4",
                                  "missing commute_min: 2",
                                  "commute mean (min): 45.45"], 1.15, 1.7,
                                 color=PASTEL_GREEN, size=17, dy=0.52)
        toks = drop([("56 sleep", CYAN, -4.4, -2.55),
                     ("58 commute", PASTEL_BLUE, 0, -2.55),
                     ("54 both", GOLD, 4.4, -2.55)], y_from=-1.6)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1, *lines2, *toks), head, sign
        self.end_beat()

        # B10 CROSS audit
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("ILLUSTRATIVE CLAIM · AUDIT")
        head = self.header("Fluent, but which sample?")
        claim = self.chip("“mean sleep 6.93 · 54 students”", CORAL, w=7.2, h=0.95, size=26)
        place(claim, 0, 2.05)
        ln = cross_out(claim)
        rail = []
        for i, letter in enumerate("CROSS"):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD, PASTEL_PURPLE, PASTEL_GREEN][i],
                             r=0.42, size=24)
            tok.move_to([-4.4 + 2.2 * i, 0.95, 0]); tok.set_opacity(0)
            self.add(tok); rail.append(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in rail], lag_ratio=0.2),
                    run_time=1.6, rate_func=ease_out_bounce)
        fixes = drop([("56 valid", PASTEL_GREEN, -4.6, -1.35),
                      ("6.91 subset", CYAN, -1.55, -1.35),
                      ("assumption?", GOLD, 1.55, -1.35),
                      ("synthetic", PASTEL_PEACH, 4.6, -1.35)], y_from=-0.15)
        note = self.label("agreement ≠ shared input checked", color=TEXT_MUTED, size=23)
        self.slide_in(note, [0, -2.55, 0])
        self.sway(fixes + rail, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(claim, ln, note, *rail, *fixes), head, sign
        self.end_beat()

        # B11 extension unanswered
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("If missing rows overlapped?")
        toks = drop([("commute\nmissing ×2", CORAL, -4.4, 1.15),
                     ("same rows\nsleep missing", GOLD, 0, 1.15),
                     ("ledger\nfirst ?", PASTEL_PURPLE, 4.4, 1.15)], y_from=2.9)
        guesses = drop([("sleep n ?", CYAN, -4.4, -1.25),
                        ("both n ?", PASTEL_BLUE, 0, -1.25),
                        ("means equal ?", PASTEL_GREEN, 4.4, -1.25)], y_from=-0.2)
        note = self.label("predict first · no answer yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.65, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(note, *toks, *guesses), head, sign
        self.end_beat()

        # B12 takeaway
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Reconstruct executed code")
        toks = drop([("recode", CORAL, -5.2, 1.55), ("counts", CYAN, -2.6, 1.55),
                     ("defaults", GOLD, 0, 1.55), ("deletion", PASTEL_PURPLE, 2.6, 1.55),
                     ("sorting", PASTEL_GREEN, 5.2, 1.55)], y_from=2.9)
        line1 = self.label("Declare codes · print n · state denominators",
                           color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("Restrict deletion · specify sort · cross-check",
                           color=CYAN, size=27)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2, rate_func=ease_out_cubic)
        line3 = self.label("Running proves execution — ledger earns trust.",
                           color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(line1, line2, rule, line3, *toks), head, sign
        self.end_beat()

        # B13 credits
        self.start_beat(beat["B13"])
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
