"""Topic 10.1 v1.4 verification: generates every dataset and figure CSV,
asserts every number quoted on the slides, writes expected values and
figure checks. Run from the topic folder:
    python3 data/verify_T10_1_v14.py
Pinned environment: Python 3.12.3, numpy 1.26.4, pandas 2.1.4, scipy 1.11.4.
"""
import platform
import numpy as np
import pandas as pd
import scipy
from scipy import stats

print("Python", platform.python_version(), "| numpy", np.__version__,
      "| pandas", pd.__version__, "| scipy", scipy.__version__)
import warnings
if platform.python_version() != "3.12.3" or (np.__version__, pd.__version__, scipy.__version__) != ("1.26.4", "2.1.4", "1.11.4"):
    warnings.warn("environment differs from pinned Python 3.12.3/numpy 1.26.4/pandas 2.1.4/scipy 1.11.4; versions recorded in expected values")

checks = []
def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, name

def ols(x, y):
    b, a = np.polyfit(x, y, 1)
    return a, b

# ---- main synthetic study-hours data (kept from v1.2, verified) ----
x = np.arange(1, 13, dtype=float)
y = np.array([49, 39, 54, 52, 51, 69, 60, 70, 77, 67, 82, 80], dtype=float)
study = pd.DataFrame({"student_id": np.arange(1, 13),
                      "study_hours": x.astype(int), "quiz_score": y.astype(int)})
study.to_csv("data/study_hours_synthetic.csv", index=False)
back = pd.read_csv("data/study_hours_synthetic.csv")
assert back.equals(study) and len(back) == 12 and back.isna().sum().sum() == 0

a, b = ols(x, y)
resid = y - (a + b * x)
signs = "".join("+" if r > 0 else "-" for r in resid)
se_n2 = np.sqrt((resid ** 2).sum() / (len(x) - 2))
check("study means", abs(x.mean() - 6.5) < 1e-12 and abs(y.mean() - 62.5) < 1e-12)
check("study line a,b", abs(a - 39.9545454545) < 1e-9 and abs(b - 3.4685314685) < 1e-9,
      f"a={a:.4f} b={b:.4f}")
check("fitted at xbar = ybar", abs(a + b * 6.5 - 62.5) < 1e-9)
check("fitted/residual at x=6", abs(a + b * 6 - 60.7657) < 5e-5 and abs(resid[5] - 8.2343) < 5e-5)
check("residual signs", signs == "+-+--+-++-+-", signs)
check("residuals sum to zero", abs(resid.sum()) < 1e-9)
check("residual SD n-2 vs ddof=1", abs(se_n2 - 5.9212) < 5e-5
      and abs(resid.std(ddof=1) - 5.6457) < 5e-5, f"{se_n2:.4f} vs {resid.std(ddof=1):.4f}")
check("mean |resid| halves", abs(np.abs(resid[:6]).mean() - 5.5781) < 5e-5
      and abs(np.abs(resid[6:]).mean() - 4.2448) < 5e-5)
check("predict x=9 (exercise)", abs(a + 9 * b - 71.1713) < 5e-5, f"{a + 9*b:.4f}")
check("predict x=20 (follow-up/audit)", abs(a + 20 * b - 109.3252) < 5e-5)
b_drop, a_drop = np.polyfit(x[:-1], y[:-1], 1)
check("refit without student 12", abs(a_drop - 39.5818) < 5e-5 and abs(b_drop - 3.5545) < 5e-5,
      f"a={a_drop:.4f} b={b_drop:.4f}")
lr = stats.linregress(x, y)
check("scipy linregress agrees", abs(lr.slope - b) < 1e-12 and abs(lr.intercept - a) < 1e-12)

# ---- bent-mean schematic ----
xb = np.arange(0, 11, dtype=float)
yb = np.array([30, 42, 51, 58, 63, 67, 70, 72, 74, 75, 76], dtype=float)
pd.DataFrame({"study_hours": xb.astype(int), "mean_score": yb.astype(int)}
             ).to_csv("data/bent_means_synthetic.csv", index=False)
ab, bb = ols(xb, yb)
bent_signs = "".join("+" if r > 0 else "-" for r in yb - (ab + bb * xb))
check("bent line and sign run", abs(ab - 40.4545) < 5e-5 and abs(bb - 4.2364) < 5e-5
      and bent_signs == "--++++++---", f"a={ab:.4f} b={bb:.4f} {bent_signs}")

# ---- equal-variance / fan schematic panels (line 15 + 3x) ----
eq = [(1, 21), (2, 17), (3, 27), (4, 23), (5, 33), (6, 29), (7, 39), (8, 35), (9, 45)]
fan = [(1, 19), (2, 20), (3, 25), (4, 22), (5, 38), (6, 26), (7, 46), (8, 30), (9, 55), (9, 31)]
panels = pd.DataFrame(
    [{"panel": "equal", "x": i, "y": j} for i, j in eq]
    + [{"panel": "fan", "x": i, "y": j} for i, j in fan])
panels.to_csv("data/spread_panels_synthetic.csv", index=False)
eq_res = [j - (15 + 3 * i) for i, j in eq]
check("equal panel |resid| in 3..4", all(3 <= abs(r) <= 4 for r in eq_res), str(eq_res))
fan_lo = [abs(j - (15 + 3 * i)) for i, j in fan if i <= 4]
fan_hi = [abs(j - (15 + 3 * i)) for i, j in fan if i >= 7]
check("fan spread grows", max(fan_lo) <= 5 and max(fan_hi) >= 13,
      f"max|r| x<=4: {max(fan_lo)}, x>=7: {max(fan_hi)}")

# ---- normal slices, sigma = 6, centres on the fitted line ----
centres = {3.0: a + 3 * b, 6.5: a + 6.5 * b, 10.0: a + 10 * b}
check("slice centres", all(abs(c - e) < 0.05 for c, e in
      zip(centres.values(), [50.4, 62.5, 74.6])), str([round(c, 2) for c in centres.values()]))

# ---- sensor transfer example (kept from v1.2) ----
xs = np.array([0, 10, 20, 30, 40], dtype=float)
ys = np.array([1.2, 11.0, 20.8, 31.5, 41.1])
pd.DataFrame({"true_temp_c": xs.astype(int), "reading_c": ys}
             ).to_csv("data/sensor_synthetic.csv", index=False)
as_, bs = ols(xs, ys)
check("sensor line", abs(as_ - 1.06) < 1e-9 and abs(bs - 1.003) < 1e-9
      and abs(as_ + 25 * bs - 26.135) < 1e-9, f"a={as_:.4f} b={bs:.4f} pred25={as_+25*bs:.4f}")
check("sensor residuals", np.allclose(ys - (as_ + bs * xs),
      [0.14, -0.09, -0.32, 0.35, -0.08], atol=1e-9))

# ---- IMS possum line (adapted, credited; arithmetic only) ----
check("possum prediction", abs(41 + 0.59 * 80 - 88.2) < 1e-9)

# ---- method-transfer dataset: delivery distance vs time ----
xt = np.arange(1, 15, dtype=float)
yt = np.array([9, 12, 14, 19, 21, 24, 29, 31, 34, 39, 41, 44, 49, 52], dtype=float)
transfer = pd.DataFrame({"trip_id": np.arange(1, 15), "distance_km": xt.astype(int),
                         "minutes": yt.astype(int)})
transfer.to_csv("data/delivery_transfer_synthetic.csv", index=False)
assert pd.read_csv("data/delivery_transfer_synthetic.csv").equals(transfer)
at, bt = ols(xt, yt)
rt = yt - (at + bt * xt)
t_signs = "".join("+" if r > 0 else "-" for r in rt)
t_se = np.sqrt((rt ** 2).sum() / (len(xt) - 2))
check("transfer line", abs(at - 4.9341) < 5e-5 and abs(bt - 3.3231) < 5e-5,
      f"a={at:.4f} b={bt:.4f}")
check("transfer signs/SD", t_signs == "++-+--+--+--++" and abs(t_se - 0.7889) < 5e-5
      and abs(rt.std(ddof=1) - 0.7579) < 5e-5, f"{t_signs} {t_se:.4f} vs {rt.std(ddof=1):.4f}")
check("transfer fitted at xbar", abs(at + bt * 7.5 - yt.mean()) < 1e-9
      and abs(yt.mean() - 29.8571) < 5e-5)

# ---- figure CSVs (plotted with \addplot table; no hand-typed values) ----
def line_csv(fname, x0, x1, aa, bb_):
    pd.DataFrame({"x": [x0, x1], "y": [aa + bb_ * x0, aa + bb_ * x1]}
                 ).to_csv(fname, index=False)

pd.DataFrame({"x": x, "y": y}).to_csv("data/fig_scatter_points.csv", index=False)
line_csv("data/fig_scatter_line.csv", 1, 12, a, b)
pd.DataFrame({"x": [6, 6], "y": [a + 6 * b, 69]}).to_csv(
    "data/fig_scatter_residual.csv", index=False)
pd.DataFrame({"x": xb, "y": yb}).to_csv("data/fig_bent_points.csv", index=False)
line_csv("data/fig_bent_line.csv", 0, 10, ab, bb)
pd.DataFrame(eq, columns=["x", "y"]).to_csv("data/fig_equal_points.csv", index=False)
pd.DataFrame(fan, columns=["x", "y"]).to_csv("data/fig_fan_points.csv", index=False)
line_csv("data/fig_panel_line.csv", 1, 9, 15, 3)
line_csv("data/fig_slice_line.csv", 1, 12, a, b)
for sx, centre in centres.items():
    score = np.linspace(centre - 18, centre + 18, 121)  # +/- 3 sigma, sigma=6
    dens = stats.norm.pdf(score, centre, 6)
    pd.DataFrame({"coord_x": sx + 0.9 * dens / dens.max(), "score": score,
                  "density": dens}).to_csv(
        f"data/fig_slice_{str(sx).replace('.', 'p')}.csv", index=False)
    integ = np.trapz(dens, score)
    check(f"slice density integrates to 1 (x={sx})", abs(integ - 1) < 0.003,
          f"integral over +/-3sd = {integ:.4f} (truncated tail allowed)")
pd.DataFrame({"x": x, "residual": resid}).to_csv("data/fig_residuals.csv", index=False)
pd.DataFrame({"x": [0.5, 12.5], "y": [0, 0]}).to_csv("data/fig_zero_line.csv", index=False)
pd.DataFrame({"x": xt, "y": yt}).to_csv("data/fig_transfer_points.csv", index=False)
line_csv("data/fig_transfer_line.csv", 1, 14, at, bt)

# figure-data integrity: plotted points equal shipped data
sp = pd.read_csv("data/fig_scatter_points.csv")
check("fig scatter points = study data",
      np.allclose(sp.x, study.study_hours) and np.allclose(sp.y, study.quiz_score))
rp = pd.read_csv("data/fig_residuals.csv")
check("fig residuals = y - fitted", np.allclose(rp.residual, resid))
tp = pd.read_csv("data/fig_transfer_points.csv")
check("fig transfer points = transfer data",
      np.allclose(tp.x, transfer.distance_km) and np.allclose(tp.y, transfer.minutes))
sl = pd.read_csv("data/fig_scatter_line.csv")
check("fig scatter line endpoints on a+bx",
      np.allclose(sl.y, a + b * sl.x))

with open("outputs/figure_checks.txt", "w") as f:
    f.write("\n".join(checks) + "\n")
with open("data/T10_1_v14_expected_values.txt", "w") as f:
    f.write(f"""Topic 10.1 v1.4 expected values (verify_T10_1_v14.py)
environment: Python {platform.python_version()} numpy {np.__version__} pandas {pd.__version__} scipy {scipy.__version__} (pinned 3.12.3/1.26.4/2.1.4/1.11.4)
study: n=12 xbar=6.5 ybar=62.5 a={a:.4f} b={b:.4f} fitted(6)={a+6*b:.4f}
  residual student6={resid[5]:.4f} signs={signs} s_e(n-2)={se_n2:.4f}
  resid std ddof1={resid.std(ddof=1):.4f} mean|r| halves={np.abs(resid[:6]).mean():.4f}/{np.abs(resid[6:]).mean():.4f}
  fitted(9)={a+9*b:.4f} fitted(20)={a+20*b:.4f}
  refit without student12: a={a_drop:.4f} b={b_drop:.4f}
bent: a={ab:.4f} b={bb:.4f} signs={bent_signs}
slice centres (sigma=6): {[round(c, 4) for c in centres.values()]}
sensor: a={as_:.4f} b={bs:.4f} fitted(25)={as_+25*bs:.4f}
possum (IMS line): 41+0.59*80=88.2
transfer: n=14 xbar=7.5 ybar={yt.mean():.4f} a={at:.4f} b={bt:.4f}
  signs={t_signs} s_e(n-2)={t_se:.4f} resid std ddof1={rt.std(ddof=1):.4f}
""")
print("\n".join(checks))
print("ALL CHECKS PASSED:", len(checks))
