#!/usr/bin/env python3
"""Assert every number on Topic 7.1 v1.4 slides; generate figure CSVs.

Run from anywhere: python3 data/verify_T7_1_v14.py
Pinned: Python 3.12.3, numpy 1.26.4, pandas 2.1.4 (requirements.txt).
All data are synthetic teaching constructions. The main CSV is regenerated
from its seed and asserted equal to the shipped rows; the transfer CSV is
(re)written deterministically from its seed. Figure CSVs are written here so
slides plot them with \\addplot table; checks go to outputs/figure_checks.txt
and expected values to data/T7_1_v14_expected_values.txt.
"""
import csv
import math
import os
import platform

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
checks, expected = [], []


def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, (name, detail)


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def se(sigma, n):
    return sigma / math.sqrt(n)


# ---- Items 1-10 (synthetic commute population mu=45, sigma=20) ----
close(se(20, 25), 4.0, 1e-12)                 # Item 1
close(se(20, 100), 2.0, 1e-12)                # Item 2; factor 2, not 4
close(se(20, 25) / se(20, 100), 2.0, 1e-12)
close(se(12, 36), 2.0, 1e-12)                 # Item 3 estimated SE
close(math.sqrt(0.5 * 0.5 / 400), 0.025, 1e-12)   # Item 4: 2.5 pp
close(se(20, 25), 4.0, 1e-12)                 # Item 6 simulation SD
assert (52 - 2 * 3, 52 + 2 * 3) == (46, 58)   # Item 8 rough range
close(se(12, 144), 1.0, 1e-12)                # proposition / Item 9
close(se(10, 25), 2.0, 1e-12)                 # Item 9: s=10, n=25
close(se(10, 400), 0.5, 1e-12)                # Item 9: s=10, n=400
close(se(20, 25), 4.0, 1e-12)                 # AI claim audit: +-2SE = 8
close(2 * se(20, 100), 4.0, 1e-12)            # AI claim audit at n=100
assert 10 + 5 == 15                           # proposed timing
assert 8 * 1 + 2 * (0.5 + 0.5) == 10          # proposed marking
expected.append("Items: SEs 4, 2 (factor 2), est. SE 2, SE(phat) 0.025 = 2.5pp, "
                "range (46,58), refusal SEs 2 vs 1 and 2 vs 0.5, AI audit +-8 / +-4, "
                "timing 15, marks 10")

# ---- Repeated-samples worked example and exercises ----
close(math.sqrt(0.6 * 0.4 / 400), 0.0245, 5e-5)
close(math.sqrt(0.6 * 0.4 / 100), 0.0490, 5e-5)
assert (400 * 0.6, 400 * 0.4) == (240, 160)
close(se(15, 9), 5.0, 1e-12); close(se(15, 36), 2.5, 1e-12)
close(math.sqrt(0.3 * 0.7 / 100), 0.0458, 5e-5)   # 4.6 pp
close(math.sqrt(0.5 * 0.5 / 100), 0.05, 1e-12)     # p=0.5 comparison
close(se(9, 49), 9/7, 1e-12); close((20.1 - 18) / se(9, 49), 1.6333, 5e-5)  # quadrat exercise, distinct from T7.2 worked example
close(math.sqrt(0.25 * 0.75 / 40), 0.0685, 5e-5)
close(math.sqrt(0.25 * 0.75 / 160), 0.0342, 5e-5)
assert (40 * 0.25, 40 * 0.75) == (10, 30)
expected.append("Worked example SEs 0.0245 (n=400), 0.0490 (n=100), counts 240/160; "
                "exercises 5, 2.5, 0.0458, quadrat SE 1.2857 and 1.6333 SE, 0.0685 -> 0.0342, counts 10/30")

# ---- Main shipped CSV: regenerate from seed 7101, assert identical ----
d = pd.read_csv(os.path.join(HERE, "T7_1_synthetic_sample_means.csv"))
x = d["sample_mean_min"].to_numpy()
rng = np.random.default_rng(7101)
regen = np.round(rng.gamma((45 / 20) ** 2, 20 ** 2 / 45,
                           size=(1000, 25)).mean(axis=1), 4)
check("main CSV regeneration", len(d) == 1000 and np.allclose(x, regen, atol=1e-9)
      and set(d["n_per_sample"]) == {25} and d["sample_mean_min"].isna().sum() == 0,
      "1000 rows, n=25 each, 0 missing, seed 7101 reproduces shipped rows")
mean, sd1, sd0 = x.mean(), x.std(ddof=1), x.std(ddof=0)
close(mean, 45.1031, 5e-5); close(sd1, 3.9759, 5e-5); close(sd0, 3.9739, 5e-5)
close(float(np.median(x)), 45.0361, 5e-5)
q1, q3 = np.quantile(x, [0.25, 0.75])          # linear = R type 7 / pandas
close(q1, 42.4603, 5e-5); close(q3, 47.8194, 5e-5)
close(4 / math.sqrt(1000), 0.1265, 5e-5)       # sim-noise scale, slide 0.13
expected.append(f"CSV: mean {mean:.4f} (slide 45.10), sd ddof=1 {sd1:.4f} (3.98), "
                f"sd ddof=0 {sd0:.4f} (3.97), median {np.median(x):.4f}, "
                f"quartiles {q1:.4f}/{q3:.4f}, sim-noise 0.1265 (0.13)")

# ---- Figure 1: histogram of the 1000 means + normal overlay (counts) ----
edges = np.arange(32, 60, 2.0)
counts, _ = np.histogram(x, bins=edges)
centres = (edges[:-1] + edges[1:]) / 2
with open(os.path.join(HERE, "fig_sample_means_hist.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["centre", "count"])
    w.writerows(zip(centres, counts))
check("histogram bar sum", counts.sum() == 1000 and len(counts) == 13,
      f"13 bars of width 2 min, counts {counts.tolist()} sum to n=1000")
xs = np.linspace(32, 58, 261)
dens = np.exp(-((xs - 45) ** 2) / (2 * 4 ** 2)) / (4 * math.sqrt(2 * math.pi))
with open(os.path.join(HERE, "fig_normal_overlay.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "expected_count"])
    w.writerows(zip(np.round(xs, 3), np.round(1000 * 2 * dens, 4)))
integ = np.trapz(dens, xs)  # numpy 1.26 name
check("normal overlay integral", abs(integ - 0.9988) < 5e-4,
      f"N(45,4^2) density integrates to {integ:.4f} over [32,58] "
      "(truncated tails beyond +-3.25 SE excluded)")
check("histogram annotations", abs(mean - 45.10) < 0.005 and abs(sd1 - 3.98) < 0.005,
      "annotated mean 45.10 / sd 3.98 match outputs/*.txt")

# ---- Figure 2: SE = 20/sqrt(n) curve with Items 1-2 points ----
ns = np.unique(np.round(np.geomspace(16, 400, 60)).astype(int))
with open(os.path.join(HERE, "fig_se_curve.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "se"])
    w.writerows((int(n), round(se(20, n), 4)) for n in ns)
with open(os.path.join(HERE, "fig_se_points.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "se"])
    w.writerows([(25, se(20, 25)), (100, se(20, 100))])
check("SE curve points", se(20, 25) == 4.0 and se(20, 100) == 2.0
      and all(abs(se(20, n) - 20 / math.sqrt(n)) < 1e-12 for n in ns),
      "curve is 20/sqrt(n); marked points (25,4) and (100,2) match Items 1-2")

# ---- Method-transfer dataset: 800 means, n=36, mu=30, sigma=12 (SE=2) ----
rng = np.random.default_rng(7102)
tmeans = np.round(rng.gamma((30 / 12) ** 2, 12 ** 2 / 30,
                            size=(800, 36)).mean(axis=1), 4)
tdf = pd.DataFrame({"sample_id": range(1, 801), "n_per_sample": 36,
                    "sample_mean_min": tmeans})
tdf.to_csv(os.path.join(HERE, "transfer_sample_means_synthetic.csv"), index=False)
tmean, tsd1, tsd0 = tmeans.mean(), tmeans.std(ddof=1), tmeans.std(ddof=0)
check("transfer dataset", len(tdf) == 800 and set(tdf["n_per_sample"]) == {36},
      f"800 rows, n=36 each, seed 7102; mean {tmean:.4f}, sd ddof=1 {tsd1:.4f}, "
      f"sd ddof=0 {tsd0:.4f} (theory centre 30, SE 2)")
expected.append(f"Transfer: 800 means n=36, mean {tmean:.4f}, sd ddof=1 {tsd1:.4f}, "
                f"sd ddof=0 {tsd0:.4f}; theory 30 / SE 2")

tex = open(os.path.join(TOPIC, "content.tex")).read()
check("bar shift", tex.count("ybar") == 1,
      "single-series ybar histogram; multi-series bar shift rule not triggered")
hdr = (f"Topic 7.1 figure checks (data/verify_T7_1_v14.py)\n"
       f"Python {platform.python_version()} | numpy {np.__version__} | "
       f"pandas {pd.__version__}\n")
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write(hdr + "\n".join(checks) + f"\nALL {len(checks)} CHECKS PASSED\n")
with open(os.path.join(HERE, "T7_1_v14_expected_values.txt"), "w") as f:
    f.write("Topic 7.1 v1.4 expected values (verify_T7_1_v14.py)\n"
            + "\n".join(expected) + "\n")
print(hdr + "\n".join(checks))
print("\n".join(expected))
print("ALL ASSERTIONS PASSED")
