import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)

# Rebuild-full (pilot v5 workflow/concept): simulated generic chat/import/code
# interface, kinetic table checks, C.R.O.S.S. verification. Deck-faithful.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"

class T2_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01": 1.38, "B02": 1.36, "B03": 1.3, "B04": 1.24, "B05": 1.22,
                   "B06": 1.42, "B07": 1.36, "B08": 1.0, "B09": 1.12, "B10": 1.35,
                   "B11": 1.02}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.9):
        # No latex binary on this VM after restart: render equations as serif
        # text with proper symbols (x-bar, minus, fraction slash), no MathTex.
        plain = {
            r"30.5\quad 1.85\quad -99": "30.5    1.85    \u221299",
            r"\bar x = 45.45": "x\u0304 = 45.45",
            r"40.63": "40.63",
            r"\text{shift}=\frac{k\,(c-\bar x)}{n+k}=\frac{2\,(-99-45.45)}{60}=-4.81":
                "shift = k(c \u2212 x\u0304)/(n + k) = 2(\u221299 \u2212 45.45)/60 = \u22124.81",
            r"60\ \text{rows}\;-\;2\ \text{codes}\;=\;n=58":
                "60 rows \u2212 2 codes = n = 58",
            r"\frac{2636}{58}=45.45": "2636 \u2044 58 = 45.45",
            r"45.45": "45.45",
            r"45.45\ \text{on}\ n=58": "45.45 on n = 58",
            r"6.91\ \text{h on}\ n=56": "6.91 h on n = 56",
            r"6.45\ \text{h on}\ n=60": "6.45 h on n = 60",
            r"45.45\ \text{min on}\ n=58": "45.45 min on n = 58",
        }.get(tex, tex)
        return self.label(plain, color=color, size=int(38 * scale))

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

    def window(self, title, width=9.7, height=5.7, pos=(-1.55, -0.05), color=CYAN):
        win = RoundedRectangle(corner_radius=0.3, width=width, height=height,
                               fill_color=SURFACE, fill_opacity=0.55,
                               stroke_color=color, stroke_width=3)
        win.move_to([pos[0], pos[1], 0])
        top = pos[1] + height / 2
        bar = Line([pos[0] - width / 2 + 0.25, top - 0.55, 0],
                   [pos[0] + width / 2 - 0.25, top - 0.55, 0], color=color, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to(
            [pos[0] - width / 2 + 0.45 + 0.38 * i, top - 0.28, 0])
            for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        ttl = self.mono(title, color=TEXT_MUTED, size=22)
        ttl.move_to([pos[0] - width / 2 + 1.55 + ttl.width / 2, top - 0.28, 0])
        return VGroup(win, bar, dots, ttl)

    def bubble(self, lines, y, color, align_x=-5.95, size=25):
        texts = VGroup()
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=TEXT_LIGHT, size=size)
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

    def seal_icon(self, radius=0.5):
        ring = Circle(radius=radius, fill_color=SLATE, fill_opacity=1,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * radius, 0, 0], [-0.15 * radius, -0.45 * radius, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * radius, -0.45 * radius, 0], [0.6 * radius, 0.5 * radius, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        return VGroup(ring, tick)

    def stamp(self, text, color, pos, angle=-0.16, size=38):
        t = self.label(text, color=color, size=size)
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=0.9,
                               fill_opacity=0, stroke_color=color, stroke_width=4)
        g = VGroup(box, t); g.move_to(pos); g.rotate(angle)
        g.scale(2.2); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(1 / 2.2).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

    def cross_rail(self, current):
        letters = ["C", "R", "O", "S", "S"]
        names = ["Count", "Recompute", "Other tools", "Principles", "Sources/scope"]
        g = VGroup()
        for i, ch in enumerate(letters):
            col = GOLD if i == current else TEXT_MUTED
            circ = Circle(radius=0.32, fill_color=SURFACE, fill_opacity=1,
                          stroke_color=col, stroke_width=3 if i == current else 2)
            circ.move_to([5.9, 2.3 - 1.0 * i, 0])
            lt = self.label(ch, color=col, size=30)
            lt.move_to(circ.get_center())
            g.add(VGroup(circ, lt))
        nm = self.label(names[current], color=GOLD, size=24)
        nm.move_to([5.4 - nm.width / 2, 2.3 - 1.0 * current, 0])
        g.add(nm)
        g.set_opacity(0); self.add(g)
        self.play_t(g.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.hop([g[current]], run_time=0.55, height=0.14)
        return g

    def cell_grid(self, cx, cy, width=3.6, height=4.5, problems=None):
        """60x6 table as column bands + row stripes (fast); problem cells separate."""
        problems = problems or {}
        cw, ch = width / 6, height / 60
        parts = VGroup()
        for cidx in range(6):
            band = Rectangle(width=cw - 0.04, height=height,
                             fill_color=PASTEL_BLUE,
                             fill_opacity=0.13 if cidx % 2 == 0 else 0.22,
                             stroke_width=0)
            band.move_to([cx - width / 2 + cw * (cidx + 0.5), cy, 0])
            parts.add(band)
        for r in range(0, 61, 5):
            y = cy + height / 2 - ch * r
            parts.add(Line([cx - width / 2, y, 0], [cx + width / 2, y, 0],
                           color=TEXT_MUTED, stroke_width=1).set_opacity(0.35))
        prob = {}
        for (row, cidx), col in problems.items():
            cell = Rectangle(width=cw - 0.05, height=max(ch * 2.2, 0.14),
                             fill_color=col, fill_opacity=0.95, stroke_width=0)
            cell.move_to([cx - width / 2 + cw * (cidx + 0.5),
                           cy + height / 2 - ch * (row - 0.5), 0])
            parts.add(cell); prob[(row, cidx)] = cell
        frame = RoundedRectangle(corner_radius=0.18, width=width + 0.35,
                                 height=height + 0.35, fill_opacity=0,
                                 stroke_color=CYAN, stroke_width=3)
        frame.move_to([cx, cy, 0])
        return VGroup(frame, parts), prob

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        prob_map = {}
        for p in v["counts"]["problems"]:
            col = 3 if p["col"] == "sleep_hours" else 4
            prob_map[(p["row"], col)] = GOLD if p["kind"] == "blank" else CORAL

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Import Is a Claim", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.2 · Importing and checking", color=TEXT_MUTED, size=30); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: fluent wrong claim ----------
        self.start_beat(beat["B01"])
        head = self.header("Spot the trap")
        win = self.window("generic chat · simulated", width=10.8, pos=(-1.2, -0.05))
        self.rise_in(win, [-1.2, -0.05, 0], run_time=1.2, drop=2.0)
        user = self.bubble(["What is the average commute?",
                            "Analyse my data."], 1.55, PASTEL_BLUE)
        self.type_lines(user, run_time=1.05)
        reply = self.bubble(["n = 60. Mean commute",
                             "40.63 min, mean sleep 6.91 h.",
                             "Students commute about 41 min."], -0.75, CORAL, size=24)
        self.type_lines(reply, run_time=1.15)
        tag = self.pill("illustrative claim · synthetic data", GOLD, size=22)
        self.rise_in(tag, [-1.2, -2.55, 0], run_time=0.9, drop=0.8)
        mag = VGroup(Circle(radius=0.42, fill_color=SLATE, fill_opacity=1, stroke_color=GOLD, stroke_width=5),
                     Line([0.3, -0.3, 0], [0.78, -0.78, 0], color=GOLD, stroke_width=7))
        mag.move_to([5.3, 1.1, 0]); mag.set_opacity(0); self.add(mag)
        self.play_t(mag.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(mag.animate.move_to([2.6, -0.55, 0]), run_time=1.7, rate_func=ease_in_out_sine)
        self.hop([mag], run_time=0.6, height=0.16)
        self.play_t(reply[0].animate.set_stroke(color=GOLD, width=4), run_time=0.9, rate_func=smooth)
        self.play_t(mag.animate.move_to([5.3, 1.5, 0]), run_time=1.5, rate_func=ease_in_out_sine)
        self.hook = VGroup(head, win, user, reply, tag, mag)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook, run_time=0.9)
        head = self.header("Pause. Commit first.", color=GOLD)
        choices = []
        specs = [("Recount rows", CYAN), ("Inspect types", PASTEL_GREEN), ("Trust digits", CORAL)]
        for i, (name, col) in enumerate(specs):
            x = -4.2 + 4.2 * i
            card = RoundedRectangle(corner_radius=0.3, width=3.5, height=2.9,
                                    fill_color=SURFACE, fill_opacity=0.8,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.35, 0])
            lab = self.label(name, color=TEXT_LIGHT, size=32); lab.move_to([x, -0.72, 0])
            if i == 0:
                icon = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.5, height=0.34,
                                fill_color=col, fill_opacity=0.85, stroke_width=0).move_to(
                                [x - 0.62 + 0.62 * (k % 3), 1.15 - 0.5 * (k // 3), 0])
                                for k in range(9)])
            elif i == 1:
                icon = VGroup(*[self.pill(t, col, size=21, width=1.7).move_to(
                                [x - 0.75 + 1.5 * (k % 2), 1.1 - 0.8 * (k // 2), 0])
                                for k, t in enumerate(("text", "int", "label", "hours"))])
            else:
                icon = self.label("30.5 · 1.85 · \u221299", color=col, size=27)
                icon.move_to([x, 0.9, 0])
            grp = VGroup(card, icon, lab); choices.append(grp)
            self.rise_in(grp, [x, 0.35, 0], run_time=1.0, drop=2.4)
        qtok = VGroup(Circle(radius=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=38))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([-4.2, -2.15, 0]); self.add(qtok)
        for x in (0, 4.2, -4.2):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -2.15, 0.0]), angle=-0.45)
            self.play_t(MoveAlongPath(qtok, path), run_time=1.9, rate_func=ease_in_out_sine)
        self.predict = VGroup(head, *choices, qtok)
        self.end_beat()

        # ---------- B03 count the rectangle ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict, run_time=0.9)
        head = self.header("First, count what arrived")
        win = self.window("generic import · simulated", width=7.6, height=5.7, pos=(-2.9, -0.05))
        self.rise_in(win, [-2.9, -0.05, 0], run_time=1.1, drop=2.0)
        code = self.bubble(['raw = pd.read_csv(',
                            '  "data/w02_survey_synthetic.csv")',
                            '# diagnostics before summaries'],
                           1.6, PASTEL_BLUE, align_x=-6.55, size=16)
        self.type_lines(code, run_time=0.95)
        grid, _ = self.cell_grid(4.55, -0.25, width=3.3, height=4.5)
        grid.set_opacity(0); self.add(grid)
        self.play_t(grid.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        hdr = self.pill("header: 6 names", GOLD, size=21, width=2.9)
        self.rise_in(hdr, [4.55, 2.45, 0], run_time=0.8, drop=0.7)
        self.play_t(hdr.animate.shift(UP * 0.35), run_time=0.9, rate_func=ease_out_cubic)
        self.hop([hdr], run_time=0.5, height=0.12)
        out = self.bubble(["dims rows x cols: 60 x 6",
                           "unique/duplicated ids: 60 0"],
                          -0.55, PASTEL_GREEN, align_x=-6.55, size=18)
        self.type_lines(out, run_time=1.0)
        ring = RoundedRectangle(corner_radius=0.3, width=out.width + 0.3,
                                height=out.height + 0.3, fill_opacity=0,
                                stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to(out.get_center())
        self.play_t(Create(ring), run_time=1.0, rate_func=smooth)
        pills = []
        for i, (txt, col) in enumerate((("61 lines", GOLD), ("60 × 6 = 360 cells", CYAN),
                                        ("60 ids · 0 repeated", PASTEL_GREEN))):
            p = self.pill(txt, col, size=21, width=3.1)
            self.rise_in(p, [-4.55 + 0.0, -1.95 - 0.0 * i, 0] if i == 0 else
                         [4.55, -2.85, 0] if i == 1 else [-1.35, -1.95, 0],
                         run_time=0.8, drop=0.7)
            pills.append(p)
        scan = Line([3.05, 2.0, 0], [3.05, -2.5, 0], color=GOLD, stroke_width=5)
        scan.set_opacity(0); self.add(scan)
        self.play_t(scan.animate.set_opacity(0.9), run_time=0.5, rate_func=smooth)
        self.play_t(scan.animate.move_to([6.05, -0.25, 0]), run_time=1.8, rate_func=ease_in_out_sine)
        self.fade_out(scan, run_time=0.5)
        seal = self.seal_icon(0.42); self.rise_in(seal, [1.15, 1.55, 0], run_time=0.85, drop=1.0)
        self.hop([seal, grid], run_time=0.5, height=0.1)
        self.count_stage = VGroup(head, win, code, grid, hdr, out, ring, *pills, seal)
        self.end_beat()

        # ---------- B04 hunt problem cells ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.count_stage, run_time=0.9)
        head = self.header("Now scan inside the rectangle")
        grid, prob = self.cell_grid(-3.1, -0.2, width=4.2, height=4.6, problems=prob_map)
        grid.set_opacity(0); self.add(grid)
        self.play_t(grid.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        col_lab = VGroup(self.mono("sleep", color=GOLD, size=22),
                         self.mono("commute", color=CORAL, size=22))
        col_lab[0].move_to([-3.1 - 2.1 + 0.7 * 3.5 - 0.42, 2.48, 0])
        col_lab[1].move_to([-3.1 - 2.1 + 0.7 * 4.5 + 0.62, 2.48, 0])
        col_lab.set_opacity(0); self.add(col_lab)
        self.play_t(col_lab.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        scan = Line([-5.2, 2.1, 0], [-1.0, 2.1, 0], color=GOLD, stroke_width=5)
        self.add(scan)
        self.play_t(scan.animate.move_to([-3.1, -2.5, 0]), run_time=2.2, rate_func=ease_in_out_sine)
        self.fade_out(scan, run_time=0.5)
        order = [(5, 3), (18, 3), (23, 3), (34, 3), (10, 4), (42, 4)]
        tags = [("blank", GOLD), ("blank", GOLD), ("unknown", CORAL),
                ("blank", GOLD), ("-99", CORAL), ("-99", CORAL)]
        tag_mobs = []
        for (key, (txt, col)) in zip(order, tags):
            cell = prob[key]
            self.play_t(cell.animate.scale(2.6), run_time=0.55, rate_func=ease_out_cubic)
            self.play_t(cell.animate.scale(1 / 1.7), run_time=0.5, rate_func=ease_in_out_sine)
            t = self.pill(txt, col, size=20, width=1.55)
            self.rise_in(t, [0.35 + 1.75 * (len(tag_mobs) % 3),
                             1.85 - 0.85 * (len(tag_mobs) // 3), 0],
                         run_time=0.65, drop=0.6)
            tag_mobs.append(t)
        six = self.pill("6 problem cells of 360", CORAL, size=23, width=3.9)
        self.rise_in(six, [2.1, 0.05, 0], run_time=0.85, drop=0.7)
        npills = []
        for i, (txt, col) in enumerate((("sleep n = 56", GOLD), ("commute n = 58", CORAL),
                                        ("both n = 54", PASTEL_PURPLE))):
            p = self.pill(txt, col, size=23, width=3.3)
            self.rise_in(p, [2.1, -0.95 - 0.85 * i, 0], run_time=0.8, drop=0.7)
            npills.append(p)
        self.hop(npills, run_time=0.45, height=0.11)
        self.hunt_stage = VGroup(head, grid, col_lab, *tag_mobs, six, *npills)
        self.end_beat()

        # ---------- B05 stored types ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.hunt_stage, run_time=0.9)
        head = self.header("Stored types tell on themselves")
        cards = []
        specs = [("sleep_hours", "hours", "text", CORAL, "unknown blocks the mean"),
                 ("commute_min", "minutes", "integer", GOLD, "-99 passes as a journey"),
                 ("id", "identifier", "integer", PASTEL_PURPLE, "mean 30.5 · nobody"),
                 ("year", "ordinal code", "integer", PASTEL_BLUE, "mean 1.85 · no year")]
        for i, (name, intended, stored, col, note) in enumerate(specs):
            x = -4.95 + 3.3 * i
            card = RoundedRectangle(corner_radius=0.28, width=3.0, height=3.9,
                                    fill_color=SURFACE, fill_opacity=0.85,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.15, 0])
            nm = self.mono(name, color=TEXT_LIGHT, size=23); nm.move_to([x, 1.65, 0])
            inten = self.label(intended, color=TEXT_MUTED, size=24); inten.move_to([x, 0.95, 0])
            stor = self.pill(stored, col, size=24, width=2.2); stor.move_to([x, 0.15, 0])
            nt = self.label(note, color=col, size=21); nt.move_to([x, -0.85, 0])
            if nt.width > 2.85:
                nt.scale(2.85 / nt.width)
            grp = VGroup(card, nm, inten, stor, nt); cards.append(grp)
            self.rise_in(grp, [x, 0.15, 0], run_time=0.95, drop=2.2)
        # sleep card flips colour loudly; commute -99 chips hop inside
        self.play_t(cards[0][0].animate.set_stroke(color=CORAL, width=6),
                    cards[0].animate.shift(UP * 0.22), run_time=0.9, rate_func=ease_out_cubic)
        self.play_t(cards[0].animate.shift(DOWN * 0.22), run_time=0.7, rate_func=ease_in_sine)
        chips = VGroup(*[self.pill("-99", CORAL, size=20, width=1.1).move_to(
            [-1.65 - 0.62 + 1.24 * k, -1.45, 0]) for k in range(2)])
        for ch in chips:
            self.rise_in(ch, ch.get_center(), run_time=0.7, drop=0.9)
        self.hop(list(chips), run_time=0.5, height=0.14)
        for i in (2, 3):
            cross = VGroup(
                Line(cards[i].get_corner(UL) + DOWN * 2.6, cards[i].get_corner(DR) + UP * 0.55,
                     color=CORAL, stroke_width=5),
                Line(cards[i].get_corner(UR) + DOWN * 2.6, cards[i].get_corner(DL) + UP * 0.55,
                     color=CORAL, stroke_width=5))
            self.play_t(Create(cross), run_time=0.85, rate_func=smooth)
            cards.append(cross)
        verdict = self.pill("loud text helps · silent digits harm", GOLD, size=23, width=5.6)
        self.rise_in(verdict, [0, -2.6, 0], run_time=0.85, drop=0.7)
        self.hop([verdict], run_time=0.5, height=0.12)
        for card in cards[:4]:
            self.hop([card], run_time=0.55, height=0.15)
        self.play_t(chips.animate.shift(UP * 0.35), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(chips.animate.shift(DOWN * 0.35), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(verdict.animate.scale(1.07), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(verdict.animate.scale(1 / 1.07), run_time=0.9, rate_func=ease_in_out_sine)
        self.types_stage = VGroup(head, *cards, chips, verdict)
        self.end_beat()

        # ---------- B06 declare codes in code ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.types_stage, run_time=0.9)
        head = self.header("Declare every code, explicitly")
        win = self.window("generic code · simulated", width=10.6, height=5.7, pos=(-1.1, -0.05))
        self.rise_in(win, [-1.1, -0.05, 0], run_time=1.1, drop=2.0)
        py = self.bubble(['d = pd.read_csv("w02_survey_synthetic.csv",',
                          '    na_values={"sleep_hours": ["unknown"],',
                          '               "commute_min": [-99]})'],
                         1.65, PASTEL_BLUE, align_x=-6.2, size=17)
        self.type_lines(py, run_time=0.9)
        r = self.bubble(['d <- read.csv("w02_survey_synthetic.csv",',
                         '  na.strings = c("", "NA", "unknown"))',
                         'd$commute_min[d$commute_min == -99] <- NA'],
                        -0.15, PASTEL_PURPLE, align_x=-6.2, size=17)
        self.type_lines(r, run_time=0.9)
        self.fade_out(py, r, run_time=0.8)
        out = self.bubble(["missing by column: [0, 0, 0, 4, 2, 0]",
                           "usable n by column: [60, 60, 60, 56, 58, 60]",
                           "AFTER sleep: [6.91, 7.0, 0.83, 5.2, 9.0]",
                           "AFTER commute: [45.45, 45.5, 20.18, 5.0, 91.0]"],
                          1.65, PASTEL_GREEN, align_x=-6.2, size=17)
        self.type_lines(out, run_time=0.95)
        ring = RoundedRectangle(corner_radius=0.3, width=out.width + 0.3,
                                height=out.height + 0.3, fill_opacity=0,
                                stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to(out.get_center())
        self.play_t(Create(ring), run_time=1.0, rate_func=smooth)
        pills = []
        for i, (txt, col) in enumerate((("sleep 6.91 · n = 56", GOLD),
                                        ("commute 45.45 · n = 58", PASTEL_GREEN))):
            p = self.pill(txt, col, size=23, width=4.3)
            self.rise_in(p, [-3.6 + 4.6 * i, -2.15, 0], run_time=0.85, drop=0.7)
            pills.append(p)
        seal = self.seal_icon(0.45); self.rise_in(seal, [5.55, 1.4, 0], run_time=0.85, drop=1.0)
        self.hop([seal, *pills], run_time=0.5, height=0.12)
        self.code_stage = VGroup(head, win, out, ring, *pills, seal)
        self.end_beat()

        # ---------- B07 sentinel damage formalised ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.code_stage, run_time=0.9)
        head = self.header("Why the centre fell so far")
        def X(val):
            return -6.2 + (val + 115) * 12.4 / 220
        axis = Line([X(-115), -0.9, 0], [X(105), -0.9, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(axis), run_time=1.0, rate_func=smooth)
        ticks = VGroup()
        for val, lab in ((-99, "-99"), (5, "5"), (45, "45"), (91, "91")):
            t = self.label(lab, color=TEXT_MUTED, size=26)
            t.move_to([X(val), -1.45, 0]); ticks.add(t)
        ticks.set_opacity(0); self.add(ticks)
        self.play_t(ticks.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        dots = []
        for i, val in enumerate(v["commute"]["valid"]):
            d = Dot(radius=0.11, color=CYAN)
            d.move_to([X(val), 0.15 + 0.34 * (i % 5), 0]); dots.append(d)
        for d in dots:
            d.shift(UP * 2.6); d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(DOWN * 2.6) for d in dots],
                                lag_ratio=0.02), run_time=2.6, rate_func=ease_out_bounce)
        strip_lab = self.pill("58 genuine commutes · 5 to 91 min", CYAN, size=22, width=5.2)
        self.rise_in(strip_lab, [1.35, 2.66, 0], run_time=0.85, drop=0.7)
        mean_line = DashedLine([X(45.45), 1.95, 0], [X(45.45), -0.9, 0],
                               color=PASTEL_GREEN, stroke_width=4, dash_length=0.16)
        mean_lab = self.math(r"\bar x = 45.45", color=PASTEL_GREEN, scale=0.95)
        mean_lab.move_to([X(45.45) + 1.5, 1.98, 0])
        self.play_t(Create(mean_line), run_time=0.9, rate_func=smooth)
        self.slide_in(mean_lab, [X(45.45) + 1.5, 1.98, 0], run_time=0.85)
        crosses = []
        for k in range(2):
            cr = VGroup(Line([-0.22, -0.22, 0], [0.22, 0.22, 0], color=CORAL, stroke_width=7),
                        Line([-0.22, 0.22, 0], [0.22, -0.22, 0], color=CORAL, stroke_width=7))
            cr.move_to([X(-99), 0.45 + 0.75 * k, 0]); crosses.append(cr)
            cr.shift(RIGHT * 7.5); cr.set_opacity(0); self.add(cr)
            self.play_t(cr.animate.set_opacity(1).shift(LEFT * 7.5),
                        run_time=1.15, rate_func=ease_in_cubic)
        code_lab = self.pill("two codes at -99", CORAL, size=22, width=3.4)
        self.rise_in(code_lab, [X(-99) + 0.4, 1.95, 0], run_time=0.8, drop=0.7)
        wrong_line = DashedLine([X(40.63), 1.95, 0], [X(40.63), -0.9, 0],
                                color=CORAL, stroke_width=4, dash_length=0.16)
        self.play_t(mean_line.animate.move_to([X(40.63), 0.52, 0]),
                    run_time=1.5, rate_func=ease_in_out_sine)
        wrong_lab = self.math(r"40.63", color=CORAL, scale=1.0)
        self.slide_in(wrong_lab, [X(40.63) - 0.95, 2.05, 0], run_time=0.85)
        formula = self.math(
            r"\text{shift}=\frac{k\,(c-\bar x)}{n+k}=\frac{2\,(-99-45.45)}{60}=-4.81",
            color=GOLD, scale=0.76)
        self.rise_in(formula, [0, -2.45, 0], run_time=1.05, drop=1.0)
        self.hop(crosses, run_time=0.5, height=0.13)
        self.damage_stage = VGroup(head, axis, ticks, *dots, strip_lab, mean_line,
                                   mean_lab, *crosses, code_lab, wrong_lab, formula)
        self.end_beat()

        # ---------- B08 C.R.O.S.S. verification ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.damage_stage, run_time=0.9)
        head = self.header("Verify before you quote")
        rail = self.cross_rail(0)
        claim = self.bubble(["n = 60. Mean commute 40.63 min,",
                             "mean sleep 6.91 h."], 1.7, CORAL, align_x=-6.2, size=22)
        self.type_lines(claim, run_time=0.95)
        count_eq = self.math(r"60\ \text{rows}\;-\;2\ \text{codes}\;=\;n=58",
                             color=PASTEL_GREEN, scale=1.0)
        self.slide_in(count_eq, [-2.7, 0.35, 0], run_time=1.0)
        self.fade_out(rail, run_time=0.6)
        rail = self.cross_rail(1)
        frac = self.math(r"\frac{2636}{58}=45.45", color=PASTEL_GREEN, scale=1.3)
        self.rise_in(frac, [-2.7, -0.95, 0], run_time=1.15, drop=1.3)
        self.fade_out(rail, run_time=0.6)
        rail = self.cross_rail(2)
        twins = []
        for i, name in enumerate(("R", "Python")):
            x = -4.6 + 3.4 * i
            win = RoundedRectangle(corner_radius=0.25, width=3.0, height=1.55,
                                   fill_color=SURFACE, fill_opacity=0.85,
                                   stroke_color=PASTEL_PURPLE, stroke_width=3)
            win.move_to([x, -2.25, 0])
            nm = self.mono(name, color=TEXT_MUTED, size=21); nm.move_to([x, -1.82, 0])
            val = self.math("45.45", color=PASTEL_GREEN, scale=1.05); val.move_to([x, -2.45, 0])
            grp = VGroup(win, nm, val); twins.append(grp)
            self.rise_in(grp, [x, -2.25, 0], run_time=0.9, drop=1.4)
        self.hop(twins, run_time=0.5, height=0.12)
        self.fade_out(rail, claim, count_eq, frac, *twins, head, run_time=0.8)
        head2 = self.header("Principles, then scope", color=PASTEL_GREEN)
        rail = self.cross_rail(3)
        princ = self.pill("a code never travelled", GOLD, size=25, width=4.6)
        self.rise_in(princ, [-2.7, 1.55, 0], run_time=0.9, drop=0.8)
        self.fade_out(rail, run_time=0.6)
        rail = self.cross_rail(4)
        scope = self.pill("synthetic students ≠ real travellers", CYAN, size=24, width=6.2)
        self.rise_in(scope, [-2.7, 0.55, 0], run_time=0.9, drop=0.8)
        stamp = self.stamp("40.63 REJECTED", CORAL, [-4.35, -0.85, 0], size=20)
        kept = self.math(r"45.45\ \text{on}\ n=58", color=PASTEL_GREEN, scale=1.05)
        self.rise_in(kept, [0.55, -0.85, 0], run_time=1.05, drop=1.2)
        seal = self.seal_icon(0.4); self.rise_in(seal, [3.35, -0.85, 0], run_time=0.85, drop=1.0)
        h1 = self.pill("H1 · data misread", CORAL, size=22, width=3.5)
        self.rise_in(h1, [-2.7, -2.2, 0], run_time=0.85, drop=0.7)
        self.hop([kept, seal], run_time=0.5, height=0.13)
        self.verify_stage = VGroup(head2, rail, princ, scope, stamp, kept, seal, h1)
        self.end_beat()

        # ---------- B09 trap: zero-fill + partition/ranges ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.verify_stage, run_time=0.9)
        head = self.header("Missing is not zero", color=CORAL)
        sleep_dots = []
        for i in range(14):
            d = Dot(radius=0.17, color=GOLD)
            d.move_to([-5.6 + 0.82 * (i % 7), 1.45 - 0.75 * (i // 7), 0])
            sleep_dots.append(d)
        for d in sleep_dots:
            d.shift(UP * 2.2); d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(DOWN * 2.2) for d in sleep_dots],
                                lag_ratio=0.06), run_time=2.0, rate_func=ease_out_bounce)
        good = self.math(r"6.91\ \text{h on}\ n=56", color=PASTEL_GREEN, scale=1.15)
        self.slide_in(good, [-3.15, -0.35, 0], run_time=0.95)
        zeros = []
        for k in range(4):
            tile = RoundedRectangle(corner_radius=0.14, width=0.82, height=0.82,
                                    fill_color=SLATE, fill_opacity=0.5,
                                    stroke_color=CORAL, stroke_width=3)
            tile.move_to([1.6 + 1.05 * k, 1.15, 0])
            zt = self.label("0", color=CORAL, size=34); zt.move_to(tile.get_center())
            grp = VGroup(tile, zt); zeros.append(grp)
            self.rise_in(grp, [1.6 + 1.05 * k, 1.15, 0], run_time=0.75, drop=2.0)
        bad = self.math(r"6.45\ \text{h on}\ n=60", color=CORAL, scale=1.15)
        self.rise_in(bad, [3.15, -0.35, 0], run_time=1.0, drop=1.2)
        cross = VGroup(Line(bad.get_corner(UL), bad.get_corner(DR), color=CORAL, stroke_width=6),
                       Line(bad.get_corner(UR), bad.get_corner(DL), color=CORAL, stroke_width=6))
        self.play_t(Create(cross), run_time=0.95, rate_func=smooth)
        invented = self.pill("four invented measurements", CORAL, size=23, width=4.7)
        self.rise_in(invented, [3.15, -1.35, 0], run_time=0.85, drop=0.7)
        self.fade_out(*sleep_dots, good, *zeros, bad, cross, invented, head, run_time=0.85)
        head2 = self.header("Labels and ranges must agree", color=PASTEL_GREEN)
        labels = v["faculty"]["labels"]; counts = v["faculty"]["counts"]
        short = ["Arts", "Business", "Soc. Sci.", "Eng.", "Med.", "Science"]
        cols = [CYAN, PASTEL_BLUE, PASTEL_PURPLE, GOLD, PASTEL_PEACH, PASTEL_GREEN]
        total_w, x0 = 10.8, -5.4
        segs = []; x = x0
        for lab, cnt, col in zip(short, counts, cols):
            w = total_w * cnt / 60
            seg = Rectangle(width=w - 0.06, height=1.15, fill_color=col,
                            fill_opacity=0.75, stroke_color=col, stroke_width=2)
            seg.move_to([x + w / 2, 0.95, 0])
            ct = self.label(str(cnt), color=INK_DARK, size=30, weight=BOLD)
            ct.move_to(seg.get_center())
            nm = self.label(lab, color=TEXT_MUTED, size=20); nm.move_to([x + w / 2, 0.05, 0])
            if nm.width > w + 0.25:
                nm.scale((w + 0.25) / nm.width)
            grp = VGroup(seg, ct, nm); segs.append(grp)
            self.rise_in(grp, [x + w / 2, 0.95, 0], run_time=0.8, drop=1.8)
            x += w
        line60 = DashedLine([x0 + total_w, 1.85, 0], [x0 + total_w, 0.3, 0],
                            color=PASTEL_GREEN, stroke_width=4, dash_length=0.16)
        self.play_t(Create(line60), run_time=0.85, rate_func=smooth)
        tot = self.pill("13+13+11+10+7+6 = 60", PASTEL_GREEN, size=24, width=5.0)
        self.rise_in(tot, [0, -0.95, 0], run_time=0.85, drop=0.7)
        ranges = []
        for i, (txt, col) in enumerate((("sleep 5.2–9.0 h", GOLD),
                                        ("commute 5–91 min", CYAN),
                                        ("satisfaction 1–5", PASTEL_PURPLE))):
            p = self.pill(txt, col, size=22, width=3.7)
            self.rise_in(p, [-4.1 + 4.1 * i, -2.1, 0], run_time=0.8, drop=0.7)
            ranges.append(p)
        self.hop([tot, *ranges], run_time=0.45, height=0.11)
        self.trap_stage = VGroup(head2, *segs, line60, tot, *ranges)
        self.end_beat()

        # ---------- B10 variant unanswered ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.trap_stage, run_time=0.9)
        head = self.header("Your turn — unanswered", color=GOLD)
        tiles = []
        for i in range(24):
            x = -5.55 + 1.02 * (i % 6); y = 1.75 - 1.05 * (i // 6)
            coded = i in (3, 9, 16, 21)
            box = RoundedRectangle(corner_radius=0.14, width=0.9, height=0.88,
                                   fill_color=SLATE if coded else SURFACE2,
                                   fill_opacity=0.45 if coded else 0.95,
                                   stroke_color=CORAL if coded else CYAN, stroke_width=3)
            box.move_to([x, y, 0])
            txt = self.label("-999" if coded else "PM", color=CORAL if coded else TEXT_LIGHT,
                             size=20 if coded else 24)
            txt.move_to([x, y, 0]); tiles.append(VGroup(box, txt))
        for t in tiles:
            t.shift(DOWN * 2.4); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.4) for t in tiles],
                                lag_ratio=0.05), run_time=2.6, rate_func=ease_out_cubic)
        coded_tiles = [tiles[i] for i in (3, 9, 16, 21)]
        self.hop(coded_tiles, run_time=0.55, height=0.15)
        tag = self.pill("synthetic · Sha Tin station", GOLD, size=22, width=4.6)
        self.rise_in(tag, [4.35, 2.15, 0], run_time=0.85, drop=0.7)
        facts = self.bubble(["24 hourly readings",
                             "20 recorded · mean 30",
                             "4 coded -999"], 1.25, PASTEL_BLUE,
                            align_x=1.6, size=19)
        self.type_lines(facts, run_time=0.95)
        qs = []
        for i, name in enumerate(("keep codes?", "zero-fill?", "which check?")):
            p = self.pill(name, GOLD, size=23, width=3.3)
            self.rise_in(p, [4.35, -0.75 - 0.95 * i, 0], run_time=0.8, drop=0.7)
            qs.append(p)
        self.hop(qs, run_time=0.5, height=0.13)
        audit = self.label("Predict before anyone quotes a mean.", color=TEXT_LIGHT, size=27)
        self.slide_in(audit, [-2.75, -2.65, 0], run_time=0.95)
        self.variant_stage = VGroup(head, *tiles, tag, facts, *qs, audit)
        self.end_beat()

        # ---------- B11 takeaway ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.variant_stage, run_time=0.85)
        seal = self.seal_icon(0.62)
        self.rise_in(seal, [0, 2.2, 0], run_time=1.0, drop=1.5)
        take = self.label("An import is a hypothesis.", color=TEXT_LIGHT, size=48)
        self.slide_in(take, [0, 1.08, 0], run_time=1.1)
        sub = self.label("Count. Interrogate. Quote the usable n.",
                         color=TEXT_MUTED, size=34)
        self.slide_in(sub, [0, 0.05, 0], run_time=1.05)
        rule = Line([-3.1, 0.58, 0], [3.1, 0.58, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.15, rate_func=smooth)
        kept = self.math(r"45.45\ \text{min on}\ n=58", color=PASTEL_GREEN, scale=1.15)
        self.rise_in(kept, [0, -1.15, 0], run_time=1.0, drop=1.1)
        grp = VGroup(seal, take, sub, rule, kept)
        self.play_t(grp.animate.shift(UP * 0.12), run_time=1.35, rate_func=ease_in_out_sine)
        self.play_t(grp.animate.shift(DOWN * 0.12), run_time=1.35, rate_func=ease_in_out_sine)
        self.hop([seal], run_time=0.5, height=0.13)
        self.takeaway = grp
        self.end_beat()

        # ---------- B12 credits ----------
        self.start_beat(beat["B12"])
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
