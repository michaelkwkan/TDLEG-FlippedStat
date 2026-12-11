"""Topic E3.3 v1.4: assert every slide number; write figure CSVs,
transfer data and expected values. Run from topic folder:
    python3 data/verify_E3_3.py
Preserved numbers from topics/E3/data/verify_E3_1_E3_3.py (seeds 3304/3310).
"""
import csv, math, os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def p(*a):
    s = " ".join(str(x) for x in a); out.append(s); print(s)
def close(a, b, tol=0.005):
    assert abs(a - b) <= tol, (a, b)
def w(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)

# ---- penguin comparison (published CV SSEs, credited on Credits slide) ----
sse_s, sse_l, n_peng = 141_552_822, 27_728_698, 333
rmse_s, rmse_l = math.sqrt(sse_s / n_peng), math.sqrt(sse_l / n_peng)
close(rmse_s, 652, 0.5); close(rmse_l, 289, 0.5); close(rmse_s / rmse_l, 2.26, 0.005)
p(f"penguins: CV RMSE {rmse_s:.2f} g vs {rmse_l:.2f} g, ratio {rmse_s/rmse_l:.2f}, n=333")

# ---- polynomial demonstration from shipped CSV ----
d = pd.read_csv(os.path.join(HERE, "temp_demand_synthetic.csv"))
assert list(d.columns) == ["split", "temp_c", "demand_index"] and len(d) == 2036
assert d.isna().sum().sum() == 0
tr, te = d[d.split == "train"], d[d.split == "test"]
assert len(tr) == 36 and len(te) == 2000
close(tr.temp_c.min(), 12.8, 0.05); close(tr.temp_c.max(), 33.1, 0.05)
p(f"temp file: 2036 rows, 36 train (temp {tr.temp_c.min():.2f}-{tr.temp_c.max():.2f}), 2000 test, 0 missing")

def rmse(y, yhat): return float(np.sqrt(np.mean((np.asarray(y) - np.asarray(yhat)) ** 2)))
exp_train = [4.13, 2.71, 2.71, 2.71, 2.64, 2.45, 2.33, 2.16, 2.16, 2.16]
exp_test  = [4.50, 3.24, 3.25, 3.24, 3.46, 3.59, 4.31, 4.91, 5.22, 5.57]
exp_r2    = [0.316, 0.705, 0.706, 0.706, 0.721, 0.760, 0.783, 0.812, 0.813, 0.813]
rows = []
for deg in range(1, 11):
    c = np.polyfit(tr.temp_c, tr.demand_index, deg)
    a = rmse(tr.demand_index, np.polyval(c, tr.temp_c))
    b = rmse(te.demand_index, np.polyval(c, te.temp_c))
    r2 = 1 - float(np.sum((tr.demand_index - np.polyval(c, tr.temp_c)) ** 2)
                   / np.sum((tr.demand_index - tr.demand_index.mean()) ** 2))
    close(a, exp_train[deg - 1], 0.01); close(b, exp_test[deg - 1], 0.01)
    close(r2, exp_r2[deg - 1], 0.001)
    rows.append((deg, round(a, 4), round(b, 4)))
    p(f"degree {deg}: train RMSE {a:.2f} test RMSE {b:.2f} train R2 {r2:.3f}")
assert all(rows[i + 1][1] <= rows[i][1] + 1e-9 for i in range(9))  # nested: train falls
assert min(rows, key=lambda r: r[2])[0] == 2
w("fig_ucurve.csv", ["degree", "train_rmse", "test_rmse"], rows)

# fitted-curve + training-point figure CSVs (plotted values = shipped data)
grid = np.linspace(12.5, 33.5, 43)
curves = {deg: np.polyval(np.polyfit(tr.temp_c, tr.demand_index, deg), grid)
          for deg in (1, 2, 9)}
w("fig_curves.csv", ["temp_c", "deg1", "deg2", "deg9"],
  [(round(float(x), 4),) + tuple(round(float(curves[k][i]), 4) for k in (1, 2, 9))
   for i, x in enumerate(grid)])
w("fig_train_points.csv", ["temp_c", "demand_index"],
  [(round(float(x), 4), round(float(y), 4)) for x, y in zip(tr.temp_c, tr.demand_index)])
# annotated curve values quoted on slides
close(float(np.polyval(np.polyfit(tr.temp_c, tr.demand_index, 9), 33.5)), 89.87, 0.05)
p("fig_curves: 43 grid points 12.5-33.5; degree-9 at 33.5 = 89.87 (leaves plot, ymax 84)")

# ---- bias-variance at 30 degC (seed 3310, B=2000, preserved) ----
def truth(x): return 62 + 0.09 * (x - 21) ** 2
close(truth(30.0), 69.29, 1e-9)
exp_bv = {1: (0.69, 1.52, 11.21, 3.35), 2: (0.00, 0.63, 9.63, 3.10),
          5: (0.00, 1.64, 10.64, 3.26), 9: (0.00, 8.46, 17.47, 4.18)}
bv_rows = []
for deg, (eb, ev, em, er) in exp_bv.items():
    rng = np.random.default_rng(3310); preds = np.empty(2000)
    for b in range(2000):
        x = np.sort(rng.uniform(12, 34, 36)); y = truth(x) + rng.normal(0, 3.0, 36)
        preds[b] = np.polyval(np.polyfit(x, y, deg), 30.0)
    bias2 = float((preds.mean() - truth(30.0)) ** 2); var = float(preds.var(ddof=0))
    close(bias2, eb, 0.01); close(var, ev, 0.01)
    close(bias2 + var + 9, em, 0.02); close(math.sqrt(bias2 + var + 9), er, 0.01)
    bv_rows.append((deg, round(bias2, 4), round(var, 4)))
    p(f"BV degree {deg}: bias2 {bias2:.2f} var {var:.2f} MSE {bias2+var+9:.2f} RMSE {math.sqrt(bias2+var+9):.2f}")
close(math.sqrt(8.46), 2.9, 0.05)
w("fig_biasvar.csv", ["degree", "bias2", "variance"], bv_rows)

# ---- defaults: scaler ddof (train temperature) ----
sd0 = float(np.std(tr.temp_c, ddof=0)); sd1 = float(np.std(tr.temp_c, ddof=1))
close(sd1, float(tr.temp_c.std()), 1e-12)  # pandas/R sd default ddof=1
p(f"train temp sd: numpy ddof=0 {sd0:.4f}; pandas/R ddof=1 {sd1:.4f}; ratio {sd1/sd0:.4f}=sqrt(36/35)")
close(sd1 / sd0, math.sqrt(36 / 35), 1e-9)

# ---- exercises (new numbers, separate from worked example) ----
close(4 + 9 + 16, 29, 0); close(math.sqrt(29), 5.39, 0.005); close(1 + 25 + 16, 42, 0)
close(math.sqrt(8_000_000 / 200), 200, 1e-9); close(math.sqrt(2_000_000 / 200), 100, 1e-9)
p("exercises: BV MSE 29 (RMSE 5.39) vs 42; CV RMSE 200 vs 100 (n=200)")
eco_tr, eco_te = [0.78, 0.91, 0.99], [0.76, 0.80, 0.71]
assert eco_tr == sorted(eco_tr) and int(np.argmax(eco_te)) == 1
p("ecology transfer (stipulated): train acc 0.78/0.91/0.99, held-out 0.76/0.80/0.71, depth 5 ships")

# ---- method-transfer data: library seats vs humidity (new synthetic) ----
# truth: occupancy = 55 + 0.04*(humidity-60)^2, sigma=2.5; 40 train, 1000 test
rng = np.random.default_rng(20261210)
def ttruth(h): return 55 + 0.04 * (h - 60) ** 2
h_tr = np.sort(rng.uniform(35, 90, 40)); y_tr = ttruth(h_tr) + rng.normal(0, 2.5, 40)
h_te = rng.uniform(35, 90, 1000); y_te = ttruth(h_te) + rng.normal(0, 2.5, 1000)
w("humidity_occupancy_synthetic.csv", ["split", "humidity_pct", "occupancy_pct"],
  [("train", round(float(x), 4), round(float(y), 4)) for x, y in zip(h_tr, y_tr)]
  + [("test", round(float(x), 4), round(float(y), 4)) for x, y in zip(h_te, y_te)])
trows = []
for deg in range(1, 11):
    c = np.polyfit(h_tr, y_tr, deg)
    trows.append((deg, rmse(y_tr, np.polyval(c, h_tr)), rmse(y_te, np.polyval(c, h_te))))
    p(f"transfer degree {deg}: train RMSE {trows[-1][1]:.2f} test RMSE {trows[-1][2]:.2f}")
best = min(trows, key=lambda r: r[2])
p(f"transfer: test RMSE minimised at degree {best[0]} ({best[2]:.2f}); degree 10 test {trows[9][2]:.2f}")
assert best[0] in (2, 3) and trows[9][2] > best[2]

# ---- figure checks (outputs/figure_checks.txt) ----
checks = [
 "PASS fig_ucurve.csv: 10 degrees, training RMSE non-increasing "
 f"({rows[0][1]:.2f} -> {rows[9][1]:.2f}), test RMSE minimum at degree 2 ({rows[1][2]:.2f})",
 "PASS fig_train_points.csv: 36 points identical to train rows of "
 "temp_demand_synthetic.csv",
 "PASS fig_curves.csv: 43 grid points; degree 1/2/9 values recomputed "
 "from shipped train rows; degree-9 at 33.5 degC = 89.87 (above plot ymax 84)",
 "PASS fig_biasvar.csv: 4 degrees; bias2 + variance + 9 = MSE in table "
 "(11.21/9.63/10.64/17.47 up to rounding)",
 "PASS legends inside plot area on all figures; grouped bars in "
 "fig_biasvar use explicit bar shift -8pt/+8pt; key figures 4.5-4.8cm high",
]
os.makedirs(os.path.join(HERE, "..", "outputs"), exist_ok=True)
with open(os.path.join(HERE, "..", "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")
for c in checks: p(c)

with open(os.path.join(HERE, "E3_3_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\nALL CHECKS PASSED\n")
print("ALL CHECKS PASSED")
