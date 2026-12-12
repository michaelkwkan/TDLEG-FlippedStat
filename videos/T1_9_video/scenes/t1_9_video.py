import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)

# Workflow exemplar (pilot v5 standard): simulated generic chat window,
# live typing/streaming, animated C.R.O.S.S. verification. Deck-faithful.
SERIF = "DejaVu Serif"  # present on system; Latin Modern absent after restart (Pango fallback was serif)
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"

class T1_9_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    # scales set so animation fills each beat (measured/analytic base times;
    # frozen tails <= ~1s, matching the narration tail pause)
    TIME_SCALES = {"B01": 1.38, "B02": 1.24, "B03": 1.18, "B04": 1.16, "B05": 1.25,
                   "B06": 1.18, "B07": 1.45, "B08": 1.05, "B09": 1.4, "B10": 1.45,
                   "B11": 1.15, "B12": 1.35}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=25):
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

    def hop(self, mobs, run_time=0.5, height=0.18):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def pill(self, text, color, size=24, width=None):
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

    def chat_window(self):
        win = RoundedRectangle(corner_radius=0.3, width=9.7, height=5.7,
                               fill_color=SURFACE, fill_opacity=0.55,
                               stroke_color=CYAN, stroke_width=3)
        win.move_to([-1.55, -0.05, 0])
        bar = Line([-6.25, 2.35, 0], [3.15, 2.35, 0], color=CYAN, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to([-5.95 + 0.38 * i, 2.58, 0])
                        for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        title = self.mono("generic chat · simulated", color=TEXT_MUTED, size=22)
        title.move_to([-2.6, 2.58, 0])
        return VGroup(win, bar, dots, title)

    def bubble(self, lines, y, color, align_x=-5.95, size=25, mono=True):
        texts = VGroup()
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=TEXT_LIGHT, size=size) if mono else \
                self.label(ln, color=TEXT_LIGHT, size=size + 3)
            t.move_to([align_x + t.width / 2, y - 0.46 * i, 0])
            texts.add(t)
        h = 0.46 * len(lines) + 0.42
        w = max(t.width for t in texts) + 0.6
        box = RoundedRectangle(corner_radius=0.25, width=w, height=h,
                               fill_color=SURFACE2, fill_opacity=0.85,
                               stroke_color=color, stroke_width=2.5)
        box.move_to([align_x - 0.3 + w / 2, y - 0.23 * (len(lines) - 1), 0])
        return VGroup(box, texts)

    def type_lines(self, bubble, run_time=1.0):
        """Reveal bubble lines one by one with a travelling cursor block."""
        box, texts = bubble[0], bubble[1]
        box.set_opacity(0); self.add(box)
        self.play_t(box.animate.set_opacity(0.85), run_time=0.45, rate_func=smooth)
        cursor = Rectangle(width=0.16, height=0.42, fill_color=GOLD,
                           fill_opacity=1, stroke_width=0)
        for t in texts:
            t.set_opacity(0); self.add(t)
            cursor.move_to([t.get_left()[0] + 0.1, t.get_center()[1], 0])
            self.add(cursor)
            self.play_t(t.animate.set_opacity(1),
                        cursor.animate.move_to([t.get_right()[0] + 0.22,
                                                t.get_center()[1], 0]),
                        run_time=run_time, rate_func=ease_in_out_sine)
            self.remove(cursor)

    def cross_rail(self, current):
        letters = ["C", "R", "O", "S", "S"]
        names = ["Count", "Recompute", "Other tools", "Principles", "Sources/scope"]
        g = VGroup()
        for i, ch in enumerate(letters):
            col = GOLD if i == current else TEXT_MUTED
            circ = Circle(radius=0.32, fill_color=SURFACE, fill_opacity=1,
                          stroke_color=col, stroke_width=3 if i == current else 2)
            circ.move_to([5.35, 2.3 - 1.0 * i, 0])
            lt = self.label(ch, color=col, size=30)
            lt.move_to(circ.get_center())
            g.add(VGroup(circ, lt))
        nm_t = self.label(names[current], color=GOLD, size=24)
        nm_t.move_to([4.85 - nm_t.width / 2, 2.3 - 1.0 * current, 0])
        g.add(nm_t)
        g.set_opacity(0); self.add(g)
        self.play_t(g.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.hop([g[current]], run_time=0.55, height=0.14)
        return g

    def seal_icon(self, radius=0.5):
        ring = Circle(radius=radius, fill_color=SLATE, fill_opacity=1, stroke_color=PASTEL_GREEN,
                      stroke_width=4)
        tick = VGroup(
            Line([-0.55 * radius, 0, 0], [-0.15 * radius, -0.45 * radius, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * radius, -0.45 * radius, 0], [0.6 * radius, 0.5 * radius, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        return VGroup(ring, tick)

    def stamp(self, text, color, pos, angle=-0.16):
        t = self.label(text, color=color, size=40)
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=0.95,
                               fill_opacity=0, stroke_color=color, stroke_width=4)
        g = VGroup(box, t); g.move_to(pos); g.rotate(angle)
        g.scale(2.2); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(1 / 2.2).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

    def construct(self):
        v = self.values; q = v["quiz"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Prompt Is a Contract", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 1.9", color=TEXT_MUTED, size=30); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: fluent wrong answer ----------
        self.start_beat(beat["B01"])
        head = self.header("Spot the flaw")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.2, drop=2.0)
        user = self.bubble(["What is the average score?",
                            "Analyse my data and tell me",
                            "if the class is doing well."], 1.55, PASTEL_BLUE)
        self.type_lines(user, run_time=1.15)
        reply = self.bubble(["20 students, mean 54.15,",
                             "so most are below a",
                             "pass mark of 60."], -0.75, CORAL, size=27)
        self.type_lines(reply, run_time=1.25)
        tag = self.pill("illustrative claim · synthetic data", GOLD, size=22)
        self.rise_in(tag, [-1.55, -2.5, 0], run_time=0.9, drop=0.8)
        mag = VGroup(Circle(radius=0.42, fill_color=SLATE, fill_opacity=1, stroke_color=GOLD, stroke_width=5),
                     Line([0.3, -0.3, 0], [0.78, -0.78, 0], color=GOLD, stroke_width=7))
        mag.move_to([5.15, 0.9, 0]); mag.set_opacity(0); self.add(mag)
        self.play_t(mag.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(mag.animate.move_to([4.55, -0.55, 0]), run_time=1.8, rate_func=ease_in_out_sine)
        self.hop([mag], run_time=0.6, height=0.16)
        self.play_t(reply[0].animate.set_stroke(color=GOLD, width=4), run_time=1.0, rate_func=smooth)
        self.play_t(mag.animate.move_to([5.35, 1.35, 0]), run_time=1.8, rate_func=ease_in_out_sine)
        self.hook = VGroup(head, win, user, reply, tag, mag)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook, run_time=0.9)
        head = self.header("Pause. Guess first.", color=GOLD)
        choices = []
        specs = [("Count first", CYAN), ("Recompute", PASTEL_GREEN), ("Another tool", PASTEL_PURPLE)]
        for i, (name, col) in enumerate(specs):
            x = -4.2 + 4.2 * i
            card = RoundedRectangle(corner_radius=0.3, width=3.5, height=2.9,
                                    fill_color=SURFACE, fill_opacity=0.8,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.35, 0])
            lab = self.label(name, color=TEXT_LIGHT, size=32); lab.move_to([x, -0.72, 0])
            if i == 0:
                icon = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.52, height=0.52,
                                fill_color=col, fill_opacity=0.9, stroke_width=0).move_to(
                                [x - 0.62 + 0.62 * (k % 3), 1.05 - 0.62 * (k // 3), 0])
                                for k in range(6)])
            elif i == 1:
                icon = VGroup(RoundedRectangle(corner_radius=0.12, width=1.15, height=1.5,
                              fill_color=SURFACE2, fill_opacity=1, stroke_color=col, stroke_width=3),
                              *[Dot(radius=0.09, color=col).move_to(
                                [x - 0.3 + 0.3 * (k % 3), 0.95 - 0.34 * (k // 3), 0]) for k in range(6)])
                icon[0].move_to([x, 0.85, 0])
            else:
                icon = VGroup(*[RoundedRectangle(corner_radius=0.15, width=1.25, height=0.95,
                                fill_color=SURFACE2, fill_opacity=1, stroke_color=col,
                                stroke_width=3).move_to([x - 0.55 + 1.1 * k, 0.85 + 0.25 * k, 0])
                                for k in range(2)])
            grp = VGroup(card, icon, lab); choices.append(grp)
            self.rise_in(grp, [x, 0.35, 0], run_time=1.0, drop=2.4)
        qtok = VGroup(Circle(radius=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=38))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([-4.2, -2.15, 0]); self.add(qtok)
        for x in (0, 4.2, -4.2):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -2.15, 0.0]), angle=-0.45)
            self.play_t(MoveAlongPath(qtok, path), run_time=2.2, rate_func=ease_in_out_sine)
        self.predict = VGroup(head, *choices, qtok)
        self.end_beat()

        # ---------- B03 contract typed clause by clause ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict, run_time=0.9)
        head = self.header("Rewind: sign the contract first")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.1, drop=2.0)
        clauses = [
            (["1. Use only the attached file;", "   report rows, columns, missing."], "1 · file + counts"),
            (["2. Show code or formula", "   for every number."], "2 · workings"),
            (["3. Separate results,", "   interpretation, assumptions."], "3 · separate claims"),
            (["4. No invented thresholds,", "   sources, figures, causes."], "4 · nothing invented"),
            (["5. End with three checks", "   a human should perform."], "5 · human checks"),
        ]
        bubbles, pills, visible = [], [], []
        slots = [1.7, 0.2, -1.3]
        for lines, sign in clauses:
            if len(visible) == 3:
                old = visible.pop(0)
                self.play_t(old.animate.set_opacity(0).shift(UP * 0.7),
                            *[b.animate.shift(UP * 1.5) for b in visible],
                            run_time=0.85, rate_func=ease_in_out_sine)
                self.remove(old)
            bub = self.bubble(lines, slots[len(visible)], PASTEL_BLUE, size=23)
            self.type_lines(bub, run_time=0.95)
            bubbles.append(bub); visible.append(bub)
            p = self.pill(sign, GOLD, size=20, width=3.15)
            self.rise_in(p, [5.0, 2.15 - 1.02 * len(pills), 0], run_time=0.75, drop=0.7)
            pills.append(p)
        self.play_t(*[b.animate.set_opacity(1) for b in visible], run_time=0.7, rate_func=smooth)
        seal = self.seal_icon(0.5); seal.move_to([5.0, -2.65, 0])
        seal.set_opacity(0); self.add(seal)
        self.play_t(seal.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.hop([seal], run_time=0.55, height=0.14)
        self.contract_stage = VGroup(head, win, *bubbles, *pills, seal)
        self.end_beat()

        # ---------- B04 specific request ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.contract_stage, run_time=0.9)
        head = self.header("Then make the request concrete")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.1, drop=2.0)
        req = [
            (["File: w01_quiz_synthetic.csv", "(synthetic teaching data)"], "DATA"),
            (["20 rows · 3 columns", "quiz_score: blank = missing"], "TASK"),
            (["below 60 — a threshold", "supplied by me, openly"], "OUTPUT"),
            (["diagnostics first;", "state every denominator"], "CHECKS"),
        ]
        bubbles, pills, visible = [], [], []
        slots = [1.7, 0.2, -1.3]
        for lines, sign in req:
            if len(visible) == 3:
                old = visible.pop(0)
                self.play_t(old.animate.set_opacity(0).shift(UP * 0.7),
                            *[b.animate.shift(UP * 1.5) for b in visible],
                            run_time=0.85, rate_func=ease_in_out_sine)
                self.remove(old)
            bub = self.bubble(lines, slots[len(visible)], PASTEL_PURPLE, size=24)
            self.type_lines(bub, run_time=1.05)
            bubbles.append(bub); visible.append(bub)
            p = self.pill(sign, CYAN, size=24, width=2.5)
            self.rise_in(p, [5.15, 1.95 - 1.25 * len(pills), 0], run_time=0.8, drop=0.7)
            pills.append(p)
        self.hop(pills, run_time=0.45, height=0.12)
        self.request_stage = VGroup(head, win, *bubbles, *pills)
        self.end_beat()

        # ---------- B05 response streams (verbatim diagnostics) ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.request_stage, run_time=0.9)
        head = self.header("The reply streams in")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.1, drop=2.0)
        diag = self.bubble(["rows in file: 20  columns: 3",
                            "missing quiz_score: 2",
                            "valid n: 18"], 1.6, PASTEL_GREEN, size=25)
        self.type_lines(diag, run_time=1.15)
        ring = RoundedRectangle(corner_radius=0.3, width=diag.width + 0.35,
                                height=diag.height + 0.3, fill_opacity=0,
                                stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to(diag.get_center())
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        diag_lab = self.pill("diagnostics first", PASTEL_GREEN, size=21, width=3.0)
        self.rise_in(diag_lab, [4.95, 1.55, 0], run_time=0.85, drop=0.7)
        res = self.bubble(["sum of recorded scores: 1083",
                           "mean: 60.17   median: 61",
                           "below 60: 8 of 18"], -0.35, CYAN, size=25)
        self.type_lines(res, run_time=1.15)
        wrong = self.bubble(["WRONG blanks-as-zero mean: 54.15"], -1.95, CORAL, size=24)
        self.type_lines(wrong, run_time=1.2)
        self.play_t(wrong[0].animate.set_stroke(color=GOLD, width=4), run_time=0.9, rate_func=smooth)
        fp = self.pill("keep this fingerprint", GOLD, size=21, width=3.3)
        self.rise_in(fp, [4.95, -0.9, 0], run_time=0.85, drop=0.7)
        self.play_t(ring.animate.scale(1.05), run_time=1.1, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.05), run_time=1.1, rate_func=ease_in_out_sine)
        self.hop([diag, res], run_time=0.5, height=0.1)
        self.hop([fp, diag_lab], run_time=0.5, height=0.12)
        self.reply_stage = VGroup(head, win, diag, ring, diag_lab, res, wrong, fp)
        self.end_beat()

        # ---------- B06 C: Count ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.reply_stage, run_time=0.9)
        head = self.header("C — Count what arrived")
        rail = self.cross_rail(0)
        tiles = []
        scores_iter = iter(q["scores"])
        for i in range(20):
            x = -5.9 + 1.0 * (i % 10); y = 1.35 - 1.25 * (i // 10)
            blank = (i + 1) in q["blank_ids"]
            box = RoundedRectangle(corner_radius=0.14, width=0.88, height=1.0,
                                   fill_color=SURFACE2 if not blank else SLATE,
                                   fill_opacity=0.95 if not blank else 0.4,
                                   stroke_color=CORAL if blank else CYAN,
                                   stroke_width=3 if blank else 2)
            box.move_to([x, y, 0])
            txt = self.label("blank" if blank else str(int(next(scores_iter))),
                             color=CORAL if blank else TEXT_LIGHT, size=19 if blank else 30)
            txt.move_to([x, y, 0])
            tiles.append(VGroup(box, txt))
        for row in (tiles[:10], tiles[10:]):
            for t in row:
                t.shift(DOWN * 2.6); t.set_opacity(0); self.add(t)
            self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.6) for t in row],
                                    lag_ratio=0.1), run_time=2.2, rate_func=ease_out_cubic)
        blanks = [tiles[i] for i in range(20) if (i + 1) in q["blank_ids"]]
        self.play_t(blanks[0].animate.move_to([-2.3, -1.45, 0]),
                    blanks[1].animate.move_to([-1.1, -1.45, 0]),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.hop(blanks, run_time=0.55, height=0.14)
        eq = self.math(r"20\ \text{rows}\;-\;2\ \text{blank}\;=\;n=18",
                       color=PASTEL_GREEN, scale=1.0)
        self.slide_in(eq, [-1.7, -2.6, 0], run_time=1.1)
        self.play_t(eq.animate.scale(1.12), run_time=1.2, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.scale(1 / 1.12), run_time=1.2, rate_func=ease_in_out_sine)
        self.count_stage = VGroup(head, rail, *tiles, eq)
        self.end_beat()

        # ---------- B07 R: Recompute ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.count_stage, run_time=0.9)
        head = self.header("R — Recompute it yourself")
        rail = self.cross_rail(1)
        good = self.math(r"\frac{1083}{18}=60.17", color=PASTEL_GREEN, scale=1.35)
        self.rise_in(good, [-2.6, 1.82, 0], run_time=1.3, drop=1.4)
        good_lab = self.label("recorded scores only", color=PASTEL_GREEN, size=28)
        self.slide_in(good_lab, [-2.6, 0.82, 0], run_time=0.9)
        bad = self.math(r"\frac{1083}{20}=54.15", color=CORAL, scale=1.35)
        self.rise_in(bad, [-2.6, -0.28, 0], run_time=1.3, drop=1.4)
        bad_lab = self.label("blanks silently became zeroes", color=CORAL, size=28)
        self.slide_in(bad_lab, [-2.6, -1.28, 0], run_time=0.9)
        ring = Ellipse(width=1.85, height=1.0, fill_color=SLATE, fill_opacity=0, stroke_color=GOLD, stroke_width=4)
        ring.move_to([-1.4, -0.28, 0])
        self.play_t(Create(ring), run_time=1.2, rate_func=smooth)
        self.play_t(ring.animate.scale(1.06), run_time=1.1, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.06), run_time=1.1, rate_func=ease_in_out_sine)
        smuggled = self.pill("two zeroes smuggled in", CORAL, size=22, width=3.6)
        self.rise_in(smuggled, [-2.6, -2.15, 0], run_time=0.85, drop=0.6)
        self.hop([bad, good], run_time=0.55, height=0.12)
        h1 = self.stamp("H1", CORAL, [2.55, -1.7, 0])
        self.hop([h1], run_time=0.55, height=0.14)
        self.hop([good], run_time=0.55, height=0.14)
        self.recompute_stage = VGroup(head, rail, good, good_lab, bad, bad_lab, ring, smuggled, h1)
        self.end_beat()

        # ---------- B08 O + principles ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.recompute_stage, run_time=0.9)
        head = self.header("O — agreement is not proof")
        rail = self.cross_rail(2)
        twins = []
        for i in range(2):
            x = -4.3 + 3.6 * i
            win = RoundedRectangle(corner_radius=0.25, width=3.2, height=2.0,
                                   fill_color=SURFACE, fill_opacity=0.8,
                                   stroke_color=PASTEL_PURPLE, stroke_width=3)
            win.move_to([x, 1.15, 0])
            val = self.math("54.15", color=CORAL, scale=1.25); val.move_to([x, 1.15, 0])
            grp = VGroup(win, val); twins.append(grp)
            self.rise_in(grp, [x, 1.15, 0], run_time=1.0, drop=1.8)
        neq = self.math(r"\text{agree}\;\neq\;\text{true}", color=GOLD, scale=1.05)
        self.slide_in(neq, [-2.5, -0.35, 0], run_time=1.0)
        self.hop(twins, run_time=0.5, height=0.13)
        self.fade_out(*twins, neq, head, rail, run_time=0.8)
        rail = self.cross_rail(3)
        head2 = self.header("S — principles: count the dots", color=PASTEL_GREEN)
        # number line 30..85 mapped to x -5.9..2.9
        def X(s):
            return -5.9 + (s - 30) * 8.8 / 55
        axis = Line([X(30), -1.55, 0], [X(85), -1.55, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(axis), run_time=1.0, rate_func=smooth)
        thresh = DashedLine([X(60), 1.55, 0], [X(60), -1.55, 0], color=GOLD,
                            stroke_width=4, dash_length=0.16)
        self.play_t(Create(thresh), run_time=1.0, rate_func=smooth)
        tlab = self.math("60", color=GOLD, scale=0.95); tlab.move_to([X(60), 1.9, 0])
        tlab.set_opacity(0); self.add(tlab)
        self.play_t(tlab.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        seen = {}
        dots = []
        for s in q["scores"]:
            k = seen.get(s, 0); seen[s] = k + 1
            d = Dot(radius=0.17, color=CORAL if s < 60 else PASTEL_GREEN)
            d.move_to([X(s), -1.05 + 0.42 * k, 0]); dots.append(d)
        for d in dots:
            d.shift(UP * 3.2); d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(DOWN * 3.2) for d in dots],
                                lag_ratio=0.07), run_time=3.0, rate_func=ease_out_bounce)
        below = self.label("8 below", color=CORAL, size=32); self.slide_in(below, [X(48), 0.75, 0], run_time=0.9)
        above = self.label("10 at or above", color=PASTEL_GREEN, size=32)
        self.slide_in(above, [X(72), 0.75, 0], run_time=0.9)
        most = self.label("“most” — false", color=GOLD, size=34)
        self.slide_in(most, [-1.5, -2.55, 0], run_time=0.9)
        self.hop([below, above], run_time=0.5, height=0.12)
        self.principles_stage = VGroup(head2, rail, axis, thresh, tlab, *dots, below, above, most)
        self.end_beat()

        # ---------- B09 S: sources and scope ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.principles_stage, run_time=0.9)
        head = self.header("S — sources and scope")
        rail = self.cross_rail(4)
        claim = self.bubble(["20 students, mean 54.15,",
                             "so most are below a",
                             "pass mark of 60."], 1.55, CORAL, size=27)
        self.type_lines(claim, run_time=1.15)
        ring = Circle(radius=0.62, color=GOLD, stroke_width=4)
        ring.move_to([-3.05, 0.51, 0])
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        self.play_t(ring.animate.scale(1.15), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.15), run_time=1.0, rate_func=ease_in_out_sine)
        src = self.pill("in the file?  no", CORAL, size=23, width=3.2)
        self.rise_in(src, [-4.35, -1.0, 0], run_time=0.85, drop=0.7)
        src2 = self.pill("in my prompt?  no", CORAL, size=23, width=3.4)
        self.rise_in(src2, [-0.75, -1.0, 0], run_time=0.85, drop=0.7)
        clause = self.pill("clause 4 breached · H5", GOLD, size=23, width=3.9)
        self.rise_in(clause, [-2.55, -1.85, 0], run_time=0.85, drop=0.7)
        self.hop([src, src2, clause], run_time=0.45, height=0.11)
        scope = self.pill("synthetic rows ≠ real learners", CYAN, size=23, width=4.6)
        self.rise_in(scope, [-2.55, -2.65, 0], run_time=0.85, drop=0.7)
        cross = VGroup(Line(claim.get_corner(UL), claim.get_corner(DR), color=CORAL, stroke_width=6),
                       Line(claim.get_corner(UR), claim.get_corner(DL), color=CORAL, stroke_width=6))
        self.play_t(Create(cross), run_time=1.3, rate_func=smooth)
        self.fade_out(claim, cross, ring, run_time=0.9)
        kept = self.math(r"60.17\ \text{on}\ n=18", color=PASTEL_GREEN, scale=1.35)
        self.rise_in(kept, [-2.55, 1.15, 0], run_time=1.2, drop=1.5)
        kept_lab = self.label("keep only what survived", color=PASTEL_GREEN, size=30)
        self.slide_in(kept_lab, [-2.55, 0.15, 0], run_time=0.9)
        self.hop([kept], run_time=0.55, height=0.14)
        seal = self.seal_icon(0.45)
        self.rise_in(seal, [0.6, 1.15, 0], run_time=0.9, drop=1.0)
        self.hop([seal], run_time=0.55, height=0.14)
        self.scope_stage = VGroup(head, rail, src, src2, clause, scope, kept, kept_lab, seal)
        self.end_beat()

        # ---------- B10 log ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.scope_stage, run_time=0.9)
        head = self.header("Log it: evidence, not memory")
        card = RoundedRectangle(corner_radius=0.3, width=9.2, height=5.3,
                                fill_color=SURFACE, fill_opacity=0.75,
                                stroke_color=CYAN, stroke_width=3)
        card.move_to([-1.6, -0.25, 0])
        self.rise_in(card, [-1.6, -0.25, 0], run_time=1.1, drop=1.8)
        fields = [("Date / tool", "recorded"), ("File / n", "synthetic · n = 18"),
                  ("Prompt", "contract + request"), ("Output", "copied, not tidied"),
                  ("Checks", "C.R.O.S.S. · H1, H5"), ("Decision", "rejected → corrected")]
        rows = []
        for i, (k, val) in enumerate(fields):
            y = 1.85 - 0.78 * i
            kt = self.label(k, color=CYAN, size=27); kt.move_to([-5.55 + kt.width / 2, y, 0])
            vt = self.label(val, color=TEXT_LIGHT, size=27); vt.move_to([-2.7 + vt.width / 2, y, 0])
            rule = Line([-5.8, y - 0.36, 0], [2.6, y - 0.36, 0], color=SURFACE2, stroke_width=2)
            grp = VGroup(kt, vt, rule); rows.append(grp)
            grp.shift(RIGHT * 1.6); grp.set_opacity(0); self.add(grp)
            self.play_t(grp.animate.set_opacity(1).shift(LEFT * 1.6),
                        run_time=1.05, rate_func=ease_out_cubic)
            self.hop([grp], run_time=0.35, height=0.06)
        stamp = self.stamp("REJECTED", CORAL, [4.95, 1.15, 0])
        quot = self.math(r"60.17\ \text{on}\ n=18", color=PASTEL_GREEN, scale=1.1)
        self.rise_in(quot, [4.95, -0.55, 0], run_time=1.0, drop=1.0)
        qlab = self.label("now quotable", color=PASTEL_GREEN, size=28)
        self.slide_in(qlab, [4.95, -1.5, 0], run_time=0.85)
        self.hop([quot], run_time=0.55, height=0.13)
        self.log_stage = VGroup(head, card, *rows, stamp, quot, qlab)
        self.end_beat()

        # ---------- B11 clinic variant, unanswered ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.log_stage, run_time=0.9)
        head = self.header("Your turn — unanswered", color=GOLD)
        tiles = []
        for i in range(12):
            x = -5.3 + 1.02 * (i % 6); y = 1.55 - 1.2 * (i // 6)
            blank = i in (4, 9)
            box = RoundedRectangle(corner_radius=0.14, width=0.9, height=0.95,
                                   fill_color=SLATE if blank else SURFACE2,
                                   fill_opacity=0.45 if blank else 0.95,
                                   stroke_color=CORAL if blank else CYAN, stroke_width=3)
            box.move_to([x, y, 0])
            txt = self.label("blank" if blank else "BP", color=CORAL if blank else TEXT_LIGHT,
                             size=19 if blank else 26)
            txt.move_to([x, y, 0]); tiles.append(VGroup(box, txt))
        for t in tiles:
            t.shift(DOWN * 2.4); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.4) for t in tiles],
                                lag_ratio=0.08), run_time=2.6, rate_func=ease_out_cubic)
        blanks = [tiles[4], tiles[9]]
        self.hop(blanks, run_time=0.55, height=0.16)
        claim = self.bubble(["12 patients, mean 109.17 mmHg,",
                             "below the healthy threshold",
                             "of 120 — controlled."], -0.75, CORAL, size=24)
        self.type_lines(claim, run_time=1.15)
        ring = RoundedRectangle(corner_radius=0.3, width=claim.width + 0.35,
                                height=claim.height + 0.3, fill_opacity=0,
                                stroke_color=GOLD, stroke_width=4)
        ring.move_to(claim.get_center())
        self.play_t(Create(ring), run_time=1.1, rate_func=smooth)
        self.play_t(ring.animate.scale(1.04), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.04), run_time=1.0, rate_func=ease_in_out_sine)
        tag = self.pill("synthetic · illustrative", GOLD, size=21, width=4.05)
        self.rise_in(tag, [4.85, 1.85, 0], run_time=0.85, drop=0.7)
        qs = []
        for i, name in enumerate(("denominator?", "whose threshold?", "what decision?")):
            p = self.pill(name, GOLD, size=23, width=3.4)
            self.rise_in(p, [4.85, 0.75 - 1.05 * i, 0], run_time=0.85, drop=0.7)
            qs.append(p)
        self.hop(qs, run_time=0.5, height=0.13)
        audit = self.label("Audit it before believing it.", color=TEXT_LIGHT, size=32)
        self.slide_in(audit, [-1.6, -2.6, 0], run_time=1.0)
        self.clinic_stage = VGroup(head, *tiles, claim, ring, tag, *qs, audit)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.clinic_stage, run_time=0.9)
        seal = self.seal_icon(0.62)
        self.rise_in(seal, [0, 2.15, 0], run_time=1.1, drop=1.6)
        take = self.label("Specify. Expose. Verify. Log.", color=TEXT_LIGHT, size=46)
        self.slide_in(take, [0, 0.85, 0], run_time=1.2)
        sub = self.label("Fluency is decoration; checkability is the result.",
                         color=TEXT_MUTED, size=33)
        self.slide_in(sub, [0, -0.05, 0], run_time=1.1)
        rule = Line([-3.1, 0.42, 0], [3.1, 0.42, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        grp = VGroup(seal, take, sub, rule)
        self.play_t(grp.animate.shift(UP * 0.13), run_time=1.7, rate_func=ease_in_out_sine)
        self.play_t(grp.animate.shift(DOWN * 0.13), run_time=1.7, rate_func=ease_in_out_sine)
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
