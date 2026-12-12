import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import *
from manim.utils.rate_functions import (ease_in_cubic, ease_in_out_sine, ease_in_quad,
    ease_in_sine, ease_out_bounce, ease_out_cubic, ease_out_sine, smooth)
from fs_manim import (FSVideo, SLATE, SURFACE, TEXT_LIGHT, TEXT_MUTED, INK_DARK,
                      CYAN, CORAL, GOLD, PASTEL_GREEN, PASTEL_PURPLE, PASTEL_BLUE)
# Pilot v4 (Kan defect list 2026-12-12): decluttered acts, serif typography,
# game hook, expanded variance, title + credits scenes, no website link.
SERIF = "Latin Modern Roman"
POP_Y = 2.45
STAGE_Y = 1.05
BASE_Y = -2.35
ROOT = pathlib.Path(__file__).resolve().parents[3]

def X(v):
    return (v - 5) * 1.55

def fmt(v):
    return str(int(v)) if float(v) == int(v) else str(v)

class T1_2_video(FSVideo):
    VIDEO_DIR = str(pathlib.Path(__file__).resolve().parent.parent)
    CANVAS = SLATE
    TIME_SCALES = {"B01":1.27,"B02":1.17,"B03":1.21,"B04":1.45,"B05":1.38,"B06":1.08,
                   "B07":1.0,"B07M":1.27,"B08":1.45,"B09":1.26,"B10":1.45,"B11":0.88,
                   "B12":1.45,"B13":1.45}

    # --- serif typography (defect 3) ---
    def label(self, text, color=TEXT_LIGHT, size=30, weight=NORMAL):
        return Text(text, font=SERIF, color=color, weight=weight).scale(size / 44)

    def math(self, tex, color=TEXT_LIGHT, scale=0.85):
        m = MathTex(tex, color=color)
        return m.scale(scale)

    def token(self, value, color, radius=0.38):
        c = Circle(radius=radius, fill_color=color, fill_opacity=1,
                   stroke_color=SLATE, stroke_width=3)
        t = Text(fmt(value) if not isinstance(value, str) else value,
                 font=SERIF, color=INK_DARK).scale(0.72)
        return VGroup(c, t)

    def arc_to(self, mob, target, angle=0.45):
        path = ArcBetweenPoints(mob.get_center(), np.array(target, dtype=float), angle=angle)
        return MoveAlongPath(mob, path)

    def slide_in(self, mob, target, run_time=0.9):
        start_x = -7.11 + mob.width / 2 + 0.35  # entrance starts inside frame (QA S2)
        mob.move_to([min(start_x, target[0]), target[1], 0])
        self.play_t(mob.animate.move_to(target), run_time=run_time, rate_func=ease_out_cubic)

    def slide_out(self, mob, run_time=0.7):
        self.play_t(mob.animate.shift(RIGHT * 8.5), run_time=run_time, rate_func=ease_in_cubic)
        self.remove(mob)

    def fade_out(self, *mobs, run_time=0.8):
        if mobs:
            self.play_t(*[m.animate.set_opacity(0) for m in mobs],
                        run_time=run_time, rate_func=smooth)
            self.remove(*mobs)

    def hop(self, mobs, run_time=0.45, height=0.22):
        for m in mobs:
            self.play_t(m.animate.shift(UP * height), run_time=run_time / 2, rate_func=ease_out_sine)
            self.play_t(m.animate.shift(DOWN * height), run_time=run_time / 2, rate_func=ease_in_sine)

    def logo_plate(self, width=8.6):
        # Manim 0.19 ImageMobject is broken with installed Pillow; build_video.py
        # overlays the official logo PNG onto this light plate in post (ffmpeg).
        plate = RoundedRectangle(corner_radius=0.42, width=width + 0.55,
                                 height=width * 329 / 2217 + 0.42, fill_color="#e9ebf5",
                                 fill_opacity=0.94, stroke_width=0)
        return VGroup(plate)

    def draw_pair(self, pair, mean, extract=1.5, travel=2.4, drop=1.5):
        a, b = pair
        claw_parts = [Line([X(a) - 0.38, 3.18, 0], [X(b) + 0.38, 3.18, 0],
                           color=CYAN, stroke_width=5),
                      Line([(X(a) + X(b)) / 2, 3.18, 0], [(X(a) + X(b)) / 2, 3.5, 0],
                           color=CYAN, stroke_width=4)]
        for val in pair:
            claw_parts.append(Line([X(val) - 0.34, 3.18, 0], [X(val) - 0.42, POP_Y + 0.42, 0],
                                   color=CYAN, stroke_width=4))
            claw_parts.append(Line([X(val) + 0.34, 3.18, 0], [X(val) + 0.42, POP_Y + 0.42, 0],
                                   color=CYAN, stroke_width=4))
        claw = VGroup(*claw_parts)
        claw.shift(UP * 0.45); self.add(claw)
        self.play_t(claw.animate.shift(DOWN * 0.45), run_time=0.45, rate_func=ease_in_out_sine)
        copies = [self.token(a, PASTEL_PURPLE), self.token(b, PASTEL_PURPLE)]
        for cp, val in zip(copies, pair):
            cp.move_to([X(val), POP_Y, 0]); self.add(cp)
        self.play_t(*[self.pop_tokens[v].animate.set_opacity(0.32) for v in pair],
                    claw.animate.shift(UP * 0.45),
                    self.arc_to(copies[0], [X(a), STAGE_Y, 0], angle=0.5),
                    self.arc_to(copies[1], [X(b), STAGE_Y, 0], angle=-0.5),
                    run_time=extract, rate_func=ease_in_out_sine)
        self.remove(claw)
        self.play_t(self.arc_to(copies[0], [X(mean) - 0.34, STAGE_Y, 0], angle=0.35),
                    self.arc_to(copies[1], [X(mean) + 0.34, STAGE_Y, 0], angle=-0.35),
                    run_time=travel, rate_func=ease_in_out_sine)
        fused = self.token(mean, PASTEL_GREEN if mean == self.values["mu"] else CORAL, radius=0.36)
        fused.move_to([X(mean), STAGE_Y, 0])
        self.play_t(copies[0].animate.move_to([X(mean), STAGE_Y, 0]),
                    copies[1].animate.move_to([X(mean), STAGE_Y, 0]),
                    run_time=0.4, rate_func=ease_in_sine)
        self.play_t(ReplacementTransform(VGroup(*copies), fused),
                    run_time=0.45, rate_func=smooth)
        level = self.stack.get(mean, 0)
        slot = np.array([X(mean), BASE_Y + 0.37 + level * 0.74, 0], dtype=float)
        self.stack[mean] = level + 1
        self.play_t(fused.animate.move_to(slot), run_time=drop, rate_func=ease_in_quad)
        self.hop([fused], run_time=0.32, height=0.12)
        self.play_t(*[self.pop_tokens[v].animate.set_opacity(1) for v in pair],
                    run_time=0.3, rate_func=smooth)
        self.fused.append((pair, mean, fused, slot))
        return fused

    def construct(self):
        v = self.values
        self.stack = {}
        self.fused = []
        beat = {b["beat_id"]: i for i, b in enumerate(self.beats)}

        # ---------- B00 title scene (fades out completely) ----------
        self.start_beat(beat["B00"])
        brand = self.label("F l i p p e d S t a t", color=CYAN, size=30)
        brand.move_to([0, 2.55, 0])
        title = self.label("Why the Sample Mean Misses", color=TEXT_LIGHT, size=54)
        title.move_to([0, 1.55, 0])
        topic = self.label("Topic 1.2", color=TEXT_MUTED, size=30)
        topic.move_to([0, 0.75, 0])
        logo = self.logo_plate(8.2)
        logo.move_to([0, -1.15, 0])
        for m in (brand, title, topic):
            m.set_opacity(0); self.add(m)
        logo.set_opacity(0); self.add(logo)
        self.play_t(brand.animate.set_opacity(1), title.animate.set_opacity(1),
                    run_time=1.1, rate_func=smooth)
        self.play_t(topic.animate.set_opacity(1), logo.animate.set_opacity(1),
                    run_time=1.0, rate_func=smooth)
        self.wait_t(0.9)
        self.fade_out(brand, title, topic, logo, run_time=0.9)
        self.end_beat()

        # ---------- B01 game hook, no notation ----------
        self.start_beat(beat["B01"])
        urn = RoundedRectangle(corner_radius=0.4, width=11.4, height=2.0,
                               fill_color=SURFACE, fill_opacity=0.5,
                               stroke_color=CYAN, stroke_width=3)
        urn.move_to([0, 1.15, 0])
        urn.set_opacity(0); self.add(urn)
        self.play_t(urn.animate.set_opacity(0.5), run_time=1.1, rate_func=smooth)
        self.pop_tokens = {}
        drops = []
        for val in v["population"]:
            tok = self.token(val, PASTEL_BLUE, radius=0.46)
            tok.move_to([X(val), 3.35, 0])
            self.pop_tokens[val] = tok
            drops.append(tok.animate.move_to([X(val), 1.15, 0]))
        self.play_t(LaggedStart(*drops, lag_ratio=0.24), run_time=3.2, rate_func=ease_out_bounce)
        centre = DashedLine([X(v["mu"]), 2.35, 0], [X(v["mu"]), -0.15, 0],
                            color=GOLD, stroke_width=4, dash_length=0.16)
        self.play_t(Create(centre), run_time=1.6, rate_func=smooth)
        centre_lab = self.label("centre: 5", color=GOLD, size=30)
        self.slide_in(centre_lab, [1.15, 2.55, 0], run_time=0.9)
        target = VGroup(*[Circle(radius=r, color=GOLD, stroke_width=3) for r in (0.34, 0.22, 0.1)])
        target.move_to([-3.55, -1.15, 0]); target.set_opacity(0); self.add(target)
        question = self.label("Land exactly there — how often?", color=TEXT_LIGHT, size=38)
        self.slide_in(question, [0.35, -1.15, 0], run_time=1.2)
        self.play_t(target.animate.set_opacity(1), run_time=0.7, rate_func=smooth)
        self.hop([self.pop_tokens[val] for val in v["population"]], run_time=0.6, height=0.18)
        self.play_t(question.animate.shift(UP * 0.14), run_time=1.4, rate_func=ease_in_out_sine)
        self.play_t(question.animate.shift(DOWN * 0.14), run_time=1.4, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B02 predict, clean stage ----------
        self.start_beat(beat["B02"])
        self.play_t(urn.animate.set_opacity(0.25), centre.animate.set_opacity(0.3),
                    centre_lab.animate.set_opacity(0.3),
                    *[t.animate.set_opacity(0.45) for t in self.pop_tokens.values()],
                    run_time=1.0, rate_func=smooth)
        self.slide_out(question, run_time=0.7)
        self.fade_out(target, run_time=0.5)
        card_q = self.label("Exact hit: often, sometimes, or almost never?",
                            color=TEXT_LIGHT, size=36)
        card_p = self.label("Pause. Guess first.", color=GOLD, size=32)
        card = VGroup(card_q, card_p)
        card_q.move_to([0, -0.55, 0]); card_p.move_to([0, -1.45, 0])
        card.shift(DOWN * 2.2)
        self.play_t(card.animate.shift(UP * 2.2), run_time=1.6, rate_func=ease_out_cubic)
        q_tok = self.token("?", GOLD, radius=0.36)
        q_tok.move_to([-2.6, -2.55, 0]); self.add(q_tok)
        self.play_t(self.arc_to(q_tok, [0, -2.55, 0], angle=-0.5),
                    run_time=3.4, rate_func=ease_in_out_sine)
        self.play_t(self.arc_to(q_tok, [2.6, -2.55, 0], angle=-0.5),
                    run_time=3.4, rate_func=ease_in_out_sine)
        self.predict_card, self.predict_tok = card, q_tok
        self.end_beat()

        # ---------- B03 first draw; urn to top strip, bins rise ----------
        self.start_beat(beat["B03"])
        self.fade_out(self.predict_card, self.predict_tok, centre_lab, run_time=0.7)
        moves = [urn.animate.stretch_to_fit_height(1.55).move_to([0, POP_Y, 0]),
                 centre.animate.put_start_and_end_on([X(v["mu"]), 3.3, 0], [X(v["mu"]), BASE_Y, 0])]
        for val in v["population"]:
            moves.append(self.pop_tokens[val].animate.scale(0.82).move_to([X(val), POP_Y, 0]))
        self.play_t(*moves, run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(urn.animate.set_opacity(0.5), centre.animate.set_opacity(1),
                    *[t.animate.set_opacity(1) for t in self.pop_tokens.values()],
                    run_time=0.5, rate_func=smooth)
        bins = VGroup()
        for m in sorted(set(v["means_sorted"])):
            rect = Rectangle(width=1.15, height=1.7, fill_color=SURFACE, fill_opacity=0.55,
                             stroke_color=TEXT_MUTED, stroke_width=2)
            rect.move_to([X(m), BASE_Y + 0.85, 0])
            tick = self.math(fmt(m), color=TEXT_LIGHT, scale=0.75)
            tick.move_to([X(m), BASE_Y - 0.34, 0])
            bins.add(VGroup(rect, tick))
        base = Line([X(2.4), BASE_Y, 0], [X(7.6), BASE_Y, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(base), run_time=0.7, rate_func=smooth)
        rises = []
        for grp in bins:
            target = grp.get_center().copy(); grp.shift(DOWN * 1.5)
            rises.append(grp.animate.move_to(target))
        self.play_t(LaggedStart(*rises, lag_ratio=0.14), run_time=1.5, rate_func=ease_out_cubic)
        self.urn, self.centre, self.bins, self.base = urn, centre, bins, base
        scheme = self.label("sample of 2 · without replacement", color=TEXT_MUTED, size=24)
        scheme.move_to([-3.75, 3.62, 0]); scheme.set_opacity(0); self.add(scheme)
        self.play_t(scheme.animate.set_opacity(1), run_time=0.8, rate_func=smooth)
        self.scheme = scheme
        pairs, means = v["draw_pairs"], v["draw_means"]
        self.draw_pair(pairs[0], means[0], extract=1.5, travel=2.7, drop=1.5)
        self.end_beat()

        self.start_beat(beat["B04"])
        self.hop([self.pop_tokens[pairs[1][0]], self.pop_tokens[pairs[1][1]]], run_time=0.65)
        self.draw_pair(pairs[1], means[1], extract=1.5, travel=2.6, drop=1.5)
        self.end_beat()
        self.start_beat(beat["B05"])
        self.hop([self.pop_tokens[pairs[2][0]], self.pop_tokens[pairs[2][1]]], run_time=0.65)
        self.draw_pair(pairs[2], means[2], extract=1.5, travel=2.6, drop=1.5)
        self.end_beat()
        self.start_beat(beat["B06"])
        for i in (3, 4, 5):
            self.draw_pair(pairs[i], means[i], extract=0.7, travel=1.15, drop=0.8)
        self.end_beat()

        # ---------- B07 count; urn clears ----------
        self.start_beat(beat["B07"])
        self.fade_out(self.urn, self.scheme, *self.pop_tokens.values(), run_time=1.1)
        ordered = sorted(self.fused, key=lambda e: e[1])
        self.hop([e[2] for e in ordered], run_time=0.85, height=0.24)
        rings = VGroup()
        for pair, mean, tok, slot in self.fused:
            if mean == v["mu"]:
                ring = Circle(radius=0.5, color=PASTEL_GREEN, stroke_width=4)
                ring.move_to(tok.get_center()); rings.add(ring)
        self.play_t(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3),
                    run_time=1.7, rate_func=smooth)
        count_lab = self.math(r"2\ \text{of}\ 6\ \text{on centre}", color=PASTEL_GREEN, scale=0.95)
        self.slide_in(count_lab, [0, 1.85, 0], run_time=1.1)
        self.hop([e[2] for e in ordered if e[1] != v["mu"]], run_time=0.75, height=0.18)
        self.play_t(rings.animate.scale(1.15), run_time=1.1, rate_func=ease_in_out_sine)
        self.play_t(rings.animate.scale(1 / 1.15), run_time=1.1, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B07M rain; histogram owns stage ----------
        self.start_beat(beat["B07M"])
        self.fade_out(count_lab, rings, run_time=0.8)
        rain_lab = self.label("1,000 draws, reset each time", color=CYAN, size=34)
        self.slide_in(rain_lab, [0, 2.9, 0], run_time=1.0)
        self.play_t(self.centre.animate.put_start_and_end_on(
            [X(v["mu"]), 1.85, 0], [X(v["mu"]), BASE_Y, 0]), run_time=0.8, rate_func=smooth)
        self.fade_out(rain_lab, run_time=0.7)  # clear before rain falls (QA S2)
        import random as _random
        dots = []
        for mean, count in zip(v["mc_means"], v["mc_counts"]):
            cols = 16
            for k in range(count):
                col, row = k % cols, k // cols
                dot = Dot(radius=0.032, color=PASTEL_GREEN if mean == v["mu"] else CYAN,
                          fill_opacity=0.62)
                dot.move_to([X(mean) - 0.52 + col * 0.07, BASE_Y + 0.10 + row * 0.07, 0])
                dots.append(dot)
        _random.Random(v["mc_seed"]).shuffle(dots)
        self.rain_dots = VGroup(*dots)
        waves = [VGroup(*dots[i::16]) for i in range(16)]
        for wave in waves:
            wave.shift(UP * 4.6); self.add(wave)
        self.play_t(self.camera.frame.animate.scale(0.96), run_time=1.4, rate_func=ease_in_out_sine)
        for wave in waves:
            self.play_t(wave.animate.shift(DOWN * 4.6), run_time=0.66, rate_func=ease_in_quad)
        self.mc_labels = VGroup()
        for mean, count in zip(v["mc_means"], v["mc_counts"]):
            lab = self.math(str(count), color=PASTEL_GREEN if mean == v["mu"] else CYAN, scale=0.85)
            lab.move_to([X(mean), BASE_Y + 2.05, 0])
            self.mc_labels.add(lab)
        for lab in self.mc_labels:
            lab.shift(DOWN * 0.35)
        self.play_t(LaggedStart(*[l.animate.shift(UP * 0.35) for l in self.mc_labels],
                                lag_ratio=0.2),
                    run_time=1.4, rate_func=ease_out_cubic)
        self.bring_to_front(*[e[2] for e in self.fused], self.mc_labels)
        self.play_t(self.camera.frame.animate.scale(1 / 0.96), run_time=1.6, rate_func=ease_in_out_sine)
        self.end_beat()

        # ---------- B08 balance; stage cleared ----------
        self.start_beat(beat["B08"])
        self.fade_out(self.rain_dots, self.mc_labels, self.bins, self.base,
                      self.centre, run_time=1.1)
        beam = Line([-4.3, 0.1, 0], [4.3, 0.1, 0], color=TEXT_LIGHT, stroke_width=6)
        pivot = Triangle(fill_color=GOLD, fill_opacity=1, stroke_color=GOLD).scale(0.4)
        pivot.move_to([X(v["mu"]), -0.35, 0])
        beam.shift(DOWN * 2.2); pivot.shift(DOWN * 2.2)
        self.play_t(beam.animate.shift(UP * 2.2), pivot.animate.shift(UP * 2.2),
                    run_time=1.5, rate_func=ease_out_cubic)
        centre_seen = 0; lifts = []
        for pair, mean, tok, slot in self.fused:
            x = X(mean)
            if mean == v["mu"]:
                x += -0.4 if centre_seen == 0 else 0.4
                centre_seen += 1
            lifts.append(self.arc_to(tok, [x, 0.53, 0], angle=0.3 if x < slot[0] else -0.3))
        self.play_t(LaggedStart(*lifts, lag_ratio=0.14), run_time=3.4, rate_func=ease_in_out_sine)
        beam_group = VGroup(beam, *[e[2] for e in self.fused])
        pivot_point = np.array([X(v["mu"]), 0.1, 0], dtype=float)
        self.play_t(Rotate(beam_group, angle=-0.05, about_point=pivot_point),
                    run_time=1.8, rate_func=ease_in_out_sine)
        self.play_t(Rotate(beam_group, angle=0.10, about_point=pivot_point),
                    run_time=2.3, rate_func=ease_in_out_sine)
        self.play_t(Rotate(beam_group, angle=-0.05, about_point=pivot_point),
                    run_time=2.1, rate_func=ease_out_sine)
        means_lab = self.math(r"\text{six sample means }\bar{x}", color=CYAN, scale=0.9)
        self.slide_in(means_lab, [0, 2.85, 0], run_time=0.9)
        self.means_lab = means_lab
        formula = self.math(r"\frac{3+4+5+5+6+7}{6}=\frac{30}{6}=5=\mu",
                            color=TEXT_LIGHT, scale=1.0)
        self.slide_in(formula, [0, 1.9, 0], run_time=1.1)
        self.beam, self.pivot, self.formula = beam, pivot, formula
        self.end_beat()

        # ---------- B09 equal appearances ----------
        self.start_beat(beat["B09"])
        self.fade_out(self.formula, self.means_lab, run_time=0.7)
        appear_lab = self.label("each value appears three times", color=TEXT_LIGHT, size=34)
        self.slide_in(appear_lab, [0, 3.2, 0], run_time=1.0)
        small = {}
        for val in v["population"]:
            tok = self.token(val, PASTEL_BLUE, radius=0.3)
            tok.move_to([X(val), 1.6, 0]); tok.set_opacity(0); self.add(tok)
            small[val] = tok
        self.play_t(*[t.animate.set_opacity(1).move_to([X(val), 1.6, 0])
                      for val, t in small.items()],
                    run_time=1.4, rate_func=ease_out_cubic)
        for val in v["population"]:
            self.hop([small[val]], run_time=0.6, height=0.24)
            containing = [tok for pair, mean, tok, slot in self.fused if val in pair]
            self.hop(containing, run_time=0.55, height=0.2)
        self.small_pop = small
        self.appear_lab = appear_lab
        self.end_beat()

        # ---------- B10 distances grow into squares ----------
        self.start_beat(beat["B10"])
        self.fade_out(self.appear_lab, self.beam, self.pivot, *self.small_pop.values(),
                      run_time=1.0)
        # six means on a clean line
        targets = []
        seen = 0
        for pair, mean, tok, slot in sorted(self.fused, key=lambda e: e[1]):
            x = X(mean)
            if mean == v["mu"]:
                x += -0.42 if seen == 0 else 0.42
                seen += 1
            targets.append((tok, mean, x))
        line = Line([X(2.3), -1.15, 0], [X(7.7), -1.15, 0], color=TEXT_LIGHT, stroke_width=4)
        self.play_t(Create(line), run_time=0.9, rate_func=smooth)
        self.play_t(LaggedStart(*[self.arc_to(tok, [x, -1.15, 0], angle=0.3)
                                  for tok, mean, x in targets], lag_ratio=0.13),
                    run_time=3.0, rate_func=ease_in_out_sine)
        centre2 = DashedLine([X(v["mu"]), 2.9, 0], [X(v["mu"]), -1.7, 0],
                             color=GOLD, stroke_width=4, dash_length=0.16)
        self.play_t(Create(centre2), run_time=1.2, rate_func=smooth)
        var_lab = self.math(r"\text{variance of the sample means }\bar{x}", color=CYAN, scale=0.9)
        self.slide_in(var_lab, [-2.6, 3.35, 0], run_time=0.9)
        self.var_lab = var_lab
        mu_lab = self.math(r"\mu=5", color=GOLD, scale=0.9)
        self.slide_in(mu_lab, [0.85, 2.95, 0], run_time=0.8)
        squares = VGroup(); segs = VGroup()
        for (tok, mean, x), dist, sq in zip(targets, v["miss_distances"], v["squared_distances"]):
            seg = Line([x, -0.55, 0], [X(v["mu"]), -0.55, 0], color=CORAL, stroke_width=4)
            segs.add(seg)
        self.play_t(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.16),
                    run_time=2.8, rate_func=smooth)
        for (tok, mean, x), dist, sq in zip(targets, v["miss_distances"], v["squared_distances"]):
            if dist == 0:
                sq_mob = Dot(radius=0.07, color=CORAL).move_to([x, 0.45, 0])
                area_lab = self.math("0", color=CORAL, scale=0.7)
                area_lab.move_to([x, 0.92, 0])
            else:
                side = dist * 0.5
                sq_mob = Square(side_length=side, fill_color=CORAL, fill_opacity=0.35,
                                stroke_color=CORAL, stroke_width=3)
                sq_mob.move_to([x, 0.45, 0])
                area_lab = self.math(fmt(sq), color=CORAL, scale=0.8)
                area_lab.move_to(sq_mob.get_center())
            squares.add(VGroup(sq_mob, area_lab))
        grows = []
        for grp in squares:
            target = grp.copy()
            grp.scale(0.05).move_to([grp.get_center()[0], -0.55, 0])
            grows.append(grp.animate.scale(20).move_to(target.get_center()))
        self.play_t(LaggedStart(*grows, lag_ratio=0.18), run_time=4.2, rate_func=ease_out_cubic)
        self.hop([t for t, m, x in targets], run_time=0.6, height=0.16)
        self.var_stage = VGroup(line, centre2, mu_lab, var_lab, segs, squares,
                                *[t for t, m, x in targets])
        self.end_beat()

        # ---------- B11 average the areas, square root ----------
        self.start_beat(beat["B11"])
        pair_lab = self.math(r"(4+4)+(1+1)=8+2=10", color=CYAN, scale=0.9)
        pair_lab.move_to([0, -1.98, 0]); pair_lab.set_opacity(0); self.add(pair_lab)
        self.play_t(pair_lab.animate.set_opacity(1), run_time=1.2, rate_func=smooth)
        self.hop([e[2] for e in self.fused], run_time=0.6, height=0.15)
        self.fade_out(pair_lab, run_time=0.7)
        f1 = self.math(r"\mathrm{Var}(\bar{x})=\frac{4+1+0+0+1+4}{6}", color=TEXT_LIGHT, scale=1.0)
        f1.move_to([-1.85, -2.5, 0]); f1.set_opacity(0); self.add(f1)
        self.play_t(f1.animate.set_opacity(1).move_to([-1.85, -2.15, 0]), run_time=1.4, rate_func=ease_out_cubic)
        f2 = self.math(r"=\frac{10}{6}\approx1.67", color=GOLD, scale=1.0)
        f2.move_to([3.35, -2.5, 0]); f2.set_opacity(0); self.add(f2)
        self.play_t(f2.animate.set_opacity(1).move_to([3.35, -2.15, 0]), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(self.var_stage.animate.shift(UP * 0.35), run_time=1.6,
                    rate_func=ease_in_out_sine)
        self.hop([e[2] for e in self.fused], run_time=0.65, height=0.18)
        self.play_t(self.var_stage.animate.shift(DOWN * 0.18), run_time=1.8,
                    rate_func=ease_in_out_sine)
        self.play_t(self.var_stage.animate.shift(UP * 0.18), run_time=1.8,
                    rate_func=ease_in_out_sine)
        self.play_t(f1.animate.scale(1.08), f2.animate.scale(1.08), run_time=1.6,
                    rate_func=ease_in_out_sine)
        self.play_t(f1.animate.scale(1 / 1.08), f2.animate.scale(1 / 1.08), run_time=1.6,
                    rate_func=ease_in_out_sine)
        self.hop([e[2] for e in self.fused], run_time=0.65, height=0.18)
        f3 = self.math(r"\mathrm{SD}=\sqrt{1.67}\approx1.29", color=PASTEL_GREEN, scale=1.05)
        f3.move_to([0, -3.35, 0]); f3.set_opacity(0); self.add(f3)
        self.play_t(f3.animate.set_opacity(1).move_to([0, -3.05, 0]), run_time=1.4, rate_func=ease_out_cubic)
        self.play_t(f3.animate.scale(1.12), run_time=1.3, rate_func=ease_in_out_sine)
        self.play_t(f3.animate.scale(1 / 1.12), run_time=1.3, rate_func=ease_in_out_sine)
        self.var_formulas = VGroup(f1, f2, f3)
        self.end_beat()

        # ---------- B12 draw-three challenge ----------
        self.start_beat(beat["B12"])
        self.fade_out(self.var_stage, self.var_formulas, run_time=1.0)
        slots = VGroup()
        for i in range(3):
            ring = DashedVMobject(Circle(radius=0.44, color=PASTEL_PURPLE, stroke_width=4),
                                  num_dashes=18)
            ring.move_to([-1.8 + 1.8 * i, 0.1, 0])
            slots.add(ring)
        targets2 = [s.get_center().copy() for s in slots]
        for s in slots:
            s.shift(DOWN * 2.6)
        self.play_t(LaggedStart(*[s.animate.move_to(t) for s, t in zip(slots, targets2)],
                                lag_ratio=0.2),
                    run_time=2.0, rate_func=ease_out_cubic)
        variant_q = self.label("Draw three: exact hit, how often?",
                               color=TEXT_LIGHT, size=38)
        self.slide_in(variant_q, [0, 1.35, 0], run_time=1.0)
        q_toks = VGroup()
        for tx in (-1.8, 0, 1.8):
            qt = self.token("?", GOLD, radius=0.36)
            qt.move_to([tx, 2.6, 0]); q_toks.add(qt)
        self.add(q_toks)
        self.play_t(*[qt.animate.move_to([tx, 0.1, 0]) for qt, tx in zip(q_toks, (-1.8, 0, 1.8))],
                    run_time=2.2, rate_func=ease_out_bounce)
        self.hop(list(q_toks), run_time=0.7, height=0.2)
        self.play_t(q_toks.animate.shift(UP * 0.15), run_time=1.6, rate_func=ease_in_out_sine)
        self.play_t(q_toks.animate.shift(DOWN * 0.15), run_time=1.6, rate_func=ease_in_out_sine)
        self.slots, self.q2, self.variant_q = slots, q_toks, variant_q
        self.end_beat()

        # ---------- B13 takeaway, no link ----------
        self.start_beat(beat["B13"])
        self.fade_out(self.variant_q, self.slots, self.q2, run_time=1.0)
        take = self.label("Centred right, yet usually misses.",
                          color=TEXT_LIGHT, size=44)
        self.slide_in(take, [0, 0.75, 0], run_time=1.3)
        sub = self.label("That wobble is sampling variability.",
                         color=TEXT_MUTED, size=34)
        self.slide_in(sub, [0, -0.15, 0], run_time=1.2)
        rule = Line([-2.6, 0.28, 0], [2.6, 0.28, 0], color=GOLD, stroke_width=3)
        self.play_t(Create(rule), run_time=1.4, rate_func=smooth)
        self.play_t(take.animate.shift(UP * 0.12), sub.animate.shift(UP * 0.12),
                    rule.animate.shift(UP * 0.12), run_time=1.8, rate_func=ease_in_out_sine)
        self.play_t(take.animate.shift(DOWN * 0.12), sub.animate.shift(DOWN * 0.12),
                    rule.animate.shift(DOWN * 0.12), run_time=1.8, rate_func=ease_in_out_sine)
        self.takeaway = VGroup(take, sub, rule)
        self.end_beat()

        # ---------- B14 credits ----------
        self.start_beat(beat["B14"])
        self.fade_out(self.takeaway, run_time=0.65)
        logo = self.logo_plate(8.6)
        logo.move_to([0, 1.35, 0])
        credit1 = self.label("FlippedStat", color=CYAN, size=40)
        credit1.move_to([0, -0.35, 0])
        credit2 = self.label("by the Department of Statistics and Data Science",
                             color=TEXT_LIGHT, size=32)
        credit2.move_to([0, -1.15, 0])
        credit3 = self.label("The Chinese University of Hong Kong",
                             color=TEXT_MUTED, size=32)
        credit3.move_to([0, -1.85, 0])
        logo.set_opacity(0); self.add(logo)
        self.play_t(logo.animate.set_opacity(1), run_time=0.85, rate_func=smooth)
        self.slide_in(credit1, [0, -0.35, 0], run_time=0.65)
        self.slide_in(credit2, [0, -1.15, 0], run_time=0.65)
        self.slide_in(credit3, [0, -1.85, 0], run_time=0.65)
        self.wait_t(1.1)
        self.end_beat()
