import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_out_sine, ease_out_bounce,
    ease_out_cubic, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE,
                      PASTEL_PEACH, PASTEL_BLUE)
# pilot-v5: ONE insight - each unordered selection is counted exactly k!
# times among ordered lists (720 lists collapse 6-to-1 into 120 committees).
# Deck examples only; B12 four-person variant EXTENSION, unanswered.
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

class T5_4_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {'B01': 2.32, 'B02': 2.44, 'B03': 1.49, 'B04': 2.02, 'B05': 2.14, 'B06': 2.39, 'B07': 2.35, 'B08': 2.36, 'B09': 2.22, 'B10': 2.5, 'B11': 2.72, 'B12': 2.43, 'B13': 2.18}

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
        def person(txt, color, x, y, r=0.55):
            return place(self.token(txt, color, r=r, size=20), x, y)

        # B00 title
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30); brand.move_to([0, 2.55, 0])
        title = self.label("Six Lists, One Committee", color=TEXT_LIGHT, size=48); title.move_to([0, 1.55, 0])
        topic = self.label("Topic 5.4 · Counting", color=TEXT_MUTED, size=26); topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2); logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic, logo): m.set_opacity(0); self.add(m)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1), run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1), run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9); self.end_beat()

        # B01 hook: illustrative claim, names shuffle, committee unchanged
        self.start_beat(beat["B01"])
        sign = self.signpost("ILLUSTRATIVE CLAIM")
        head = self.header("720 committees?")
        claim = self.chip("“720 committees · serve chance 0.4%”", CORAL,
                          w=7.6, h=0.95, size=27)
        place(claim, 0, 2.0)
        ring = Circle(radius=1.35, fill_color=SURFACE, fill_opacity=0.5,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([0, -0.55, 0]); self.fade_in(ring)
        cols = [PASTEL_BLUE, GOLD, PASTEL_PURPLE]
        people = [self.token(nm, cols[i], r=0.5, size=22) for i, nm in
                  enumerate(("A", "B", "C"))]
        slots = [[-0.85, -0.55, 0], [0, -0.55, 0], [0.85, -0.55, 0]]
        for p, s in zip(people, slots):
            p.move_to([s[0], 1.0, 0]); self.add(p)
        self.play_t(LaggedStart(*[p.animate.move_to(s) for p, s in
                    zip(people, slots)], lag_ratio=0.2),
                    run_time=1.2, rate_func=ease_out_bounce)
        # shuffle twice: A<->C, then rotate; ring never changes
        self.play_t(people[0].animate.move_to(slots[2]),
                    people[2].animate.move_to(slots[0]),
                    run_time=1.0, rate_func=ease_in_out_sine)
        self.play_t(people[0].animate.move_to(slots[1]),
                    people[1].animate.move_to(slots[2]),
                    people[2].animate.move_to(slots[0]),
                    run_time=1.0, rate_func=ease_in_out_sine)
        note = self.label("same three members · committee unchanged?",
                          color=GOLD, size=25)
        self.slide_in(note, [0, -2.55, 0])
        self.pulse([ring], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(claim, ring, note, *people), head, sign
        self.end_beat()

        # B02 predict
        self.start_beat(beat["B02"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("PREDICT FIRST")
        head = self.header("Officers versus committee")
        toks = drop([("officers\n?", PASTEL_BLUE, -4.2, 0.9),
                     ("committee\n?", PASTEL_GREEN, 0, 0.9),
                     ("factor\n?", GOLD, 4.2, 0.9)], y_from=2.9)
        sub = self.label("10 students · 3 places · jobs or not?",
                         color=TEXT_MUTED, size=25)
        self.slide_in(sub, [0, -0.75, 0])
        pause = self.label("pause · lock a factor", color=GOLD, size=24)
        self.slide_in(pause, [0, -1.9, 0])
        self.sway(toks, run_time=1.6)
        self.stage, self.head, self.sign = VGroup(sub, pause, *toks), head, sign
        self.end_beat()

        # B03 officer slots, stages shrink 10, 9, 8
        self.start_beat(beat["B03"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("ORDERED · JOBS")
        head = self.header("Stages multiply: 10 · 9 · 8")
        jobs = [("chair", "10 choices", PASTEL_BLUE, -4.3),
                ("secretary", "9 remain", GOLD, 0),
                ("treasurer", "8 remain", PASTEL_PURPLE, 4.3)]
        parts = []
        for nm, cnt, c, x in jobs:
            slot = RoundedRectangle(corner_radius=0.2, width=3.4, height=2.2,
                                    fill_color=SURFACE, fill_opacity=0.6,
                                    stroke_color=c, stroke_width=4)
            slot.move_to([x, 0.85, 0]); self.fade_in(slot)
            lab = self.label(nm, color=c, size=27); place(lab, x, 1.55)
            tok = self.token("?", c, r=0.5, size=24)
            tok.move_to([x, 2.9, 0]); self.add(tok)
            self.play_t(tok.animate.move_to([x, 0.75, 0]), run_time=0.8,
                        rate_func=ease_out_bounce)
            cl = self.label(cnt, color=TEXT_LIGHT, size=25)
            self.slide_in(cl, [x, -0.75, 0])
            parts += [slot, lab, tok, cl]
        eq = self.label("10 × 9 × 8 = 720 officer line-ups",
                        color=PASTEL_GREEN, size=29)
        self.slide_in(eq, [0, -1.95, 0])
        self.pulse([eq], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(eq, *parts), head, sign
        self.end_beat()

        # B04 six listings parade into one committee ring
        self.start_beat(beat["B04"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("UNORDERED")
        head = self.header("Six listings, one committee")
        orders = v["officers"]["abc_orders"]
        chips = []
        for i, o in enumerate(orders):
            x = -5.25 + 2.1 * i
            ch = self.chip(o, [PASTEL_BLUE, GOLD, PASTEL_PURPLE][i % 3],
                           w=1.85, h=0.85, size=30)
            ch.move_to([x, 2.9, 0]); self.add(ch); chips.append(ch)
        self.play_t(LaggedStart(*[c.animate.move_to([-5.25 + 2.1 * i, 1.65, 0])
                    for i, c in enumerate(chips)], lag_ratio=0.15),
                    run_time=1.6, rate_func=ease_out_bounce)
        ring = Circle(radius=1.25, fill_color=SURFACE, fill_opacity=0.5,
                      stroke_color=PASTEL_GREEN, stroke_width=4)
        ring.move_to([0, -0.85, 0]); self.fade_in(ring)
        names = self.label("{ Ana, Ben, Cara }", color=PASTEL_GREEN, size=28)
        place(names, 0, -0.85)
        self.play_t(LaggedStart(*[c.animate.move_to([0, -0.85, 0]).scale(0.55)
                    for c in chips], lag_ratio=0.12),
                    run_time=1.7, rate_func=ease_in_out_sine)
        self.fade_out(*chips, run_time=0.5)
        note = self.label("job titles gone · membership remains",
                          color=GOLD, size=25)
        self.slide_in(note, [0, -2.65, 0])
        self.pulse([ring, names], run_time=1.0)
        self.stage, self.head, self.sign = VGroup(ring, names, note), head, sign
        self.end_beat()

        # B05 bundles of six collapse: 720 -> 120
        self.start_beat(beat["B05"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("COLLAPSE")
        head = self.header("720 lists merge into 120")
        bundles = []
        for b in range(4):
            cx = -4.8 + 3.2 * b
            dots = VGroup(*[Dot(radius=0.13, color=c).move_to(
                [cx - 0.55 + 0.55 * (i % 3), 1.85 - 0.55 * (i // 3), 0])
                for i, c in enumerate([PASTEL_BLUE, GOLD, PASTEL_PURPLE,
                                       PASTEL_PEACH, CYAN, CORAL])])
            dots.set_opacity(0); self.add(dots); bundles.append((cx, dots))
        self.play_t(LaggedStart(*[d.animate.set_opacity(1) for _, d in bundles],
                    lag_ratio=0.2), run_time=1.4, rate_func=ease_out_cubic)
        blab = self.label("each bundle · 6 ordered lists", color=TEXT_MUTED,
                          size=24)
        self.slide_in(blab, [0, 2.55, 0])
        rings = []
        for cx, dots in bundles:
            ring = Circle(radius=0.62, fill_color=SURFACE, fill_opacity=0.6,
                          stroke_color=PASTEL_GREEN, stroke_width=4)
            ring.move_to([cx, -0.75, 0]); self.add(ring); rings.append(ring)
        self.play_t(LaggedStart(*[d.animate.move_to([cx, -0.75, 0]).scale(0.35)
                    for cx, d in bundles], lag_ratio=0.15),
                    run_time=1.7, rate_func=ease_in_out_sine)
        self.fade_out(*[d for _, d in bundles], run_time=0.5)
        rlab = self.label("1 committee per bundle", color=PASTEL_GREEN, size=24)
        self.slide_in(rlab, [0, -1.85, 0])
        eq = self.label("720 / 6 = 120 committees", color=GOLD, size=30)
        self.slide_in(eq, [0, -2.7, 0])
        self.stage, self.head, self.sign = VGroup(blab, rlab, eq, *rings), head, sign
        self.end_beat()

        # B06 formalise with MathTex, k! highlighted
        self.start_beat(beat["B06"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("FORMALISE")
        head = self.header("The general machine")
        eq = MathTex(r"\binom{n}{k}", r"=", r"\frac{P(n,k)}{k!}",
                     r"=", r"\frac{n!}{k!\,(n-k)!}",
                     color=TEXT_LIGHT).scale(1.25)
        eq.move_to([0, 1.15, 0]); self.fade_in(eq)
        hl = Rectangle(width=eq[2].width + 0.3, height=eq[2].height + 0.3,
                       stroke_color=GOLD, stroke_width=4, fill_opacity=0)
        hl.set_fill(opacity=0)
        hl.move_to(eq[2].get_center())
        hl.set_stroke(opacity=0); self.add(hl)
        self.play_t(hl.animate.set_stroke(opacity=1), run_time=0.65,
                    rate_func=smooth)
        labs = []
        for txt, c, x, y in [("unordered\nselection", PASTEL_GREEN, -4.3, -0.55),
                             ("ordered lists\n÷ listings each", GOLD, 0, -0.55),
                             ("factorial\nform", CYAN, 4.3, -0.55)]:
            lab = self.label(txt, color=c, size=24)
            self.slide_in(lab, [x, y, 0]); labs.append(lab)
        ex = self.label("here · 720 / 3! = 720 / 6 = 120",
                        color=PASTEL_GREEN, size=27)
        self.slide_in(ex, [0, -2.0, 0])
        self.pulse([hl], run_time=1.1)
        self.stage, self.head, self.sign = VGroup(eq, hl, ex, *labs), head, sign
        self.end_beat()

        # B07 STATISTICS divide out invisible swaps
        self.start_beat(beat["B07"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("REPEATED LETTERS")
        head = self.header("Swaps divided out")
        word = "STATISTICS"
        cmap = {"S": PASTEL_BLUE, "T": GOLD, "I": PASTEL_PURPLE,
                "A": PASTEL_GREEN, "C": CORAL}
        tiles = []
        for i, ch in enumerate(word):
            t = self.chip(ch, cmap[ch], w=0.95, h=0.95, size=32)
            t.move_to([-4.95 + 1.1 * i, 2.9, 0]); self.add(t); tiles.append(t)
        self.play_t(LaggedStart(*[t.animate.move_to([-4.95 + 1.1 * i, 1.75, 0])
                    for i, t in enumerate(tiles)], lag_ratio=0.08),
                    run_time=1.6, rate_func=ease_out_bounce)
        counts = self.label("S ×3 · T ×3 · I ×2 · A · C", color=TEXT_MUTED,
                            size=25)
        self.slide_in(counts, [0, 0.8, 0])
        # swap two S tiles invisibly (positions 0 and 5)
        self.play_t(tiles[0].animate.move_to([-4.95 + 1.1 * 5, 2.35, 0]),
                    tiles[5].animate.move_to([-4.95, 1.15, 0]),
                    run_time=0.9, rate_func=ease_in_out_sine)
        self.play_t(tiles[0].animate.move_to([-4.95 + 1.1 * 5, 1.75, 0]),
                    tiles[5].animate.move_to([-4.95, 1.75, 0]),
                    run_time=0.7, rate_func=ease_in_out_sine)
        eq = self.label("10! / (3! 3! 2!) = 3,628,800 / 72 = 50,400",
                        color=PASTEL_GREEN, size=28)
        self.slide_in(eq, [0, -0.55, 0])
        note = self.label("invisible swaps · divided out", color=GOLD, size=24)
        self.slide_in(note, [0, -1.7, 0])
        self.sway(tiles, run_time=1.3)
        self.stage, self.head, self.sign = VGroup(counts, eq, note, *tiles), head, sign
        self.end_beat()

        # B08 symmetry audit of the claim
        self.start_beat(beat["B08"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYMMETRY AUDIT")
        head = self.header("Three of ten serve")
        claim = self.chip("“serve chance 0.4%”", CORAL, w=5.2, h=0.9, size=27)
        place(claim, 0, 2.05)
        ln = cross_out(claim)
        toks = []
        for i in range(10):
            c = PASTEL_GREEN if i < 3 else SURFACE
            tok = self.token("serve" if i < 3 else "", c, r=0.52, size=15)
            if i >= 3:
                tok[0].set_stroke(TEXT_MUTED, 3)
            tok.move_to([-5.4 + 1.2 * i, 2.9, 0]); self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to([-5.4 + 1.2 * i, 0.65, 0])
                    for i, t in enumerate(toks)], lag_ratio=0.08),
                    run_time=1.7, rate_func=ease_out_bounce)
        eq = self.label("3 / 10 = 30% · not 0.4%", color=PASTEL_GREEN, size=30)
        self.slide_in(eq, [0, -0.75, 0])
        seal = self.seal([3.6, -0.75, 0], r=0.38); self.fade_in(seal)
        note = self.label("ordered lists mistaken for committees",
                          color=GOLD, size=24)
        self.slide_in(note, [0, -1.95, 0])
        self.stage, self.head, self.sign = VGroup(claim, ln, eq, seal, note, *toks), head, sign
        self.end_beat()

        # B09 society complement bar (synthetic)
        self.start_beat(beat["B09"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SYNTHETIC TEAM")
        head = self.header("Count the complement")
        toks = []
        for i in range(12):
            senior = i < 2
            tok = self.token("S" if senior else "", GOLD if senior else PASTEL_BLUE,
                             r=0.44, size=18)
            tok.move_to([-5.5 + 1.0 * i, 2.9, 0]); self.add(tok); toks.append(tok)
        self.play_t(LaggedStart(*[t.animate.move_to([-5.5 + 1.0 * i, 1.95, 0])
                    for i, t in enumerate(toks)], lag_ratio=0.06),
                    run_time=1.6, rate_func=ease_out_bounce)
        lab = self.label("12 members · 2 seniors (gold S) · team of 3",
                         color=TEXT_MUTED, size=24)
        self.slide_in(lab, [0, 1.05, 0])
        # complement bar: 120 no senior + 100 with senior = 220
        base_x, bar_y, total_w = -5.5, -0.35, 11.0
        w1 = total_w * 120 / 220
        seg1 = Rectangle(width=0.05, height=0.95, fill_color=CORAL,
                         fill_opacity=0.85, stroke_width=0)
        seg1.move_to([base_x + 0.025, bar_y, 0]); self.add(seg1)
        tgt1 = Rectangle(width=w1, height=0.95, fill_color=CORAL,
                         fill_opacity=0.85, stroke_width=0)
        tgt1.move_to([base_x + w1 / 2, bar_y, 0])
        self.play_t(seg1.animate.become(tgt1), run_time=1.1,
                    rate_func=ease_out_cubic)
        seg2 = Rectangle(width=0.05, height=0.95, fill_color=PASTEL_GREEN,
                         fill_opacity=0.85, stroke_width=0)
        seg2.move_to([base_x + w1 + 0.025, bar_y, 0]); self.add(seg2)
        tgt2 = Rectangle(width=total_w - w1, height=0.95,
                         fill_color=PASTEL_GREEN, fill_opacity=0.85,
                         stroke_width=0)
        tgt2.move_to([base_x + w1 + (total_w - w1) / 2, bar_y, 0])
        self.play_t(seg2.animate.become(tgt2), run_time=1.1,
                    rate_func=ease_out_cubic)
        l1 = self.label("no senior · 120", color=CORAL, size=24)
        place(l1, base_x + w1 / 2, bar_y - 0.85)
        l2 = self.label("a senior included · 100", color=PASTEL_GREEN, size=24)
        place(l2, base_x + w1 + (total_w - w1) / 2, bar_y - 0.85)
        eq = self.label("220 − 120 = 100", color=GOLD, size=28)
        self.slide_in(eq, [0, -2.55, 0])
        self.stage, self.head, self.sign = VGroup(lab, seg1, seg2, l1, l2, eq, *toks), head, sign
        self.end_beat()

        # B10 workflow simulated generic
        self.start_beat(beat["B10"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("SIMULATED GENERIC TOOL")
        head = self.header("Ask for unordered teams")
        chat = self.window("generic chat", -3.55, 0.35, w=6.1, h=4.3, color=CYAN)
        self.fade_in(chat)
        lines1 = self.type_lines(["synthetic file · senior 1/0",
                                  "listing order irrelevant",
                                  "complement + enumerate"],
                                 -6.25, 1.55, size=20)
        console = self.window("generic console", 3.75, 0.35, w=5.9, h=4.3, color=GOLD)
        self.fade_in(console)
        lines2 = self.type_lines(["teams total: 220",
                                  "no senior: 120  included: 100",
                                  "P = 100 / 220 = 0.4545"],
                                 1.15, 1.55, color=PASTEL_GREEN, size=18)
        toks = []
        for txt, c, x in [("ordered · 1320", CORAL, -3.6),
                          ("6× too many", GOLD, 0),
                          ("COMBIN(12,3) = 220", PASTEL_GREEN, 3.9)]:
            ch = self.chip(txt, c, w=3.3, h=0.8, size=23)
            ch.move_to([x, -1.6, 0]); self.add(ch); toks.append(ch)
        self.play_t(LaggedStart(*[t.animate.move_to([t.get_center()[0], -2.55, 0])
                    for t in toks], lag_ratio=0.2),
                    run_time=1.4, rate_func=ease_out_bounce)
        self.stage, self.head, self.sign = VGroup(chat, console, *lines1, *lines2, *toks), head, sign
        self.end_beat()

        # B11 C.R.O.S.S. audit
        self.start_beat(beat["B11"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("AUDIT · C.R.O.S.S.")
        head = self.header("Agreement is not correctness")
        rail = []
        for i, letter in enumerate("CROSS"):
            tok = self.token(letter, [CYAN, PASTEL_BLUE, GOLD, PASTEL_PURPLE,
                                      PASTEL_GREEN][i], r=0.42, size=24)
            tok.move_to([-4.4 + 2.2 * i, 1.85, 0]); tok.set_opacity(0)
            self.add(tok); rail.append(tok)
        self.play_t(LaggedStart(*[t.animate.set_opacity(1) for t in rail],
                    lag_ratio=0.2), run_time=1.6, rate_func=ease_out_bounce)
        fixes = []
        for txt, c, x, y in [("12 rows · 2 seniors", CYAN, -3.4, 0.35),
                             ("220 · 120 recomputed", PASTEL_GREEN, 3.4, 0.35),
                             ("tools agree · object ours", GOLD, -3.4, -0.75),
                             ("uniform · 5/11 · synthetic", PASTEL_PURPLE, 3.4, -0.75)]:
            ch = self.chip(txt, c, w=5.6, h=0.85, size=24)
            ch.move_to([x, y + 1.0, 0]); self.add(ch); fixes.append(ch)
        self.play_t(LaggedStart(*[t.animate.shift(DOWN * 1.0) for t in fixes],
                    lag_ratio=0.15), run_time=1.5, rate_func=ease_out_bounce)
        note = self.label("agreement cannot pick the object",
                          color=TEXT_MUTED, size=24)
        self.slide_in(note, [0, -1.95, 0])
        self.sway(fixes + rail, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(note, *rail, *fixes), head, sign
        self.end_beat()

        # B12 extension unanswered: committee of four
        self.start_beat(beat["B12"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("HARDER · UNANSWERED")
        head = self.header("Committee of four?")
        slots = []
        for i in range(4):
            x = -4.5 + 3.0 * i
            slot = RoundedRectangle(corner_radius=0.2, width=2.4, height=1.9,
                                    fill_color=SURFACE, fill_opacity=0.6,
                                    stroke_color=PASTEL_BLUE, stroke_width=4)
            slot.move_to([x, 2.9, 0]); self.add(slot); slots.append(slot)
        self.play_t(LaggedStart(*[s.animate.move_to([-4.5 + 3.0 * i, 1.15, 0])
                    for i, s in enumerate(slots)], lag_ratio=0.15),
                    run_time=1.6, rate_func=ease_out_bounce)
        toks = []
        for txt, c, x in [("lists per committee ?", GOLD, -3.3),
                          ("same bundle for all ?", PASTEL_PURPLE, 3.3)]:
            ch = self.chip(txt, c, w=5.4, h=0.9, size=26)
            ch.move_to([x, -0.15, 0]); self.add(ch); toks.append(ch)
        self.play_t(LaggedStart(*[t.animate.move_to([t.get_center()[0], -1.25, 0])
                    for t in toks], lag_ratio=0.2),
                    run_time=1.4, rate_func=ease_out_bounce)
        note = self.label("predict first · no answer yet", color=GOLD, size=24)
        self.slide_in(note, [0, -2.7, 0])
        self.sway(slots, run_time=1.5)
        self.stage, self.head, self.sign = VGroup(note, *slots, *toks), head, sign
        self.end_beat()

        # B13 takeaway
        self.start_beat(beat["B13"])
        self.fade_out(self.stage, self.head, self.sign)
        sign = self.signpost("TAKEAWAY")
        head = self.header("Decide the object first")
        toks = drop([("ordered", PASTEL_BLUE, -5.2, 1.55),
                     ("unordered", PASTEL_GREEN, -2.6, 1.55),
                     ("divide", GOLD, 0, 1.55),
                     ("bundle", CORAL, 2.6, 1.55),
                     ("k! listings", CYAN, 5.2, 1.55)], y_from=2.9)
        line1 = self.label("Jobs differ · count ordered lists",
                           color=TEXT_LIGHT, size=27)
        self.slide_in(line1, [0, 0.05, 0])
        line2 = self.label("Membership only · divide by listings inside",
                           color=CYAN, size=27)
        self.slide_in(line2, [0, -0.95, 0])
        rule = Line([-4.6, -1.85, 0], [-4.6, -1.85, 0], color=GOLD,
                    stroke_width=6)
        self.add(rule)
        self.play_t(rule.animate.become(Line([-4.6, -1.85, 0], [4.6, -1.85, 0],
                    color=GOLD, stroke_width=6)), run_time=1.2,
                    rate_func=ease_out_cubic)
        line3 = self.label("Six lists, one committee.", color=GOLD, size=26)
        self.slide_in(line3, [0, -2.55, 0])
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
