#!/usr/bin/env python3
"""Generate + verify every number/figure CSV for Topic E1.3 (v1.4).

Run from the topic folder:  python3 data/verify_E1_3_v14.py
Writes the student CSVs, figure CSVs and E1_3_v14_expected_values.txt,
then reads the shipped CSVs back and asserts the slide numbers.
R/Python console outputs in outputs/ are produced by code/* and are
cross-checked here (counts, headline values) when present.
"""
import csv
import math
import os
import random
import re

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
LOG = []


def log(s):
    LOG.append(s)
    print(s)


def check(name, cond):
    log(f"{'PASS' if cond else 'FAIL'}  {name}")
    assert cond, name


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def read_csv(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def welch(a, b):
    """Welch two-sample t for mean(a)-mean(b): diff, se, t, df, p, CI."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    diff = a.mean() - b.mean()
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = math.sqrt(va + vb)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    t = diff / se
    p = 2 * stats.t.sf(abs(t), df)
    half = stats.t.ppf(0.975, df) * se
    return diff, se, t, df, p, diff - half, diff + half


def icc_within(g, groups):
    """One-way random-effects ICC (method of moments), classes within arm."""
    cm = g.mean(1)
    m = g.shape[1]
    ssb = dfb = 0
    for grp in sorted(set(groups)):
        idx = [i for i, x in enumerate(groups) if x == grp]
        ssb += m * float(((cm[idx] - cm[idx].mean()) ** 2).sum())
        dfb += len(idx) - 1
    ssw = float(((g - cm[:, None]) ** 2).sum())
    msb, msw = ssb / dfb, ssw / (g.size - len(cm))
    return (msb - msw) / (msb + (m - 1) * msw), msb, msw


# ---------------------------------------------------------------- runners
rng = np.random.default_rng(1013)
baseline = np.round(rng.normal(300, 10, 40), 1)
write_csv("runners_baseline_synthetic.csv", ["runner_id", "baseline_s"],
          [[i + 1, f"{v:.1f}"] for i, v in enumerate(baseline)])
rows = read_csv("runners_baseline_synthetic.csv")
base = np.array([float(r["baseline_s"]) for r in rows])
check("runners csv read back: 40 rows, ids 1-40",
      len(rows) == 40 and [int(r["runner_id"]) for r in rows] == list(range(1, 41)))
log(f"baseline mean {base.mean():.2f} s, SD (ddof=1) {base.std(ddof=1):.2f} s")
check("baseline SD approx 10 s (slide stipulation)", abs(base.std(ddof=1) - 10) < 0.3)

# chance-imbalance arithmetic on slides (stipulated SD 10, n=20/arm)
sd_diff = math.sqrt(10**2 / 20 + 10**2 / 20)
check("SD of baseline mean difference = sqrt(10) = 3.16 s",
      abs(sd_diff - math.sqrt(10)) < 1e-12 and round(sd_diff, 2) == 3.16)
check("binom(40,20) assignments", math.comb(40, 20) == 137846528820)

# permutation distribution of the baseline mean difference (figure)
prng = np.random.default_rng(20261210)
diffs = np.empty(20000)
for k in range(20000):
    perm = prng.permutation(base)
    diffs[k] = perm[:20].mean() - perm[20:].mean()
edges = np.arange(-13.5, 14.5, 1.0)
counts, _ = np.histogram(diffs, bins=edges)
mids = (edges[:-1] + edges[1:]) / 2
write_csv("fig_balance_hist.csv", ["bin_mid", "count"],
          [[f"{m:.0f}", int(c)] for m, c in zip(mids, counts)])
check("balance histogram counts sum to 20000", int(counts.sum()) == 20000)
log(f"permutation SD of baseline difference {diffs.std(ddof=1):.2f} s; "
    f"P(|diff| >= 3.16) = {(np.abs(diffs) >= 3.16).mean():.3f}")
check("permutation SD near 3.16 s", abs(diffs.std(ddof=1) - 3.16) < 0.25)

# allocation, Python seed 2026 (preserved slide list)
ids = list(range(1, 41))
random.Random(2026).shuffle(ids)
drink_py = sorted(ids[:20])
expected_py = [2, 5, 6, 9, 11, 12, 13, 14, 17, 18, 19, 23, 24, 25, 26,
               28, 31, 36, 37, 39]
check("Python seed-2026 drink IDs match preserved slide list", drink_py == expected_py)
bdiff = base[[i - 1 for i in drink_py]].mean() - \
    base[[i - 1 for i in range(1, 41) if i not in drink_py]].mean()
log(f"Python allocation baseline mean difference (drink-placebo) {bdiff:.2f} s")

# blocked allocation (fast/slow halves by baseline, 10/10 within block)
order = np.argsort(base, kind="stable")
fast = sorted((order[:20] + 1).tolist())
slow = sorted((order[20:] + 1).tolist())
brng = random.Random(2026)
f, s = (order[:20] + 1).tolist(), (order[20:] + 1).tolist()  # ranked order, as in code/
brng.shuffle(f)
brng.shuffle(s)
drink_blocked = sorted(f[:10] + s[:10])
check("blocked allocation: 10 fast + 10 slow in drink arm",
      len([i for i in drink_blocked if i in fast]) == 10 and
      len([i for i in drink_blocked if i in slow]) == 10)
bbdiff = base[[i - 1 for i in drink_blocked]].mean() - \
    base[[i - 1 for i in range(1, 41) if i not in drink_blocked]].mean()
log(f"fast block IDs {fast}")
log(f"blocked drink IDs {drink_blocked}; baseline diff {bbdiff:.2f} s")

# --------------------------------------------------------------- classroom
rng = np.random.default_rng(24)
eff = rng.normal(0, 3.33, 8)
gains = np.round(np.array(
    [rng.normal(12 + (6 if c >= 4 else 0) + eff[c], 10, 25) for c in range(8)]), 1)
rows = []
for c in range(8):
    for j in range(25):
        rows.append([f"C{c+1}", "new_method" if c >= 4 else "usual",
                     j + 1, f"{gains[c, j]:.1f}"])
write_csv("classroom_gain_synthetic.csv",
          ["class_id", "method", "student_id", "gain_points"], rows)
rows = read_csv("classroom_gain_synthetic.csv")
g = np.array([[float(r["gain_points"]) for r in rows if r["class_id"] == f"C{c+1}"]
              for c in range(8)])
check("classroom csv read back: 200 rows, 8 classes x 25, gains match",
      len(rows) == 200 and np.allclose(g, gains))
cm = g.mean(1)
log("class means " + " ".join(f"{v:.2f}" for v in cm))
naive = welch(g[4:].ravel(), g[:4].ravel())
cls = welch(cm[4:], cm[:4])
log(f"naive student-level Welch: diff {naive[0]:.2f}, SE {naive[1]:.2f}, "
    f"t {naive[2]:.2f}, df {naive[3]:.1f}, p {naive[4]:.5f}, "
    f"CI ({naive[5]:.2f}, {naive[6]:.2f})")
log(f"class-level Welch (4v4 means): diff {cls[0]:.2f}, SE {cls[1]:.2f}, "
    f"t {cls[2]:.2f}, df {cls[3]:.2f}, p {cls[4]:.4f}, "
    f"CI ({cls[5]:.2f}, {cls[6]:.2f})")
check("naive p < 0.001 but class-level p > 0.05 (teaching contrast)",
      naive[4] < 0.001 and cls[4] > 0.05)
icc, msb, msw = icc_within(g, [0] * 4 + [1] * 4)
deff = 1 + 24 * icc
log(f"estimated ICC {icc:.3f} (MSB {msb:.2f}, MSW {msw:.2f}); "
    f"DEFF {deff:.2f}; n_eff {200/deff:.1f}; SE inflation {math.sqrt(deff):.2f}")
check("SE ratio naive->class approx sqrt(DEFF) within 25%",
      abs(cls[1] / naive[1] / math.sqrt(deff) - 1) < 0.25)

# stipulated classroom arithmetic preserved from v1.2 slides
check("stipulated rho=0.10: DEFF 3.4, n_eff 58.8, SE inflation 1.84",
      abs(1 + 24 * 0.10 - 3.4) < 1e-12 and round(200 / 3.4, 1) == 58.8
      and round(math.sqrt(3.4), 2) == 1.84)
check("pseudo-replication counts: 10x50=500, 8x25=200",
      10 * 50 == 500 and 8 * 25 == 200)

# figure CSVs: student points (deterministic jitter) + class means
jrng = np.random.default_rng(7)
for name, classes in [("fig_class_usual.csv", range(4)),
                      ("fig_class_new.csv", range(4, 8))]:
    pts = []
    for c in classes:
        for j in range(25):
            pts.append((c + 1 + jrng.uniform(-0.28, 0.28), g[c, j]))
    means = [(c + 1, cm[c]) for c in classes]
    out = []
    for i, (x, y) in enumerate(pts):
        mx, my = means[i] if i < len(means) else ("nan", "nan")
        out.append([f"{x:.3f}", f"{y:.1f}",
                    f"{mx:.0f}" if i < len(means) else "nan",
                    f"{my:.2f}" if i < len(means) else "nan"])
    write_csv(name, ["x", "y", "mean_x", "mean_y"], out)
    back = read_csv(name)
    ys = sorted(float(r["y"]) for r in back)
    check(f"{name}: 100 plotted points match shipped gains; 4 class means",
          len(back) == 100 and np.allclose(ys, sorted(g[list(classes)].ravel()))
          and sum(1 for r in back if r["mean_y"] != "nan") == 4)

write_csv("fig_ci_compare.csv",
          ["y", "estimate", "err_minus", "err_plus"],
          [[2, f"{naive[0]:.2f}", f"{naive[0]-naive[5]:.2f}", f"{naive[6]-naive[0]:.2f}"],
           [1, f"{cls[0]:.2f}", f"{cls[0]-cls[5]:.2f}", f"{cls[6]-cls[0]:.2f}"]])
log("fig_ci_compare rows = naive (y=2) and class-level (y=1) Welch CIs")

# SE-vs-n curve (replication figure)
ns = list(range(5, 161, 5))
write_csv("fig_se_curve.csv", ["n", "rel_se"],
          [[n, f"{math.sqrt(20/n):.4f}"] for n in ns])
write_csv("fig_se_marks.csv", ["n", "rel_se"], [[20, "1.0000"], [80, "0.5000"]])
check("quadrupling n 20->80 halves relative SE",
      abs(math.sqrt(20 / 80) - 0.5) < 1e-12)

# blocking arithmetic preserved from v1.2 slides
check("blocking: sqrt(64/100)=0.80, equivalent size x1.5625",
      abs(math.sqrt(64 / 100) - 0.80) < 1e-12
      and abs(1 / 0.80**2 - 1.5625) < 1e-12)

# ------------------------------------------------- wetland transfer dataset
rng = np.random.default_rng(5003)
eff = rng.normal(0, 4, 12)
wg = np.round(np.array(
    [rng.normal(40 + (8 if c >= 6 else 0) + eff[c], 12, 20) for c in range(12)]), 1)
rows = []
for c in range(12):
    for j in range(20):
        rows.append([f"P{c+1}", "treated" if c >= 6 else "control",
                     j + 1, f"{wg[c, j]:.1f}"])
write_csv("transfer_wetland_synthetic.csv",
          ["plot_id", "treatment", "plant_id", "growth_mm"], rows)
rows = read_csv("transfer_wetland_synthetic.csv")
w = np.array([[float(r["growth_mm"]) for r in rows if r["plot_id"] == f"P{c+1}"]
              for c in range(12)])
check("wetland csv read back: 240 rows, 12 plots x 20, growth matches",
      len(rows) == 240 and np.allclose(w, wg))
pm = w.mean(1)
wnaive, wcls = welch(w[6:].ravel(), w[:6].ravel()), welch(pm[6:], pm[:6])
wicc, _, _ = icc_within(w, [0] * 6 + [1] * 6)
wdeff = 1 + 19 * wicc
log(f"wetland plot means " + " ".join(f"{v:.2f}" for v in pm))
log(f"wetland naive Welch: diff {wnaive[0]:.2f} mm, p {wnaive[4]:.2g}, "
    f"CI ({wnaive[5]:.2f}, {wnaive[6]:.2f})")
log(f"wetland plot-level Welch (6v6): diff {wcls[0]:.2f} mm, SE {wcls[1]:.2f}, "
    f"t {wcls[2]:.2f}, df {wcls[3]:.2f}, p {wcls[4]:.4f}, "
    f"CI ({wcls[5]:.2f}, {wcls[6]:.2f})")
log(f"wetland ICC {wicc:.3f}; DEFF {wdeff:.2f}; n_eff {240/wdeff:.1f}")

# exercise arithmetic (new numbers, separate from worked examples)
check("exercise 2: SD diff sqrt(2*12^2/25)=3.39 s",
      round(math.sqrt(2 * 12**2 / 25), 2) == 3.39)
check("exercise 3: DEFF 1+39*0.05=2.95, n_eff 400/2.95=135.6",
      abs(1 + 39 * 0.05 - 2.95) < 1e-12 and round(400 / 2.95, 1) == 135.6)

# ------------------------------------------- cross-check shipped outputs
def out_text(name):
    p = os.path.join(TOPIC, "outputs", name)
    return open(p).read() if os.path.exists(p) else None


for name in ["allocation_r.txt", "allocation_python.txt",
             "classroom_r.txt", "classroom_python.txt"]:
    txt = out_text(name)
    if txt is None:
        log(f"NOTE outputs/{name} not present yet (run code/ first)")
        continue
    check(f"outputs/{name} states a software version",
          bool(re.search(r"(R version|Python 3\.)", txt)))

txt = out_text("classroom_python.txt")
if txt:
    check("classroom python output contains class-level diff and CI",
          f"{cls[0]:.2f}" in txt and f"{cls[5]:.2f}" in txt)
txt = out_text("allocation_python.txt")
if txt:
    check("allocation python output lists the seed-2026 drink IDs",
          " ".join(map(str, drink_py)) in re.sub(r"[^0-9]+", " ", txt))

with open(os.path.join(HERE, "E1_3_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
log("ALL CHECKS PASSED")
