"""AI-generated code, checked by running. Topic 4.5 audit.
Run from this topic folder: python3 code/chart_audit.py"""
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version(),
      "pandas", pd.__version__)
p = pd.read_csv("data/pass_rates_synthetic.csv")
print("pass rows:", len(p), "missing:",
      int(p["pass_rate_pct"].isna().sum()))
print("rates (%):",
      ", ".join(str(v) for v in p["pass_rate_pct"]))
print("difference (percentage points):",
      p["pass_rate_pct"][1] - p["pass_rate_pct"][0])
print("true ratio:",
      round(p["pass_rate_pct"][1] / p["pass_rate_pct"][0], 3))
print("visible ratio, axis from 81:", (85 - 81) / (82 - 81))
g = pd.read_csv("data/group_scores_synthetic.csv")
print("group rows:", len(g), "missing scores:",
      int(g["score"].isna().sum()))
for grp in ["A", "B", "C"]:
    x = g.loc[g["group"] == grp, "score"]
    print(grp, "n:", len(x), "mean:", round(x.mean(), 1),
          "sd (ddof=1):", round(x.std(ddof=1), 1),
          "median:", x.median(),
          "range:", x.min(), "-", x.max())
    print(grp, "numpy std default (ddof=0):",
          round(float(np.std(x)), 1))
d = pd.read_csv("data/dual_series_synthetic.csv")
print("dual rows:", len(d), "missing:",
      int(d.isna().sum().sum()))
print("A growth (%):",
      100 * (d["series_a"][4] / d["series_a"][0] - 1),
      "B growth (%):",
      100 * (d["series_b"][4] / d["series_b"][0] - 1))
beta = (146 - 100) / (54 - 50); alpha = 100 - 50 * beta
print("rescale B onto A endpoints: alpha:", alpha,
      "beta:", beta)
print("rescaled B:",
      ", ".join(str(v) for v in alpha + beta * d["series_b"]))
print("index A (period 1 = 100):",
      ", ".join(str(v) for v in
                100 * d["series_a"] / d["series_a"][0]))
print("index B (period 1 = 100):",
      ", ".join(str(round(v, 1)) for v in
                100 * d["series_b"] / d["series_b"][0]))
pal = pd.read_csv("data/palette_synthetic.csv")

def luminance(hexcode):  # relative luminance (sRGB) check
    v = [int(hexcode[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    v = [c / 12.92 if c <= 0.03928
         else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return sum(c * w for c, w in
               zip(v, [0.2126, 0.7152, 0.0722]))

print("luminance A (blue):",
      round(luminance(pal["hex"][0]), 3),
      "B (amber):", round(luminance(pal["hex"][1]), 3))
m = pd.read_csv("data/missed_tutorial_synthetic.csv")
print("missed-tutorial rows:", len(m),
      "total n:", int(m["count"].sum()))
print("shares (%):",
      ", ".join(str(v) for v in
                100 * m["count"] / m["count"].sum()))
f = pd.read_csv("data/faculty_failures_synthetic.csv")
print("faculty rows:", len(f), "missing:",
      int(f.isna().sum().sum()))
f["rate_pct"] = 100 * f["failed"] / f["n"]
f["one_person_points"] = 100 / f["n"]
phat = f["failed"] / f["n"]
f["wald_plugin_se_points"] = \
    100 * np.sqrt(phat * (1 - phat) / f["n"])
print(f[["rate_pct", "one_person_points",
         "wald_plugin_se_points"]].round(1)
      .to_string(index=False))
print("illustrative small-group flag",
      "(n < 5, course rule only):",
      ", ".join(f.loc[f["n"] < 5, "faculty"]))
