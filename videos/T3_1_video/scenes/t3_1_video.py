import pathlib, sys, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Rebuild v5: ONE insight — a percentage/rate is a numerator relative to a
# named base (denominator); changing the base changes the answer even when
# the numerator never moves. Deck examples only (values.json).
SERIF = "DejaVu Serif"
INK_DARK = "#1e1e2e"

class T3_1_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.65,"B02":1.74,"B03":1.90,"B04":1.88,"B05":1.53,
                   "B06":1.91,"B07":1.72,"B08":1.95,"B09":1.92,"B10":1.75,
                   "B11":1.79,"B12":1.78,"B13":1.72}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def fade_out(self, *mobs, run_time=0.6):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs], run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def clear_stage(self, run_time=0.6):
        if self.mobjects:
            self.fade_out(*list(self.mobjects), run_time=run_time)

    def slide_in(self, mob, target, run_time=0.8):
        mob.move_to([-7.11 + mob.width / 2 + 0.35, target[1], 0])
        if mob.get_center()[0] > target[0]:
            mob.move_to([target[0] - 2.0, target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def header(self, text, color=CYAN, size=32, y=3.25):
        return self.slide_in(self.label(text, color=color, size=size), [0, y, 0], run_time=0.8)

    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def token(self, text, color, radius=0.42):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
        t = Text(str(text), font=SERIF, color=INK_DARK).scale(0.58)
        if t.width > radius * 1.75:
            t.scale(radius * 1.75 / t.width)
        return VGroup(c, t)

    def pill(self, text, color, width=3.6, height=0.95, size=30):
        box = RoundedRectangle(corner_radius=0.28, width=width, height=height,
                               fill_color=SURFACE, fill_opacity=1, stroke_color=color, stroke_width=4)
        t = self.label(text, color=color, size=size)
        if t.width > width - 0.35:
            t.scale((width - 0.35) / t.width)
        return VGroup(box, t)

    def hop(self, mobs, run_time=0.6, height=0.18):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def arc(self, mob, target, run_time=1.4, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        self.play_t(MoveAlongPath(mob, path), run_time=run_time, rate_func=ease_in_out_sine)

    def drop_in(self, mob, dy=1.7, run_time=0.9):
        mob.shift(UP * dy); self.add(mob)
        self.play_t(mob.animate.shift(DOWN * dy), run_time=run_time, rate_func=ease_out_bounce)
        return mob

    def construct(self):
        v = self.values
        L = v["loans"]; S = v["screening"]; R = v["rates"]; C = v["change"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        rng = random.Random(31)

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Name the Denominator", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 3.1 · Tables, rates and percentages", color=TEXT_MUTED, size=29)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: two headlines, one cell ----------
        self.start_beat(beat["B01"])
        self.header("one cell · two headlines", color=GOLD, size=32)
        card1 = self.pill("90.6% applied as individuals", CORAL, width=5.5, height=1.05, size=31)
        card1.move_to([-3.05, 1.55, 0]); self.drop_in(card1, dy=1.5, run_time=0.9)
        card2 = self.pill("41.1% were renters", CYAN, width=5.5, height=1.05, size=31)
        card2.move_to([3.05, 1.55, 0]); self.drop_in(card2, dy=1.5, run_time=0.9)
        cell = self.token("3,496", GOLD, radius=0.62); cell.move_to([0, 0.05, 0])
        self.drop_in(cell, dy=1.6, run_time=1.0)
        clab = self.label("the same shared cell", color=GOLD, size=28)
        self.slide_in(clab, [0, -0.95, 0], run_time=0.7)
        for x, col in ((-3.05, CORAL), (3.05, CYAN)):
            slot = RoundedRectangle(corner_radius=0.22, width=3.3, height=0.85,
                                    fill_opacity=0, stroke_color=col, stroke_width=4)
            slot.move_to([x, -1.95, 0]); slot.set_fill(opacity=0); slot.set_stroke(opacity=0); self.add(slot)
            q = self.label("of whom?", color=col, size=29); q.move_to([x, -1.95, 0])
            q.set_opacity(0); self.add(q)
            self.play_t(slot.animate.set_stroke(opacity=1), q.animate.set_opacity(1),
                        run_time=0.7, rate_func=smooth)
        self.arc(cell, [-3.05, 0.05, 0], run_time=1.2, angle=0.4)
        self.arc(cell, [3.05, 0.05, 0], run_time=1.4, angle=-0.35)
        self.arc(cell, [0, 0.05, 0], run_time=1.2, angle=0.4)
        for x, col in ((-3.05, CORAL), (3.05, CYAN)):
            qt = self.token("?", col, radius=0.34); qt.move_to([x + 1.35, -1.95, 0])
            self.drop_in(qt, dy=0.9, run_time=0.7)
        self.hop([cell], run_time=0.7, height=0.2)
        self.end_beat()

        # ---------- B02 predict: which base is larger share ----------
        self.start_beat(beat["B02"])
        self.clear_stage()
        q1 = self.label("Which base gives the larger share?", color=TEXT_LIGHT, size=38)
        q2 = self.label("Pause. Commit first.", color=GOLD, size=31)
        q1.move_to([0, 2.35, 0]); q2.move_to([0, 1.6, 0])
        card = VGroup(q1, q2); card.shift(DOWN * 1.6)
        self.play_t(card.animate.shift(UP * 1.6), run_time=1.1, rate_func=ease_out_cubic)
        # denominator bars proportional to 3858 vs 8505 (scale: 8505 -> 4.6 wide)
        for y, n, lab, col in ((0.35, L["rent_total"], "3,858 renters", CORAL),
                               (-0.85, L["individual_total"], "8,505 individual applicants", CYAN)):
            w = 4.6 * n / L["individual_total"]
            bar = Rectangle(width=w, height=0.62, fill_color=col, fill_opacity=0.9, stroke_color=col)
            bar.move_to([-4.9 + w / 2, y, 0]); bar.set_opacity(0); self.add(bar)
            self.play_t(bar.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
            t = self.label(lab, color=col, size=27)
            self.slide_in(t, [-4.9 + w + 1.55 if w < 3 else 2.85, y, 0], run_time=0.7)
        cell = self.token("3,496", GOLD, radius=0.5); cell.move_to([-5.55, 1.05, 0]); self.add(cell)
        self.arc(cell, [-5.55, -0.2, 0], run_time=1.6, angle=0.5)
        qtok = self.token("?", GOLD, radius=0.4); qtok.move_to([-3.4, -1.95, 0]); self.add(qtok)
        path = ArcBetweenPoints(qtok.get_center(), np.array([3.4, -1.95, 0]), angle=-0.3)
        self.play_t(MoveAlongPath(qtok, path), run_time=3.2, rate_func=ease_in_out_sine)
        self.hop([cell], run_time=0.6, height=0.15)
        self.end_beat()

        # ---------- B03 loans cross-tab ----------
        self.start_beat(beat["B03"])
        self.clear_stage()
        self.header("loans table · n = 10,000", size=32)
        cols = ["rent", "mortgage", "own"]; rows = ["individual", "joint"]
        cells = [[L["cells"]["individual_rent"], L["cells"]["individual_mortgage"], L["cells"]["individual_own"]],
                 [L["cells"]["joint_rent"], L["cells"]["joint_mortgage"], L["cells"]["joint_own"]]]
        xs = [-2.6, 0.1, 2.8]; ys = [1.15, -0.25]
        for j, cname in enumerate(cols):
            t = self.label(cname, color=TEXT_MUTED, size=27)
            self.slide_in(t, [xs[j], 2.15, 0], run_time=0.55)
        for i, rname in enumerate(rows):
            t = self.label(rname, color=TEXT_MUTED, size=27)
            self.slide_in(t, [-4.85, ys[i], 0], run_time=0.55)
        shared = None
        for i in range(2):
            for j in range(3):
                hot = (i == 0 and j == 0)
                box = RoundedRectangle(corner_radius=0.16, width=2.35, height=1.1,
                                       fill_color=GOLD if hot else SURFACE, fill_opacity=0.95 if hot else 1,
                                       stroke_color=GOLD if hot else TEXT_MUTED, stroke_width=5 if hot else 2)
                txt = self.label(f"{cells[i][j]:,}", color=INK_DARK if hot else TEXT_LIGHT, size=32)
                g = VGroup(box, txt); g.move_to([xs[j], ys[i], 0])
                self.drop_in(g, dy=1.3, run_time=0.55)
                if hot:
                    shared = g
        ring = Circle(radius=0.80, stroke_color=CORAL, stroke_width=6, fill_opacity=0)
        ring.move_to([xs[0], ys[0], 0]); ring.set_fill(opacity=0); ring.set_stroke(opacity=0); self.add(ring)
        self.play_t(ring.animate.set_stroke(opacity=1), run_time=0.7, rate_func=smooth)
        self.hop([shared], run_time=0.6, height=0.14)
        m1 = self.pill("row margin 8,505", CYAN, width=3.9, height=0.8, size=27)
        m1.move_to([-2.9, -1.75, 0]); self.drop_in(m1, dy=1.2, run_time=0.8)
        m2 = self.pill("column margin 3,858", CORAL, width=4.3, height=0.8, size=27)
        m2.move_to([2.7, -1.75, 0]); self.drop_in(m2, dy=1.2, run_time=0.8)
        rival = self.label("rival bases", color=GOLD, size=27)
        self.slide_in(rival, [0, -2.6, 0], run_time=0.6)
        self.end_beat()

        # ---------- B04 fixed numerator, growing denominator ----------
        self.start_beat(beat["B04"])
        self.clear_stage()
        self.header("numerator frozen · base grows", color=GOLD, size=32)
        stages = [(L["rent_total"], "of 3,858 renters", "90.6%", CORAL),
                  (L["individual_total"], "of 8,505 individual applicants", "41.1%", CYAN),
                  (L["N"], "of all 10,000 loans", "35.0%", PASTEL_PURPLE)]
        x0 = -5.6; scale = 9.6 / L["N"]
        num_w = L["cell"] * scale
        for k, (n, lab, pct, col) in enumerate(stages):
            y = 1.55 - k * 1.55
            outline = Rectangle(width=n * scale, height=0.78, fill_color=col, fill_opacity=0.22,
                                stroke_color=col, stroke_width=4)
            outline.move_to([x0 + n * scale / 2, y, 0])
            outline.set_fill(opacity=0); outline.set_stroke(opacity=0); self.add(outline)
            self.play_t(outline.animate.set_fill(opacity=0.22).set_stroke(opacity=1),
                        run_time=0.9, rate_func=ease_out_cubic)
            num = Rectangle(width=num_w, height=0.78, fill_color=GOLD, fill_opacity=0.95, stroke_color=GOLD)
            num.move_to([x0 + num_w / 2, y, 0]); num.shift(UP * 1.1); self.add(num)
            self.play_t(num.animate.shift(DOWN * 1.1), run_time=0.8, rate_func=ease_out_bounce)
            t = self.label(lab, color=col, size=26)
            self.slide_in(t, [x0 + n * scale / 2, y + 0.68, 0], run_time=0.6)
            p = self.token(pct, col, radius=0.52); p.move_to([5.35, y, 0])
            self.drop_in(p, dy=1.0, run_time=0.7)
        nlab = self.label("same 3,496 every time", color=GOLD, size=28)
        self.slide_in(nlab, [x0 + num_w / 2, -2.55, 0], run_time=0.7)
        self.end_beat()

        # ---------- B05 formalise conditioning ----------
        self.start_beat(beat["B05"])
        self.clear_stage()
        self.header("conditioning = naming the base", size=32)
        eqs = [("P(individual | rent)", "3,496 / 3,858", "90.6%", CORAL, 1.35, -1.68, 2.15),
               ("P(rent | individual)", "3,496 / 8,505", "41.1%", CYAN, -0.55, -2.16, 3.1)]
        for lhs, frac, pct, col, y, ring_x, ring_w in eqs:
            a = self.label(lhs, color=TEXT_LIGHT, size=36); a.move_to([-3.55, y, 0])
            self.drop_in(a, dy=1.2, run_time=0.8)
            eq = self.label("=", color=TEXT_MUTED, size=36); eq.move_to([0.3, y, 0])
            eq.set_opacity(0); self.add(eq)
            self.play_t(eq.animate.set_opacity(1), run_time=0.45, rate_func=smooth)
            f = self.label(frac, color=col, size=36); f.move_to([2.35, y, 0])
            self.drop_in(f, dy=1.2, run_time=0.8)
            p = self.token(pct, col, radius=0.55); p.move_to([5.05, y, 0])
            self.drop_in(p, dy=1.0, run_time=0.7)
            ring = RoundedRectangle(corner_radius=0.3, width=ring_w, height=0.95,
                                    fill_opacity=0, stroke_color=GOLD, stroke_width=5)
            ring.move_to([ring_x, y, 0]); ring.set_fill(opacity=0); ring.set_stroke(opacity=0); self.add(ring)
            self.play_t(ring.animate.set_stroke(opacity=1), run_time=0.6, rate_func=smooth)
            self.hop([ring], run_time=0.5, height=0.1)
        note = self.label("after the bar = the base", color=GOLD, size=30)
        self.slide_in(note, [0, -1.95, 0], run_time=0.8)
        swap = self.label("swap the group, swap the question", color=CORAL, size=29)
        self.slide_in(swap, [0, -2.65, 0], run_time=0.8)
        self.end_beat()

        # ---------- B06 standardised bars ----------
        self.start_beat(beat["B06"])
        self.clear_stage()
        self.header("rescale each group to 100%", size=32)
        groups = [("rent", L["rent_total"], L["joint_counts"]["rent"], "9.4%", CORAL),
                  ("mortgage", L["mortgage_total"], L["joint_counts"]["mortgage"], "19.8%", GOLD),
                  ("own", L["own_total"], L["joint_counts"]["own"], "13.5%", CYAN)]
        xs = [-3.9, 0.0, 3.9]; base_y = -1.55; max_h = 3.3
        bars = []
        for (name, total, joint, pct, col), x in zip(groups, xs):
            h = max_h * total / L["mortgage_total"]
            jh = h * joint / total
            indiv = Rectangle(width=1.9, height=h - jh, fill_color=PASTEL_BLUE, fill_opacity=0.85,
                              stroke_color=PASTEL_BLUE)
            indiv.move_to([x, base_y + (h - jh) / 2, 0])
            joint_r = Rectangle(width=1.9, height=jh, fill_color=col, fill_opacity=0.95, stroke_color=col)
            joint_r.move_to([x, base_y + (h - jh) + jh / 2, 0])
            g = VGroup(indiv, joint_r); g.shift(DOWN * 1.4); self.add(g)
            self.play_t(g.animate.shift(UP * 1.4), run_time=0.8, rate_func=ease_out_bounce)
            cnt = self.label(f"{joint:,} joint", color=col, size=26)
            self.slide_in(cnt, [x, base_y + h + 0.42, 0], run_time=0.55)
            lab = self.label(name, color=TEXT_LIGHT, size=28)
            self.slide_in(lab, [x, base_y - 0.45, 0], run_time=0.55)
            bars.append((indiv, joint_r, cnt, x, joint / total, pct, col))
        # morph to equal heights: individual part shrinks/grows, joint share on top
        anims = []
        for indiv, joint_r, cnt, x, share, pct, col in bars:
            jh = max_h * share; ih = max_h - jh
            anims.append(indiv.animate.stretch_to_fit_height(ih).move_to([x, base_y + ih / 2, 0]))
            anims.append(joint_r.animate.stretch_to_fit_height(jh).move_to([x, base_y + ih + jh / 2, 0]))
            anims.append(cnt.animate.move_to([x, base_y + max_h + 0.42, 0]).set_opacity(0))
        self.play_t(*anims, run_time=2.4, rate_func=ease_in_out_sine)
        for indiv, joint_r, cnt, x, share, pct, col in bars:
            p = self.label(f"{pct} joint", color=col, size=28)
            self.slide_in(p, [x, base_y + max_h + 0.42, 0], run_time=0.55)
        note = self.label("association in these loans · not a cause", color=TEXT_MUTED, size=26)
        self.slide_in(note, [0, -2.62, 0], run_time=0.7)
        self.end_beat()

        # ---------- B07 synthetic screening pool ----------
        self.start_beat(beat["B07"])
        self.clear_stage()
        self.header("synthetic screening study", color=GOLD, size=32)
        src1 = self.pill("100 with condition", PASTEL_GREEN, width=4.2, height=0.9, size=28)
        src1.move_to([-3.9, 1.7, 0]); self.drop_in(src1, dy=1.3, run_time=0.8)
        src2 = self.pill("900 without it", TEXT_MUTED, width=4.2, height=0.9, size=28)
        src2.move_to([-3.9, -0.55, 0]); self.drop_in(src2, dy=1.3, run_time=0.8)
        pool = RoundedRectangle(corner_radius=0.3, width=4.3, height=2.9, fill_color=SURFACE,
                                fill_opacity=1, stroke_color=CYAN, stroke_width=4)
        pool.move_to([3.55, 0.55, 0]); pool.shift(DOWN * 1.4); self.add(pool)
        self.play_t(pool.animate.shift(UP * 1.4), run_time=0.9, rate_func=ease_out_bounce)
        plab = self.label("positive pool", color=CYAN, size=29)
        self.slide_in(plab, [3.55, 2.35, 0], run_time=0.6)
        # token streams: 9 green + 9 coral dots (each dot = 10 people, schematic count)
        for col, start, rows_y in ((PASTEL_GREEN, [-1.6, 1.7, 0], (1.35, 0.9)),
                                   (CORAL, [-1.6, -0.55, 0], (0.25, -0.2))):
            dots = VGroup(); finals = []
            for i in range(9):
                d = Dot(radius=0.16, color=col); d.move_to(start); dots.add(d)
                finals.append(np.array([2.35 + (i % 5) * 0.55, rows_y[i // 5] if i < 5 else rows_y[1], 0]))
            self.add(dots)
            self.play_t(LaggedStart(*[d.animate.move_to(f) for d, f in zip(dots, finals)], lag_ratio=0.09),
                        run_time=2.2, rate_func=ease_in_out_sine)
        t90 = self.label("90 true", color=PASTEL_GREEN, size=28)
        self.slide_in(t90, [2.55, -1.35, 0], run_time=0.6)
        f90 = self.label("90 false", color=CORAL, size=28)
        self.slide_in(f90, [4.55, -1.35, 0], run_time=0.6)
        half = self.token("50%", GOLD, radius=0.58); half.move_to([3.55, -2.25, 0])
        self.drop_in(half, dy=0.9, run_time=0.8)
        sens = self.label("sensitivity 90%", color=PASTEL_GREEN, size=27)
        self.slide_in(sens, [-3.9, 0.62, 0], run_time=0.6)
        self.end_beat()

        # ---------- B08 same 90, different bases ----------
        self.start_beat(beat["B08"])
        self.clear_stage()
        self.header("same 90 · different bases", color=GOLD, size=32)
        rows = [("90 / 100", "base: with condition", "90%", PASTEL_GREEN, 1.45),
                ("90 / 180", "base: tested positive", "50%", CYAN, -0.35)]
        for frac, lab, pct, col, y in rows:
            f = self.label(frac, color=TEXT_LIGHT, size=42); f.move_to([-3.9, y, 0])
            self.drop_in(f, dy=1.2, run_time=0.8)
            bar = Rectangle(width=3.4, height=0.62, fill_color=col, fill_opacity=0.25,
                            stroke_color=col, stroke_width=4)
            bar.move_to([0.35, y, 0]); bar.set_fill(opacity=0); bar.set_stroke(opacity=0); self.add(bar)
            self.play_t(bar.animate.set_fill(opacity=0.25).set_stroke(opacity=1),
                        run_time=0.7, rate_func=smooth)
            fill = Rectangle(width=3.4 * (0.9 if pct == "90%" else 0.5), height=0.62,
                             fill_color=col, fill_opacity=0.95, stroke_color=col)
            fill.move_to([-1.35 + fill.width / 2, y, 0]); fill.shift(UP * 0.9); self.add(fill)
            self.play_t(fill.animate.shift(DOWN * 0.9), run_time=0.8, rate_func=ease_out_bounce)
            p = self.token(pct, col, radius=0.55); p.move_to([3.15, y, 0])
            self.drop_in(p, dy=1.0, run_time=0.7)
            t = self.label(lab, color=col, size=27)
            self.slide_in(t, [0.35, y - 0.68, 0], run_time=0.6)
        prev = self.pill("prevalence 10% · synthetic population", GOLD, width=6.4, height=0.85, size=27)
        prev.move_to([0, -2.05, 0]); self.drop_in(prev, dy=1.1, run_time=0.9)
        self.hop([prev], run_time=0.6, height=0.12)
        self.end_beat()

        # ---------- B09 district rates ----------
        self.start_beat(beat["B09"])
        self.clear_stage()
        self.header("synthetic districts · per 1,000 residents", color=GOLD, size=31)
        dists = [("A", R["A"]["cases"], R["A"]["residents"], "2.43", PASTEL_BLUE, 1.25),
                 ("B", R["B"]["cases"], R["B"]["residents"], "3.75", CORAL, -0.85)]
        for name, cases, res, rate, col, y in dists:
            lab = self.label(f"district {name}", color=col, size=30)
            self.slide_in(lab, [-5.55, y + 0.55, 0], run_time=0.6)
            w = 6.4 * res / R["A"]["residents"]
            pop = Rectangle(width=w, height=0.7, fill_color=col, fill_opacity=0.22,
                            stroke_color=col, stroke_width=4)
            pop.move_to([-4.35 + w / 2, y, 0]); pop.set_fill(opacity=0); pop.set_stroke(opacity=0); self.add(pop)
            self.play_t(pop.animate.set_fill(opacity=0.22).set_stroke(opacity=1),
                        run_time=0.9, rate_func=ease_out_cubic)
            case_tok = self.token(str(cases), GOLD, radius=0.42)
            case_tok.move_to([-4.35 + w * 0.5, y, 0])
            self.drop_in(case_tok, dy=0.95, run_time=0.8)
            info = self.label(f"{cases} cases / {res:,} residents", color=TEXT_LIGHT, size=27)
            self.slide_in(info, [-0.45, y + 0.55, 0], run_time=0.6)
            tok = self.token(rate, col, radius=0.58); tok.move_to([4.55, y, 0])
            self.drop_in(tok, dy=1.0, run_time=0.7)
            rl = self.label("per 1,000", color=col, size=25)
            self.slide_in(rl, [4.55, y - 0.85, 0], run_time=0.55)
        note = self.label("fewer cases · higher rate", color=GOLD, size=30)
        self.slide_in(note, [0, -2.45, 0], run_time=0.7)
        self.end_beat()

        # ---------- B10 pooling ----------
        self.start_beat(beat["B10"])
        self.clear_stage()
        self.header("pooling rebuilds the base", size=32)
        formula = self.label("75 cases / 26,500 residents", color=TEXT_LIGHT, size=36)
        self.slide_in(formula, [0, 2.25, 0], run_time=0.8)
        # number line 2.2..3.9 -> x -5.2..5.2
        def NX(x): return -5.2 + (x - 2.2) / 1.7 * 10.4
        axis = Line([NX(2.2), -0.35, 0], [NX(3.9), -0.35, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(axis), run_time=0.9, rate_func=smooth)
        for val, lab, col, rad in ((R["A"]["per1000"], "A · 2.43\n18,500 residents", PASTEL_BLUE, 0.5),
                                   (R["B"]["per1000"], "B · 3.75\n8,000 residents", CORAL, 0.36)):
            c = Circle(radius=rad, fill_color=col, fill_opacity=0.9, stroke_color=col)
            c.move_to([NX(val), -0.35, 0]); self.drop_in(c, dy=1.2, run_time=0.8)
            t = self.label(lab, color=col, size=26)
            self.slide_in(t, [NX(val), 0.85, 0], run_time=0.6)
        pooled = Square(side_length=0.55, fill_color=PASTEL_GREEN, fill_opacity=0.95,
                        stroke_color=PASTEL_GREEN).rotate(math.pi / 4)
        pooled.move_to([NX(R["B"]["per1000"]), -0.35, 0]); self.add(pooled)
        self.play_t(pooled.animate.move_to([NX(R["pooled"]), -0.35, 0]),
                    run_time=2.2, rate_func=ease_in_out_sine)
        pl = self.label("pooled 2.83", color=PASTEL_GREEN, size=30)
        self.slide_in(pl, [NX(R["pooled"]) - 0.85, -1.25, 0], run_time=0.7)
        wrong = self.label("×", color=CORAL, size=52); wrong.move_to([NX(R["simple_average"]), -0.35, 0])
        self.drop_in(wrong, dy=1.1, run_time=0.8)
        wl = self.label("simple average 3.09 · wrong", color=CORAL, size=27)
        self.slide_in(wl, [NX(R["simple_average"]) + 1.75, -1.95, 0], run_time=0.7)
        note = self.label("larger A pulls harder", color=GOLD, size=28)
        self.slide_in(note, [0, -2.68, 0], run_time=0.7)
        self.end_beat()

        # ---------- B11 percentage points vs relative ----------
        self.start_beat(beat["B11"])
        self.clear_stage()
        self.header("illustrative rate · change has a base", color=GOLD, size=31)
        base_y = -1.7; scale_h = 3.1 / 16
        bars = []
        for x, val, lab, col in ((-3.9, C["before"], "before 12%", PASTEL_BLUE),
                                 (-0.7, C["after"], "after 15%", PASTEL_GREEN)):
            h = val * scale_h
            bar = Rectangle(width=2.1, height=h, fill_color=col, fill_opacity=0.9, stroke_color=col)
            bar.move_to([x, base_y + h / 2, 0]); bar.shift(DOWN * 1.3); self.add(bar)
            self.play_t(bar.animate.shift(UP * 1.3), run_time=0.9, rate_func=ease_out_bounce)
            t = self.label(lab, color=col, size=29)
            self.slide_in(t, [x, base_y - 0.5, 0], run_time=0.6)
            bars.append(bar)
        gap = Line([-2.75, base_y + 12 * scale_h, 0], [-1.85, base_y + 15 * scale_h, 0],
                   color=GOLD, stroke_width=6)
        self.play_t(Create(gap), run_time=1.0, rate_func=smooth)
        pp = self.pill("+3 percentage points", GOLD, width=4.6, height=0.85, size=28)
        pp.move_to([3.7, 1.55, 0]); self.drop_in(pp, dy=1.2, run_time=0.8)
        rel = self.pill("+25% relative to 12", PASTEL_GREEN, width=4.6, height=0.85, size=28)
        rel.move_to([3.7, 0.45, 0]); self.drop_in(rel, dy=1.2, run_time=0.8)
        # fall back: after bar shrinks to 12, labels swap
        self.play_t(bars[1].animate.stretch_to_fit_height(12 * scale_h)
                    .move_to([-0.7, base_y + 12 * scale_h / 2, 0]),
                    run_time=1.8, rate_func=ease_in_out_sine)
        back = self.pill("back: −3 pp · −20% of 15", CORAL, width=5.0, height=0.85, size=28)
        back.move_to([3.55, -0.75, 0]); self.drop_in(back, dy=1.1, run_time=0.8)
        self.hop([pp], run_time=0.6, height=0.12)
        self.end_beat()

        # ---------- B12 unanswered variant ----------
        self.start_beat(beat["B12"])
        self.clear_stage()
        self.header("your variant · unanswered", color=GOLD, size=32)
        base_y = -1.45; max_h = 3.0
        for x, pct, lab, col in ((-3.2, 19.8, "mortgage holders", GOLD),
                                 (2.4, 13.5, "owners", CYAN)):
            h = max_h * pct / 25
            bar = Rectangle(width=2.2, height=h, fill_color=col, fill_opacity=0.9, stroke_color=col)
            bar.move_to([x, base_y + h / 2, 0]); bar.shift(DOWN * 1.3); self.add(bar)
            self.play_t(bar.animate.shift(UP * 1.3), run_time=0.9, rate_func=ease_out_bounce)
            p = self.label(f"{pct}% joint", color=col, size=30)
            self.slide_in(p, [x, base_y + h + 0.45, 0], run_time=0.6)
            t = self.label(lab, color=TEXT_LIGHT, size=28)
            self.slide_in(t, [x, base_y - 0.5, 0], run_time=0.6)
        q = self.token("?", CORAL, radius=0.45); q.move_to([-3.2, 2.35, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([2.4, 2.35, 0]), angle=-0.3)
        self.play_t(MoveAlongPath(q, path), run_time=2.6, rate_func=ease_in_out_sine)
        for x, y, col in ((-0.85, 2.05, GOLD), (1.0, 1.62, CYAN)):
            slot = self.pill("base: ?", col, width=2.0, height=0.7, size=26)
            slot.move_to([x, y, 0]); self.drop_in(slot, dy=0.9, run_time=0.7)
        ask = self.label("gap both ways · bases beside it?", color=TEXT_LIGHT, size=30)
        self.slide_in(ask, [0, -2.72, 0], run_time=0.8)
        self.hop([q], run_time=0.6, height=0.15)
        self.end_beat()

        # ---------- B13 takeaway ----------
        self.start_beat(beat["B13"])
        self.clear_stage()
        take = self.label("A percentage needs its named base.", color=TEXT_LIGHT, size=40)
        self.slide_in(take, [0, 1.7, 0], run_time=1.0)
        sub = self.label("Of whom? Out of how many?", color=GOLD, size=36)
        self.slide_in(sub, [0, 0.85, 0], run_time=1.0)
        sub2 = self.label("Compared with what?", color=GOLD, size=32)
        self.slide_in(sub2, [0, 0.15, 0], run_time=0.9)
        rule = Line([-3.0, -0.32, 0], [3.0, -0.32, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=0.9, rate_func=smooth)
        pct = self.token("%", CYAN, radius=0.55); pct.move_to([0, -1.3, 0])
        self.drop_in(pct, dy=1.2, run_time=0.9)
        ring = Circle(radius=0.85, stroke_color=GOLD, stroke_width=6, fill_opacity=0)
        ring.move_to([0, -1.3, 0]); ring.set_fill(opacity=0); ring.set_stroke(opacity=0); self.add(ring)
        self.play_t(ring.animate.set_stroke(opacity=1), run_time=0.8, rate_func=smooth)
        base = self.label("name the denominator", color=GOLD, size=29)
        self.slide_in(base, [0, -2.55, 0], run_time=0.8)
        self.hop([pct], run_time=0.6, height=0.14)
        self.end_beat()

        # ---------- B14 credits ----------
        self.start_beat(beat["B14"])
        self.clear_stage(run_time=0.6)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit2 = self.label("by the Department of Statistics and Data Science", color=TEXT_LIGHT, size=32)
        credit3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=32)
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
