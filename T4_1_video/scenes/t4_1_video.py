import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - highest median is not separation: B centred highest yet
# spread widest, A overlaps heavily (P=0.591); read centre/spread/shape/overlap
# on common scales, descriptively.
SERIF = "DejaVu Serif"; MONO = "DejaVu Sans Mono"; BASE = -2.0
COL = {"A": PASTEL_BLUE, "B": GOLD, "C": PASTEL_GREEN}
def X(v): return -5.6 + (v - 40) * (11.2 / 50)   # score 40..90

class T4_1_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.08,"B02":1.03,"B03":0.75,"B04":0.80,"B05":1.04,"B06":0.97,
                   "B07":1.11,"B08":1.14,"B09":1.06,"B10":1.18,"B11":1.18,"B12":1.18,"B13":1.14}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)
    def mono(self, text, color=TEXT_LIGHT, size=24):
        return Text(text, font=MONO, color=color).scale(size / 44)
    def arc_to(self, mob, target, angle=0.45):
        return MoveAlongPath(mob, ArcBetweenPoints(mob.get_center(),
                             np.array(target, dtype=float), angle=angle))
    def slide_in(self, mob, target, run_time=0.9):
        mob.move_to([min(-7.11 + mob.width / 2 + 0.35, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)
        return mob
    def fade_out(self, *mobs, run_time=0.8):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs], run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.8):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time, rate_func=smooth)
        return mob
    def sway(self, mobs, run_time=2.4, dy=0.07):
        mobs = [m for m in mobs if m is not None]
        if not mobs: return
        self.play_t(*[m.animate.shift(UP * dy) for m in mobs], run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs], run_time=run_time / 2, rate_func=ease_in_out_sine)
    def pulse(self, mobs, run_time=1.4, factor=1.15):
        mobs = [m for m in mobs if m is not None]
        if not mobs: return
        self.play_t(*[m.animate.scale(factor) for m in mobs], run_time=run_time / 2, rate_func=ease_in_out_sine)
        self.play_t(*[m.animate.scale(1 / factor) for m in mobs], run_time=run_time / 2, rate_func=ease_in_out_sine)
    def logo_plate(self, width=8.2):
        return VGroup(RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                      height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                      fill_opacity=0.94, stroke_width=0))
    def header(self, text, color=CYAN, size=32, y=3.38):
        h = self.label(text, color=color, size=size)
        self.slide_in(h, [1.55, y, 0], run_time=1.1); return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0], run_time=1.0); return s
    def token(self, text, color, r=0.40, size=26):
        return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0),
                      self.label(text, color=INK_DARK, size=size))
    def axis(self, ticks=(40, 50, 60, 70, 80, 90), base=BASE, unit="test score"):
        g = VGroup(Line([X(40) - 0.3, base, 0], [X(90) + 0.3, base, 0], color=TEXT_MUTED, stroke_width=3))
        for t in ticks:
            lab = self.label(str(t), color=TEXT_MUTED, size=22); lab.move_to([X(t), base - 0.34, 0]); g.add(lab)
        return g
    def bracket(self, x1, x2, y, color, tick=0.15):
        return VGroup(Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=4),
                      Line([x1, y - tick, 0], [x1, y + tick, 0], color=color, stroke_width=4),
                      Line([x2, y - tick, 0], [x2, y + tick, 0], color=color, stroke_width=4))
    def boxplot(self, gname, y, height=0.72):
        """Grow one box+whiskers+median on shared X scale; return VGroup."""
        d = self.values["groups"][gname]; col = COL[gname]; parts = []
        lab = self.label(f"{gname} · n = 15", color=col, size=26); lab.move_to([-6.15, y, 0])
        self.fade_in(lab, run_time=0.6); parts.append(lab)
        whisk = Line([X(d["whiskers"][0]), y, 0], [X(d["whiskers"][0]), y, 0], color=col, stroke_width=4)
        self.add(whisk)
        self.play_t(whisk.animate.become(Line([X(d["whiskers"][0]), y, 0],
                    [X(d["whiskers"][1]), y, 0], color=col, stroke_width=4)),
                    run_time=1.4, rate_func=ease_out_cubic); parts.append(whisk)
        box = Rectangle(width=0.08, height=height, fill_color=col, fill_opacity=0.42,
                        stroke_color=col, stroke_width=3)
        box.move_to([X(d["q1"]), y, 0]); self.add(box)
        target = Rectangle(width=X(d["q3"]) - X(d["q1"]), height=height, fill_color=col,
                           fill_opacity=0.42, stroke_color=col, stroke_width=3)
        target.move_to([(X(d["q1"]) + X(d["q3"])) / 2, y, 0])
        self.play_t(box.animate.become(target), run_time=1.6, rate_func=ease_out_cubic); parts.append(box)
        med = Line([X(d["median"]), y - height / 2, 0], [X(d["median"]), y + height / 2, 0],
                   color=TEXT_LIGHT, stroke_width=6)
        self.play_t(Create(med), run_time=0.8, rate_func=smooth); parts.append(med)
        mlab = self.label(f"median {d['median']:g}", color=col, size=23)
        mlab.move_to([X(d["median"]), y + height / 2 + 0.32, 0]); self.fade_in(mlab, run_time=0.6)
        parts.append(mlab)
        for o in d["outliers"]:
            dot = Dot(radius=0.14, color=CORAL, fill_opacity=1); dot.move_to([X(o), y + 2.2, 0])
            self.add(dot)
            self.play_t(dot.animate.move_to([X(o), y, 0]), run_time=1.0, rate_func=ease_out_bounce)
            parts.append(dot)
        return VGroup(*parts)
    def grow_bar(self, x0, x1, y, color, height=0.55, run_time=2.0):
        bar = Rectangle(width=0.08, height=height, fill_color=color, fill_opacity=0.78, stroke_width=0)
        bar.move_to([x0, y, 0]); self.add(bar)
        target = Rectangle(width=abs(x1 - x0), height=height, fill_color=color, fill_opacity=0.78, stroke_width=0)
        target.move_to([(x0 + x1) / 2, y, 0])
        self.play_t(bar.animate.become(target), run_time=run_time, rate_func=ease_out_cubic)
        return bar
    def window(self, title, cx, cy, w=7.6, h=4.3, color=CYAN):
        win = RoundedRectangle(corner_radius=0.22, width=w, height=h, fill_color=SURFACE,
                               fill_opacity=0.55, stroke_color=color, stroke_width=3)
        win.move_to([cx, cy, 0])
        bar = Line([cx - w / 2 + 0.15, cy + h / 2 - 0.55, 0], [cx + w / 2 - 0.15, cy + h / 2 - 0.55, 0],
                   color=color, stroke_width=2)
        dots = VGroup(*[Dot(radius=0.07, color=c).move_to([cx - w / 2 + 0.35 + 0.3 * i, cy + h / 2 - 0.28, 0])
                        for i, c in enumerate((CORAL, GOLD, PASTEL_GREEN))])
        t = self.mono(title, color=TEXT_MUTED, size=20); t.move_to([cx + 0.4, cy + h / 2 - 0.28, 0])
        return VGroup(win, bar, dots, t)
    def type_lines(self, lines, x, y, color=TEXT_LIGHT, size=23, run_time=1.0, dy=0.55):
        texts = []
        for i, ln in enumerate(lines):
            t = self.mono(ln, color=color, size=size); t.move_to([x + t.width / 2, y - dy * i, 0])
            t.set_opacity(0); self.add(t); texts.append(t)
        cursor = Rectangle(width=0.15, height=0.4, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        for t in texts:
            cursor.move_to([t.get_left()[0] + 0.08, t.get_center()[1], 0]); self.add(cursor)
            self.play_t(t.animate.set_opacity(1),
                        cursor.animate.move_to([t.get_right()[0] + 0.2, t.get_center()[1], 0]),
                        run_time=run_time, rate_func=ease_in_out_sine)
            self.remove(cursor)
        return texts
    def cross_out(self, mob, color=CORAL, run_time=0.9):
        ln = Line(mob.get_left() + LEFT * 0.15, mob.get_left() + LEFT * 0.15, color=color, stroke_width=6)
        self.add(ln)
        self.play_t(ln.animate.become(Line(mob.get_left() + LEFT * 0.15,
                    mob.get_right() + RIGHT * 0.15, color=color, stroke_width=6)),
                    run_time=run_time, rate_func=ease_out_cubic)
        return ln

    def construct(self):
        v = self.values; G = v["groups"]; CE = v["counterexample"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Highest Median, Widest Spread?", color=TEXT_LIGHT, size=50); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 4.1 · Comparing groups", color=TEXT_MUTED, size=28); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9); self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC · n = 15 EACH"); head = self.header("B crowned best — really?")
        toks = []
        for gname, x in [("A", -4.0), ("B", 0.0), ("C", 4.0)]:
            tok = self.token(f"{gname} {G[gname]['median']:g}", COL[gname], r=0.72, size=30)
            tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.9, 0]; self.add(tok); toks.append(tok)
            lab = self.label("median", color=TEXT_MUTED, size=23); lab.move_to([x, 0.0, 0])
            lab.set_opacity(0); self.add(lab); toks.append(lab)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks[::2]], lag_ratio=0.2),
                    run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in toks[1::2]], run_time=0.8, rate_func=smooth)
        crown = self.label("BEST?", color=CORAL, size=40); self.slide_in(crown, [0, 2.35, 0], run_time=0.9)
        ex = []
        for val, x in [(43, -3.6), (85, 3.6)]:
            tok = self.token(str(val), CORAL, r=0.5, size=30); tok.move_to([x, -2.6, 0]); self.add(tok)
            self.play_t(self.arc_to(tok, [x, -1.35, 0], angle=0.35), run_time=1.8, rate_func=ease_in_out_sine)
            ex.append(tok)
        exlab = self.label("both inside B", color=CORAL, size=27); self.slide_in(exlab, [0, -1.35, 0], run_time=0.9)
        self.pulse([crown], run_time=1.6, factor=1.18)
        self.sway(toks[::2] + ex, run_time=2.6, dy=0.07)
        self.pulse(ex, run_time=1.6, factor=1.16)
        self.sway([crown, exlab], run_time=2.4, dy=0.06)
        self.stage = VGroup(crown, exlab, *toks, *ex); self.head, self.sign = head, sign; self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("PREDICT"); head = self.header("How often does B beat A?")
        choices = []
        for txt, col, x in [("nearly always", PASTEL_BLUE, -4.1), ("about 3 in 5", GOLD, 0.0),
                            ("exactly half", PASTEL_GREEN, 4.1)]:
            tok = self.token("?", col, r=0.42, size=34); tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.75, 0]
            lab = self.label(txt, color=col, size=27); lab.move_to([x, -0.15, 0]); lab.set_opacity(0)
            self.add(tok, lab); choices += [tok, lab]
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in choices[::2]], lag_ratio=0.18),
                    run_time=2.8, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in choices[1::2]], run_time=0.9, rate_func=smooth)
        pause = self.label("Pause. Choose one.", color=GOLD, size=31); self.slide_in(pause, [-4.2, 2.35, 0], run_time=0.9)
        gap = self.label("median gap = 4 marks", color=TEXT_LIGHT, size=28); self.slide_in(gap, [1.8, -1.55, 0], run_time=0.9)
        self.play_t(self.arc_to(choices[0], [0.0, 1.65, 0], angle=-0.35), run_time=3.0, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(choices[0], [-4.1, 0.75, 0], angle=0.3), run_time=2.6, rate_func=ease_in_out_sine)
        self.pulse([choices[2]], run_time=1.6); self.sway([pause, gap], run_time=2.4, dy=0.07)
        self.stage = VGroup(pause, gap, *choices); self.head, self.sign = head, sign; self.end_beat()

        # B03 boxes on shared axis
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC SCORES"); head = self.header("One axis, three boxes")
        ax = self.axis(base=-2.35); self.fade_in(ax, run_time=0.8)
        boxes = [self.boxplot("A", 1.55), self.boxplot("B", 0.15), self.boxplot("C", -1.25)]
        outlab = self.label("outlier 43", color=CORAL, size=24); outlab.move_to([X(43) + 0.4, -0.55, 0])
        self.fade_in(outlab, run_time=0.7)
        note = self.label("box = Q1 to Q3 · line = median", color=TEXT_MUTED, size=24)
        self.slide_in(note, [2.6, 2.55, 0], run_time=0.9)
        self.pulse([boxes[1]], run_time=1.5, factor=1.03); self.sway([note], run_time=2.2, dy=0.06)
        self.stage = VGroup(ax, outlab, note, *boxes); self.head, self.sign = head, sign; self.end_beat()

        # B04 centre/spread/overlap
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("READ IN ORDER"); head = self.header("Centre, spread, overlap")
        ax = self.axis(base=-2.35); self.fade_in(ax, run_time=0.8)
        boxes = [self.boxplot("A", 1.55), self.boxplot("B", 0.15), self.boxplot("C", -1.25)]
        br = self.bracket(X(63), X(67), 2.55, CORAL); self.play_t(Create(br), run_time=1.1, rate_func=smooth)
        brlab = self.label("gap 4", color=CORAL, size=25); brlab.move_to([(X(63) + X(67)) / 2, 2.9, 0])
        self.fade_in(brlab, run_time=0.7)
        shade = Rectangle(width=X(68) - X(61), height=0.95, fill_color=PASTEL_BLUE,
                          fill_opacity=0.18, stroke_color=PASTEL_BLUE, stroke_width=2)
        shade.move_to([(X(61) + X(68)) / 2, 0.15, 0]); shade.set_fill(opacity=0); shade.set_stroke(opacity=0); self.add(shade)
        self.play_t(shade.animate.set_fill(opacity=0.22).set_stroke(opacity=0.9), run_time=0.9, rate_func=smooth)
        ov = self.label("A box inside B range", color=PASTEL_BLUE, size=26); self.slide_in(ov, [3.9, -0.75, 0], run_time=0.9)
        spr = self.label("IQR 7 · 9 · 8    range 19 · 42 · 16", color=GOLD, size=26)
        self.slide_in(spr, [0.6, -1.92, 0], run_time=0.9)
        self.pulse([shade], run_time=1.5, factor=1.04); self.sway([ov, spr], run_time=2.2, dy=0.06)
        self.stage = VGroup(ax, br, brlab, shade, ov, spr, *boxes); self.head, self.sign = head, sign; self.end_beat()

        # B05 fences / fairness
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("FAIR COMPARISON"); head = self.header("Same rules, fences named")
        rules = []
        for txt, col, x in [("same axis", PASTEL_BLUE, -4.2), ("same quartiles", GOLD, 0.0),
                            ("n printed", PASTEL_GREEN, 4.2)]:
            tok = self.token("✓", col, r=0.4, size=30); tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 1.95, 0]
            lab = self.label(txt, color=col, size=25); lab.move_to([x, 1.3, 0]); lab.set_opacity(0)
            self.add(tok, lab); rules += [tok, lab]
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in rules[::2]], lag_ratio=0.2),
                    run_time=2.4, rate_func=ease_out_bounce)
        self.play_t(*[t.animate.set_opacity(1) for t in rules[1::2]], run_time=0.8, rate_func=smooth)
        ax = self.axis(base=-1.9); self.fade_in(ax, run_time=0.8)
        for val, col, txt, dy in [(49, CORAL, "fence 49", 0.55), (85, PASTEL_GREEN, "fence 85", 0.55)]:
            ln = Line([X(val), -1.9, 0], [X(val), -0.35, 0], color=col, stroke_width=5)
            self.play_t(Create(ln), run_time=1.0, rate_func=smooth); rules.append(ln)
            lab = self.label(txt, color=col, size=24); lab.move_to([X(val), -0.05, 0])
            self.fade_in(lab, run_time=0.6); rules.append(lab)
        form = self.label("B: 62.5 − 13.5 = 49 · 71.5 + 13.5 = 85", color=TEXT_LIGHT, size=28)
        self.slide_in(form, [0, 0.75, 0], run_time=0.9)
        d43 = Dot(radius=0.16, color=CORAL); d43.move_to([X(43), 0.6, 0]); self.add(d43)
        self.play_t(d43.animate.move_to([X(43), -1.15, 0]), run_time=1.4, rate_func=ease_out_bounce)
        d85 = Dot(radius=0.16, color=PASTEL_GREEN); d85.move_to([X(85), 0.6, 0]); self.add(d85)
        self.play_t(d85.animate.move_to([X(85), -1.15, 0]), run_time=1.4, rate_func=ease_out_bounce)
        verdict = self.label("43 beyond → flagged · 85 on → not flagged", color=GOLD, size=26)
        self.slide_in(verdict, [0, -2.75, 0], run_time=0.9)
        self.pulse([d43, d85], run_time=1.6, factor=1.35); self.sway([form, verdict], run_time=2.4, dy=0.06)
        self.stage = VGroup(ax, form, verdict, d43, d85, *rules); self.head, self.sign = head, sign; self.end_beat()

        # B06 small multiples
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SHAPE · IDENTICAL BINS"); head = self.header("Panels share every bin")
        parts = []
        for gi, gname in enumerate("ABC"):
            ybase = 1.55 - gi * 1.55; col = COL[gname]
            lab = self.label(f"{gname} · n = 15", color=col, size=25); lab.move_to([-6.15, ybase + 0.35, 0])
            self.fade_in(lab, run_time=0.6); parts.append(lab)
            base_ln = Line([X(40), ybase, 0], [X(90), ybase, 0], color=TEXT_MUTED, stroke_width=2)
            self.fade_in(base_ln, run_time=0.5); parts.append(base_ln)
            bars = []
            for i, c in enumerate(G[gname]["hist_counts"]):
                cx = X(45 + 10 * i); h = max(c * 0.11, 0.03)
                bar = Rectangle(width=1.7, height=0.04, fill_color=col, fill_opacity=0.75, stroke_width=0)
                bar.move_to([cx, ybase + 0.02, 0]); self.add(bar)
                tgt = Rectangle(width=1.7, height=h, fill_color=col, fill_opacity=0.75, stroke_width=0)
                tgt.move_to([cx, ybase + h / 2, 0]); bars.append((bar, tgt))
                clab = self.label(str(c), color=col, size=22); clab.move_to([cx, ybase + h + 0.24, 0])
                clab.set_opacity(0); self.add(clab); parts.append(clab)
            self.play_t(LaggedStart(*[b.animate.become(t) for b, t in bars], lag_ratio=0.15),
                        run_time=2.2, rate_func=ease_out_cubic)
            parts += [b for b, _ in bars]
        self.play_t(*[p.animate.set_opacity(1) for p in parts if isinstance(p, Text)], run_time=0.8, rate_func=smooth)
        bins = self.label("bins [40,50) … [80,90) · width 10", color=TEXT_MUTED, size=24)
        self.slide_in(bins, [0, -2.75, 0], run_time=0.9)
        tail = self.label("B reaches both tails", color=GOLD, size=26); self.slide_in(tail, [3.8, 2.6, 0], run_time=0.9)
        self.sway([bins, tail], run_time=2.4, dy=0.06); self.pulse([tail], run_time=1.5, factor=1.12)
        self.stage = VGroup(bins, tail, *parts); self.head, self.sign = head, sign; self.end_beat()

        # B07 common scale proof
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("COMMON SCALES"); head = self.header("Pixels must mean students")
        form = self.label("bar height  h = k × c", color=TEXT_LIGHT, size=40); form.move_to([0, 2.35, 0])
        self.fade_in(form, run_time=0.9)
        parts = [form]
        for cx, col, count, scale, name in [(-3.4, PASTEL_BLUE, 9, 0.22, "count 9 · scale k"),
                                            (3.4, CORAL, 3, 0.66, "count 3 · scale 3k")]:
            h = count * scale
            bar = Rectangle(width=1.8, height=0.05, fill_color=col, fill_opacity=0.78, stroke_width=0)
            bar.move_to([cx, -1.7, 0]); self.add(bar)
            tgt = Rectangle(width=1.8, height=h, fill_color=col, fill_opacity=0.78, stroke_width=0)
            tgt.move_to([cx, -1.7 + h / 2, 0])
            self.play_t(bar.animate.become(tgt), run_time=2.0, rate_func=ease_out_cubic); parts.append(bar)
            lab = self.label(name, color=col, size=25); lab.move_to([cx, -2.15, 0])
            self.fade_in(lab, run_time=0.7); parts.append(lab)
        eq = self.label("equal heights ≠ equal counts", color=CORAL, size=29)
        self.slide_in(eq, [0, 1.35, 0], run_time=0.9); parts.append(eq)
        stretch = self.label("free scale stretches C → impersonates B", color=GOLD, size=27)
        self.slide_in(stretch, [0, -2.8, 0], run_time=0.9); parts.append(stretch)
        self.pulse([parts[1], parts[3]], run_time=1.6, factor=1.05)
        self.sway([form, eq, stretch], run_time=2.6, dy=0.06)
        self.pulse([eq], run_time=1.5, factor=1.12)
        self.stage = VGroup(*parts); self.head, self.sign = head, sign; self.end_beat()

        # B08 identical box, different data
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("SYNTHETIC · n = 9 EACH"); head = self.header("Identical boxes, unlike data")
        ax = self.axis(base=-2.35); self.fade_in(ax, run_time=0.8)
        parts = [ax]
        for (name, y, col, sd) in [("near_centre", 1.35, PASTEL_BLUE, "12.47"),
                                   ("pushed_out", -0.85, CORAL, "15.35")]:
            box = Rectangle(width=X(70) - X(50), height=0.72, fill_color=col, fill_opacity=0.25,
                            stroke_color=col, stroke_width=3)
            box.move_to([(X(50) + X(70)) / 2, y, 0]); box.set_opacity(0); self.add(box)
            whisk = Line([X(40), y, 0], [X(80), y, 0], color=col, stroke_width=3); whisk.set_opacity(0); self.add(whisk)
            med = Line([X(60), y - 0.36, 0], [X(60), y + 0.36, 0], color=TEXT_LIGHT, stroke_width=6)
            med.set_opacity(0); self.add(med)
            self.play_t(box.animate.set_opacity(1), whisk.animate.set_opacity(1),
                        med.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
            parts += [box, whisk, med]
            dots = []
            for val in CE[name]["values"]:
                d = Dot(radius=0.15, color=col, fill_opacity=0.95)
                d.move_to([X(val), y + 1.6, 0]); d.target_pos = [X(val), y, 0]; self.add(d); dots.append(d)
            self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.08),
                        run_time=2.4, rate_func=ease_out_bounce); parts += dots
            lab = self.label(f"{name.replace('_', ' ')} · SD {sd}", color=col, size=25)
            lab.move_to([-4.3, y + 0.72, 0]); self.fade_in(lab, run_time=0.7); parts.append(lab)
        same = self.label("same 40 · 50 · 60 · 70 · 80 · mean 60", color=GOLD, size=26)
        self.slide_in(same, [1.6, 2.55, 0], run_time=0.9); parts.append(same)
        self.pulse([same], run_time=1.5, factor=1.1); self.sway([same], run_time=2.2, dy=0.06)
        self.pulse(parts[1:4], run_time=1.8, factor=1.04); self.sway(parts[-3:], run_time=2.4, dy=0.06)
        self.stage = VGroup(*parts); self.head, self.sign = head, sign; self.end_beat()

        # B09 centre+spread, pairwise wins
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("CENTRE WITH SPREAD"); head = self.header("B wins only 59.1% of pairs")
        parts = []
        def Xsd(s): return -6.1 + s * (5.6 / 12)
        for gi, gname in enumerate("ABC"):
            y = 1.9 - gi * 1.05; col = COL[gname]; d = G[gname]
            lab = self.label(f"{gname} mean {d['mean']:.1f} · med {d['median']:g}", color=col, size=23)
            lab.move_to([-4.55, y + 0.42, 0]); self.fade_in(lab, run_time=0.6); parts.append(lab)
            bar = self.grow_bar(Xsd(0), Xsd(d["sd"]), y - 0.18, col, height=0.42, run_time=1.8); parts.append(bar)
            vlab = self.label(f"SD {d['sd']:.1f}", color=col, size=23)
            vlab.move_to([Xsd(d["sd"]) + 0.75, y - 0.18, 0]); self.fade_in(vlab, run_time=0.6); parts.append(vlab)
        # 15x15 pair grid B rows vs A cols
        cells = []
        A = G["A"]["scores"]; B = G["B"]["scores"]
        for i, bv in enumerate(B):
            for j, av in enumerate(A):
                col = GOLD if bv > av else (TEXT_MUTED if bv == av else PASTEL_BLUE)
                c = Square(side_length=0.19, fill_color=col, fill_opacity=0.9, stroke_width=0)
                c.move_to([2.15 + j * 0.24, 1.95 - i * 0.24, 0]); c.set_opacity(0); self.add(c); cells.append(c)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1) for c in cells], lag_ratio=0.004),
                    run_time=3.4, rate_func=smooth); parts += cells
        plab = self.label("225 pairs · gold = B wins · ties half", color=GOLD, size=23)
        plab.move_to([3.85, -1.95, 0]); self.fade_in(plab, run_time=0.7); parts.append(plab)
        tok = self.token("59.1%", CORAL, r=0.70, size=23); tok.move_to([-3.6, -2.15, 0]); self.add(tok)
        self.play_t(tok.animate.shift(UP * 0.35), run_time=1.2, rate_func=ease_out_bounce); parts.append(tok)
        self.pulse([tok], run_time=1.6, factor=1.15); self.sway([plab], run_time=2.2, dy=0.06)
        self.stage = VGroup(*parts); self.head, self.sign = head, sign; self.end_beat()

        # B10 simulated generic workflow
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("WORKFLOW · SIMULATED"); head = self.header("Name every default")
        win = self.window("generic tool · simulated", -2.7, -0.15, w=8.2, h=4.4)
        self.fade_in(win, run_time=0.9)
        lines = self.type_lines([
            "synthetic file · groups A B C · marks",
            "type-7 quartiles · identical bins",
            "[40,50) boundary · counts first",
            "no causal / significance language",
        ], -6.35, 1.35, size=22, run_time=1.15, dy=0.62)
        out = self.mono("B counts: 1 1 9 2 2", color=PASTEL_GREEN, size=25)
        out.move_to([-2.7, -1.55, 0]); self.fade_in(out, run_time=0.8)
        parts = [win, out] + lines
        bad = self.label("default (40,50]:", color=CORAL, size=25); self.slide_in(bad, [4.35, 1.55, 0], run_time=0.9)
        bad2 = self.label("1 · 3 · 7 · 3 · 1", color=CORAL, size=30); self.slide_in(bad2, [4.35, 0.75, 0], run_time=0.9)
        shift = self.label("60 · 70 · 80 shift bins", color=GOLD, size=24); self.slide_in(shift, [4.35, -0.15, 0], run_time=0.9)
        parts += [bad, bad2, shift]
        self.pulse([out], run_time=1.5, factor=1.12); self.pulse([bad2], run_time=1.5, factor=1.12)
        self.sway([bad, shift], run_time=2.4, dy=0.06)
        self.pulse([out, bad2], run_time=1.8, factor=1.1); self.sway(lines, run_time=2.4, dy=0.05)
        self.stage = VGroup(*parts); self.head, self.sign = head, sign; self.end_beat()

        # B11 AI trap
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("ILLUSTRATIVE AI CLAIM"); head = self.header("Audit the adjectives")
        claims = []; crosses = []
        for txt, y in [("“significantly”", 1.9), ("“best”", 0.85), ("“most consistent”", -0.2)]:
            lab = self.label(txt, color=CORAL, size=36); self.slide_in(lab, [-3.7, y, 0], run_time=0.9)
            claims.append(lab)
        for lab in claims: crosses.append(self.cross_out(lab, run_time=0.9))
        parts = claims + crosses
        ev = []
        for txt, col, y in [("B IQR 9 · widest", GOLD, 1.9), ("B SD 10.6 · widest", GOLD, 0.85),
                            ("no test · no random assignment", TEXT_LIGHT, -0.2)]:
            lab = self.label(txt, color=col, size=26); self.slide_in(lab, [3.3, y, 0], run_time=0.9); ev.append(lab)
        parts += ev
        verdict = self.label("centred highest · spread widest — that is all", color=PASTEL_GREEN, size=28)
        self.slide_in(verdict, [0, -1.75, 0], run_time=0.9); parts.append(verdict)
        self.pulse([verdict], run_time=1.6, factor=1.1); self.sway(ev, run_time=2.4, dy=0.06)
        self.pulse(claims, run_time=1.5, factor=1.06)
        self.sway([verdict], run_time=2.4, dy=0.06)
        self.stage = VGroup(*parts); self.head, self.sign = head, sign; self.end_beat()

        # B12 harder unanswered schematic
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        sign = self.signpost("UNANSWERED · SCHEMATIC"); head = self.header("Same median, same wins?")
        parts = []
        for y, col, name, vals in [(1.25, PASTEL_BLUE, "tight cluster · schematic",
                                    [63, 65, 66, 67, 67, 68, 69, 70, 71]),
                                   (-0.95, CORAL, "split tails · schematic",
                                    [45, 52, 58, 63, 67, 72, 77, 82, 86])]:
            dots = []
            for val in vals:
                d = Dot(radius=0.16, color=col, fill_opacity=0.95)
                d.move_to([X(val), y + 1.7, 0]); d.target_pos = [X(val), y, 0]; self.add(d); dots.append(d)
            self.play_t(LaggedStart(*[d.animate.move_to(d.target_pos) for d in dots], lag_ratio=0.1),
                        run_time=2.4, rate_func=ease_out_bounce); parts += dots
            lab = self.label(name, color=col, size=25); lab.move_to([-3.9, y + 0.58, 0])
            self.fade_in(lab, run_time=0.7); parts.append(lab)
        med = Line([X(67), -1.55, 0], [X(67), 1.85, 0], color=GOLD, stroke_width=5)
        self.play_t(Create(med), run_time=1.1, rate_func=smooth); parts.append(med)
        mlab = self.label("both median 67", color=GOLD, size=26); mlab.move_to([X(67) + 1.35, 2.15, 0])
        self.fade_in(mlab, run_time=0.7); parts.append(mlab)
        q = self.label("win rates against A must match?", color=TEXT_LIGHT, size=29)
        self.slide_in(q, [0, -2.45, 0], run_time=0.9); parts.append(q)
        self.pulse([q], run_time=1.6, factor=1.12); self.sway([mlab, q], run_time=2.4, dy=0.06)
        self.stage = VGroup(*parts); self.head, self.sign = head, sign; self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign, run_time=1.0)
        toks = []; labs = []
        for txt, col, x in [("centre", PASTEL_BLUE, -5.0), ("spread", GOLD, -2.5),
                            ("shape", PASTEL_PURPLE, 0.0), ("overlap", PASTEL_PEACH, 2.5),
                            ("n", PASTEL_GREEN, 5.0)]:
            tok = self.token("✓", col, r=0.48, size=32); tok.move_to([x, 2.9, 0]); tok.target_pos = [x, 0.55, 0]
            self.add(tok); toks.append(tok)
            lab = self.label(txt, color=col, size=26); lab.move_to([x, -0.35, 0]); labs.append(lab)
        self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos) for t in toks], lag_ratio=0.15),
                    run_time=2.8, rate_func=ease_out_bounce)
        for lab in labs: self.fade_in(lab, run_time=0.5)
        line1 = self.label("Compare distributions, not headlines.", color=TEXT_LIGHT, size=38)
        line1.move_to([0, 2.45, 0]); line1.set_opacity(0); self.add(line1)
        self.play_t(line1.animate.set_opacity(1), run_time=1.4, rate_func=smooth)
        line2 = self.label("B: highest centre · widest spread · 59.1% vs A", color=GOLD, size=29)
        line2.move_to([0, -1.45, 0]); line2.set_opacity(0); self.add(line2)
        self.play_t(line2.animate.set_opacity(1).shift(UP * 0.15), run_time=1.4, rate_func=ease_out_cubic)
        rule = Line([-3.4, -2.15, 0], [-3.4, -2.15, 0], color=GOLD, stroke_width=5); self.add(rule)
        self.play_t(rule.animate.become(Line([-3.4, -2.15, 0], [3.4, -2.15, 0], color=GOLD, stroke_width=5)),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.pulse(toks, run_time=1.6, factor=1.12)
        self.sway(toks + labs, run_time=2.6, dy=0.06)
        self.sway([line1, line2], run_time=2.6, dy=0.06)
        self.pulse(toks, run_time=1.8, factor=1.12)
        self.takeaway_mobs = VGroup(line1, line2, rule, *toks, *labs); self.end_beat()

        # B14 credits
        self.start_beat(beat["B14"])
        self.fade_out(self.takeaway_mobs, run_time=0.9)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        c1 = self.label("FlippedStat — by the Department of", color=TEXT_LIGHT, size=30); c1.move_to([0, -0.55, 0])
        c2 = self.label("Statistics and Data Science", color=TEXT_LIGHT, size=30); c2.move_to([0, -1.25, 0])
        c3 = self.label("The Chinese University of Hong Kong", color=TEXT_MUTED, size=27); c3.move_to([0, -1.95, 0])
        for m in (logo, c1, c2, c3): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(c1.animate.set_opacity(1), c2.animate.set_opacity(1), c3.animate.set_opacity(1),
                    run_time=1.2, rate_func=smooth)
        self.wait_t(0.7); self.fade_out(logo, c1, c2, c3, run_time=0.9); self.end_beat()
