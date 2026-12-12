import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)

# Rebuild-full workflow format (pilot v5): simulated generic spreadsheet grid +
# formula bar, live typing/selection/recalculation. One insight: count first,
# blanks stay blank. No proprietary UI/logos.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"

class T1_6_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01": 1.73, "B02": 1.52, "B03": 1.62, "B04": 1.53, "B05": 1.65, "B06": 1.85, "B07": 1.8, "B08": 1.63, "B09": 1.75, "B10": 1.65, "B11": 1.7, "B12": 1.62}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)

    def fade_out(self, *mobs, run_time=0.7):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def rise_in(self, mob, target, run_time=0.9, drop=1.4):
        target = list(target) + [0] if len(target) == 2 else list(target)
        mob.move_to([target[0], target[1] - drop, 0]); mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(1).move_to(target),
                    run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def slide_in(self, mob, target, run_time=0.9):
        target = list(target) + [0] if len(target) == 2 else list(target)
        mob.move_to([-7.11 + mob.width / 2 + 0.3, target[1], 0])
        if mob.get_center()[0] > target[0]:
            mob.move_to(target)
        self.add(mob)
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def hop(self, mobs, run_time=0.5, height=0.14):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def pill(self, text, color, size=23):
        t = self.label(text, color=color, size=size)
        box = RoundedRectangle(corner_radius=0.28, width=t.width + 0.55, height=0.62,
                               fill_color=SURFACE, fill_opacity=0.95,
                               stroke_color=color, stroke_width=2.5)
        t.move_to(box.get_center())
        return VGroup(box, t)

    def header(self, text, color=CYAN):
        h = self.label(text, color=color, size=37)
        self.slide_in(h, [0, 3.48, 0], run_time=0.85)
        return h

    def seal_icon(self, radius=0.5, color=PASTEL_GREEN):
        ring = Circle(radius=radius, fill_color=SLATE, fill_opacity=1,
                      stroke_color=color, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * radius, 0, 0], [-0.15 * radius, -0.45 * radius, 0],
                 color=color, stroke_width=6),
            Line([-0.15 * radius, -0.45 * radius, 0], [0.6 * radius, 0.5 * radius, 0],
                 color=color, stroke_width=6))
        return VGroup(ring, tick)

    def stamp(self, text, color, pos, angle=-0.14):
        t = self.label(text, color=color, size=30)
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=0.92,
                               fill_color=SLATE, fill_opacity=0.85,
                               stroke_color=color, stroke_width=4)
        pos = list(pos) + [0] if len(pos) == 2 else list(pos)
        g = VGroup(box, t); g.move_to(pos); g.rotate(angle)
        g.scale(2.1); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(1 / 2.1).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

    # ---------- spreadsheet ----------
    def build_grid(self):
        """Two blocks of 10 rows: A=id, B=quiz_score, rows 2..21. Formula bar on top."""
        cells = self.values["quiz"]["cells"]
        win = RoundedRectangle(corner_radius=0.28, width=7.5, height=5.85,
                               fill_color=SURFACE, fill_opacity=0.5,
                               stroke_color=CYAN, stroke_width=3)
        win.move_to([-2.85, -0.18, 0])
        title = self.mono("generic sheet · simulated", color=TEXT_MUTED, size=20)
        title.move_to([-6.35 + title.width / 2, 2.52, 0])
        fx = self.mono("fx", color=GOLD, size=24); fx.move_to([-6.15, 2.02, 0])
        fbar = RoundedRectangle(corner_radius=0.12, width=5.9, height=0.52,
                                fill_color=SLATE, fill_opacity=0.95,
                                stroke_color=TEXT_MUTED, stroke_width=2)
        fbar.move_to([-2.72, 2.02, 0])
        self.fbar_box = fbar
        self.formula_text = None
        grid = VGroup(win, title, fx, fbar)
        self.score_cells = []   # (rect, text or None) per data row 0..19
        self.id_cells = []
        self.cell_pos = []
        for block in range(2):
            bx = -5.05 + block * 3.55   # centre of block
            # column headers
            for j, (lab, dx, w) in enumerate([("", -1.05, 0.55), ("A", -0.35, 0.85),
                                              ("B · score", 0.78, 1.35)]):
                r = Rectangle(width=w, height=0.4, fill_color=SURFACE2, fill_opacity=1,
                              stroke_color=TEXT_MUTED, stroke_width=1.2)
                r.move_to([bx + dx, 1.48, 0]); grid.add(r)
                if lab:
                    t = self.mono(lab, color=TEXT_MUTED, size=19)
                    t.move_to(r.get_center()); grid.add(t)
            for k in range(10):
                i = block * 10 + k
                y = 1.08 - 0.385 * k
                rn = Rectangle(width=0.55, height=0.385, fill_color=SURFACE2, fill_opacity=0.8,
                               stroke_color=TEXT_MUTED, stroke_width=1)
                rn.move_to([bx - 1.05, y, 0])
                rt = self.mono(str(i + 2), color=TEXT_MUTED, size=18); rt.move_to(rn.get_center())
                ida = Rectangle(width=0.85, height=0.385, fill_color=SLATE, fill_opacity=0.65,
                                stroke_color=TEXT_MUTED, stroke_width=1)
                ida.move_to([bx - 0.35, y, 0])
                idt = self.mono(str(i + 1), color=TEXT_MUTED, size=19); idt.move_to(ida.get_center())
                blank = cells[i] == ""
                sc = Rectangle(width=1.35, height=0.385,
                               fill_color=SLATE if blank else SURFACE2,
                               fill_opacity=0.35 if blank else 0.9,
                               stroke_color=CORAL if blank else TEXT_MUTED,
                               stroke_width=2.5 if blank else 1)
                sc.move_to([bx + 0.78, y, 0])
                grid.add(rn, rt, ida, idt, sc)
                txt = None
                if not blank:
                    txt = self.mono(cells[i], color=TEXT_LIGHT, size=20)
                    txt.move_to(sc.get_center()); grid.add(txt)
                self.score_cells.append((sc, txt))
                self.id_cells.append((ida, idt))
                self.cell_pos.append(np.array([bx + 0.78, y, 0.0]))
        self.grid = grid
        return grid

    def type_formula(self, text, run_time=1.5, color=GOLD):
        if self.formula_text is not None:
            self.remove(self.formula_text)
        t = self.mono(text, color=color, size=24)
        t.move_to([-5.32 + t.width / 2, 2.02, 0])
        cursor = Rectangle(width=0.13, height=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        cursor.move_to([-5.32, 2.02, 0])
        t.set_opacity(0); self.add(t, cursor)
        self.play_t(t.animate.set_opacity(1),
                    cursor.animate.move_to([t.get_right()[0] + 0.18, 2.02, 0]),
                    run_time=run_time, rate_func=ease_in_out_sine)
        self.remove(cursor)
        self.formula_text = t
        return t

    def result_card(self, label, value, color, pos, big=False, run_time=0.9):
        pos = list(pos) + [0] if len(pos) == 2 else list(pos)
        w, h = (3.9, 1.5) if big else (3.9, 1.05)
        box = RoundedRectangle(corner_radius=0.22, width=w, height=h,
                               fill_color=SURFACE, fill_opacity=0.95,
                               stroke_color=color, stroke_width=3)
        lab = self.mono(label, color=TEXT_MUTED, size=21)
        val = self.label(value, color=color, size=52 if big else 42)
        lab.move_to([pos[0], pos[1] + h / 2 - 0.3, 0])
        val.move_to([pos[0], pos[1] - 0.22, 0])
        g = VGroup(box, lab, val); box.move_to(pos)
        self.rise_in(g, pos, run_time=run_time, drop=1.1)
        return g

    def set_cell_text(self, i, text, color, run_time=0.8):
        sc, old = self.score_cells[i]
        if old is not None:
            self.remove(old)
        t = self.mono(text, color=color, size=20 if len(text) <= 3 else 17)
        t.move_to(sc.get_center()); t.set_opacity(0); self.add(t)
        self.play_t(t.animate.set_opacity(1),
                    sc.animate.set_stroke(color=color, width=3),
                    run_time=run_time, rate_func=smooth)
        self.score_cells[i] = (sc, t)
        return t

    def clear_cell(self, i, run_time=0.7):
        sc, old = self.score_cells[i]
        anims = [sc.animate.set_fill(color=SLATE, opacity=0.35).set_stroke(color=CORAL, width=2.5)]
        if old is not None:
            anims.append(old.animate.set_opacity(0))
        self.play_t(*anims, run_time=run_time, rate_func=smooth)
        if old is not None:
            self.remove(old)
        self.score_cells[i] = (sc, None)

    def pulse_cells(self, idxs, color, run_time=1.6):
        anims = []
        for i in idxs:
            sc, _ = self.score_cells[i]
            dark = {PASTEL_GREEN: "#14532d", CORAL: "#5b2333", CYAN: "#164e63"}.get(color, color)
            anims.append(sc.animate.set_fill(color=dark, opacity=0.62).set_stroke(color=color, width=2.5))
        self.play_t(LaggedStart(*anims, lag_ratio=0.06), run_time=run_time, rate_func=ease_out_cubic)
        for i in idxs:
            if self.score_cells[i][1] is not None:
                self.add(self.score_cells[i][1])

    def construct(self):
        v = self.values; q = v["quiz"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        blanks = [6, 13]                    # indices for sheet rows 8 and 15 (cells[6], cells[13] are "")
        numbered = [i for i in range(20) if i not in blanks]

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Count First: Blanks Stay Blank", color=TEXT_LIGHT, size=52); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 1.6 · Excel verification workbench", color=TEXT_MUTED, size=29); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook ----------
        self.start_beat(beat["B01"])
        head = self.header("Spot the flaw")
        grid = self.build_grid()
        self.rise_in(grid, [-2.85, -0.18, 0], run_time=1.4, drop=2.2)
        claim = self.result_card("illustrative claim", "54.15", CORAL, [4.15, 1.35], big=True)
        sub = self.label("over 20 students", color=TEXT_LIGHT, size=30)
        self.rise_in(sub, [4.15, 0.25, 0], run_time=0.9, drop=0.8)
        tag = self.pill("illustrative · synthetic data", GOLD, size=21)
        self.rise_in(tag, [4.15, -0.55, 0], run_time=0.85, drop=0.8)
        for i in blanks:
            ring = RoundedRectangle(corner_radius=0.1, width=1.6, height=0.6,
                                    fill_opacity=0, stroke_color=CORAL, stroke_width=4)
            ring.move_to(self.cell_pos[i]); self.add(ring)
            self.play_t(Create(ring), run_time=0.7, rate_func=smooth)
            self.hop([ring], run_time=0.55)
            self.fade_out(ring, run_time=0.5)
        qmark = self.label("which cells were invented?", color=GOLD, size=29)
        self.rise_in(qmark, [4.15, -1.6, 0], run_time=0.95, drop=0.8)
        self.hop([claim], run_time=0.6)
        stage = VGroup(head, claim, sub, tag, qmark)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Pause. Guess first.", color=GOLD)
        cards = []
        for j, (val, lab, col) in enumerate([("18", "recorded scores", PASTEL_GREEN),
                                             ("20", "rows in file", CORAL)]):
            x = 2.3 + 3.05 * j
            card = RoundedRectangle(corner_radius=0.25, width=2.7, height=2.5,
                                    fill_color=SURFACE, fill_opacity=0.95,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.95, 0])
            vt = self.label(val, color=col, size=64); vt.move_to([x, 1.45, 0])
            lt = self.label(lab, color=TEXT_MUTED, size=22); lt.move_to([x, 0.35, 0])
            g = VGroup(card, vt, lt); cards.append(g)
            self.rise_in(g, [x, 0.95, 0], run_time=1.0, drop=1.8)
        qtok = VGroup(Circle(radius=0.36, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=36))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([2.3, -0.85, 0]); self.add(qtok)
        for x in (5.35, 2.3):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -0.85, 0.0]), angle=-0.5)
            self.play_t(MoveAlongPath(qtok, path), run_time=1.9, rate_func=ease_in_out_sine)
        zpill = self.pill("zeros typed in: up or down?", GOLD, size=22)
        self.rise_in(zpill, [4.15, -1.85, 0], run_time=0.9, drop=0.8)
        self.hop([self.score_cells[i][0] for i in blanks], run_time=0.6)
        stage = VGroup(head, *cards, qtok, zpill)
        self.end_beat()

        # ---------- B03 COUNT ----------
        self.start_beat(beat["B03"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Count first")
        sels = []
        for block in range(2):
            sel = RoundedRectangle(corner_radius=0.12, width=1.55, height=3.9,
                                   fill_opacity=0, stroke_color=CYAN, stroke_width=4)
            sel.move_to([-5.05 + block * 3.55 + 0.78, -0.72, 0])
            self.add(sel); sels.append(sel)
        self.play_t(*[Create(s) for s in sels], run_time=0.9, rate_func=smooth)
        self.type_formula("=COUNT(B2:B21)", run_time=1.7)
        self.pulse_cells(numbered, PASTEL_GREEN, run_time=2.4)
        card = self.result_card("COUNT(B2:B21)", "18", PASTEL_GREEN, [4.15, 1.15], big=True)
        pill = self.pill("numbers only · blanks dark", PASTEL_GREEN, size=20)
        self.rise_in(pill, [4.15, -0.15, 0], run_time=0.9, drop=0.8)
        self.hop([self.score_cells[i][0] for i in blanks], run_time=0.6)
        nlab = MathTex(r"n = 18", color=TEXT_LIGHT).scale(1.15)
        self.rise_in(nlab, [4.15, -1.35, 0], run_time=0.95, drop=0.8)
        stage = VGroup(head, card, pill, nlab)
        self.sels = sels
        self.end_beat()

        # ---------- B04 COUNTBLANK / COUNTA reconcile ----------
        self.start_beat(beat["B04"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Interrogate the emptiness")
        self.type_formula("=COUNTBLANK(B2:B21)", run_time=1.7)
        self.pulse_cells(blanks, CORAL, run_time=1.1)
        c1 = self.result_card("COUNTBLANK", "2", CORAL, [4.15, 1.95], run_time=0.85)
        self.type_formula("=COUNTA(B2:B21)", run_time=1.5)
        c2 = self.result_card("COUNTA scores", "18", CYAN, [4.15, 0.72], run_time=0.85)
        self.type_formula("=COUNTA(A2:A21)", run_time=1.5)
        anims = [self.id_cells[i][0].animate.set_fill(color="#164e63", opacity=0.62) for i in range(20)]
        self.play_t(LaggedStart(*anims, lag_ratio=0.05), run_time=1.5, rate_func=ease_out_cubic)
        for i in range(20):
            self.add(self.id_cells[i][1])
        c3 = self.result_card("COUNTA ids = rows", "20", PASTEL_BLUE, [4.15, -0.51], run_time=0.85)
        rec = MathTex(r"18 + 2 = 20", color=GOLD).scale(1.25)
        self.rise_in(rec, [4.15, -1.75, 0], run_time=0.95, drop=0.8)
        self.hop([rec], run_time=0.55)
        stage = VGroup(head, c1, c2, c3, rec)
        self.end_beat()

        # ---------- B05 SUM / AVERAGE ----------
        self.start_beat(beat["B05"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Only now, summarise")
        self.type_formula("=SUM(B2:B21)", run_time=1.5)
        c1 = self.result_card("SUM", "1083", CYAN, [4.15, 1.95], run_time=0.85)
        self.type_formula("=AVERAGE(B2:B21)", run_time=1.6)
        self.pulse_cells(numbered, PASTEL_GREEN, run_time=1.6)
        c2 = self.result_card("AVERAGE", "60.17", PASTEL_GREEN, [4.15, 0.55], big=True)
        eq = MathTex(r"\dfrac{1083}{18} = 60.17", color=TEXT_LIGHT).scale(1.05)
        self.rise_in(eq, [4.15, -0.75, 0], run_time=0.95, drop=0.8)
        chips = []
        for j, (lab, col) in enumerate([("median 61", CYAN), ("min 33", GOLD), ("max 82", PASTEL_PURPLE)]):
            p = self.pill(lab, col, size=20)
            self.rise_in(p, [2.25 + 1.95 * j, -1.85, 0], run_time=0.8, drop=0.7)
            chips.append(p)
        self.hop([eq], run_time=0.55)
        self.hop(chips, run_time=0.5)
        stage = VGroup(head, c1, c2, eq, *chips)
        self.end_beat()

        # ---------- B06 verification moment ----------
        self.start_beat(beat["B06"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("The verification moment", color=PASTEL_GREEN)
        c1 = self.result_card("AVERAGE(B2:B21)", "60.17", CYAN, [4.15, 1.95], run_time=0.85)
        self.type_formula("=SUM(B2:B21)/COUNT(B2:B21)", run_time=2.0)
        c2 = self.result_card("check: SUM/COUNT", "60.17", PASTEL_GREEN, [4.15, 0.55], big=True)
        trace = VGroup()
        for block in range(2):
            x0 = -5.05 + block * 3.55 + 0.78
            ln = Line([2.2, 0.55, 0], [x0 + 0.85, -0.65, 0], color=GOLD, stroke_width=3)
            dot = Dot(radius=0.09, color=GOLD).move_to([x0 + 0.85, -0.65, 0])
            trace.add(ln, dot)
        trace.set_opacity(0); self.add(trace)
        self.play_t(trace.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        seal = self.seal_icon(0.52)
        self.rise_in(seal, [4.15, -0.95, 0], run_time=0.95, drop=1.0)
        pill = self.pill("two routes · one denominator", GOLD, size=21)
        self.rise_in(pill, [4.15, -1.95, 0], run_time=0.9, drop=0.8)
        self.hop([seal], run_time=0.55)
        self.hop([c1, c2], run_time=0.55)
        self.play_t(trace.animate.set_opacity(0.35), run_time=0.6, rate_func=smooth)
        self.play_t(trace.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        stage = VGroup(head, c1, c2, trace, seal, pill)
        self.end_beat()

        # ---------- B07 absent text ----------
        self.start_beat(beat["B07"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Test it: type “absent”", color=GOLD)
        self.set_cell_text(blanks[0], "absent", GOLD, run_time=1.1)
        self.type_formula("=COUNTA(B2:B21)", run_time=1.4)
        cards = []
        specs = [("COUNT", "18", PASTEL_GREEN), ("COUNTA", "19", GOLD),
                 ("COUNTBLANK", "1", CORAL), ("AVERAGE", "60.17", PASTEL_GREEN)]
        for j, (lab, val, col) in enumerate(specs):
            c = self.result_card(lab, val, col, [4.15, 2.05 - 1.18 * j], run_time=0.8)
            cards.append(c)
        self.hop([cards[1], cards[2]], run_time=0.55)
        pill = self.pill("text present · never a score", GOLD, size=21)
        self.rise_in(pill, [4.15, -2.35, 0], run_time=0.85, drop=0.7)
        self.hop([cards[3]], run_time=0.6)
        self.hop([self.score_cells[blanks[0]][0]], run_time=0.6)
        stage = VGroup(head, *cards, pill)
        self.end_beat()

        # ---------- B08 zeros trap + undo ----------
        self.start_beat(beat["B08"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("The dangerous edit", color=CORAL)
        self.clear_cell(blanks[0], run_time=0.7)
        for i in blanks:
            self.set_cell_text(i, "0", CORAL, run_time=0.85)
        self.type_formula("=AVERAGE(B2:B21)", run_time=1.4)
        c1 = self.result_card("COUNT", "20", CORAL, [4.15, 2.0], run_time=0.85)
        # mean bar drops
        base = Line([2.7, -1.9, 0], [5.6, -1.9, 0], color=TEXT_MUTED, stroke_width=3)
        bar = Rectangle(width=1.5, height=2.55, fill_color=PASTEL_GREEN, fill_opacity=0.85, stroke_width=0)
        bar.move_to([4.15, -0.62, 0])
        blab = self.label("60.17", color=PASTEL_GREEN, size=36); blab.move_to([4.15, 0.95, 0])
        for m in (base, bar, blab):
            m.set_opacity(0); self.add(m)
        self.play_t(base.animate.set_opacity(1), bar.animate.set_opacity(0.85),
                    blab.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        new_h = 2.55 * 54.15 / 60.17
        nlab = self.label("54.15", color=CORAL, size=36); nlab.move_to([4.15, 0.95, 0])
        nlab.set_opacity(0); self.add(nlab)
        self.play_t(bar.animate.stretch_to_fit_height(new_h).move_to([4.15, -1.9 + new_h / 2, 0])
                    .set_fill(color=CORAL, opacity=0.85),
                    blab.animate.set_opacity(0), nlab.animate.set_opacity(1),
                    run_time=1.6, rate_func=ease_in_out_sine)
        h1 = self.stamp("H1 · blank = zero", CORAL, [4.15, -2.32])
        # undo
        for i in blanks:
            self.clear_cell(i, run_time=0.65)
        self.play_t(bar.animate.stretch_to_fit_height(2.55).move_to([4.15, -0.62, 0])
                    .set_fill(color=PASTEL_GREEN, opacity=0.85),
                    nlab.animate.set_opacity(0), blab.animate.set_opacity(1),
                    h1.animate.set_opacity(0), c1.animate.set_opacity(0),
                    run_time=1.5, rate_func=ease_in_out_sine)
        c2 = self.result_card("AVERAGE restored", "60.17", PASTEL_GREEN, [4.15, 2.0], run_time=0.85)
        stage = VGroup(head, base, bar, blab, nlab, c2)
        self.end_beat()

        # ---------- B09 "" edge ----------
        self.start_beat(beat["B09"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Looks blank ≠ blank", color=GOLD)
        self.type_formula('=IF(B8="","",B8)', run_time=1.7)
        # helper cell beside row 8 (first blank), drawn just right of grid
        helper = Rectangle(width=1.35, height=0.62, fill_color=SLATE, fill_opacity=0.9,
                           stroke_color=GOLD, stroke_width=3)
        helper.move_to([2.0, 1.55, 0])
        hlab = self.mono("helper C8", color=TEXT_MUTED, size=20); hlab.move_to([2.0, 2.12, 0])
        self.rise_in(VGroup(helper, hlab), [2.0, 1.8, 0], run_time=0.95, drop=0.9)
        warn = VGroup(Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(0.42),
                      self.label("!", color=INK_DARK, size=34))
        warn[1].move_to(warn[0].get_center() + DOWN * 0.08)
        warn.move_to([3.3, 1.55, 0])
        self.rise_in(warn, [3.3, 1.55, 0], run_time=0.85, drop=0.9)
        looks = self.pill("cell looks empty", GOLD, size=20)
        self.rise_in(looks, [5.0, 1.55, 0], run_time=0.85, drop=0.8)
        p1 = self.pill("COUNTA counts it ✓", CYAN, size=23)
        self.rise_in(p1, [4.15, 0.45, 0], run_time=0.9, drop=0.8)
        p2 = self.pill("COUNTBLANK counts it ✓", CORAL, size=23)
        self.rise_in(p2, [4.15, -0.5, 0], run_time=0.9, drop=0.8)
        sub = self.label("Inspect contents first.", color=TEXT_LIGHT, size=27)
        self.rise_in(sub, [4.05, -1.6, 0], run_time=0.95, drop=0.8)
        self.hop([helper], run_time=0.55)
        self.hop([p1, p2], run_time=0.55)
        self.hop([warn], run_time=0.55)
        stage = VGroup(head, helper, hlab, warn, looks, p1, p2, sub)
        self.end_beat()

        # ---------- B10 Sheets transfer ----------
        self.start_beat(beat["B10"])
        self.fade_out(stage, run_time=0.8)
        head = self.header("Transfer: Google Sheets", color=CYAN)
        tag = self.pill("equivalent formulas", CYAN, size=21)
        self.rise_in(tag, [4.15, 2.35, 0], run_time=0.85, drop=0.7)
        cards = []
        specs = [("=COUNT(B2:B21)", "COUNT", "18", PASTEL_GREEN),
                 ("=COUNTBLANK(B2:B21)", "COUNTBLANK", "2", CORAL),
                 ("=SUM(B2:B21)", "SUM", "1083", CYAN),
                 ("=AVERAGE(B2:B21)", "AVERAGE", "60.17", PASTEL_GREEN)]
        for j, (formula, lab, val, col) in enumerate(specs):
            self.type_formula(formula, run_time=1.15)
            c = self.result_card(lab, val, col, [4.15, 1.35 - 1.18 * j], run_time=0.75)
            cards.append(c)
        self.hop([cards[-1]], run_time=0.6)
        self.hop([tag], run_time=0.55)
        stage = VGroup(head, tag, *cards)
        self.end_beat()

        # ---------- B11 clinic unanswered ----------
        self.start_beat(beat["B11"])
        self.fade_out(stage, self.grid, self.formula_text, *self.sels, run_time=0.9)
        head = self.header("Your turn — unanswered", color=GOLD)
        tiles = []
        for i in range(10):
            x = -5.3 + 1.55 * (i % 5); y = 1.55 - 1.45 * (i // 5)
            blank = i >= 8
            box = RoundedRectangle(corner_radius=0.16, width=1.35, height=1.15,
                                   fill_color=SLATE if blank else SURFACE2,
                                   fill_opacity=0.45 if blank else 0.95,
                                   stroke_color=CORAL if blank else CYAN, stroke_width=3)
            box.move_to([x, y, 0])
            txt = self.label("blank" if blank else "wait",
                             color=CORAL if blank else TEXT_LIGHT, size=24)
            txt.move_to([x, y, 0]); tiles.append(VGroup(box, txt))
        for t in tiles:
            t.shift(DOWN * 2.2); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.2) for t in tiles],
                                lag_ratio=0.09), run_time=2.4, rate_func=ease_out_cubic)
        self.hop([tiles[8], tiles[9]], run_time=0.6)
        claim = self.result_card("claim · over 10", "14.8 min", CORAL, [-2.2, -1.8], big=True)
        tag = self.pill("synthetic · illustrative", GOLD, size=21)
        self.rise_in(tag, [3.6, 1.55, 0], run_time=0.85, drop=0.8)
        qp = self.pill("denominator?", GOLD, size=26)
        self.rise_in(qp, [3.6, 0.45, 0], run_time=0.85, drop=0.8)
        wp = self.pill("defend it — why?", CYAN, size=24)
        self.rise_in(wp, [3.6, -0.55, 0], run_time=0.85, drop=0.8)
        self.hop([qp], run_time=0.55)
        self.hop([tiles[8], tiles[9]], run_time=0.6)
        self.hop([claim], run_time=0.6)
        stage = VGroup(head, *tiles, claim, tag, qp, wp)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(stage, run_time=0.8)
        seal = self.seal_icon(0.6)
        self.rise_in(seal, [0, 2.2, 0], run_time=1.0, drop=1.4)
        take = self.label("Count. Keep blanks blank. Show n.", color=TEXT_LIGHT, size=46)
        self.slide_in(take, [0, 0.95, 0], run_time=1.1)
        sub = self.label("A blank is information, never a nought.", color=TEXT_MUTED, size=33)
        self.slide_in(sub, [0, -0.12, 0], run_time=1.0)
        rule = Line([-3.1, 0.44, 0], [3.1, 0.44, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.1, rate_func=smooth)
        grp = VGroup(seal, take, sub, rule)
        self.play_t(grp.animate.shift(UP * 0.12), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(grp.animate.shift(DOWN * 0.12), run_time=1.4, rate_func=ease_in_out_sine)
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
