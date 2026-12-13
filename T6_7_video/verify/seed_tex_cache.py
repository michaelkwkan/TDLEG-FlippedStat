#!/usr/bin/env python3
"""Seed Manim MathTex SVG cache without standalone.cls (absent here).
Typeset each expression with pdflatex in a tight measured box, convert
with pdftocairo (glyph outlines), write <hash>.tex/.svg into
render/media_preview/Tex/. build_video.py seeds media_final from preview.
Free/open-source only.
Usage: PATH=~/workspace/tools/texlive/2026/bin/x86_64-linux:$PATH \
  .venv/bin/python verify/seed_tex_cache.py"""
import pathlib, subprocess, tempfile
from manim.utils.tex import TexTemplate
from manim.utils.tex_file_writing import tex_hash

EXPRESSIONS = [
    r"X\sim\mathrm{Binomial}(1000,0.001),\quad E(X)=1",
    r"P(X\ge4)=1-\sum_{k=0}^{3}\binom{1000}{k}(0.001)^k(0.999)^{1000-k}\approx0.01893",
    r"\dfrac{\mathrm{SE}}{p}\approx0.023",
    r"\hat p=0.01851,\quad \widehat{\mathrm{SE}}\approx0.00043,\quad (0.01767,\ 0.01935)",
    r"\hat p=\dfrac{1851}{100000}=0.01851",
    r"\dfrac{\hat p-p}{\widehat{\mathrm{SE}}}=\dfrac{-0.00042}{0.00043}\approx-0.98",
    r"\hat p\pm1.96\sqrt{\dfrac{\hat p(1-\hat p)}{B}}",
]

DOC = r"""\documentclass{article}
\usepackage{amsmath}\usepackage{amssymb}
\pagestyle{empty}\setlength{\parindent}{0pt}
\setlength{\oddsidemargin}{-1in}\setlength{\evensidemargin}{-1in}
\setlength{\topmargin}{-1in}\setlength{\headheight}{0pt}\setlength{\headsep}{0pt}
\setlength{\topskip}{0pt}
\begin{document}
\setbox0=\hbox{$\displaystyle EXPR$}%
\pdfpagewidth=\dimexpr\wd0+2pt\relax
\pdfpageheight=\dimexpr\ht0+\dp0+2pt\relax
\noindent\hspace*{1pt}\raisebox{-\dp0}{\usebox0}
\end{document}
"""

def main():
    vdir = pathlib.Path(__file__).resolve().parent.parent
    tex_dir = vdir / "render" / "media_preview" / "Tex"
    tex_dir.mkdir(parents=True, exist_ok=True)
    template = TexTemplate()
    for expr in EXPRESSIONS:
        output = template.get_texcode_for_expression_in_env(expr, "align*")
        h = tex_hash(output)
        (tex_dir / f"{h}.tex").write_text(output, encoding="utf-8")
        svg = tex_dir / f"{h}.svg"
        if svg.exists():
            print("cached", expr, h); continue
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td)
            (td / "t.tex").write_text(DOC.replace("EXPR", expr))
            subprocess.run(["pdflatex", "-interaction=nonstopmode", "t.tex"],
                           cwd=td, check=True, capture_output=True)
            subprocess.run(["pdftocairo", "-svg", "t.pdf", "t.svg"],
                           cwd=td, check=True, capture_output=True)
            svg.write_bytes((td / "t.svg").read_bytes())
        print("seeded", expr, h, svg.stat().st_size)

if __name__ == "__main__":
    main()
