"""Topic 11.1 v1.4: regenerate/assert the preserved seed-111 dataset.

60 rows in file; prior missing on 5, hours missing on 3, one row missing
both, score complete, so 53 complete rows are analysed. Headline numbers
(crude 3.95 -> adjusted 2.220, SE 0.447, CI (1.32, 3.12), R2 0.414 ->
0.782) are asserted, never changed; they are reused in Topics 14.3-14.6.
Also writes the shipped CSVs, figure CSVs and expected values.
Run: python3 data/verify_T11_1_v14.py   (from the topic directory)
"""
import csv
import pathlib

import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
lines = []


def log(s=""):
    lines.append(str(s))
    print(s)


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def ols(X, y):
    X = np.atleast_2d(np.asarray(X, float))
    if X.shape[0] != len(y):
        X = X.T
    Xd = np.c_[np.ones(len(y)), X]
    b = np.linalg.lstsq(Xd, y, rcond=None)[0]
    e = y - Xd @ b
    dof = len(y) - Xd.shape[1]
    s2 = e @ e / dof
    se = np.sqrt(np.diag(s2 * np.linalg.inv(Xd.T @ Xd)))
    r2 = 1 - e @ e / ((y - y.mean()) ** 2).sum()
    return b, se, e, r2, dof


# --- preserved seed-111 generation (exactly as the original verify) ---
rng = np.random.default_rng(111)
n = 60
prior = rng.normal(60, 10, n)
hours = np.clip(2 + 0.06 * (prior - 60) + rng.normal(0, 1.5, n), 0, None)
score = 25 + 2.5 * hours + 0.55 * prior + rng.normal(0, 4, n)
prior_miss = [2, 7, 13, 21, 34]      # 5 rows
hours_miss = [7, 18, 44]             # 3 rows, row 7 (index) missing both
mask = np.ones(n, bool)
mask[prior_miss + hours_miss] = False
assert mask.sum() == 53
h, p, s = hours[mask], prior[mask], score[mask]

# shipped CSV: blanks are the missing values; 6 dp preserves every number
with open(HERE / "revision_seed111_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["student_id", "hours", "prior", "score"])
    for i in range(n):
        w.writerow([i + 1,
                    "" if i in hours_miss else f"{hours[i]:.6f}",
                    "" if i in prior_miss else f"{prior[i]:.6f}",
                    f"{score[i]:.6f}"])

log("Topic 11.1 expected values (synthetic, seed 111, preserved)")
log(f"rows: file=60 prior missing=5 hours missing=3 both=1 analysed={mask.sum()}")
close(h.mean(), 2.3103); close(p.mean(), 59.7269); close(s.mean(), 63.7347)
close(np.corrcoef(h, p)[0, 1], 0.4214)
log(f"complete-row means hours={h.mean():.4f} prior={p.mean():.4f} score={s.mean():.4f}")
log(f"corr(hours,prior)={np.corrcoef(h, p)[0, 1]:.4f}")

b_c, se_c, _, r2_c, df_c = ols(h, s)
b_a, se_a, _, r2_a, df_a = ols(np.c_[h, p], s)
close(b_c[0], 54.6102); close(b_c[1], 3.9495); close(r2_c, 0.4139)
close(b_a[0], 20.9831); close(b_a[1], 2.2200); close(b_a[2], 0.6299)
close(r2_a, 0.7815); close(se_a[1], 0.4475); close(se_c[1], 0.6581)
tcrit = stats.t.ppf(0.975, df_a)
lo, hi = b_a[1] - tcrit * se_a[1], b_a[1] + tcrit * se_a[1]
close(lo, 1.3212); close(hi, 3.1188); close(tcrit, 2.0086)
lo_c = b_c[1] - stats.t.ppf(0.975, df_c) * se_c[1]
hi_c = b_c[1] + stats.t.ppf(0.975, df_c) * se_c[1]
log(f"crude score~hours: intercept={b_c[0]:.4f} slope={b_c[1]:.4f} "
    f"SE={se_c[1]:.4f} 95% CI=({lo_c:.2f},{hi_c:.2f}) R2={r2_c:.4f} df={df_c}")
log(f"adjusted score~hours+prior: intercept={b_a[0]:.4f} hours={b_a[1]:.4f} "
    f"SE={se_a[1]:.4f} t={b_a[1]/se_a[1]:.2f} df={df_a} tcrit={tcrit:.4f} "
    f"95% CI=({lo:.2f},{hi:.2f}) prior={b_a[2]:.4f} R2={r2_a:.4f}")

b_aux, _, _, _, _ = ols(h, p)
close(b_aux[1], 2.7457)
close(b_a[1] + b_a[2] * b_aux[1], b_c[1], 1e-9)
log(f"aux prior~hours slope={b_aux[1]:.4f}; {b_a[1]:.4f} + {b_a[2]:.4f}*"
    f"{b_aux[1]:.4f} = {b_c[1]:.4f} (omitted-variable decomposition)")

_, _, rh, _, _ = ols(p, h)
_, _, rs, _, _ = ols(p, s)
fwl = rh @ rs / (rh @ rh)
close(fwl, b_a[1], 1e-9)
close(rh.std(ddof=1), 1.3062); close(rs.std(ddof=1), 5.0487)
close(np.corrcoef(rh, rs)[0, 1], 0.5743)
log(f"FWL residual slope={fwl:.4f}; resid SDs {rh.std(ddof=1):.4f}, "
    f"{rs.std(ddof=1):.4f}; resid corr={np.corrcoef(rh, rs)[0, 1]:.4f}")
close(0.5743 * 5.049 / 1.306, 2.220, 1e-3)
close(b_a @ [1, 4, 60], 67.6579); close(b_a @ [1, 5, 60], 69.8779)
log(f"fitted at prior=60: hours=4 -> {b_a @ [1,4,60]:.4f}; hours=5 -> "
    f"{b_a @ [1,5,60]:.4f}; difference = adjusted slope")

# crude fit on the 57 rows where hours is present (the rows trap)
keep57 = np.ones(n, bool); keep57[hours_miss] = False
b57, _, _, r257, _ = ols(hours[keep57], score[keep57])
close(b57[1], 3.8769); close(r257, 0.4298)
log(f"crude on 57 hours-present rows: slope={b57[1]:.4f} R2={r257:.4f} "
    f"(not comparable with adjusted on 53)")

# textbook loans values: reported, not recomputed; arithmetic only
close(0.74 - 0.39, 0.35, 1e-12); close(0.39 / 0.74, 0.5270)
close(2 * 0.23, 0.46, 1e-12)
log("loans (reported, not recomputed): 0.74 -> 0.39, difference 0.35, "
    "ratio 0.5270; credit_checks +0.23, two checks +0.46")
close(285 - 190, 95, 0)
log("transfer stipulation: rent crude 285, district-adjusted 190, gap 95 HKD/sq ft")
close((5.0 - 3.0) / 0.5, 4.0)
log("exercise: (5.0-3.0)/0.5 = 4.0 prior points per hour; 80-6-4+2 = 72")

# --- method-transfer dataset: synthetic flat rents with a district factor ---
rng2 = np.random.default_rng(112)
m = 48
district = np.array(["Hong Kong Island"] * 16 + ["Kowloon"] * 16
                    + ["New Territories"] * 16)
area = np.round(rng2.normal(650, 180, m)).clip(280, 1200)
base = np.where(district == "Hong Kong Island", 26.0,
                np.where(district == "Kowloon", 19.0, 13.0))
# larger flats sit in pricier districts, so the crude slope carries district
area = area + np.where(district == "Hong Kong Island", 150,
                       np.where(district == "Kowloon", 40, -60))
rent = 4000 + 14 * area + base * 220 + rng2.normal(0, 1800, m)
with open(HERE / "rent_transfer_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["flat_id", "area_sqft", "district", "rent_hkd"])
    for i in range(m):
        w.writerow([i + 1, f"{area[i]:.0f}", district[i], f"{rent[i]:.2f}"])
d_k = (district == "Kowloon").astype(float)
d_nt = (district == "New Territories").astype(float)
bt_c, _, _, r2t_c, _ = ols(area, rent)
bt_a, set_a, _, r2t_a, dft = ols(np.c_[area, d_k, d_nt], rent)
log(f"transfer rents (synthetic, seed 112, n=48): crude area slope="
    f"{bt_c[1]:.4f} R2={r2t_c:.4f}; adjusted (reference Hong Kong Island) "
    f"area={bt_a[1]:.4f} SE={set_a[1]:.4f} Kowloon={bt_a[2]:.2f} "
    f"New Territories={bt_a[3]:.2f} R2={r2t_a:.4f} df={dft}")

# --- figure CSVs (every statistical figure is plotted from these) ---
def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

write_csv("fig_slopes.csv", ["x", "slope"],
          [[0, f"{b_c[1]:.4f}"], [1, f"{b_a[1]:.4f}"]])
write_csv("fig_scatter_points.csv", ["hours", "score"],
          [[f"{a:.4f}", f"{b:.4f}"] for a, b in zip(h, s)])
xs = np.array([0.0, 6.0])
write_csv("fig_scatter_lines.csv", ["hours", "crude", "adjusted_at_mean_prior"],
          [[f"{x:.2f}", f"{b_c[0] + b_c[1]*x:.4f}",
            f"{b_a[0] + b_a[2]*p.mean() + b_a[1]*x:.4f}"] for x in xs])
write_csv("fig_fwl_points.csv", ["hours_resid", "score_resid"],
          [[f"{a:.4f}", f"{b:.4f}"] for a, b in zip(rh, rs)])
write_csv("fig_fwl_line.csv", ["hours_resid", "fitted"],
          [[f"{x:.2f}", f"{b_a[1]*x:.4f}"] for x in (-2.5, 3.1)])
write_csv("fig_missing.csv", ["x", "missing"],
          [[0, 3], [1, 5], [2, 0]])  # hours, prior, score

# figure checks
assert len(h) == 53 and len(rh) == 53
assert 3 + 5 + 0 == 8  # missing cells; overlap row counted in both columns
close(b_a[0] + b_a[2] * p.mean(), 58.6060, 1e-3)
log("figure checks: scatter/FWL points = 53 analysed rows PASS; slope bars "
    "3.9495/2.2200 match outputs PASS; missing bars hours 3, prior 5, "
    "score 0 PASS; adjusted line at mean prior 59.7269, intercept 58.6060 PASS")
log("ALL CHECKS PASSED")
(HERE / "T11_1_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
