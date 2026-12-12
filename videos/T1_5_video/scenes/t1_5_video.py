import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)

# Rebuild-full v5: simulated generic chat windows + kinetic token stream.
# One insight: same-looking numeral, generated text vs computed output.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
SURFACE2 = "#45475a"

class T1_5_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01": 1.2, "B02": 1.32, "B03": 1.26, "B04": 1.26, "B05": 1.36,
                   "B06": 1.28, "B07": 1.13, "B08": 1.42, "B09": 0.95, "B10": 1.31,
                   "B11": 1.15}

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

    def pulse(self, mob, run_time=1.0, factor=1.1):
        self.play_t(mob.animate.scale(factor), run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(mob.animate.scale(1 / factor), run_time=run_time / 2, rate_func=ease_in_out_sine)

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

    def chat_window(self, cx=-1.55, width=9.7, height=5.7, cy=-0.05, title="generic chat · simulated"):
        win = RoundedRectangle(corner_radius=0.3, width=width, height=height,
                               fill_color=SURFACE, fill_opacity=0.55,
                               stroke_color=CYAN, stroke_width=3)
        win.move_to([cx, cy, 0])
        bar_y = cy + height / 2 - 0.5
        bar = Line([cx - width / 2 + 0.25, bar_y, 0], [cx + width / 2 - 0.25, bar_y, 0],
                   color=CYAN, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.09, color=c).move_to(
            [cx - width / 2 + 0.45 + 0.38 * i, bar_y + 0.25, 0])
            for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        ttl = self.mono(title, color=TEXT_MUTED, size=20)
        ttl.move_to([cx - width / 2 + 1.55 + ttl.width / 2, bar_y + 0.25, 0])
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

    def chip(self, text, color, size=26):
        t = self.mono(text, color=TEXT_LIGHT, size=size)
        box = RoundedRectangle(corner_radius=0.18, width=t.width + 0.5, height=0.68,
                               fill_color=SURFACE, fill_opacity=0.95,
                               stroke_color=color, stroke_width=2.5)
        t.move_to(box.get_center())
        return VGroup(box, t)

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
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=0.92,
                               fill_opacity=0, stroke_color=color, stroke_width=4)
        g = VGroup(box, t); g.move_to(pos); g.rotate(angle)
        g.scale(2.2); g.set_opacity(0); self.add(g)
        self.play_t(g.animate.scale(1 / 2.2).set_opacity(1),
                    run_time=0.55, rate_func=ease_in_quad)
        return g

    def cross_over(self, mob, color=CORAL, run_time=0.9):
        c = VGroup(Line(mob.get_corner(UL), mob.get_corner(DR), color=color, stroke_width=6),
                   Line(mob.get_corner(UR), mob.get_corner(DL), color=color, stroke_width=6))
        self.play_t(Create(c[0]), run_time=run_time / 2, rate_func=smooth)
        self.play_t(Create(c[1]), run_time=run_time / 2, rate_func=smooth)
        return c

    def score_tiles(self, scores, blank_ids, x0=-5.9, y0=1.35, dx=1.0, dy=1.25, per=10):
        tiles = []
        it = iter(scores)
        for i in range(len(scores) + len(blank_ids)):
            x = x0 + dx * (i % per); y = y0 - dy * (i // per)
            blank = (i + 1) in blank_ids
            box = RoundedRectangle(corner_radius=0.14, width=0.88, height=1.0,
                                   fill_color=SLATE if blank else SURFACE2,
                                   fill_opacity=0.4 if blank else 0.95,
                                   stroke_color=CORAL if blank else CYAN,
                                   stroke_width=3 if blank else 2)
            box.move_to([x, y, 0])
            txt = self.label("blank" if blank else str(int(next(it))),
                             color=CORAL if blank else TEXT_LIGHT,
                             size=14 if blank else 30)
            txt.move_to([x, y, 0])
            tiles.append(VGroup(box, txt))
        return tiles

    def construct(self):
        v = self.values
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Same Digits, Two Births", color=TEXT_LIGHT, size=54); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 1.5", color=TEXT_MUTED, size=30); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo):
            m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 hook: twin chats, identical sentence ----------
        self.start_beat(beat["B01"])
        head = self.header("Identical sentence. Two births.")
        win_l = self.chat_window(cx=-3.45, width=5.9, height=4.9, cy=0.15, title="chat A · simulated")
        win_r = self.chat_window(cx=3.45, width=5.9, height=4.9, cy=0.15, title="chat B · simulated")
        self.rise_in(win_l, [-3.45, 0.15, 0], run_time=1.1, drop=2.0)
        self.rise_in(win_r, [3.45, 0.15, 0], run_time=1.1, drop=2.0)
        left = self.bubble([f"mean score: {v['mean2']:.2f}"], 1.45, CORAL, align_x=-5.95, size=27)
        self.type_lines(left, run_time=1.15)
        bare = self.pill("no code · no count", CORAL, size=22)
        self.rise_in(bare, [-3.45, 0.15, 0], run_time=0.85, drop=0.7)
        right = self.bubble([f"mean score: {v['mean2']:.2f}"], 1.45, PASTEL_GREEN, align_x=0.95, size=27)
        self.type_lines(right, run_time=1.15)
        code = self.bubble([f"scores counted: {v['n']}", f"blanks: {v['blanks']}", f"mean: {v['mean4']:.4f}"],
                           0.15, CYAN, align_x=0.95, size=24)
        self.type_lines(code, run_time=0.95)
        tag = self.pill("illustrative chats · synthetic file", GOLD, size=21)
        self.rise_in(tag, [0, -2.8, 0], run_time=0.85, drop=0.7)
        self.pulse(left, run_time=1.1)
        self.pulse(right, run_time=1.1)
        which = self.pill("which copy earns its place?", GOLD, size=23)
        self.rise_in(which, [-3.45, -1.35, 0], run_time=0.85, drop=0.7)
        self.hop([which, bare], run_time=0.55, height=0.13)
        self.hook = VGroup(head, win_l, win_r, left, bare, right, code, tag, which)
        self.end_beat()

        # ---------- B02 predict ----------
        self.start_beat(beat["B02"])
        self.fade_out(self.hook, run_time=0.9)
        head = self.header("Pause. What convinces you?", color=GOLD)
        choices = []
        specs = [("Polished sentence", CORAL), ("Visible procedure", PASTEL_GREEN),
                 ("Second chatbot", PASTEL_PURPLE)]
        for i, (name, col) in enumerate(specs):
            x = -4.2 + 4.2 * i
            card = RoundedRectangle(corner_radius=0.3, width=3.5, height=2.9,
                                    fill_color=SURFACE, fill_opacity=0.8,
                                    stroke_color=col, stroke_width=3)
            card.move_to([x, 0.35, 0])
            lab = self.label(name, color=TEXT_LIGHT, size=25); lab.move_to([x, -0.42, 0])
            if i == 0:
                icon = VGroup(*[Line([x - 0.85, 1.25 - 0.42 * k, 0],
                                     [x + 0.85 - 0.25 * k, 1.25 - 0.42 * k, 0],
                                     color=col, stroke_width=6) for k in range(3)])
            elif i == 1:
                icon = self.mono("</>", color=col, size=52); icon.move_to([x, 0.85, 0])
            else:
                icon = VGroup(*[RoundedRectangle(corner_radius=0.15, width=1.25, height=0.95,
                                fill_color=SURFACE2, fill_opacity=1, stroke_color=col,
                                stroke_width=3).move_to([x - 0.55 + 1.1 * k, 0.7 + 0.3 * k, 0])
                                for k in range(2)])
            grp = VGroup(card, icon, lab); choices.append(grp)
            self.rise_in(grp, grp.get_center(), run_time=1.0, drop=2.4)
        qtok = VGroup(Circle(radius=0.38, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                      self.label("?", color=INK_DARK, size=38))
        qtok[1].move_to(qtok[0].get_center()); qtok.move_to([-4.2, -2.15, 0]); self.add(qtok)
        for x in (0, 4.2, -4.2):
            path = ArcBetweenPoints(qtok.get_center(), np.array([x, -2.15, 0.0]), angle=-0.45)
            self.play_t(MoveAlongPath(qtok, path), run_time=1.9, rate_func=ease_in_out_sine)
        self.predict = VGroup(head, *choices, qtok)
        self.end_beat()

        # ---------- B03 kinetic token generation ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict, run_time=0.9)
        head = self.header("Watch a reply assemble itself")
        ctx_lab = self.pill("context so far", CYAN, size=21)
        self.rise_in(ctx_lab, [-5.15, 2.55, 0], run_time=0.75, drop=0.6)
        ctx_words = ["the", "mean", "score", "is"]
        ctx = []
        x = -3.55
        for w in ctx_words:
            c = self.chip(w, CYAN, size=27)
            c.move_to([x + c.width / 2, 2.55, 0]); x += c.width + 0.28
            ctx.append(c)
        for c in ctx:
            c.shift(DOWN * 1.5); c.set_opacity(0); self.add(c)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1).shift(UP * 1.5) for c in ctx],
                                lag_ratio=0.18), run_time=1.7, rate_func=ease_out_cubic)
        cand_lab = self.pill("next piece? illustrative odds", GOLD, size=21)
        self.rise_in(cand_lab, [-3.3, 1.55, 0], run_time=0.75, drop=0.6)
        cands = v["candidates"]; probs = v["temp_low"]
        bars = []; cand_chips = []
        for i, (val, p) in enumerate(zip(cands, probs)):
            y = 0.85 - 0.78 * i
            ch = self.chip(f"{val:g}", PASTEL_PURPLE if i else PASTEL_GREEN, size=25)
            ch.move_to([-5.35 + ch.width / 2, y, 0]); cand_chips.append(ch)
            bar = Rectangle(width=0.1, height=0.4, fill_color=PASTEL_PURPLE if i else PASTEL_GREEN,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([-3.55, y, 0]); bars.append((bar, p, y))
            pt = self.mono(f"{p:.2f}", color=TEXT_MUTED, size=22)
            pt.move_to([-0.55, y, 0]); cand_chips.append(pt)
            ch.set_opacity(0); pt.set_opacity(0); self.add(ch, pt, bar)
        self.play_t(*[c.animate.set_opacity(1) for c in cand_chips],
                    run_time=0.8, rate_func=smooth)
        self.play_t(*[bar.animate.stretch_to_fit_width(2.9 * p).move_to(
                        [-3.6 + 2.9 * p / 2, y, 0]) for bar, p, y in bars],
                    run_time=1.5, rate_func=ease_out_cubic)
        self.hop([cand_chips[0]], run_time=0.55, height=0.14)
        picked = self.chip(f"{v['mean2']:.2f}", PASTEL_GREEN, size=27)
        picked.move_to(cand_chips[0].get_center()); self.add(picked)
        target = np.array([x + picked.width / 2, 2.55, 0.0])
        path = ArcBetweenPoints(picked.get_center(), target, angle=-0.5)
        self.play_t(MoveAlongPath(picked, path), run_time=1.9, rate_func=ease_in_out_sine)
        back = self.pill("picked piece joins the context", PASTEL_GREEN, size=21)
        self.rise_in(back, [2.9, 1.55, 0], run_time=0.8, drop=0.6)
        # second, smaller selection cycle
        nxt = [self.chip(w, PASTEL_PURPLE, size=24) for w in ("marks", ".", "roughly")]
        for i, c in enumerate(nxt):
            c.move_to([1.55 + 1.85 * i, 0.55, 0])
            c.set_opacity(0); self.add(c)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1).shift(UP * 0.35) for c in nxt],
                                lag_ratio=0.2), run_time=1.3, rate_func=ease_out_cubic)
        self.hop([nxt[1]], run_time=0.55, height=0.15)
        dot_target = np.array([target[0] + picked.width / 2 + 0.55, 2.55, 0.0])
        path2 = ArcBetweenPoints(nxt[1].get_center(), dot_target, angle=-0.45)
        self.play_t(MoveAlongPath(nxt[1], path2), run_time=1.6, rate_func=ease_in_out_sine)
        self.fade_out(nxt[0], nxt[2], run_time=0.5)
        # the file that never opens
        folder = VGroup(
            RoundedRectangle(corner_radius=0.15, width=2.3, height=1.55,
                             fill_color=SURFACE2, fill_opacity=1,
                             stroke_color=CORAL, stroke_width=3),
            Line([-1.15, 0.45, 0], [1.15, 0.45, 0], color=CORAL, stroke_width=3))
        folder.move_to([4.55, -1.35, 0])
        flab = self.mono("quiz file", color=TEXT_LIGHT, size=23)
        flab.move_to([4.55, -1.55, 0])
        self.rise_in(VGroup(folder, flab), [4.55, -1.35, 0], run_time=0.9, drop=1.2)
        shut = self.pill("file stays shut · no total formed", CORAL, size=21)
        self.rise_in(shut, [-2.6, -2.5, 0], run_time=0.85, drop=0.6)
        self.hop([folder], run_time=0.5, height=0.1)
        self.pulse(picked, run_time=1.0)
        self.token_stage = VGroup(head, ctx_lab, *ctx, cand_lab, *cand_chips,
                                  *[b for b, _, _ in bars], picked, back, *nxt,
                                  folder, flab, shut)
        self.end_beat()

        # ---------- B04 unverifiable, not necessarily wrong ----------
        self.start_beat(beat["B04"])
        self.fade_out(self.token_stage, run_time=0.9)
        head = self.header("Plausible continuation ≠ computed")
        # left: typed digits
        lab_l = self.pill("typed, token by token", CORAL, size=22)
        self.rise_in(lab_l, [-3.6, 2.35, 0], run_time=0.8, drop=0.6)
        digits = []
        for i, d in enumerate(f"{v['mean2']:.2f}"):
            c = self.chip(d, CORAL, size=34)
            c.move_to([-5.35 + 0.92 * i, 1.25, 0]); digits.append(c)
            c.shift(UP * 1.6); c.set_opacity(0); self.add(c)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1).shift(DOWN * 1.6) for c in digits],
                                lag_ratio=0.22), run_time=2.0, rate_func=ease_out_bounce)
        stamp = self.stamp("UNVERIFIABLE", GOLD, [-3.6, 0.05, 0], size=34)
        might = self.pill("might still be right", GOLD, size=22)
        self.rise_in(might, [-3.6, -1.05, 0], run_time=0.85, drop=0.6)
        norun = self.pill("nothing to rerun", CORAL, size=22)
        self.rise_in(norun, [-3.6, -2.05, 0], run_time=0.85, drop=0.6)
        eq = self.math("=", color=TEXT_MUTED, scale=1.5)
        self.rise_in(eq, [0, 1.25, 0], run_time=0.8, drop=0.8)
        # right: computed digits
        lab_r = self.pill("computed from the data", PASTEL_GREEN, size=22)
        self.rise_in(lab_r, [3.6, 2.35, 0], run_time=0.8, drop=0.6)
        mini = []
        for i in range(6):
            t = RoundedRectangle(corner_radius=0.1, width=0.62, height=0.72,
                                 fill_color=SURFACE2, fill_opacity=0.95,
                                 stroke_color=CYAN, stroke_width=2)
            t.move_to([1.75 + 0.78 * i, 1.25, 0]); mini.append(t)
            t.shift(DOWN * 1.4); t.set_opacity(0); self.add(t)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 1.4) for t in mini],
                                lag_ratio=0.12), run_time=1.6, rate_func=ease_out_cubic)
        self.play_t(*[t.animate.move_to([3.6, 1.25, 0]).scale(0.55) for t in mini],
                    run_time=1.5, rate_func=ease_in_out_sine)
        self.fade_out(*mini, run_time=0.5)
        comp = self.math(f"{v['mean2']:.2f}", color=PASTEL_GREEN, scale=1.45)
        self.rise_in(comp, [3.6, 0.05, 0], run_time=0.9, drop=0.8)
        steps = self.pill("steps you can inspect", PASTEL_GREEN, size=22)
        self.rise_in(steps, [3.6, -1.05, 0], run_time=0.85, drop=0.6)
        rerun = self.pill("rerun it yourself", PASTEL_GREEN, size=22)
        self.rise_in(rerun, [3.6, -2.05, 0], run_time=0.85, drop=0.6)
        self.pulse(eq, run_time=1.0, factor=1.25)
        self.hop([stamp, comp], run_time=0.55, height=0.12)
        self.paths_stage = VGroup(head, lab_l, *digits, stamp, might, norun, eq,
                                  lab_r, *mini, comp, steps, rerun)
        self.end_beat()

        # ---------- B05 code execution over the synthetic file ----------
        self.start_beat(beat["B05"])
        self.fade_out(self.paths_stage, run_time=0.9)
        head = self.header("The other route: run the code")
        panel = RoundedRectangle(corner_radius=0.3, width=6.1, height=4.9,
                                 fill_color=SURFACE, fill_opacity=0.6,
                                 stroke_color=PASTEL_GREEN, stroke_width=3)
        panel.move_to([-3.55, 0.15, 0])
        self.rise_in(panel, [-3.55, 0.15, 0], run_time=1.0, drop=1.8)
        code = self.bubble(["> sum(!is.na(scores))", f"[1] {v['n']}",
                            "> sum(is.na(scores))", f"[1] {v['blanks']}",
                            "> mean(scores, na.rm=TRUE)", f"[1] {v['mean']:.5f}"],
                           1.95, PASTEL_GREEN, align_x=-6.15, size=23)
        self.type_lines(code, run_time=0.85)
        tiles = self.score_tiles(v["scores"], v["blank_ids"], x0=0.75, y0=1.7,
                                 dx=0.62, dy=1.15, per=10)
        for t in tiles:
            t.scale(0.68)
        for row in (tiles[:10], tiles[10:]):
            for t in row:
                t.shift(DOWN * 2.2); t.set_opacity(0); self.add(t)
            self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.2) for t in row],
                                    lag_ratio=0.09), run_time=1.9, rate_func=ease_out_cubic)
        blanks = [tiles[i] for i in range(20) if (i + 1) in v["blank_ids"]]
        self.hop(blanks, run_time=0.55, height=0.16)
        eq = self.math(rf"{v['rows']}\ \text{{rows}}-{v['blanks']}\ \text{{blank}}=n={v['n']}",
                       color=PASTEL_GREEN, scale=0.95)
        self.slide_in(eq, [3.55, -1.15, 0], run_time=1.0)
        warn = self.pill(f"{v['rows']} rows ≠ {v['rows']} scores", GOLD, size=23)
        self.rise_in(warn, [3.55, -2.1, 0], run_time=0.85, drop=0.6)
        synth = self.pill("synthetic quiz file", CYAN, size=21)
        self.rise_in(synth, [-3.55, -2.6, 0], run_time=0.8, drop=0.5)
        self.pulse(eq, run_time=1.0, factor=1.08)
        self.code_stage = VGroup(head, panel, code, *tiles, eq, warn, synth)
        self.end_beat()

        # ---------- B06 temperature + invented reruns ----------
        self.start_beat(beat["B06"])
        self.fade_out(self.code_stage, run_time=0.9)
        head = self.header("Sampling loosens the digits")
        cands = v["candidates"]; low = v["temp_low"]; high = v["temp_high"]
        base_y = -0.55; max_h = 2.9
        rects = []; labs = []
        for i, val in enumerate(cands):
            x = -4.95 + 2.35 * i
            h = max_h * low[i] / 0.7
            r = Rectangle(width=1.35, height=0.08,
                          fill_color=PASTEL_GREEN if i == 0 else PASTEL_PURPLE,
                          fill_opacity=0.9, stroke_width=0)
            r.move_to([x, base_y + 0.04, 0]); rects.append(r); self.add(r)
            lab = self.mono(f"{val:g}", color=TEXT_LIGHT, size=26)
            lab.move_to([x, base_y - 0.42, 0]); labs.append(lab)
            lab.set_opacity(0); self.add(lab)
        axis = Line([-6.1, base_y, 0], [3.4, base_y, 0], color=TEXT_LIGHT, stroke_width=3)
        self.play_t(Create(axis), run_time=0.8, rate_func=smooth)
        self.play_t(*[lab.animate.set_opacity(1) for lab in labs], run_time=0.6, rate_func=smooth)
        self.play_t(*[r.animate.stretch_to_fit_height(max_h * p / 0.7).move_to(
                        [r.get_center()[0], base_y + max_h * p / 1.4, 0])
                      for r, p in zip(rects, low)],
                    run_time=1.6, rate_func=ease_out_cubic)
        temp_lab = self.pill("low temperature · illustrative", CYAN, size=21)
        self.rise_in(temp_lab, [-1.35, 2.6, 0], run_time=0.8, drop=0.6)
        self.hop(rects[:1], run_time=0.5, height=0.12)
        # thermometer rises, bars flatten
        thermo = VGroup(RoundedRectangle(corner_radius=0.16, width=0.42, height=2.6,
                                         fill_color=SURFACE, fill_opacity=1,
                                         stroke_color=CORAL, stroke_width=3),
                        Circle(radius=0.34, fill_color=CORAL, fill_opacity=1, stroke_width=0))
        thermo[0].move_to([5.35, 0.95, 0]); thermo[1].move_to([5.35, -0.55, 0])
        fill = Rectangle(width=0.24, height=0.3, fill_color=CORAL, fill_opacity=1, stroke_width=0)
        fill.move_to([5.35, -0.2, 0])
        self.rise_in(VGroup(thermo, fill), [5.35, 0.35, 0], run_time=0.9, drop=1.4)
        self.play_t(fill.animate.stretch_to_fit_height(2.1).move_to([5.35, 0.85, 0]),
                    *[r.animate.stretch_to_fit_height(max_h * p / 0.7).move_to(
                        [r.get_center()[0], base_y + max_h * p / 1.4, 0])
                      for r, p in zip(rects, high)],
                    run_time=2.2, rate_func=ease_in_out_sine)
        hot = self.pill("hotter: odds spread out", CORAL, size=21)
        self.rise_in(hot, [-1.35, -1.75, 0], run_time=0.8, drop=0.6)
        self.fade_out(*rects, *labs, axis, temp_lab, hot, thermo, fill, run_time=0.9)
        # reruns on a number line
        def X(s):
            return -5.9 + (s - 53) * 11.8 / 9.5
        line = Line([X(53), -0.35, 0], [X(62.5), -0.35, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(line), run_time=0.9, rate_func=smooth)
        ticks = VGroup()
        for s in (54, 56, 58, 60, 62):
            t = self.mono(str(s), color=TEXT_MUTED, size=21)
            t.move_to([X(s), -0.85, 0]); ticks.add(t)
        ticks.set_opacity(0); self.add(ticks)
        self.play_t(ticks.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        rerun_lab = self.pill("three invented reruns", GOLD, size=22)
        self.rise_in(rerun_lab, [0, 2.5, 0], run_time=0.8, drop=0.6)
        tokens = []
        for val, tok_y in zip(v["reruns"], (0.55, 1.4, 0.55)):
            tok = VGroup(Circle(radius=0.52, fill_color=SURFACE, fill_opacity=1,
                                stroke_color=GOLD, stroke_width=3),
                         self.mono(f"{val:g}", color=TEXT_LIGHT, size=21))
            tok[1].move_to(tok[0].get_center())
            tok.move_to([X(val), tok_y, 0]); tokens.append(tok)
            tok.shift(UP * 2.6); tok.set_opacity(0); self.add(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(DOWN * 2.6) for t in tokens],
                                lag_ratio=0.25), run_time=2.4, rate_func=ease_out_bounce)
        qs = []
        for tok in tokens:
            q = self.label("?", color=GOLD, size=36)
            q.move_to(tok.get_center() + UP * 0.95); qs.append(q)
            q.set_opacity(0); self.add(q)
        self.play_t(*[q.animate.set_opacity(1) for q in qs], run_time=0.7, rate_func=smooth)
        self.hop(tokens, run_time=0.5, height=0.12)
        atmost = self.pill(f"at most one matches n = {v['n']}", GOLD, size=22)
        self.rise_in(atmost, [0, -2.05, 0], run_time=0.85, drop=0.6)
        self.rerun_stage = VGroup(head, line, ticks, rerun_lab, *tokens, *qs, atmost)
        self.end_beat()

        # ---------- B07 verification by recomputation ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.rerun_stage, run_time=0.9)
        head = self.header("Do not vote. Recompute.")
        ballot = VGroup(RoundedRectangle(corner_radius=0.2, width=2.5, height=1.9,
                                         fill_color=SURFACE, fill_opacity=0.9,
                                         stroke_color=PASTEL_PURPLE, stroke_width=3),
                        Line([-0.75, 0.55, 0], [0.75, 0.55, 0], color=PASTEL_PURPLE, stroke_width=5))
        ballot.move_to([-3.9, 1.15, 0])
        blab = self.label("voting", color=TEXT_LIGHT, size=28); blab.move_to([-3.9, -0.25, 0])
        twins = VGroup(*[RoundedRectangle(corner_radius=0.18, width=1.7, height=1.25,
                                          fill_color=SURFACE, fill_opacity=0.9,
                                          stroke_color=PASTEL_PURPLE, stroke_width=3).move_to(
                                          [2.55 + 1.95 * k, 1.15 + 0.25 * k, 0]) for k in range(2)])
        tlab = self.label("agreement", color=TEXT_LIGHT, size=28); tlab.move_to([3.55, -0.25, 0])
        for m in (ballot, twins):
            self.rise_in(m, m.get_center(), run_time=0.95, drop=1.8)
        for m in (blab, tlab):
            m.set_opacity(0); self.add(m)
            self.play_t(m.animate.set_opacity(1), run_time=0.5, rate_func=smooth)
        c1 = self.cross_over(ballot, run_time=0.8)
        c2 = self.cross_over(twins, run_time=0.8)
        self.fade_out(ballot, twins, blab, tlab, c1, c2, run_time=0.85)
        # 18 score tiles fuse into the total
        tiles = []
        for i, s in enumerate(v["scores"]):
            x = -5.85 + 1.3 * (i % 9); y = 1.95 - 1.25 * (i // 9)
            box = RoundedRectangle(corner_radius=0.12, width=1.08, height=0.95,
                                   fill_color=SURFACE2, fill_opacity=0.95,
                                   stroke_color=CYAN, stroke_width=2)
            box.move_to([x, y, 0])
            txt = self.label(str(int(s)), color=TEXT_LIGHT, size=28); txt.move_to([x, y, 0])
            tiles.append(VGroup(box, txt))
        for row in (tiles[:9], tiles[9:]):
            for t in row:
                t.shift(DOWN * 2.4); t.set_opacity(0); self.add(t)
            self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.4) for t in row],
                                    lag_ratio=0.09), run_time=1.9, rate_func=ease_out_cubic)
        self.play_t(*[t.animate.move_to([0, 0.55, 0]).scale(0.4).set_opacity(0.25)
                      for t in tiles], run_time=1.9, rate_func=ease_in_out_sine)
        total = self.math(rf"\text{{total}}={int(v['total'])}", color=CYAN, scale=1.25)
        self.rise_in(total, [0, 0.55, 0], run_time=0.95, drop=0.7)
        self.fade_out(*tiles, run_time=0.6)
        div = self.math(rf"\frac{{{int(v['total'])}}}{{{v['n']}}}={v['mean2']:.2f}", color=PASTEL_GREEN, scale=1.5)
        self.rise_in(div, [0, -0.95, 0], run_time=1.05, drop=0.9)
        ring = Ellipse(width=2.5, height=1.15, fill_opacity=0,
                       stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([1.55, -0.95, 0])
        self.play_t(Create(ring), run_time=1.0, rate_func=smooth)
        seal = self.seal_icon(0.45)
        self.rise_in(seal, [3.6, -0.95, 0], run_time=0.85, drop=0.9)
        rep = self.pill("repeatable by anyone", PASTEL_GREEN, size=22)
        self.rise_in(rep, [0, -2.35, 0], run_time=0.85, drop=0.6)
        self.hop([seal], run_time=0.55, height=0.14)
        self.pulse(div, run_time=1.0, factor=1.06)
        self.verify_stage = VGroup(head, total, div, ring, seal, rep)
        self.end_beat()

        # ---------- B08 trap: fingerprint of blanks-as-zero ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.verify_stage, run_time=0.9)
        head = self.header("Fluency hides fingerprints", color=GOLD)
        claim = self.bubble([f"{v['rows']} students, mean {v['wrong_mean']:.2f} (SD {round(v['wrong_sd'],1):.1f}).",
                             "Study hours cause success."],
                            1.85, CORAL, align_x=-6.1, size=25)
        self.type_lines(claim, run_time=1.1)
        tag = self.pill("illustrative reply", GOLD, size=21)
        self.rise_in(tag, [4.7, 1.85, 0], run_time=0.8, drop=0.6)
        # blanks fill with zeroes
        tiles = self.score_tiles(v["scores"], v["blank_ids"], x0=-5.9, y0=0.35,
                                 dx=1.0, dy=1.2, per=10)
        for row in (tiles[:10], tiles[10:]):
            for t in row:
                t.shift(DOWN * 1.9); t.set_opacity(0); self.add(t)
            self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 1.9) for t in row],
                                    lag_ratio=0.08), run_time=1.8, rate_func=ease_out_cubic)
        blanks = [tiles[i] for i in range(20) if (i + 1) in v["blank_ids"]]
        zeros = []
        for b in blanks:
            z = self.label("0", color=CORAL, size=36)
            z.move_to(b.get_center() + UP * 1.7); zeros.append(z)
            z.set_opacity(0); self.add(z)
        self.play_t(*[z.animate.set_opacity(1).move_to(b.get_center())
                      for z, b in zip(zeros, blanks)],
                    run_time=1.4, rate_func=ease_in_cubic)
        self.fade_out(*[b[1] for b in blanks], run_time=0.5)
        div = self.math(rf"\frac{{{int(v['total'])}}}{{{v['rows']}}}={v['wrong_mean']:.2f}", color=CORAL, scale=1.3)
        self.rise_in(div, [-3.3, -2.15, 0], run_time=1.0, drop=0.8)
        h1 = self.stamp("H1", CORAL, [0.35, -2.15, 0])
        sd = self.pill(f"SD: claimed {round(v['wrong_sd'],1):.1f} · actual {v['sd']:.2f}", GOLD, size=21)
        self.rise_in(sd, [4.55, -1.7, 0], run_time=0.85, drop=0.6)
        causal = self.pill(f"r = {v['r']:.2f} · no causal story", CORAL, size=21)
        self.rise_in(causal, [4.55, -2.5, 0], run_time=0.85, drop=0.6)
        h4 = self.stamp("H4", CORAL, [1.55, -2.15, 0])
        self.hop([h1, h4], run_time=0.55, height=0.13)
        self.pulse(div, run_time=1.0, factor=1.07)
        self.hop(zeros, run_time=0.55, height=0.14)
        self.pulse(claim, run_time=1.0, factor=1.05)
        self.hop([sd, causal], run_time=0.55, height=0.12)
        self.trap_stage = VGroup(head, claim, tag, *tiles, *zeros, div, h1, sd, causal, h4)
        self.end_beat()

        # ---------- B09 formalise: four evidence gates ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.trap_stage, run_time=0.9)
        head = self.header("Walk it through four gates")
        gates = []
        names = ["code ran?", "count matches?", "blanks handled?", "rerun same?"]
        for i, name in enumerate(names):
            x = -4.8 + 3.2 * i
            post_l = Rectangle(width=0.18, height=2.5, fill_color=CYAN, fill_opacity=1, stroke_width=0)
            post_l.move_to([x - 0.85, 0.55, 0])
            post_r = post_l.copy(); post_r.move_to([x + 0.85, 0.55, 0])
            beam = Rectangle(width=1.9, height=0.18, fill_color=CYAN, fill_opacity=1, stroke_width=0)
            beam.move_to([x, 1.85, 0])
            door = Rectangle(width=1.5, height=2.3, fill_color=PASTEL_PURPLE,
                             fill_opacity=0.35, stroke_color=PASTEL_PURPLE, stroke_width=2)
            door.move_to([x, 0.55, 0])
            num = self.label(str(i + 1), color=GOLD, size=32); num.move_to([x, 2.3, 0])
            lab = self.label(name, color=TEXT_LIGHT, size=24); lab.move_to([x, -1.15, 0])
            grp = VGroup(post_l, post_r, beam, door, num, lab)
            gates.append((grp, door, x))
            self.rise_in(grp, [x, 0.55, 0], run_time=0.8, drop=1.6)
        track = Line([-6.4, -0.55, 0], [6.4, -0.55, 0], color=TEXT_MUTED, stroke_width=3)
        self.play_t(Create(track), run_time=0.8, rate_func=smooth)
        tok = VGroup(Circle(radius=0.55, fill_color=SURFACE, fill_opacity=1,
                            stroke_color=PASTEL_GREEN, stroke_width=3),
                     self.mono(f"{v['mean2']:.2f}", color=TEXT_LIGHT, size=20))
        tok[1].move_to(tok[0].get_center()); tok.move_to([-6.35, 0.1, 0])
        tok.set_opacity(0); self.add(tok)
        self.play_t(tok.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        for grp, door, x in gates:
            self.play_t(tok.animate.move_to([x - 1.55, 0.1, 0]),
                        run_time=1.05, rate_func=ease_in_out_sine)
            self.play_t(door.animate.rotate(-1.15, about_point=np.array([x - 0.75, 0.55, 0]))
                        .set_opacity(0.04), run_time=0.85, rate_func=ease_out_cubic)
            tick = self.seal_icon(0.3); tick.move_to([x, 1.35, 0])
            tick.set_opacity(0); self.add(tick)
            self.play_t(tok.animate.move_to([x + 0.2, 0.1, 0]),
                        tick.animate.set_opacity(1),
                        run_time=0.95, rate_func=ease_in_out_sine)
            gates[gates.index((grp, door, x))] = (grp, door, x)
            grp.add(tick)
        self.play_t(tok.animate.move_to([6.1, 0.1, 0]), run_time=1.0, rate_func=ease_in_out_sine)
        seal = self.seal_icon(0.42)
        self.rise_in(seal, [6.1, 1.25, 0], run_time=0.8, drop=0.8)
        # a second numeral refused at gate 1
        bad = VGroup(Circle(radius=0.55, fill_color=SURFACE, fill_opacity=1,
                            stroke_color=CORAL, stroke_width=3),
                     self.mono(f"{v['wrong_mean']:.2f}", color=TEXT_LIGHT, size=20))
        bad[1].move_to(bad[0].get_center()); bad.move_to([-6.35, -2.0, 0])
        bad.set_opacity(0); self.add(bad)
        self.play_t(bad.animate.set_opacity(1), run_time=0.6, rate_func=smooth)
        self.play_t(bad.animate.move_to([-5.15, -2.0, 0]), run_time=0.95, rate_func=ease_in_out_sine)
        self.play_t(bad.animate.move_to([-6.15, -2.0, 0]), run_time=0.7, rate_func=ease_out_bounce)
        refuse = self.pill("one no → unverified: recompute", CORAL, size=22)
        self.rise_in(refuse, [0.6, -2.35, 0], run_time=0.85, drop=0.6)
        self.hop([seal], run_time=0.5, height=0.13)
        self.gate_stage = VGroup(head, *[g for g, _, _ in gates], track, tok, seal,
                                 bad, refuse)
        self.end_beat()

        # ---------- B10 harder variant, unanswered ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.gate_stage, run_time=0.9)
        head = self.header("Your turn — unanswered", color=GOLD)
        tiles = []
        for i in range(14):
            x = -5.75 + 1.28 * (i % 7); y = 1.85 - 1.3 * (i // 7)
            recorded = i < 11
            box = RoundedRectangle(corner_radius=0.14, width=1.05, height=1.05,
                                   fill_color=SURFACE2 if recorded else SLATE,
                                   fill_opacity=0.95 if recorded else 0.4,
                                   stroke_color=CYAN if recorded else CORAL, stroke_width=3)
            box.move_to([x, y, 0])
            txt = self.label("min" if recorded else "?",
                             color=TEXT_LIGHT if recorded else CORAL, size=24)
            txt.move_to([x, y, 0]); tiles.append(VGroup(box, txt))
        for row in (tiles[:7], tiles[7:]):
            for t in row:
                t.shift(DOWN * 2.3); t.set_opacity(0); self.add(t)
            self.play_t(LaggedStart(*[t.animate.set_opacity(1).shift(UP * 2.3) for t in row],
                                    lag_ratio=0.1), run_time=1.9, rate_func=ease_out_cubic)
        claim = self.bubble([f"mean queue: {v['queue_claim']:.2f} min", f"across {v['queue_rows']} students"],
                            -0.85, CORAL, align_x=-6.1, size=25)
        self.type_lines(claim, run_time=1.05)
        tag = self.pill("synthetic · illustrative claim", GOLD, size=21)
        self.rise_in(tag, [4.6, 1.85, 0], run_time=0.8, drop=0.6)
        above = self.pill("recorded mean above?", CYAN, size=22)
        self.rise_in(above, [4.6, 0.75, 0], run_time=0.85, drop=0.6)
        below = self.pill("or below the claim?", PASTEL_PURPLE, size=22)
        self.rise_in(below, [4.6, -0.3, 0], run_time=0.85, drop=0.6)
        denom = self.pill("which denominator?", GOLD, size=23)
        self.rise_in(denom, [4.6, -1.5, 0], run_time=0.85, drop=0.6)
        self.hop([above, below, denom], run_time=0.5, height=0.12)
        self.hop(tiles[11:], run_time=0.55, height=0.15)
        self.queue_stage = VGroup(head, *tiles, claim, tag, above, below, denom)
        self.end_beat()

        # ---------- B11 takeaway ----------
        self.start_beat(beat["B11"])
        self.fade_out(self.queue_stage, run_time=0.85)
        seal = self.seal_icon(0.62)
        self.rise_in(seal, [0, 2.15, 0], run_time=1.05, drop=1.6)
        take = self.label("Typed digits, or computed digits?", color=TEXT_LIGHT, size=44)
        self.slide_in(take, [0, 0.9, 0], run_time=1.15)
        sub = self.label("Quote the path you can inspect and rerun.",
                         color=TEXT_MUTED, size=33)
        self.slide_in(sub, [0, 0.0, 0], run_time=1.05)
        rule = Line([-3.1, 0.45, 0], [3.1, 0.45, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.2, rate_func=smooth)
        grp = VGroup(seal, take, sub, rule)
        self.play_t(grp.animate.shift(UP * 0.13), run_time=1.5, rate_func=ease_in_out_sine)
        self.play_t(grp.animate.shift(DOWN * 0.13), run_time=1.5, rate_func=ease_in_out_sine)
        self.hop([seal], run_time=0.55, height=0.14)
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
