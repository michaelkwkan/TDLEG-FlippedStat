# FlippedStat student assets

Runnable code, copy-ready AI prompts, datasets, and expected outputs for
FlippedStat topics, organised to match the course:

```
assets/topics/<unit>/<topic>/
  code/      R (.R) and Python (.py) scripts — actually run, outputs shipped
  prompts/   copy-ready prompts and prompt cards for AI-assisted analysis
  data/      datasets used by the scripts (synthetic unless stated otherwise)
  outputs/   verbatim captured outputs, so you can check your run
  tex/       LaTeX Beamer sources (content.tex, main.tex, main-selfstudy.tex)
assets/prompt-library/PROMPT_LIBRARY.md   all topic prompts in one file
assets/tools/quiz_linter.py               psychometric cue linter for quiz banks
assets/requirements.txt                   pinned Python environment
```

Units: `W01`–`W14` core weeks, `E1`–`E5` electives, `C2`–`C4` companion
units. Companion slide PDFs are under `slides/topics/<unit>/<topic>/` in the
repository root. Topic 1.4 slides/assets are withheld pending official wording.

## How to run

Captured outputs were produced with **R 4.3.3** and **Python 3.12.3**
(pinned packages in `requirements.txt`). From a topic folder, run e.g.

```sh
python3 code/<script>.py
Rscript code/<script>.R
```

then compare with the matching file in `outputs/`. Small differences in
the last decimal can occur with other versions; the method and conclusions
should match. Always verify AI-generated code and numbers yourself — that
is the point of the exercise.

## Data and licence notes

Datasets are synthetic (generated for teaching, with known ground truth)
unless a file states it is a public open-data extract. No personal data is
included. Course material adapted from CC BY-SA sources is credited in the
website and slide credits; check there before redistributing adapted parts.

One large dataset, `E3/E3_14/data/shuttle_full_synthetic.csv` (8.3 MB),
exceeds the repository upload limit and is not included; the 2,000-row
sample (`shuttle_sample2000_synthetic.csv`) in the same folder is included.
