import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# v5: ONE insight - independence = learning A leaves B's rate unmoved;
# disjoint positive events are the opposite extreme, overlap is forced.
# Deck examples only; B14 EXTENSION unanswered. Synthetic/illustrative labelled.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_7_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 1.43, 'B02': 1.65, 'B03': 1.16, 'B04': 1.27,
                   'B05': 1.00, 'B06': 1.36, 'B07': 1.28, 'B08': 1.26,
                   'B09': 1.56, 'B10': 1.45, 'B11': 1.32, 'B12': 1.41,
                   'B13': 1.58, 'B14': 1.41, 'B15': 1.55}

    def label(self, text, color=TEXT_LIGHT, size=30):
        return Text(text, font=SERIF, color=color).scale(size / 44)
    def mono(self, text, color=TEXT_LIGHT, size=25):
        return Text(text, font=MONO, color=color).scale(size / 44)
    def math(self, tex, color=TEXT_LIGHT, scale=0.95):
        return MathTex(tex, color=color).scale(scale)
    def slide_in(self, mob, target, run_time=0.8):
        start_x = -7.11 + mob.width / 2 + 0.35
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time,
                    rate_func=ease_out_cubic)
        return mob
    def fade_out(self, *mobs, run_time=0.6):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)
    def fade_in(self, mob, opacity=1.0, run_time=0.6):
        mob.set_opacity(0); self.add(mob)
        self.play_t(mob.animate.set_opacity(opacity), run_time=run_time,
                    rate_func=smooth)
        return mob
    def sway(self, mobs, run_time=1.4, dy=0.06):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play_t(*[m.animate.shift(UP * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
            self.play_t(*[m.animate.shift(DOWN * dy) for m in mobs],
                        run_time=run_time / 2, rate_func=ease_in_out_sine)
    def pulse(self, mobs, run_time=1.0, factor=1.13):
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
        self.slide_in(h, [1.55, y, 0], run_time=0.85)
        return h
    def signpost(self, text, color=GOLD):
        s = self.label(text, color=color, size=20)
        self.slide_in(s, [max(-5.15, -6.95 + s.width / 2), 3.38, 0],
                      run_time=0.8)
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
    def type_lines(self, lines, x, y, color=TEXT_LIGHT, size=20,
                   run_time=0.7, dy=0.48):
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

    def construct(self):
        v = self.values
        W = v["workshop"]; D = v["dependent"]
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}
        def cross_out(mob, color=CORAL):
            a, b = mob.get_left(), mob.get_right(); y = mob.get_center()[1]
            ln = Line([a[0] - 0.1, y, 0], [a[0] - 0.1, y, 0], color=color,
                      stroke_width=6)
            self.add(ln)
            self.play_t(ln.animate.become(
                Line([a[0] - 0.1, y, 0], [b[0] + 0.1, y, 0], color=color,
                     stroke_width=6)), run_time=0.7, rate_func=ease_out_cubic)
            return ln
        def drop(specs, y_from=2.9, r=0.6):
            toks = []
            for txt, c, x, y in specs:
                wdt = min(3.3, max(1.7, 0.17 * len(txt) + 0.5))
                box = RoundedRectangle(corner_radius=0.36, width=wdt, height=0.78,
                                       fill_color=c, fill_opacity=1, stroke_width=0)
                tt = self.label(txt, color=INK_DARK, size=20)
                if tt.width > wdt - 0.3: tt.scale((wdt - 0.3) / tt.width)
                tok = VGroup(box, tt)
                tok.move_to([x, y_from, 0]); tok.target_pos = [x, y, 0]
                self.add(tok); toks.append(tok)
            self.play_t(LaggedStart(*[t.animate.move_to(t.target_pos)
                        for t in toks], lag_ratio=0.18),
                        run_time=1.7, rate_func=ease_out_bounce)
            return toks
        def place(mob, x, y):
            mob.move_to([x, y, 0]); self.fade_in(mob); return mob
        def rate_bar(x, base_y, rate, color, w=1.9, scale=3.6, run_time=1.2):
            h = max(rate * scale, 0.05)
            rect = Rectangle(width=w, height=0.05, fill_color=color,
                             fill_opacity=0.92, stroke_width=0)
            rect.move_to([x, base_y + 0.025, 0]); self.add(rect)
            target = Rectangle(width=w, height=h, fill_color=color,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x, base_y + h / 2, 0])
            self.play_t(rect.animate.become(target), run_time=run_time,
                        rate_func=ease_out_cubic)
            return rect, h
        def morph_bar(rect, x, base_y, rate, color, w=1.9, scale=3.6,
                      run_time=1.2):
            h = max(rate * scale, 0.05)
            target = Rectangle(width=w, height=h, fill_color=color,
                               fill_opacity=0.92, stroke_width=0)
            target.move_to([x, base_y + h / 2, 0])
            self.play_t(rect.animate.become(target), run_time=run_time,
                        rate_func=ease_out_cubic)
            return h
        def table_grid(cells, cx=0, cy=0.75, cw=2.1, ch=1.05,
                       colors=None, row_labels=None, col_labels=None):
            """2x2 table; returns (group, cell_texts) for morphing numbers."""
            colors = colors or [[CYAN, PASTEL_PURPLE], [PASTEL_BLUE, GOLD]]
            parts = []; texts = []
            for i in range(2):
                row = []
                for j in range(2):
                    x = cx + (j - 0.5) * cw; y = cy + (0.5 - i) * ch
                    box = Rectangle(width=cw - 0.12, height=ch - 0.12,
                                    fill_color=SURFACE, fill_opacity=0.65,
                                    stroke_color=colors[i][j], stroke_width=3)
                    box.move_to([x, y, 0])
                    t = self.label(str(cells[i][j]), color=colors[i][j],
                                   size=34)
                    t.move_to([x, y, 0])
                    parts += [box, t]; row.append(t)
                texts.append(row)
            if row_labels:
                for i, lab in enumerate(row_labels):
                    t = self.label(lab, color=TEXT_MUTED, size=22)
                    t.move_to([cx - cw - 0.55, cy + (0.5 - i) * ch, 0])
                    parts.append(t)
            if col_labels:
                for j, lab in enumerate(col_labels):
                    t = self.label(lab, color=TEXT_MUTED, size=22)
                    t.move_to([cx + (j - 0.5) * cw, cy + ch + 0.32, 0])
                    parts.append(t)
            g = VGroup(*parts)
            for m in parts: m.set_opacity(0); self.add(m)
            self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in parts],
                        lag_ratio=0.07), run_time=1.5, rate_func=smooth)
            return g, texts
        def swap_text(old, new_text, color, size=34):
            new = self.label(new_text, color=color, size=size)
            new.move_to(old.get_center()); new.set_opacity(0); self.add(new)
            self.play_t(old.animate.set_opacity(0),
                        new.animate.set_opacity(1), run_time=0.65,
                        rate_func=smooth)
            self.remove(old)
            return new

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Separate Is Not Independent", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.7 · Independence", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: attended rate = overall rate, needle unmoved
        self.start_beat(beat["B01"])
        sign = self.signpost("SYNTHETIC WORKSHOP")
        head = self.header("Attended: 60%. Everyone: 60%.")
        base_y = -1.75
        axis = Line([-5.6, base_y, 0], [5.6, base_y, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis)
        dash = DashedLine([-5.6, base_y + 0.60 * 3.6, 0], [5.6, base_y + 0.60 * 3.6, 0], color=GOLD, stroke_width=3)
        self.fade_in(dash)
        dl = self.label("overall 240/400 = 0.60", color=GOLD, size=23)
        dl.move_to([0, base_y + 0.60 * 3.6 + 0.34, 0]); self.fade_in(dl)
        b1, h1 = rate_bar(-2.6, base_y, W["row_rates"][0], CYAN)
        l1 = self.label("attended 96/160", color=CYAN, size=25)
        l1.move_to([-2.6, base_y - 0.42, 0]); self.fade_in(l1)
        b2, h2 = rate_bar(2.6, base_y, W["overall"], PASTEL_GREEN)
        l2 = self.label("everyone 240/400", color=PASTEL_GREEN, size=25)
        l2.move_to([2.6, base_y - 0.42, 0]); self.fade_in(l2)
        toks = drop([("know A", CYAN, -2.6, 2.15), ("rate unmoved", GOLD, 2.6, 2.15)], y_from=2.85, r=0.62)
        note = self.label("luck — or a precise pattern?", color=TEXT_LIGHT, size=26)
        self.slide_in(note, [0, -2.72, 0])
        self.sway(toks, run_time=1.3)
        self.end_beat()

        # B02 predict: disjoint positive events
        self.start_beat(beat["B02"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Never together — independent?")
        ca = Circle(radius=1.15, fill_color=CYAN, fill_opacity=0.35, stroke_color=CYAN, stroke_width=4)
        ca.move_to([-2.5, 1.15, 0])
        cb = Circle(radius=1.15, fill_color=CORAL, fill_opacity=0.35, stroke_color=CORAL, stroke_width=4)
        cb.move_to([2.5, 1.15, 0])
        la = self.label("A", color=INK_DARK, size=36); la.move_to([-2.5, 1.15, 0])
        lb = self.label("B", color=INK_DARK, size=36); lb.move_to([2.5, 1.15, 0])
        gap = self.label("no overlap · both occur", color=TEXT_MUTED, size=24)
        gap.move_to([0, -0.35, 0])
        for m in (ca, cb, la, lb, gap): m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in (ca, cb, la, lb, gap)], lag_ratio=0.15), run_time=1.5, rate_func=smooth)
        self.play_t(ca.animate.shift(LEFT * 0.35), cb.animate.shift(RIGHT * 0.35),
                    la.animate.shift(LEFT * 0.35), lb.animate.shift(RIGHT * 0.35),
                    run_time=0.9, rate_func=ease_out_cubic)
        opts = drop([("independent ?", PASTEL_GREEN, -3.6, -1.35),
                     ("strongly dependent ?", CORAL, 0.6, -1.35),
                     ("sizes decide ?", GOLD, 4.3, -1.35)], y_from=-0.5, r=0.66)
        pause = self.label("pause · lock a choice", color=GOLD, size=24)
        self.slide_in(pause, [0, -2.65, 0])
        self.sway(opts, run_time=1.6)
        self.wait_t(3.4)
        self.end_beat()

        # B03 definition: MathTex product rule, term highlights in sync
        self.start_beat(beat["B03"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("THE TEST")
        head = self.header("Learning A leaves B unmoved")
        joint = self.math(r"P(A\cap B)=", color=CYAN, scale=1.15)
        pa = self.math(r"P(A)", color=GOLD, scale=1.15)
        times = self.label("×", color=TEXT_MUTED, size=34)
        pb = self.math(r"P(B)", color=PASTEL_GREEN, scale=1.15)
        joint.move_to([-2.9, 1.55, 0]); pa.move_to([0.15, 1.55, 0])
        times.move_to([1.05, 1.55, 0]); pb.move_to([1.95, 1.55, 0])
        for m in (joint, pa, times, pb): m.set_opacity(0); self.add(m)
        self.play_t(joint.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.pulse([joint], run_time=0.9, factor=1.08)
        self.play_t(pa.animate.set_opacity(1), times.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.pulse([pa], run_time=0.9, factor=1.1)
        self.play_t(pb.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.pulse([pb], run_time=0.9, factor=1.1)
        lab1 = self.label("joint", color=CYAN, size=22); lab1.move_to([-2.9, 0.82, 0])
        lab2 = self.label("separate chances multiply", color=GOLD, size=22); lab2.move_to([1.05, 0.82, 0])
        self.fade_in(VGroup(lab1, lab2))
        cond = self.label("P(B | A)  =  P(B)", color=PASTEL_PURPLE, size=36)
        self.slide_in(cond, [-2.2, -0.55, 0])
        cond2 = self.math(r"P(A\mid B)=", color=PASTEL_PEACH, scale=1.0)
        cond2.move_to([2.35, -0.55, 0]); self.fade_in(cond2)
        pa2 = self.math(r"P(A)", color=GOLD, scale=1.0)
        pa2.move_to([4.15, -0.55, 0]); self.fade_in(pa2)
        note = self.label("conditional form · same test, either way", color=TEXT_MUTED, size=24)
        self.slide_in(note, [0, -1.75, 0])
        toks = drop([("rate test", CYAN, -2.6, -2.62), ("product test", GOLD, 2.6, -2.62)], y_from=-2.0, r=0.52)
        self.sway(toks, run_time=1.1)
        self.end_beat()

        # B04 table row rates equal, counts differ
        self.start_beat(beat["B04"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SYNTHETIC TABLE")
        head = self.header("Counts differ · rates match")
        grid, texts = table_grid(W["table"], cx=-2.9, cy=0.85,
                                 row_labels=["workshop", "none"],
                                 col_labels=["pass B", "fail"])
        margins = self.label("rows 160 · 240    cols 240 · 160    n = 400", color=TEXT_MUTED, size=22)
        self.slide_in(margins, [-2.9, -0.95, 0])
        base_y = -1.55
        dash = DashedLine([1.2, base_y + 0.60 * 3.4, 0], [6.3, base_y + 0.60 * 3.4, 0], color=GOLD, stroke_width=3)
        self.fade_in(dash)
        b1, _ = rate_bar(2.6, base_y, 0.60, CYAN, w=1.5, scale=3.4)
        b2, _ = rate_bar(5.0, base_y, 0.60, PASTEL_BLUE, w=1.5, scale=3.4)
        r1 = self.label("96/160=.60", color=CYAN, size=23); r1.move_to([2.6, base_y - 0.4, 0]); self.fade_in(r1)
        r2 = self.label("144/240=.60", color=PASTEL_BLUE, size=23); r2.move_to([5.0, base_y - 0.4, 0]); self.fade_in(r2)
        self.pulse([texts[0][0], texts[1][0]], run_time=1.0)
        note = self.label("compare rates, never naked counts", color=GOLD, size=25)
        self.slide_in(note, [0, -2.72, 0])
        self.sway([b1, b2], run_time=1.1, dy=0.04)
        self.end_beat()

        # B05 same margins, shuffled interior, bars split
        self.start_beat(beat["B05"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SAME MARGINS")
        head = self.header("Shuffle inside · bars split")
        frame = RoundedRectangle(corner_radius=0.2, width=5.6, height=3.5,
                                 fill_color=SURFACE, fill_opacity=0.35,
                                 stroke_color=GOLD, stroke_width=3)
        frame.move_to([-3.1, 0.8, 0]); self.fade_in(frame)
        flab = self.label("margins frozen: 160 · 240 · 240 · 160", color=GOLD, size=21)
        flab.move_to([-3.1, 2.78, 0]); self.fade_in(flab)
        grid, texts = table_grid(W["table"], cx=-3.1, cy=0.8, cw=1.95, ch=1.0)
        base_y = -1.55
        dash = DashedLine([0.9, base_y + 0.60 * 3.4, 0], [6.4, base_y + 0.60 * 3.4, 0], color=GOLD, stroke_width=3)
        self.fade_in(dash)
        dl = self.label("overall 0.60", color=GOLD, size=21)
        dl.move_to([5.6, base_y + 0.60 * 3.4 + 0.32, 0]); self.fade_in(dl)
        b1, _ = rate_bar(2.2, base_y, 0.60, CYAN, w=1.5, scale=3.4)
        b2, _ = rate_bar(4.9, base_y, 0.60, PASTEL_BLUE, w=1.5, scale=3.4)
        shift = self.chip("16 passes move inward", CORAL, w=4.3, h=0.66, size=22)
        place(shift, -3.1, -1.55)
        cols = [[CYAN, PASTEL_PURPLE], [PASTEL_BLUE, GOLD]]
        new_texts = []
        for i in range(2):
            for j in range(2):
                new_texts.append(swap_text(texts[i][j], str(D["table"][i][j]), cols[i][j]))
        morph_bar(b1, 2.2, base_y, D["row_rates"][0], CYAN, w=1.5, scale=3.4)
        r1 = self.label("112/160=.70", color=CYAN, size=23); r1.move_to([2.2, base_y - 0.4, 0]); self.fade_in(r1)
        morph_bar(b2, 4.9, base_y, 128 / 240, PASTEL_BLUE, w=1.5, scale=3.4)
        r2 = self.label("128/240≈.53", color=PASTEL_BLUE, size=23); r2.move_to([4.9, base_y - 0.4, 0]); self.fade_in(r2)
        eq = self.label("joint 0.28  vs  product 0.24  ·  excess 0.04", color=CORAL, size=25)
        self.slide_in(eq, [0, -2.72, 0])
        self.pulse(new_texts[:1], run_time=0.9)
        self.end_beat()

        # B06 one die: even and multiple of three
        self.start_beat(beat["B06"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("ONE DIE")
        head = self.header("Same roll, still independent")
        faces = []
        for i in range(6):
            x = -5.0 + i * 2.0
            face = RoundedRectangle(corner_radius=0.18, width=1.6, height=1.6,
                                    fill_color=SURFACE, fill_opacity=0.8,
                                    stroke_color=TEXT_MUTED, stroke_width=3)
            face.move_to([x, 1.35, 0]); face.set_opacity(0); self.add(face)
            num = self.label(str(i + 1), color=TEXT_LIGHT, size=36)
            num.move_to([x, 1.35, 0]); num.set_opacity(0); self.add(num)
            faces.append((face, num))
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for pair in faces for m in pair], lag_ratio=0.08), run_time=1.6, rate_func=ease_out_bounce)
        even_lab = self.label("even {2, 4, 6} · 1/2", color=CYAN, size=26)
        self.slide_in(even_lab, [-2.7, 0.05, 0])
        for i in (1, 3, 5):
            self.play_t(faces[i][0].animate.set_stroke(color=CYAN, width=6), run_time=0.35, rate_func=smooth)
        mult_lab = self.label("multiple of 3 {3, 6} · 1/3", color=GOLD, size=26)
        self.slide_in(mult_lab, [2.9, 0.05, 0])
        for i in (2, 5):
            self.play_t(faces[i][0].animate.set_stroke(color=GOLD, width=6), run_time=0.35, rate_func=smooth)
        self.pulse([faces[5][0], faces[5][1]], run_time=1.1, factor=1.16)
        eq = self.label("overlap {6}:  1/6  =  1/2 × 1/3", color=PASTEL_GREEN, size=32)
        self.slide_in(eq, [0, -1.15, 0])
        toks = drop([("one object", PASTEL_PURPLE, -2.6, -2.35), ("product holds", PASTEL_GREEN, 2.6, -2.35)], y_from=-1.75, r=0.58)
        self.sway(toks, run_time=1.2)
        self.end_beat()

        # B07 complements preserve independence
        self.start_beat(beat["B07"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("FLIP THE EVENT")
        head = self.header("Failing: still 40% each row")
        base_y = -1.6
        axis = Line([-5.6, base_y, 0], [5.6, base_y, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis)
        b1, _ = rate_bar(-2.6, base_y, 0.60, CYAN)
        b2, _ = rate_bar(2.6, base_y, 0.60, PASTEL_BLUE)
        l1 = self.label("pass 0.60", color=CYAN, size=24); l1.move_to([-2.6, base_y - 0.42, 0]); self.fade_in(l1)
        l2 = self.label("pass 0.60", color=PASTEL_BLUE, size=24); l2.move_to([2.6, base_y - 0.42, 0]); self.fade_in(l2)
        flip = self.chip("pass → fail", GOLD, w=3.0, h=0.7, size=24)
        place(flip, 0, 1.95)
        morph_bar(b1, -2.6, base_y, 0.40, PASTEL_PURPLE)
        morph_bar(b2, 2.6, base_y, 0.40, PASTEL_PEACH)
        f1 = self.label("fail 64/160 = 0.40", color=PASTEL_PURPLE, size=23); f1.move_to([-2.6, base_y - 0.42, 0])
        f2 = self.label("fail 96/240 = 0.40", color=PASTEL_PEACH, size=23); f2.move_to([2.6, base_y - 0.42, 0])
        self.play_t(l1.animate.set_opacity(0), l2.animate.set_opacity(0), run_time=0.5, rate_func=smooth)
        self.remove(l1, l2); self.fade_in(VGroup(f1, f2))
        eq = self.label("joint 64/400 = 0.16  =  0.40 × 0.40", color=PASTEL_GREEN, size=28)
        self.slide_in(eq, [0, -2.72, 0])
        self.sway([b1, b2], run_time=1.1, dy=0.04)
        self.end_beat()

        # B08 disjoint crushes B to zero; independence overlaps 0.24
        self.start_beat(beat["B08"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("OPPOSITE EXTREME")
        head = self.header("Disjoint: B plunges to zero")
        ca = Circle(radius=1.25, fill_color=CYAN, fill_opacity=0.35, stroke_color=CYAN, stroke_width=4)
        ca.move_to([-3.9, 1.05, 0])
        cb = Circle(radius=1.25, fill_color=CORAL, fill_opacity=0.35, stroke_color=CORAL, stroke_width=4)
        cb.move_to([-0.7, 1.05, 0])
        la = self.label("A", color=CYAN, size=34); la.move_to([-3.9, 1.05, 0])
        lb = self.label("B", color=CORAL, size=34); lb.move_to([-0.7, 1.05, 0])
        for m in (ca, cb, la, lb): m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in (ca, cb, la, lb)], lag_ratio=0.15), run_time=1.4, rate_func=smooth)
        know = self.chip("learn A happened", CYAN, w=3.6, h=0.66, size=22)
        place(know, -2.3, -0.75)
        self.pulse([ca, la], run_time=0.9, factor=1.1)
        base_y = -1.6
        bbar, _ = rate_bar(3.4, base_y, 0.60, CORAL, w=1.6, scale=3.4)
        blab = self.label("P(B) then P(B|A)", color=CORAL, size=22)
        blab.move_to([3.4, base_y - 0.42, 0]); self.fade_in(blab)
        morph_bar(bbar, 3.4, base_y, 0.0, CORAL, w=1.6, scale=3.4, run_time=1.4)
        zero = self.label("→ 0", color=CORAL, size=36); zero.move_to([3.4, base_y + 0.55, 0]); self.fade_in(zero)
        # act 2: overlap forced
        self.fade_out(ca, cb, la, lb, know, run_time=0.6)
        oa = Circle(radius=1.3, fill_color=CYAN, fill_opacity=0.32, stroke_color=CYAN, stroke_width=4)
        oa.move_to([-3.55, 0.95, 0])
        ob = Circle(radius=1.3, fill_color=PASTEL_GREEN, fill_opacity=0.32, stroke_color=PASTEL_GREEN, stroke_width=4)
        ob.move_to([-1.75, 0.95, 0])
        ola = self.label("A", color=INK_DARK, size=30); ola.move_to([-4.15, 0.95, 0])
        olb = self.label("B", color=INK_DARK, size=30); olb.move_to([-1.15, 0.95, 0])
        lens = self.label("0.24", color=INK_DARK, size=28); lens.move_to([-2.65, 0.95, 0])
        for m in (oa, ob, ola, olb, lens): m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in (oa, ob, ola, olb, lens)], lag_ratio=0.14), run_time=1.4, rate_func=smooth)
        note = self.label("independent overlap = 0.40 × 0.60 · areas not to scale", color=GOLD, size=23)
        self.slide_in(note, [0, -2.72, 0])
        edge = self.token("P(A)=0 edge", PASTEL_PURPLE, r=0.62, size=15)
        edge.move_to([5.6, 1.6, 0]); self.fade_in(edge)
        self.sway([oa, ob], run_time=1.1, dy=0.04)
        self.end_beat()

        # B09 pairwise vs mutual, three coin events
        self.start_beat(beat["B09"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("THREE EVENTS")
        head = self.header("Pairwise passes · trio fails")
        chips = []
        specs = [("HH", CYAN), ("HT", GOLD), ("TH", PASTEL_PEACH), ("TT", TEXT_MUTED)]
        for i, (s, c) in enumerate(specs):
            chip = self.chip(s, c, w=2.2, h=0.95, size=30)
            x = -4.85 + i * 3.25
            chip.move_to([x, 2.05, 0]); chip.set_opacity(0); self.add(chip); chips.append(chip)
        self.play_t(LaggedStart(*[c.animate.set_opacity(1) for c in chips], lag_ratio=0.15), run_time=1.5, rate_func=ease_out_bounce)
        labs = []
        for i, txt in enumerate(["A∩B: HH", "A∩C: HT", "B∩C: TH"]):
            lab = self.label(txt + "  ·  1/4", color=PASTEL_GREEN, size=25)
            lab.move_to([-4.0 + i * 4.0, 0.85, 0]); lab.set_opacity(0); self.add(lab); labs.append(lab)
        self.play_t(LaggedStart(*[l.animate.set_opacity(1) for l in labs], lag_ratio=0.2), run_time=1.4, rate_func=smooth)
        for c in chips[:3]: self.pulse([c], run_time=0.55, factor=1.08)
        pair = self.label("every pair: 1/4 = 1/2 × 1/2  ✓", color=PASTEL_GREEN, size=27)
        self.slide_in(pair, [0, -0.15, 0])
        triple = self.chip("A∩B∩C = ∅ · 0  ≠  1/8", CORAL, w=6.4, h=0.85, size=26)
        place(triple, 0, -1.25)
        ln = cross_out(triple)
        note = self.label("knowing A and B settles C completely", color=GOLD, size=24)
        self.slide_in(note, [0, -2.35, 0])
        self.sway(chips, run_time=1.1, dy=0.04)
        self.end_beat()

        # B10 sensors and common cause
        self.start_beat(beat["B10"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SYNTHETIC SENSORS")
        head = self.header("Multiplication rests on assumption")
        s1 = self.chip("sensor 1 fails 0.02", CYAN, w=4.6, h=0.95, size=25)
        place(s1, -3.3, 1.85)
        s2 = self.chip("sensor 2 fails 0.02", PASTEL_BLUE, w=4.6, h=0.95, size=25)
        place(s2, 3.3, 1.85)
        eq = self.label("both fail: 0.02 × 0.02 = 0.0004", color=CORAL, size=29)
        self.slide_in(eq, [0, 1.0, 0])
        base_y = -1.55
        tiny, _ = rate_bar(-3.3, base_y, 0.02, CORAL, w=1.7, scale=2.2)
        tlab = self.label("both fail 0.0004", color=CORAL, size=22)
        tlab.move_to([-3.3, base_y - 0.42, 0]); self.fade_in(tlab)
        big, _ = rate_bar(3.3, base_y, 0.9996, PASTEL_GREEN, w=1.7, scale=2.2)
        blab = self.label("≥1 works 0.9996", color=PASTEL_GREEN, size=22)
        blab.move_to([3.3, base_y - 0.42, 0]); self.fade_in(blab)
        self.pulse([s1, s2], run_time=1.0, factor=1.05)
        self.sway([big], run_time=1.0, dy=0.03)
        links = drop([("shared power", GOLD, -4.2, -2.62),
                      ("shared software", GOLD, 0, -2.62),
                      ("shared environment", GOLD, 4.2, -2.62)], y_from=-2.05, r=0.6)
        ln = cross_out(eq)
        self.sway(links, run_time=1.1)
        self.end_beat()

        # B11 expected counts, three synthetic halls
        self.start_beat(beat["B11"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SYNTHETIC HALLS")
        head = self.header("Expected counts miss observed")
        H = v["halls"]; base_y = -1.75; scale = 620
        axis = Line([-5.9, base_y, 0], [5.9, base_y, 0], color=TEXT_MUTED, stroke_width=3)
        self.fade_in(axis)
        bars = []; marks = []
        for i in range(3):
            x = -4.1 + i * 4.1
            bar, h = rate_bar(x, base_y, H["observed"][i] / scale,
                              [CYAN, PASTEL_BLUE, CORAL][i], w=1.8, scale=3.5)
            bars.append(bar)
            olab = self.label(f"{H['labels'][i]} obs {H['observed'][i]} · {H['observed_pct'][i]}%",
                              color=[CYAN, PASTEL_BLUE, CORAL][i], size=22)
            olab.move_to([x, base_y - 0.42, 0]); self.fade_in(olab)
            ey = base_y + H["expected"][i] / scale * 3.5
            mark = Line([x - 1.15, ey, 0], [x + 1.15, ey, 0], color=GOLD, stroke_width=6)
            mark.set_opacity(0); self.add(mark); marks.append(mark)
            elab = self.label(f"exp {H['expected'][i]}", color=GOLD, size=22)
            elab.move_to([x, max(ey, base_y + H["observed"][i] / scale * 3.5) + 0.34, 0]); elab.set_opacity(0); self.add(elab); marks.append(elab)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in marks], lag_ratio=0.15), run_time=1.5, rate_func=smooth)
        note = self.label("common rate 7.9% · invented hall labels · association, later inference", color=TEXT_MUTED, size=22)
        self.slide_in(note, [0, -2.72, 0])
        self.pulse([bars[2]], run_time=0.9, factor=1.05)
        self.sway(bars, run_time=1.0, dy=0.03)
        self.end_beat()

        # B12 workflow simulated generic
        self.start_beat(beat["B12"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("SIMULATED GENERIC")
        head = self.header("Pin denominators, ban causal words")
        chat = self.window("generic chat", -3.55, 0.45, w=6.1, h=4.1, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["synthetic commute file · rows/cols",
                                  "rates with denominators",
                                  "joint · product · expected cells",
                                  "no causal language · no test"],
                                 -6.25, 1.6, size=18)
        console = self.window("generic console", 3.75, 0.45, w=5.9, h=4.1, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["rows in file: 2",
                                  "missing values: 0",
                                  "row totals: 360 240",
                                  "grand total: 600",
                                  "early rate by route: 0.75 0.75",
                                  "joint P(MTR and early): 0.45"],
                                 1.15, 1.6, color=PASTEL_GREEN, size=15, dy=0.42)
        toks = drop([("Excel =B2/SUM(B2:C2)", PASTEL_PURPLE, -3.6, -2.55),
                     ("orientation defaults !", CORAL, 1.2, -2.55),
                     ("Yates if tested", GOLD, 4.9, -2.55)], y_from=-1.95, r=0.56)
        self.sway(toks, run_time=1.0)
        self.end_beat()

        # B13 CROSS audit illustrative summary
        self.start_beat(beat["B13"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("C.R.O.S.S. AUDIT")
        head = self.header("Right label, wrong reasoning")
        illus = self.label("ILLUSTRATIVE · INVENTED CLAIM", color=GOLD, size=22)
        illus.move_to([0, 2.82, 0]); illus.set_opacity(0); self.add(illus)
        claim = self.chip("“mutually exclusive, so independent, so no effect”", CORAL, w=9.6, h=0.9, size=24)
        claim.move_to([0, 2.05, 0]); claim.set_opacity(0); self.add(claim)
        self.play_t(claim.animate.set_opacity(1), illus.animate.set_opacity(1), run_time=0.65, rate_func=smooth)
        ln = cross_out(claim)
        oa = Circle(radius=0.85, fill_color=CYAN, fill_opacity=0.32, stroke_color=CYAN, stroke_width=4)
        oa.move_to([-5.55, 0.68, 0])
        ob = Circle(radius=0.85, fill_color=PASTEL_GREEN, fill_opacity=0.32, stroke_color=PASTEL_GREEN, stroke_width=4)
        ob.move_to([-4.45, 0.68, 0])
        both = self.label("96", color=INK_DARK, size=28); both.move_to([-5.0, 0.68, 0])
        for m in (oa, ob, both): m.set_opacity(0); self.add(m)
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in (oa, ob, both)], lag_ratio=0.2), run_time=1.2, rate_func=smooth)
        self.pulse([both], run_time=0.9, factor=1.18)
        rail = []; rail_labels = []
        for i, (letter, word) in enumerate(zip("CROSS",
                ["Count", "Recompute", "Other tools", "Principles", "Scope"])):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD, PASTEL_PURPLE, PASTEL_GREEN][i], r=0.42, size=24)
            tok.move_to([-2.2 + 1.9 * i, 0.95, 0]); tok.set_opacity(0); self.add(tok); rail.append(tok)
            wl = self.label(word, color=TEXT_MUTED, size=19)
            wl.move_to([-2.2 + 1.9 * i, 0.32, 0]); wl.set_opacity(0); self.add(wl); rail_labels.append(wl)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in rail + rail_labels], lag_ratio=0.14), run_time=1.7, rate_func=ease_out_bounce)
        fixes = drop([("count 96 both", CYAN, -4.6, -1.15),
                      ("0.60 = 0.60", PASTEL_GREEN, -1.55, -1.15),
                      ("disjoint ≠ indep.", GOLD, 1.55, -1.15),
                      ("400 synthetic", PASTEL_PURPLE, 4.6, -1.15)], y_from=-0.3)
        note = self.label("causation and population exceed this scope", color=CORAL, size=24)
        self.slide_in(note, [0, -2.6, 0])
        self.sway(fixes + rail, run_time=1.3)
        self.pulse([both], run_time=0.9, factor=1.15)
        self.end_beat()

        # B14 extension unanswered: subgroup split
        self.start_beat(beat["B14"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Split rows by preparation — ?")
        panels = []
        for i, (name, col) in enumerate([("prepared", CYAN), ("less prepared", GOLD)]):
            x = -3.4 + i * 6.8
            box = RoundedRectangle(corner_radius=0.2, width=5.6, height=3.1,
                                   fill_color=SURFACE, fill_opacity=0.45,
                                   stroke_color=col, stroke_width=3)
            box.move_to([x, 0.95, 0]); box.set_opacity(0); self.add(box)
            lab = self.label(name, color=col, size=26)
            lab.move_to([x, 2.05, 0]); lab.set_opacity(0); self.add(lab)
            q1 = self.label("workshop rate ?", color=TEXT_LIGHT, size=25)
            q1.move_to([x, 1.25, 0]); q1.set_opacity(0); self.add(q1)
            q2 = self.label("none rate ?", color=TEXT_LIGHT, size=25)
            q2.move_to([x, 0.55, 0]); q2.set_opacity(0); self.add(q2)
            panels += [box, lab, q1, q2]
        self.play_t(LaggedStart(*[m.animate.set_opacity(1) for m in panels], lag_ratio=0.1), run_time=1.6, rate_func=smooth)
        denoms = drop([("workshop n ?", CYAN, -4.6, -1.05),
                       ("none n ?", PASTEL_BLUE, -1.55, -1.05),
                       ("pass counts ?", GOLD, 1.55, -1.05),
                       ("fail counts ?", PASTEL_PURPLE, 4.6, -1.05)], y_from=-0.45, r=0.56)
        self.sway(panels[::4], run_time=1.1, dy=0.04)
        overall = self.chip("overall still 0.60 = 0.60", PASTEL_GREEN, w=5.4, h=0.7, size=23)
        place(overall, 0, -1.85)
        toks = drop([("scope statement ?", GOLD, -4.6, -2.55),
                     ("no verdict yet", CORAL, 4.6, -2.55)], y_from=-2.0, r=0.52)
        self.sway(toks, run_time=1.2)
        self.end_beat()

        # B15 takeaway
        self.start_beat(beat["B15"])
        self.fade_out(*list(self.mobjects))
        sign = self.signpost("TAKEAWAY")
        head = self.header("Does learning move the rate?")
        toks = drop([("rate unmoved", CYAN, -4.4, 1.6),
                     ("product holds", GOLD, -1.5, 1.6),
                     ("positive overlap", PASTEL_GREEN, 1.5, 1.6),
                     ("scope humbly", PASTEL_PURPLE, 4.4, 1.6)], y_from=2.85)
        recap = self.math(r"P(A\cap B)=", color=CYAN, scale=0.95)
        recap.move_to([-1.55, 0.55, 0]); self.fade_in(recap)
        recap2 = self.math(r"P(A)", color=GOLD, scale=0.95)
        recap2.move_to([0.55, 0.55, 0]); self.fade_in(recap2)
        recap3 = self.math(r"P(B)", color=PASTEL_GREEN, scale=0.95)
        recap3.move_to([1.75, 0.55, 0]); self.fade_in(recap3)
        self.pulse([recap, recap2, recap3], run_time=0.9, factor=1.07)
        line1 = self.label("Equal row rates · product · expected counts", color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, -0.3, 0])
        line2 = self.label("Separation without overlap, when both can occur, is dependence", color=CORAL, size=24)
        self.slide_in(line2, [0, -0.85, 0])
        rule = Line([-4.6, -1.7, 0], [-4.6, -1.7, 0], color=GOLD, stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.7, 0], [4.6, -1.7, 0], color=GOLD, stroke_width=6)), run_time=1.1, rate_func=ease_out_cubic)
        line3 = self.label("Independence means knowledge changes nothing.", color=GOLD, size=26)
        self.slide_in(line3, [0, -2.45, 0])
        self.sway(toks + [line1, line2], run_time=1.2)
        self.end_beat()

        # B16 credits
        self.start_beat(beat["B16"])
        self.fade_out(*list(self.mobjects), run_time=0.8)
        logo = self.logo_plate(8.2); logo.move_to([0, 1.35, 0])
        credit = self.label("FlippedStat — by the Department of Statistics\nand Data Science, The Chinese University of Hong Kong",
                            color=TEXT_LIGHT, size=27)
        credit.move_to([0, -0.75, 0])
        for m in (logo, credit): m.set_opacity(0); self.add(m)
        self.play_t(logo.animate.set_opacity(1), credit.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.wait_t(2.3)
        self.fade_out(logo, credit, run_time=0.7); self.end_beat()
