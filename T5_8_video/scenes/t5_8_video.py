import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# pilot-v5: ONE insight - Bayes renormalises joint contributions
# (prior x likelihood over the whole partition); 14 of 36 defectives.
# Deck examples only; B13 missing-hypothesis variant EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
COLS = [PASTEL_BLUE, PASTEL_PURPLE, GOLD]

class T5_8_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.34, 'B02': 2.1, 'B03': 1.9, 'B04': 2.0,
                   'B05': 1.57, 'B06': 1.98, 'B07': 2.01, 'B08': 2.16,
                   'B09': 1.63, 'B10': 2.31, 'B11': 1.33, 'B12': 1.59,
                   'B13': 1.83, 'B14': 2.0}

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
    def hbar(self, x0, y, width, color, h=0.72):
        seg = Rectangle(width=0.05, height=h, fill_color=color,
                        fill_opacity=0.88, stroke_width=0)
        seg.move_to([x0 + 0.025, y, 0]); self.add(seg)
        tgt = Rectangle(width=max(width, 0.05), height=h, fill_color=color,
                        fill_opacity=0.88, stroke_width=0)
        tgt.move_to([x0 + max(width, 0.05) / 2, y, 0])
        return seg, tgt

    def construct(self):
        v = self.values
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
        def drop(specs, y_from=3.0):
            toks = []
            for txt, c, x, y in specs:
                tok = self.token(txt, c, r=0.72, size=18)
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
        def stacked_bar(props, labels, y, total_w=10.8, h=0.85, size=23,
                        colors=None, run_time=1.4, label_colors=None):
            colors = colors or COLS
            segs, labs, x = [], [], -total_w / 2
            for i, (p, lab, c) in enumerate(zip(props, labels, colors)):
                w = total_w * p
                seg, tgt = self.hbar(x, y, w, c, h=h)
                segs.append((seg, tgt))
                if lab:
                    t = self.label(lab, color=(label_colors[i] if label_colors else INK_DARK), size=size)
                    if t.width > w - 0.15: t.scale((w - 0.15) / t.width)
                    t.move_to([x + w / 2, y, 0]); t.set_opacity(0)
                    labs.append(t)
                x += w
            self.play_t(LaggedStart(*[s.animate.become(tg) for s, tg in segs],
                        lag_ratio=0.18), run_time=run_time,
                        rate_func=ease_out_cubic)
            if labs:
                for t in labs: self.add(t)
                self.play_t(*[t.animate.set_opacity(1) for t in labs],
                            run_time=0.55, rate_func=smooth)
            return [s for s, _ in segs], labs

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Fourteen of Thirty-Six", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.8 · Total Probability and Bayes", color=TEXT_MUTED, size=25); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: synthetic factory, illustrative 7% claim
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC FACTORY")
        head = self.header("Which machine made it?")
        cards = []
        specs = [("M1", "50% of output", "2% defective", -4.3),
                 ("M2", "30% of output", "4% defective", 0),
                 ("M3", "20% of output", "7% defective", 4.3)]
        for i, (nm, share, rate, x) in enumerate(specs):
            card = RoundedRectangle(corner_radius=0.2, width=3.7, height=2.0,
                                    fill_color=SURFACE, fill_opacity=0.6,
                                    stroke_color=COLS[i], stroke_width=4)
            card.move_to([x, 2.9, 0]); self.add(card)
            self.play_t(card.animate.move_to([x, 1.45, 0]), run_time=0.75,
                        rate_func=ease_out_bounce)
            lab = self.label(nm, color=COLS[i], size=32); place(lab, x, 1.95)
            s1 = self.label(share, size=23); place(s1, x, 1.32)
            s2 = self.label(rate, color=GOLD, size=23); place(s2, x, 0.78)
            cards += [card, lab, s1, s2]
        tok = self.token("defective", CORAL, r=0.62, size=16)
        tok.move_to([0, 0.35, 0]); self.add(tok)
        self.play_t(tok.animate.move_to([0, -0.55, 0]), run_time=0.9,
                    rate_func=ease_out_bounce)
        claim = self.chip("illustrative claim · “7% chance from M3”", CORAL,
                          w=7.8, h=0.9, size=25)
        place(claim, 0, -1.85)
        note = self.label("trust it?", color=GOLD, size=26)
        self.slide_in(note, [0, -2.75, 0])
        self.pulse([tok], run_time=0.9)
        self.stage, self.head, self.sign = VGroup(tok, claim, note, *cards), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Largest share of defectives?")
        toks = drop([("M1\nbiggest?", PASTEL_BLUE, -4.2, 0.9),
                     ("M2\nmiddle?", PASTEL_PURPLE, 0, 0.9),
                     ("M3\nworst rate?", GOLD, 4.2, 0.9)], y_from=2.55)
        sub = self.label("defective items only · lock one answer",
                         color=TEXT_MUTED, size=25)
        self.slide_in(sub, [0, -0.75, 0])
        pause = self.label("pause · commit before bars move", color=GOLD, size=24)
        self.slide_in(pause, [0, -1.9, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(sub, pause, *toks), head, sign
        self.end_beat()

        # B03 partition slices shrink into joint slivers
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PARTITION · JOINTS")
        head = self.header("Share times defect rate")
        segs, labs = stacked_bar([0.50, 0.30, 0.20],
                                 ["M1 · 50%", "M2 · 30%", "M3 · 20%"], 1.75)
        chips = []
        for txt, c, x in [("0.50 × 0.02 = 0.010", PASTEL_BLUE, -4.3),
                          ("0.30 × 0.04 = 0.012", PASTEL_PURPLE, 0),
                          ("0.20 × 0.07 = 0.014", GOLD, 4.3)]:
            ch = self.chip(txt, c, w=3.9, h=0.8, size=23)
            ch.move_to([x, 0.85, 0]); self.add(ch); chips.append(ch)
        self.play_t(LaggedStart(*[c.animate.move_to(
                    [c.get_center()[0], 0.55, 0]) for c in chips],
                    lag_ratio=0.18), run_time=1.1, rate_func=ease_out_bounce)
        jsegs, jlabs = stacked_bar([10 / 36, 12 / 36, 14 / 36],
                                   ["0.010", "0.012", "0.014"], -0.75,
                                   total_w=7.2)
        tot = self.label("joint total · P(defective) = 0.036",
                         color=PASTEL_GREEN, size=27)
        self.slide_in(tot, [0, -1.95, 0])
        note = self.label("smallest slice · largest joint", color=GOLD, size=24)
        self.slide_in(note, [0, -2.75, 0])
        self.stage, self.head, self.sign = VGroup(tot, note, *segs, *labs,
                                                  *chips, *jsegs, *jlabs), head, sign
        self.end_beat()

        # B04 formalise: MathTex Bayes, joints renormalise to fill the bar
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("FORMALISE · BAYES")
        head = self.header("Renormalise the joints")
        eq = MathTex(r"P(M_i\mid D)", r"=",
                     r"\frac{P(D\mid M_i)\,P(M_i)}{\sum_j P(D\mid M_j)\,P(M_j)}",
                     color=TEXT_LIGHT).scale(1.15)
        eq.move_to([0, 2.0, 0]); self.fade_in(eq)
        hl = Rectangle(width=eq[2].width + 0.3, height=eq[2].height + 0.3,
                       stroke_color=GOLD, stroke_width=4, fill_opacity=0)
        hl.set_fill(opacity=0); hl.move_to(eq[2].get_center())
        hl.set_stroke(opacity=0); self.add(hl)
        self.play_t(hl.animate.set_stroke(opacity=1), run_time=0.65,
                    rate_func=smooth)
        labs2 = []
        for txt, c, x in [("prior × likelihood", GOLD, -3.4),
                          ("sum over partition", CYAN, 3.4)]:
            lab = self.label(txt, color=c, size=24)
            self.slide_in(lab, [x, 0.55, 0]); labs2.append(lab)
        segs, labs = stacked_bar([10 / 36, 12 / 36, 14 / 36],
                                 ["M1 0.278", "M2 0.333", "M3 0.389"], -0.85,
                                 total_w=10.8)
        note = self.label("posterior shares · sum to 1", color=PASTEL_GREEN, size=25)
        self.slide_in(note, [0, -2.15, 0])
        self.pulse([hl], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(eq, hl, note, *labs2,
                                                  *segs, *labs), head, sign
        self.end_beat()

        # B05 natural frequencies: defective dots gather into 36
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("NATURAL FREQUENCIES")
        head = self.header("Fourteen of thirty-six")
        groups = [("M1 · 500 items", 10, PASTEL_BLUE, -4.3),
                  ("M2 · 300 items", 12, PASTEL_PURPLE, 0),
                  ("M3 · 200 items", 14, GOLD, 4.3)]
        dots, glabs = [], []
        for nm, n, c, cx in groups:
            lab = self.label(nm, color=c, size=25); place(lab, cx, 2.25)
            glabs.append(lab)
            for i in range(n):
                d = Dot(radius=0.14, color=c)
                d.move_to([cx - 0.75 + 0.5 * (i % 4), 1.55 - 0.5 * (i // 4), 0])
                d.set_opacity(0); self.add(d); dots.append(d)
        self.play_t(LaggedStart(*[d.animate.set_opacity(1) for d in dots],
                    lag_ratio=0.03), run_time=1.5, rate_func=ease_out_cubic)
        clabs = []
        for txt, c, x in [("10 defective", PASTEL_BLUE, -4.3),
                          ("12 defective", PASTEL_PURPLE, 0),
                          ("14 defective", GOLD, 4.3)]:
            lab = self.label(txt, color=c, size=24)
            self.slide_in(lab, [x, -0.55, 0]); clabs.append(lab)
        self.fade_out(*glabs, *clabs, run_time=0.5)
        targets = [[-1.55 + 0.62 * (i % 6), 1.35 - 0.62 * (i // 6), 0]
                   for i in range(36)]
        self.play_t(LaggedStart(*[d.animate.move_to(t) for d, t in
                    zip(dots, targets)], lag_ratio=0.02),
                    run_time=1.8, rate_func=ease_in_out_sine)
        eq = self.label("36 defectives · M3 owns 14 · 14/36 = 0.389",
                         color=PASTEL_GREEN, size=27)
        self.slide_in(eq, [0, -2.35, 0])
        seal = self.seal([5.35, -2.35, 0], r=0.36); self.fade_in(seal)
        self.stage, self.head, self.sign = VGroup(eq, seal, *dots), head, sign
        self.end_beat()

        # B06 odds form; most likely is not probably
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("ODDS FORM")
        head = self.header("Most likely, not probably")
        eq = MathTex(r"\frac{P(M_3\mid D)}{P(M_1\mid D)}",
                     r"=0.40\times3.5=1.40", color=TEXT_LIGHT).scale(1.2)
        eq.move_to([0, 1.9, 0]); self.fade_in(eq)
        labs = []
        for txt, c, x in [("prior odds 0.40", PASTEL_BLUE, -3.6),
                          ("likelihood ratio 3.5", GOLD, 0),
                          ("posterior odds 1.40", PASTEL_GREEN, 3.6)]:
            lab = self.label(txt, color=c, size=23)
            self.slide_in(lab, [x, 0.85, 0]); labs.append(lab)
        segs, blabs = stacked_bar([0.389, 0.611],
                                  ["M3 · 38.9%", "others · 61.1%"], -0.55,
                                  colors=[GOLD, SURFACE],
                                  label_colors=[INK_DARK, TEXT_LIGHT])
        note = self.label("largest share · still a minority", color=CORAL, size=25)
        self.slide_in(note, [0, -1.85, 0])
        self.sway(labs, run_time=1.2)
        self.stage, self.head, self.sign = VGroup(eq, note, *labs, *segs,
                                                  *blabs), head, sign
        self.end_beat()

        # B07 transposed conditional vs base-rate neglect; 93% fake
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TWO ERRORS")
        head = self.header("Which conditional?")
        claim = self.chip("illustrative claim · “7% chance from M3”", CORAL,
                          w=7.8, h=0.85, size=25)
        place(claim, 0, 2.3)
        ln = cross_out(claim)
        cards = []
        for tex, txt, c, x in [(r"P(D\mid M_3)=0.07", "defect, given M3", CORAL, -3.5),
                               (r"P(M_3\mid D)=0.389", "M3, given defect", PASTEL_GREEN, 3.5)]:
            card = RoundedRectangle(corner_radius=0.2, width=5.6, height=1.9,
                                    fill_color=SURFACE, fill_opacity=0.6,
                                    stroke_color=c, stroke_width=4)
            card.move_to([x, 0.75, 0]); self.fade_in(card)
            m = MathTex(tex, color=TEXT_LIGHT).scale(1.05)
            m.move_to([x, 1.05, 0]); self.fade_in(m)
            lab = self.label(txt, color=c, size=24); place(lab, x, 0.18)
            cards += [card, m, lab]
        chips = []
        for txt, c, x in [("base-rate neglect", GOLD, -3.5),
                          ("93% fake · nobody makes it", CORAL, 3.5)]:
            ch = self.chip(txt, c, w=5.2, h=0.8, size=23)
            ch.move_to([x, -1.15, 0]); self.add(ch); chips.append(ch)
        self.play_t(LaggedStart(*[c.animate.move_to(
                    [c.get_center()[0], -1.45, 0]) for c in chips],
                    lag_ratio=0.2), run_time=1.2, rate_func=ease_out_bounce)
        note = self.label("prior: where did it come from?", color=CYAN, size=25)
        self.slide_in(note, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(claim, ln, note, *cards,
                                                  *chips), head, sign
        self.end_beat()

        # B08 spam transfer, two hypotheses
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC INBOX")
        head = self.header("Same move, two hypotheses")
        segs, labs = stacked_bar([0.30, 0.70],
                                 ["spam · 30%", "genuine · 70%"], 1.85,
                                 colors=[CORAL, PASTEL_BLUE])
        chips = []
        for txt, c, x in [("0.30 × 0.80 = 0.24", CORAL, -3.4),
                          ("0.70 × 0.10 = 0.07", PASTEL_BLUE, 3.4)]:
            ch = self.chip(txt, c, w=4.6, h=0.8, size=23)
            ch.move_to([x, 0.95, 0]); self.add(ch); chips.append(ch)
        self.play_t(LaggedStart(*[c.animate.move_to(
                    [c.get_center()[0], 0.65, 0]) for c in chips],
                    lag_ratio=0.2), run_time=1.1, rate_func=ease_out_bounce)
        psegs, plabs = stacked_bar([0.774, 0.226],
                                   ["spam given word · 0.774", "0.226"], -0.65,
                                   colors=[CORAL, PASTEL_BLUE])
        note = self.label("240 of 310 flagged · 0.80 was not the answer",
                          color=GOLD, size=25)
        self.slide_in(note, [0, -1.95, 0])
        self.pulse(psegs[:1], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(note, *segs, *labs, *chips,
                                                  *psegs, *plabs), head, sign
        self.end_beat()

        # B09 Hong Kong synthetic trips: prior bars morph to posterior
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC TRIPS")
        head = self.header("Buses lead the late arrivals")
        rows = [("East Rail · late 4%", 0.55, 0.250, "22 late", PASTEL_BLUE, 1.75),
                ("Bus · late 12%", 0.30, 0.409, "36 late", PASTEL_GREEN, 0.55),
                ("Minibus/other · 20% late", 0.15, 0.341, "30 late", GOLD, -0.65)]
        parts, bars = [], []
        for nm, prior, post, cnt, c, y in rows:
            lab = self.label(nm, color=c, size=21)
            lab.move_to([-6.7 + lab.width / 2, y, 0]); self.fade_in(lab)
            seg, tgt = self.hbar(-2.3, y, prior * 6.5, c, h=0.62)
            self.play_t(seg.animate.become(tgt), run_time=0.7,
                        rate_func=ease_out_cubic)
            val = self.label(f"{prior:.2f}", size=23)
            place(val, -2.3 + prior * 6.5 + 0.55, y)
            chip = self.chip(cnt, c, w=2.0, h=0.68, size=22)
            place(chip, 3.6, y)
            parts += [lab, seg, val, chip]; bars.append((seg, val, post, c, y))
        self.wait_t(0.4)
        newvals = []
        for seg, val, post, c, y in bars:
            tgt = Rectangle(width=post * 6.5, height=0.62, fill_color=c,
                            fill_opacity=0.88, stroke_width=0)
            tgt.move_to([-2.3 + post * 6.5 / 2, y, 0])
            nv = self.label(f"{post:.3f}", color=PASTEL_GREEN, size=23)
            nv.move_to([-2.3 + post * 6.5 + 0.62, y, 0]); nv.set_opacity(0)
            self.add(nv); newvals.append(nv)
            self.play_t(seg.animate.become(tgt), val.animate.set_opacity(0),
                        nv.animate.set_opacity(1), run_time=0.85,
                        rate_func=ease_in_out_sine)
            self.remove(val)
        note = self.label("88 late per 1,000 · invented, not statistics",
                          color=GOLD, size=24)
        self.slide_in(note, [0, -1.95, 0])
        self.stage, self.head, self.sign = VGroup(note, *parts, *newvals), head, sign
        self.end_beat()

        # B10 workflow simulated generic
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SIMULATED GENERIC TOOL")
        head = self.header("Demand the joints")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["synthetic file · partition",
                                  "direction: P(mode | late)",
                                  "joints + counts + checks"],
                                 -6.25, 1.55, size=20)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["rows 3 · missing 0",
                                  "prior sum 1.000",
                                  "posterior 0.250 0.409 0.341"],
                                 1.15, 1.55, color=PASTEL_GREEN, size=18)
        toks = []
        for txt, c, x in [("Excel =B2*C2", PASTEL_BLUE, -4.4),
                          ("=D2/$D$5", GOLD, -0.6),
                          ("align rows · NA/NaN", CORAL, 3.6)]:
            ch = self.chip(txt, c, w=3.5, h=0.8, size=22)
            ch.move_to([x, -1.6, 0]); self.add(ch); toks.append(ch)
        self.play_t(LaggedStart(*[t.animate.move_to([t.get_center()[0], -2.55, 0])
                    for t in toks], lag_ratio=0.2),
                    run_time=1.4, rate_func=ease_out_bounce)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1,
                                                  *lines2, *toks), head, sign
        self.end_beat()

        # B11 audit: wrong normalised rates morph to correct posteriors
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("AUDIT · C.R.O.S.S.")
        head = self.header("Sums to one, still wrong")
        rows = [("East Rail", 0.111, 0.250, "22", PASTEL_BLUE, 1.75),
                ("Bus", 0.333, 0.409, "36", PASTEL_GREEN, 0.55),
                ("Minibus/other", 0.556, 0.341, "30", GOLD, -0.65)]
        parts, bars = [], []
        for nm, wrong, post, cnt, c, y in rows:
            lab = self.label(nm, color=c, size=24)
            lab.move_to([-6.7 + lab.width / 2, y, 0]); self.fade_in(lab)
            seg, tgt = self.hbar(-3.4, y, wrong * 7.5, CORAL, h=0.62)
            self.play_t(seg.animate.become(tgt), run_time=0.65,
                        rate_func=ease_out_cubic)
            val = self.label(f"{wrong:.3f}", color=CORAL, size=23)
            place(val, -3.4 + wrong * 7.5 + 0.62, y)
            chip = self.chip(f"{cnt} late", c, w=2.0, h=0.68, size=22)
            place(chip, 3.9, y)
            parts += [lab, seg, val, chip]; bars.append((seg, val, post, c, y))
        tick = self.label("wrong bars sum to 1 ✓", color=CORAL, size=24)
        self.slide_in(tick, [0, -1.65, 0])
        newvals = []
        for seg, val, post, c, y in bars:
            tgt = Rectangle(width=post * 7.5, height=0.62, fill_color=c,
                            fill_opacity=0.88, stroke_width=0)
            tgt.move_to([-3.4 + post * 7.5 / 2, y, 0])
            nv = self.label(f"{post:.3f}", color=PASTEL_GREEN, size=23)
            nv.move_to([-3.4 + post * 7.5 + 0.62, y, 0]); nv.set_opacity(0)
            self.add(nv); newvals.append(nv)
            self.play_t(seg.animate.become(tgt), val.animate.set_opacity(0),
                        nv.animate.set_opacity(1), run_time=0.8,
                        rate_func=ease_in_out_sine)
            self.remove(val)
        self.fade_out(tick, run_time=0.4)
        note = self.label("counts expose it · costs decide shutdowns",
                          color=GOLD, size=24)
        self.slide_in(note, [0, -1.95, 0])
        scope = self.chip("scope: synthetic only", CYAN, w=4.2, h=0.72, size=22)
        place(scope, 0, -2.8)
        self.stage, self.head, self.sign = VGroup(note, scope, *parts,
                                                  *newvals), head, sign
        self.end_beat()

        # B12 sensitivity: East Rail joint doubles, ranking flips
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SENSITIVITY")
        head = self.header("Ranking flips")
        dial = self.chip("East Rail late rate · 4% → 8%", PASTEL_BLUE,
                         w=6.4, h=0.85, size=24)
        place(dial, 0, 2.35)
        rows = [("East Rail", 22, 44, "0.250 → 0.400", PASTEL_BLUE, 1.25),
                ("Bus", 36, 36, "0.409 → 0.327", PASTEL_GREEN, 0.15),
                ("Minibus/other", 30, 30, "0.341 → 0.273", GOLD, -0.95)]
        parts, grow = [], None
        for nm, before, after, txt, c, y in rows:
            lab = self.label(nm, color=c, size=24)
            lab.move_to([-6.7 + lab.width / 2, y, 0]); self.fade_in(lab)
            seg, tgt = self.hbar(-3.4, y, before * 0.11, c, h=0.62)
            self.play_t(seg.animate.become(tgt), run_time=0.65,
                        rate_func=ease_out_cubic)
            val = self.label(txt, size=23); place(val, 3.4, y)
            parts += [lab, seg, val]
            if after != before: grow = (seg, after, c, y)
        seg, after, c, y = grow
        tgt = Rectangle(width=after * 0.11, height=0.62, fill_color=c,
                        fill_opacity=0.88, stroke_width=0)
        tgt.move_to([-3.4 + after * 0.11 / 2, y, 0])
        self.play_t(seg.animate.become(tgt), run_time=1.2,
                    rate_func=ease_in_out_sine)
        note = self.label("44 late per 1,000 · East Rail now leads",
                          color=PASTEL_GREEN, size=25)
        self.slide_in(note, [0, -2.15, 0])
        self.pulse([dial], run_time=0.9)
        self.stage, self.head, self.sign = VGroup(dial, note, *parts), head, sign
        self.end_beat()

        # B13 extension unanswered: missing fourth source
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("A missing fourth source?")
        segs, labs = stacked_bar([0.50, 0.30, 0.20],
                                 ["M1", "M2", "M3"], 1.55, total_w=10.8)
        ghost = RoundedRectangle(corner_radius=0.12, width=2.6, height=1.5,
                                 fill_color=SURFACE, fill_opacity=0.35,
                                 stroke_color=CORAL, stroke_width=4)
        ghost.move_to([4.6, 2.9, 0]); self.add(ghost)
        self.play_t(ghost.animate.move_to([4.6, 0.15, 0]), run_time=1.1,
                    rate_func=ease_out_bounce)
        q = self.token("M4 ?", CORAL, r=0.58, size=20)
        place(q, 4.6, 0.15)
        toks = []
        for txt, c, x in [("priors ?", PASTEL_BLUE, -4.4),
                          ("denominator ?", GOLD, -0.6),
                          ("evidence ?", PASTEL_PURPLE, 3.2)]:
            ch = self.chip(txt, c, w=3.4, h=0.8, size=23)
            ch.move_to([x, -1.15, 0]); self.add(ch); toks.append(ch)
        self.play_t(LaggedStart(*[t.animate.move_to([t.get_center()[0], -1.85, 0])
                    for t in toks], lag_ratio=0.2),
                    run_time=1.3, rate_func=ease_out_bounce)
        note = self.label("predict first · no numbers yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.8, 0])
        self.sway([ghost, q], run_time=1.3)
        self.stage, self.head, self.sign = VGroup(ghost, q, note, *segs,
                                                  *labs, *toks), head, sign
        self.end_beat()

        # B14 takeaway
        self.start_beat(beat["B14"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Never backwards from a rate")
        toks = drop([("partition", PASTEL_BLUE, -5.2, 1.55),
                     ("joints", PASTEL_GREEN, -2.6, 1.55),
                     ("renormalise", GOLD, 0, 1.55),
                     ("counts", CORAL, 2.6, 1.55),
                     ("14/36", CYAN, 5.2, 1.55)], y_from=2.55)
        line1 = self.label("Prior × likelihood, for every hypothesis",
                           color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("Evidence reweights shares, never replaces them",
                           color=CYAN, size=27)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD,
                    stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2,
                    rate_func=ease_out_cubic)
        line3 = self.label("Fourteen of thirty-six.", color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(line1, line2, rule, line3,
                                                  *toks), head, sign
        self.end_beat()

        # B15 credits
        self.start_beat(beat["B15"])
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
