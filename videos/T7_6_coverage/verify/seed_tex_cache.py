#!/usr/bin/env python3
"""Seed Manim MathTex SVG cache without latex+dvisvgm (both absent here;
standalone.cls also absent from workspace TeX Live). For each MathTex string
used in scenes/coverage.py, compute manim's exact cache hash, typeset the
expression with pdflatex in a tight measured box, convert with pdftocairo
(glyph outlines, no fonts), and write <hash>.tex/.svg into
render/media_preview/Tex/. build_video.py then seeds media_final from
preview, so the final build needs no TeX at all. Free/open-source only.
Usage: PATH=<texlive bin>:$PATH .venv/bin/python verify/seed_tex_cache.py
"""
import pathlib, subprocess, tempfile
from manim.utils.tex import TexTemplate
from manim.utils.tex_file_writing import tex_hash

EXPRESSIONS = [
    "40", "45", "50", "55", "60", "48.3", "56.5", r"\bar{x}=52.4",
    r"\mu=50", r"\bar{x}=52.4,\ s=10", r"\mathrm{SE}=2",
    r"52.4\pm2.064\times2=(48.27,\ 56.53)", "4", "16", "0.95",
    r"\frac{1908}{2000}=0.954",
    r"P(", r"L", r"\le", r"\mu", r"U", r")=0.95",
    r"(48.3,\ 56.5)", r"t:\ 2.13", r"z:\ 1.96\ \text{(wrong here)}",
    "0.954", "0.935",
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
