#!/usr/bin/env python3
"""Seed Manim MathTex SVG cache (standalone.cls absent from workspace TeX Live).

Repair 2026-12-13 (independent QA S2, missing fraction bars B07-B10):
the previous pdftocairo route encoded each fraction bar (vinculum) as a
thin stroked <path fill="none" stroke-width="0.398" transform=...>, which
Manim's SVGMobject drops, so B07/B08/B09/B10 rendered stacked numbers with
no bar. Expressions that happened to be cached from dvisvgm (B03/B04/B05)
rendered correctly because dvisvgm emits the bar as a filled <rect>.
dvisvgm --pdf is unavailable here (Ghostscript 10.02 unsupported), so this
script now compiles with latex (DVI) + dvisvgm --no-fonts --bbox=min for
every expression, always regenerating (never trusting a stale cache), and
seeds BOTH media_preview/Tex and media_final/Tex (build_video.py only
copies preview->final when the final file is absent, so a stale final
cache would otherwise survive). Asserts a <rect> bar in every SVG whose
expression contains \\frac/\\dfrac.
Usage: .venv/bin/python verify/seed_tex_cache.py"""
import pathlib, subprocess, tempfile
from manim.utils.tex import TexTemplate
from manim.utils.tex_file_writing import tex_hash

EXPRESSIONS = [
    r"P(>3\mid\mathrm{even})=", r"\frac{2}{3}\approx0.67",
    "A", "B", r"A\cap B", r"P(A\mid B)=", r"\dfrac{P(A\cap B)}{P(B)}",
    r"P(A\cap B)=", r"P(B)", r"P(A\mid B)",
    r"\frac{4}{52}", r"\times\frac{3}{51}", r"=\frac{1}{221}\approx0.0045",
    r"\frac{0.80}{0.64}=1.25", r"=\frac{0.625}{0.50}",
    r"\frac{20}{56}+\frac{15}{56}", r"=\frac{5}{8}=0.625",
    r"0.60(0.15)+0.40(0.30)", r"=0.21=\frac{42}{200}",
    r"P(\mathrm{fault}\mid\mathrm{alarm})=",
    r"\frac{9}{108}=\frac{1}{12}\approx0.083",
]

DOC = r"""\documentclass{article}
\usepackage{amsmath}\usepackage{amssymb}
\pagestyle{empty}\setlength{\parindent}{0pt}
\setlength{\oddsidemargin}{-1in}\setlength{\evensidemargin}{-1in}
\setlength{\topmargin}{-1in}\setlength{\headheight}{0pt}\setlength{\headsep}{0pt}
\setlength{\topskip}{0pt}
\begin{document}
\noindent$\displaystyle EXPR$
\end{document}
"""

def main():
    vdir = pathlib.Path(__file__).resolve().parent.parent
    tex_dirs = [vdir / "render" / f"media_{q}" / "Tex"
                for q in ("preview", "final")]
    for d in tex_dirs:
        d.mkdir(parents=True, exist_ok=True)
    template = TexTemplate()
    for expr in EXPRESSIONS:
        output = template.get_texcode_for_expression_in_env(expr, "align*")
        h = tex_hash(output)
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td)
            (td / "t.tex").write_text(DOC.replace("EXPR", expr))
            subprocess.run(["latex", "-interaction=nonstopmode", "t.tex"],
                           cwd=td, check=True, capture_output=True)
            subprocess.run(["dvisvgm", "--no-fonts", "--bbox=min",
                            "--verbosity=0", "--output=t.svg", "t.dvi"],
                           cwd=td, check=True, capture_output=True)
            svg_bytes = (td / "t.svg").read_bytes()
        if r"\frac" in expr or r"\dfrac" in expr:
            n_bars = svg_bytes.count(b"<rect")
            assert n_bars >= expr.count("frac"), \
                f"fraction bar missing in seeded SVG for {expr}: {n_bars} rects"
        for d in tex_dirs:
            (d / f"{h}.tex").write_text(output, encoding="utf-8")
            (d / f"{h}.svg").write_bytes(svg_bytes)
        print("seeded", expr, h, len(svg_bytes),
              "bars", svg_bytes.count(b"<rect"))

if __name__ == "__main__":
    main()
