import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - a blank is ignorance, zero is a claim; the denominator
# decides what a summary may say. Deck examples only; B12 EXTENSION unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T4_8_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.8, 'B02': 1.7, 'B03': 1.8, 'B04': 1.8, 'B05': 1.65,
                   'B06': 1.8, 'B07': 1.8, 'B08': 1.34, 'B09': 1.75, 'B10': 2.2,
                   'B11': 2.05, 'B12': 2.0, 'B13': 2.35}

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
    def fade_out(self, *mobs, run_time=0.7):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.65):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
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
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0],
                      run_time=0.85)
        return s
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
        A = v["exhibit_a"]; B = v["exhibit_b"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.75, rate_func=ease_out_cubic)
            return ln
        def drop(specs, y_from=3.0, r=0.62):
            toks = []
            for txt, c, x, y in specs:
                tok = self.token(txt, c, r=r, size=16)
                tok.move_to([x, y_from, 0]); tok.target_pos = [x, y, 0]
                self.add(tok); toks.append(tok)
            self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                        for t in toks], lag_ratio=0.2),
                        run_time=2.0, rate_func=ease_out_bounce)
            return toks
        def place(mob, x, y, fade=True):
            mob.move_to([x, y, 0])
            if fade: self.fade_in(mob)
            else: self.add(mob)
            return mob
        def month_chart(base_y=-2.05, scale=0.027, dec_color=CORAL):
            """12 bars grow; Apr/Sep hollow dashed blanks. Returns (group, bars)."""
            parts = []; bars = []; anims = []
            axis = Line([-6.3, base_y, 0], [6.3, base_y, 0],
                        color=TEXT_MUTED, stroke_width=3)
            parts.append(axis)
            for i, (m, val) in enumerate(zip(A["months"], A["visits"])):
                x = -5.5 + i * 1.0
                lab = self.label(m, color=TEXT_MUTED, size=19)
                lab.move_to([x, base_y - 0.32, 0]); parts.append(lab)
                if val is None:
                    box = Rectangle(width=0.72, height=0.85, fill_color=CORAL,
                                    fill_opacity=0.07, stroke_color=CORAL,
                                    stroke_width=3)
                    box.move_to([x, base_y + 0.425, 0])
                    q = self.label("?", color=CORAL, size=30)
                    q.move_to([x, base_y + 0.45, 0])
                    bl = self.label("blank", color=CORAL, size=17)
                    bl.move_to([x, base_y + 1.12, 0])
                    grp = VGroup(box, q, bl); grp.shift(UP * 0.4)
                    self.add(grp); parts.append(grp)
                    anims.append(grp.animate.shift(DOWN * 0.4))
                    bars.append(box)
                else:
                    h = val * scale
                    col = dec_color if val == 96 else PASTEL_BLUE
                    bar = Rectangle(width=0.72, height=0.05, fill_color=col,
                                    fill_opacity=0.92, stroke_width=0)
                    bar.move_to([x, base_y + 0.025, 0]); self.add(bar)
                    target = Rectangle(width=0.72, height=h, fill_color=col,
                                       fill_opacity=0.92, stroke_width=0)
                    target.move_to([x, base_y + h / 2, 0])
                    anims.append(bar.animate.become(target))
                    parts.append(bar); bars.append(bar)
                    if val == 96:
                        vl = self.label("96", color=CORAL, size=26)
                        vl.move_to([x, base_y + h + 0.32, 0])
                        vl.set_opacity(0); self.add(vl); parts.append(vl)
                        anims.append(vl.animate.set_opacity(1))
            for p in parts:
                if p not in self.mobjects: self.add(p)
            self.play_t(LaggedStart(*anims, lag_ratio=0.09),
                        run_time=2.4, rate_func=ease_out_cubic)
            return VGroup(*parts), bars

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("The Blank Is Not a Zero", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.8 · Audit lab: the tail and the blanks", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · ILLUSTRATIVE")
        head = self.header("27.4 · low · stable · cut a post?")
        claim = self.chip("“27.4 / month · below 30”", CORAL, w=5.4, h=0.85, size=28)
        place(claim, -2.6, 2.3)
        chart, bars = month_chart(base_y=-2.0, scale=0.031)
        note = self.label("10 recorded · 2 blank", color=GOLD, size=25)
        self.slide_in(note, [-3.4, 1.25, 0])
        self.pulse([bars[3], bars[8], bars[11]], run_time=1.1)
        self.sway([claim], run_time=1.2)
        self.pulse([bars[3], bars[8]], run_time=1.6)
        self.sway([claim, note], run_time=1.6)
        self.stage, self.head, self.sign = VGroup(claim, chart, note), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Blank → 0: climb, fall, stay?")
        cards = []
        for x, m in ((-3.6, "Apr"), (3.6, "Sep")):
            box = RoundedRectangle(corner_radius=0.2, width=2.6, height=2.2,
                                   fill_color=CORAL, fill_opacity=0.07,
                                   stroke_color=CORAL, stroke_width=4)
            box.move_to([x, 1.15, 0])
            t1 = self.label(m, color=TEXT_LIGHT, size=30); t1.move_to([x, 1.75, 0])
            t2 = self.label("blank = ?", color=CORAL, size=27); t2.move_to([x, 1.05, 0])
            t3 = self.label("→ 0 ?", color=GOLD, size=27); t3.move_to([x, 0.35, 0])
            g = VGroup(box, t1, t2, t3); cards.append(g)
            g.shift(UP * 0.45); self.add(g)
            self.play_t(g.animate.shift(DOWN * 0.45), run_time=0.65,
                        rate_func=ease_out_cubic)
        toks = drop([("mean ?", PASTEL_PURPLE, -3.6, -1.55),
                     ("fraction ?", CYAN, 0, -1.55),
                     ("30 proof ?", GOLD, 3.6, -1.55)], y_from=-0.3)
        pause = self.label("pause · lock a direction", color=GOLD, size=24)
        self.slide_in(pause, [0, -2.6, 0])
        self.sway(cards, run_time=1.8)
        self.pulse(toks, run_time=1.2)
        self.stage, self.head, self.sign = VGroup(pause, *cards, *toks), head, sign
        self.end_beat()

        # B03 count first
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("COUNT FIRST")
        head = self.header("Ignorance is not inactivity")
        chips = []
        for i, (m, val) in enumerate(zip(A["months"], A["visits"])):
            x = -5.0 + (i % 6) * 2.0; y = 1.85 - (i // 6) * 1.15
            if val is None:
                ch = self.chip(f"{m} · ?", CORAL, w=1.8, h=0.8, size=24)
            else:
                ch = self.chip(f"{m} · {val}", PASTEL_BLUE, w=1.8, h=0.8, size=24)
            ch.move_to([x, y + 0.55, 0]); ch.set_opacity(0); self.add(ch)
            chips.append(ch)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1).shift(DOWN * 0.55)
                    for c in chips], lag_ratio=0.1),
                    run_time=2.2, rate_func=ease_out_bounce)
        toks = drop([("12 rows", CYAN, -4.4, -1.15),
                     ("10 recorded", PASTEL_GREEN, -1.5, -1.15),
                     ("329 visits", GOLD, 1.5, -1.15),
                     ("2 unknown", CORAL, 4.4, -1.15)], y_from=-0.1)
        note = self.label("blank = ?  ≠  0 · no closure evidence", color=CORAL, size=24)
        self.slide_in(note, [0, -2.45, 0])
        self.sway(chips, run_time=1.9, dy=0.05)
        self.pulse(toks, run_time=0.9)
        self.stage, self.head, self.sign = VGroup(note, *chips, *toks), head, sign
        self.end_beat()

        # B04 formalise denominator stretch
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("RECOMPUTE")
        head = self.header("Same total, wider denominator")
        eq1 = self.label("329 ÷ 10 recorded = 32.9", color=PASTEL_GREEN, size=40)
        self.slide_in(eq1, [0, 2.15, 0])
        med1 = self.label("median 26.0", color=CYAN, size=27)
        self.slide_in(med1, [0, 1.35, 0])
        bar = Rectangle(width=6.58, height=0.55, fill_color=PASTEL_GREEN,
                        fill_opacity=0.9, stroke_width=0)
        bar.move_to([-3.29 + 0.0, 0.35, 0]); bar.shift(RIGHT * 3.29 - RIGHT * 3.29)
        bar.move_to([0, 0.35, 0]); self.fade_in(bar)
        ghosts = drop([("0 ?", CORAL, -2.2, -0.75), ("0 ?", CORAL, 2.2, -0.75)],
                      y_from=0.9, r=0.5)
        eq2 = self.label("329 ÷ 12 zero-filled = 27.4", color=CORAL, size=40)
        self.slide_in(eq2, [0, -1.7, 0])
        target = Rectangle(width=5.48, height=0.55, fill_color=CORAL,
                           fill_opacity=0.9, stroke_width=0)
        target.move_to([-0.55, 0.35, 0])
        self.play_t(bar.animate.become(target), run_time=1.3, rate_func=ease_out_cubic)
        med2 = self.label("median 23.5 · ×10/12 · −16.7%", color=GOLD, size=26)
        self.slide_in(med2, [0, -2.55, 0])
        self.sway([eq1, eq2, med2], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(eq1, med1, bar, eq2, med2, *ghosts), head, sign
        self.end_beat()

        # B05 December tail
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("THE TAIL")
        head = self.header("December demolishes “stable”")
        chart, bars = month_chart(base_y=-2.0, scale=0.026)
        mean_y = -2.0 + 32.9 * 0.026; med_y = -2.0 + 26.0 * 0.026
        mean_ln = DashedLine([-6.3, mean_y, 0], [6.3, mean_y, 0], color=CORAL, stroke_width=4)
        med_ln = Line([-6.3, med_y, 0], [6.3, med_y, 0], color=CYAN, stroke_width=4)
        self.fade_in(VGroup(mean_ln, med_ln))
        ml = self.label("mean 32.9", color=CORAL, size=23); ml.move_to([-4.7, 1.22, 0])
        dl = self.label("median 26.0", color=CYAN, size=23); dl.move_to([-2.15, 1.22, 0])
        share = self.label("Dec = 29.2% of recorded", color=GOLD, size=25)
        self.slide_in(share, [-2.9, 1.9, 0])
        stable = self.chip("stable", CORAL, w=2.0, h=0.7, size=26)
        place(stable, 1.6, 1.9); ln = cross_out(stable)
        self.fade_in(VGroup(ml, dl))
        self.sway([share, stable], run_time=0.65)
        self.play_t(bars[11].animate.set_opacity(0.22), run_time=1.0, rate_func=smooth)
        sens = self.label("without Dec: 25.9 · n=9 · sensitivity only", color=PASTEL_PEACH, size=24)
        self.slide_in(sens, [0, 2.65, 0])
        self.stage, self.head, self.sign = VGroup(chart, mean_ln, med_ln, ml, dl, share, stable, ln, sens), head, sign
        self.end_beat()

        # B06 threshold trap
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("INVENTED CUTOFF")
        head = self.header("Thirty flips the verdict")
        def nx(val): return -5.5 + (val - 24) / 12 * 11
        axis = Line([-6.0, 0.55, 0], [6.0, 0.55, 0], color=TEXT_MUTED, stroke_width=4)
        self.fade_in(axis)
        toks = drop([("27.4\nzero-filled", CORAL, nx(27.4), 1.55),
                     ("32.9\nrecorded", PASTEL_GREEN, nx(32.9), 1.55)], y_from=2.9, r=0.72)
        gate = Line([nx(30), 2.45, 0], [nx(30), 2.45, 0], color=GOLD, stroke_width=8)
        self.add(gate)
        self.play_t(gate.animate.become(Line([nx(30), 2.45, 0], [nx(30), -0.55, 0],
                    color=GOLD, stroke_width=8)), run_time=1.1, rate_func=ease_out_bounce)
        gl = self.label("30 ?", color=GOLD, size=30); gl.move_to([nx(30), 2.75, 0])
        self.fade_in(gl)
        verdict = self.chip("below → cut?", CORAL, w=3.0, h=0.75, size=25)
        place(verdict, nx(27.4), -0.75); ln = cross_out(verdict)
        src = self.label("source: not in file · not in prompt", color=CORAL, size=24)
        self.slide_in(src, [0, -1.65, 0])
        seals = drop([("cited", CYAN, -4.5, -2.6), ("dated", PASTEL_BLUE, -1.5, -2.6),
                      ("applicable", GOLD, 1.5, -2.6), ("defined", PASTEL_GREEN, 4.5, -2.6)],
                     y_from=-1.9, r=0.5)
        self.stage, self.head, self.sign = VGroup(axis, gate, gl, verdict, ln, src, *toks, *seals), head, sign
        self.end_beat()

        # B07 Exhibit B separate + reconstruction
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("EXHIBIT B · SEPARATE")
        head = self.header("199 waits · never merge exhibits")
        base_y = -1.95; parts = []; anims = []
        axis = Line([-6.3, base_y, 0], [6.3, base_y, 0], color=TEXT_MUTED, stroke_width=3)
        parts.append(axis); self.add(axis)
        for i, cnt in enumerate(B["bins"]):
            x = -5.2 + i * 1.3; h = cnt / 75 * 2.55
            col = PASTEL_PEACH if i >= 4 else CYAN
            bar = Rectangle(width=1.05, height=0.05, fill_color=col,
                            fill_opacity=0.92, stroke_width=0)
            bar.move_to([x, base_y + 0.025, 0]); self.add(bar)
            target = Rectangle(width=1.05, height=max(h, 0.07), fill_color=col,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x, base_y + max(h, 0.07) / 2, 0])
            anims.append(bar.animate.become(target)); parts.append(bar)
            lab = self.label(str(i * 5), color=TEXT_MUTED, size=19)
            lab.move_to([-5.85 + i * 1.3, base_y - 0.32, 0]); self.add(lab); parts.append(lab)
            if cnt >= 12:
                vl = self.label(str(cnt), color=TEXT_LIGHT, size=21)
                vl.move_to([x, base_y + h + 0.28, 0]); vl.set_opacity(0)
                self.add(vl); parts.append(vl)
                anims.append(vl.animate.set_opacity(1))
        lab = self.label("45", color=TEXT_MUTED, size=19)
        lab.move_to([5.85, base_y - 0.32, 0]); self.add(lab); parts.append(lab)
        self.play_t(LaggedStart(*anims, lag_ratio=0.09), run_time=2.4,
                    rate_func=ease_out_cubic)
        def wx(minutes): return -5.85 + minutes / 45 * 11.7
        med_ln = DashedLine([wx(10.7), base_y, 0], [wx(10.7), 1.35, 0], color=CORAL, stroke_width=4)
        tail_ln = DashedLine([wx(20.4), base_y, 0], [wx(20.4), 1.35, 0], color=GOLD, stroke_width=4)
        self.fade_in(VGroup(med_ln, tail_ln))
        ml = self.label("median 10.7", color=CORAL, size=23); ml.move_to([wx(10.7) - 0.4, 1.65, 0])
        tl = self.label("20.4 · top tenth", color=GOLD, size=23); tl.move_to([wx(20.4) + 0.55, 1.65, 0])
        for m in (ml, tl): self.fade_in(m)
        recon = self.chip("reconstruction · mean 12.13 · max 43.9 (recon. only)",
                          PASTEL_PURPLE, w=8.6, h=0.72, size=23)
        place(recon, 0, 2.55)
        share = self.label("20 of 199 above 20.4 = 10.1%", color=PASTEL_PEACH, size=24)
        self.slide_in(share, [3.1, -2.75, 0])
        xl = self.label("wait (minutes)", color=TEXT_MUTED, size=20)
        xl.move_to([-4.6, -2.75, 0]); self.fade_in(xl)
        self.sway([recon, share], run_time=1.45)
        self.stage, self.head, self.sign = VGroup(*parts, med_ln, tail_ln, ml, tl, recon, share, xl), head, sign
        self.end_beat()

        # B08 zero-filling waits
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("LAB HYPOTHETICAL · 21 BLANKS")
        head = self.header("Nobody waited less")
        denom = self.label("199 recorded", color=PASTEL_GREEN, size=34)
        self.slide_in(denom, [-3.6, 2.35, 0])
        dots = []
        for i in range(21):
            d = Circle(radius=0.16, fill_color=CORAL, fill_opacity=0.08,
                       stroke_color=CORAL, stroke_width=3)
            x = -5.6 + (i % 7) * 0.62; y = 1.45 - (i // 7) * 0.62
            d.move_to([x, y + 1.6, 0]); d.target_pos = [x, y, 0]
            self.add(d); dots.append(d)
        self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots],
                    lag_ratio=0.05), run_time=2.0, rate_func=ease_out_bounce)
        denom2 = self.label("→ 220 zero-filled", color=CORAL, size=34)
        self.slide_in(denom2, [-3.6, -0.55, 0])
        rows_spec = [("mean", 12.13, 10.97, "12.13 → 10.97"),
                     ("median", 10.7, 10.0, "10.7 → 10.0"),
                     ("share >20.4", 10.1, 9.1, "10.1% → 9.1%")]
        row_parts = []
        for i, (name, before, after, txt) in enumerate(rows_spec):
            y = 1.85 - i * 1.25
            lab = self.label(name, color=TEXT_LIGHT, size=24)
            lab.move_to([0.35, y, 0]); self.fade_in(lab); row_parts.append(lab)
            w0 = before / 13 * 3.0; w1 = after / 13 * 3.0
            bar = Rectangle(width=w0, height=0.48, fill_color=CYAN,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([1.55 + w0 / 2, y, 0]); self.fade_in(bar)
            target = Rectangle(width=w1, height=0.48, fill_color=CORAL,
                               fill_opacity=0.9, stroke_width=0)
            target.move_to([1.55 + w1 / 2, y, 0])
            self.play_t(bar.animate.become(target), run_time=0.9,
                        rate_func=ease_out_cubic)
            val = self.label(txt, color=GOLD, size=21)
            val.move_to([5.55, y, 0]); self.fade_in(val)
            row_parts += [bar, val]
        note = self.label("denominator swelled · waits unchanged", color=GOLD, size=24)
        self.slide_in(note, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(denom, denom2, note, *dots, *row_parts), head, sign
        self.end_beat()

        # B09 honest alternatives / sensitivity
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HONEST BOUNDS")
        head = self.header("State the assumption, give a range")
        rec = self.chip("recorded-only · 32.9 · n=10", PASTEL_GREEN, w=5.2, h=0.8, size=26)
        place(rec, -3.1, 2.3)
        assume = self.chip("assume blanks 18–41 each", GOLD, w=5.2, h=0.8, size=26)
        place(assume, 3.1, 2.3)
        def sx(val): return -5.5 + (val - 28) / 8 * 11
        axis = Line([-6.0, 0.45, 0], [6.0, 0.45, 0], color=TEXT_MUTED, stroke_width=4)
        self.fade_in(axis)
        band = Rectangle(width=0.05, height=0.85, fill_color=PASTEL_GREEN,
                         fill_opacity=0.55, stroke_color=PASTEL_GREEN, stroke_width=3)
        band.move_to([sx(30.42), 0.45, 0]); self.add(band)
        target = Rectangle(width=sx(34.25) - sx(30.42), height=0.85,
                           fill_color=PASTEL_GREEN, fill_opacity=0.55,
                           stroke_color=PASTEL_GREEN, stroke_width=3)
        target.move_to([(sx(30.42) + sx(34.25)) / 2, 0.45, 0])
        self.play_t(band.animate.become(target), run_time=1.6, rate_func=ease_out_cubic)
        lo = self.label("30.4", color=PASTEL_GREEN, size=27); lo.move_to([sx(30.42), 1.25, 0])
        hi = self.label("34.3", color=PASTEL_GREEN, size=27); hi.move_to([sx(34.25), 1.25, 0])
        gate = Line([sx(30), 1.15, 0], [sx(30), -0.35, 0], color=GOLD, stroke_width=7)
        gl = self.label("30 unsourced", color=GOLD, size=23); gl.move_to([sx(30) - 0.55, -0.8, 0])
        for m in (lo, hi, gate, gl): self.fade_in(m)
        note = self.label("yearly mean range · conditional, not evidence", color=TEXT_LIGHT, size=25)
        self.slide_in(note, [0, -1.75, 0])
        refuse = self.chip("refuse: low · stable · cut", CORAL, w=5.4, h=0.75, size=25)
        place(refuse, 0, -2.65)
        self.stage, self.head, self.sign = VGroup(rec, assume, axis, band, lo, hi, gate, gl, note, refuse), head, sign
        self.end_beat()

        # B10 workflow simulated generic
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SIMULATED GENERIC TOOL")
        head = self.header("Ask for auditable work")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["both files · blanks = missing",
                                  "counts first · denominators",
                                  "no invented cutoff"], -6.25, 1.55, size=20)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["Exhibit A rows: 12 missing: 2",
                                  "zero-filled mean: 27.4167",
                                  "Exhibit B rows: 220 missing: 21"], 1.15, 1.55,
                                 color=PASTEL_GREEN, size=17)
        toks = drop([("R → NA", CORAL, -4.6, -2.55),
                     ("pandas skipna", GOLD, -0.6, -2.55),
                     ("NumPy → nan", PASTEL_PURPLE, 3.8, -2.55)], y_from=-1.95, r=0.58)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1, *lines2, *toks), head, sign
        self.end_beat()

        # B11 CROSS audit
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("ILLUSTRATIVE CLAIM · AUDIT")
        head = self.header("Fluent, but unsupported")
        claim = self.chip("“27.4 · low · stable · cut a post”", CORAL, w=7.0, h=0.95, size=27)
        place(claim, 0, 2.05)
        ln = cross_out(claim)
        rail = []; rail_labels = []
        for i, (letter, word) in enumerate(zip("CROSS",
                ["Count", "Recompute", "Other tools", "Principles", "Sources"])):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD, PASTEL_PURPLE, PASTEL_GREEN][i],
                             r=0.42, size=24)
            tok.move_to([-4.4 + 2.2 * i, 0.85, 0]); tok.set_opacity(0)
            self.add(tok); rail.append(tok)
            wl = self.label(word, color=TEXT_MUTED, size=19)
            wl.move_to([-4.4 + 2.2 * i, 0.22, 0]); wl.set_opacity(0)
            self.add(wl); rail_labels.append(wl)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in rail + rail_labels],
                    lag_ratio=0.14), run_time=1.8, rate_func=ease_out_bounce)
        fixes = drop([("10 recorded", PASTEL_GREEN, -4.6, -1.25),
                      ("32.9 not 27.4", CYAN, -1.55, -1.25),
                      ("Dec tail", GOLD, 1.55, -1.25),
                      ("30 unsourced", CORAL, 4.6, -1.25)], y_from=-0.35)
        note = self.label("matching arithmetic ≠ supported scope", color=TEXT_MUTED, size=23)
        self.slide_in(note, [0, -2.6, 0])
        self.sway(fixes + rail, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(claim, ln, note, *rail, *rail_labels, *fixes), head, sign
        self.end_beat()

        # B12 extension unanswered
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("One proven, one unknown?")
        apr = self.chip("Apr · closure evidence", PASTEL_GREEN, w=4.2, h=0.85, size=25)
        place(apr, -3.9, 1.65)
        seal = self.seal([-3.9, 0.65, 0]); self.fade_in(seal)
        sep = self.chip("Sep · still blank ?", CORAL, w=4.2, h=0.85, size=25)
        place(sep, 0.6, 1.65)
        dec = Rectangle(width=0.85, height=0.05, fill_color=CORAL,
                        fill_opacity=0.92, stroke_width=0)
        dec.move_to([4.9, 0.35, 0]); self.add(dec)
        dec_t = Rectangle(width=0.85, height=2.3, fill_color=CORAL,
                          fill_opacity=0.92, stroke_width=0)
        dec_t.move_to([4.9, 1.45, 0])
        self.play_t(dec.animate.become(dec_t), run_time=1.1, rate_func=ease_out_cubic)
        dl = self.label("Dec 96", color=CORAL, size=24); dl.move_to([4.9, 2.85, 0])
        self.fade_in(dl)
        guesses = drop([("denominator ?", CYAN, -3.9, -1.35),
                        ("range ?", GOLD, 0, -1.35),
                        ("staffing ?", PASTEL_PURPLE, 3.9, -1.35)], y_from=-0.45)
        note = self.label("predict first · no answer yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.65, 0])
        self.sway([apr, sep], run_time=1.5)
        self.stage, self.head, self.sign = VGroup(apr, seal, sep, dec, dl, note, *guesses), head, sign
        self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Remember the denominator")
        toks = drop([("blank ?", CORAL, -4.8, 1.55), ("zero claim", GOLD, -1.6, 1.55),
                     ("source?", CYAN, 1.6, 1.55), ("tail", PASTEL_GREEN, 4.8, 1.55)],
                    y_from=2.9)
        line1 = self.label("Count first · label reconstructions · expose the tail",
                           color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("Refuse conclusions beyond recorded evidence",
                           color=CYAN, size=27)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2, rate_func=ease_out_cubic)
        line3 = self.label("Refusal is statistical honesty.", color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
        self.sway(toks + [line1, line2], run_time=1.2)
        self.stage, self.head, self.sign = VGroup(line1, line2, rule, line3, *toks), head, sign
        self.end_beat()

        # B14 credits
        self.start_beat(beat["B14"])
        self.fade_out(self.stage, self.head, self.sign, run_time=0.8)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        credit = self.label("FlippedStat — by the Department of Statistics\nand Data Science, The Chinese University of Hong Kong",
                            color=TEXT_LIGHT, size=27)
        credit.move_to([0, -0.75, 0])
        for m in (logo, credit): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), credit.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.wait_t(2.3)
        self.fade_out(logo, credit, run_time=0.7); self.end_beat()
