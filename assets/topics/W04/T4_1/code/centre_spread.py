# AI-generated code, checked by running.
# Run from topics/W04/T4_1: python3 code/centre_spread.py
import sys
import numpy as np, pandas as pd
print("Python", sys.version.split()[0], "numpy",
      np.__version__, "pandas", pd.__version__)
d = pd.read_csv("data/tutorial_groups_synthetic.csv")
print("rows:", len(d), "missing:", int(d.score.isna().sum()))
groups = {}
for g in ["A", "B", "C"]:
    x = d.loc[d.group == g, "score"].to_numpy(float)
    groups[g] = x
    q1, med, q3 = np.percentile(x, [25, 50, 75],
                                method="linear")
    print(g, "n:", len(x), "mean:", round(x.mean(), 2),
          "sd ddof=1:", round(x.std(ddof=1), 2),
          "sd ddof=0 default:", round(x.std(ddof=0), 2))
    print(g, "median:", med, "IQR:", q3-q1, "range:",
          x.max()-x.min(), "min-max:", x.min(), x.max())
for a, b in [("B","A"), ("B","C"), ("A","C")]:
    x, y = groups[a], groups[b]
    w = int((x[:,None] > y).sum()); t = int((x[:,None] == y).sum())
    print(a, "beats", b, ": wins", w, "ties", t,
          "P:", round((w+0.5*t)/(len(x)*len(y)), 3))
