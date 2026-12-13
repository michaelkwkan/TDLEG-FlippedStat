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
    r"t:\ \dfrac{\bar X-\mu}{s/\sqrt{n}}",
    r"\chi^2_\nu:\ \sum Z_i^2",
    r"F_{d_1,d_2}:\ \dfrac{U/d_1}{V/d_2}",
    r"T=\dfrac{Z}{\sqrt{V/\nu}}=\dfrac{\bar X-\mu}{s/\sqrt{n}}",
    r"\sum (X_i-\bar X)=0,\quad \nu=n-1",
    r"V=Z_1^2+\cdots+Z_\nu^2\sim\chi^2_\nu",
    r"t=\dfrac{4.8-4.0}{1.6/\sqrt{16}}=2.00",
    r"F=\dfrac{2.56}{0.64}=4.00\ \text{on }(15,15)",
    r"T=\dfrac{\bar X-\mu}{s/\sqrt{n}},\quad \nu=n-1",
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
