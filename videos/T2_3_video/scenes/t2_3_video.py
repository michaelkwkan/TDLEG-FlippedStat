import pathlib, sys, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)
# Rebuild-full v5: one insight — design, not gap size, decides the claim;
# randomisation breaks confounding. Physical student tokens + arrow-tokens.
SERIF = "Liberation Serif"  # Latin Modern unavailable in this environment
INK_DARK = "#1e1e2e"

class T2_3_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.19,"B02":1.71,"B03":1.72,"B04":0.99,"B05":1.89,"B06":1.86,
                   "B07":1.58,"B08":1.27,"B09":1.73,"B10":1.87,"B11":1.82,"B12":1.59}

    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.9):
        # No latex binary in this environment: render equations as serif text
        # with proper symbols (approx, minus, times, half) instead of MathTex.
        import re as _re
        t = tex.replace(r"\tfrac12", "½").replace(r"\approx", "≈").replace(r"\times", "×")
        t = _re.sub(r"\\text\{([^}]*)\}", r"\1", t)
        t = t.replace(r"\%", "%").replace("\ ", " ").replace("-", "−")
        return Text(t, font=SERIF, color=color).scale(scale * 0.78)

    def fade_out(self, *mobs, run_time=0.7):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs], run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def clear_stage(self, run_time=0.7):
        if self.mobjects:
            self.fade_out(*list(self.mobjects), run_time=run_time)

    def slide_in(self, mob, target, run_time=0.9):
        mob.move_to([-7.11 + mob.width / 2 + 0.35, target[1], 0])
        if mob.get_center()[0] > target[0]:
            mob.move_to([target[0] - 2.0, target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob

    def header(self, text, color=CYAN, size=34, y=3.25):
        h = self.label(text, color=color, size=size)
        return self.slide_in(h, [0, y, 0], run_time=0.9)

    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def hbar(self, x_left, y, width, color, height=0.52):
        """Horizontal bar grown from its left edge."""
        rect = Rectangle(width=0.02, height=height, fill_color=color, fill_opacity=0.92,
                         stroke_color=color, stroke_width=2)
        rect.move_to([x_left + 0.01, y, 0])
        anim = rect.animate.stretch_to_fit_width(width).shift(RIGHT * (width - 0.02) / 2)
        return rect, anim

    def token(self, text, color, radius=0.34):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
        t = Text(text, font=SERIF, color=INK_DARK).scale(0.62)
        if t.width > radius * 1.7:
            t.scale(radius * 1.7 / t.width)
        return VGroup(c, t)

    def dot_grid(self, specs, origin, cols=5, dx=0.42, dy=0.42, radius=0.15):
        """specs: list of colours. Returns VGroup of dots at origin (top-left)."""
        g = VGroup()
        for i, col in enumerate(specs):
            d = Dot(radius=radius, color=col, fill_opacity=1)
            d.move_to([origin[0] + (i % cols) * dx, origin[1] - (i // cols) * dy, 0])
            g.add(d)
        return g

    def arrow_token(self, p1, p2, color, dashed=False, width=6):
        p1 = np.array(p1, dtype=float); p2 = np.array(p2, dtype=float)
        direction = p2 - p1; length = np.linalg.norm(direction); unit = direction / length
        head_len = 0.34
        shaft_end = p2 - unit * head_len
        if dashed:
            shaft = DashedLine(p1, shaft_end, color=color, stroke_width=width, dash_length=0.14)
        else:
            shaft = Line(p1, shaft_end, color=color, stroke_width=width)
        head = Triangle(fill_color=color, fill_opacity=1, stroke_color=color).scale(0.19)
        head.rotate(math.atan2(unit[1], unit[0]) - PI / 2)
        head.move_to(p2 - unit * head_len / 2)
        return VGroup(shaft, head)

    def launch_arrow(self, p1, p2, color, dashed=False, run_time=1.4):
        """Arrow-token flies out of its source, stretching into place."""
        arrow = self.arrow_token(p1, p2, color, dashed=dashed)
        target_center = arrow.get_center().copy()
        arrow.scale(0.12).move_to(p1)
        self.add(arrow)
        self.play_t(arrow.animate.scale(1 / 0.12).move_to(target_center),
                    run_time=run_time, rate_func=ease_out_cubic)
        return arrow

    def stamp(self, text, color, pos, run_time=1.0):
        lab = self.label(text, color=color, size=30)
        box = RoundedRectangle(corner_radius=0.16, width=lab.width + 0.55, height=0.78,
                               fill_color=SLATE, fill_opacity=1, stroke_color=color, stroke_width=4)
        g = VGroup(box, lab); g.move_to(pos)
        g.shift(UP * 1.6); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.shift(DOWN * 1.6).set_opacity(1), run_time=run_time, rate_func=ease_out_bounce)
        return g

    def hop(self, mobs, run_time=0.6, height=0.2):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Design Decides", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 2.3 · Types of study", color=TEXT_MUTED, size=30); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: overall bars, then split lanes trail ----------
        self.start_beat(beat["B01"])
        self.header("synthetic data · pass rate", color=GOLD, size=30)
        rows = [("app users", 50.0, PASTEL_BLUE, 1.75), ("non-users", 43.8, PASTEL_PURPLE, 0.95)]
        for name, pct, col, y in rows:
            lab = self.label(name, color=TEXT_LIGHT, size=30)
            self.slide_in(lab, [-4.9, y, 0], run_time=0.8)
            rect, anim = self.hbar(-3.4, y, pct / 100 * 6.4, col)
            self.add(rect); self.play_t(anim, run_time=1.7, rate_func=ease_out_cubic)
            val = self.math(f"{pct:.1f}\\%" if pct != 50 else "50\\%", color=col, scale=0.95)
            self.slide_in(val, [-3.4 + pct / 100 * 6.4 + 0.85, y, 0], run_time=0.7)
        split = self.label("split by preparation…", color=TEXT_MUTED, size=30)
        self.slide_in(split, [0, 0.05, 0], run_time=0.9)
        lanes = [("strong", 80, 90, -0.85), ("weak", 20, 30, -1.85)]
        for name, a, n, y in lanes:
            lab = self.label(name, color=GOLD, size=28)
            self.slide_in(lab, [-5.1, y, 0], run_time=0.7)
            for pct, col, dy in ((a, PASTEL_BLUE, 0.22), (n, PASTEL_PURPLE, -0.22)):
                rect, anim = self.hbar(-3.9, y + dy, pct / 100 * 5.2, col, height=0.34)
                self.add(rect); self.play_t(anim, run_time=1.3, rate_func=ease_out_cubic)
                val = self.math(f"{pct}\\%", color=col, scale=0.8)
                val.move_to([-3.9 + pct / 100 * 5.2 + 0.62, y + dy, 0]); val.set_opacity(0); self.add(val)
                self.play_t(val.animate.set_opacity(1), run_time=0.5, rate_func=smooth)
        q = self.token("?", GOLD, radius=0.4); q.move_to([4.9, -1.35, 0]); self.add(q)
        self.hop([q], run_time=0.8, height=0.28)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.clear_stage()
        card_q = self.label("Arithmetic lying, or unlike groups?", color=TEXT_LIGHT, size=38)
        card_p = self.label("Pause. Commit first.", color=GOLD, size=32)
        card_q.move_to([0, 1.15, 0]); card_p.move_to([0, 0.25, 0])
        card = VGroup(card_q, card_p); card.shift(DOWN * 2.0)
        self.play_t(card.animate.shift(UP * 2.0), run_time=1.5, rate_func=ease_out_cubic)
        icons = VGroup()
        for i, (sym, col) in enumerate((("=", CORAL), ("?", PASTEL_PURPLE), ("≠", PASTEL_GREEN))):
            tok = self.token(sym, col, radius=0.42); tok.move_to([-2.6 + 2.6 * i, -1.35, 0]); icons.add(tok)
        icons.shift(DOWN * 1.8)
        self.play_t(LaggedStart(*[t.animate.shift(UP * 1.8) for t in icons], lag_ratio=0.25),
                    run_time=1.8, rate_func=ease_out_bounce)
        for tok in icons:
            self.hop([tok], run_time=0.7, height=0.24)
        q = self.token("?", GOLD, radius=0.34); q.move_to([-2.6, -2.45, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([2.6, -2.45, 0]), angle=-0.35)
        self.play_t(MoveAlongPath(q, path), run_time=3.2, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B03 self-sorting tokens ----------
        self.start_beat(beat["B03"])
        self.clear_stage()
        self.header("nobody assigned the app — students chose", size=32)
        # app lane: 20 tokens, 10 gold (strong) = 50%; no-app: 20 tokens, ~5 gold shown
        # scaled signpost, exact counts labelled (100/200 vs 30/130 = 23%)
        lanes = [("app users", -3.3, (10, 5), "100 of 200 strong · 50%", PASTEL_BLUE),
                 ("non-users", 3.3, (13, 3), "30 of 130 strong · 23%", PASTEL_PURPLE)]
        for name, cx, (n_tok, n_gold), caption, col in lanes:
            lab = self.label(name, color=col, size=32)
            self.slide_in(lab, [cx, 2.35, 0], run_time=0.8)
            specs = [GOLD] * n_gold + [TEXT_MUTED] * (n_tok - n_gold)
            grid = self.dot_grid(specs, [cx - 0.84, 1.55], cols=5)
            starts = []
            for d in grid:
                target = d.get_center().copy()
                d.move_to([0, 3.6, 0]); starts.append((d, target))
            self.add(grid)
            self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.06),
                        run_time=3.4, rate_func=ease_in_out_sine)
            cap = self.label(caption, color=TEXT_LIGHT, size=28)
            self.slide_in(cap, [cx, -0.55, 0], run_time=0.8)
        legend = self.label("gold token = strongly prepared", color=GOLD, size=28)
        self.slide_in(legend, [0, -1.55, 0], run_time=0.9)
        self.hop([legend], run_time=0.7, height=0.14)
        self.end_beat()

        # ---------- B04 within-lane bars ----------
        self.start_beat(beat["B04"])
        self.clear_stage()
        self.header("hold preparation fixed", size=34)
        lanes = [("strong lane", 80, 90, 1.45), ("weak lane", 20, 30, -0.75)]
        for name, a, n, y in lanes:
            lab = self.label(name, color=GOLD, size=30)
            self.slide_in(lab, [-5.15, y + 0.98, 0], run_time=0.8)
            for pct, col, dy, who in ((a, PASTEL_BLUE, 0.28, "app"), (n, PASTEL_PURPLE, -0.28, "no app")):
                who_lab = self.label(who, color=col, size=26)
                self.slide_in(who_lab, [-5.6, y + dy, 0], run_time=0.6)
                rect, anim = self.hbar(-4.4, y + dy, pct / 100 * 7.0, col, height=0.44)
                self.add(rect); self.play_t(anim, run_time=1.6, rate_func=ease_out_cubic)
                val = self.math(f"{pct}\\%", color=col, scale=0.95)
                self.slide_in(val, [-4.4 + pct / 100 * 7.0 + 0.75, y + dy, 0], run_time=0.6)
            bracket = self.math("-10\\ \\text{points}", color=CORAL, scale=0.9)
            self.slide_in(bracket, [4.55, y, 0], run_time=0.8)
            self.hop([bracket], run_time=0.6, height=0.14)
        note = self.label("behind in both lanes", color=CORAL, size=30)
        self.slide_in(note, [0, -2.15, 0], run_time=0.9)
        self.end_beat()

        # ---------- B05 weighted mean merge ----------
        self.start_beat(beat["B05"])
        self.clear_stage()
        self.header("overall = weighted mix of lanes", size=34)
        eq1 = self.math(r"\text{app: }\tfrac12(80)+\tfrac12(20)=50", color=PASTEL_BLUE, scale=1.05)
        self.slide_in(eq1, [0, 2.15, 0], run_time=1.0)
        # weight blocks: app 50/50 wide blocks, no-app 23/77
        for y, w_strong, col, name in ((1.05, 0.50, PASTEL_BLUE, "app weights"),
                                       (-0.15, 0.231, PASTEL_PURPLE, "non-user weights")):
            lab = self.label(name, color=col, size=27)
            self.slide_in(lab, [-4.9, y, 0], run_time=0.7)
            total_w = 6.6
            r1, a1 = self.hbar(-3.2, y, total_w * w_strong, GOLD, height=0.56)
            self.add(r1); self.play_t(a1, run_time=1.5, rate_func=ease_out_cubic)
            r2, a2 = self.hbar(-3.2 + total_w * w_strong, y, total_w * (1 - w_strong), TEXT_MUTED, height=0.56)
            self.add(r2); self.play_t(a2, run_time=1.5, rate_func=ease_out_cubic)
        eq2 = self.math(r"\text{no app: }0.231(90)+0.769(30)\approx43.8", color=PASTEL_PURPLE, scale=1.05)
        self.slide_in(eq2, [0, -1.35, 0], run_time=1.0)
        flip = self.label("composition flips the sign", color=GOLD, size=32)
        self.slide_in(flip, [0, -2.25, 0], run_time=0.9)
        self.hop([flip], run_time=0.7, height=0.16)
        self.end_beat()

        # ---------- B06 confounder arrow-tokens ----------
        self.start_beat(beat["B06"])
        self.clear_stage()
        self.header("preparation = confounder", color=GOLD, size=34)
        conf = self.token("prep", GOLD, radius=0.62); conf.move_to([0, 1.65, 0])
        conf.shift(DOWN * 2.4)
        self.play_t(conf.animate.shift(UP * 2.4), run_time=1.4, rate_func=ease_out_bounce)
        app_tok = self.token("app", PASTEL_BLUE, radius=0.58); app_tok.move_to([-3.6, -0.85, 0])
        pass_tok = self.token("pass", PASTEL_GREEN, radius=0.58); pass_tok.move_to([3.6, -0.85, 0])
        for tok, target in ((app_tok, [-3.6, -0.85, 0]), (pass_tok, [3.6, -0.85, 0])):
            tok.move_to([0, -2.9, 0])
            path = ArcBetweenPoints(tok.get_center(), np.array(target, dtype=float), angle=0.4)
            self.add(tok); self.play_t(MoveAlongPath(tok, path), run_time=1.5, rate_func=ease_in_out_sine)
        self.launch_arrow([-0.55, 1.35, 0], [-3.05, -0.45, 0], GOLD, run_time=1.5)
        self.launch_arrow([0.55, 1.35, 0], [3.05, -0.45, 0], GOLD, run_time=1.5)
        dashed = self.launch_arrow([-2.85, -0.85, 0], [2.85, -0.85, 0], CORAL, dashed=True, run_time=1.6)
        lab = self.label("dashed link may be mere echo", color=CORAL, size=30)
        self.slide_in(lab, [0, -1.95, 0], run_time=0.9)
        self.play_t(dashed.animate.shift(UP * 0.12), run_time=0.7, rate_func=ease_in_out_sine)
        self.play_t(dashed.animate.shift(DOWN * 0.12), run_time=0.7, rate_func=ease_in_out_sine)
        self.hop([conf], run_time=0.7, height=0.16)
        self.end_beat()

        # ---------- B07 synthetic 400, self-chosen +23 ----------
        self.start_beat(beat["B07"])
        self.clear_stage()
        hdr7 = self.header("synthetic 400 · students choose", color=GOLD, size=32)
        rows = [("app users", 68, PASTEL_BLUE, 1.7), ("non-users", 45, PASTEL_PURPLE, 0.85)]
        for name, pct, col, y in rows:
            lab = self.label(name, color=TEXT_LIGHT, size=30)
            self.slide_in(lab, [-4.9, y, 0], run_time=0.8)
            rect, anim = self.hbar(-3.4, y, pct / 100 * 6.4, col)
            self.add(rect); self.play_t(anim, run_time=1.7, rate_func=ease_out_cubic)
            val = self.math(f"{pct}\\%", color=col, scale=0.95)
            self.slide_in(val, [-3.4 + pct / 100 * 6.4 + 0.8, y, 0], run_time=0.7)
        gap = self.math(r"\text{gap}=+23\ \text{points}", color=CORAL, scale=1.0)
        self.slide_in(gap, [0, -0.15, 0], run_time=0.9)
        self.fade_out(hdr7, run_time=0.6)
        specs = [GOLD] * 15 + [TEXT_MUTED] * 5
        grid = self.dot_grid(specs, [-1.68, -1.05], cols=10, dx=0.37, dy=0.37, radius=0.13)
        starts = []
        for d in grid:
            target = d.get_center().copy(); d.move_to([0, 3.4, 0]); starts.append((d, target))
        self.add(grid)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.05),
                    run_time=2.8, rate_func=ease_in_out_sine)
        cap = self.label("75% of choosers were strong", color=GOLD, size=29)
        self.slide_in(cap, [0, -2.15, 0], run_time=0.9)
        self.end_beat()

        # ---------- B08 random assignment snaps the arrow ----------
        self.start_beat(beat["B08"])
        self.clear_stage()
        self.header("chance deals the app to half", size=34)
        dice_box = RoundedRectangle(corner_radius=0.14, width=0.95, height=0.95, fill_color=GOLD, fill_opacity=1, stroke_color=SLATE, stroke_width=3)
        dice_dots = VGroup(*[Dot(radius=0.09, color=INK_DARK).move_to([dx, dy, 0]) for dx, dy in ((-0.24,0.24),(0.24,0.24),(0,0),(-0.24,-0.24),(0.24,-0.24))])
        dice = VGroup(dice_box, dice_dots); dice.move_to([0, 2.3, 0])
        dice.shift(DOWN * 1.8)
        self.play_t(dice.animate.shift(UP * 1.8), run_time=1.2, rate_func=ease_out_bounce)
        conf = self.token("prep", GOLD, radius=0.5); conf.move_to([-4.9, 1.15, 0])
        conf.set_opacity(0); self.add(conf)
        self.play_t(conf.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        arrow = self.launch_arrow([-4.3, 1.15, 0], [-1.9, 1.15, 0], GOLD, run_time=1.4)
        assign_lab = self.label("assignment", color=TEXT_LIGHT, size=28)
        self.slide_in(assign_lab, [-0.85, 1.15, 0], run_time=0.8)
        # snap: arrow splits, halves fall and fade
        cross = VGroup(Line([-3.35, 0.85, 0], [-2.85, 1.45, 0], color=CORAL, stroke_width=7),
                       Line([-3.35, 1.45, 0], [-2.85, 0.85, 0], color=CORAL, stroke_width=7))
        cross.set_opacity(0); self.add(cross)
        self.play_t(cross.animate.set_opacity(1), arrow.animate.shift(DOWN * 0.55).rotate(-0.35).set_opacity(0.25),
                    run_time=1.1, rate_func=ease_in_quad)
        self.fade_out(arrow, run_time=0.6)
        # shuffled student tokens into two balanced arms (10 gold of 20 each side signpost)
        for cx, name, col, cap_text in ((-3.1, "assigned app", PASTEL_BLUE, "≈49–50% strong"),
                                        (3.1, "assigned control", PASTEL_PURPLE, "near-even mix")):
            lab = self.label(name, color=col, size=30)
            self.slide_in(lab, [cx, 0.15, 0], run_time=0.8)
            specs = [GOLD, TEXT_MUTED] * 10
            grid = self.dot_grid(specs, [cx - 0.84, -0.55], cols=5)
            starts = []
            for d in grid:
                target = d.get_center().copy(); d.move_to([0, 2.3, 0]); starts.append((d, target))
            self.add(grid)
            self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.05),
                        run_time=2.9, rate_func=ease_in_out_sine)
            cap = self.label(cap_text, color=TEXT_LIGHT, size=27)
            self.slide_in(cap, [cx, -2.35, 0], run_time=0.8)
        self.hop([dice], run_time=0.7, height=0.18)
        self.end_beat()

        # ---------- B09 gap swings negative; causal licence ----------
        self.start_beat(beat["B09"])
        self.clear_stage()
        self.header("assigned gap turns around", size=34)
        zero_x = 0.4
        axis = Line([-5.6, 0.9, 0], [5.6, 0.9, 0], color=TEXT_MUTED, stroke_width=4)
        self.play_t(Create(axis), run_time=1.0, rate_func=smooth)
        zero_lab = self.math("0", color=TEXT_LIGHT, scale=0.9); zero_lab.move_to([zero_x, 1.35, 0])
        zero_lab.set_opacity(0); self.add(zero_lab)
        self.play_t(zero_lab.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        # +23 ghost bar, then swing to -10
        ghost, ganim = self.hbar(zero_x, 0.9, 23 / 25 * 4.6, CORAL, height=0.5)
        ghost.set_opacity(0.45); self.add(ghost)
        self.play_t(ganim, run_time=1.6, rate_func=ease_out_cubic)
        ghost_lab = self.math("+23\\ \\text{self-chosen}", color=CORAL, scale=0.9)
        self.slide_in(ghost_lab, [3.4, 1.75, 0], run_time=0.8)
        self.fade_out(ghost, ghost_lab, run_time=0.8)
        neg_w = 10 / 25 * 4.6
        neg = Rectangle(width=0.02, height=0.5, fill_color=PASTEL_GREEN, fill_opacity=0.92,
                        stroke_color=PASTEL_GREEN, stroke_width=2)
        neg.move_to([zero_x - 0.01, 0.9, 0]); self.add(neg)
        self.play_t(neg.animate.stretch_to_fit_width(neg_w).shift(LEFT * (neg_w - 0.02) / 2),
                    run_time=1.8, rate_func=ease_out_cubic)
        neg_lab = self.math(r"\approx-9\ \text{to}\ -10.5", color=PASTEL_GREEN, scale=0.95)
        self.slide_in(neg_lab, [-3.1, 1.75, 0], run_time=0.8)
        true_x = zero_x - 8 / 25 * 4.6
        true_line = DashedLine([true_x, 0.25, 0], [true_x, 1.55, 0], color=GOLD, stroke_width=4, dash_length=0.12)
        self.play_t(Create(true_line), run_time=1.0, rate_func=smooth)
        true_lab = self.math(r"\text{true }-8", color=GOLD, scale=0.9)
        self.slide_in(true_lab, [true_x - 0.15, -0.05, 0], run_time=0.8)
        stamp9 = self.stamp("causal language earned*", PASTEL_GREEN, [0, -1.15, 0], run_time=1.1)
        caveat = self.label("*comparable delivery · chance still assessed", color=TEXT_MUTED, size=26)
        self.slide_in(caveat, [0, -2.05, 0], run_time=0.9)
        self.hop([stamp9], run_time=0.8, height=0.16)
        self.play_t(neg.animate.shift(LEFT * 0.18), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(neg.animate.shift(RIGHT * 0.18), run_time=0.9, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B10 two randomisations, two doors ----------
        self.start_beat(beat["B10"])
        self.clear_stage()
        self.header("same word, different doors", size=34)
        # left: sampling — tokens enter from population cloud
        lab1 = self.label("random sampling", color=CYAN, size=31)
        self.slide_in(lab1, [-3.4, 2.35, 0], run_time=0.8)
        specs = [PASTEL_BLUE] * 12
        grid = self.dot_grid(specs, [-4.75, 1.55], cols=6, dx=0.4, dy=0.4, radius=0.14)
        starts = []
        for d in grid:
            target = d.get_center().copy(); d.shift(UP * 1.5 + LEFT * 1.2); starts.append((d, target))
        self.add(grid)
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in starts], lag_ratio=0.08),
                    run_time=2.6, rate_func=ease_in_out_sine)
        self.launch_arrow([-3.4, 0.55, 0], [-3.4, -0.35, 0], CYAN, run_time=1.2)
        lic1 = self.label("licence: generalise out", color=CYAN, size=28)
        self.slide_in(lic1, [-3.4, -1.05, 0], run_time=0.8)
        # right: assignment — tokens shuffle between arms
        lab2 = self.label("random assignment", color=PASTEL_GREEN, size=31)
        self.slide_in(lab2, [3.4, 2.35, 0], run_time=0.8)
        toks = VGroup()
        for i in range(8):
            tok = self.token("", PASTEL_GREEN if i % 2 == 0 else PASTEL_PURPLE, radius=0.24)
            tok.move_to([2.15 + (i % 4) * 0.85, 1.45 - (i // 4) * 0.75, 0]); toks.add(tok)
        toks.shift(DOWN * 1.6)
        self.play_t(LaggedStart(*[t.animate.shift(UP * 1.6) for t in toks], lag_ratio=0.1),
                    run_time=1.8, rate_func=ease_out_bounce)
        swaps = []
        for i, tok in enumerate(toks):
            dx = 0.85 if i % 2 == 0 else -0.85
            swaps.append(tok.animate.shift(RIGHT * dx + UP * 0.18))
        self.play_t(*swaps, run_time=1.1, rate_func=ease_in_out_sine)
        self.play_t(*[t.animate.shift(DOWN * 0.18) for t in toks], run_time=0.8, rate_func=ease_in_sine)
        lic2 = self.label("licence: cause inside", color=PASTEL_GREEN, size=28)
        self.slide_in(lic2, [3.4, -1.05, 0], run_time=0.8)
        note = self.label("coverage + response · comparable arms", color=TEXT_MUTED, size=26)
        self.slide_in(note, [0, -2.1, 0], run_time=0.9)
        self.end_beat()

        # ---------- B11 trap: size is not assignment; variant unanswered ----------
        self.start_beat(beat["B11"])
        self.clear_stage()
        self.header("bigger is not assigned", color=CORAL, size=34)
        specs = [PASTEL_BLUE, PASTEL_PURPLE] * 20
        grid = self.dot_grid(specs, [-5.4, 1.85], cols=10, dx=0.42, dy=0.42, radius=0.14)
        grid.scale(0.4).move_to([-3.4, 1.15, 0]); self.add(grid)
        self.play_t(grid.animate.scale(2.5).move_to([-3.2, 1.05, 0]), run_time=2.2, rate_func=ease_out_cubic)
        times = self.math(r"\times10", color=CORAL, scale=1.2)
        self.slide_in(times, [1.35, 1.15, 0], run_time=0.8)
        rect, anim = self.hbar(-5.2, -0.15, 9.6, CORAL, height=0.46)
        self.add(rect); self.play_t(anim, run_time=1.9, rate_func=ease_out_cubic)
        gap_lab = self.label("enormous observational gap", color=CORAL, size=28)
        self.slide_in(gap_lab, [0, -0.85, 0], run_time=0.9)
        no_stamp = self.stamp("no causal licence appears", CORAL, [0, -1.75, 0], run_time=1.1)
        q = self.token("?", GOLD, radius=0.38); q.move_to([-5.2, -2.5, 0]); self.add(q)
        path = ArcBetweenPoints(q.get_center(), np.array([5.2, -1.75, 0]), angle=-0.3)
        self.play_t(MoveAlongPath(q, path), run_time=2.2, rate_func=ease_in_out_sine)
        self.hop([q], run_time=0.8, height=0.24)
        self.play_t(no_stamp.animate.shift(LEFT * 0.35), run_time=1.0, rate_func=ease_in_out_sine)
        self.hop([grid], run_time=0.8, height=0.14)
        self.play_t(rect.animate.shift(UP * 0.14), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(rect.animate.shift(DOWN * 0.14), run_time=0.9, rate_func=ease_in_out_sine)
        self.hop([no_stamp], run_time=0.8, height=0.14)
        self.end_beat()

        # ---------- B12 takeaway ----------
        self.start_beat(beat["B12"])
        self.clear_stage()
        take = self.label("Design decides what a gap may mean.", color=TEXT_LIGHT, size=42)
        self.slide_in(take, [0, 1.05, 0], run_time=1.2)
        sub = self.label("Break confounding by assignment first.", color=TEXT_MUTED, size=33)
        self.slide_in(sub, [0, -0.12, 0], run_time=1.1)
        rule = Line([-2.8, 0.48, 0], [2.8, 0.48, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.3, rate_func=smooth)
        # snapped arrow icon under takeaway
        a1 = self.arrow_token([-1.5, -1.25, 0], [-0.25, -1.25, 0], GOLD)
        a2 = self.arrow_token([0.55, -1.55, 0], [1.7, -1.75, 0], GOLD)
        a2.set_opacity(0.35)
        for a in (a1, a2):
            a.shift(DOWN * 1.2)
        self.play_t(a1.animate.shift(UP * 1.2), a2.animate.shift(UP * 1.2),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(take.animate.shift(UP * 0.12), sub.animate.shift(UP * 0.12), rule.animate.shift(UP * 0.12),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN * 0.12), sub.animate.shift(DOWN * 0.12), rule.animate.shift(DOWN * 0.12),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(take, sub, rule, a1, a2)
        self.end_beat()

        # ---------- B13 credits ----------
        self.start_beat(beat["B13"])
        self.clear_stage(run_time=0.65)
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
