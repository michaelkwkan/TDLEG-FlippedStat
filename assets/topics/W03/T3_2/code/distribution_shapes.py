# AI-generated code, checked by running. Topic 3.2 distribution shapes.
# Run from this topic folder: python3 code/distribution_shapes.py
import math, platform
import matplotlib
matplotlib.use("Agg")               # no display needed; we print counts
import matplotlib.pyplot as plt
import pandas as pd
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| matplotlib", matplotlib.__version__)
d = pd.read_csv("data/sleep_synthetic.csv", na_values=["unknown"])
print("sleep rows:", len(d), "missing:", int(d["sleep_hours"].isna().sum()))
x = d["sleep_hours"].dropna()       # valid sleep hours only
print("valid n:", len(x), "mean:", round(x.mean(), 2), "median:", x.median())
edges1 = [5, 6, 7, 8, 9, 10]
counts1, _, _ = plt.hist(x, bins=edges1)          # last bin closed: [9, 10]
dens1, _, _ = plt.hist(x, bins=edges1, density=True)
print("width 1.0 counts [5,6)...[9,10]:", [int(c) for c in counts1])
print("width 1.0 density heights:", [round(float(v), 4) for v in dens1])
edges05 = [5 + 0.5 * i for i in range(10)]
counts05, _, _ = plt.hist(x, bins=edges05)
print("width 0.5 counts:", [int(c) for c in counts05])
counts_def, edges_def, _ = plt.hist(x)            # default: 10 bins
print("default hist edges:", [round(float(e), 2) for e in edges_def])
print("default hist counts (10 bins):", [int(c) for c in counts_def])
counts_auto, edges_auto, _ = plt.hist(x, bins="auto")  # max(FD, Sturges)
print("bins='auto' gives", len(counts_auto), "bins; counts:",
      [int(c) for c in counts_auto])
vc = x.value_counts()
print("dotplot tallest stack:", int(vc.max()), "at", float(vc.idxmax()), "h")
q = pd.read_csv("data/quiz_synthetic.csv")        # blank quiz_score = missing
qv = q["quiz_score"].dropna().astype(int)
print("quiz rows:", len(q), "missing:", int(q["quiz_score"].isna().sum()),
      "valid n:", len(qv))
print("quiz stem-and-leaf (key 5|3 = 53):")
for s in sorted(set(qv // 10)):
    leaves = "".join(str(v % 10) for v in sorted(qv[qv // 10 == s]))
    print(f"{s} | {leaves}")
def skew(v):
    return float(((v - v.mean()) ** 3).mean() / ((v - v.mean()) ** 2).mean() ** 1.5)
cx = pd.read_csv("data/counterexample_synthetic.csv")["value"]
print("moment skewness sleep/quiz/counterexample:",
      [round(skew(v), 2) for v in (x, qv, cx)])
print("counterexample mean:", cx.mean(), "median:", cx.median())

# Figure data: this same script writes every plotted CSV (data/plot_*.csv),
# so no bar height, density or dotplot coordinate is typed into the slides.
def save(name, frame):
    frame.to_csv(f"data/plot_{name}.csv", index=False)
def hist_frame(edges, counts):
    w = [edges[i + 1] - edges[i] for i in range(len(counts))]
    return pd.DataFrame({"lo": edges[:-1], "hi": edges[1:],
                         "mid": [(edges[i] + edges[i + 1]) / 2 for i in range(len(counts))],
                         "count": [int(c) for c in counts],
                         "density": [c / (len(x) * wi) for c, wi in zip(counts, w)]})
save("sleep_hist_w1", hist_frame(edges1, counts1))
save("sleep_hist_w05", hist_frame(edges05, counts05))
edges_u = [5, 6, 7, 8, 10]
counts_u, _, _ = plt.hist(x, bins=edges_u)
unequal = hist_frame(edges_u, counts_u)
save("sleep_unequal", pd.concat([unequal, pd.DataFrame(
    {"lo": [10], "hi": [10], "mid": [9], "count": [""], "density": [0]})],
    ignore_index=True))
def stack_frame(values):
    seen, rows = {}, []
    for v in sorted(values):
        seen[v] = seen.get(v, 0) + 1
        rows.append({"value": v, "stack": seen[v]})
    return pd.DataFrame(rows)
save("sleep_dotplot", stack_frame(x))
save("quiz_dotplot", stack_frame(qv))
save("counterexample_dotplot", stack_frame(cx))
clinic = pd.read_csv("data/clinic_waits_grouped_synthetic.csv")
clinic["density"] = clinic["count"] / (48 * (clinic["bin_hi_min"] - clinic["bin_lo_min"]))
clinic["mid"] = (clinic["bin_lo_min"] + clinic["bin_hi_min"]) / 2
save("clinic_hist", pd.concat([clinic.rename(columns={"bin_lo_min": "lo"}),
     pd.DataFrame({"lo": [150], "count": [""], "density": [0], "mid": [120]})],
     ignore_index=True))
def norm_pdf(v, mu, sd):
    return math.exp(-(v - mu) ** 2 / (2 * sd ** 2)) / (sd * math.sqrt(2 * math.pi))
grid = [i / 50 for i in range(501)]
save("modality_curves", pd.DataFrame({"x": grid,
    "unimodal": [norm_pdf(v, 5, 1) for v in grid],
    "bimodal": [(norm_pdf(v, 3, math.sqrt(0.4)) + 0.8 * norm_pdf(v, 7, math.sqrt(0.4))) / 1.8
                for v in grid],
    "uniform": [1 / 8 if 1 <= v <= 9 else 0 for v in grid]}))
save("skew_curves", pd.DataFrame({"x": grid,
    "right": [v * math.exp(-v / 1.5) / 2.25 for v in grid],
    "symmetric": [norm_pdf(v, 5, 1) for v in grid],
    "left": [(10 - v) * math.exp(-(10 - v) / 1.5) / 2.25 for v in grid]}))
zgrid = [i / 20 for i in range(-80, 81)]
heavy = pd.DataFrame({"z": zgrid, "normal": [norm_pdf(v, 0, 1) for v in zgrid],
    "laplace": [math.exp(-abs(v) * math.sqrt(2)) / math.sqrt(2) for v in zgrid]})
save("heavy_tails", heavy)
save("heavy_tails_shaded", heavy[heavy["z"] >= 3])
