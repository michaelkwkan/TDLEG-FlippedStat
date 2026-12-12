import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE, PASTEL_PEACH)

# Pilot v5 rebuild (2026-12-12): one insight -- skew melts as n grows, centre
# stays at mu, spread shrinks as sigma/sqrt(n); averaging does not fix bias.
# Layout zones: header y>2.9, stage -2.9..2.9, caption zone y<-3.1 kept clear.
SERIF = "Latin Modern Roman"
BASE = -2.15          # axis baseline (stage zone)
DY = 9.2              # scene units per unit density
AX0, AXW = -5.9, 11.8 / 30.0   # minutes 0..30 -> x

def X(v):
    return AX0 + v * AXW

def Y(d):
    return BASE + d * DY

class T7_3_clt(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.13,"B02":0.98,"B03":1.34,"B04":0.97,"B05":1.17,
                   "B06":1.37,"B07":1.17,"B08":1.45,"B09":1.13,"B10":1.15}

    # --- serif typography + helpers (locked T1_2 v5 template) ---
    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.85):
        return MathTex(tex, color=color).scale(scale)

    def token(self, value, color, radius=0.36):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1,
                   stroke_color=SLATE, stroke_width=3)
        t = Text(str(value), font=SERIF, color=INK_DARK).scale(0.55)
        if t.width > radius * 1.7:
            t.scale(radius * 1.7 / t.width)
        return VGroup(c, t)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

    def _opacity_anims(self, mob, target):
        leaves = mob.submobjects if mob.submobjects else [mob]
        anims = []
        for leaf in leaves:
            if leaf.submobjects:
                anims += self._opacity_anims(leaf, target)
            elif isinstance(leaf, VMobject) and leaf.fill_opacity == 0:
                anims.append(leaf.animate.set_stroke(opacity=target))
            else:
                anims.append(leaf.animate.set_opacity(target))
        return anims

    def fade_out(self, *mobs, run_time=0.8):
        if mobs:
            anims = []
            for m in mobs:
                anims += self._opacity_anims(m, 0)
            self.play_t(*anims, run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def scheme_label(self, text):
        lab = self.label(text, color=TEXT_MUTED, size=24)
        lab.move_to([-6.85 + lab.width / 2, 3.55, 0])
        return lab

    def area_under(self, xs, ys, color):
        pts = [[X(xs[0]), BASE, 0]] + [[X(x), Y(y), 0] for x, y in zip(xs, ys)] + [[X(xs[-1]), BASE, 0]]
        vm = VMobject(fill_color=color, fill_opacity=0.16, stroke_width=0)
        vm.set_points_as_corners(pts)
        return vm

    def appear(self, mob, run_time=0.8):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(1), run_time=run_time, rate_func=smooth)
        return mob

    def hop(self, mobs, run_time=0.45, height=0.2):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    # --- stage furniture ---
    def make_axis(self, xmax=30, ticks=(0, 5, 10, 15, 20, 25, 30), x0=0.0, width=11.8):
        def ax(v):
            return -width / 2 + (v - x0) / (xmax - x0) * width
        line = Line([ax(x0), BASE, 0], [ax(xmax), BASE, 0], color=TEXT_LIGHT, stroke_width=4)
        grp = VGroup(line)
        for t in ticks:
            tick = Line([ax(t), BASE, 0], [ax(t), BASE - 0.14, 0], color=TEXT_MUTED, stroke_width=3)
            lab = self.math(str(t), color=TEXT_MUTED, scale=0.62)
            lab.move_to([ax(t), BASE - 0.42, 0])
            grp.add(tick, lab)
        return grp, ax

    def curve(self, xs, ys, color, width=6, ax=None):
        ax = ax or X
        pts = [[ax(x), Y(y), 0] for x, y in zip(xs, ys)]
        vm = VMobject(color=color, stroke_width=width, fill_opacity=0)
        vm.set_points_smoothly(pts)
        return vm

    def bars(self, hist, color):
        grp = VGroup()
        for i, d in enumerate(hist):
            h = max(d * DY, 0.02)
            rect = Rectangle(width=AXW * 0.92, height=h, fill_color=color,
                             fill_opacity=0.55, stroke_color=color, stroke_width=1)
            rect.move_to([X(i + 0.5), BASE + h / 2, 0])
            grp.add(rect)
        return grp

    def bracket(self, x1, x2, y, color, label_tex=None, scale=0.8):
        parts = [Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=4),
                 Line([x1, y - 0.12, 0], [x1, y + 0.12, 0], color=color, stroke_width=4),
                 Line([x2, y - 0.12, 0], [x2, y + 0.12, 0], color=color, stroke_width=4)]
        grp = VGroup(*parts)
        if label_tex:
            lab = self.math(label_tex, color=color, scale=scale)
            lab.move_to([(x1 + x2) / 2, y + 0.38, 0])
            grp.add(lab)
        return grp

    def mu_line(self, top=2.0):
        return DashedLine([X(10), BASE, 0], [X(10), top, 0],
                          color=GOLD, stroke_width=4, dash_length=0.16)

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30).move_to([0, 2.55, 0])
        title = self.label("When Averages Turn Bell-Shaped", color=TEXT_LIGHT, size=52).move_to([0, 1.55, 0])
        topic = self.label("Topic 7.3 · Central Limit Theorem", color=TEXT_MUTED, size=30).move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2).move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 mystery hook ----------
        self.start_beat(beat["B01"])
        scheme = self.scheme_label("synthetic model · one job")
        self.appear(scheme, 0.7)
        axis, _ = self.make_axis()
        self.play_t(Create(axis), run_time=1.4, rate_func=smooth)
        pop_curve = self.curve(v["xs"], v["dens_n1"], PASTEL_PEACH, width=7)
        pop_area = self.area_under(v["xs"], v["dens_n1"], PASTEL_PEACH)
        pop_area.set_opacity(0); self.add(pop_area)
        self.play_t(Create(pop_curve), pop_area.animate.set_opacity(0.16),
                    run_time=3.2, rate_func=ease_in_out_sine)
        dots = VGroup()
        stack = {}
        for val in v["sim_n1_dots"][:72]:
            b = int(val // 1.5)
            k = stack.get(b, 0); stack[b] = k + 1
            d = Dot(radius=0.055, color=CYAN, fill_opacity=0.75)
            d.move_to([X(val), BASE + 0.14 + (k % 6) * 0.13, 0])
            dots.add(d)
        for d in dots:
            d.shift(UP * 5.4); self.add(d)
        waves = [VGroup(*list(dots)[i::8]) for i in range(8)]
        for w in waves:
            self.play_t(w.animate.shift(DOWN * 5.4), run_time=0.55, rate_func=ease_in_quad)
        mu = self.mu_line(top=0.4)
        self.play_t(Create(mu), run_time=1.2, rate_func=smooth)
        bundle = self.bracket(X(1), X(9), 1.15, PASTEL_PURPLE, r"\text{average of }5\ ?", scale=0.85)
        bundle.shift(UP * 1.2)
        self.play_t(bundle.animate.shift(DOWN * 1.2), run_time=1.4, rate_func=ease_out_cubic)
        question = self.label("What silhouette emerges?", color=TEXT_LIGHT, size=40)
        self.slide_in(question, [0, 2.55, 0], run_time=1.2)
        self.play_t(pop_curve.animate.set_stroke(width=10), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(pop_curve.animate.set_stroke(width=7), run_time=1.4, rate_func=ease_in_out_sine)
        self.hook = VGroup(scheme, axis, pop_curve, pop_area, dots, mu, bundle, question)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        # Fully clear the B01 stage (no dimmed ghost curve/axis/mu behind the
        # silhouettes); B03 recreates it fresh. Combined run_time preserves
        # the previous 0.9 + 0.8 beat timing.
        self.fade_out(bundle, question, dots, pop_area, pop_curve, axis, mu,
                      run_time=1.7)
        guess = self.label("Pause. Guess first.", color=GOLD, size=36)
        self.slide_in(guess, [0, 2.9, 0], run_time=1.0)
        minis = VGroup()
        specs = [(v["dens_n1"], "still lopsided", PASTEL_PEACH, -4.2),
                 (v["dens_n5"], "in between", PASTEL_PURPLE, 0.0),
                 (v["dens_n100"], "bell-like", PASTEL_GREEN, 4.2)]
        for dens, lab, col, cx in specs:
            peak = max(dens)
            pts = [[cx - 1.7 + (x / 30) * 3.4, -0.9 + (y / peak) * 1.9, 0]
                   for x, y in zip(v["xs"], dens)]
            c = VMobject(color=col, stroke_width=6, fill_opacity=0); c.set_points_smoothly(pts)
            base = Line([cx - 1.7, -0.9, 0], [cx + 1.7, -0.9, 0], color=TEXT_MUTED, stroke_width=3)
            t = self.label(lab, color=col, size=30).move_to([cx, -1.45, 0])
            minis.add(VGroup(c, base, t))
        for m in minis:
            m.shift(DOWN * 1.6)
        self.play_t(LaggedStart(*[m.animate.shift(UP * 1.6) for m in minis], lag_ratio=0.25),
                    run_time=2.2, rate_func=ease_out_cubic)
        q_tok = self.token("?", GOLD, radius=0.36).move_to([-4.2, 1.55, 0])
        self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [0, 1.55, 0], angle=-0.45), run_time=2.6, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [4.2, 1.55, 0], angle=-0.45), run_time=2.6, rate_func=ease_in_out_sine)
        self.predict = VGroup(guess, minis, q_tok)
        self.end_beat()

        # ---------- B03 population, n=1 ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict, run_time=0.8)
        # Recreate the population stage cleared in B02. Build the fade-in
        # anims before zeroing opacity so _opacity_anims still sees the
        # MathTex glyphs' nonzero fill (zero-fill branch is stroke-only).
        axis, _ = self.make_axis()
        pop_curve = self.curve(v["xs"], v["dens_n1"], PASTEL_PEACH, width=7)
        mu = self.mu_line(top=0.4)
        pop_area = self.area_under(v["xs"], v["dens_n1"], PASTEL_PEACH)
        restore = [*self._opacity_anims(pop_curve, 1),
                   *self._opacity_anims(axis, 1),
                   *self._opacity_anims(mu, 1)]
        for m in (axis, pop_curve, mu, pop_area):
            m.set_opacity(0); self.add(m)
        self.play_t(*restore, pop_area.animate.set_opacity(0.16),
                    run_time=0.9, rate_func=smooth)
        scheme2 = self.scheme_label("population · one job at a time")
        self.play_t(scheme.animate.set_opacity(0), run_time=0.5, rate_func=smooth)
        self.remove(scheme); self.appear(scheme2, 0.7); scheme = scheme2
        head = self.math(r"\text{exponential population}", color=PASTEL_PEACH, scale=0.95)
        self.slide_in(head, [-3.4, 2.75, 0], run_time=1.0)
        mu_lab = self.math(r"\mu=10", color=GOLD, scale=0.95)
        self.slide_in(mu_lab, [X(10) - 1.3, 1.5, 0], run_time=0.9)
        sigma_br = self.bracket(X(10), X(20), 0.15, CYAN, r"\sigma=10", scale=0.85)
        sigma_br.shift(UP * 1.1)
        self.play_t(sigma_br.animate.shift(DOWN * 1.1), run_time=1.4, rate_func=ease_out_cubic)
        # individual dots rain again, stacked by value
        dots2 = VGroup(); stack = {}
        for val in v["sim_n1_dots"][:120]:
            b = int(val // 1.0); k = stack.get(b, 0); stack[b] = k + 1
            d = Dot(radius=0.05, color=CYAN, fill_opacity=0.7)
            d.move_to([X(val), BASE + 0.12 + (k % 5) * 0.12, 0])
            dots2.add(d)
        for d in dots2:
            d.shift(UP * 5.2); self.add(d)
        for w in [VGroup(*list(dots2)[i::10]) for i in range(10)]:
            self.play_t(w.animate.shift(DOWN * 5.2), run_time=0.5, rate_func=ease_in_quad)
        tail_xs = [x for x in v["xs"] if x >= 20]
        tail_ys = [y for x, y in zip(v["xs"], v["dens_n1"]) if x >= 20]
        tail = self.curve(tail_xs, tail_ys, CORAL, width=11)
        self.play_t(Create(tail), run_time=1.6, rate_func=smooth)
        tail_lab = self.label("long right tail", color=CORAL, size=30)
        self.slide_in(tail_lab, [X(23), 1.35, 0], run_time=1.0)
        self.play_t(tail.animate.set_stroke(width=14), run_time=1.2, rate_func=ease_in_out_sine)
        self.play_t(tail.animate.set_stroke(width=11), run_time=1.2, rate_func=ease_in_out_sine)
        self.pop_stage = VGroup(scheme, axis, pop_curve, pop_area, mu, head, mu_lab, sigma_br, dots2, tail, tail_lab)
        self.end_beat()

        # ---------- B04 n=5: quintets fuse, rain, histogram ----------
        self.start_beat(beat["B04"])
        self.fade_out(head, sigma_br, tail, tail_lab, dots2, pop_curve, pop_area, run_time=1.0)
        scheme3 = self.scheme_label("n = 5 · independent draws · reset each sample")
        self.play_t(scheme.animate.set_opacity(0), run_time=0.4, rate_func=smooth)
        self.remove(scheme); self.appear(scheme3, 0.7); scheme = scheme3
        sample_lab = self.label("one sample of 5 jobs (minutes)", color=PASTEL_PURPLE, size=26)
        self.slide_in(sample_lab, [0, 2.95, 0], run_time=0.9)
        fused_dots = []
        for qi in (0, 2, 3):  # includes the marathon quintet
            q = v["exemplar_quintets"][qi]
            toks = VGroup()
            for j, job in enumerate(q["jobs"]):
                tok = self.token(f"{job:.0f}", PASTEL_PURPLE, radius=0.34)
                tok.move_to([-3.6 + j * 1.8, 2.25, 0]); toks.add(tok)
            for tok in toks:
                tok.shift(UP * 1.5); self.add(tok)
            self.play_t(LaggedStart(*[t.animate.shift(DOWN * 1.5) for t in toks], lag_ratio=0.18),
                        run_time=1.3, rate_func=ease_out_bounce)
            mean_tok = self.token(f"{q['mean']:.1f}", PASTEL_GREEN, radius=0.38)
            mean_tok.move_to([X(min(q["mean"], 29)), 0.9, 0])
            self.play_t(*[self.arc_to(t, [X(min(q["mean"], 29)), 0.9, 0],
                                      angle=0.35 if t.get_center()[0] < X(q["mean"]) else -0.35)
                          for t in toks], run_time=1.5, rate_func=ease_in_out_sine)
            self.play_t(ReplacementTransform(toks, mean_tok), run_time=0.45, rate_func=smooth)
            self.play_t(mean_tok.animate.move_to([X(min(q["mean"], 29)), BASE + 0.42, 0]),
                        run_time=0.9, rate_func=ease_in_quad)
            fused_dots.append(mean_tok)
        self.fade_out(sample_lab, run_time=0.6)
        # rain of 600 seeded means first; histogram bars rise from the pile
        bars5 = self.bars(v["hist"]["5"], CYAN)
        for rect in bars5:
            rect.set_opacity(0)
        self.add(bars5)
        rain = VGroup(); stack = {}
        for val in v["rain_n5"]:
            b = min(int(val // 1.0), 29); k = stack.get(b, 0); stack[b] = k + 1
            col, row = k % 5, k // 5
            d = Dot(radius=0.032, color=PASTEL_GREEN, fill_opacity=0.65)
            d.move_to([X(b) + 0.07 + col * 0.07, BASE + 0.08 + row * 0.065, 0])
            rain.add(d)
        rain_list = list(rain)
        import random as _random
        _random.Random(v["seed"]).shuffle(rain_list)
        waves = [VGroup(*rain_list[i::12]) for i in range(12)]
        for w in waves:
            w.shift(UP * 5.8); self.add(w)
        for w in waves:
            self.play_t(w.animate.shift(DOWN * 5.8), run_time=0.42, rate_func=ease_in_quad)
        self.play_t(*[r.animate.set_opacity(0.55) for r in bars5], run_time=1.2, rate_func=smooth)
        curve5 = self.curve(v["xs"], v["dens_n5"], PASTEL_PURPLE, width=7)
        self.play_t(Create(curve5), run_time=2.0, rate_func=smooth)
        n_lab = self.math(r"n=5:\ \mathrm{SD}(\bar{x})\approx4.47,\ \text{skew}\approx0.89",
                          color=PASTEL_PURPLE, scale=0.9)
        self.slide_in(n_lab, [3.0, 2.95, 0], run_time=1.0)
        sd_br = self.bracket(X(10 - v["sd"]["5"]), X(10 + v["sd"]["5"]), 0.55, GOLD,
                             r"\mu\pm\sigma/\sqrt{5}", scale=0.75)
        sd_br.shift(UP * 1.0)
        self.play_t(sd_br.animate.shift(DOWN * 1.0), run_time=1.2, rate_func=ease_out_cubic)
        self.hist_stage = VGroup(scheme, axis, mu, mu_lab, bars5, rain, curve5, n_lab, sd_br, *fused_dots)
        self.bars_cur, self.curve_cur, self.n_lab, self.sd_br, self.rain, self.scheme = \
            bars5, curve5, n_lab, sd_br, rain, scheme
        self.fused_dots = fused_dots
        self.end_beat()

        # ---------- B05 morph n=5 -> 30 -> 100 ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.rain, *self.fused_dots, run_time=1.0)
        for n, col in ((30, CYAN), (100, PASTEL_GREEN)):
            new_bars = self.bars(v["hist"][str(n)], col)
            new_curve = self.curve(v["xs"], v[f"dens_n{n}"], col, width=7)
            sd_txt = f"{v['sd'][str(n)]:.2f}"; sk_txt = f"{v['skew'][str(n)]:.2f}"
            new_lab = self.math(rf"n={n}:\ \mathrm{{SD}}(\bar{{x}})\approx{sd_txt},\ \text{{skew}}\approx{sk_txt}",
                                color=col, scale=0.9).move_to([3.0, 2.95, 0])
            new_br = self.bracket(X(10 - v["sd"][str(n)]), X(10 + v["sd"][str(n)]),
                                  0.55 if n == 30 else 1.85, GOLD,
                                  rf"\mu\pm\sigma/\sqrt{{{n}}}", scale=0.75)
            scheme_n = self.scheme_label(f"n = {n} · independent draws · reset each sample")
            self.play_t(Transform(self.bars_cur, new_bars),
                        Transform(self.curve_cur, new_curve),
                        ReplacementTransform(self.n_lab, new_lab),
                        ReplacementTransform(self.sd_br, new_br),
                        ReplacementTransform(self.scheme, scheme_n),
                        run_time=6.4, rate_func=ease_in_out_sine)
            self.scheme = scheme_n
            self.n_lab = new_lab
            self.sd_br = new_br
            self.play_t(mu.animate.set_stroke(width=7), run_time=0.9, rate_func=ease_in_out_sine)
            self.play_t(mu.animate.set_stroke(width=4), run_time=0.9, rate_func=ease_in_out_sine)
            self.hop([mu_lab], run_time=0.6, height=0.14)
        self.hop([self.n_lab], run_time=0.7, height=0.14)
        centre_lab = self.label("centre never moves", color=GOLD, size=30)
        # y=2.90 keeps clear of the mu +/- sigma/sqrt(100) bracket label
        # (centred x=-1.97, y=2.23) and of the scheme/n labels above.
        self.slide_in(centre_lab, [-4.55, 2.90, 0], run_time=1.0)
        self.play_t(self.curve_cur.animate.set_stroke(width=10), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(self.curve_cur.animate.set_stroke(width=7), run_time=1.3, rate_func=ease_in_out_sine)
        self.morph_stage = VGroup(self.scheme, axis, mu, mu_lab, self.bars_cur,
                                  self.curve_cur, self.n_lab, self.sd_br, centre_lab)
        self.centre_lab = centre_lab
        self.end_beat()

        # ---------- B06 formalise with synchronized highlights ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.morph_stage, run_time=1.0)
        head = self.label("The central limit theorem", color=TEXT_LIGHT, size=42)
        self.slide_in(head, [0, 3.15, 0], run_time=1.1)
        # mini bell (n=100 exact curve, rescaled for display) + centre line + bracket
        dens = v["dens_n30"]; peak = max(dens)
        pts = [[-3.4 + ((x - 5) / 10) * 6.8, -1.55 + (y / peak) * 2.0, 0]
               for x, y in zip(v["xs"], dens) if 5 <= x <= 15]
        bell = VMobject(color=PASTEL_GREEN, stroke_width=7, fill_opacity=0); bell.set_points_smoothly(pts)
        bell_base = Line([-3.4, -1.55, 0], [3.4, -1.55, 0], color=TEXT_MUTED, stroke_width=3)
        bell_mu = DashedLine([0.0, -1.55, 0], [0.0, 0.75, 0], color=GOLD,
                             stroke_width=4, dash_length=0.14)
        self.play_t(Create(bell_base), Create(bell), run_time=2.0, rate_func=smooth)
        self.play_t(Create(bell_mu), run_time=1.0, rate_func=smooth)
        eq = MathTex(r"\bar{X}", r"\ \dot\sim\ ", r"N(", r"\mu", r",\ ",
                     r"\sigma^2/n", r")", color=TEXT_LIGHT).scale(1.25)
        eq.move_to([0, 1.95, 0])
        for part in eq:
            part.set_opacity(0); self.add(part)
        for part in eq:
            self.play_t(part.animate.set_opacity(1).shift(UP * 0.12), run_time=0.55, rate_func=ease_out_cubic)
        # synchronized highlights: mu <-> gold line; sigma^2/n <-> bracket; x-bar <-> bell
        self.play_t(eq[3].animate.set_color(GOLD).scale(1.25),
                    bell_mu.animate.set_stroke(width=8), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(eq[3].animate.set_color(TEXT_LIGHT).scale(1 / 1.25),
                    bell_mu.animate.set_stroke(width=4), run_time=1.0, rate_func=ease_in_out_sine)
        se_br = self.bracket(-1.24, 1.24, -1.95, CYAN,
                             r"\sigma/\sqrt{n}", scale=0.8)
        se_br[3].move_to([0, -2.5, 0])  # label below bracket, clear of base line
        se_br.shift(DOWN * 0.9)
        self.play_t(eq[5].animate.set_color(CYAN).scale(1.2),
                    se_br.animate.shift(UP * 0.9), run_time=1.5, rate_func=ease_out_cubic)
        self.play_t(eq[5].animate.set_color(TEXT_LIGHT).scale(1 / 1.2), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(eq[0].animate.set_color(PASTEL_GREEN).scale(1.25),
                    bell.animate.set_stroke(width=11), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(eq[0].animate.set_color(TEXT_LIGHT).scale(1 / 1.25),
                    bell.animate.set_stroke(width=7), run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(eq[3].animate.set_color(GOLD), bell_mu.animate.set_stroke(width=8),
                    eq[5].animate.set_color(CYAN), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(eq[3].animate.set_color(TEXT_LIGHT), bell_mu.animate.set_stroke(width=4),
                    eq[5].animate.set_color(TEXT_LIGHT), run_time=1.4, rate_func=ease_in_out_sine)
        std_form = self.math(r"\dfrac{\bar{X}-\mu}{\sigma/\sqrt{n}}\ \longrightarrow\ N(0,1)",
                             color=TEXT_MUTED, scale=0.95)
        self.slide_in(std_form, [4.55, 0.3, 0], run_time=1.1)
        assume = self.label("independent copies · finite variance", color=TEXT_MUTED, size=26)
        self.slide_in(assume, [0, -2.85, 0], run_time=1.0)
        self.formal_stage = VGroup(head, bell, bell_base, bell_mu, eq, se_br, std_form, assume)
        self.end_beat()

        # ---------- B07 trap: no magic 30, far tail ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.formal_stage, run_time=1.0)
        scheme7 = self.scheme_label("n = 30 · exact versus bell")
        self.appear(scheme7, 0.7)
        axis7, _ = self.make_axis()
        self.play_t(Create(axis7), run_time=1.2, rate_func=smooth)
        mu7 = self.mu_line(top=1.2)
        exact = self.curve(v["xs"], v["dens_n30"], CYAN, width=7)
        approx = DashedVMobject(self.curve(v["xs"], v["dens_clt30"], CORAL, width=6), num_dashes=42)
        self.play_t(Create(mu7), Create(exact), run_time=2.4, rate_func=smooth)
        self.play_t(Create(approx), run_time=2.4, rate_func=smooth)
        leg1 = self.label("exact", color=CYAN, size=28).move_to([5.3, 2.05, 0])
        leg2 = self.label("bell approximation", color=CORAL, size=28).move_to([5.3, 1.5, 0])
        self.slide_in(leg1, [5.3, 2.05, 0], run_time=0.8)
        self.slide_in(leg2, [5.3, 1.5, 0], run_time=0.8)
        centre_ok = self.label("centre: close ✓", color=PASTEL_GREEN, size=30)
        self.slide_in(centre_ok, [X(10) - 2.6, 2.15, 0], run_time=1.0)
        # shade exact tail beyond 15
        tx = [x for x in v["xs"] if x >= 15]
        ty = [y for x, y in zip(v["xs"], v["dens_n30"]) if x >= 15]
        shade_pts = [[X(15), BASE, 0]] + [[X(x), Y(y), 0] for x, y in zip(tx, ty)] + [[X(30), BASE, 0]]
        shade = VMobject(fill_color=CORAL, fill_opacity=0.55, stroke_width=0)
        shade.set_points_as_corners(shade_pts)
        shade.set_opacity(0); self.add(shade)
        thresh = DashedLine([X(15), BASE, 0], [X(15), 0.6, 0], color=CORAL,
                            stroke_width=4, dash_length=0.14)
        self.play_t(Create(thresh), shade.animate.set_opacity(0.55), run_time=1.8, rate_func=smooth)
        tail_lab = self.math(r"P(\bar{x}>15):\ \text{exact }0.73\%\ \text{vs bell }0.31\%",
                             color=CORAL, scale=0.9)
        self.slide_in(tail_lab, [1.9, 2.75, 0], run_time=1.1)
        ratio = self.math(r"\approx2.4\times", color=GOLD, scale=1.5)
        ratio.move_to([X(18), 0.45, 0]); ratio.set_opacity(0); self.add(ratio)
        self.play_t(ratio.animate.set_opacity(1).scale(1.15), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(ratio.animate.scale(1 / 1.15), shade.animate.set_opacity(0.8),
                    run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(shade.animate.set_opacity(0.55), run_time=1.3, rate_func=ease_in_out_sine)
        self.hop([leg1, leg2], run_time=0.7, height=0.12)
        self.play_t(ratio.animate.scale(1.12), shade.animate.set_opacity(0.85),
                    run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(ratio.animate.scale(1 / 1.12), shade.animate.set_opacity(0.55),
                    run_time=1.4, rate_func=ease_in_out_sine)
        self.tail_stage = VGroup(scheme7, axis7, mu7, exact, approx, leg1, leg2,
                                 centre_ok, shade, thresh, tail_lab, ratio)
        self.end_beat()

        # ---------- B08 trap: bias not fixed ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.tail_stage, run_time=1.0)
        scheme8 = self.scheme_label("biased frame · n = 400")
        self.appear(scheme8, 0.7)
        axis8, ax8 = self.make_axis(xmax=57, ticks=(40, 45, 50, 55), x0=40.0)
        self.play_t(Create(axis8), run_time=1.2, rate_func=smooth)
        def bias_curve(ys, color, width=7):
            pts = [[ax8(x), Y(y), 0] for x, y in zip(v["bias_xs"], ys)]
            vm = VMobject(color=color, stroke_width=width); vm.set_points_smoothly(pts)
            return vm
        target = bias_curve(v["bias_curves"]["target"], PASTEL_GREEN)
        frame = bias_curve(v["bias_curves"]["frame"], CORAL)
        # frame starts wide (schematic morph) and squeezes around 52
        wide = frame.copy().stretch(3.2, 0, about_point=np.array([ax8(52), BASE, 0]))
        wide.set_opacity(0.45)
        self.add(wide)
        self.play_t(Create(target), run_time=2.0, rate_func=smooth)
        t_lab = self.math(r"\text{target }\mu=45", color=PASTEL_GREEN, scale=0.9)
        self.slide_in(t_lab, [ax8(45), 2.15, 0], run_time=1.0)
        self.play_t(ReplacementTransform(wide, frame), run_time=5.0, rate_func=ease_in_out_sine)
        f_lab = self.math(r"\text{sampled frame }52", color=CORAL, scale=0.9)
        self.slide_in(f_lab, [ax8(52), 2.15, 0], run_time=1.0)
        se8 = self.bracket(ax8(51), ax8(53), -0.75, CYAN, r"\mathrm{SE}=1", scale=0.8)
        se8.shift(UP * 1.0)
        self.play_t(se8.animate.shift(DOWN * 1.0), run_time=1.3, rate_func=ease_out_cubic)
        bias_br = self.bracket(ax8(45), ax8(52), 1.12, GOLD, r"\text{bias}=7\ \mathrm{SE}", scale=0.9)
        bias_br.shift(UP * 1.0)
        self.play_t(bias_br.animate.shift(DOWN * 1.0), run_time=1.5, rate_func=ease_out_cubic)
        cross = VGroup(Line([-0.22, -0.22, 0], [0.22, 0.22, 0], color=CORAL, stroke_width=7),
                       Line([-0.22, 0.22, 0], [0.22, -0.22, 0], color=CORAL, stroke_width=7))
        cross.move_to([ax8(45), 0.1, 0]); cross.set_opacity(0); self.add(cross)
        self.play_t(cross.animate.set_opacity(1).scale(1.3), run_time=1.2, rate_func=ease_out_cubic)
        indiv = self.label("one journey: SD 20 · unchanged", color=TEXT_MUTED, size=28)
        self.slide_in(indiv, [0, -3.0, 0], run_time=1.0)
        self.play_t(frame.animate.set_stroke(width=10), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(frame.animate.set_stroke(width=7), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(target.animate.set_stroke(width=10), cross.animate.scale(1.2),
                    run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(target.animate.set_stroke(width=7), cross.animate.scale(1 / 1.2),
                    run_time=1.5, rate_func=ease_in_out_sine)
        self.bias_stage = VGroup(scheme8, axis8, target, frame, t_lab, f_lab, se8,
                                 bias_br, cross, indiv)
        self.end_beat()

        # ---------- B09 harder variant, unsolved ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.bias_stage, run_time=0.9)
        head9 = self.label("Harder: your turn", color=TEXT_LIGHT, size=40)
        self.slide_in(head9, [0, 2.85, 0], run_time=1.0)
        formula9 = self.math(r"\text{skewness}(\bar{x})=\dfrac{2}{\sqrt{n}}\ \longrightarrow\ 0.1\ ?",
                             color=CYAN, scale=1.1)
        self.slide_in(formula9, [0, 1.55, 0], run_time=1.1)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=2.6, height=1.3,
                                               color=PASTEL_PURPLE, stroke_width=4), num_dashes=28)
        slot.move_to([0, -0.35, 0]); slot.shift(DOWN * 1.8)
        self.play_t(slot.animate.shift(UP * 1.8), run_time=1.4, rate_func=ease_out_cubic)
        n_lab9 = self.math(r"n=\ ?", color=PASTEL_PURPLE, scale=1.2).move_to([0, -0.35, 0])
        self.appear(n_lab9, 0.8)
        q_toks = VGroup()
        for tx in (-2.6, 0, 2.6):
            qt = self.token("?", GOLD, radius=0.36).move_to([tx, 0.75, 0])
            q_toks.add(qt)
        self.add(q_toks)
        self.play_t(*[qt.animate.move_to([tx, -1.65, 0]) for qt, tx in zip(q_toks, (-2.6, 0, 2.6))],
                    run_time=2.0, rate_func=ease_out_bounce)
        self.hop(list(q_toks), run_time=0.7, height=0.2)
        self.play_t(*[qt.animate.shift(UP * 0.35) for qt in q_toks],
                    run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(*[qt.animate.shift(DOWN * 0.35) for qt in q_toks],
                    run_time=1.4, rate_func=ease_in_out_sine)
        price = self.label("notice the square-root price", color=TEXT_MUTED, size=30)
        self.slide_in(price, [0, -2.55, 0], run_time=1.0)
        self.harder_stage = VGroup(head9, formula9, slot, n_lab9, q_toks, price)
        self.end_beat()

        # ---------- B10 takeaway ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.harder_stage, run_time=0.9)
        dens5, dens100 = v["dens_n5"], v["dens_n100"]
        def mini(dens, col):
            peak = max(dens100)
            pts = [[-2.6 + ((x - 5) / 10) * 5.2, -2.15 + (y / peak) * 1.7, 0]
                   for x, y in zip(v["xs"], dens) if 5 <= x <= 15]
            c = VMobject(color=col, stroke_width=6, fill_opacity=0); c.set_points_smoothly(pts)
            return c
        mini_curve = mini(dens5, PASTEL_PURPLE)
        mini_base = Line([-2.6, -2.15, 0], [2.6, -2.15, 0], color=TEXT_MUTED, stroke_width=3)
        mini_mu = DashedLine([0.0, -2.15, 0], [0.0, -0.35, 0], color=GOLD,
                             stroke_width=4, dash_length=0.13)
        self.play_t(Create(mini_base), Create(mini_curve), Create(mini_mu),
                    run_time=1.8, rate_func=smooth)
        self.play_t(Transform(mini_curve, mini(dens100, PASTEL_GREEN)),
                    run_time=3.0, rate_func=ease_in_out_sine)
        take = self.label("Averages lose skew and narrow.", color=TEXT_LIGHT, size=44)
        self.slide_in(take, [0, 1.65, 0], run_time=1.2)
        sub = self.math(r"\text{centred at }\mu,\quad \mathrm{SD}=\sigma/\sqrt{n}",
                        color=CYAN, scale=1.0)
        self.slide_in(sub, [0, 0.75, 0], run_time=1.1)
        sub2 = self.label("Raw data stay raw. Bias stays bias.", color=TEXT_MUTED, size=32)
        self.slide_in(sub2, [0, -0.05, 0], run_time=1.1)
        rule = Line([-2.6, 1.28, 0], [2.6, 1.28, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.2, rate_func=smooth)
        self.play_t(take.animate.shift(UP * 0.12), sub.animate.shift(UP * 0.12),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN * 0.12), sub.animate.shift(DOWN * 0.12),
                    run_time=1.6, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(mini_curve, mini_base, mini_mu, take, sub, sub2, rule)
        self.end_beat()

        # ---------- B11 credits ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6).move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40).move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32).move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong",
                             color=TEXT_MUTED, size=32).move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
