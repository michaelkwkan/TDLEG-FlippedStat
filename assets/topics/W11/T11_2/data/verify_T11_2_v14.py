#!/usr/bin/env python3
"""Topic 11.2 v1.4: generate shipped CSVs + figure CSVs, verify every number.

Faculty/tutoring data regenerate the exact seeded constructions of
topics/W11/data/verify_T11_2_T11_4.py (seeds 112 / 1123), so all v1.2
numbers are preserved. Transfer/exercise data are new (seeds 1124/1125).
Run: python3 data/verify_T11_2_v14.py   (from the topic folder)
Writes data/*.csv, data/T11_2_v14_expected_values.txt; asserts read-back.
"""
import csv
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
OUT = []


def log(s=""):
    OUT.append(str(s)); print(s)


def close(a, b, tol=0.01):
    assert abs(a - b) <= tol, (a, b)


def ols(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b
    s2 = r @ r / (len(y) - X.shape[1])
    cov = s2 * np.linalg.inv(X.T @ X)
    r2 = 1 - r @ r / ((y - y.mean()) @ (y - y.mean()))
    return b, np.sqrt(np.diag(cov)), cov, r2, X @ b, r


def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)
    with (HERE / name).open(newline="") as fh:  # read back asserted
        back = list(csv.reader(fh))
    assert back[0] == header and len(back) == len(rows) + 1, name
    return back


# ---------------- faculty survey (seed 112, as v1.2) ----------------
rng = np.random.default_rng(112)
n = 90
x = rng.uniform(2, 12, n)
g = rng.choice(3, n, p=[.4, .35, .25])          # 0 Arts 1 Science 2 Medicine
y = 40 + 4 * x + np.array([0, 6, 10])[g] + rng.normal(0, 3, n)
names = ["Arts", "Science", "Medicine"]
write_csv("faculty_synthetic.csv", ["score", "hours", "faculty"],
          [[f"{y[i]:.4f}", f"{x[i]:.4f}", names[g[i]]] for i in range(n)])
counts = [int((g == i).sum()) for i in range(3)]
means = [y[g == i].mean() for i in range(3)]
assert counts == [31, 33, 26] and sum(counts) == n
for m, e in zip(means, [68.07, 74.41, 80.90]):
    close(m, e)
log(f"faculty n={n} counts Arts/Science/Medicine={counts} sum={sum(counts)}")
log("group means " + " ".join(f"{m:.2f}" for m in means))
D = np.column_stack([(g == 1), (g == 2)]).astype(float)
b, se, cov, r2, fit, resid = ols(np.column_stack([np.ones(n), D]), y)
log("dummy-only coefs " + " ".join(f"{v:.2f}" for v in b) + f" R2={r2:.3f}")
for v, e in zip(b, [68.07, 6.35, 12.83]):
    close(v, e)
close(r2, 0.163, 0.001)
for i in range(3):
    assert np.allclose(fit[g == i], means[i])
b2, se2, cov2, r22, fit2, resid2 = ols(np.column_stack([np.ones(n), x, D]), y)
log("with-hours coefs " + " ".join(f"{v:.2f}" for v in b2)
    + " SEs " + " ".join(f"{v:.2f}" for v in se2) + f" R2={r22:.3f}")
for v, e in zip(b2, [40.33, 4.00, 5.80, 10.19]):
    close(v, e)
close(r22, 0.953, 0.001)
pred6 = [b2[0] + 6 * b2[1] + c for c in (0, b2[2], b2[3])]
log("predicted at 6h " + " ".join(f"{v:.1f}" for v in pred6))
for v, e in zip(pred6, [64.3, 70.1, 74.5]):
    close(v, e, 0.05)
# Medicine-minus-Science contrast with its SE (from covariance)
est = b2[3] - b2[2]
se_con = np.sqrt(cov2[3, 3] + cov2[2, 2] - 2 * cov2[3, 2])
log(f"Medicine-Science contrast {est:.2f} SE {se_con:.2f}")
close(est, 4.39)
# reference switches: identical fitted values
for ref, cols in [("Medicine", [(g == 0), (g == 1)]),
                  ("Science", [(g == 0), (g == 2)])]:
    Dm = np.column_stack(cols).astype(float)
    bm, _, _, _, fitm, _ = ols(np.column_stack([np.ones(n), x, Dm]), y)
    log(f"{ref}-reference coefs " + " ".join(f"{v:.2f}" for v in bm)
        + f" max|fit diff|={np.max(np.abs(fitm - fit2)):.2e}")
    assert np.allclose(fitm, fit2)
close(b2[0] + b2[2], 46.13)          # Science-reference intercept
# dummy trap
Xfull = np.column_stack([np.ones(n), (g == 0), (g == 1), (g == 2)]).astype(float)
assert Xfull.shape[1] == 4 and np.linalg.matrix_rank(Xfull) == 3
log("dummy trap: 4 columns, rank 3")
# residual checks quoted in Part B
rsd = [resid2[g == i].std(ddof=1) for i in range(3)]
log("residual SD by faculty " + " ".join(f"{v:.2f}" for v in rsd)
    + f" overall {resid2.std(ddof=1):.2f}")
# textbook / IMS arithmetic (own synthetic HK figures; IMS credited at end)
close(260 - 180, 80, 1e-9); close(42.9 + 10.9, 53.8, 1e-9)
log("textbook gap 80 HKD; IMS-adapted 42.9+10.9=53.8")

# ---------------- tutoring interaction (seed 1123, as v1.2) ----------------
rng = np.random.default_rng(1123)
n = 120; xt = rng.uniform(0, 10, n); d = rng.binomial(1, .5, n)
yt = 50 + 3 * xt + 2 * d + 1.5 * xt * d + rng.normal(0, 2.5, n)
write_csv("tutoring_synthetic.csv", ["score", "hours", "tutored"],
          [[f"{yt[i]:.4f}", f"{xt[i]:.4f}", int(d[i])] for i in range(n)])
assert d.sum() == 55
bi, sei, _, r2i, _, _ = ols(np.column_stack([np.ones(n), xt, d, xt * d]), yt)
log(f"tutoring n={n} tutored={int(d.sum())} coefs "
    + " ".join(f"{v:.2f}" for v in bi) + f" R2={r2i:.3f}")
for v, e in zip(bi, [49.22, 3.11, 3.42, 1.30]):
    close(v, e)
close(r2i, 0.952, 0.001)
for xv in (2, 6, 8):
    log(f"sample gap at x={xv}: {bi[2] + bi[3] * xv:.2f}; "
        f"teaching-model gap {2 + 1.5 * xv:.0f}")
close(bi[2] + 6 * bi[3], 11.22, 0.02)   # centred-at-6 sample gap
log(f"slopes sample: untutored {bi[1]:.2f}, tutored {bi[1] + bi[3]:.2f}")

# ---------------- method-transfer dataset (new, seed 1124) ----------------
rng = np.random.default_rng(1124)
n = 72
dist = rng.uniform(2, 18, n)
bus = rng.binomial(1, .5, n)
mins = 8 + 3.2 * dist + 6 * bus - 0.8 * dist * bus + rng.normal(0, 2, n)
write_csv("commute_transfer_synthetic.csv",
          ["minutes", "distance_km", "mode"],
          [[f"{mins[i]:.4f}", f"{dist[i]:.4f}",
            "bus" if bus[i] else "mtr"] for i in range(n)])
bt, set_, _, r2t, _, _ = ols(
    np.column_stack([np.ones(n), dist, bus, dist * bus]), mins)
log(f"transfer n={n} bus={int(bus.sum())} mtr={int(n - bus.sum())} "
    "coefs(mtr ref) " + " ".join(f"{v:.2f}" for v in bt) + f" R2={r2t:.3f}")
log(f"transfer slopes mtr {bt[1]:.2f} bus {bt[1] + bt[3]:.2f}; "
    f"gap bus-mtr at 5km {bt[2] + 5 * bt[3]:.2f}, at 10km {bt[2] + 10 * bt[3]:.2f}")
bb, _, _, _, fitb, _ = ols(
    np.column_stack([np.ones(n), dist, 1 - bus, dist * (1 - bus)]), mins)
log("transfer coefs(bus ref, the alphabetical default) "
    + " ".join(f"{v:.2f}" for v in bb))
# alphabetical default reference is "bus", not the natural "mtr"
assert sorted(["mtr", "bus"])[0] == "bus"
log("transfer alphabetical default reference = bus (not mtr)")

# ---------------- exercise numbers (new data, separate from examples) -------
# Ex1 hall means; Ex2 interaction model; Ex5 refusal claim
close(66.8 - 71.2, -4.4, 1e-9); close(75.5 - 71.2, 4.3, 1e-9)
close(75.5 - 66.8, 8.7, 1e-9)
log("ex1 halls A/B/C means 71.2/66.8/75.5: A-ref coefs -4.4, +4.3; C-B 8.7")
close(1.8 - 0.6, 1.2, 1e-9); close(5 - 0.6 * 5, 2.0, 1e-9)
log("ex2 model 24+1.8x+5D-0.6xD: slopes 1.8/1.2, gap 5 at x=0, 2 at x=5")

# ---------------- figure CSVs (plotted with \\addplot table only) ----------
# Fig 1: group-mean bars (one series); counts asserted to sum to 90 above.
write_csv("fig_group_means.csv", ["cat", "mean"],
          [[i + 1, f"{means[i]:.2f}"] for i in range(3)])
# Fig 2: parallel fitted lines + scatter split by faculty
grid = np.linspace(2, 12, 21)
write_csv("fig_parallel_lines.csv", ["x", "arts", "science", "medicine"],
          [[f"{v:.2f}", f"{b2[0] + b2[1] * v:.3f}",
            f"{b2[0] + b2[2] + b2[1] * v:.3f}",
            f"{b2[0] + b2[3] + b2[1] * v:.3f}"] for v in grid])
for i, nm in enumerate(["arts", "science", "medicine"]):
    write_csv(f"fig_scatter_{nm}.csv", ["x", "y"],
              [[f"{x[j]:.4f}", f"{y[j]:.4f}"] for j in range(90)
               if g[j] == i])
# Fig 3: interaction teaching-model lines + tutoring scatter split
grid = np.linspace(0, 10, 21)
write_csv("fig_interaction_lines.csv", ["x", "untutored", "tutored"],
          [[f"{v:.2f}", f"{50 + 3 * v:.3f}", f"{52 + 4.5 * v:.3f}"]
           for v in grid])
for val, nm in [(0, "untutored"), (1, "tutored")]:
    write_csv(f"fig_scatter_{nm}.csv", ["x", "y"],
              [[f"{xt[j]:.4f}", f"{yt[j]:.4f}"] for j in range(120)
               if d[j] == val])
# figure checks: endpoints/annotations match the fitted numbers above
close(b2[0] + b2[1] * 6, pred6[0], 1e-9)
close((52 + 4.5 * 2) - (50 + 3 * 2), 5, 1e-9)
close((52 + 4.5 * 8) - (50 + 3 * 8), 14, 1e-9)
log("figure checks: bar counts sum 90; line values at x=6 match predictions; "
    "interaction gaps 5 (x=2) and 14 (x=8); scatter rows = shipped data")
log("ALL CHECKS PASSED")
(HERE / "T11_2_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
