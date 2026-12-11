"""Assert every number in Topic 7.2 v1.4 and generate figure CSVs.

Run from the topic folder:  python3 data/verify_T7_2_v14.py
Statistical figures are plotted in content.tex with \\addplot table from the
CSV files written here, never from hand-typed coordinates.
"""
import csv, itertools, math
from collections import Counter
import numpy as np

def close(got, want, tol=5e-4):
    assert abs(got - want) <= tol, (got, want)

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return list(csv.DictReader(open(path)))

tex = open("content.tex").read()
checks = []

# --- Exact sampling distribution: population {2,4,6,8}, n=2 with replacement
pop = [2, 4, 6, 8]
assert np.mean(pop) == 5 and np.var(pop) == 5
means_wr = [float(np.mean(s)) for s in itertools.product(pop, repeat=2)]
cnt = Counter(means_wr)
assert [cnt[v] for v in range(2, 9)] == [1, 2, 3, 4, 3, 2, 1]
close(float(np.mean(means_wr)), 5.0, 1e-12)
close(float(np.var(means_wr)), 2.5, 1e-12)          # sigma^2/n = 5/2
means_wor = [float(np.mean(s)) for s in itertools.permutations(pop, 2)]
close(float(np.var(means_wor)), 5 / 3, 1e-12)       # slide: 1.67
close(math.sqrt((4 - 2) / (4 - 1)), 0.82, 5e-3)     # finite-population factor
fig = write_csv("data/fig_exact_counts.csv", ["xbar", "count"],
                [(v, cnt[v]) for v in range(2, 9)])
assert sum(int(r["count"]) for r in fig) == 16      # bars sum to 16 samples
assert len(fig) == 7                                # one bar per possible mean
checks.append("fig_exact_counts: bars 1,2,3,4,3,2,1 sum to 16, one bar/mean")

# --- Gamma commute population mu=45, sigma=20; five means; B=10000 simulation
k, theta = (45 / 20) ** 2, 20 ** 2 / 45
close(k * theta, 45.0, 1e-9); close(math.sqrt(k) * theta, 20.0, 1e-9)
close(2 / math.sqrt(k), 0.89, 5e-3)                 # population skewness
first5 = np.random.default_rng(721).gamma(k, theta, size=(5, 25)).mean(axis=1)
for got, want in zip(first5, [43.7, 45.5, 40.0, 38.3, 44.7]):
    close(float(got), want, 0.05)
m = np.random.default_rng(7202).gamma(k, theta, size=(10000, 25)).mean(axis=1)
close(float(m.mean()), 44.999, 5e-4); close(float(m.mean()), 45.00, 5e-3)
close(float(m.std(ddof=1)), 4.005, 5e-4); close(float(m.std(ddof=1)), 4.01, 5e-3)
bins = np.arange(29, 66, 4)                         # [29,33), ..., [61,65)
counts, _ = np.histogram(m, bins=bins)
assert counts.tolist() == [2, 167, 1414, 3573, 3205, 1358, 254, 26, 1]
centres = (bins[:-1] + bins[1:]) / 2
fig = write_csv("data/fig_sim_histogram.csv", ["centre", "count"],
                [(int(c), int(n)) for c, n in zip(centres, counts)])
assert sum(int(r["count"]) for r in fig) == 10000   # bars sum to B
assert len(fig) == 9                                # one bar per 4-min bin
checks.append("fig_sim_histogram: 9 bars sum to B=10000, counts match seed-7202 sim")

# --- SE arithmetic on slides
se = lambda s, n: s / math.sqrt(n)
close(se(20, 25), 4.0, 1e-12); close((53 - 45) / 4, 2.0, 1e-12)
close((53 - 45) / 20, 0.4, 1e-12)                   # individual scale
close(20.18 / math.sqrt(58), 2.65, 5e-3)            # Topic 3.8 survey estimate
close(se(6, 36), 1.0, 1e-12); close((13.4 - 12) / 1.0, 1.4, 1e-12)
for n, want in [(1, 20), (4, 10), (25, 4), (100, 2), (400, 1), (10000, 0.2)]:
    close(se(20, n), want, 1e-9)
close(math.sqrt(0.5 * 0.5 / 100), 0.05, 1e-12)
close(math.sqrt(0.2 * 0.8 / 100), 0.04, 1e-12)
for p in [0.05, 0.2, 0.5, 0.8, 0.95]:
    close(p * (1 - p), 0.25 - (p - 0.5) ** 2, 1e-12)

# --- Repeated water samples (adapted example; credited on Credits slide)
close(math.sqrt(0.05 * 0.95 / 800), 0.0077, 5e-5)
close(math.sqrt(0.30 * 0.70 / 800), 0.0162, 5e-5)
assert 800 * 0.05 == 40
close(math.sqrt(800 / 250), 1.79, 5e-3)
close(math.sqrt(0.16 * 0.84 / 800), 0.0130, 5e-5)   # exercise 6
close(math.sqrt(0.16 * 0.84 / 200), 0.0259, 5e-5)

# --- Exercises (separate data from worked examples)
close(se(24, 16), 6.0, 1e-12); close(se(24, 64), 3.0, 1e-12)
close(se(10, 25), 2.0, 1e-12)
assert math.ceil((0.8 / 0.1) ** 2) == 64            # laboratory transfer
close(math.sqrt(0.4 * 0.6 / 100), 0.049, 5e-4)
close(1 / (2 * math.sqrt(100)), 0.05, 1e-12)
close(1 / (2 * math.sqrt(10000)), 0.005, 1e-12)     # poll refusal: 0.5 pp

# --- Part B dataset: commute sample file
rows = list(csv.DictReader(open("data/commute_sample_synthetic.csv")))
x = [float(r["commute_min"]) for r in rows if float(r["commute_min"]) != -99]
assert len(rows) == 60 and len(x) == 58             # 2 missing codes
close(float(np.mean(x)), 44.998); close(float(np.std(x, ddof=1)), 20.254)
# Dataset A (Topic 3.8 summary) vs Dataset B (this file): same valid n=58, different data
assert abs(45.45 - float(np.mean(x))) > 0.4 and abs(20.18 - float(np.std(x, ddof=1))) > 0.05
close(20.18/(58**0.5), 2.65, 5e-3); close(float(np.std(x, ddof=1))/(58**0.5), 2.659, 5e-3)
close(float(np.std(x, ddof=0)), 20.079)              # numpy default
close(float(np.std(x, ddof=1)) / math.sqrt(58), 2.659)
close(float(np.std(x, ddof=0)) / math.sqrt(58), 2.636)  # wrong-default SE

# --- Method-transfer dataset: library seat-search times
rows = list(csv.DictReader(open("data/library_wait_synthetic.csv")))
y = [float(r["seat_search_min"]) for r in rows
     if float(r["seat_search_min"]) != -99]
assert len(rows) == 48 and len(y) == 46             # 2 missing codes
close(float(np.mean(y)), 11.350); close(float(np.std(y, ddof=1)), 6.339)
close(float(np.std(y, ddof=0)), 6.270)
close(float(np.std(y, ddof=1)) / math.sqrt(46), 0.935)
close(float(np.std(y, ddof=1)) / math.sqrt(46) / 2, 0.467)  # n x 4 halves SE

# --- SE curve figure: SE = 20/sqrt(n), marked points
curve = [(n, round(20 / math.sqrt(n), 6)) for n in range(4, 421, 4)]
fig = write_csv("data/fig_se_curve.csv", ["n", "se"], curve)
for r in fig:
    close(float(r["se"]), 20 / math.sqrt(int(r["n"])), 1e-6)
pts = write_csv("data/fig_se_points.csv", ["n", "se"],
                [(25, 4), (100, 2), (400, 1)])
for r in pts:
    close(float(r["se"]), 20 / math.sqrt(int(r["n"])), 1e-12)
checks.append("fig_se_curve/points: every plotted point equals 20/sqrt(n)")

# --- Density figure: normal approximations N(45, 4^2) vs N(45, 2^2)
xs = np.arange(25.0, 65.01, 0.25)
dens = lambda sd: np.exp(-0.5 * ((xs - 45) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
d25, d100 = dens(4.0), dens(2.0)
fig = write_csv("data/fig_se_densities.csv", ["x", "dens_n25", "dens_n100"],
                [(round(float(a), 2), round(float(b), 6), round(float(c), 6))
                 for a, b, c in zip(xs, d25, d100)])
for col, sd in [("dens_n25", 4.0), ("dens_n100", 2.0)]:
    vals = [float(r[col]) for r in fig]
    area = np.trapz(vals, xs)
    assert 0.999 < area <= 1.0, (col, area)         # integrates to 1 (tail cut)
    close(max(vals), 1 / (sd * math.sqrt(2 * math.pi)), 1e-5)
checks.append("fig_se_densities: both densities integrate to 1 over [25,65], "
              "peaks 1/(4 sqrt(2pi)) and 1/(2 sqrt(2pi))")

# --- Monte Carlo noise scales quoted when reading the output
close(4 / math.sqrt(2 * 10000), 0.028, 5e-4)
close(4 / math.sqrt(10000), 0.04, 1e-12)
close(20 / 25, 0.8, 1e-12)                           # divide-by-n error value

# --- Shipped verbatim outputs contain the annotated values and versions
py = open("outputs/sampling_distribution_python.txt").read()
rr = open("outputs/sampling_distribution_r.txt").read()
for needle in ["Python 3.12.3", "rows in file: 60", "missing commute_min: 2",
               "valid n: 58", "44.998", "20.254", "20.079", "2.659",
               "44.999", "4.005", "SE at n = 400: 1.000"]:
    assert needle in py, needle
for needle in ["R version 4.3.3", "rows in file: 60", "missing commute_min: 2",
               "valid n: 58", "44.998", "20.254", "2.659",
               "44.981", "3.978", "SE at n = 400: 1.000"]:
    assert needle in rr, needle
checks.append("outputs/*.txt: annotated values and R 4.3.3 / Python 3.12.3 present")

# --- Slide source uses the figure CSVs and carries no banned lines
for csvf in ["fig_exact_counts", "fig_sim_histogram", "fig_se_curve",
             "fig_se_points", "fig_se_densities"]:
    assert f"{{data/{csvf}.csv}}" in tex, csvf
assert "Read:" not in tex and "Source:" not in tex
assert "P.1" not in tex and "SYNTHETIC" not in tex
checks.append("content.tex: figures via addplot table; no Read:/Source:/P.n/SYNTHETIC")

print("Topic 7.2 v1.4 verification")
for c in checks:
    print("PASS", c)
print("ALL CHECKS PASSED")
