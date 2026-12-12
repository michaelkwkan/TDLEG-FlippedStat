import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Pilot v5 rebuild: one insight (grain decides counts/shares/means), decluttered
# acts, serif/MathTex, layout zones header y~3.3 / stage / equation y~-2.4.
SERIF = "Latin Modern Roman"
BASE_Y = -1.85
BAR_X = [-4.4, -2.2, 0.0, 2.2, 4.4]

class T2_1_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.41,"B02":1.50,"B03":1.32,"B04":1.37,"B05":1.42,"B06":1.60,
                   "B07":1.62,"B08":1.38,"B09":1.42,"B10":1.42,"B11":1.60}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)
    def math(self, tex, color=TEXT_LIGHT, scale=0.9):
        return MathTex(tex, color=color).scale(scale)
    def token(self, text, color, radius=0.36):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1,
                   stroke_color=SLATE, stroke_width=3)
        t = Text(text, font=SERIF, color="#1e1e2e").scale(0.72)
        return VGroup(c, t)
    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)
    def slide_in(self, mob, target, run_time=0.9):
        mob.move_to([min(-7.11 + mob.width/2 + 0.35, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
    def rise_in(self, mob, target, run_time=0.9):
        mob.move_to([target[0], target[1] - 0.45, 0]); mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(1).move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
    def fade_out(self, *mobs, run_time=0.8):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs], run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def hop(self, mobs, run_time=0.5, height=0.2):
        mobs = list(mobs)
        if len(mobs) > 6:  # large groups hop together (sequential would overrun the beat)
            self.play_t(*[m.animate.shift(UP*height) for m in mobs],
                        run_time=run_time/2, rate_func=ease_out_sine)
            self.play_t(*[m.animate.shift(DOWN*height) for m in mobs],
                        run_time=run_time/2, rate_func=ease_in_sine)
            return
        for m in mobs:
            self.play_t(m.animate.shift(UP*height), run_time=run_time/2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN*height), run_time=run_time/2, rate_func=ease_in_sine)
    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)
    def header(self, text, color=CYAN, size=30):
        h = self.label(text, color=color, size=size); h.move_to([0, 3.3, 0])
        h.set_opacity(0); self.add(h)
        self.play_t(h.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        return h
    def swap_label(self, old, new, target, run_time=0.85):
        self.fade_out(old, run_time=0.55)
        self.rise_in(new, target, run_time=run_time)
        return new

    def clinic_bars(self, counts, scale):
        """Bars for the five visit groups; frequent groups (>=3) in gold."""
        bars, labels, ticks = [], [], []
        for i, (x, n) in enumerate(zip(BAR_X, counts)):
            h = max(n * scale, 0.12)
            col = GOLD if i >= 2 else PASTEL_BLUE
            rect = Rectangle(width=1.25, height=h, fill_color=col, fill_opacity=0.9,
                             stroke_color=col, stroke_width=2)
            rect.move_to([x, BASE_Y + h/2, 0]); bars.append(rect)
            lab = self.math(str(n), color=col, scale=0.85)
            lab.move_to([x, BASE_Y + h + 0.34, 0]); labels.append(lab)
            tick = self.math(str(i+1), color=TEXT_MUTED, scale=0.75)
            tick.move_to([x, BASE_Y - 0.34, 0]); ticks.append(tick)
        return bars, labels, ticks

    def construct(self):
        v = self.values; c = v["clinic"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Same People, Two Answers", size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.1 · Data rectangles and encoding", color=TEXT_MUTED, size=28)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 mystery hook ----------
        self.start_beat(beat["B01"])
        head = self.header("synthetic clinic · one month")
        bars, labels, ticks = self.clinic_bars(c["patients"], 0.115)
        base = Line([-5.6, BASE_Y, 0], [5.6, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        rises = []
        for rect, lab in zip(bars, labels):
            target = rect.get_center().copy(); rect.shift(DOWN * (rect.height + 0.4))
            rises.append(rect.animate.move_to(target)); lab.set_opacity(0); self.add(lab)
        self.play_t(LaggedStart(*rises, lag_ratio=0.16), run_time=2.6, rate_func=ease_out_cubic)
        for t in ticks: t.set_opacity(0); self.add(t)
        self.play_t(*[l.animate.set_opacity(1) for l in labels + ticks], run_time=0.9, rate_func=smooth)
        axis_lab = self.label("visits per patient", color=TEXT_MUTED, size=24)
        self.rise_in(axis_lab, [0, BASE_Y - 0.78, 0], run_time=0.8)
        freq_lab = self.label("36 visit at least 3 times", color=GOLD, size=30)
        self.slide_in(freq_lab, [2.2, 2.55, 0], run_time=1.0)
        self.hop(bars[2:], run_time=0.55, height=0.14)
        q1 = self.label("share of patients ?", color=PASTEL_BLUE, size=30)
        q2 = self.label("share of rows ?", color=GOLD, size=30)
        self.slide_in(q1, [-3.1, 1.8, 0], run_time=1.0)
        self.slide_in(q2, [3.1, 1.8, 0], run_time=1.0)
        question = self.label("Minority, majority — or both?", size=38)
        # S2 fix (independent QA 2026-12-12): axis label at BASE_Y-0.78 collided
        # with the bottom line; fade it out as the question rises (same run_time,
        # so beat timing/narration unchanged) and keep it out through B02 predict.
        question.move_to([0, -3.05 - 0.45, 0]); question.set_opacity(0); self.add(question)
        self.play_t(question.animate.set_opacity(1).move_to([0, -3.05, 0]),
                    axis_lab.animate.set_opacity(0),
                    run_time=1.1, rate_func=ease_out_cubic)
        self.remove(axis_lab)
        self.play_t(question.animate.shift(UP*0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(question.animate.shift(DOWN*0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.hook = VGroup(head, base, freq_lab, q1, q2, question, *bars, *labels, *ticks)
        self.bars, self.bar_labels, self.ticks = bars, labels, ticks
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(question, q1, q2, freq_lab, run_time=0.7)
        self.play_t(*[b.animate.set_opacity(0.35) for b in bars],
                    *[l.animate.set_opacity(0.45) for l in labels], run_time=0.8, rate_func=smooth)
        p1 = self.label("of patients: below half?", color=PASTEL_BLUE, size=32)
        p2 = self.label("of rows: above half?", color=GOLD, size=32)
        self.slide_in(p1, [-3.0, 2.45, 0], run_time=1.0)
        self.slide_in(p2, [3.0, 2.45, 0], run_time=1.0)
        pause = self.label("Pause. Commit to an answer.", color=TEXT_LIGHT, size=36)
        self.rise_in(pause, [0, -2.95, 0], run_time=1.0)
        q_tok = self.token("?", GOLD); q_tok.move_to([-3.0, 1.55, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [0, 1.55, 0], angle=-0.5), run_time=2.6, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [3.0, 1.55, 0], angle=-0.5), run_time=2.6, rate_func=ease_in_out_sine)
        self.predict_stage = VGroup(p1, p2, pause, q_tok)
        self.end_beat()

        # ---------- B03 the rectangle ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_stage, head, base, *bars, *labels, *ticks, run_time=0.9)
        head = self.header("synthetic survey · 60 students, 6 variables")
        cols = v["survey"]["cols_names"]
        short = ["id", "faculty", "year", "sleep", "commute", "satisfaction"]
        cw, rh, x0, y0 = 1.72, 0.62, -4.3, 1.55
        cells = VGroup(); col_labs = VGroup()
        for j, name in enumerate(short):
            lab = self.label(name, color=TEXT_MUTED, size=23)
            lab.move_to([x0 + j*cw, y0 + 0.62, 0]); col_labs.add(lab)
        for i in range(5):
            for j in range(6):
                cell = Rectangle(width=cw - 0.08, height=rh - 0.08, fill_color=SURFACE,
                                 fill_opacity=0.85, stroke_color=TEXT_MUTED, stroke_width=1.5)
                cell.move_to([x0 + j*cw, y0 - i*rh, 0]); cells.add(cell)
        dots_lab = self.math(r"\vdots", color=TEXT_MUTED, scale=0.9); dots_lab.move_to([0, y0 - 5*rh + 0.1, 0])
        for m in (cells, col_labs, dots_lab): m.set_opacity(0); self.add(m)
        self.play_t(cells.animate.set_opacity(1), col_labs.animate.set_opacity(1),
                    dots_lab.animate.set_opacity(1), run_time=1.6, rate_func=smooth)
        dim = self.math(r"60 \times 6 = 360\ \text{cells}", color=CYAN, scale=1.0)
        self.rise_in(dim, [0, -2.55, 0], run_time=1.0)
        row_hl = Rectangle(width=6*cw - 0.02, height=rh - 0.02, fill_opacity=0,
                           stroke_color=GOLD, stroke_width=6)
        row_hl.move_to([x0 + 2.5*cw, y0 - rh, 0])
        self.play_t(Create(row_hl), run_time=0.7, rate_func=smooth)
        self.play_t(row_hl.animate.shift(DOWN*rh), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(row_hl.animate.shift(DOWN*rh), run_time=1.4, rate_func=ease_in_out_sine)
        row_lab = self.label("one row = one student", color=GOLD, size=32)
        eq = self.swap_label(dim, row_lab, [0, -2.55, 0])
        col_hl = Rectangle(width=cw - 0.02, height=5*rh - 0.02, fill_opacity=0,
                           stroke_color=CYAN, stroke_width=6)
        col_hl.move_to([x0 + cw, y0 - 2*rh, 0])
        self.fade_out(row_hl, run_time=0.5)
        self.play_t(Create(col_hl), run_time=0.7, rate_func=smooth)
        self.play_t(col_hl.animate.shift(RIGHT*2*cw), run_time=1.8, rate_func=ease_in_out_sine)
        col_lab = self.label("one column = one variable", color=CYAN, size=32)
        eq = self.swap_label(eq, col_lab, [0, -2.55, 0])
        self.fade_out(col_hl, run_time=0.5)
        cell_hl = Rectangle(width=cw - 0.02, height=rh - 0.02, fill_opacity=0,
                            stroke_color=PASTEL_GREEN, stroke_width=6)
        cell_hl.move_to([x0 + 3*cw, y0 - 2*rh, 0])
        self.play_t(Create(cell_hl), run_time=0.7, rate_func=smooth)
        self.play_t(cell_hl.animate.scale(1.18), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(cell_hl.animate.scale(1/1.18), run_time=0.9, rate_func=ease_in_out_sine)
        cell_lab = self.label("one cell = one value", color=PASTEL_GREEN, size=32)
        eq = self.swap_label(eq, cell_lab, [0, -2.55, 0])
        self.rect_stage = VGroup(head, cells, col_labs, dots_lab, cell_hl, eq)
        self.end_beat()

        # ---------- B04 clinic, patient grain ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.rect_stage, run_time=0.9)
        head = self.header("one row = one patient")
        bars, labels, ticks = self.clinic_bars(c["patients"], 0.115)
        base = Line([-5.6, BASE_Y, 0], [5.6, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        rises = []
        for rect, lab in zip(bars, labels):
            target = rect.get_center().copy(); rect.shift(DOWN * (rect.height + 0.4))
            rises.append(rect.animate.move_to(target)); lab.set_opacity(0); self.add(lab)
        self.play_t(LaggedStart(*rises, lag_ratio=0.16), run_time=2.8, rate_func=ease_out_cubic)
        for t in ticks: t.set_opacity(0); self.add(t)
        self.play_t(*[l.animate.set_opacity(1) for l in labels + ticks], run_time=0.9, rate_func=smooth)
        axis_lab = self.label("visits per patient", color=TEXT_MUTED, size=24)
        self.rise_in(axis_lab, [0, BASE_Y - 0.78, 0], run_time=0.8)
        for i in range(5):
            self.hop([bars[i]], run_time=0.45, height=0.12)
        total = self.math(r"20+24+18+12+6 = 80\ \text{patients}", color=TEXT_LIGHT, scale=1.0)
        self.rise_in(total, [0, 2.45, 0], run_time=1.0)
        self.hop(bars[2:], run_time=0.55, height=0.14)
        freq = self.math(r"18+12+6 = 36\ \text{frequent}", color=GOLD, scale=1.0)
        eq = self.swap_label(total, freq, [0, 2.45, 0])
        self.hop(bars[2:], run_time=0.55, height=0.14)
        self.play_t(eq.animate.shift(UP*0.1), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.shift(DOWN*0.1), run_time=0.9, rate_func=ease_in_out_sine)
        self.clinic_head, self.clinic_base, self.clinic_axis, self.clinic_eq = head, base, axis_lab, eq
        self.bars, self.bar_labels, self.ticks = bars, labels, ticks
        self.end_beat()

        # ---------- B05 clinic, visit grain: rows multiply ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.clinic_eq, run_time=0.6)
        head2 = self.label("one row = one visit", color=GOLD, size=30)
        self.swap_label(self.clinic_head, head2, [0, 3.3, 0])
        self.clinic_head = head2
        new_labels = []
        for i, (rect, lab, n) in enumerate(zip(self.bars, self.bar_labels, c["visit_rows"])):
            h = n * 0.062
            new_lab = self.math(str(n), color=GOLD if i >= 2 else PASTEL_BLUE, scale=0.85)
            new_lab.move_to([BAR_X[i], BASE_Y + h + 0.34, 0]); new_lab.set_opacity(0); self.add(new_lab)
            new_labels.append(new_lab)
            self.play_t(rect.animate.stretch_to_fit_height(h).move_to([BAR_X[i], BASE_Y + h/2, 0]),
                        lab.animate.set_opacity(0), new_lab.animate.set_opacity(1),
                        run_time=2.6, rate_func=ease_in_out_sine)
            self.remove(lab)
        self.bar_labels = new_labels
        total = self.math(r"20+48+54+48+30 = 200\ \text{visit rows}", color=TEXT_LIGHT, scale=1.0)
        self.rise_in(total, [0, 2.5, 0], run_time=1.0)
        self.hop(self.bars[2:], run_time=0.55, height=0.14)
        freq = self.math(r"54+48+30 = 132\ \text{frequent rows}", color=GOLD, scale=1.0)
        eq = self.swap_label(total, freq, [0, 2.5, 0])
        self.clinic_eq = eq
        self.end_beat()

        # ---------- B06 formalise the two shares ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.clinic_head, self.clinic_base, self.clinic_axis, self.clinic_eq,
                      *self.bars, *self.bar_labels, *self.ticks, run_time=0.9)
        head = self.header("same 36 people, two denominators")
        def share_bar(y, pct, col, name, frac):
            track = Rectangle(width=8.0, height=0.8, fill_color=SURFACE, fill_opacity=0.8,
                              stroke_color=TEXT_MUTED, stroke_width=2)
            track.move_to([0, y, 0])
            fill = Rectangle(width=8.0*pct/100, height=0.8, fill_color=col, fill_opacity=0.92,
                             stroke_color=col, stroke_width=2)
            fill.move_to([-4.0 + 4.0*pct/100, y, 0])
            lab = self.label(name, color=col, size=30); lab.move_to([-4.0 + lab.width/2, y + 0.78, 0])
            fr = self.math(frac, color=col, scale=1.05); fr.move_to([5.35, y, 0])
            return track, fill, lab, fr
        t1, f1, l1, fr1 = share_bar(1.15, c["share_patients_pct"], PASTEL_BLUE,
                                    "of patients", r"\frac{36}{80}=45\%")
        t2, f2, l2, fr2 = share_bar(-0.95, c["share_rows_pct"], GOLD,
                                    "of visit rows", r"\frac{132}{200}=66\%")
        for m in (t1, l1): m.set_opacity(0); self.add(m)
        self.play_t(t1.animate.set_opacity(1), l1.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        w1 = f1.width; f1.stretch_to_fit_width(0.02); f1.move_to([-3.99, 1.15, 0]); self.add(f1)
        self.play_t(f1.animate.stretch_to_fit_width(w1).move_to([-4.0 + w1/2, 1.15, 0]),
                    run_time=2.2, rate_func=ease_out_cubic)
        self.rise_in(fr1, [5.35, 1.15, 0], run_time=0.9)
        for m in (t2, l2): m.set_opacity(0); self.add(m)
        self.play_t(t2.animate.set_opacity(1), l2.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        w2 = f2.width; f2.stretch_to_fit_width(0.02); f2.move_to([-3.99, -0.95, 0]); self.add(f2)
        self.play_t(f2.animate.stretch_to_fit_width(w2).move_to([-4.0 + w2/2, -0.95, 0]),
                    run_time=2.4, rate_func=ease_out_cubic)
        self.rise_in(fr2, [5.35, -0.95, 0], run_time=0.9)
        half = DashedLine([0, 1.95, 0], [0, -1.75, 0], color=TEXT_MUTED, stroke_width=3, dash_length=0.14)
        self.play_t(Create(half), run_time=1.0, rate_func=smooth)
        half_lab = self.label("half", color=TEXT_MUTED, size=24)
        self.rise_in(half_lab, [0, 2.25, 0], run_time=0.7)
        verdict = self.label("Neither answer is wrong.", size=34)
        self.rise_in(verdict, [0, -2.6, 0], run_time=1.0)
        self.play_t(verdict.animate.shift(UP*0.12), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(verdict.animate.shift(DOWN*0.12), run_time=1.4, rate_func=ease_in_out_sine)
        self.share_stage = VGroup(head, t1, f1, l1, fr1, t2, f2, l2, fr2, half, half_lab, verdict)
        self.end_beat()

        # ---------- B07 trap: one duplicated row ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.share_stage, run_time=0.9)
        head = self.header("synthetic survey · one row copied by accident")
        dots = []
        for i in range(60):
            col, row = i % 10, i // 10
            d = Dot(radius=0.21, color=GOLD if i < 13 else PASTEL_BLUE, fill_opacity=0.95)
            d.move_to([-3.35 + col*0.72, 1.55 - row*0.62, 0]); dots.append(d)
        grp = VGroup(*dots); grp.set_opacity(0); self.add(grp)
        self.play_t(grp.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        arts_lab = self.label("Arts students in gold", color=GOLD, size=26)
        self.rise_in(arts_lab, [-1.1, 2.45, 0], run_time=0.8)
        before = self.math(r"\hat{p}=\frac{13}{60}\approx21.7\%,\quad n=60", color=TEXT_LIGHT, scale=1.0)
        self.rise_in(before, [0, -2.55, 0], run_time=1.0)
        self.hop(dots[:13], run_time=0.5, height=0.12)
        dup = Dot(radius=0.21, color=GOLD, fill_opacity=0.95)
        dup.move_to(dots[0].get_center()); self.add(dup)
        ring = Circle(radius=0.34, color=CORAL, stroke_width=4); ring.move_to([4.55, 0.35, 0])
        self.play_t(self.arc_to(dup, [4.55, 0.35, 0], angle=-0.45), run_time=2.4, rate_func=ease_in_out_sine)
        self.play_t(Create(ring), run_time=0.9, rate_func=smooth)
        dup_lab = self.label("the copy", color=CORAL, size=26)
        self.rise_in(dup_lab, [4.55, 1.05, 0], run_time=0.8)
        after = self.math(r"\hat{p}=\frac{14}{61}\approx23.0\%,\quad n=61", color=CORAL, scale=1.0)
        eq = self.swap_label(before, after, [0, -2.55, 0])
        self.play_t(ring.animate.scale(1.2), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1/1.2), run_time=1.0, rate_func=ease_in_out_sine)
        nobody = self.label("Nobody switched faculty.", size=32)
        eq2 = self.swap_label(eq, nobody, [0, -2.55, 0])
        self.dup_stage = VGroup(head, grp, arts_lab, dup, ring, dup_lab, eq2)
        self.end_beat()

        # ---------- B08 reshape wide -> long ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.dup_stage, run_time=0.9)
        head = self.header("synthetic gradebook · wide form")
        wide_x, wide_y, cw, rh = -3.55, 1.35, 1.55, 0.72
        wide_cells, mark_dots = VGroup(), []
        headers = ["id", "quiz1", "quiz2", "quiz3"]
        for j, name in enumerate(headers):
            lab = self.label(name, color=TEXT_MUTED, size=24)
            lab.move_to([wide_x + j*cw, wide_y + 0.62, 0]); wide_cells.add(lab)
        for i in range(3):
            for j in range(4):
                cell = Rectangle(width=cw - 0.08, height=rh - 0.08, fill_color=SURFACE,
                                 fill_opacity=0.9, stroke_color=TEXT_MUTED, stroke_width=1.5)
                cell.move_to([wide_x + j*cw, wide_y - i*rh, 0]); wide_cells.add(cell)
                if j == 0:
                    lab = self.math(str(i+1), color=TEXT_LIGHT, scale=0.8)
                    lab.move_to(cell.get_center()); wide_cells.add(lab)
                else:
                    d = Dot(radius=0.13, color=PASTEL_GREEN, fill_opacity=0.95)
                    d.move_to(cell.get_center()); mark_dots.append(d)
        wide_cells.set_opacity(0); self.add(wide_cells)
        self.play_t(wide_cells.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        for d in mark_dots: d.set_opacity(0); self.add(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1) for d in mark_dots], lag_ratio=0.12),
                    run_time=1.8, rate_func=smooth)
        wide_lab = self.math(r"3\ \text{rows} \times 4\ \text{columns}", color=CYAN, scale=0.95)
        self.rise_in(wide_lab, [-1.2, -1.55, 0], run_time=0.9)
        # long grid on the right
        long_x, long_y, lw, lh = 3.15, 1.95, 1.12, 0.42
        long_cells, long_labs = VGroup(), VGroup()
        for j, name in enumerate(["id", "quiz", "mark"]):
            lab = self.label(name, color=TEXT_MUTED, size=23)
            lab.move_to([long_x + j*lw, long_y + 0.45, 0]); long_labs.add(lab)
        long_centres = []
        for i in range(9):
            for j in range(3):
                cell = Rectangle(width=lw - 0.06, height=lh - 0.05, fill_color=SURFACE,
                                 fill_opacity=0.9, stroke_color=TEXT_MUTED, stroke_width=1.2)
                cell.move_to([long_x + j*lw, long_y - i*lh, 0]); long_cells.add(cell)
            sid = self.math(str(i//3 + 1), color=TEXT_LIGHT, scale=0.62)
            sid.move_to([long_x, long_y - i*lh, 0]); long_labs.add(sid)
            qz = self.math(str(i % 3 + 1), color=CYAN, scale=0.62)
            qz.move_to([long_x + lw, long_y - i*lh, 0]); long_labs.add(qz)
            long_centres.append([long_x + 2*lw, long_y - i*lh, 0])
        head2 = self.label("long form · quiz is a variable", color=PASTEL_GREEN, size=30)
        eq = self.swap_label(head, head2, [0, 3.3, 0]); head = head2
        for m in (long_cells, long_labs): m.set_opacity(0); self.add(m)
        self.play_t(long_cells.animate.set_opacity(1), long_labs.animate.set_opacity(1),
                    run_time=1.4, rate_func=smooth)
        self.play_t(LaggedStart(*[self.arc_to(d, tgt, angle=-0.35)
                                  for d, tgt in zip(mark_dots, long_centres)], lag_ratio=0.1),
                    run_time=3.6, rate_func=ease_in_out_sine)
        long_lab = self.math(r"9\ \text{rows} \times 3\ \text{columns}", color=PASTEL_GREEN, scale=0.95)
        eq = self.swap_label(wide_lab, long_lab, [0, -2.55, 0])
        self.fade_out(wide_cells, run_time=0.8)
        long_grp = VGroup(long_cells, long_labs, *mark_dots)
        self.play_t(long_grp.animate.shift(LEFT*3.4), run_time=1.8, rate_func=ease_in_out_sine)
        scale_lab = self.math(r"60\ \text{students} \times 3\ \text{quizzes} = 180\ \text{rows}",
                              color=TEXT_LIGHT, scale=1.0)
        eq = self.swap_label(eq, scale_lab, [1.9, -2.55, 0])
        for d in mark_dots:  # count the nine long rows one by one
            self.hop([d], run_time=0.4, height=0.1)
        self.play_t(eq.animate.shift(UP*0.1), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.shift(DOWN*0.1), run_time=1.0, rate_func=ease_in_out_sine)
        self.long_grp, self.long_dots, self.long_eq, self.long_head = long_grp, mark_dots, eq, head
        self.end_beat()

        # ---------- B09 denominators for means ----------
        self.start_beat(beat["B09"])
        head2 = self.label("the denominator behind a mean", color=CYAN, size=30)
        self.swap_label(self.long_head, head2, [0, 3.3, 0]); head = head2
        self.play_t(self.long_grp.animate.shift(LEFT*2.6), run_time=1.6,
                    rate_func=ease_in_out_sine)  # clear the right side for equations
        missing = [self.long_dots[1], self.long_dots[4], self.long_dots[8]]
        crosses = VGroup()
        for d in missing:
            x = VGroup(Line([-0.11, -0.11, 0], [0.11, 0.11, 0], color=CORAL, stroke_width=4),
                       Line([-0.11, 0.11, 0], [0.11, -0.11, 0], color=CORAL, stroke_width=4))
            x.move_to(d.get_center()); crosses.add(x)
        self.play_t(*[d.animate.set_opacity(0.15) for d in missing], run_time=1.0, rate_func=smooth)
        self.play_t(LaggedStart(*[Create(x) for x in crosses], lag_ratio=0.25), run_time=1.4, rate_func=smooth)
        miss_lab = self.label("3 marks missing", color=CORAL, size=28)
        self.rise_in(miss_lab, [-1.73, 2.85, 0], run_time=0.9)
        eq1 = self.math(r"180 - 3 = 177\ \text{marks}", color=TEXT_LIGHT, scale=1.05)
        eq = self.swap_label(self.long_eq, eq1, [3.3, 1.35, 0])
        mean1 = self.label("mean denominator: 177", color=PASTEL_GREEN, size=30)  # serif Text: no latex for new MathTex
        self.rise_in(mean1, [3.3, 0.35, 0], run_time=1.0)
        box = RoundedRectangle(corner_radius=0.18, width=5.2, height=0.95, fill_opacity=0,
                               stroke_color=PASTEL_GREEN, stroke_width=3)
        box.move_to([3.3, 0.35, 0])
        self.play_t(Create(box), run_time=0.8, rate_func=smooth)
        self.play_t(mean1.animate.scale(1.07), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(mean1.animate.scale(1/1.07), run_time=0.9, rate_func=ease_in_out_sine)
        mean2 = self.math(r"\frac{200\ \text{visits}}{80\ \text{patients}} = 2.5", color=GOLD, scale=1.0)
        self.rise_in(mean2, [3.3, -1.15, 0], run_time=1.0)
        grain_lab = self.label("Grain chooses the denominator.", size=34)
        self.rise_in(grain_lab, [0, -2.7, 0], run_time=1.0)
        self.play_t(box.animate.scale(1.06), run_time=1.2, rate_func=ease_in_out_sine)
        self.play_t(box.animate.scale(1/1.06), run_time=1.2, rate_func=ease_in_out_sine)
        self.play_t(grain_lab.animate.shift(UP*0.1), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(grain_lab.animate.shift(DOWN*0.1), run_time=0.9, rate_func=ease_in_out_sine)
        self.mean_stage = VGroup(head, self.long_grp, crosses, miss_lab, eq, mean1, box, mean2, grain_lab)
        self.end_beat()

        # ---------- B10 harder variant, unanswered ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.mean_stage, run_time=0.9)
        head = self.header("synthetic air stations · 24 hours")
        dots, hollow, hollow_mobs = [], {(0, 5), (1, 11), (2, 3), (2, 17), (3, 20)}, []
        for r in range(4):
            lab = self.label(f"station {r+1}", color=TEXT_MUTED, size=23)
            lab.move_to([-5.85, 1.5 - r*0.85, 0]); lab.set_opacity(0); self.add(lab); dots.append(lab)
            for k in range(24):
                if (r, k) in hollow:
                    d = Circle(radius=0.11, color=CORAL, stroke_width=3, fill_opacity=0)
                    hollow_mobs.append(d)
                else:
                    d = Dot(radius=0.11, color=CYAN, fill_opacity=0.9)
                d.move_to([-4.6 + k*0.42, 1.5 - r*0.85, 0]); dots.append(d)
        grp = VGroup(*dots); grp.set_opacity(0); self.add(grp)
        self.play_t(grp.animate.set_opacity(1), run_time=1.8, rate_func=smooth)
        self.play_t(*[d.animate.set_fill(opacity=0) for d in hollow_mobs],
                    run_time=0.4, rate_func=smooth)  # group fade made fills solid
        miss_lab = self.label("5 readings missing", color=CORAL, size=28)
        self.rise_in(miss_lab, [0, 2.45, 0], run_time=0.9)
        q_lab = self.label("Long-form rows = ?", size=36)
        self.rise_in(q_lab, [0, -1.85, 0], run_time=1.0)
        q_toks = VGroup(*[self.token("?", GOLD, radius=0.32) for _ in range(3)])
        for i, qt in enumerate(q_toks): qt.move_to([-1.6 + 1.6*i, -2.75, 0])
        q_toks.set_opacity(0); self.add(q_toks)
        self.play_t(q_toks.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        q2 = self.label("Rows carrying a reading = ?", size=36)
        q_lab = self.swap_label(q_lab, q2, [0, -1.85, 0])
        self.hop(list(q_toks), run_time=0.6, height=0.18)
        q3 = self.label("Stack sleep, commute, satisfaction?", size=34)
        q_lab = self.swap_label(q_lab, q3, [0, -1.85, 0])
        self.play_t(q_toks.animate.shift(UP*0.14), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(q_toks.animate.shift(DOWN*0.14), run_time=1.5, rate_func=ease_in_out_sine)
        self.air_stage = VGroup(head, grp, miss_lab, q_lab, q_toks)
        self.end_beat()

        # ---------- B11 takeaway ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.air_stage, run_time=0.9)
        rows_motif = VGroup()
        for i in range(3):
            rect = Rectangle(width=3.6, height=0.42, fill_color=PASTEL_BLUE, fill_opacity=0.85,
                             stroke_color=PASTEL_BLUE, stroke_width=2)
            rect.move_to([-2.6, 2.15 - i*0.62, 0]); rows_motif.add(rect)
        rows_motif.set_opacity(0); self.add(rows_motif)
        self.play_t(rows_motif.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        split = VGroup()
        for i in range(9):
            rect = Rectangle(width=1.05, height=0.34, fill_color=GOLD, fill_opacity=0.9,
                             stroke_color=GOLD, stroke_width=2)
            rect.move_to([1.6 + (i % 3)*1.3, 2.15 - (i//3)*0.55, 0]); split.add(rect)
        starts = [r.get_center().copy() for r in split]
        for r in split: r.move_to([-2.6, 1.55, 0]); r.set_opacity(0); self.add(r)
        self.play_t(LaggedStart(*[r.animate.set_opacity(1).move_to(s) for r, s in zip(split, starts)],
                                lag_ratio=0.12), run_time=2.6, rate_func=ease_in_out_sine)
        take = self.label("Name the grain before the number.", size=44)
        self.slide_in(take, [0, 0.35, 0], run_time=1.3)
        sub = self.label("What does one row represent?", color=TEXT_MUTED, size=34)
        self.slide_in(sub, [0, -0.5, 0], run_time=1.2)
        rule = Line([-2.8, -0.08, 0], [2.8, -0.08, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.2, rate_func=smooth)
        self.play_t(take.animate.shift(UP*0.12), sub.animate.shift(UP*0.12), rule.animate.shift(UP*0.12),
                    run_time=1.8, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN*0.12), sub.animate.shift(DOWN*0.12), rule.animate.shift(DOWN*0.12),
                    run_time=1.8, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(rows_motif, split, take, sub, rule)
        self.end_beat()

        # ---------- B12 credits ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit2 = self.label("by the Department of Statistics and Data Science", size=32)
        credit3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=32)
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
