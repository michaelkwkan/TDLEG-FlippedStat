#!/usr/bin/env python3
"""Composed thumbnail for T6_5_video: title + subtitle + B04 bell/tail
visual (no tail value, no spoiler) + standard logo strip.
Run after the final build:
.venv/bin/python videos/T6_5_video/verify/make_thumbnail.py"""
import pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[3]      # videos/
VDIR = pathlib.Path(__file__).resolve().parent.parent   # T6_5_video/
W, H = 1280, 720
BG = (29, 28, 45)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"

def font(size):
    return ImageFont.truetype(SERIF, size)

def centred(draw, text, y, fnt, fill):
    tw = draw.textlength(text, font=fnt)
    draw.text(((W - tw) / 2, y), text, fill=fill, font=fnt)

with tempfile.TemporaryDirectory() as td:
    frame = pathlib.Path(td) / "b04.png"
    # B04 starts 55.6s; +11s = bell + shaded tail settled, before fade-out
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "66.6",
                    "-i", str(VDIR / "render" / "final.mp4"),
                    "-frames:v", "1", str(frame)], check=True)
    bell = Image.open(frame).convert("RGB").crop((90, 260, 1190, 545))

canvas = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(canvas)
centred(d, "F l i p p e d S t a t", 26, font(30), (110, 200, 220))
centred(d, "Standardising Is Not Normalising", 68, font(54), (240, 242, 250))
centred(d, "Topic 6.5 · The normal distribution", 142, font(31), (170, 175, 200))
bell = bell.resize((980, round(bell.height * 980 / bell.width)))
canvas.paste(bell, ((W - bell.width) // 2, 196))
centred(d, "probability is shaded area", 196 + bell.height + 14,
        font(29), (240, 205, 130))
strip_h = int(H * 0.16)
strip = Image.new("RGB", (W, strip_h), (247, 250, 252))
logo = Image.open(ROOT / "assets" / "branding" / "logo_lockup_transparent.png")
lg = logo.resize((int(strip_h * 0.8 * logo.width / logo.height), int(strip_h * 0.8)))
strip.paste(lg, ((W - lg.width) // 2, (strip_h - lg.height) // 2), lg)
canvas.paste(strip, (0, H - strip_h))
out = VDIR / "render" / "thumbnail.png"
canvas.save(out)
print(f"thumbnail written: {out} {canvas.size}")
