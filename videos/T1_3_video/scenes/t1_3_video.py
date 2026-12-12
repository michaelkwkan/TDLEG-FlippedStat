import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)
# Rebuild to pilot v5 standard (reaudit REBUILD-LIGHT): one insight only --
# a summary is meaningful only if it survives every re-expression allowed by
# the measurement level. Faculty relabelling + satisfaction stretch, deck data.
SERIF = "Latin Modern Roman"
FAC_X = [-3.6, 0.0, 3.6]
SAT_X = [-4.4, -2.2, 0.0, 2.2, 4.4]
BASE_Y = -1.9

def code_x(c):  # faculty code 1..3 -> stage x
    return (c - 2) * 3.6

class T1_3_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.12,"B02":1.30,"B03":1.25,"B04":1.34,"B05":1.19,"B06":1.27,
                   "B07":1.42,"B08":1.25,"B09":1.12,"B10":1.34,"B11":1.12,"B12":1.24,"B13":1.32}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.9):
        return MathTex(tex, color=color).scale(scale)

    def token(self, value, color, radius=0.38):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1,
                   stroke_color=SLATE, stroke_width=3)
        t = Text(str(value), font=SERIF, color=INK_DARK).scale(0.72)
        return VGroup(c, t)

    def diamond(self, color, scale=0.34):
        d = Polygon([0, 0.5, 0], [0.38, 0, 0], [0, -0.5, 0], [-0.38, 0, 0],
                    fill_color=color, fill_opacity=1, stroke_color=color, stroke_width=2)
        return d.scale(scale / 0.34)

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

    def hop(self, mobs, run_time=0.5, height=0.2):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def header(self, text, color=CYAN):
        h = self.label(text, color=color, size=28)
        h.move_to([-6.55 + h.width / 2, 3.42, 0]); h.set_opacity(0); self.add(h)
        self.play_t(h.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        return h

    def bar(self, x, height, color, width=1.7):
        r = Rectangle(width=width, height=height, fill_color=color, fill_opacity=0.85,
                      stroke_color=color, stroke_width=2)
        r.move_to([x, BASE_Y + height / 2, 0])
        return r

    def grow_bars(self, bars, run_time=2.6):
        self.play_t(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.18),
                    run_time=run_time, rate_func=ease_out_cubic)

    def rise_labels(self, labels, run_time=1.4):
        for lab in labels:
            lab.shift(DOWN * 0.35); lab.set_opacity(0); self.add(lab)
        self.play_t(LaggedStart(*[l.animate.set_opacity(1).shift(UP * 0.35) for l in labels],
                                lag_ratio=0.15), run_time=run_time, rate_func=ease_out_cubic)

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        fac_cols = [PASTEL_BLUE, PASTEL_PURPLE, PASTEL_GREEN]

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("When the Average Moves", size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 1.3 · Variables and measurement", color=TEXT_MUTED, size=30)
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

        # ---------- B01 badge-swap game hook, no notation ----------
        self.start_beat(beat["B01"])
        head = self.header("badge swap")
        doors, door_labs, badges = [], [], []
        for x, name, col in zip(FAC_X, v["faculty_labels"], fac_cols):
            d = RoundedRectangle(corner_radius=0.18, width=2.6, height=3.3,
                                 fill_color=SURFACE, fill_opacity=0.85,
                                 stroke_color=col, stroke_width=4)
            d.move_to([x, 0.45, 0]); doors.append(d)
            lab = self.label(name, size=34); lab.move_to([x, 1.55, 0]); door_labs.append(lab)
            knob = Dot(radius=0.09, color=GOLD); knob.move_to([x + 0.95, 0.35, 0])
            doors.append(knob)
        door_grp = VGroup(*doors)
        targets = [d.get_center().copy() for d in doors]
        for d in doors: d.shift(DOWN * 3.6)
        self.add(door_grp)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in zip(doors, targets)],
                                lag_ratio=0.12), run_time=2.6, rate_func=ease_out_cubic)
        self.rise_labels(door_labs, run_time=1.2)
        drops = []
        for x, code in zip(FAC_X, v["faculty_codes1"]):
            b = self.token(code, GOLD, radius=0.44); b.move_to([x, 3.1, 0])
            badges.append(b); drops.append(b.animate.move_to([x, 0.45, 0]))
        self.play_t(LaggedStart(*drops, lag_ratio=0.22), run_time=3.0, rate_func=ease_out_bounce)
        line = Line([-4.6, -2.25, 0], [4.6, -2.25, 0], color=TEXT_MUTED, stroke_width=3)
        self.play_t(Create(line), run_time=1.3, rate_func=smooth)
        marker = self.diamond(CORAL, scale=0.32)
        marker.move_to([-4.6, -2.25, 0]); self.add(marker)
        mean_lab = self.label(f"average badge: {v['faculty_mean1']:.2f}", color=CORAL, size=32)
        self.play_t(marker.animate.move_to([code_x(v["faculty_mean1"]), -2.25, 0]),
                    run_time=3.0, rate_func=ease_in_out_sine)
        self.slide_in(mean_lab, [code_x(v["faculty_mean1"]), -2.85, 0], run_time=1.1)
        q = self.token("?", GOLD, radius=0.36); q.move_to([3.1, -2.8, 0]); self.add(q)
        self.hop([q], run_time=0.7, height=0.24)
        self.play_t(door_grp.animate.shift(UP * 0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(door_grp.animate.shift(DOWN * 0.12), run_time=1.6, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(head, line, marker, mean_lab, q, run_time=0.8)
        self.play_t(door_grp.animate.set_opacity(0.3),
                    *[b.animate.set_opacity(0.45) for b in badges],
                    *[l.animate.set_opacity(0.45) for l in door_labs],
                    run_time=0.9, rate_func=smooth)
        pq = self.label("Swap the badges: what moves?", size=38)
        self.slide_in(pq, [0, 2.75, 0], run_time=1.1)
        # three summary icons: share pie, tallest bar, average diamond
        pie = VGroup(Circle(radius=0.42, color=CYAN, stroke_width=4),
                     Sector(radius=0.42, angle=2.2, color=CYAN, fill_opacity=0.7))
        tall = VGroup(*[Rectangle(width=0.28, height=h, fill_color=PASTEL_GREEN,
                                  fill_opacity=0.9, stroke_width=0).move_to([dx, h / 2 - 0.42, 0])
                        for dx, h in zip((-0.4, 0, 0.4), (0.85, 0.55, 0.4))])
        diam = self.diamond(CORAL, scale=0.5)
        icons = [pie, tall, diam]; icon_labs = []
        for icon, txt, x in zip(icons, ("shares", "biggest group", "badge average"), FAC_X):
            icon.move_to([x, -1.72, 0]); icon.set_opacity(0); self.add(icon)
            lab = self.label(txt, size=28); lab.move_to([x, -2.58, 0]); icon_labs.append(lab)
        self.play_t(LaggedStart(*[i.animate.set_opacity(1) for i in icons], lag_ratio=0.2),
                    run_time=1.4, rate_func=smooth)
        self.rise_labels(icon_labs, run_time=1.1)
        for icon in icons:
            self.hop([icon], run_time=0.75, height=0.26)
        pp = self.label("Pause. Guess first.", color=GOLD, size=32)
        self.slide_in(pp, [0, -3.35, 0], run_time=1.0)
        qt = self.token("?", GOLD, radius=0.34); qt.move_to([-2.5, -2.45, 0]); self.add(qt)
        self.play_t(qt.animate.move_to([-2.5, -3.35, 0]),
                    run_time=2.4, rate_func=ease_out_bounce)
        self.hop([qt], run_time=0.8, height=0.22)
        self.end_beat()

        # ---------- B03 faculty distribution ----------
        self.start_beat(beat["B03"])
        self.fade_out(door_grp, pq, pp, qt, *badges, *door_labs, *icons, *icon_labs, run_time=0.9)
        head = self.header(f"synthetic class · n = {v['faculty_n']}")
        bars = [self.bar(x, c * 0.075, col) for x, c, col in
                zip(FAC_X, v["faculty_counts"], fac_cols)]
        base = Line([-5.6, BASE_Y, 0], [5.6, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=3)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        self.grow_bars(bars, run_time=3.2)
        count_labs = []
        for x, c, col in zip(FAC_X, v["faculty_counts"], fac_cols):
            lab = self.math(str(c), color=col, scale=0.95)
            lab.move_to([x, BASE_Y + c * 0.075 + 0.38, 0]); count_labs.append(lab)
        self.rise_labels(count_labs, run_time=1.4)
        name_labs = []
        for x, name in zip(FAC_X, v["faculty_labels"]):
            lab = self.label(name, size=30); lab.move_to([x, BASE_Y - 0.42, 0]); name_labs.append(lab)
        self.rise_labels(name_labs, run_time=1.2)
        prop_labs = []
        for x, p in zip(FAC_X, v["faculty_props"]):
            lab = self.math(f"{p:.2f}", color=CYAN, scale=0.9)
            lab.move_to([x, BASE_Y - 1.0, 0]); prop_labs.append(lab)
        self.rise_labels(prop_labs, run_time=1.4)
        mode_lab = self.label(f"mode: {v['faculty_mode']}", color=PASTEL_GREEN, size=32)
        self.slide_in(mode_lab, [FAC_X[0], 2.45, 0], run_time=1.1)
        ring = RoundedRectangle(corner_radius=0.15, width=2.05, height=3.35,
                                stroke_color=PASTEL_GREEN, stroke_width=4, fill_opacity=0)
        ring.move_to([FAC_X[0], BASE_Y + 1.5, 0])
        self.play_t(Create(ring), run_time=1.6, rate_func=smooth)
        self.hop(bars, run_time=0.6, height=0.14)
        self.play_t(ring.animate.scale(1.04), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.04), run_time=1.4, rate_func=ease_in_out_sine)
        self.fac = dict(bars=bars, base=base, counts=count_labs, names=name_labs,
                        props=prop_labs, mode=mode_lab, ring=ring, head=head)
        self.end_beat()

        # ---------- B04 build the badge average ----------
        self.start_beat(beat["B04"])
        f = self.fac
        self.fade_out(f["head"], f["mode"], f["ring"], *f["props"], run_time=0.8)
        badges = []
        for x, code, c in zip(FAC_X, v["faculty_codes1"], v["faculty_counts"]):
            b = self.token(code, GOLD, radius=0.4)
            b.move_to([x, BASE_Y + c * 0.075 + 1.05, 0]); b.set_opacity(0); self.add(b)
            badges.append(b)
        self.play_t(LaggedStart(*[b.animate.set_opacity(1).shift(DOWN * 0.25) for b in badges],
                                lag_ratio=0.2), run_time=1.6, rate_func=ease_out_cubic)
        for b in badges: b.shift(UP * 0.25)
        fc, cd = v["faculty_counts"], v["faculty_codes1"]
        eq = self.math(rf"\bar{{x}}=\frac{{{fc[0]}({cd[0]})+{fc[1]}({cd[1]})+{fc[2]}({cd[2]})}}"
                       rf"{{{v['faculty_n']}}}=\frac{{{v['faculty_numerator1']}}}"
                       rf"{{{v['faculty_n']}}}={v['faculty_mean1']:.2f}", scale=1.0)
        eq.move_to([0, -3.35, 0]); eq.set_opacity(0); self.add(eq)
        self.play_t(eq.animate.set_opacity(1).move_to([0, -3.1, 0]),
                    run_time=1.8, rate_func=ease_out_cubic)
        # badge copies stream toward the equation
        streams = []
        for b, x in zip(badges, FAC_X):
            cp = self.token(b[1].text, GOLD, radius=0.26); cp.move_to(b.get_center()); self.add(cp)
            streams.append(self.arc_to(cp, [x * 0.45, -2.5, 0], angle=0.3 if x < 0 else -0.3))
            cp.set_opacity(0.85)
        self.play_t(LaggedStart(*streams, lag_ratio=0.18), run_time=2.8, rate_func=ease_in_out_sine)
        self.fade_out(*[a.mobject for a in streams], run_time=0.7)
        code_line = Line([-4.6, 2.95, 0], [4.6, 2.95, 0], color=TEXT_MUTED, stroke_width=3)
        self.play_t(Create(code_line), run_time=1.0, rate_func=smooth)
        marker = self.diamond(CORAL, scale=0.34)
        marker.move_to([FAC_X[0], 2.95, 0]); self.add(marker)
        self.play_t(marker.animate.move_to([code_x(v["faculty_mean1"]), 2.95, 0]),
                    run_time=2.3, rate_func=ease_in_out_sine)
        nobody = self.label("nobody stands here", color=CORAL, size=28)
        self.slide_in(nobody, [code_x(v["faculty_mean1"]) + 2.1, 3.45, 0], run_time=1.1)
        self.hop([marker], run_time=0.7, height=0.2)
        self.play_t(eq.animate.scale(1.06), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(eq.animate.scale(1 / 1.06), run_time=0.9, rate_func=ease_in_out_sine)
        self.fac.update(badges=badges, eq=eq, marker=marker, nobody=nobody, code_line=code_line)
        self.end_beat()

        # ---------- B05 relabel: badges permute, bars stay, mean slides ----------
        self.start_beat(beat["B05"])
        f = self.fac
        self.fade_out(f["nobody"], run_time=0.7)
        # badge tokens travel: 1 Arts->Science, 2 Science->Medicine, 3 Medicine->Arts
        dest = [FAC_X[1], FAC_X[2], FAC_X[0]]
        tops = [BASE_Y + c * 0.075 + 1.05 for c in v["faculty_counts"]]
        moves = [self.arc_to(b, [dx, tops[i], 0], angle=0.55)
                 for b, dx, i in zip(f["badges"], dest, (1, 2, 0))]
        self.play_t(LaggedStart(*moves, lag_ratio=0.15), run_time=3.6, rate_func=ease_in_out_sine)
        self.hop(f["bars"], run_time=0.65, height=0.1)  # pulse, heights unchanged
        fc, cd2 = v["faculty_counts"], v["faculty_codes2"]
        eq2 = self.math(rf"\bar{{x}}=\frac{{{fc[0]}({cd2[0]})+{fc[1]}({cd2[1]})+{fc[2]}({cd2[2]})}}"
                        rf"{{{v['faculty_n']}}}=\frac{{{v['faculty_numerator2']}}}"
                        rf"{{{v['faculty_n']}}}={v['faculty_mean2']:.2f}", color=CORAL, scale=1.0)
        eq2.move_to([0, -3.1, 0])
        self.play_t(ReplacementTransform(f["eq"], eq2), run_time=2.2, rate_func=smooth)
        self.play_t(f["marker"].animate.move_to([code_x(v["faculty_mean2"]), 2.95, 0]),
                    run_time=2.8, rate_func=ease_in_out_sine)
        still = self.label("same students · same shares", color=PASTEL_GREEN, size=30)
        self.slide_in(still, [0, 3.65, 0], run_time=1.1)
        for lab in f["counts"]:
            self.hop([lab], run_time=0.55, height=0.16)
        self.play_t(f["marker"].animate.shift(RIGHT * 0.18), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(f["marker"].animate.shift(LEFT * 0.18), run_time=1.3, rate_func=ease_in_out_sine)
        self.fac.update(eq=eq2, still=still)
        self.end_beat()

        # ---------- B06 formalise: invariance test, nominal ----------
        self.start_beat(beat["B06"])
        f = self.fac
        self.fade_out(f["base"], f["eq"], f["marker"], f["still"], f["code_line"],
                      *f["bars"], *f["counts"], *f["names"], *f["badges"],
                      run_time=1.0)
        # tag icon + signpost
        tag = VGroup(Polygon([-0.45, 0.3, 0], [0.25, 0.3, 0], [0.55, 0, 0], [0.25, -0.3, 0],
                             [-0.45, -0.3, 0], color=GOLD, stroke_width=4, fill_opacity=0.15),
                     Dot(radius=0.08, color=GOLD).move_to([-0.28, 0, 0]))
        tag.move_to([-6.2, 3.42, 0]); tag.set_opacity(0); self.add(tag)
        head = self.label("nominal · labels only", color=GOLD, size=30)
        head.move_to([-3.15, 3.42, 0]); head.set_opacity(0); self.add(head)
        self.play_t(tag.animate.set_opacity(1), head.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        test = self.label("Must it survive relabelling?", size=40)
        self.slide_in(test, [0, 2.35, 0], run_time=1.2)
        items = []
        for txt, col, x in (("shares", PASTEL_GREEN, -3.6), ("mode", PASTEL_GREEN, 0.0),
                            ("badge average", CORAL, 3.6)):
            tok = self.token("✓" if col == PASTEL_GREEN else "✗", col, radius=0.42)
            tok.move_to([x, 0.75, 0]); tok.set_opacity(0); self.add(tok)
            lab = self.label(txt, size=30); lab.move_to([x, -0.15, 0])
            items.append((tok, lab))
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t, _ in items], lag_ratio=0.2),
                    run_time=1.6, rate_func=smooth)
        self.rise_labels([l for _, l in items], run_time=1.2)
        # mini badges swap above; green pair holds, coral slides away
        mini = [self.token(c, GOLD, radius=0.3) for c in (1, 2, 3)]
        for m, x in zip(mini, FAC_X):
            m.move_to([x, 1.65, 0]); self.add(m)
        self.play_t(self.arc_to(mini[0], [FAC_X[2], 1.65, 0], angle=0.5),
                    self.arc_to(mini[2], [FAC_X[0], 1.65, 0], angle=-0.5),
                    run_time=2.6, rate_func=ease_in_out_sine)
        self.hop([items[0][0], items[1][0]], run_time=0.7, height=0.18)
        self.play_t(items[2][0].animate.shift(RIGHT * 1.1).rotate(-0.4),
                    items[2][1].animate.shift(RIGHT * 1.1),
                    run_time=2.2, rate_func=ease_in_out_sine)
        verdict = self.label("survives = meaningful", color=CYAN, size=34)
        self.slide_in(verdict, [0, -1.55, 0], run_time=1.1)
        self.play_t(verdict.animate.shift(UP * 0.14), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(verdict.animate.shift(DOWN * 0.14), run_time=1.5, rate_func=ease_in_out_sine)
        self.nominal = [tag, head, test, verdict] + mini + [m for pair in items for m in pair]
        self.end_beat()

        # ---------- B07 satisfaction: order, unknown gaps ----------
        self.start_beat(beat["B07"])
        self.fade_out(*self.nominal, run_time=0.9)
        # stairs icon + signpost
        pts = [(-0.55, -0.35), (-0.2, -0.35), (-0.2, -0.05), (0.15, -0.05),
               (0.15, 0.25), (0.55, 0.25)]
        stairs = VMobject(color=CYAN, stroke_width=4)
        stairs.set_points_as_corners([np.array([x, y, 0]) for x, y in pts])
        stairs.move_to([-6.35, 3.42, 0]); stairs.set_opacity(0); self.add(stairs)
        head = self.label(f"ordinal · order only · synthetic n = {v['sat_n']}", color=CYAN, size=28)
        head.move_to([-1.9, 3.42, 0]); head.set_opacity(0); self.add(head)
        self.play_t(stairs.animate.set_opacity(1), head.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        bars = [self.bar(x, c * 0.19, PASTEL_BLUE, width=1.45)
                for x, c in zip(SAT_X, v["sat_counts"])]
        bars[3].set_fill(PASTEL_GREEN, opacity=0.9); bars[3].set_stroke(PASTEL_GREEN)
        base = Line([-5.9, BASE_Y, 0], [5.9, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=3)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        self.grow_bars(bars, run_time=3.4)
        count_labs, cat_labs = [], []
        for x, c, k in zip(SAT_X, v["sat_counts"], v["sat_codes1"]):
            lab = self.math(str(c), scale=0.9)
            lab.move_to([x, BASE_Y + c * 0.19 + 0.36, 0]); count_labs.append(lab)
            cl = self.label(str(k), color=TEXT_MUTED, size=28)
            cl.move_to([x, BASE_Y - 0.42, 0]); cat_labs.append(cl)
        self.rise_labels(count_labs, run_time=1.3)
        self.rise_labels(cat_labs, run_time=1.1)
        sat_lab = self.label("satisfaction category", color=TEXT_MUTED, size=26)
        self.slide_in(sat_lab, [0, BASE_Y - 1.0, 0], run_time=1.0)
        codes = [self.token(k, GOLD, radius=0.34) for k in v["sat_codes1"]]
        drops = []
        for tok, x in zip(codes, SAT_X):
            tok.move_to([x, 3.05, 0]); drops.append(tok.animate.move_to([x, 2.45, 0]))
        self.play_t(LaggedStart(*drops, lag_ratio=0.16), run_time=2.2, rate_func=ease_out_bounce)
        gaps = []
        for x in (-3.3, -1.1, 1.1, 3.3):
            g = self.label("gap?", color=CORAL, size=24); g.move_to([x, 2.45, 0]); gaps.append(g)
        self.rise_labels(gaps, run_time=1.2)
        for g in gaps:
            self.hop([g], run_time=0.5, height=0.14)
        self.sat = dict(bars=bars, base=base, counts=count_labs, cats=cat_labs,
                        codes=codes, gaps=gaps, head=head, stairs=stairs, lab=sat_lab)
        self.end_beat()

        # ---------- B08 cumulative count to median category ----------
        self.start_beat(beat["B08"])
        s = self.sat
        self.fade_out(s["head"], s["stairs"], *s["gaps"], run_time=0.8)
        cum_labs = []
        for x, cu in zip(SAT_X, v["sat_cum"]):
            lab = self.math(str(cu), color=CYAN, scale=0.85)
            lab.move_to([x, 1.88, 0]); cum_labs.append(lab)
        cum_head = self.label("cumulative", color=CYAN, size=26)
        cum_head.move_to([-5.55, 1.88, 0])
        self.slide_in(cum_head, [-5.55, 1.88, 0], run_time=0.9)
        # sweep: highlight bars left to right as cumulative labels rise
        for i, (bar, lab) in enumerate(zip(s["bars"], cum_labs)):
            lab.shift(DOWN * 0.3); lab.set_opacity(0); self.add(lab)
            self.play_t(bar.animate.set_fill(GOLD if i < 3 else PASTEL_GREEN, opacity=0.95),
                        lab.animate.set_opacity(1).shift(UP * 0.3),
                        run_time=1.15, rate_func=ease_in_out_sine)
        mid = [self.token(n, PASTEL_GREEN, radius=0.34) for n in v["sat_middle_positions"]]
        for tok, dx in zip(mid, (-0.42, 0.42)):
            tok.move_to([SAT_X[3] + dx, 3.15, 0]); self.add(tok)
        self.play_t(*[tok.animate.move_to([SAT_X[3] + dx, 0.3, 0])
                      for tok, dx in zip(mid, (-0.42, 0.42))],
                    run_time=2.4, rate_func=ease_out_bounce)
        ring = RoundedRectangle(corner_radius=0.15, width=1.85, height=3.3,
                                stroke_color=PASTEL_GREEN, stroke_width=4, fill_opacity=0)
        ring.move_to([SAT_X[3], BASE_Y + 1.45, 0])
        self.play_t(Create(ring), run_time=1.6, rate_func=smooth)
        med_lab = self.label(f"median category {v['sat_median']} · mode {v['sat_mode']}", color=PASTEL_GREEN, size=30)
        self.slide_in(med_lab, [2.2, 2.95, 0], run_time=1.1)
        self.hop(mid, run_time=0.65, height=0.18)
        self.play_t(ring.animate.scale(1.04), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(ring.animate.scale(1 / 1.04), run_time=1.4, rate_func=ease_in_out_sine)
        self.sat.update(cum=cum_labs, cum_head=cum_head, mid=mid, ring=ring, med=med_lab)
        self.end_beat()

        # ---------- B09 stretch top code 5 -> 10 ----------
        self.start_beat(beat["B09"])
        s = self.sat
        self.fade_out(s["cum_head"], s["lab"], s["med"], *s["cum"], run_time=0.8)
        elastic = Line([SAT_X[3], 2.45, 0], [SAT_X[4], 2.45, 0], color=GOLD, stroke_width=4)
        self.play_t(Create(elastic), run_time=0.9, rate_func=smooth)
        mean_marker = self.diamond(CORAL, scale=0.32)
        mean_marker.move_to([-1.1, -2.95, 0]); self.add(mean_marker)
        mean_lab = self.math(rf"\bar{{x}}={v['sat_mean1']:.2f}", color=CORAL, scale=0.95)
        mean_lab.move_to([0.35, -2.95, 0]); mean_lab.set_opacity(0); self.add(mean_lab)
        self.play_t(mean_lab.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        # top code token stretches right; label morphs 5 -> 10
        top_new = self.token(10, CORAL, radius=0.4); top_new.move_to([6.15, 2.45, 0])
        self.play_t(s["codes"][4].animate.move_to([6.15, 2.45, 0]),
                    elastic.animate.put_start_and_end_on([SAT_X[3], 2.45, 0], [6.15, 2.45, 0]),
                    run_time=3.2, rate_func=ease_in_out_sine)
        self.play_t(ReplacementTransform(s["codes"][4], top_new), run_time=1.0, rate_func=smooth)
        s["codes"][4] = top_new
        self.hop([s["ring"]], run_time=0.6, height=0.1)  # median holds
        mean_lab2 = self.math(rf"\bar{{x}}={v['sat_mean2']:.2f}", color=CORAL, scale=0.95)
        mean_lab2.move_to([2.15, -2.95, 0])
        self.play_t(mean_marker.animate.move_to([0.7, -2.95, 0]),
                    ReplacementTransform(mean_lab, mean_lab2),
                    run_time=2.6, rate_func=ease_in_out_sine)
        still = self.label(f"order untouched · median stays {v['sat_median']}", color=PASTEL_GREEN, size=30)
        self.slide_in(still, [-2.6, 3.35, 0], run_time=1.1)
        self.hop(s["bars"], run_time=0.6, height=0.1)
        self.play_t(mean_marker.animate.shift(RIGHT * 0.2), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(mean_marker.animate.shift(LEFT * 0.2), run_time=1.3, rate_func=ease_in_out_sine)
        self.sat.update(elastic=elastic, mean_marker=mean_marker, mean_lab=mean_lab2, still=still)
        self.end_beat()

        # ---------- B10 formalise with g ----------
        self.start_beat(beat["B10"])
        s = self.sat
        self.fade_out(s["base"], s["still"], s["elastic"],
                      s["mean_marker"], s["mean_lab"], s["ring"],
                      *s["bars"], *s["counts"], *s["cats"], *s["mid"], run_time=1.0)
        head = self.label("allowed recoding", color=CYAN, size=30)
        head.move_to([-4.9, 3.42, 0]); head.set_opacity(0); self.add(head)
        self.play_t(head.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        eq_g = self.math(r"g\ \text{strictly increasing}", color=CYAN, scale=1.05)
        self.slide_in(eq_g, [0, 2.6, 0], run_time=1.2)
        # code tokens travel up, then spacing stretches; median token ringed
        self.play_t(LaggedStart(*[tok.animate.move_to([x, 1.35, 0])
                                  for tok, x in zip(s["codes"], SAT_X)], lag_ratio=0.12),
                    run_time=2.2, rate_func=ease_in_out_sine)
        ring = Circle(radius=0.52, color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([SAT_X[3], 1.35, 0])
        self.play_t(Create(ring), run_time=1.2, rate_func=smooth)
        self.play_t(s["codes"][4].animate.move_to([6.15, 1.35, 0]),
                    run_time=2.2, rate_func=ease_in_out_sine)
        eq_med = self.math(r"\text{median category } c \;\longrightarrow\; g(c)",
                           color=PASTEL_GREEN, scale=1.0)
        eq_med.move_to([0, -0.15, 0]); eq_med.set_opacity(0); self.add(eq_med)
        self.play_t(eq_med.animate.set_opacity(1).shift(UP * 0.3),
                    run_time=1.6, rate_func=ease_out_cubic)
        eq_mean = self.math(r"\bar{x}\ \text{chases the codes}", color=CORAL, scale=1.0)
        eq_mean.move_to([0, -1.35, 0]); eq_mean.set_opacity(0); self.add(eq_mean)
        self.play_t(eq_mean.animate.set_opacity(1).shift(UP * 0.3),
                    run_time=1.6, rate_func=ease_out_cubic)
        chase = self.diamond(CORAL, scale=0.3)
        chase.move_to([-2.6, -2.35, 0]); self.add(chase)
        self.play_t(chase.animate.move_to([2.6, -2.35, 0]),
                    run_time=2.6, rate_func=ease_in_out_sine)
        self.hop([s["codes"][3]], run_time=0.65, height=0.16)
        self.formal = [head, eq_g, ring, eq_med, eq_mean, chase] + s["codes"]
        self.end_beat()

        # ---------- B11 equal-gaps assumption, show distribution ----------
        self.start_beat(beat["B11"])
        self.fade_out(*self.formal, run_time=0.9)
        head = self.label("if you average codes…", color=GOLD, size=30)
        head.move_to([-4.75, 3.42, 0]); head.set_opacity(0); self.add(head)
        self.play_t(head.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        bars = [self.bar(x, c * 0.19, PASTEL_BLUE, width=1.45)
                for x, c in zip(SAT_X, v["sat_counts"])]
        base = Line([-5.9, BASE_Y, 0], [5.9, BASE_Y, 0], color=TEXT_LIGHT, stroke_width=3)
        self.play_t(Create(base), run_time=0.8, rate_func=smooth)
        self.grow_bars(bars, run_time=3.0)
        cat_labs = []
        for x, k in zip(SAT_X, v["sat_codes1"]):
            lab = self.label(str(k), color=TEXT_MUTED, size=28)
            lab.move_to([x, BASE_Y - 0.42, 0]); cat_labs.append(lab)
        self.rise_labels(cat_labs, run_time=1.1)
        # ghost equal-gap braces above the bars
        braces = []
        for x in (-3.3, -1.1, 1.1, 3.3):
            br = Brace(Line([x - 1.05, 1.55, 0], [x + 1.05, 1.55, 0]), UP, color=GOLD)
            br.set_opacity(0); self.add(br); braces.append(br)
        self.play_t(LaggedStart(*[b.animate.set_opacity(0.9) for b in braces], lag_ratio=0.18),
                    run_time=1.8, rate_func=smooth)
        assume = self.label("equal gaps? say so", color=GOLD, size=32)
        self.slide_in(assume, [0, 2.55, 0], run_time=1.1)
        show = self.label("show the whole distribution", color=CYAN, size=32)
        self.slide_in(show, [0, -2.95, 0], run_time=1.1)
        self.hop(bars, run_time=0.6, height=0.12)
        self.play_t(assume.animate.shift(UP * 0.13), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(assume.animate.shift(DOWN * 0.13), run_time=1.4, rate_func=ease_in_out_sine)
        self.dist = [head, base, assume, show] + bars + cat_labs + braces
        self.end_beat()

        # ---------- B12 harder variant, unanswered (EXTENSION) ----------
        self.start_beat(beat["B12"])
        self.fade_out(*self.dist, run_time=0.9)
        flag = VGroup(Line([-0.05, -0.5, 0], [-0.05, 0.55, 0], color=GOLD, stroke_width=5),
                      Polygon([-0.05, 0.55, 0], [0.6, 0.38, 0], [-0.05, 0.2, 0],
                              color=CORAL, fill_color=CORAL, fill_opacity=1, stroke_width=0))
        flag.move_to([-5.9, 3.35, 0]); flag.set_opacity(0); self.add(flag)
        head = self.label("challenge", color=CORAL, size=32)
        head.move_to([-4.85, 3.42, 0]); head.set_opacity(0); self.add(head)
        self.play_t(flag.animate.set_opacity(1), head.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        q = self.label("Reverse the codes: allowed?", size=40)
        self.slide_in(q, [0, 2.45, 0], run_time=1.2)
        codes = [self.token(k, GOLD, radius=0.42) for k in v["sat_codes1"]]
        drops = []
        for tok, x in zip(codes, SAT_X):
            tok.move_to([x, 2.6, 0]); drops.append(tok.animate.move_to([x, 1.15, 0]))
        self.play_t(LaggedStart(*drops, lag_ratio=0.15), run_time=2.4, rate_func=ease_out_bounce)
        # tokens reverse positions on arcs (posed only, no answer shown)
        rev = [self.arc_to(tok, [SAT_X[4 - i], 1.15, 0], angle=0.6 if i < 2 else -0.6)
               for i, tok in enumerate(codes) if i != 2]
        self.play_t(LaggedStart(*rev, lag_ratio=0.15), run_time=3.4, rate_func=ease_in_out_sine)
        sub = self.label("What survives? What flips?", size=34)
        self.slide_in(sub, [0, -0.35, 0], run_time=1.1)
        qs = [self.token("?", GOLD, radius=0.36) for _ in range(3)]
        for tok, x in zip(qs, (-2.2, 0, 2.2)):
            tok.move_to([x, 0.55, 0]); self.add(tok)
        self.play_t(*[tok.animate.move_to([x, -1.55, 0]) for tok, x in zip(qs, (-2.2, 0, 2.2))],
                    run_time=2.2, rate_func=ease_out_bounce)
        self.hop(qs, run_time=0.7, height=0.2)
        self.play_t(q.animate.shift(UP * 0.13), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(q.animate.shift(DOWN * 0.13), run_time=1.5, rate_func=ease_in_out_sine)
        self.challenge = [flag, head, q, sub] + codes + qs
        self.end_beat()

        # ---------- B13 takeaway ----------
        self.start_beat(beat["B13"])
        self.fade_out(*self.challenge, run_time=0.9)
        take = self.label("Does it survive re-expression?", size=44)
        self.slide_in(take, [0, 0.85, 0], run_time=1.3)
        sub = self.label("If not, it measured the coding.", color=TEXT_MUTED, size=34)
        self.slide_in(sub, [0, -0.05, 0], run_time=1.2)
        rule = Line([-2.8, 0.38, 0], [2.8, 0.38, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.4, rate_func=smooth)
        # circular invariance icon: two arcs chasing
        arc1 = Arc(radius=0.5, start_angle=0.3, angle=2.4, color=CYAN, stroke_width=5)
        arc2 = Arc(radius=0.5, start_angle=0.3 + PI, angle=2.4, color=PASTEL_GREEN, stroke_width=5)
        icon = VGroup(arc1, arc2); icon.move_to([0, 2.15, 0]); icon.set_opacity(0); self.add(icon)
        self.play_t(icon.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.play_t(Rotate(icon, angle=PI, about_point=icon.get_center()),
                    run_time=2.2, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(UP * 0.12), sub.animate.shift(UP * 0.12),
                    run_time=1.7, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN * 0.12), sub.animate.shift(DOWN * 0.12),
                    run_time=1.7, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(take, sub, rule, icon)
        self.end_beat()

        # ---------- B14 credits ----------
        self.start_beat(beat["B14"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6); logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40); credit1.move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science", size=32)
        credit2.move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=32)
        credit3.move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
