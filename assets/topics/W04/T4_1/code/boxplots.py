# AI-generated code, checked by running.
# Run from topics/W04/T4_1: python3 code/boxplots.py
import sys
import numpy as np, pandas as pd
print("Python", sys.version.split()[0], "numpy",
      np.__version__, "pandas", pd.__version__)
d = pd.read_csv("data/tutorial_groups_synthetic.csv")
print("rows:", len(d), "missing:", int(d.score.isna().sum()))
def save(name, pts):
    pd.DataFrame(pts, columns=["x", "y"]).to_csv(
        f"data/fig_{name}.csv", index=False, sep=" ")
for i, g in enumerate(["A", "B", "C"], start=1):
    x = d.loc[d.group == g, "score"].to_numpy(float)
    q1, med, q3 = np.percentile(x, [25, 50, 75],
                                method="linear")  # type 7
    iqr = q3 - q1; lo, hi = q1-1.5*iqr, q3+1.5*iqr
    inside = x[(x >= lo) & (x <= hi)]
    out = x[(x < lo) | (x > hi)]
    print(g, "n:", len(x), "Q1/med/Q3:", q1, med, q3, "IQR:", iqr)
    print(g, "fences:", lo, hi, "whiskers:", inside.min(),
          inside.max(), "outliers:", out)
    save(f"box_{g}", [(i-.28,q1),(i+.28,q1),(i+.28,q3),
                      (i-.28,q3),(i-.28,q1)])
    save(f"whisker_{g}", [(i,inside.min()),(i,inside.max())])
    save(f"median_{g}", [(i-.28,med),(i+.28,med)])
    save(f"out_{g}", [(i,v) for v in out])
