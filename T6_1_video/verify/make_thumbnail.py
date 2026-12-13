#!/usr/bin/env python3
"""Composed thumbnail for T6_1_video (QA S2-2 fix).

The generic build grabs a frame at 58% of duration, which lands on the
near-blank B10 signpost transition. Compose instead: title + subtitle,
the B06 balance-beam visual (weights/beam/fulcrum, no E(X) value or
equation, so no spoiler), and the standard logo strip. Run after the
final build: .venv/bin/python videos/T6_1_video/verify/make_thumbnail.py
"""
import pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[3]      # videos/
VDIR = pathlib.Path(__file__).resolve().parent.parent   # T6_1_video/
W, H = 1280, 720
BG = (29, 28, 45)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"

def font(size):
    return ImageFont.truetype(SERIF, size)

def centred(draw, text, y, fnt, fill):
    tw = draw.textlength(text, font=fnt)
    draw.text(((W - tw) / 2, y), text, fill=fill, font=fnt)

with tempfile.TemporaryDirectory() as td:
    frame = pathlib.Path(td) / "b06.png"
    # B06 starts 90.6s; +11.1s = weights settled, beam level, before fade-out
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "101.7",
                    "-i", str(VDIR / "render" / "final.mp4"),
                    "-frames:v", "1", str(frame)], check=True)
    beam = Image.open(frame).convert("RGB").crop((70, 160, 1210, 430))

canvas = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(canvas)
centred(d, "F l i p p e d S t a t", 30, font(30), (110, 200, 220))
centred(d, "Where the Mass Balances", 74, font(62), (240, 242, 250))
centred(d, "Topic 6.1 · Discrete random variables", 156, font(31), (170, 175, 200))
beam = beam.resize((1100, round(beam.height * 1100 / beam.width)))
canvas.paste(beam, ((W - beam.width) // 2, 222))
centred(d, "probability mass as weights", 222 + beam.height + 18,
        font(29), (240, 205, 130))
# standard logo strip (same placement as build_video.py)
strip_h = int(H * 0.16)
strip = Image.new("RGB", (W, strip_h), (247, 250, 252))
logo = Image.open(ROOT / "assets" / "branding" / "logo_lockup_transparent.png")
lg = logo.resize((int(strip_h * 0.8 * logo.width / logo.height), int(strip_h * 0.8)))
strip.paste(lg, ((W - lg.width) // 2, (strip_h - lg.height) // 2), lg)
canvas.paste(strip, (0, H - strip_h))
out = VDIR / "render" / "thumbnail.png"
canvas.save(out)
print(f"thumbnail written: {out} {canvas.size}")
