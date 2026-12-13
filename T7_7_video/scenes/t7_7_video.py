import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - a t interval prices two uncertainties: the mean
# wobbles and sigma is only estimated, so the multiplier is t* (not
# 1.96); the 95% promise holds only while the conditions hold.
# B15 EXTENSION unanswered (deck F60 scheme). 90% mercury CI lines
# withheld (gated Ex III).
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T7_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)
    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)
    def slide_in(self, mob, target, run_time=0.8):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return mob
    def fade_out(self, *mobs, run_time=0.55):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.65):
        keep_fill = mob.fill_opacity if isinstance(mob, VMobject) \
            and not isinstance(mob, VGroup) else None
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
        if keep_fill is not None and keep_fill < opacity:
            mob.set_fill(opacity=keep_fill)
        return mob
    def sway(self, mobs, run_time=1.8, dy=0.07):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
            self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
    def pulse(self, mobs, run_time=1.1, factor=1.14):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.scale(factor) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
            self.play_t(*[m.animate.scale(1 / factor) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
    def logo_plate(self, width=8.2):
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42,
                                 fill_color="#e9ebf5", fill_opacity=0.94,
                                 stroke_width=0)
        return VGroup(plate)
    def header(self, text, color=CYAN, size=32, y=3.38):
        h = self.label(text, color=color, size=size)
        self.slide_in(h, [1.55, y, 0], run_time=0.9)
        return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        s.move_to([max(-4.55, -6.55 + s.width / 2), 3.38, 0])
        self.fade_in(s, run_time=0.4)
        return s
    def beat_open(self, prev, sign_text, head_text):
        # Overlap transition: previous beat fades out while the new
        # signpost fades in and the header slides in, in ONE play_t.
        # Never leaves the stage empty (blank-scan gate, T6_7 QA FAIL).
        prev = [m for m in prev if m is not None]
        sg = self.label(sign_text, color=GOLD, size=20)
        sg.move_to([max(-4.55, -6.55 + sg.width / 2), 3.38, 0])
        sg.set_opacity(0); self.add(sg)
        h = self.label(head_text, color=CYAN, size=32)
        start_x = -7.11 + h.width / 2 + 0.35
        h.move_to([min(start_x, 1.55), 3.38, 0]); self.add(h)
        self.play_t(*[m.animate.set_opacity(0) for m in prev],
                    sg.animate.set_opacity(1),
                    h.animate.move_to([1.55, 3.38, 0]),
                    run_time=0.9, rate_func=ease_out_cubic)
        if prev: self.remove(*prev)
        return sg, h
    def token(self, text, color, r=0.52, size=19):
        t = self.label(text, color=INK_DARK, size=size)
        if t.width > 1.72 * r: t.scale(1.72 * r / t.width)
        if t.height > 1.5 * r: t.scale(1.5 * r / t.height)
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1,
                             stroke_width=0), t)
    def chip(self, text, color, w=2.5, h=0.62, size=21, fill=SURFACE):
        box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                               fill_color=fill, fill_opacity=0.92,
                               stroke_color=color, stroke_width=3)
        t = self.mono(text, color=TEXT_LIGHT, size=size)
        if t.width > w - 0.25: t.scale((w - 0.25) / t.width)
        return VGroup(box, t)
    def window(self, title, cx, cy, w=5.6, h=3.6, color=CYAN):
        win = RoundedRectangle(corner_radius=0.22, width=w, height=h,
                               fill_color=SURFACE, fill_opacity=0.55,
                               stroke_color=color, stroke_width=3)
        win.move_to([cx, cy, 0])
        bar = Line([cx - w / 2 + 0.15, cy + h / 2 - 0.55, 0],
                   [cx + w / 2 - 0.15, cy + h / 2 - 0.55, 0],
                   color=color, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.07, color=c).move_to(
            [cx - w / 2 + 0.35 + 0.3 * i, cy + h / 2 - 0.28, 0])
            for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        t = self.mono(title, color=TEXT_MUTED, size=19)
        t.move_to([cx + 0.35, cy + h / 2 - 0.28, 0])
        return VGroup(win, bar, dots, t)
    def type_lines(self, lines, x, y, color=TEXT_LIGHT, size=21,
                   run_time=0.75, dy=0.5):
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size)
            t.move_to([x + t.width / 2, y - dy * i, 0])
            t.set_opacity(0); self.add(t); texts.append(t)
        cursor = Rectangle(width=0.14, height=0.36, fill_color=GOLD,
                           fill_opacity=1, stroke_width=0)
        for t in texts:
            cursor.move_to([t.get_left()[0] + 0.08, t.get_center()[1], 0])
            self.add(cursor)
            self.play_t(t.animate.set_opacity(1),
                        cursor.animate.move_to(
                            [t.get_right()[0] + 0.2, t.get_center()[1], 0]),
                        run_time=run_time, rate_func=ease_in_out_sine)
            self.remove(cursor)
        return texts
    def seal(self, pos, r=0.42):
        ring = Circle(radius=r, fill_color=SLATE, fill_opacity=1,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        tick = VGroup(
            Line([-0.55 * r, 0, 0], [-0.15 * r, -0.45 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6),
            Line([-0.15 * r, -0.45 * r, 0], [0.6 * r, 0.5 * r, 0],
                 color=PASTEL_GREEN, stroke_width=6))
        g = VGroup(ring, tick); g.move_to(pos)
        return g

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        COLS = [PASTEL_BLUE, CYAN, PASTEL_GREEN, GOLD, PASTEL_PEACH, CORAL, PASTEL_PURPLE]

        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0]-0.1, y, 0], [a[0]-0.1, y, 0], color=color, stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(Line([a[0]-0.1, y, 0], [b[0]+0.1, y, 0],
                        color=color, stroke_width=6)), run_time=0.75, rate_func=ease_out_cubic)
            return ln
        def place(mob, x, y, fade=True):
            mob.move_to([x, y, 0])
            if fade: self.fade_in(mob)
            else: self.add(mob)
            return mob
        def eq(tex, y=-2.55, size=42, color=GOLD, x=0.0):
            m = MathTex(tex, color=color).scale(size/44); m.set_color(color)
            m.move_to([x, y, 0]); self.fade_in(m); return m
        def mapper(xmin, xmax, ymax, base=-1.55, x0=-5.8, x1=5.8, h=3.3):
            def mp(x, y):
                return [x0 + (x - xmin) / (xmax - xmin) * (x1 - x0),
                        base + min(y, ymax) / ymax * h, 0]
            return mp
        def curve_mob(f, xmin, xmax, mp, color=CYAN, n=100):
            pts = [mp(xmin + (xmax - xmin) * i / n,
                      f(xmin + (xmax - xmin) * i / n)) for i in range(n + 1)]
            vm = VMobject(color=color, stroke_width=6)
            vm.set_points_smoothly(pts); vm.set_fill(opacity=0); return vm
        def axis_line(base=-1.55, x0=-5.8, x1=5.8):
            ln = Line([x0, base, 0], [x1, base, 0], color=TEXT_MUTED, stroke_width=3)
            self.fade_in(ln, run_time=0.5); return ln
        def tick(mp, x, text, base=-1.55, color=TEXT_MUTED):
            t = self.label(text, color=color, size=21)
            t.move_to([mp(x, 0)[0], base - 0.34, 0]); t.set_opacity(0); self.add(t)
            self.play_t(t.animate.set_opacity(1), run_time=0.4, rate_func=smooth)
            return t
        def bar(x, base, w, h, color):
            r = Rectangle(width=w, height=max(h, 0.001), fill_color=color,
                          fill_opacity=0.85, stroke_color=color, stroke_width=2)
            r.move_to([x, base + max(h, 0.001) / 2, 0]); return r
        def grow_bar(x, base, w, h, color, run_time=0.9):
            seed = bar(x, base, w, 0.001, color); self.add(seed)
            self.play_t(seed.animate.become(bar(x, base, w, h, color)),
                        run_time=run_time, rate_func=ease_out_cubic)
            return seed
        def bracket(xa, xb, y, color=GOLD):
            return VGroup(Line([xa, y, 0], [xb, y, 0], color=color, stroke_width=5),
                       Line([xa, y-0.14, 0], [xa, y+0.14, 0], color=color, stroke_width=5),
                       Line([xb, y-0.14, 0], [xb, y+0.14, 0], color=color, stroke_width=5))
        def grow_bracket(xa, xb, y, color=GOLD, run_time=1.0):
            seed = bracket(xa, xa + 0.01, y, color); self.add(seed)
            self.play_t(seed.animate.become(bracket(xa, xb, y, color)),
                        run_time=run_time, rate_func=ease_out_cubic)
            return seed

        # B00 title
        prev = []
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Two Uncertainties, One Interval", color=TEXT_LIGHT, size=46); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 7.7 · Interval for a mean", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        prev = [brand, title, topic, logo]; self.end_beat()

        # B01 hook illustrative answer
        self.start_beat(beat["B01"])
        sign, head = self.beat_open(prev, "ILLUSTRATIVE · INVENTED", "Confident, thrice slipped")
        c1 = place(self.chip("0.366 ± 1.96 × 0.0250 ?", GOLD, w=5.2, h=0.95, size=24), -3.2, 2.0)
        c2 = place(self.chip("95% of fillets ?", CORAL, w=4.2, h=0.95, size=24), 3.2, 2.0)
        c3 = place(self.chip("fish safe ?", CORAL, w=3.4, h=0.95, size=24), 3.2, 1.05)
        mp = mapper(0.28, 0.46, 1, base=-1.2)
        ax = axis_line(base=-1.2)
        dot = Dot(radius=0.15, color=CYAN).move_to([mp(0.366, 0)[0], -1.2, 0]); self.fade_in(dot)
        br = grow_bracket(mp(0.317, 0)[0], mp(0.415, 0)[0], 0.35, color=GOLD, run_time=1.6)
        lab = place(self.label("claimed interval 0.317 – 0.415 ppm", color=TEXT_MUTED, size=24), 0, -1.95)
        q = place(self.token("?", GOLD, r=0.5, size=26), -5.6, 0.9)
        self.pulse([c1, c2, c3], run_time=1.4)
        self.sway([br, dot], run_time=1.6, dy=0.05)
        self.pulse([q], run_time=1.2)
        prev = [sign, head, c1, c2, c3, ax, br, dot, lab, q]; self.end_beat()

        # B02 predict commute margin
        self.start_beat(beat["B02"])
        sign, head = self.beat_open(prev, "PREDICT · SYNTHETIC", "Plus or minus what?")
        mp = mapper(25, 65, 1, base=-0.9)
        ax = axis_line(base=-0.9)
        dot = Dot(radius=0.16, color=CYAN).move_to([mp(42.6, 0)[0], -0.9, 0]); self.fade_in(dot)
        dlab = place(self.label("mean 42.6 min", color=CYAN, size=24), mp(42.6, 0)[0] - 0.6, 0.35)
        slab = place(self.label("spread s = 12.5", color=TEXT_MUTED, size=24), -3.9, 1.9)
        nlab = place(self.label("n = 25", color=TEXT_MUTED, size=24), 3.9, 1.9)
        chips = []
        for i, txt in enumerate(("2.5", "4.9", "5.2", "12.5")):
            chips.append(place(self.chip(txt, COLS[i], w=2.4, h=0.9, size=25),
                               -4.8 + 3.2 * i, -2.35))
        plab = place(self.label("Pause and make a guess.", color=GOLD, size=23), 0, -1.55)
        self.pulse(chips, run_time=1.4, factor=1.07)
        self.sway([dot], run_time=1.6, dy=0.05)
        self.wait_t(1.0)
        prev = [sign, head, ax, dot, dlab, slab, nlab, plab, *chips]; self.end_beat()

        # B03 two uncertainties
        self.start_beat(beat["B03"])
        sign, head = self.beat_open(prev, "TWO UNCERTAINTIES", "Two prices in one interval")
        toks = []
        for i, m in enumerate((38.1, 40.4, 42.6, 44.9, 47.2)):
            tk = self.token(f"{m:.1f}", COLS[i], r=0.46, size=17)
            tk.move_to([-5.6 + 1.15 * i, 1.85, 0]); toks.append(tk)
        for tk in toks: self.fade_in(tk, run_time=0.35)
        lab1 = place(self.label("the mean wobbles", color=CYAN, size=25), -3.3, 0.95)
        self.play_t(*[tk.animate.shift(UP * 0.18 if i % 2 == 0 else DOWN * 0.18) for i, tk in enumerate(toks)],
                    run_time=1.2, rate_func=ease_in_out_sine)
        self.play_t(*[tk.animate.shift(DOWN * 0.18 if i % 2 == 0 else UP * 0.18) for i, tk in enumerate(toks)],
                    run_time=1.2, rate_func=ease_in_out_sine)
        chip_s = place(self.chip("s = 12.5", GOLD, w=3.2, h=0.95, size=26), 3.4, 1.85)
        chip_sig = place(self.chip("σ = ?", CORAL, w=2.6, h=0.95, size=26), 3.4, 0.75)
        lab2 = place(self.label("s only guesses σ", color=GOLD, size=25), 3.4, 0.0)
        e = eq(r"\bar x \pm t^{*}\,\mathrm{SE}(\bar x)", y=-2.15, size=46, color=TEXT_LIGHT)
        brlab = place(self.label("both priced into the interval", color=TEXT_MUTED, size=24), 0, -2.85)
        self.pulse([chip_s, chip_sig], run_time=1.2)
        self.sway(toks, run_time=1.4, dy=0.05)
        prev = [sign, head, lab1, chip_s, chip_sig, lab2, e, brlab, *toks]; self.end_beat()

        # B04 the t pivot
        self.start_beat(beat["B04"])
        sign, head = self.beat_open(prev, "THE PIVOT", "Standardise with a guess")
        e1 = eq(r"T=\dfrac{\bar x-\mu}{s/\sqrt{n}}", y=1.55, size=52)
        lab1 = place(self.label("numerator: how far the mean sits from μ", color=TEXT_MUTED, size=24), 0, 0.75)
        lab2 = place(self.label("denominator: the estimated error", color=TEXT_MUTED, size=24), 0, 0.15)
        c1 = place(self.chip("σ known → z, normal", PASTEL_BLUE, w=4.6, h=0.9, size=22), -3.2, -1.05)
        c2 = place(self.chip("σ estimated → t, n − 1 df", GOLD, w=5.0, h=0.9, size=22), 3.2, -1.05)
        warn = place(self.label("swapping in s adds tail wobble", color=CORAL, size=24), 0, -2.15)
        self.pulse([c2], run_time=1.2)
        self.sway([e1], run_time=1.4, dy=0.04)
        prev = [sign, head, e1, lab1, lab2, c1, c2, warn]; self.end_beat()

        # B05 heavier tails: true curves from shipped CSV
        self.start_beat(beat["B05"])
        sign, head = self.beat_open(prev, "HEAVIER TAILS", "Estimating σ fattens tails")
        xs = v["curves"]["xs"]; norm = v["curves"]["normal"]; t4 = v["curves"]["t4"]
        step = 4
        xs_s = xs[::step]; norm_s = norm[::step]; t4_s = t4[::step]
        mp = mapper(-4, 4, 0.45, base=-1.55, h=3.3)
        ax = axis_line(base=-1.55)
        # tail shading bounded by the t4 curve (no clamping)
        def shade(xlo, xhi, ys):
            pts = [[mp(x, y)[0], mp(x, y)[1], 0] for x, y in zip(xs, ys)
                   if xlo <= x <= xhi]
            pts.append([mp(xhi, 0)[0], -1.55, 0]); pts.append([mp(xlo, 0)[0], -1.55, 0])
            poly = Polygon(*pts, color=CORAL, fill_color=CORAL, fill_opacity=0.30,
                           stroke_width=0)
            return poly
        sh_r = shade(2.7764, 4.0, t4); self.fade_in(sh_r, run_time=0.8)
        sh_l = shade(-4.0, -2.7764, t4); self.fade_in(sh_l, run_time=0.8)
        ncur = curve_mob(lambda x: 0.398942 * math.exp(-x * x / 2), -4, 4, mp, color=PASTEL_BLUE)
        self.fade_in(ncur)
        tcur = VMobject(color=CORAL, stroke_width=6)
        tcur.set_points_smoothly([[mp(x, y)[0], mp(x, y)[1], 0] for x, y in zip(xs_s, t4_s)])
        tcur.set_fill(opacity=0); self.fade_in(tcur)
        # dashed markers up to each curve at its critical value
        def dashed(x, ytop, color):
            segs = []
            nseg = 4; step = (ytop - (-1.55)) / nseg
            for i in range(nseg):
                y0 = -1.55 + step * i; y1 = y0 + step * 0.6
                segs.append(Line([mp(x, 0)[0], y0, 0], [mp(x, 0)[0], y1, 0],
                                 color=color, stroke_width=3))
            return VGroup(*segs)
        seg1 = dashed(1.96, mp(1.96, 0.0584)[1], PASTEL_BLUE)
        seg2 = dashed(2.776, mp(2.776, 0.0256)[1], CORAL)
        self.fade_in(seg1, run_time=0.5); self.fade_in(seg2, run_time=0.5)
        l1 = place(self.label("z = 1.960", color=PASTEL_BLUE, size=22), mp(1.96, 0)[0] - 0.75, -1.95)
        l2 = place(self.label("t* = 2.776", color=CORAL, size=22), mp(2.776, 0)[0] + 0.85, -1.95)
        lg = [place(self.label("normal", color=PASTEL_BLUE, size=22), -5.3, 2.35),
              place(self.label("t on 4 df", color=CORAL, size=22), -5.3, 1.85)]
        tab = []
        for i, (df, tc) in enumerate(((4, "2.776"), (9, "2.262"), (24, "2.064"), (60, "2.000"))):
            tab.append(place(self.chip(f"df {df}: {tc}", PASTEL_BLUE if i else GOLD,
                                       w=2.9, h=0.7, size=20), -4.65 + 3.1 * i, -2.62))
        self.sway([ncur, tcur], run_time=1.4, dy=0.03)
        prev = [sign, head, ax, sh_r, sh_l, ncur, tcur, seg1, seg2, l1, l2,
                *lg, *tab]; self.end_beat()

        # B06 inverting the pivot
        self.start_beat(beat["B06"])
        sign, head = self.beat_open(prev, "INVERT THE PIVOT", "Turn the pivot inside out")
        l1 = MathTex(r"P\left(-t^{*}\le T\le t^{*}\right)=0.95", color=TEXT_LIGHT).scale(0.95)
        l1.move_to([0, 1.7, 0]); self.fade_in(l1)
        l2 = MathTex(r"P\left(-t^{*}\frac{s}{\sqrt{n}}\le\bar x-\mu\le t^{*}\frac{s}{\sqrt{n}}\right)=0.95",
                     color=TEXT_LIGHT).scale(0.85)
        l2.move_to([0, 0.55, 0]); self.fade_in(l2)
        l3 = MathTex(r"P\left(\bar x-t^{*}\frac{s}{\sqrt{n}}\le\mu\le\bar x+t^{*}\frac{s}{\sqrt{n}}\right)=0.95",
                     color=GOLD).scale(0.85)
        l3.move_to([0, -0.6, 0]); self.fade_in(l3)
        box = SurroundingRectangle(l3, color=GOLD, buff=0.18, stroke_width=3)
        self.fade_in(box, run_time=0.6)
        e = eq(r"\bar x \pm t^{*}\,\dfrac{s}{\sqrt{n}}", y=-2.15, size=48, color=CYAN)
        lab = place(self.label("μ fixed · x̄ and s random", color=TEXT_MUTED, size=24), 0, -2.85)
        self.pulse([l3, box], run_time=1.2, factor=1.05)
        self.sway([l1, l2], run_time=1.4, dy=0.04)
        prev = [sign, head, l1, l2, l3, box, e, lab]; self.end_beat()

        # B07 commute worked example
        self.start_beat(beat["B07"])
        sign, head = self.beat_open(prev, "EXAMPLE · SYNTHETIC", "The commute interval")
        e1 = eq(r"\mathrm{SE}=\dfrac{12.5}{\sqrt{25}}=2.50\ \mathrm{min}", y=1.9, size=44, color=TEXT_LIGHT)
        e2 = eq(r"\mathrm{margin}=2.064\times2.50=5.16\ \mathrm{min}", y=0.85, size=44)
        mp = mapper(30, 55, 1, base=-1.35)
        ax = axis_line(base=-1.35)
        dot = Dot(radius=0.15, color=CYAN).move_to([mp(42.6, 0)[0], -1.35, 0]); self.fade_in(dot)
        br = grow_bracket(mp(37.44, 0)[0], mp(47.76, 0)[0], -0.55, color=GOLD, run_time=1.4)
        blab = place(self.label("(37.44, 47.76) min", color=GOLD, size=25), 0, -0.05)
        ticks = [tick(mp, x, str(x), base=-1.35) for x in (30, 40, 50)]
        zchip = place(self.chip("1.96 × 2.50 = 4.90 — too narrow", CORAL, w=5.6, h=0.8, size=21), 0, -2.45)
        x1 = cross_out(zchip)
        self.pulse([br, blab], run_time=1.2)
        self.sway([dot], run_time=1.2, dy=0.05)
        prev = [sign, head, e1, e2, ax, dot, br, blab, zchip, x1, *ticks]; self.end_beat()

        # B08 reading the interval
        self.start_beat(beat["B08"])
        sign, head = self.beat_open(prev, "READ IT RIGHT", "Compatible, not certain")
        mp = mapper(20, 60, 1, base=0.55)
        ax = axis_line(base=0.55)
        br = grow_bracket(mp(37.44, 0)[0], mp(47.76, 0)[0], 1.35, color=GOLD, run_time=1.3)
        blab = place(self.label("compatible values 37 – 48", color=GOLD, size=25), 0, 1.95)
        c1 = place(self.chip("P(μ inside) = 95% ?", CORAL, w=4.6, h=0.9, size=23), -3.3, -0.55)
        x1 = cross_out(c1)
        c2 = place(self.chip("95% of students 37–48 ?", CORAL, w=5.2, h=0.9, size=23), 3.3, -0.55)
        x2 = cross_out(c2)
        mp2 = mapper(20, 60, 1, base=-1.85)
        ax2 = axis_line(base=-1.85)
        brw = grow_bracket(mp2(30.1, 0)[0], mp2(55.1, 0)[0], -1.35, color=CYAN, run_time=1.1)
        labw = place(self.label("individuals · s = 12.5", color=CYAN, size=23), -3.4, -2.55)
        brn = grow_bracket(mp2(40.1, 0)[0], mp2(45.1, 0)[0], -2.2, color=GOLD, run_time=1.1)
        labn = place(self.label("mean · SE = 2.5", color=GOLD, size=23), 3.6, -2.55)
        self.pulse([br], run_time=1.1)
        prev = [sign, head, ax, br, blab, c1, c2, x1, x2, ax2, brw, labw, brn, labn]; self.end_beat()

        # B09 width law + battery chip
        self.start_beat(beat["B09"])
        sign, head = self.beat_open(prev, "WIDTH LAW", "Square-root prices")
        wc = v["commute"]["width_curve"]
        mp = mapper(0, 400, 6.5, base=-1.35, x0=-6.1, x1=1.4, h=3.6)
        ax = axis_line(base=-1.35, x0=-6.1, x1=1.4)
        pts = [[mp(n, m)[0], mp(n, m)[1], 0] for n, m in wc if n >= 20]
        cur = VMobject(color=CYAN, stroke_width=6); cur.set_points_smoothly(pts)
        cur.set_fill(opacity=0); self.fade_in(cur)
        dots = []
        for n, m, txt, dx, dy in ((25, 5.16, "n=25 · 5.16", 1.5, 0.6), (100, 2.48, "n=100 · 2.48", 0.2, -0.55)):
            d = Dot(radius=0.13, color=CORAL).move_to(mp(n, m)); self.fade_in(d, run_time=0.4)
            dots.append(d)
            dots.append(place(self.label(txt, color=TEXT_LIGHT, size=21),
                              mp(n, m)[0] + dx, mp(n, m)[1] + dy))
        ticks = [tick(mp, x, str(x), base=-1.35) for x in (0, 100, 200, 300, 400)]
        ratio = place(self.chip("ratio 0.48, not 0.50", GOLD, w=4.0, h=0.8, size=21), 2.0, 2.35)
        batt = place(self.chip("16 batteries: 8.42 ± 0.51", PASTEL_GREEN, w=5.0, h=0.8, size=21), 4.35, -0.35)
        blab = place(self.label("(7.91, 8.93) hours", color=PASTEL_GREEN, size=21), 4.35, -1.05)
        dim = place(self.label("each halving ≈ 4× the data", color=TEXT_MUTED, size=22), 4.35, -1.95)
        e = eq(r"\mathrm{margin}=t^{*}\dfrac{s}{\sqrt{n}}", y=-2.62, size=40, x=-2.4)
        self.sway([cur], run_time=1.3, dy=0.03)
        self.pulse(dots, run_time=1.1)
        prev = [sign, head, ax, cur, ratio, batt, blab, dim, e, *dots, *ticks]; self.end_beat()

        # B10 conditions: three cards
        self.start_beat(beat["B10"])
        sign, head = self.beat_open(prev, "CONDITIONS", "Three checks first")
        cards = []
        for i, (title, sub, col) in enumerate((
                ("random + independent", "lives in the design", CYAN),
                ("no extreme outlier", "plot the data", GOLD),
                ("roughly normal, or n large", "histogram · QQ · skew", PASTEL_GREEN))):
            card = RoundedRectangle(corner_radius=0.2, width=4.1, height=2.5,
                                    fill_color=SURFACE, fill_opacity=0.92,
                                    stroke_color=col, stroke_width=3)
            card.move_to([-4.5 + 4.5 * i, 0.55, 0])
            t1 = self.label(title, color=col, size=24)
            if t1.width > 3.7: t1.scale(3.7 / t1.width)
            t1.move_to(card.get_center() + UP * 0.45)
            t2 = self.label(sub, color=TEXT_MUTED, size=22)
            if t2.width > 3.7: t2.scale(3.7 / t2.width)
            t2.move_to(card.get_center() + DOWN * 0.55)
            g = VGroup(card, t1, t2)
            self.fade_in(g, run_time=0.6)
            cards.append(g)
        lab = place(self.label("check both design and shape — and say what you found",
                               color=TEXT_MUTED, size=24), 0, -1.6)
        e = eq(r"\mathrm{SE}=\dfrac{s}{\sqrt{n}}\ \text{assumes all three}",
               y=-2.55, size=38, color=TEXT_LIGHT)
        self.pulse(cards, run_time=1.2, factor=1.05)
        prev = [sign, head, lab, e, *cards]; self.end_beat()

        # B11 what breaks: 2x2 grid
        self.start_beat(beat["B11"])
        sign, head = self.beat_open(prev, "WHAT BREAKS", "Breaks quietly")
        panels = []
        # (1) top-left: clustered groups, true SE > s/sqrt(n)
        g1 = VGroup()
        for gx in (-4.6, -2.9):
            ring = Circle(radius=0.72, stroke_color=PASTEL_PURPLE, stroke_width=3)
            ring.move_to([gx, 1.7, 0]); g1.add(ring)
            for dx, dy in ((0, 0.22), (0.3, -0.18), (-0.3, -0.18)):
                g1.add(Dot(radius=0.09, color=PASTEL_PURPLE).move_to([gx + dx, 1.7 + dy, 0]))
        l1 = self.label("clusters: true SE > s/√n", color=PASTEL_PURPLE, size=21)
        l1.move_to([-3.75, 0.65, 0]); g1.add(l1)
        # (2) top-right: skewed shape, symmetric band fails lopsidedly
        mp2 = mapper(0, 10, 1, base=0.9, x0=0.8, x1=6.2, h=1.4)
        skew = lambda x: math.exp(-0.5 * ((math.log(max(x, 0.3)) - 1.1) / 0.7) ** 2) / max(x, 0.3)
        sk = curve_mob(skew, 0.4, 9.5, mp2, color=CORAL)
        sk_ax = Line([0.8, 0.9, 0], [6.2, 0.9, 0], color=TEXT_MUTED, stroke_width=3)
        l2 = self.label("skew: band fails lopsidedly", color=CORAL, size=21)
        l2.move_to([3.5, 0.55, 0])
        g2 = VGroup(sk, sk_ax, l2)
        # (3) bottom-left: one wild point drags centre and s
        dots3 = VGroup(*[Dot(radius=0.1, color=CYAN).move_to([-6.0 + 0.5 * i, -1.3, 0])
                         for i in range(9)])
        dot_far = Dot(radius=0.16, color=CORAL).move_to([-0.9, -1.3, 0])
        l3 = self.label("one wild point drags centre and s", color=CORAL, size=21)
        l3.move_to([-3.5, -2.1, 0])
        g3 = VGroup(dots3, dot_far, l3)
        # (4) bottom-right: volunteers only
        tk = self.token("volunteers", CORAL, r=0.85, size=18)
        tk.move_to([3.5, -1.0, 0])
        l4 = self.label("volunteers only: wrong population", color=TEXT_MUTED, size=21)
        l4.move_to([3.5, -2.25, 0])
        g4 = VGroup(tk, l4)
        for g in (g1, g2, g3, g4): self.fade_in(g, run_time=0.6)
        self.sway([g1, g2], run_time=1.4, dy=0.04)
        self.pulse([dot_far], run_time=1.1)
        prev = [sign, head, g1, g2, g3, g4]; self.end_beat()

        # B12 robustness bars (true heights from shipped CSVs)
        self.start_beat(beat["B12"])
        sign, head = self.beat_open(prev, "ROBUSTNESS · SIMULATION", "Skew spends your 95%")
        cov = v["coverage"]
        disp = v["coverage"]["display"]
        groups = [("Normal", cov["n10"]["1"], cov["n40"]["1"], disp["normal"], "skew 0"),
                  ("Exponential", cov["n10"]["2"], cov["n40"]["2"], disp["exp"], "skew 2"),
                  ("Lognormal", cov["n10"]["3"], cov["n40"]["3"], disp["lognormal"], "skew 6.2")]
        base = -1.35; max_h = 2.7
        bars = []; labs = []
        for gi, (name, v10, v40, dlab, sk) in enumerate(groups):
            cx = -4.3 + 4.3 * gi
            b10 = grow_bar(cx - 0.75, base, 1.15, max_h * v10 / 100, CORAL, run_time=0.7)
            b40 = grow_bar(cx + 0.75, base, 1.15, max_h * v40 / 100, PASTEL_BLUE, run_time=0.7)
            bars += [b10, b40]
            labs.append(place(self.label(f"{dlab[0]:.1f}", color=CORAL, size=22),
                              cx - 0.75, base + max_h * v10 / 100 + 0.5))
            labs.append(place(self.label(f"{dlab[1]:.1f}", color=PASTEL_BLUE, size=22),
                              cx + 0.75, base + max_h * v40 / 100 + 0.5))
            labs.append(place(self.label(name, color=TEXT_LIGHT, size=23), cx, base - 0.30))
            labs.append(place(self.label(sk, color=TEXT_MUTED, size=20), cx, base - 0.62))
        ax = axis_line(base=base)
        y95 = base + max_h * 0.95
        dl = VGroup(*[Line([-6.3 + 0.55 * i, y95, 0],
                           [-6.3 + 0.55 * (i + 0.6), y95, 0],
                           color=PASTEL_GREEN, stroke_width=3) for i in range(22)])
        self.fade_in(dl, run_time=0.6)
        lg10 = place(self.chip("n = 10", CORAL, w=2.2, h=0.7, size=20), -5.4, 2.35)
        lg40 = place(self.chip("n = 40", PASTEL_BLUE, w=2.2, h=0.7, size=20), -3.0, 2.35)
        mc = place(self.label("B = 20,000 · seed 7707", color=TEXT_MUTED, size=21), 0.6, 2.8)
        l95 = place(self.chip("95% promised", PASTEL_GREEN, w=2.9, h=0.7, size=20), 4.6, 2.35)
        heur = place(self.chip("n ≥ 30: heuristic · MC SE ≈ 0.15 pp", GOLD, w=6.4, h=0.8, size=20), -3.3, -2.55)
        trim = place(self.chip("never silently trim", CORAL, w=4.2, h=0.8, size=21), 3.9, -2.55)
        self.pulse([heur, trim], run_time=1.1, factor=1.05)
        prev = [sign, head, ax, dl, l95, lg10, lg40, mc, heur, trim,
                *bars, *labs]; self.end_beat()

        # B13 workflow generic simulated tools (mercury)
        self.start_beat(beat["B13"])
        sign, head = self.beat_open(prev, "SIMULATED · SYNTHETIC", "Mercury, twice checked")
        chat = self.window("generic chat", -3.55, 0.85, w=5.5, h=4.0, color=CYAN)
        self.fade_in(chat)
        chat_lines = self.type_lines(
            ["file + missing code", "95% t interval", "defaults named",
             "assumptions stated"], -6.0, 1.75, size=21, run_time=0.65, dy=0.58)
        console = self.window("generic console", 3.45, 0.85, w=6.3, h=4.0, color=PASTEL_GREEN)
        self.fade_in(console)
        out_lines = self.type_lines(v["mercury"]["output_lines"][:4],
                                    0.7, 2.05, size=13, run_time=0.6, dy=0.44)
        out2 = self.type_lines(v["mercury"]["output_lines"][4:],
                               0.7, 0.29, size=13, run_time=0.6, dy=0.44)
        chip1 = place(self.chip("s: 0.1119 vs STDEV.P 0.1091", CORAL, w=5.6, h=0.8, size=20), -3.3, -2.0)
        chip2 = place(self.chip("skew 0.3961 vs 0.3658", GOLD, w=4.6, h=0.8, size=20), 3.5, -2.0)
        self.pulse([chip1, chip2], run_time=1.1)
        self.sway([chat, console], run_time=1.3, dy=0.03)
        prev = [sign, head, chat, console, chip1, chip2, *chat_lines, *out_lines, *out2]; self.end_beat()

        # B14 CROSS audit
        self.start_beat(beat["B14"])
        sign, head = self.beat_open(prev, "C.R.O.S.S. AUDIT", "Right multiplier, right reading")
        rail = VGroup(*[self.token(ch, COLS[i], r=0.4, size=19)
                        for i, ch in enumerate("CROSS")])
        for i, tk in enumerate(rail): tk.move_to([-5.6 + 0.95 * i, 2.25, 0])
        for tk in rail: tk.set_opacity(0); self.add(tk)
        self.play_t(*[tk.animate.set_opacity(1) for tk in rail], run_time=0.5, rate_func=smooth)
        c1 = place(self.chip("0.366 ± 1.96 × 0.0250", CORAL, w=4.6, h=0.95, size=22), -3.6, 0.95)
        x1 = cross_out(c1)
        r1 = place(self.chip("0.366 ± 2.093 × 0.0250", PASTEL_GREEN, w=5.0, h=0.95, size=22), 2.9, 0.95)
        c2 = place(self.chip("(0.317, 0.415)", CORAL, w=3.6, h=0.95, size=22), -3.6, -0.35)
        x2 = cross_out(c2)
        r2 = place(self.chip("(0.314, 0.418)  +6.8% wider", PASTEL_GREEN, w=5.4, h=0.95, size=22), 2.9, -0.35)
        c3 = place(self.chip("95% of fillets · fish safe", CORAL, w=5.4, h=0.95, size=22), -2.6, -1.65)
        x3 = cross_out(c3)
        r3 = place(self.chip("mean only · synthetic", PASTEL_GREEN, w=4.6, h=0.95, size=22), 3.6, -1.65)
        seal = self.seal([5.5, 2.15, 0]); self.fade_in(seal)
        e = eq(r"\mathrm{margin}=2.093\times0.0250=0.0524\ \mathrm{ppm}", y=-2.55, size=38)
        self.pulse([r1, r2, r3], run_time=1.2)
        self.sway([seal], run_time=1.2, dy=0.05)
        prev = [sign, head, c1, c2, c3, x1, x2, x3, r1, r2, r3, seal, e, *rail]; self.end_beat()

        # B15 harder unanswered EXTENSION
        self.start_beat(beat["B15"])
        sign, head = self.beat_open(prev, "HARDER · UNANSWERED", "Ninety-five to ninety-nine")
        t1 = place(self.token("95% → 99%", GOLD, r=0.85, size=22), -3.2, 1.35)
        t2 = place(self.token("n fixed", CYAN, r=0.78, size=22), 0.2, 1.35)
        t3 = place(self.token("s fixed", PASTEL_BLUE, r=0.78, size=22), 3.6, 1.35)
        self.play_t(t1.animate.scale(1.15), run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(t1.animate.scale(1 / 1.15), run_time=0.7, rate_func=ease_in_out_sine)
        chips = []
        for i, (txt, col) in enumerate([("grow", PASTEL_GREEN), ("shrink", CORAL)]):
            chips.append(place(self.chip(txt, col, w=3.7, h=0.9, size=24),
                               -2.1 + 4.2 * i, -0.85))
        lab = place(self.label("commit before formulas", color=TEXT_MUTED, size=24), 0, -2.15)
        self.pulse(chips, run_time=1.3, factor=1.07)
        self.sway([t1, t2, t3], run_time=1.4, dy=0.06)
        prev = [sign, head, t1, t2, t3, lab, *chips]; self.end_beat()

        # B16 takeaway
        self.start_beat(beat["B16"])
        sign, head = self.beat_open(prev, "TAKEAWAY", "Ask what you pay for")
        e = eq(r"\bar x \pm t^{*}\,\dfrac{s}{\sqrt{n}}", y=1.9, size=52, color=TEXT_LIGHT)
        p1 = place(self.chip("mean wobbles → width", CYAN, w=4.6, h=0.9, size=22), -3.2, 0.35)
        p2 = place(self.chip("σ estimated → t*", GOLD, w=4.4, h=0.9, size=22), 3.2, 0.35)
        rule = Line([-3.4, -0.85, 0], [-3.4, -0.85, 0], color=GOLD, stroke_width=5)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -0.85, 0], [3.4, -0.85, 0],
                    color=GOLD, stroke_width=5)), run_time=1.1, rate_func=ease_out_cubic)
        chip = place(self.chip("95% holds only while conditions hold", PASTEL_GREEN, w=6.8, h=0.9, size=21), 0, -1.75)
        self.pulse([p1, p2], run_time=1.2)
        self.sway([e], run_time=1.3, dy=0.04)
        prev = [sign, head, e, p1, p2, rule, chip]; self.end_beat()

        # B17 credits (incl. IMS CC BY-SA attribution)
        self.start_beat(beat["B17"])
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        line1 = self.label("FlippedStat", color=TEXT_LIGHT, size=38); line1.move_to([0, -0.25, 0])
        line2 = self.label("Department of Statistics and Data Science", color=TEXT_MUTED, size=25)
        line2.move_to([0, -1.0, 0])
        line3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=25)
        line3.move_to([0, -1.55, 0])
        line4 = self.label("Mercury setting adapted from IMS Ch.19 · CC BY-SA 3.0",
                           color=GOLD, size=20)
        line4.move_to([0, -2.35, 0])
        line5 = self.label("Adaptation shared under CC BY-SA 3.0", color=TEXT_MUTED, size=20)
        line5.move_to([0, -2.85, 0])
        for m in (logo, line1, line2, line3, line4, line5): m.set_opacity(0); self.add(m)
        self.play_t(*[m.animate.set_opacity(0) for m in prev],
                    logo.animate.set_opacity(1), line1.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.remove(*prev)
        self.play_t(line2.animate.set_opacity(1), line3.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.play_t(line4.animate.set_opacity(1), line5.animate.set_opacity(1), run_time=0.9, rate_func=smooth)
        self.wait_t(1.2)
        self.fade_out(logo, line1, line2, line3, line4, line5, run_time=0.9); self.end_beat()
