#!/usr/bin/env python3
"""Seed Manim MathTex SVG cache without dvisvgm (absent after VM restart;
preview Tex cache was cleared). For each MathTex string in
scenes/t6_4_video.py, compute manim's exact cache hash (MathTex default
environment "align*"), typeset with workspace TeX Live pdflatex in a
tight measured box, convert with pdftocairo (glyph outlines), write
<hash>.tex/.svg into render/media_preview/Tex/ and media_final/Tex/.
Free/open-source only.
Usage: PATH=$HOME/workspace/tools/texlive/2026/bin/x86_64-linux:$PATH \
  .venv/bin/python verify/seed_tex_cache.py"""
import pathlib, re, subprocess, tempfile
from manim.utils.tex import TexTemplate
from manim.utils.tex_file_writing import tex_hash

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
    src = (vdir / "scenes" / "t6_4_video.py").read_text()
    expressions = re.findall(r'eq\(r"([^"]+)"', src)
    assert len(expressions) == 9, expressions
    template = TexTemplate()
    for name in ("media_preview", "media_final"):
        (vdir / "render" / name / "Tex").mkdir(parents=True, exist_ok=True)
    for expr in expressions:
        output = template.get_texcode_for_expression_in_env(expr, "align*")
        h = tex_hash(output)
        for name in ("media_preview", "media_final"):
            tex_dir = vdir / "render" / name / "Tex"
            (tex_dir / f"{h}.tex").write_text(output, encoding="utf-8")
        svg = vdir / "render" / "media_final" / "Tex" / f"{h}.svg"
        if not svg.exists():
            with tempfile.TemporaryDirectory() as td:
                td = pathlib.Path(td)
                (td / "t.tex").write_text(DOC.replace("EXPR", expr))
                subprocess.run(["pdflatex", "-interaction=nonstopmode", "t.tex"],
                               cwd=td, check=True, capture_output=True)
                subprocess.run(["pdftocairo", "-svg", "t.pdf", "t.svg"],
                               cwd=td, check=True, capture_output=True)
                data = (td / "t.svg").read_bytes()
            svg.write_bytes(data)
            (vdir / "render" / "media_preview" / "Tex" / f"{h}.svg").write_bytes(data)
        print("seeded", h, svg.stat().st_size, expr[:50])

if __name__ == "__main__":
    main()
