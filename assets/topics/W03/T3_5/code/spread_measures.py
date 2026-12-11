# AI-generated code, checked by running.
# Topic 3.5 measures of spread.
# Run from topic folder: python3 code/spread_measures.py
import platform, statistics
import numpy as np, pandas as pd
print("Python", platform.python_version(),
      "| numpy", np.__version__,
      "| pandas", pd.__version__)
bus = pd.read_csv("data/bus_routes_synthetic.csv")
print("bus rows in file:", len(bus))
print("missing trip_min (-99):",
      int((bus["trip_min"] == -99).sum()))
bus = bus[bus["trip_min"] != -99]  # drop missing
print("valid bus trips:", len(bus))
def summarise_spread(x, label):
    x = pd.Series(x, dtype=float)
    q_lin = np.quantile(x, [0.25, 0.75])  # = R type 7
    q_exc = statistics.quantiles(
        x, n=4, method="exclusive")       # = R type 6
    print(f"{label} n={len(x)} mean={x.mean():.2f} "
          f"median={x.median():.2f}")
    print(f"  range={x.max() - x.min():.2f} "
          f"IQR linear={q_lin[1] - q_lin[0]:.2f}")
    print(f"  IQR exclusive={q_exc[2] - q_exc[0]:.2f} "
          f"var(ddof=1)={x.var():.2f}")
    print(f"  pandas std(ddof=1)={x.std():.2f}")
    print(f"  numpy std(ddof=0)={np.std(x):.2f} "
          f"CV={100 * x.std() / x.mean():.1f}%")
eight = pd.read_csv("data/eight_values.csv")["value"]
scores = pd.read_csv("data/scores_synthetic.csv")
summarise_spread(eight, "eight values:")
g1 = scores.loc[scores["group"] == "group1",
                "score_marks"]
g2 = scores.loc[scores["group"] == "group2",
                "score_marks"]
summarise_spread(g1, "group 1:")
summarise_spread(g2, "group 2:")
for r in ["A", "B"]:
    x = bus.loc[bus["route"] == r, "trip_min"]
    summarise_spread(x, f"route {r}:")
    print(f"  mean+2sd buffer="
          f"{x.mean() + 2 * x.std():.1f}")
    print(f"  mean-median="
          f"{x.mean() - x.median():.2f} (skew check)")
# Figure data: every plotted value is written to CSV
# by this same script, so figures cannot drift.
import math
def w(df, f):
    df.to_csv("data/" + f, index=False)
g1s = scores.loc[scores["group"] == "group1",
                 "score_marks"]
g2s = scores.loc[scores["group"] == "group2",
                 "score_marks"]
w(pd.DataFrame({"score": g1s, "y": 2}),
  "fig_scores_g1.csv")
w(pd.DataFrame({"score": g2s, "y": 1}),
  "fig_scores_g2.csv")
w(pd.DataFrame({"x": [65, 65], "y": [0.4, 2.6]}),
  "fig_scores_mean.csv")
def q6(x, p):
    return statistics.quantiles(
        x, n=4, method="exclusive")[int(p * 4) - 1]
ri = pd.DataFrame({
    "y": [2, 1], "median": [65, 65],
    "range_minus": [65 - g1s.min(), 65 - g2s.min()],
    "range_plus": [g1s.max() - 65, g2s.max() - 65],
    "iqr_minus": [65 - q6(g1s, .25),
                  65 - q6(g2s, .25)],
    "iqr_plus": [q6(g1s, .75) - 65,
                 q6(g2s, .75) - 65]})
w(ri, "fig_range_iqr.csv")
dev = sorted(set(eight - eight.mean()))
w(pd.DataFrame({
    "value": [eight.mean() + d for d in dev],
    "deviation": dev, "du": [-d for d in dev],
    "y": [2.9, 2.15, 1.4, .7, 1.4, 2.15, 2.9]}),
  "fig_deviations.csv")
w(pd.DataFrame({"value": eight, "y": 0}),
  "fig_eight_points.csv")
nn = [2, 4, 8, 20, 100]
w(pd.DataFrame({
    "n": nn,
    "extra_pct": [(math.sqrt(n / (n - 1)) - 1) * 100
                  for n in nn]}),
  "fig_n1_correction.csv")
bx = [(-350 + 5 * i) / 100 for i in range(141)]
w(pd.DataFrame({
    "x": bx,
    "density": [math.exp(-x * x / 2) /
                math.sqrt(2 * math.pi) for x in bx]}),
  "fig_bell.csv")
comm = pd.read_csv(
    "data/commute_summary_synthetic.csv").iloc[0]
a = bus.loc[bus["route"] == "A", "trip_min"]
b = bus.loc[bus["route"] == "B", "trip_min"]
cv = [100 * b.std() / b.mean(),
      100 * a.std() / a.mean(),
      100 * comm["sd_min"] / comm["mean_min"],
      100 * eight.std() / eight.mean()]
w(pd.DataFrame({"pos": [1, 2, 3, 4], "cv": cv}),
  "fig_cv.csv")
w(pd.DataFrame({"trip": a, "y": 2}), "fig_bus_a.csv")
w(pd.DataFrame({"trip": b, "y": 1}), "fig_bus_b.csv")
w(pd.DataFrame({"y": [2, 1],
                "mean": [a.mean(), b.mean()],
                "s": [a.std(), b.std()]}),
  "fig_bus_intervals.csv")
w(pd.DataFrame({"x": [eight.mean(), eight.mean()],
                "y": [-0.5, 3.6]}),
  "fig_deviation_mean.csv")
dv = pd.read_csv("data/fig_deviations.csv")
w(dv[dv["deviation"] < 0], "fig_deviations_neg.csv")
w(dv[dv["deviation"] > 0], "fig_deviations_pos.csv")
