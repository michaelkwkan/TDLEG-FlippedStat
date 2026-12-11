"""Assert every number in Topic 4.5 v1.4 and generate figure CSVs.
Run from this topic folder: python3 data/verify_T4_5_v14.py
Figure protocol: statistical figures are plotted with \\addplot table from
the fig_*.csv files written here, never from hand-typed coordinates."""
import csv, math, statistics

def read(path):
    return list(csv.DictReader(open(path)))

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return read(path)

checks = []
def ok(name):
    checks.append(name); print("PASS", name)

# --- 4.5.1 truncated axes: 82 vs 85, axis from 81 ---
p = read("data/pass_rates_synthetic.csv")
rates = [float(r["pass_rate_pct"]) for r in p]
assert rates == [82, 85] and rates[1] - rates[0] == 3          # 3 points
assert abs(3 / 82 * 100 - 3.7) < 0.05                          # 3.7% relative
assert abs(rates[1] / rates[0] - 1.037) < 0.0005              # true ratio
assert (85 - 81) / (82 - 81) == 4                              # visible ratio
fig = write_csv("data/fig_pass_rates.csv", ["section", "pass_rate_pct"],
                [(i + 1, rates[i]) for i in range(2)])
assert len(fig) == 2 and [float(r["pass_rate_pct"]) for r in fig] == rates
ok("fig_pass_rates: 2 bars, one per section, heights = shipped rates")

t = read("data/pass_trend_synthetic.csv")
trend = [float(r["pass_rate_pct"]) for r in t]
assert trend == [82, 83, 84, 85]
fig = write_csv("data/fig_pass_trend.csv", ["term", "pass_rate_pct"],
                [(i + 1, trend[i]) for i in range(4)])
assert [float(r["pass_rate_pct"]) for r in fig] == trend
ok("fig_pass_trend: 4 plotted points match shipped trend")

# --- 4.5.2 mean-only bars: three groups, n=15 each ---
g = read("data/group_scores_synthetic.csv")
groups = {k: [float(r["score"]) for r in g if r["group"] == k] for k in "ABC"}
assert all(len(v) == 15 for v in groups.values()) and len(g) == 45
means = {k: round(statistics.mean(v), 1) for k, v in groups.items()}
sds = {k: round(statistics.stdev(v), 1) for k, v in groups.items()}  # n-1
medians = {k: statistics.median(v) for k, v in groups.items()}
assert means == {"A": 63.7, "B": 66.7, "C": 59.8}
assert sds == {"A": 5.8, "B": 10.6, "C": 5.1}
assert medians == {"A": 63, "B": 67, "C": 61}
assert (min(groups["B"]), max(groups["B"])) == (43, 85)
assert (min(groups["A"]), max(groups["A"])) == (53, 72)
assert (min(groups["C"]), max(groups["C"])) == (51, 67)
# NumPy ddof=0 defaults quoted in the R/Python comparison
pop = {k: round(statistics.pstdev(v), 1) for k, v in groups.items()}
assert pop == {"A": 5.6, "B": 10.2, "C": 4.9}
fig = write_csv("data/fig_group_means.csv", ["position", "mean"],
                [(i + 1, means[k]) for i, k in enumerate("ABC")])
assert len(fig) == 3 and [float(r["mean"]) for r in fig] == [63.7, 66.7, 59.8]
ok("fig_group_means: 3 bars, heights = group means")
fig = write_csv("data/fig_group_points.csv", ["plot_x", "score"],
                [(r["plot_x"], r["score"]) for r in g])
assert len(fig) == 45
assert sorted(float(r["score"]) for r in fig) == sorted(
    float(r["score"]) for r in g)
ok("fig_group_points: 45 plotted points match shipped scores")
seg = []
for i, k in enumerate("ABC", 1):
    seg += [(i - 0.28, means[k]), (i + 0.28, means[k]), ("nan", "nan")]
fig = write_csv("data/fig_group_mean_segments.csv", ["x", "mean"], seg[:-1])
assert [float(r["mean"]) for r in fig if r["mean"] != "nan"] == \
    [63.7, 63.7, 66.7, 66.7, 59.8, 59.8]
ok("fig_group_mean_segments: mean lines at 63.7/66.7/59.8")

# transfer classes P and Q: same mean/median, different spread
pq = read("data/classes_pq_synthetic.csv")
P = [float(r["score"]) for r in pq if r["class"] == "P"]
Q = [float(r["score"]) for r in pq if r["class"] == "Q"]
assert P == [58, 60, 62, 64, 66] and Q == [40, 55, 62, 69, 84]
assert statistics.mean(P) == statistics.mean(Q) == 62
assert statistics.median(P) == statistics.median(Q) == 62
assert round(statistics.stdev(P), 2) == 3.16
assert round(statistics.stdev(Q), 2) == 16.32
fig = write_csv("data/fig_pq_points.csv", ["position", "score", "is_p", "is_q"],
                [(1, v, v, "nan") for v in P] + [(2, v, "nan", v) for v in Q])
assert len(fig) == 10
ok("fig_pq_points: 10 plotted points match shipped P/Q scores")
fig = write_csv("data/fig_pq_mean_segment.csv", ["x", "mean"],
                [(0.7, 62), (2.3, 62)])
assert [float(r["mean"]) for r in fig] == [62, 62]
ok("fig_pq_mean_segment: shared mean line at 62")

# --- 4.5.3 dual axes ---
d = read("data/dual_series_synthetic.csv")
A = [float(r["series_a"]) for r in d]; B = [float(r["series_b"]) for r in d]
assert A == [100, 110, 121, 133, 146] and B == [50, 52, 51, 55, 54]
assert abs(100 * (A[-1] / A[0] - 1) - 46) < 1e-9
assert abs(100 * (B[-1] / B[0] - 1) - 8) < 1e-9
beta = (146 - 100) / (54 - 50); alpha = 100 - 50 * beta
assert beta == 11.5 and alpha == -475
assert [alpha + beta * b for b in B] == [100, 123, 111.5, 157.5, 146]
idx_a = [100 * a / A[0] for a in A]; idx_b = [100 * b / B[0] for b in B]
assert idx_a == [100, 110, 121, 133, 146]
assert idx_b == [100, 104, 102, 110, 108]
fig = write_csv("data/fig_dual_series.csv", ["period", "series_a", "series_b"],
                [(i + 1, A[i], B[i]) for i in range(5)])
assert [float(r["series_a"]) for r in fig] == A
assert [float(r["series_b"]) for r in fig] == B
ok("fig_dual_series: 5+5 plotted points match shipped series")

# --- 4.5.4 colour: lines plus relative-luminance greyscale check ---
c = read("data/colour_groups_synthetic.csv")
ca = [float(r["group_a"]) for r in c]; cb = [float(r["group_b"]) for r in c]
assert ca == [58, 61, 63, 66, 68] and cb == [66, 64, 65, 62, 60]
fig = write_csv("data/fig_colour_groups.csv", ["week", "group_a", "group_b"],
                [(i + 1, ca[i], cb[i]) for i in range(5)])
assert [float(r["group_a"]) for r in fig] == ca
assert [float(r["group_b"]) for r in fig] == cb
ok("fig_colour_groups: 5+5 plotted points match shipped scores")
pal = read("data/palette_synthetic.csv")
def lum(hexcode):
    v = [int(hexcode[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return sum(x * w for x, w in zip(v, [0.2126, 0.7152, 0.0722]))
assert [r["hex"] for r in pal] == ["276FBF", "B46A00"]   # FSBlue, FSAmber
assert round(lum("276FBF"), 3) == 0.156 and round(lum("B46A00"), 3) == 0.200
ok("palette luminance: blue 0.156 vs amber 0.200 (differ in greyscale)")

# --- 4.5.5 alt text: original synthetic missed-tutorial chart ---
m = read("data/missed_tutorial_synthetic.csv")
counts = [int(r["count"]) for r in m]
assert counts == [52, 46, 38, 36, 28] and sum(counts) == 200
shares = [100 * x / 200 for x in counts]
assert shares == [26, 23, 19, 18, 14] and sum(shares) == 100
order = sorted(range(5), key=lambda i: shares[i])   # ascending, largest on top
fig = write_csv("data/fig_alt_reasons.csv", ["position", "share_pct"],
                [(pos + 1, shares[i]) for pos, i in enumerate(order)])
assert len(fig) == 5 and sum(float(r["share_pct"]) for r in fig) == 100
ok("fig_alt_reasons: 5 bars, one per reason, shares sum to 100")

# --- 4.5.6 small groups: rates, 100/n, Wald plug-in SE ---
f = read("data/faculty_failures_synthetic.csv")
fac = [(r["faculty"], int(r["failed"]), int(r["n"])) for r in f]
assert fac == [("Science", 4, 40), ("Arts", 3, 35), ("Medicine", 1, 1)]
rates_f = [round(100 * x / n, 1) for _, x, n in fac]
assert rates_f == [10.0, 8.6, 100.0]
assert [round(100 / n, 1) for _, _, n in fac] == [2.5, 2.9, 100.0]
wald = [round(100 * math.sqrt((x / n) * (1 - x / n) / n), 1) for _, x, n in fac]
assert wald == [4.7, 4.7, 0.0]        # plug-in SE collapses at n=1, p=1
assert round(100 * math.sqrt(0.10 * 0.90 / 40), 1) == 4.7
assert round(100 * math.sqrt(0.10 * 0.90 / 100), 1) == 3.0
assert round(100 * math.sqrt(0.10 * 0.90 / 1), 0) == 30   # theoretical SD, n=1
fig = write_csv("data/fig_faculty_rates.csv",
                ["position", "rate_publish", "rate_suppressed"],
                [(1, 10.0, "nan"), (2, 8.6, "nan"), (3, "nan", 100.0)])
assert len(fig) == 3
ok("fig_faculty_rates: 3 bars, Medicine split out as suppressed")

# --- Exercises (separate data) and method transfer ---
e = {r["item"]: float(r["value"]) for r in read("data/exercises_synthetic.csv")}
assert (66 - 55) / (60 - 55) == 2.2 and abs(66 / 60 - 1.10) < 1e-9
assert e["ex1_value_a"] == 60 and e["ex1_axis_start"] == 55
assert 100 / e["ex4_subgroup_n"] == 25
assert 100 * e["ex4_events_before"] / 4 == 25
assert 100 * e["ex4_events_after"] / 4 == 50
# alt-text exercise: medians nearly equal, spreads very different
assert e["ex_alt_group_e_max"] - e["ex_alt_group_e_min"] == 45
assert e["ex_alt_group_d_max"] - e["ex_alt_group_d_min"] == 22
# transfer: truncated-axis visible ratio vs true ratio of means
assert abs((9.5 - 5) / (6.2 - 5) - 3.75) < 1e-9
assert abs(9.5 / 6.2 - 1.53) < 0.005
assert round(100 / 8, 1) == 12.5     # one student in outlet Y, points
ok("exercises + transfer numbers")

# --- Outputs contain the annotated values (verbatim files, not retyped) ---
r_out = open("outputs/chart_audit_r.txt").read()
py_out = open("outputs/chart_audit_python.txt").read()
for token in ["true ratio: 1.037", "mean: 63.7", "mean: 66.7", "mean: 59.8",
              "alpha: -475", "beta: 11.5", "luminance A (blue): 0.156",
              "total n: 200", "Medicine"]:
    assert token in r_out, token
for token in ["true ratio: 1.037", "numpy std default (ddof=0): 10.2",
              "8.000000000000007", "luminance A (blue): 0.156"]:
    assert token in py_out, token
assert "R version 4.3.3" in r_out and "Python 3.12.3" in py_out
ok("outputs contain annotated values and exact versions")

# --- Slide-source lint ---
src = open("content.tex").read()
for banned in ["Read:", "Source:", "SYNTHETIC", "jamovi", "coordinates {",
               "instructor is to add", "Dallas", "Fort Worth", "42.4"]:
    assert banned not in src, banned
import re
assert not re.search(r"\bP\.\d", src), "hard-coded P.xx reference"
labels = re.findall(r"label=(fs45-[a-z0-9-]+)", src)
assert len(labels) == len(set(labels)), "duplicate frame labels"
assert src.count("\\begin{frame}") == len(labels), "every frame labelled"
assert "\\FSSynthetic" in src and "\\FSLO{" in src and "\\FSPredict{" in src
assert "lstinputlisting" in src and "outputs/chart_audit_r.txt" in src
assert "outputs/chart_audit_python.txt" in src
ok(f"slide lint: {len(labels)} labelled frames, no banned strings")

print(f"\nALL CHECKS PASSED ({len(checks)} figure/number checks)")
