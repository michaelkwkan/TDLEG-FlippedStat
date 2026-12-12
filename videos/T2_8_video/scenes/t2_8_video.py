import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)

# Batch_2 v5 workflow video: simulated generic chat, deck prompt/output,
# animated verification (missing codes, -99 drag, scope). Deck-faithful.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"
PEACH = "#fab387"

class T2_8_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01": 1.3, "B02": 1.5, "B03": 1.17, "B04": 1.23, "B05": 1.27,
                   "B06": 1.39, "B07": 1.36, "B08": 1.42, "B09": 1.17, "B10": 1.75,
                   "B11": 1.22, "B12": 1.45}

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
        ring = Circle(radius=radius, fill_color=SLATE, fill_opacity=1, stroke_color=PASTEL_GREEN,
                      stroke_width=4)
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
        self.play_t(g.animate.scale(0.5).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

    def bars(self, counts, labels, colors, x0, base_y, dx, max_h, vmax=None):
        vmax = vmax or max(counts)
        groups = []
        for i, (c, lab, col) in enumerate(zip(counts, labels, colors)):
            h = max_h * c / vmax
            rect = Rectangle(width=0.95, height=h, fill_color=col, fill_opacity=0.9,
                             stroke_color=col, stroke_width=2)
            rect.move_to([x0 + dx * i, base_y + h / 2, 0])
            val = self.label(str(c), color=TEXT_LIGHT, size=30)
            val.move_to([x0 + dx * i, base_y + h + 0.35, 0])
            name = self.label(lab, color=TEXT_MUTED, size=25)
            name.move_to([x0 + dx * i, base_y - 0.38, 0])
            groups.append(VGroup(rect, val, name))
        return groups

    def grow_bars(self, groups, base_y):
        for g in groups:
            rect, val, name = g[0], g[1], g[2]
            full_h = rect.height
            rect.stretch_to_fit_height(0.05)
            rect.move_to([rect.get_center()[0], base_y + 0.025, 0])
            val.set_opacity(0); name.set_opacity(0)
            self.add(g)
        anims = []
        for g in groups:
            rect, val, name = g[0], g[1], g[2]
            anims.append(rect.animate.stretch_to_fit_height(
                max(0.05, val.get_center()[1] - 0.35 - base_y)).move_to(
                [rect.get_center()[0],
                 base_y + (val.get_center()[1] - 0.35 - base_y) / 2, 0]))
            anims.append(val.animate.set_opacity(1))
            anims.append(name.animate.set_opacity(1))
        self.play_t(LaggedStart(*anims, lag_ratio=0.12), run_time=2.6, rate_func=ease_out_cubic)

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Counts Before Claims", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.8", color=TEXT_MUTED, size=30); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: weak prompt, fluent leap ----------
        self.start_beat(beat["B01"])
        head = self.header("Spot the leap")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.2, drop=2.0)
        user = self.bubble(["Describe this survey and tell me",
                            "how much CUHK students sleep and",
                            "how long they commute."], 1.55, PASTEL_BLUE, size=23)
        self.type_lines(user, run_time=1.1)
        reply = self.bubble(["CUHK students sleep 6.91 hours",
                             "and commute 45.45 minutes."], -0.65, CORAL, size=25)
        self.type_lines(reply, run_time=1.2)
        tag = self.pill("illustrative reply · synthetic data", GOLD, size=21)
        self.rise_in(tag, [-1.55, -2.45, 0], run_time=0.9, drop=0.8)
        pills = []
        for i, name in enumerate(("denominator?", "missing codes?", "what boundary?")):
            p = self.pill(name, GOLD, size=22, width=3.3)
            self.rise_in(p, [5.0, 1.7 - 1.15 * i, 0], run_time=0.85, drop=0.7)
            pills.append(p)
        mag = VGroup(Circle(radius=0.4, fill_color=SLATE, fill_opacity=1, stroke_color=GOLD, stroke_width=5),
                     Line([0.28, -0.28, 0], [0.72, -0.72, 0], color=GOLD, stroke_width=7))
        mag.move_to([5.0, -2.15, 0]); mag.set_opacity(0); self.add(mag)
        self.play_t(mag.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.hop([mag], run_time=0.6, height=0.16)
        self.play_t(reply[0].animate.set_stroke(color=GOLD, width=4), run_time=1.0, rate_func=smooth)
        self.hop(pills, run_time=0.5, height=0.12)
        self.hook = VGroup(head, win, user, reply, tag, mag, *pills)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook, run_time=0.9)
        head = self.header("Pause. Demand three counts.", color=GOLD)
        specs = [("rows read", CYAN), ("usable n", PASTEL_GREEN),
                 ("missing codes", CORAL), ("who replied", PASTEL_PURPLE)]
        cards = []
        for i, (name, col) in enumerate(specs):
            x = -4.95 + 3.3 * i
            card = RoundedRectangle(corner_radius=0.3, width=2.9, height=2.9,
                                    fill_color=SURFACE, fill_opacity=0.8,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.35, 0])
            lab = self.label(name, color=TEXT_LIGHT, size=26); lab.move_to([x, -0.72, 0])
            tiles = VGroup(*[RoundedRectangle(corner_radius=0.07, width=0.44, height=0.44,
                            fill_color=col, fill_opacity=0.9, stroke_width=0).move_to(
                            [x - 0.52 + 0.52 * (k % 3), 1.12 - 0.52 * (k // 3), 0])
                            for k in range(6)])
            grp = VGroup(card, tiles, lab); cards.append(grp)
            self.rise_in(grp, [x, 0.35, 0], run_time=1.0, drop=2.4)
        qtok = VGroup(Circle(radius=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=38))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([-4.95, -2.2, 0]); self.add(qtok)
        for x in (-1.65, 1.65, 4.95, -4.95):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -2.2, 0.0]), angle=-0.4)
            self.play_t(MoveAlongPath(qtok, path), run_time=1.9, rate_func=ease_in_out_sine)
        self.predict = VGroup(head, *cards, qtok)
        self.end_beat()

        # ---------- B03 improved prompt typed ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict, run_time=0.9)
        head = self.header("Write a checkable request")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.1, drop=2.0)
        chunks = [
            (["Synthetic file: 60 rows, 6 columns.", "Types, units, missing codes named."], "INVENTORY"),
            (["Read as raw text; print rows, columns,", "missing by code — first."], "CODES FIRST"),
            (["Convert codes openly; valid n for each;", "summaries, minima, maxima."], "DENOMINATORS"),
            (["No causal language,", "no population claim."], "SCOPE"),
        ]
        bubbles, pills, visible = [], [], []
        slots = [1.7, 0.2, -1.3]
        for lines, sign in chunks:
            if len(visible) == 3:
                old = visible.pop(0)
                self.play_t(old.animate.set_opacity(0).shift(UP * 0.7),
                            *[b.animate.shift(UP * 1.5) for b in visible],
                            run_time=0.85, rate_func=ease_in_out_sine)
                self.remove(old)
            bub = self.bubble(lines, slots[len(visible)], PASTEL_BLUE, size=23)
            self.type_lines(bub, run_time=1.0)
            bubbles.append(bub); visible.append(bub)
            p = self.pill(sign, GOLD, size=21, width=3.2)
            self.rise_in(p, [5.0, 1.95 - 1.15 * len(pills), 0], run_time=0.8, drop=0.7)
            pills.append(p)
        self.hop(pills, run_time=0.45, height=0.12)
        self.prompt_stage = VGroup(head, win, *bubbles, *pills)
        self.end_beat()

        # ---------- B04 verbatim output streams ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.prompt_stage, run_time=0.9)
        head = self.header("Diagnostics before summaries")
        win = self.chat_window()
        self.rise_in(win, [-1.55, -0.05, 0], run_time=1.1, drop=2.0)
        diag = self.bubble(["rows x cols: 60 x 6",
                            "sleep missing: blank 3  unknown 1",
                            "commute missing: -99 count 2",
                            "valid n: sleep 56  commute 58  both 54"], 1.75, PASTEL_GREEN, size=22)
        self.type_lines(diag, run_time=1.05)
        ring = RoundedRectangle(corner_radius=0.3, width=diag.width + 0.35,
                                height=diag.height + 0.3, fill_opacity=0,
                                stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to(diag.get_center())
        self.play_t(Create(ring), run_time=1.0, rate_func=smooth)
        p1 = self.pill("counts first", PASTEL_GREEN, size=22, width=3.1)
        self.rise_in(p1, [5.0, 1.55, 0], run_time=0.85, drop=0.7)
        res = self.bubble(["sleep h: mean 6.91 median 7.0 sd 0.83",
                           "commute min: mean 45.45 median 45.5",
                           "sd 20.18 min 5 max 91"], -0.95, CYAN, size=22)
        self.type_lines(res, run_time=1.05)
        p2 = self.pill("summaries second", CYAN, size=22, width=3.5)
        self.rise_in(p2, [5.0, 0.1, 0], run_time=0.85, drop=0.7)
        syn = self.pill("synthetic · verbatim", GOLD, size=20, width=3.6)
        self.rise_in(syn, [4.9, -1.35, 0], run_time=0.85, drop=0.7)
        self.play_t(ring.animate.scale(1.04), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.04), run_time=1.0, rate_func=ease_in_out_sine)
        self.hop([p1, p2, syn], run_time=0.5, height=0.12)
        self.output_stage = VGroup(head, win, diag, ring, res, p1, p2, syn)
        self.end_beat()

        # ---------- B05 types + satisfaction ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.output_stage, run_time=0.9)
        head = self.header("Types decide the summary")
        type_specs = [("faculty · nominal", PASTEL_PURPLE), ("year · ordinal", GOLD),
                      ("satisfaction · ordinal", GOLD), ("sleep · hours", CYAN),
                      ("commute · minutes", CYAN), ("id · label only", TEXT_MUTED)]
        chips = []
        for i, (name, col) in enumerate(type_specs):
            p = self.pill(name, col, size=20, width=3.55)
            x = -4.55 + 4.55 * (i % 3); y = 2.45 - 0.95 * (i // 3)
            self.rise_in(p, [x, y, 0], run_time=0.7, drop=0.7)
            chips.append(p)
        counts = v["satisfaction"]["counts"]
        colors = [CORAL, CORAL, GOLD, PASTEL_GREEN, PASTEL_GREEN]
        groups = self.bars(counts, ["1", "2", "3", "4", "5"], colors,
                           x0=-4.4, base_y=-2.15, dx=1.55, max_h=2.5)
        self.grow_bars(groups, -2.15)
        axis = Line([-5.3, -2.15, 0], [2.6, -2.15, 0], color=TEXT_LIGHT, stroke_width=3)
        self.play_t(Create(axis), run_time=0.8, rate_func=smooth)
        med = self.pill("median category 4", PASTEL_GREEN, size=22, width=3.7)
        self.rise_in(med, [4.85, 0.55, 0], run_time=0.85, drop=0.7)
        low = self.pill("12 chose 1–2", CORAL, size=22, width=3.1)
        self.rise_in(low, [4.85, -0.55, 0], run_time=0.85, drop=0.7)
        bare = self.pill("illustrative bare mean 3.57", GOLD, size=20, width=4.15)
        self.rise_in(bare, [4.85, -1.65, 0], run_time=0.85, drop=0.7)
        self.hop(chips, run_time=0.45, height=0.1)
        self.hop(groups, run_time=0.5, height=0.12)
        self.hop([groups[0], groups[1]], run_time=0.55, height=0.14)
        self.hop([med, low, bare], run_time=0.5, height=0.12)
        self.types_stage = VGroup(head, *chips, *groups, axis, med, low, bare)
        self.end_beat()

        # ---------- B06 missingness maps ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.types_stage, run_time=0.9)
        head = self.header("Three codes, three traps", color=GOLD)
        sleep_ids = set(v["overview"]["sleep_missing_ids"])
        comm_ids = set(v["overview"]["commute_missing_ids"])
        maps = []
        for side, (title, missing, col) in enumerate(
                (("sleep · 4 missing", sleep_ids, GOLD), ("commute · 2 missing", comm_ids, CORAL))):
            x0 = -5.9 if side == 0 else 0.75
            lab = self.label(title, color=col, size=29)
            self.slide_in(lab, [x0 + 2.45, 2.45, 0], run_time=0.8)
            tiles = []
            for i in range(60):
                x = x0 + 0.45 * (i % 12); y = 1.75 - 0.52 * (i // 12)
                hole = (i + 1) in missing
                sq = RoundedRectangle(corner_radius=0.06, width=0.38, height=0.42,
                                      fill_color=col if hole else SURFACE2,
                                      fill_opacity=1 if hole else 0.85,
                                      stroke_color=col if hole else CYAN,
                                      stroke_width=2 if hole else 1)
                sq.move_to([x, y, 0]); tiles.append(sq)
            for sq in tiles:
                sq.shift(DOWN * 1.6); sq.set_opacity(0); self.add(sq)
            self.play_t(LaggedStart(*[sq.animate.set_opacity(1).shift(UP * 1.6) for sq in tiles],
                                    lag_ratio=0.015), run_time=2.2, rate_func=ease_out_cubic)
            holes = [tiles[i] for i in range(60) if (i + 1) in missing]
            self.hop(holes, run_time=0.55, height=0.16)
            maps.append(VGroup(lab, *tiles))
        p1 = self.pill("3 blank + 1 unknown", GOLD, size=22, width=4.0)
        self.rise_in(p1, [-3.45, -1.75, 0], run_time=0.85, drop=0.7)
        p2 = self.pill("2 × −99 minutes?", CORAL, size=22, width=3.8)
        self.rise_in(p2, [3.2, -1.75, 0], run_time=0.85, drop=0.7)
        warn = self.label("count blanks only → 3, not 4", color=CORAL, size=28)
        self.slide_in(warn, [0, -2.65, 0], run_time=0.9)
        self.hop([p1, p2], run_time=0.5, height=0.12)
        self.hop([warn], run_time=0.55, height=0.13)
        self.play_t(p1.animate.scale(1.06), p2.animate.scale(1.06), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(p1.animate.scale(1 / 1.06), p2.animate.scale(1 / 1.06), run_time=0.9, rate_func=ease_in_out_sine)
        self.missing_stage = VGroup(head, *maps, p1, p2, warn)
        self.end_beat()

        # ---------- B07 -99 drag verification ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.missing_stage, run_time=0.9)
        head = self.header("Price the disguise", color=CORAL)
        def X(val):
            return -6.1 + (val + 115) * 12.2 / 215
        axis = Line([X(-110), -0.55, 0], [X(100), -0.55, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(axis), run_time=1.0, rate_func=smooth)
        genuine = Line([X(5), -0.55, 0], [X(91), -0.55, 0], color=PASTEL_GREEN, stroke_width=12)
        self.play_t(Create(genuine), run_time=1.2, rate_func=ease_out_cubic)
        glab = self.label("genuine commutes · 5 to 91 min", color=PASTEL_GREEN, size=27)
        self.slide_in(glab, [X(48), 0.35, 0], run_time=0.9)
        code_dots = VGroup(*[Dot(radius=0.2, color=CORAL).move_to([X(-99), -0.25 + 0.55 * k, 0])
                             for k in range(2)])
        for d in code_dots:
            d.shift(UP * 2.6); d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(DOWN * 2.6) for d in code_dots],
                                lag_ratio=0.25), run_time=1.6, rate_func=ease_out_bounce)
        clab = self.label("−99 codes ×2", color=CORAL, size=28)
        self.slide_in(clab, [X(-99), 1.15, 0], run_time=0.9)
        eq1 = self.label("2636 / 58 = 45.45", color=PASTEL_GREEN, size=36)
        self.rise_in(eq1, [-3.7, 2.15, 0], run_time=1.1, drop=1.2)
        eq2 = self.label("(2636 − 198) / 60 = 40.63", color=CORAL, size=36)
        self.rise_in(eq2, [3.1, 2.15, 0], run_time=1.1, drop=1.2)
        marker = VGroup(Dot(radius=0.22, color=GOLD),
                        Line([0, 0.25, 0], [0, 0.95, 0], color=GOLD, stroke_width=5))
        marker.move_to([X(45.45), -1.25, 0]); marker.set_opacity(0); self.add(marker)
        self.play_t(marker.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        mlab = self.label("mean 45.45", color=GOLD, size=28)
        mlab.move_to([X(45.45), -1.95, 0]); mlab.set_opacity(0); self.add(mlab)
        self.play_t(mlab.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.play_t(marker.animate.move_to([X(40.63), -1.25, 0]),
                    mlab.animate.move_to([X(40.63), -1.95, 0]),
                    run_time=2.4, rate_func=ease_in_out_sine)
        drag = self.pill("dragged down 4.81 min · 10.6%", CORAL, size=22, width=5.2)
        self.rise_in(drag, [-3.3, -2.7, 0], run_time=0.85, drop=0.6)
        medp = self.pill("median 45.5 → 45.0", CYAN, size=22, width=4.2)
        self.rise_in(medp, [3.6, -2.7, 0], run_time=0.85, drop=0.6)
        stamp = self.pill("check the minimum", GOLD, size=23, width=4.2)
        self.rise_in(stamp, [X(-99) + 2.2, 0.55, 0], run_time=0.85, drop=0.6)
        mlab2 = self.label("mean 40.63", color=CORAL, size=28)
        mlab2.move_to([X(40.63), -1.95, 0]); mlab2.set_opacity(0); self.add(mlab2)
        self.play_t(mlab.animate.set_opacity(0), mlab2.animate.set_opacity(1),
                    run_time=0.8, rate_func=smooth)
        self.hop([eq1, eq2], run_time=0.55, height=0.13)
        self.hop([marker], run_time=0.55, height=0.16)
        self.hop([drag, medp], run_time=0.5, height=0.12)
        self.drag_stage = VGroup(head, axis, genuine, glab, code_dots, clab, eq1, eq2,
                                 marker, mlab, mlab2, drag, medp, stamp)
        self.end_beat()

        # ---------- B08 rubric formalise ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.drag_stage, run_time=0.9)
        head = self.header("Half the credit, before any mean")
        marks = v["rubric"]["marks_grouped"]
        groups = self.bars(marks, ["rows·types", "missing", "summaries", "counts", "process"],
                           [CYAN, CORAL, PASTEL_GREEN, PASTEL_PURPLE, GOLD],
                           x0=-5.1, base_y=-1.55, dx=2.05, max_h=3.0)
        self.grow_bars(groups, -1.55)
        axis = Line([-6.0, -1.55, 0], [4.6, -1.55, 0], color=TEXT_LIGHT, stroke_width=3)
        self.play_t(Create(axis), run_time=0.8, rate_func=smooth)
        brace = BraceBetweenPoints(np.array([-5.75, 1.95, 0]), np.array([-2.35, 1.95, 0]),
                                   direction=UP, color=GOLD)
        self.play_t(Create(brace), run_time=1.0, rate_func=smooth)
        blab = self.label("5 of 10 · discipline first", color=GOLD, size=26)
        self.slide_in(blab, [-3.55, 2.6, 0], run_time=0.9)
        proc = self.pill("code shown · transcript saved", GOLD, size=21, width=5.0)
        self.rise_in(proc, [3.15, 2.35, 0], run_time=0.85, drop=0.7)
        tiles = []
        for i in range(12):
            sq = RoundedRectangle(corner_radius=0.08, width=0.52, height=0.52,
                                  fill_color=CORAL if i >= 10 else PASTEL_GREEN,
                                  fill_opacity=0.9, stroke_width=0)
            sq.move_to([-5.7 + 0.56 * i, -2.55, 0]); tiles.append(sq)
        for sq in tiles:
            sq.shift(DOWN * 1.2); sq.set_opacity(0); self.add(sq)
        self.play_t(LaggedStart(*[sq.animate.set_opacity(1).shift(UP * 1.2) for sq in tiles],
                                lag_ratio=0.06), run_time=1.8, rate_func=ease_out_cubic)
        self.play_t(tiles[10].animate.set_opacity(0.25), tiles[11].animate.set_opacity(0.25),
                    run_time=0.9, rate_func=smooth)
        cc = self.label("both variables → 54 of 60 complete", color=TEXT_LIGHT, size=25)
        self.slide_in(cc, [3.8, -2.55, 0], run_time=0.9)
        self.hop(groups, run_time=0.5, height=0.12)
        self.hop([groups[0], groups[1]], run_time=0.55, height=0.13)
        self.hop([proc, cc], run_time=0.5, height=0.12)
        self.play_t(brace.animate.scale(1.05), blab.animate.scale(1.05), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(brace.animate.scale(1 / 1.05), blab.animate.scale(1 / 1.05), run_time=0.9, rate_func=ease_in_out_sine)
        self.rubric_stage = VGroup(head, *groups, axis, brace, blab, proc, *tiles, cc)
        self.end_beat()

        # ---------- B09 invented scenario + year bars ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.rubric_stage, run_time=0.9)
        head = self.header("Who actually arrived?", color=PASTEL_PURPLE)
        groups_chat = []
        for i in range(3):
            bub = RoundedRectangle(corner_radius=0.25, width=3.1, height=1.05,
                                   fill_color=SURFACE, fill_opacity=0.85,
                                   stroke_color=PASTEL_PURPLE, stroke_width=3)
            bub.move_to([-5.15, 1.85 - 1.35 * i, 0])
            lab = self.label(f"chat group {i + 1}", color=TEXT_LIGHT, size=26)
            lab.move_to(bub.get_center())
            grp = VGroup(bub, lab); groups_chat.append(grp)
            self.rise_in(grp, [-5.15, 1.85 - 1.35 * i, 0], run_time=0.8, drop=1.2)
        tag = self.pill("invented scenario", GOLD, size=21, width=3.4)
        self.rise_in(tag, [-5.15, -2.0, 0], run_time=0.85, drop=0.7)
        dots = []
        for i in range(24):
            d = Dot(radius=0.13, color=CYAN if i < 19 else TEXT_MUTED)
            d.move_to([-2.9 + 0.42 * (i % 6), 1.55 - 0.42 * (i // 6), 0])
            dots.append(d)
        for d in dots:
            d.shift(LEFT * 1.8); d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1).shift(RIGHT * 1.8) for d in dots],
                                lag_ratio=0.04), run_time=2.4, rate_func=ease_out_cubic)
        vol = self.label("60 volunteers", color=CYAN, size=29)
        self.slide_in(vol, [-1.85, -0.75, 0], run_time=0.9)
        ycounts = v["year"]["counts"]
        ygroups = self.bars(ycounts, ["Y1", "Y2", "Y3", "Y4"],
                            [CYAN, CYAN, TEXT_MUTED, TEXT_MUTED],
                            x0=1.35, base_y=-1.6, dx=1.45, max_h=2.9)
        self.grow_bars(ygroups, -1.6)
        junior = self.pill("47 of 60 · Years 1–2", GOLD, size=22, width=4.1)
        self.rise_in(junior, [3.5, 2.45, 0], run_time=0.85, drop=0.7)
        pills = []
        for i, name in enumerate(("undercoverage", "voluntary response", "direction unknown")):
            p = self.pill(name, CORAL if i < 2 else GOLD, size=20, width=3.9)
            self.rise_in(p, [-4.4 + 4.4 * i, -2.62, 0], run_time=0.8, drop=0.6)
            pills.append(p)
        self.hop(groups_chat, run_time=0.5, height=0.12)
        self.hop(ygroups, run_time=0.5, height=0.12)
        self.hop([ygroups[0], ygroups[1]], run_time=0.55, height=0.13)
        self.hop(pills, run_time=0.5, height=0.12)
        self.bias_stage = VGroup(head, *groups_chat, tag, *dots, vol, *ygroups, junior, *pills)
        self.end_beat()

        # ---------- B10 scope trap ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.bias_stage, run_time=0.9)
        head = self.header("Draw the boundary", color=PASTEL_GREEN)
        good_box = RoundedRectangle(corner_radius=0.3, width=11.6, height=1.9,
                                    fill_color=SURFACE, fill_opacity=0.85,
                                    stroke_color=PASTEL_GREEN, stroke_width=3)
        good_box.move_to([0, 1.55, 0])
        good = self.label("Among these 60 synthetic respondents, sleep averaged 6.91 h (n = 56).",
                          color=TEXT_LIGHT, size=30)
        if good.width > 11.0:
            good.scale(11.0 / good.width)
        good.move_to([0, 1.55, 0])
        self.rise_in(VGroup(good_box, good), [0, 1.55, 0], run_time=1.1, drop=1.6)
        seal = self.seal_icon(0.42); seal.move_to([5.35, 2.35, 0])
        seal.set_opacity(0); self.add(seal)
        self.play_t(seal.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        bad_box = RoundedRectangle(corner_radius=0.3, width=11.6, height=1.9,
                                   fill_color=SURFACE, fill_opacity=0.85,
                                   stroke_color=CORAL, stroke_width=3)
        bad_box.move_to([0, -0.85, 0])
        bad = self.label("CUHK students sleep 6.91 hours.", color=CORAL, size=36)
        bad.move_to([0, -0.85, 0])
        self.rise_in(VGroup(bad_box, bad), [0, -0.85, 0], run_time=1.1, drop=1.6)
        cross = VGroup(Line(bad_box.get_corner(UL), bad_box.get_corner(DR), color=CORAL, stroke_width=6),
                       Line(bad_box.get_corner(UR), bad_box.get_corner(DL), color=CORAL, stroke_width=6))
        self.play_t(Create(cross), run_time=1.3, rate_func=smooth)
        moe = self.pill("margin of error?  no rescue", GOLD, size=23, width=5.4)
        self.rise_in(moe, [-2.9, -2.65, 0], run_time=0.85, drop=0.6)
        frame = self.pill("convenience ≠ random", CORAL, size=23, width=4.6)
        self.rise_in(frame, [3.1, -2.65, 0], run_time=0.85, drop=0.6)
        self.hop([seal], run_time=0.55, height=0.14)
        self.play_t(good_box.animate.set_stroke(width=6), run_time=0.9, rate_func=smooth)
        self.play_t(good_box.animate.set_stroke(width=3), run_time=0.9, rate_func=smooth)
        self.play_t(bad_box.animate.shift(RIGHT * 0.12), bad.animate.shift(RIGHT * 0.12),
                    cross.animate.shift(RIGHT * 0.12), run_time=0.45, rate_func=ease_in_out_sine)
        self.play_t(bad_box.animate.shift(LEFT * 0.24), bad.animate.shift(LEFT * 0.24),
                    cross.animate.shift(LEFT * 0.24), run_time=0.45, rate_func=ease_in_out_sine)
        self.play_t(bad_box.animate.shift(RIGHT * 0.12), bad.animate.shift(RIGHT * 0.12),
                    cross.animate.shift(RIGHT * 0.12), run_time=0.45, rate_func=ease_in_out_sine)
        self.hop([moe, frame], run_time=0.5, height=0.12)
        self.play_t(moe.animate.scale(1.07), frame.animate.scale(1.07), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(moe.animate.scale(1 / 1.07), frame.animate.scale(1 / 1.07), run_time=0.9, rate_func=ease_in_out_sine)
        self.hop([seal], run_time=0.55, height=0.14)
        self.hop([good], run_time=0.55, height=0.1)
        self.scope_stage = VGroup(head, good_box, good, seal, bad_box, bad, cross, moe, frame)
        self.end_beat()

        # ---------- B11 variant unanswered ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.scope_stage, run_time=0.9)
        head = self.header("Your turn — unanswered", color=GOLD)
        axis = Line([-5.6, -0.35, 0], [3.4, -0.35, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(axis), run_time=1.0, rate_func=smooth)
        genuine = Dot(radius=0.24, color=PASTEL_GREEN); genuine.move_to([-0.6, -0.35, 0])
        genuine.set_opacity(0); self.add(genuine)
        self.play_t(genuine.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        glab = self.label("genuine mean 45 min", color=PASTEL_GREEN, size=29)
        self.slide_in(glab, [-0.6, 0.55, 0], run_time=0.9)
        codes = []
        for i in range(2):
            tok = VGroup(Circle(radius=0.52, fill_color=SURFACE, fill_opacity=1,
                                stroke_color=CORAL, stroke_width=3),
                         self.label("−77", color=CORAL, size=30))
            tok[1].move_to(tok[0].get_center())
            tok.move_to([-4.6 + 1.35 * i, 1.55, 0]); codes.append(tok)
            self.rise_in(tok, [-4.6 + 1.35 * i, 1.55, 0], run_time=0.9, drop=1.8)
        self.hop(codes, run_time=0.55, height=0.16)
        qtok = VGroup(Circle(radius=0.42, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=40))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([-3.9, -1.55, 0]); self.add(qtok)
        for x in (-0.6, 2.4, -3.9):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -1.55, 0.0]), angle=-0.4)
            self.play_t(MoveAlongPath(qtok, path), run_time=1.9, rate_func=ease_in_out_sine)
        pills = []
        for i, name in enumerate(("above or below 45?", "roughly how far?", "predict first")):
            p = self.pill(name, GOLD, size=22, width=3.9)
            self.rise_in(p, [4.95, 1.55 - 1.15 * i, 0], run_time=0.85, drop=0.7)
            pills.append(p)
        tag = self.pill("synthetic · posed only", GOLD, size=21, width=4.1)
        self.rise_in(tag, [-3.9, -2.7, 0], run_time=0.85, drop=0.6)
        self.variant_stage = VGroup(head, axis, genuine, glab, *codes, qtok, *pills, tag)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.variant_stage, run_time=0.9)
        seal = self.seal_icon(0.62)
        self.rise_in(seal, [0, 2.15, 0], run_time=1.1, drop=1.6)
        take = self.label("Inventory first. Boundaries last.", color=TEXT_LIGHT, size=46)
        self.slide_in(take, [0, 0.85, 0], run_time=1.2)
        sub = self.label("Expose codes, verify denominators, scope the sentence.",
                         color=TEXT_MUTED, size=32)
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
