# AI-generated code, checked by running.
# Topic 3.4 position and the boxplot.
# Run: python3 code/position_boxplot.py
import platform, statistics
import matplotlib, numpy as np, pandas as pd
from matplotlib.cbook import boxplot_stats
print("Python", platform.python_version())
print("numpy", np.__version__, "pandas",
      pd.__version__, "matplotlib",
      matplotlib.__version__)
j = pd.read_csv("data/journeys_synthetic.csv")
print("journeys rows:", len(j), "missing:",
      int(j["time_min"].isna().sum()))
for m in ["MTR", "bus"]:
    x = j.loc[j["mode"] == m, "time_min"]
    x = x.to_numpy(dtype=float)
    print(m, "valid n:", len(x))
    print(m, "linear (default) 25/50/75/90:")
    print(np.percentile(x, [25, 50, 75, 90]))
    print(m, "weibull (exclusive) 25/75:")
    print(np.percentile(x, [25, 75],
          method="weibull"))
    q1, q3 = np.percentile(x, [25, 75])
    iqr = q3 - q1
    print(m, "IQR:", iqr, "fences:",
          q1 - 1.5 * iqr, q3 + 1.5 * iqr)
    b = boxplot_stats(x)[0]  # linear quartiles
    print(m, "mpl box q1/med/q3:",
          b["q1"], b["med"], b["q3"])
    print(m, "mpl whiskers/fliers:",
          b["whislo"], b["whishi"],
          list(b["fliers"]))
s = pd.read_csv("data/sleep_synthetic.csv")
sleep = pd.to_numeric(s["sleep_hours"],
        errors="coerce")  # ""/"unknown" -> NaN
print("sleep rows:", len(s), "missing:",
      int(sleep.isna().sum()), "valid:",
      int(sleep.notna().sum()))
sleep = sleep.dropna().to_numpy()
print("sleep linear 0/25/50/75/90/100:")
print(np.percentile(sleep,
      [0, 25, 50, 75, 90, 100]))
q1, q3 = np.percentile(sleep, [25, 75])
iqr = q3 - q1
print("sleep IQR:", iqr, "fences:",
      q1 - 1.5 * iqr, q3 + 1.5 * iqr)
b = boxplot_stats(sleep)[0]
print("sleep mpl box q1/med/q3:",
      b["q1"], b["med"], b["q3"])
print("sleep mpl whiskers/fliers:",
      b["whislo"], b["whishi"],
      list(b["fliers"]))
x = [1, 2, 3, 3, 5, 6, 7, 9]  # small example
print("small inclusive Q1/med/Q3:")
print(statistics.quantiles(x, n=4,
      method="inclusive"))
print("small exclusive Q1/med/Q3:")
print(statistics.quantiles(x, n=4,
      method="exclusive"))
print("percentile rank of 3:",
      (sum(v < 3 for v in x) +
       0.5 * sum(v == 3 for v in x)) /
      len(x) * 100, "%")

# --- Figure data (figure protocol): every plotted
# coordinate is written to data/fig_*.csv by this
# same script; slides use \addplot table only.
def wcsv(name, rows):
    pd.DataFrame(rows).to_csv(
        "data/" + name, index=False,
        na_rep="nan")
def box_lines(st, y, h=0.25):
    # whisker, caps, box, median as one polyline
    # with nan breaks (unbounded coords=jump)
    lo, q1, med = st["whislo"], st["q1"], st["med"]
    q3, hi = st["q3"], st["whishi"]
    seg = [(lo, y), (hi, y), (np.nan, np.nan),
           (lo, y - h * .7), (lo, y + h * .7),
           (np.nan, np.nan),
           (hi, y - h * .7), (hi, y + h * .7),
           (np.nan, np.nan),
           (q1, y - h), (q3, y - h), (q3, y + h),
           (q1, y + h), (q1, y - h),
           (np.nan, np.nan),
           (med, y - h), (med, y + h)]
    return [{"x": a, "y": b} for a, b in seg]
def labels(rows):
    return [{"x": a, "y": b, "label": c}
            for a, b, c in rows]
def box_rect(st, y, name, h=0.25):
    q1, q3 = st["q1"], st["q3"]
    rect = [(q1, y - h), (q3, y - h),
            (q3, y + h), (q1, y + h), (q1, y - h)]
    wcsv(name, [{"x": a, "y": b} for a, b in rect])
# A: percentile bar segments (widths sum to 100)
seg = [25, 25, 25, 15, 10]
assert sum(seg) == 100
edge = 0
for i, v in enumerate(seg):
    rect = [(edge, 0.78), (edge + v, 0.78),
            (edge + v, 1.22), (edge, 1.22),
            (edge, 0.78)]
    wcsv(f"fig_percentile_seg{i + 1}.csv",
         [{"x": a, "y": b} for a, b in rect])
    edge += v
wcsv("fig_percentile_labels.csv", labels([
    (12.5, 1, "lowest quarter"),
    (37.5, 1, "second quarter"),
    (62.5, 1, "third quarter"),
    (82.5, 1, "next 15%"), (95, 1, "top 10%")]))
wcsv("fig_percentile_marks.csv", labels([
    (25, 1.28, "Q1: 25th"), (50, 1.28, "median: 50th"),
    (75, 1.28, "Q3: 75th"), (90, 1.28, "90th")]))
# B: three conventions on x = 1,2,3,3,5,6,7,9
conv = {"exclusive": statistics.quantiles(
            x, n=4, method="exclusive"),
        "halves": [statistics.median(x[:4]),
                   statistics.median(x), 
                   statistics.median(x[4:])],
        "inclusive": statistics.quantiles(
            x, n=4, method="inclusive")}
for name, qs in conv.items():
    wcsv("fig_conv_" + name + ".csv", labels([
        (qs[0], 3, f"{qs[0]:g}"),
        (qs[1], 2, f"{qs[1]:g}"),
        (qs[2], 1, f"{qs[2]:g}")]))
    off = {"exclusive": -0.28, "halves": 0.0,
           "inclusive": 0.28}[name]
    wcsv("fig_conv_" + name + "_labels.csv",
         labels([(qs[0] + off, 3.22, f"{qs[0]:g}"),
                 (qs[1] + off, 2.22, f"{qs[1]:g}"),
                 (qs[2] + off, 0.78, f"{qs[2]:g}")]))
# C: inclusive interpolation line + Q1 read-off
wcsv("fig_inclusive.csv",
     [{"x": i + 1, "y": v}
      for i, v in enumerate(x)])
q1 = conv["inclusive"][0]
wcsv("fig_inclusive_q1.csv",
     labels([(3.05, q1 + 0.55, "Q1=2.75")]))
wcsv("fig_inclusive_guide.csv",
     [{"x": 2.75, "y": 0}, {"x": 2.75, "y": q1},
      {"x": 0.5, "y": q1}])
# D/E: boxplot example 2,4,5,5,6,7,7,8,9,10,11,25
box = [2, 4, 5, 5, 6, 7, 7, 8, 9, 10, 11, 25]
st = boxplot_stats(box)[0]
assert (st["q1"], st["med"], st["q3"]) == \
    (5.0, 7.0, 9.25)
fence = st["q3"] + 1.5 * (st["q3"] - st["q1"])
wcsv("fig_box_example.csv", box_lines(st, 0))
box_rect(st, 0, "fig_box_example_rect.csv")
wcsv("fig_box_example_out.csv",
     [{"x": v, "y": 0} for v in st["fliers"]])
wcsv("fig_box_example_fence.csv",
     [{"x": fence, "y": -0.45},
      {"x": fence, "y": 0.45}])
wcsv("fig_box_example_labels.csv", labels([
    (st["q1"], 0.42, "Q1=5"),
    (st["med"], 0.68, "median 7"),
    (st["q3"], 0.42, "Q3=9.25"),
    (fence, 0.68, f"fence {fence:g}"),
    (25, 0.42, "outside value 25"),
    (st["whislo"], -0.42, "whisker end 2"),
    (st["whishi"], -0.42, "whisker end 11"),
    ((st["q1"] + st["q3"]) / 2, -0.60,
     "IQR = 4.25")]))
# F: sleep boxplot (matplotlib/linear quartiles)
st = boxplot_stats(sleep)[0]
fence = st["q3"] + 1.5 * (st["q3"] - st["q1"])
wcsv("fig_sleep_box.csv", box_lines(st, 0))
box_rect(st, 0, "fig_sleep_rect.csv")
wcsv("fig_sleep_out.csv",
     [{"x": v, "y": 0} for v in st["fliers"]])
wcsv("fig_sleep_fence.csv",
     [{"x": fence, "y": -0.45},
      {"x": fence, "y": 0.45}])
wcsv("fig_sleep_labels.csv", labels([
    (st["med"], 0.38, "median 7.0"),
    (fence, 0.38, "fence 8.96"),
    (9.0, 0.62, "9.0 h")]))
# G: MTR (y=2) and bus (y=1) journey boxplots
sts = {}
for mode, y in [("MTR", 2), ("bus", 1)]:
    v = j.loc[j["mode"] == mode, "time_min"]
    sts[mode] = boxplot_stats(
        v.to_numpy(dtype=float))[0]
    wcsv("fig_journey_" + mode.lower() + ".csv",
         box_lines(sts[mode], y, h=0.3))
    box_rect(sts[mode], y,
             "fig_journey_" + mode.lower() +
             "_rect.csv", h=0.3)
    wcsv("fig_journey_" + mode.lower() +
         "_out.csv",
         [{"x": t, "y": y}
          for t in sts[mode]["fliers"]])
wcsv("fig_journey_labels.csv", labels([
    (sts["MTR"]["med"], 2.42, "median 37.5"),
    (55, 2.42, "flagged 55"),
    (sts["bus"]["med"], 0.52, "median 51"),
    (78, 1.42, "flagged 78"),
    ((sts["MTR"]["q3"] + sts["bus"]["q1"]) / 2,
     1.26, "gap 7.25")]))
wcsv("fig_journey_gap.csv",
     [{"x": sts["MTR"]["q3"], "y": 1.52},
      {"x": sts["bus"]["q1"], "y": 1.52}])
print("figure CSVs written to data/fig_*.csv")
