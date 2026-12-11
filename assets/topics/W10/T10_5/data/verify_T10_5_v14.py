#!/usr/bin/env python3
"""Topic 10.5 v1.4: write shipped CSVs + figure CSVs, assert every slide
number, and check figures against the data. All datasets are synthetic
teaching constructions invented for this topic. Run from the topic folder:
    python3 data/verify_T10_5_v14.py
"""
import csv, math, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent

def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); n = len(x)
    Sxx = ((x - x.mean()) ** 2).sum(); Sxy = ((x - x.mean()) * (y - y.mean())).sum()
    b = Sxy / Sxx; a = y.mean() - b * x.mean(); fit = a + b * x; e = y - fit
    s = math.sqrt((e ** 2).sum() / (n - 2))
    r2 = 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return dict(x=x, y=y, n=n, a=a, b=b, fit=fit, e=e, s=s, r2=r2)

def close(got, want, tol, label):
    assert abs(got - want) <= tol, f"{label}: {got} vs {want}"

def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header)
        for r in rows: w.writerow([f"{v:.6f}" if isinstance(v, float) else v for v in r])

# --- datasets (synthetic) -------------------------------------------------
# 10.5.1 healthy: weekly practice hours -> quiz score (out of 25), n=12
xg = np.arange(1, 13)
yg = 3 + 1.5 * xg + np.array([.8,-1.1,.5,-.6,1.2,-.9,.4,-1.3,.7,-.5,1.0,-.8])
G = ols(xg, yg)
# 10.5.2 funnel: cafe tables -> daily revenue (HK$000), n=15
xf = np.arange(1, 16)
yf = [6.31,7.24,8.65,9.52,11.33,11.76,13.95,13.94,16.62,16.01,19.36,18.08,22.14,20.10,24.87]
FN = ols(xf, yf)
# 10.5.3 curvature: practice sessions -> score gain, n=12
xc = np.arange(1, 13)
yc = [5.30,5.84,7.40,7.70,9.11,9.15,10.04,10.09,11.30,11.39,12.15,12.09]
C = ols(xc, yc); CS = ols(np.sqrt(xc), yc)
# 10.5.4 log salary: years of experience -> monthly salary (HK$000), n=11
xe = np.arange(0, 21, 2)
ye = [22.4,23.8,28.2,30.0,34.5,37.8,44.3,45.6,54.1,58.0,66.1]
SR = ols(xe, ye); SL = ols(xe, np.log(ye))
# method-transfer exercise: MTR-style distance (km) -> fare (HK$), n=10
xt = [2,4,6,8,10,13,16,20,25,30]
yt = [4.9,6.2,7.8,8.9,10.4,11.6,13.5,15.2,18.1,20.6]
TR = ols(xt, yt); TL = ols(np.log(xt), np.log(yt))

# --- slide-number assertions ----------------------------------------------
close(G['b'], 1.481, .001, "healthy slope"); close(G['r2'], .972, .001, "healthy R2")
close(G['s'], .94, .01, "healthy s")
close(FN['a'], 4.829, .001, "funnel a"); close(FN['b'], 1.228, .001, "funnel b")
close(FN['r2'], .967, .001, "funnel R2")
sd_lo = FN['e'][:7].std(ddof=1); sd_hi = FN['e'][8:].std(ddof=1)
close(sd_lo, .34, .02, "funnel sd lo"); close(sd_hi, 1.48, .02, "funnel sd hi")
assert sd_hi > 4 * sd_lo
# ddof contrast quoted on the defaults slide
close(FN['e'][:7].std(ddof=0), .31, .01, "funnel sd lo ddof0")
close(C['a'], 5.178, .001, "curve a"); close(C['b'], .634, .001, "curve b")
close(C['r2'], .963, .001, "curve R2"); close(C['s'], .471, .001, "curve s")
close(CS['a'], 2.088, .001, "sqrt a"); close(CS['b'], 2.958, .001, "sqrt b")
close(CS['r2'], .984, .001, "sqrt R2"); close(CS['s'], .311, .001, "sqrt s")
# residual sign runs for the arc: -, +, -
signs = ''.join('+' if v > 0 else '-' for v in C['e'])
thirds = [C['e'][:4].mean(), C['e'][4:8].mean(), C['e'][8:].mean()]
assert thirds[0] < 0 < thirds[1] and thirds[2] < 0, thirds  # arc in third-means
close(SR['r2'], .973, .001, "raw salary R2")
close(SL['a'], 3.094, .001, "log salary a"); close(SL['b'], .0546, .0001, "log salary b")
close(SL['s'], .0273, .0001, "log salary s"); close(SL['r2'], .995, .001, "log salary R2")
close(100 * (math.exp(SL['b']) - 1), 5.61, .02, "exact pct")
close(math.exp(SL['a']), 22.06, .05, "fitted median")
close(math.exp(SL['s'] ** 2 / 2), 1.00037, .00005, "mean correction")
close(math.exp(.69) - 1, .994, .001, "beta .69")
close(math.exp(.5 ** 2 / 2), 1.1331, .0005, "s=.5 correction")
close(100 * (1.1 ** -.8 - 1), -7.34, .02, "elasticity 10pct")
close(100 * (2 ** -.8 - 1), -42.57, .02, "elasticity double")
close(100 * (2 ** -1.5 - 1), -64.64, .02, "exercise log-log")
# bacteria exercise
BL = ols(np.arange(7), np.log([12,25,47,98,190,390,760]))
close(BL['b'], .691, .001, "bacteria slope"); close(math.exp(BL['b']), 1.995, .002, "bacteria x")
close(100 * (math.exp(BL['b']) - 1), 99.5, .1, "bacteria pct")

# --- write shipped data + figure CSVs --------------------------------------
write_csv("healthy_practice_synthetic.csv", ["practice_hours", "quiz_score"],
          [(int(x), float(y)) for x, y in zip(xg, yg)])
write_csv("funnel_cafe_synthetic.csv", ["tables", "revenue_hkd000"],
          [(int(x), float(y)) for x, y in zip(xf, yf)])
write_csv("curvature_sessions_synthetic.csv", ["sessions", "score_gain"],
          [(int(x), float(y)) for x, y in zip(xc, yc)])
write_csv("salary_experience_synthetic.csv", ["experience_years", "salary_hkd000"],
          [(int(x), float(y)) for x, y in zip(xe, ye)])
write_csv("transfer_fare_distance_synthetic.csv", ["distance_km", "fare_hkd"],
          [(float(x), float(y)) for x, y in zip(xt, yt)])
write_csv("fig_healthy_residuals.csv", ["fitted", "residual"],
          [(float(f), float(e)) for f, e in zip(G['fit'], G['e'])])
write_csv("fig_funnel_residuals.csv", ["fitted", "residual"],
          [(float(f), float(e)) for f, e in zip(FN['fit'], FN['e'])])
write_csv("fig_curve_scatter.csv", ["x", "y", "fit"],
          [(float(x), float(y), float(f)) for x, y, f in zip(xc, yc, C['fit'])])
write_csv("fig_curve_residuals.csv", ["fitted", "residual"],
          [(float(f), float(e)) for f, e in zip(C['fit'], C['e'])])
write_csv("fig_log_salary.csv", ["x", "log_y", "fit"],
          [(float(x), float(math.log(y)), float(f)) for x, y, f in zip(xe, ye, SL['fit'])])

# --- figure checks ----------------------------------------------------------
for name, model in [("healthy", G), ("funnel", FN), ("curve", C)]:
    assert abs(model['e'].sum()) < 1e-9, f"{name} residuals sum to zero"
    assert len(model['e']) == model['n'], f"{name} one plotted point per row"
# plotted points match shipped data exactly (re-read one figure CSV)
rows = list(csv.DictReader(open(HERE / "fig_funnel_residuals.csv")))
assert len(rows) == 15
for r, f, e in zip(rows, FN['fit'], FN['e']):
    close(float(r['fitted']), f, 1e-6, "fig funnel fitted")
    close(float(r['residual']), e, 1e-6, "fig funnel residual")

lines = [
    "Topic 10.5 v1.4 expected values (all synthetic; verify_T10_5_v14.py)",
    f"healthy  n={G['n']} a={G['a']:.3f} b={G['b']:.3f} R2={G['r2']:.3f} s={G['s']:.3f}",
    f"funnel   n={FN['n']} a={FN['a']:.3f} b={FN['b']:.3f} R2={FN['r2']:.3f} "
    f"resid SD first7={sd_lo:.3f} last7={sd_hi:.3f} (ddof=1); first7 ddof=0 {FN['e'][:7].std(ddof=0):.3f}",
    f"curve    n={C['n']} a={C['a']:.3f} b={C['b']:.3f} R2={C['r2']:.3f} s={C['s']:.3f} signs={signs}",
    f"sqrt-x   a={CS['a']:.3f} b={CS['b']:.3f} R2={CS['r2']:.3f} s={CS['s']:.3f}",
    f"salary raw R2={SR['r2']:.3f}; log a={SL['a']:.4f} b={SL['b']:.4f} R2={SL['r2']:.3f} s={SL['s']:.4f}",
    f"exact pct/yr={100*(math.exp(SL['b'])-1):.2f} fitted median x=0 HK$000={math.exp(SL['a']):.2f} "
    f"mean correction={math.exp(SL['s']**2/2):.5f}",
    f"transfer raw a={TR['a']:.3f} b={TR['b']:.3f} R2={TR['r2']:.3f} s={TR['s']:.3f}; "
    f"log-log a={TL['a']:.3f} b={TL['b']:.3f} R2={TL['r2']:.3f} s={TL['s']:.3f}",
    f"transfer doubling distance: {100*(2**TL['b']-1):.1f}% fare",
    "figure checks: residuals sum to 0; one point per row; fig CSVs re-read and matched",
    "ALL CHECKS PASSED",
]
(HERE / "T10_5_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
