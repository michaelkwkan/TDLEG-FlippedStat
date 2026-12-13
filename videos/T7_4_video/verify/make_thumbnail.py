#!/usr/bin/env python3
"""Composed thumbnail for T7_4_video: title + subtitle + B08 chi-square
curves settled (no predict answer, no spoiler) + standard logo strip.
All content wholly above the logo strip. Run after the final build:
.venv/bin/python videos/T7_4_video/verify/make_thumbnail.py"""
import csv, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[3]      # videos/
VDIR = pathlib.Path(__file__).resolve().parent.parent   # T7_4_video/
W, H = 1280, 720
BG = (29, 28, 45)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"

def font(size):
    return ImageFont.truetype(SERIF, size)

def centred(draw, text, y, fnt, fill):
    tw = draw.textlength(text, font=fnt)
    draw.text(((W - tw) / 2, y), text, fill=fill, font=fnt)

beats = {b["beat_id"]: b for b in csv.DictReader(open(VDIR / "beats.csv"))}
b08 = beats["B08"]
t_frame = float(b08["start_s"]) + float(b08["duration_s"]) * 0.72
with tempfile.TemporaryDirectory() as td:
    frame = pathlib.Path(td) / "b08.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t_frame),
                    "-i", str(VDIR / "render" / "final.mp4"),
                    "-frames:v", "1", str(frame)], check=True)
    curves = Image.open(frame).convert("RGB").crop((90, 240, 1190, 495))

canvas = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(canvas)
centred(d, "F l i p p e d S t a t", 24, font(30), (110, 200, 220))
centred(d, "The Denominator Is Random", 64, font(54), (240, 242, 250))
centred(d, "Topic 7.4 · t, chi-square and F distributions", 138, font(31), (170, 175, 200))
curves = curves.resize((900, round(curves.height * 900 / curves.width)))
canvas.paste(curves, ((W - curves.width) // 2, 192))
centred(d, "estimated spread behaves randomly", 192 + curves.height + 12,
        font(29), (240, 205, 130))
strip_h = int(H * 0.16)
strip = Image.new("RGB", (W, strip_h), (247, 250, 252))
logo = Image.open(ROOT / "assets" / "branding" / "logo_lockup_transparent.png")
lg = logo.resize((int(strip_h * 0.8 * logo.width / logo.height), int(strip_h * 0.8)))
strip.paste(lg, ((W - lg.width) // 2, (strip_h - lg.height) // 2), lg)
canvas.paste(strip, (0, H - strip_h))
out = VDIR / "render" / "thumbnail.png"
canvas.save(out)
print(f"thumbnail written: {out} {canvas.size} from B08 at {t_frame:.1f}s")
