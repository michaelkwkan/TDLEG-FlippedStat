import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)
# v5 rebuild, awareness-only: identifiability from combinations.
SERIF = "DejaVu Serif"
ROW_Y = [2.05 - 0.82 * i for i in range(6)]
COL_X = [-0.55, 1.10, 2.75, 4.40]
CELL_W, CELL_H = 1.55, 0.74

def slot_offsets(count, wide=False):
    cols = min(count, 7 if wide else 4)
    rows = (count + cols - 1) // cols
    out = []
    for k in range(count):
        r, c = divmod(k, cols)
        in_row = min(cols, count - r * cols)
        out.append(((c - (in_row - 1) / 2) * 0.26, ((rows - 1) / 2 - r) * 0.27))
    return out

class T2_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.0,"B02":1.24,"B03":1.25,"B04":1.18,"B05":1.17,"B06":1.17,"B07":0.86,"B08":1.19,"B09":1.16,"B10":0.95,"B11":1.14,"B12":1.22}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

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

    def hop(self, mobs, run_time=0.5, height=0.18):
        if not mobs:
            return
        self.play_t(*[m.animate.shift(UP * height) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_out_sine)
        self.play_t(*[m.animate.shift(DOWN * height) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_sine)

    def sway(self, mobs, run_time=2.4, dy=0.07):
        self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                    run_time=run_time / 2, rate_func=ease_in_out_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def header(self, text, color=CYAN, size=32, y=3.38):
        h = self.label(text, color=color, size=size)
        self.slide_in(h, [0.9, y, 0], run_time=1.1)
        return h

    def cell_rect(self, x, y, w=CELL_W, opacity=0.45):
        r = Rectangle(width=w, height=CELL_H, fill_color=SURFACE,
                      fill_opacity=opacity, stroke_color=TEXT_MUTED, stroke_width=2)
        r.move_to([x, y, 0])
        return r

    def construct(self):
        v = self.values
        cells = v["cells"]
        matrix, facs = cells["matrix"], cells["faculties"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # dot entries in faculty/year order, with satisfaction subgroup
        sat_by_cell = {}
        for sc in v["satisfaction_split"]["cells"]:
            sat_by_cell.setdefault((sc["faculty"], sc["year"]), []).append(sc)
        entries = []
        for i, fac in enumerate(facs):
            for j in range(4):
                subgroups = []
                for sc in sat_by_cell.get((fac, j + 1), []):
                    subgroups += [sc] * sc["count"]
                for k in range(matrix[i][j]):
                    entries.append({"fac": i, "year": j, "slot": k,
                                    "sat": subgroups[k] if k < len(subgroups) else None})
        assert len(entries) == 60
        self.entries = entries

        def cell_pos(e):
            off = slot_offsets(matrix[e["fac"]][e["year"]])[e["slot"]]
            return [COL_X[e["year"]] + off[0], ROW_Y[e["fac"]] + off[1], 0]

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("No Names, Still One Person", color=TEXT_LIGHT, size=52)
        title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.7", color=TEXT_MUTED, size=30)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: names rubbed out ----------
        self.start_beat(beat["B01"])
        sign = self.label("SYNTHETIC · n = 60", color=GOLD, size=22)
        self.slide_in(sign, [-5.20, 3.38, 0], run_time=1.1)
        self.sign = sign
        dots = []
        for idx, e in enumerate(entries):
            d = Dot(radius=0.14, color=PASTEL_BLUE, fill_opacity=0.95)
            p = (idx * 37) % 60
            d.move_to([-2.7 + (p % 10) * 0.6, 2.45, 0])
            e["mob"] = d; dots.append(d)
        drops = []
        for idx, e in enumerate(entries):
            p = (idx * 37) % 60
            drops.append(e["mob"].animate.move_to(
                [-2.7 + (p % 10) * 0.6, 1.55 - (p // 10) * 0.58, 0]))
        self.play_t(LaggedStart(*drops, lag_ratio=0.03), run_time=3.6, rate_func=ease_out_bounce)
        tags = VGroup()
        for tx in (-3.6, -1.8, 0.0, 1.8, 3.6):
            chip = RoundedRectangle(corner_radius=0.16, width=1.45, height=0.52,
                                    fill_color=GOLD, fill_opacity=1, stroke_width=0)
            tx_lab = self.label("name", color=INK_DARK, size=24)
            grp = VGroup(chip, tx_lab); grp.move_to([tx, 2.62, 0]); tags.add(grp)
        self.fade_in(tags, run_time=1.0)
        self.play_t(tags.animate.shift(RIGHT * 3.2).set_opacity(0),
                    run_time=2.6, rate_func=ease_in_cubic)
        self.remove(tags)
        gone = self.label("names removed", color=TEXT_MUTED, size=28)
        self.slide_in(gone, [3.9, 3.38, 0], run_time=1.0)
        self.gone = gone
        question = self.label("Singled out — or not?", color=TEXT_LIGHT, size=38)
        self.slide_in(question, [0, -2.35, 0], run_time=1.2)
        self.sway(dots[::2], run_time=2.4, dy=0.06)
        self.sway([question], run_time=2.2, dy=0.09)
        self.dots = dots
        self.question = question
        self.end_beat()

        # ---------- B02 predict over empty grid ----------
        self.start_beat(beat["B02"])
        grid = VGroup(*[self.cell_rect(COL_X[j], ROW_Y[i], opacity=0.30)
                        for i in range(6) for j in range(4)])
        self.fade_in(grid, opacity=0.85, run_time=1.8)
        self.play_t(*[d.animate.set_opacity(0.05) for d in dots],
                    question.animate.set_opacity(0), self.gone.animate.set_opacity(0), run_time=1.0, rate_func=smooth)
        self.remove(question)
        fac_labels = VGroup()
        for i, fac in enumerate(facs):
            lab = self.label(fac, color=TEXT_MUTED, size=25)
            lab.move_to([-3.05, ROW_Y[i], 0]); fac_labels.add(lab)
        year_labels = VGroup()
        for j in range(4):
            lab = self.label(f"Year {j + 1}", color=TEXT_MUTED, size=25)
            lab.move_to([COL_X[j], 2.68, 0]); year_labels.add(lab)
        self.fade_in(fac_labels, opacity=0.75, run_time=1.0)
        self.fade_in(year_labels, opacity=0.75, run_time=0.9)
        pq = self.label("Exactly one student: how many cells?", color=TEXT_LIGHT, size=24)
        self.slide_in(pq, [1.9, 3.38, 0], run_time=1.2)
        pause = self.label("Pause. Guess first.", color=GOLD, size=30)
        self.slide_in(pause, [-4.55, -2.72, 0], run_time=1.0)
        q_tok = VGroup(Circle(radius=0.34, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                       self.label("?", color=INK_DARK, size=36))
        q_tok.move_to([-2.2, -2.72, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [1.2, -2.72, 0], angle=-0.35),
                    run_time=3.0, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [4.6, -2.72, 0], angle=-0.35),
                    run_time=3.0, rate_func=ease_in_out_sine)
        self.grid, self.fac_labels, self.year_labels = grid, fac_labels, year_labels
        self.predict_mobs = VGroup(pq, pause, q_tok)
        self.end_beat()

        # ---------- B03 faculty alone ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_mobs, self.gone, run_time=0.9)
        self.play_t(grid.animate.set_opacity(0.08),
                    fac_labels.animate.set_opacity(1),
                    year_labels.animate.set_opacity(0),
                    *[d.animate.set_opacity(0.95) for d in dots],
                    run_time=1.0, rate_func=smooth)
        head = self.header("faculty alone", y=3.38)
        moves = []
        per_fac = {}
        for e in entries:
            k = per_fac.get(e["fac"], 0); per_fac[e["fac"]] = k + 1
            total = cells["faculty_totals"][e["fac"]]
            x = 1.92 + (k - (total - 1) / 2) * 0.47
            moves.append(e["mob"].animate.move_to([x, ROW_Y[e["fac"]], 0]))
        self.play_t(LaggedStart(*moves, lag_ratio=0.02), run_time=4.6, rate_func=ease_in_out_sine)
        totals = VGroup()
        for i, total in enumerate(cells["faculty_totals"]):
            lab = self.label(str(total), color=CYAN, size=30)
            lab.move_to([5.72, ROW_Y[i], 0]); totals.add(lab)
        self.fade_in(totals, run_time=1.2)
        self.hop([e["mob"] for e in entries if e["fac"] == 4], run_time=0.7, height=0.16)
        self.hop([e["mob"] for e in entries if e["fac"] == 0], run_time=0.7, height=0.16)
        self.sway(dots, run_time=2.6, dy=0.05)
        self.head, self.totals = head, totals
        self.end_beat()

        # ---------- B04 add year: exact cells ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.head, self.totals, run_time=0.9)
        head = self.header("faculty × year", y=3.38)
        self.play_t(grid.animate.set_opacity(1), year_labels.animate.set_opacity(1),
                    run_time=1.2, rate_func=smooth)
        moves = [e["mob"].animate.scale(0.68).move_to(cell_pos(e)) for e in entries]
        self.play_t(LaggedStart(*moves, lag_ratio=0.02), run_time=5.2, rate_func=ease_in_out_sine)
        self.sway(dots, run_time=2.6, dy=0.045)
        self.sway([head], run_time=2.0, dy=0.07)
        self.head = head
        self.end_beat()

        # ---------- B05 count: singletons ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.head, run_time=0.8)
        counts = VGroup()
        for i in range(6):
            for j in range(4):
                c = matrix[i][j]
                lab = self.label(str(c), color=CORAL if c == 1 else TEXT_MUTED, size=21)
                lab.move_to([COL_X[j] + 0.60, ROW_Y[i] + 0.23, 0]); counts.add(lab)
        self.fade_in(counts, run_time=2.2)
        sum1 = self.header("21 occupied · 3 empty", color=TEXT_LIGHT, size=34)
        rings = VGroup(); singleton_dots = []
        for e in entries:
            if matrix[e["fac"]][e["year"]] == 1:
                ring = Circle(radius=0.27, color=CORAL, stroke_width=4)
                ring.move_to(e["mob"].get_center()); rings.add(ring)
                singleton_dots.append(e["mob"])
        self.play_t(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.22),
                    *[d.animate.set_color(CORAL) for d in singleton_dots],
                    run_time=2.6, rate_func=smooth)
        self.fade_out(sum1, run_time=0.7)
        sum2 = self.header("16 below five · 7 alone", color=CORAL, size=34)
        alone = None
        self.hop(singleton_dots, run_time=0.8, height=0.15)
        self.play_t(rings.animate.scale(1.18), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(rings.animate.scale(1 / 1.18), run_time=1.4, rate_func=ease_in_out_sine)
        self.hop(singleton_dots, run_time=0.8, height=0.15)
        self.sway([sum2], run_time=2.2, dy=0.07)
        self.counts, self.rings, self.head, self.alone = counts, rings, sum2, alone
        self.singleton_dots = singleton_dots
        self.end_beat()

        # ---------- B06 satisfaction split ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.head, self.alone, self.counts, self.rings, run_time=1.0)
        chips = VGroup()
        for text, col in (("faculty", CYAN), ("year", PASTEL_BLUE), ("satisfaction", PASTEL_PURPLE)):
            chip = RoundedRectangle(corner_radius=0.18, width=2.5, height=0.62,
                                    fill_color=SURFACE, fill_opacity=1,
                                    stroke_color=col, stroke_width=3)
            lab = self.label(text, color=col, size=27)
            chips.add(VGroup(chip, lab))
        chips.arrange(RIGHT, buff=0.45); chips.move_to([0.9, 3.30, 0])
        for grp in chips:
            grp.shift(DOWN * 0.5).set_opacity(0)
        self.add(chips)
        self.play_t(LaggedStart(*[g.animate.shift(UP * 0.5).set_opacity(1) for g in chips],
                                lag_ratio=0.25), run_time=2.2, rate_func=ease_out_cubic)
        self.play_t(chips.animate.arrange(RIGHT, buff=0.12).move_to([0.9, 3.30, 0]),
                    grid.animate.set_opacity(0),
                    fac_labels.animate.set_opacity(0), year_labels.animate.set_opacity(0),
                    run_time=1.6, rate_func=ease_in_out_sine)
        # exact 43 columns, sizes descending
        sat_sorted = sorted(v["satisfaction_split"]["cells"],
                            key=lambda c: (-c["count"], c["faculty"], c["year"], c["satisfaction"]))
        col_of = {}
        for ci, sc in enumerate(sat_sorted):
            col_of[(sc["faculty"], sc["year"], sc["satisfaction"])] = ci
        seen_in_col = {}
        moves = []; sat_singletons = []
        for e in entries:
            sc = e["sat"]
            ci = col_of[(sc["faculty"], sc["year"], sc["satisfaction"])]
            k = seen_in_col.get(ci, 0); seen_in_col[ci] = k + 1
            x = -5.90 + ci * (11.80 / 42)
            y = -1.78 + k * 0.30
            moves.append(e["mob"].animate.move_to([x, y, 0]))
            if sc["count"] == 1:
                sat_singletons.append(e["mob"])
        self.play_t(LaggedStart(*moves, lag_ratio=0.015), run_time=5.6, rate_func=ease_in_out_sine)
        base = Line([-6.25, -2.05, 0], [6.25, -2.05, 0], color=TEXT_MUTED, stroke_width=3)
        self.play_t(Create(base), run_time=1.2, rate_func=smooth)
        self.play_t(*[d.animate.set_color(CORAL) for d in sat_singletons],
                    run_time=1.2, rate_func=smooth)
        lab43 = self.label("43 occupied cells", color=TEXT_LIGHT, size=34)
        self.slide_in(lab43, [-3.4, 1.55, 0], run_time=1.1)
        lab31 = self.label("31 singletons", color=CORAL, size=34)
        self.slide_in(lab31, [3.4, 1.55, 0], run_time=1.1)
        klab = self.label("smallest cell = 1 · no k-anonymity", color=GOLD, size=30)
        self.slide_in(klab, [0, 2.45, 0], run_time=1.1)
        self.hop(sat_singletons, run_time=0.8, height=0.13)
        self.sway([lab43, lab31], run_time=2.4, dy=0.07)
        self.hop(sat_singletons, run_time=0.8, height=0.13)
        self.sway([klab], run_time=2.2, dy=0.07)
        self.b06_mobs = VGroup(chips, base, lab43, lab31, klab)
        self.sat_singletons = sat_singletons
        self.end_beat()

        # ---------- B07 merge, then suppress ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.b06_mobs, run_time=1.0)
        self.play_t(*[d.animate.set_color(PASTEL_BLUE) for d in dots],
                    fac_labels.animate.set_opacity(1),
                    run_time=0.9, rate_func=smooth)
        merged_grid = VGroup()
        for i in range(6):
            merged_grid.add(self.cell_rect(COL_X[0], ROW_Y[i]))
            merged_grid.add(self.cell_rect(COL_X[1], ROW_Y[i]))
            merged_grid.add(self.cell_rect(3.575, ROW_Y[i], w=3.20))
        self.fade_in(merged_grid, opacity=0.9, run_time=1.4)
        self.fade_out(grid, year_labels, run_time=0.7)
        myears = VGroup()
        for text, x in (("Year 1", COL_X[0]), ("Year 2", COL_X[1]), ("Years 3 + 4", 3.575)):
            lab = self.label(text, color=TEXT_MUTED, size=25)
            lab.move_to([x, 2.68, 0]); myears.add(lab)
        self.fade_in(myears, run_time=1.0)
        head = self.header("merge Years 3 + 4", y=3.38)
        merged_matrix = cells["merged_y34"]["matrix"]
        seen = {}; moves = []
        for e in entries:
            g = 0 if e["year"] == 0 else 1 if e["year"] == 1 else 2
            key = (e["fac"], g); k = seen.get(key, 0); seen[key] = k + 1
            cx = [COL_X[0], COL_X[1], 3.575][g]
            off = slot_offsets(merged_matrix[e["fac"]][g], wide=(g == 2))[k]
            moves.append(e["mob"].animate.move_to([cx + off[0], ROW_Y[e["fac"]] + off[1], 0]))
        self.play_t(LaggedStart(*moves, lag_ratio=0.02), run_time=4.8, rate_func=ease_in_out_sine)
        mcount = self.label("12 of 17 below five", color=CORAL, size=32)
        self.slide_in(mcount, [0.4, -2.78, 0], run_time=1.1)
        self.sway(dots, run_time=2.2, dy=0.04)
        # split back and suppress
        self.fade_out(head, mcount, myears, merged_grid, run_time=1.0)
        grid2 = VGroup(*[self.cell_rect(COL_X[j], ROW_Y[i]) for i in range(6) for j in range(4)])
        self.fade_in(grid2, opacity=0.9, run_time=1.0)
        self.fade_in(year_labels, run_time=0.8)
        head2 = self.header("suppress small cells", y=3.38)
        moves = [e["mob"].animate.move_to(cell_pos(e)) for e in entries]
        self.play_t(LaggedStart(*moves, lag_ratio=0.02), run_time=4.2, rate_func=ease_in_out_sine)
        supp = VGroup(); dim = []
        for i in range(6):
            for j in range(4):
                c = matrix[i][j]
                if 0 < c < 5:
                    lab = self.label("<5", color=GOLD, size=30)
                    lab.move_to([COL_X[j], ROW_Y[i], 0]); supp.add(lab)
                elif c >= 5:
                    lab = self.label(str(c), color=PASTEL_GREEN, size=26)
                    lab.move_to([COL_X[j] + 0.58, ROW_Y[i] + 0.20, 0]); supp.add(lab)
        for e in entries:
            if 0 < matrix[e["fac"]][e["year"]] < 5:
                dim.append(e["mob"].animate.set_opacity(0.13))
        self.play_t(*dim, run_time=1.6, rate_func=smooth)
        self.fade_in(supp, run_time=1.8)
        policy = self.label("threshold 5 = policy choice", color=GOLD, size=30)
        self.slide_in(policy, [0.4, -2.78, 0], run_time=1.1)
        self.grid, self.head = grid2, head2
        self.b07_mobs = VGroup(supp, policy)
        self.end_beat()

        # ---------- B08 Cap. 486 principles orbit ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.head, self.b07_mobs, self.grid, self.fac_labels,
                      self.year_labels, self.sign, *dots, run_time=1.2)
        sources = self.label("e-Legislation · PCPD · CUHK", color=TEXT_MUTED, size=27)
        self.slide_in(sources, [0, 3.42, 0], run_time=1.1)
        disc = Circle(radius=1.08, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        cap = self.label("Cap. 486", color=INK_DARK, size=28); cap.move_to([0, 0.28, 0])
        sch = self.label("Schedule 1", color=INK_DARK, size=22); sch.move_to([0, -0.30, 0])
        centre = VGroup(disc, cap, sch); centre.scale(0.2).set_opacity(0); self.add(centre)
        self.play_t(centre.animate.scale(5).set_opacity(1), run_time=1.8, rate_func=ease_out_cubic)
        names = [("Purpose and manner", "of collection"), ("Accuracy and duration", "of retention"),
                 ("Use of personal data", ""), ("Security of personal", "data"),
                 ("Information to be", "generally available"), ("Access to personal", "data")]
        cols = [CYAN, PASTEL_BLUE, PASTEL_GREEN, PASTEL_PURPLE, GOLD, CORAL]
        chips = VGroup()
        for idx, ((l1, l2), col) in enumerate(zip(names, cols)):
            chip = RoundedRectangle(corner_radius=0.20, width=3.90, height=0.90,
                                    fill_color=SURFACE, fill_opacity=1,
                                    stroke_color=col, stroke_width=3)
            num = VGroup(Circle(radius=0.27, fill_color=col, fill_opacity=1, stroke_width=0),
                         self.label(str(idx + 1), color=INK_DARK, size=28))
            num.move_to([-1.58, 0, 0])
            t1 = self.label(l1, color=TEXT_LIGHT, size=18); t1.move_to([0.30, 0.17 if l2 else 0, 0])
            parts = [chip, num, t1]
            if l2:
                t2 = self.label(l2, color=TEXT_LIGHT, size=18); t2.move_to([0.30, -0.20, 0])
                parts.append(t2)
            grp = VGroup(*parts)
            ang = np.deg2rad(90 - idx * 60)
            grp.move_to([4.35 * np.cos(ang), 2.02 * np.sin(ang), 0])
            chips.add(grp)
        starts = [g.get_center().copy() for g in chips]
        for g in chips:
            g.move_to([0, 0, 0]).set_opacity(0)
        self.add(chips)
        self.play_t(LaggedStart(*[g.animate.move_to(s).set_opacity(1)
                                  for g, s in zip(chips, starts)], lag_ratio=0.22),
                    run_time=4.2, rate_func=ease_out_cubic)
        disclaimer = self.label("Awareness only — not legal advice · Ordinance prevails",
                                color=GOLD, size=29)
        self.slide_in(disclaimer, [0, -2.80, 0], run_time=1.2)
        for g in chips:
            self.hop([g], run_time=0.55, height=0.12)
        orbit = VGroup(chips, centre)
        self.play_t(Rotate(orbit, angle=0.02, about_point=ORIGIN),
                    run_time=2.4, rate_func=ease_in_out_sine)
        self.play_t(Rotate(orbit, angle=-0.04, about_point=ORIGIN),
                    run_time=3.2, rate_func=ease_in_out_sine)
        self.play_t(Rotate(orbit, angle=0.02, about_point=ORIGIN),
                    run_time=2.4, rate_func=ease_in_out_sine)
        self.b08_mobs = VGroup(sources, orbit, disclaimer)
        self.end_beat()

        # ---------- B09 invented citation trap ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.b08_mobs, run_time=1.0)
        card = RoundedRectangle(corner_radius=0.28, width=7.8, height=2.5,
                                fill_color=SURFACE, fill_opacity=1,
                                stroke_color=TEXT_MUTED, stroke_width=3)
        card.move_to([0, 0.85, 0])
        illus = self.label("illustrative — invented citation", color=GOLD, size=26)
        illus.move_to([0, 1.78, 0])
        claim = self.label("§ ?   upload permitted", color=TEXT_LIGHT, size=42)
        claim.move_to([0, 0.92, 0])
        sub = self.label("section number: unverifiable", color=TEXT_MUTED, size=27)
        sub.move_to([0, 0.12, 0])
        card_grp = VGroup(card, illus, claim, sub)
        card_grp.shift(DOWN * 1.6).set_opacity(0); self.add(card_grp)
        self.play_t(card_grp.animate.shift(UP * 1.6).set_opacity(1),
                    run_time=1.9, rate_func=ease_out_cubic)
        self.sway([card_grp], run_time=2.4, dy=0.08)
        x1 = Line([-3.5, 1.95, 0], [3.5, -0.25, 0], color=CORAL, stroke_width=7)
        x2 = Line([-3.5, -0.25, 0], [3.5, 1.95, 0], color=CORAL, stroke_width=7)
        self.play_t(Create(x1), run_time=1.1, rate_func=smooth)
        self.play_t(Create(x2), run_time=1.1, rate_func=smooth)
        self.play_t(VGroup(card_grp, x1, x2).animate.scale(0.55).shift(UP * 1.5).set_opacity(0),
                    run_time=2.0, rate_func=ease_in_cubic)
        self.remove(card_grp, x1, x2)
        head = self.header("check official sources", y=3.38)
        discs = VGroup()
        for text, x, col in (("e-Legislation", -3.6, CYAN), ("PCPD", 0.0, PASTEL_GREEN),
                             ("CUHK", 3.6, GOLD)):
            disc = Circle(radius=0.78, fill_color=SURFACE, fill_opacity=1,
                          stroke_color=col, stroke_width=4)
            mark = self.label("✓", color=col, size=44)
            lab = self.label(text, color=TEXT_LIGHT, size=30); lab.move_to([0, -1.25, 0])
            grp = VGroup(disc, mark, lab); grp.move_to([x, -0.35, 0]); discs.add(grp)
        rises = []
        for g in discs:
            target = g.get_center().copy(); g.shift(DOWN * 2.4).set_opacity(0)
            rises.append(g.animate.move_to(target).set_opacity(1))
        self.add(discs)
        self.play_t(LaggedStart(*rises, lag_ratio=0.25), run_time=2.8, rate_func=ease_out_cubic)
        for g in discs:
            self.hop([g], run_time=0.6, height=0.14)
        self.sway(list(discs), run_time=2.4, dy=0.06)
        for g in discs:
            self.hop([g], run_time=0.6, height=0.14)
        self.b09_mobs = VGroup(head, discs)
        self.end_beat()

        # ---------- B10 upload gate ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.b09_mobs, run_time=1.0)
        head = self.header("the upload gate", y=3.38)
        pillar_l = Line([0.2, -2.35, 0], [0.2, 2.35, 0], color=CYAN, stroke_width=7)
        pillar_r = Line([1.15, -2.35, 0], [1.15, 2.35, 0], color=CYAN, stroke_width=7)
        arch = ArcBetweenPoints([0.2, 2.35, 0], [1.15, 2.35, 0], angle=-1.2, color=CYAN)
        arch.set_stroke(width=7)
        self.play_t(Create(pillar_l), Create(pillar_r), run_time=1.6, rate_func=smooth)
        self.play_t(Create(arch), run_time=1.1, rate_func=smooth)
        specs = [("✓", "synthetic", PASTEL_GREEN, 2.25, True),
                 ("✓", "approved open", PASTEL_GREEN, 0.85, True),
                 ("!", "real marks", CORAL, -0.55, False),
                 ("?", "unsure", GOLD, -1.95, False)]
        tokens = []
        for mark_text, text, col, y, passes in specs:
            tok = VGroup(Circle(radius=0.46, fill_color=SURFACE, fill_opacity=1,
                                stroke_color=col, stroke_width=4),
                         self.label(mark_text, color=col, size=40))
            lab = self.label(text, color=TEXT_LIGHT, size=27)
            grp = VGroup(tok, lab); tok.move_to([0, 0.28, 0]); lab.move_to([0, -0.42, 0])
            grp.move_to([-4.7, y, 0]); grp.set_opacity(0); self.add(grp)
            tokens.append((grp, y, passes, col))
        self.play_t(LaggedStart(*[g.animate.set_opacity(1) for g, _, _, _ in tokens],
                                lag_ratio=0.2), run_time=1.8, rate_func=smooth)
        for grp, y, passes, col in tokens:
            if passes:
                self.play_t(grp.animate.move_to([3.9, y, 0]),
                            run_time=3.0, rate_func=ease_in_out_sine)
                self.hop([grp], run_time=0.55, height=0.13)
            else:
                self.play_t(grp.animate.move_to([-1.05, y, 0]),
                            run_time=2.2, rate_func=ease_in_out_sine)
                self.play_t(grp.animate.move_to([-4.7, y, 0]),
                            run_time=1.7, rate_func=ease_out_cubic)
        self.sway([g for g, _, p, _ in tokens if p], run_time=2.2, dy=0.06)
        self.b10_mobs = VGroup(head, pillar_l, pillar_r, arch,
                               *[g for g, _, _, _ in tokens])
        self.end_beat()

        # ---------- B11 hall variant, unsolved ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.b10_mobs, run_time=1.0)
        grid3 = VGroup(*[self.cell_rect(COL_X[j], ROW_Y[i], opacity=0.28)
                         for i in range(6) for j in range(4)])
        self.fade_in(grid3, opacity=0.8, run_time=1.4)
        dots2 = []
        for e in entries:
            d = Dot(radius=0.095, color=PASTEL_BLUE, fill_opacity=0.55)
            d.move_to(cell_pos(e)); dots2.append(d)
        self.fade_in(VGroup(*dots2), opacity=0.8, run_time=1.6)
        fac2 = VGroup(*[self.label(f, color=TEXT_MUTED, size=25).move_to([-3.05, ROW_Y[i], 0])
                        for i, f in enumerate(facs)])
        year2 = VGroup(*[self.label(f"Year {j + 1}", color=TEXT_MUTED, size=25).move_to([COL_X[j], 2.68, 0])
                         for j in range(4)])
        self.fade_in(fac2, opacity=0.8, run_time=0.9)
        self.fade_in(year2, opacity=0.8, run_time=0.8)
        hall = VGroup(RoundedRectangle(corner_radius=0.18, width=2.2, height=0.66,
                                       fill_color=SURFACE, fill_opacity=1,
                                       stroke_color=PASTEL_PURPLE, stroke_width=3),
                      self.label("+ hall", color=PASTEL_PURPLE, size=30))
        hall.move_to([0.4, 4.35, 0]); self.add(hall)
        self.play_t(hall.animate.move_to([0.4, 3.30, 0]),
                    run_time=2.0, rate_func=ease_out_bounce)
        vq = self.label("Lone cells: shrink, stay, or multiply?", color=TEXT_LIGHT, size=35)
        self.slide_in(vq, [0.4, -2.68, 0], run_time=1.2)
        q_tok = VGroup(Circle(radius=0.34, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                       self.label("?", color=INK_DARK, size=36))
        q_tok.move_to([-3.6, 3.30, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [-1.7, 3.30, 0], angle=-0.4),
                    run_time=2.8, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [2.6, 3.30, 0], angle=-1.05),
                    run_time=2.8, rate_func=ease_in_out_sine)
        self.hop([hall], run_time=0.6, height=0.13)
        self.b11_mobs = VGroup(grid3, VGroup(*dots2), fac2, year2, hall, vq, q_tok)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.b11_mobs, run_time=1.0)
        take = self.label("Names off does not mean unfindable.", color=TEXT_LIGHT, size=43)
        self.slide_in(take, [0, 1.05, 0], run_time=1.3)
        sub = self.label("Inspect the smallest cells before sharing.", color=TEXT_MUTED, size=34)
        self.slide_in(sub, [0, 0.05, 0], run_time=1.2)
        rule = Line([-3.1, 0.55, 0], [3.1, 0.55, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        lone = VGroup()
        for k in range(7):
            d = Dot(radius=0.09, color=CORAL, fill_opacity=1)
            ring = Circle(radius=0.23, color=CORAL, stroke_width=3)
            grp = VGroup(d, ring); grp.move_to([-2.4 + k * 0.8, -0.95, 0]); lone.add(grp)
        self.fade_in(lone, run_time=1.4)
        self.hop(list(lone), run_time=0.7, height=0.14)
        aware = self.label("Awareness only · Ordinance prevails", color=GOLD, size=28)
        self.slide_in(aware, [0, -1.85, 0], run_time=1.1)
        self.sway([take, sub, rule], run_time=2.6, dy=0.07)
        self.takeaway = VGroup(take, sub, rule, lone, aware)
        self.end_beat()

        # ---------- B13 credits ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit1.move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32)
        credit2.move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong",
                             color=TEXT_MUTED, size=32)
        credit3.move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
