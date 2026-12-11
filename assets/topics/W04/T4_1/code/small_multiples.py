# AI-generated code, checked by running.
# Run from topics/W04/T4_1: python3 code/small_multiples.py
import sys
import numpy as np, pandas as pd
print("Python", sys.version.split()[0], "numpy",
      np.__version__, "pandas", pd.__version__)
d = pd.read_csv("data/tutorial_groups_synthetic.csv")
print("rows:", len(d), "missing:", int(d.score.isna().sum()))
edges = np.arange(40, 91, 10)  # common bins for all panels
centres = (edges[:-1] + edges[1:]) / 2
for g in ["A", "B", "C"]:
    x = d.loc[d.group == g, "score"].to_numpy(float)
    counts, _ = np.histogram(x, bins=edges)  # [40,50),...
    print(g, "n:", len(x), "counts:", counts,
          "sum:", counts.sum())
    pd.DataFrame({"x": centres, "y": counts}).to_csv(
        f"data/fig_hist_{g}.csv", index=False, sep=" ")
s = pd.read_csv("data/shape_counterexample_synthetic.csv")
for name, y in [("near_centre", 2), ("pushed_out", 1)]:
    v = s.loc[s.dataset == name, "value"]
    pd.DataFrame({"x": v, "y": [y]*len(v)}).to_csv(
        f"data/fig_dot_{name}.csv", index=False, sep=" ")
    print(name, "n:", len(v), "mean:", v.mean(),
          "sd ddof=1:", round(v.std(ddof=1), 2),
          "quartiles:", np.percentile(v, [25,50,75],
                                      method="linear"))
