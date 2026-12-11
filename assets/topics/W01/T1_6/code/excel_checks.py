# AI-generated code, checked by running. Topic 1.6 Excel checks in Python.
# Run from this topic folder: python3 code/excel_checks.py
import sys
import numpy as np
import pandas as pd
print("Python", sys.version.split()[0],
      "| pandas", pd.__version__, "| numpy", np.__version__)
# Read as text first, so blank, text and numeric cells stay distinct.
raw = pd.read_csv("data/w01_quiz_synthetic.csv",
                  dtype=str, keep_default_na=False)
cells = raw["quiz_score"]               # blank = missing; no -99 code
x = pd.to_numeric(cells, errors="coerce").dropna()  # 18 scores
print("rows in file:", len(raw))                    # print n first
print("COUNT (numeric scores):", len(x))
print("COUNTA (non-empty cells):", int((cells != "").sum()))
print("COUNTBLANK (blank cells):", int((cells == "").sum()))
print(f"SUM {x.sum():.0f}  AVERAGE {x.mean():.4f}  "
      f"MEDIAN {x.median():.1f}")
print(f"MIN {x.min():.0f}  MAX {x.max():.0f}")
print(f"STDEV.S (pandas std / numpy ddof=1) {x.std():.4f}")
print(f"STDEV.P (numpy std, ddof=0) {np.std(x, ddof=0):.4f}")
band = (x // 10 * 10).astype(int)       # pivot-table score bands
grouped = x.groupby(band)
for b, v in grouped:
    print(f"band [{b},{b + 10}): n={len(v)} mean={v.mean():.4f}")
print(f"weighted grand mean {x.mean():.4f}")
print(f"unweighted band-mean average {grouped.mean().mean():.4f}")
first5 = pd.to_numeric(cells.iloc[:5])  # hand-check subset, rows 1-5
print(f"first five: mean {first5.mean():.1f} "
      f"median {first5.median():.1f} STDEV.S {first5.std():.4f}")
print(f"quartiles (linear): Q1 {x.quantile(0.25):.2f} "
      f"median {x.median():.1f} Q3 {x.quantile(0.75):.2f}")
