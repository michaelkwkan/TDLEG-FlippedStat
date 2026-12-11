#!/usr/bin/env python3
"""Verify every number on Topic 11.4 v1.4 slides; generate shipped CSVs.

All data are synthetic teaching constructions. Housing: seed 5, n=60 valid
rows (62 rows shipped, 2 with -99 missing codes), truth y = 5 + 2*x1 + noise.
Transfer marketing: seed 6, n=48. Run with Python 3.12.3 (numpy/pandas);
statsmodels VIF trap values are asserted when statsmodels is importable
(checked separately in a venv with statsmodels 0.15.0; see changelog).
Writes CSVs + T11_4_v14_expected_values.txt beside itself.
"""
import pathlib
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).parent
OUT = []


def log(s=""):
    OUT.append(str(s)); print(s)


def close(a, b, tol=0.005):
    assert abs(a - b) <= tol, (a, b)


def ols(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b
    s2 = r @ r / (len(y) - X.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - r @ r / ((y - y.mean()) @ (y - y.mean()))
    return b, se, r2, r


# ---------------- housing worked example (seed 5) ----------------
rng = np.random.default_rng(5)
n = 60
x1 = rng.normal(0, 1, n)
x2 = x1 + rng.normal(0, 0.3, n)
y = 5 + 2 * x1 + rng.normal(0, 1.2, n)          # true coef on x2 is 0
r = np.corrcoef(x1, x2)[0, 1]
b1, s1, r21, _ = ols(np.column_stack([np.ones(n), x1]), y)
b2o, s2o, r22o, _ = ols(np.column_stack([np.ones(n), x2]), y)
bb, sb, r2b, resid = ols(np.column_stack([np.ones(n), x1, x2]), y)
log(f"housing rows shipped=62 missing=2 valid n={n} corr(x1,x2)={r:.3f}")
log(f"x1 alone coef={b1[1]:.2f} SE={s1[1]:.2f} R2={r21:.3f}")
log(f"x2 alone coef={b2o[1]:.2f} SE={s2o[1]:.2f} R2={r22o:.3f}")
log(f"both coefs={bb[1]:.2f},{bb[2]:.2f} SEs={sb[1]:.2f},{sb[2]:.2f} R2={r2b:.3f}")
log(f"both intercept={bb[0]:.2f} t-ratios={bb[1]/sb[1]:.1f},{bb[2]/sb[2]:.1f}")
close(r, 0.970, 0.001); close(b1[1], 1.89, 0.01); close(s1[1], 0.16, 0.01)
close(b2o[1], 1.63, 0.01); close(s2o[1], 0.18, 0.01)
close(bb[1], 3.29, 0.01); close(bb[2], -1.36, 0.01)
close(sb[1], 0.65, 0.01); close(sb[2], 0.61, 0.01); close(r2b, 0.718, 0.001)
close(r21, 0.694, 0.001); close(r22o, 0.593, 0.001)
assert bb[2] < 0 < b2o[1]                        # sign flip
close(bb[1] + bb[2], 1.93, 0.01)
close(bb[1] / sb[1], 5.0, 0.05); close(bb[2] / sb[2], -2.2, 0.05)
vif = 1 / (1 - r ** 2)
log(f"auxiliary R2={r**2:.3f} VIF={vif:.2f} sqrt(VIF)={np.sqrt(vif):.2f} "
    f"SE ratio x1={sb[1]/s1[1]:.2f} b1+b2={bb[1]+bb[2]:.2f}")
close(r ** 2, 0.941, 0.001); close(vif, 16.85, 0.01)
close(np.sqrt(vif), 4.10, 0.01); close(sb[1] / s1[1], 3.97, 0.01)
# auxiliary regressions give the same VIF for both predictors
for xa, xb in [(x1, x2), (x2, x1)]:
    _, _, raux, _ = ols(np.column_stack([np.ones(n), xb]), xa)
    close(1 / (1 - raux), vif, 1e-8)
log("auxiliary-regression VIFs equal for x1 and x2 (two-predictor case)")

# exact collinearity x3 = 2*x1
Xc = np.column_stack([np.ones(n), x1, 2 * x1])
assert np.linalg.matrix_rank(Xc) == 2
log("exact collinearity x3=2x1: 3 columns, rank 2")

# combined predictor remedy and centring invariance
xm = (x1 + x2) / 2
bc, sc, r2c, _ = ols(np.column_stack([np.ones(n), xm]), y)
log(f"combined mean predictor coef={bc[1]:.2f} SE={sc[1]:.2f} R2={r2c:.3f}")
close(bc[1], 1.78, 0.01); close(sc[1], 0.17, 0.01); close(r2c, 0.650, 0.001)
bcent, scent, r2cent, _ = ols(
    np.column_stack([np.ones(n), x1 - x1.mean(), x2 - x2.mean()]), y)
assert np.allclose(bcent[1:], bb[1:]) and np.allclose(scent[1:], sb[1:])
close(r2cent, r2b, 1e-10)
log(f"centred slopes/SEs unchanged {bcent[1]:.2f},{bcent[2]:.2f} "
    f"SEs {scent[1]:.2f},{scent[2]:.2f}; intercept becomes {bcent[0]:.2f}")

# predictions: inside cloud vs off diagonal
for a, c, ej, e1 in [(1, 1, 6.91, 6.91), (2, -1, 12.92, 8.80), (0, 2, 2.25, 5.03)]:
    pj = bb[0] + bb[1] * a + bb[2] * c
    p1 = b1[0] + b1[1] * a
    log(f"prediction at x1={a},x2={c}: joint={pj:.2f} x1-only={p1:.2f} truth={5+2*a:.2f}")
    close(pj, ej, 0.01); close(p1, e1, 0.01)

# VIF table and exercise arithmetic (separate numbers)
for R2, e, es in [(0, 1, 1), (0.5, 2, 1.41), (0.8, 5, 2.24), (0.9, 10, 3.16),
                  (0.95, 20, 4.47), (0.99, 100, 10.0)]:
    close(1 / (1 - R2), e, 0.01); close(np.sqrt(1 / (1 - R2)), es, 0.01)
log("VIF table R2=0/.5/.8/.9/.95/.99 -> VIF 1/2/5/10/20/100, sqrt 1/1.41/2.24/3.16/4.47/10")
close(1 / (1 - 0.96), 25, 1e-9); close(1 / (1 - 0.8 ** 2), 2.78, 0.01)
close(np.sqrt(9), 3, 1e-9); close(np.sqrt(12), 3.46, 0.01)
close(1 / (1 - 0.941), 16.95, 0.01)              # Excel check on rounded R2
log("exercises: R2=.96 -> VIF=25 SE x5; corr=.8 -> VIF=2.78; VIF=9 -> SE x3; "
    "clinic VIF=12 -> SE x3.46; Excel 1/(1-0.941)=16.95")

# statsmodels intercept/standardize trap (shifted predictors, same corr)
try:
    import statsmodels.api as sm
    from statsmodels.stats.outliers_influence import variance_inflation_factor as smvif
    Xs = np.column_stack([x1 + 10, x2 + 8])
    Xsc = sm.add_constant(Xs)
    trap = [smvif(Xs, i, standardize=False) for i in range(2)]
    const_vif = smvif(Xsc, 0, standardize=False)
    rescued = [smvif(Xs, i) for i in range(2)]    # standardize=True default
    with_const = [smvif(Xsc, i) for i in (1, 2)]
    log(f"statsmodels shifted trap standardize=False no const VIF={trap[0]:.1f}; "
        f"const-column VIF={const_vif:.1f} (do not report); "
        f"default standardize=True VIF={rescued[0]:.2f}; with const VIF={with_const[0]:.2f}")
    close(trap[0], 543.3, 0.5); close(const_vif, 202.7, 0.5)
    close(rescued[0], vif, 0.01); close(with_const[0], vif, 0.01)
except ImportError:
    log("statsmodels not importable in this python; trap values 543.3/202.7 "
        "asserted in the statsmodels 0.15.0 venv run (see changelog)")

# ---------------- transfer marketing (seed 6, separate data) ----------------
rng = np.random.default_rng(6)
m = 48
tv = rng.normal(50, 10, m)
soc = 0.9 * tv + rng.normal(0, 4, m)
sales = 20 + 0.8 * tv + rng.normal(0, 6, m)      # true coef on social is 0
rt = np.corrcoef(tv, soc)[0, 1]
bt1, st1, r2t1, _ = ols(np.column_stack([np.ones(m), tv]), sales)
bt2, st2, r2t2, _ = ols(np.column_stack([np.ones(m), soc]), sales)
btb, stb, r2tb, _ = ols(np.column_stack([np.ones(m), tv, soc]), sales)
vift = 1 / (1 - rt ** 2)
log(f"transfer n={m} corr(tv,social)={rt:.3f} VIF={vift:.2f} sqrt={np.sqrt(vift):.2f}")
log(f"transfer tv alone coef={bt1[1]:.2f} SE={st1[1]:.2f} R2={r2t1:.3f}; "
    f"social alone coef={bt2[1]:.2f} SE={st2[1]:.2f} R2={r2t2:.3f}")
log(f"transfer both coefs={btb[1]:.2f},{btb[2]:.2f} SEs={stb[1]:.2f},{stb[2]:.2f} "
    f"R2={r2tb:.3f} sum={btb[1]+btb[2]:.2f}")
close(rt, 0.922, 0.001); close(vift, 6.66, 0.01); close(np.sqrt(vift), 2.58, 0.01)
close(bt1[1], 0.86, 0.01); close(bt2[1], 0.76, 0.01)
close(btb[1], 1.36, 0.01); close(btb[2], -0.59, 0.01)
close(stb[1], 0.23, 0.01); close(stb[2], 0.25, 0.01); close(r2tb, 0.687, 0.001)

# ---------------- write shipped CSVs ----------------
housing = pd.DataFrame({"id": range(1, n + 1), "y": y, "x1": x1, "x2": x2})
missing = pd.DataFrame({"id": [61, 62], "y": [-99.0, 5.10],
                        "x1": [0.40, -0.30], "x2": [0.35, -99.0]})
pd.concat([housing, missing]).to_csv(HERE / "housing_synthetic.csv", index=False)
pd.DataFrame({"id": range(1, m + 1), "tv_spend": tv, "social_spend": soc,
              "sales_index": sales}).to_csv(
    HERE / "transfer_marketing_synthetic.csv", index=False)

# figure CSVs (plotted with \addplot table only)
pd.DataFrame({"x1": x1, "x2": x2}).to_csv(HERE / "fig_housing_scatter.csv", index=False)
pd.DataFrame({"x": [-2.6, 2.6], "y": [-2.6, 2.6]}).to_csv(
    HERE / "fig_diagonal.csv", index=False)
grid = np.linspace(0, 0.955, 96)
pd.DataFrame({"r2": grid, "vif": 1 / (1 - grid)}).to_csv(
    HERE / "fig_vif_curve.csv", index=False)
pd.DataFrame({"r2": [r ** 2], "vif": [vif]}).to_csv(
    HERE / "fig_vif_point.csv", index=False)
pd.DataFrame({"idx": [1, 2, 3, 4],
              "se": [s1[1], sb[1], s2o[1], sb[2]]}).to_csv(
    HERE / "fig_se_bars.csv", index=False)
pd.DataFrame({"idx": [1, 2, 3, 4],
              "coef": [b1[1], bb[1], b2o[1], bb[2]]}).to_csv(
    HERE / "fig_coef_points.csv", index=False)
pd.DataFrame({"idx": [0.5, 4.5], "zero": [0, 0]}).to_csv(
    HERE / "fig_zero_line.csv", index=False)

# figure checks: points match shipped data; curve values; bars sum check
ship = pd.read_csv(HERE / "housing_synthetic.csv")
valid = ship[(ship[["y", "x1", "x2"]] != -99).all(axis=1)]
assert len(ship) == 62 and len(valid) == 60
fig = pd.read_csv(HERE / "fig_housing_scatter.csv")
assert len(fig) == 60 and np.allclose(fig["x1"], valid["x1"]) \
    and np.allclose(fig["x2"], valid["x2"])
close(np.corrcoef(fig["x1"], fig["x2"])[0, 1], 0.970, 0.001)
curve = pd.read_csv(HERE / "fig_vif_curve.csv")
assert np.allclose(curve["vif"], 1 / (1 - curve["r2"]))
for R2v, ev in [(0.5, 2), (0.8, 5), (0.9, 10), (0.95, 20)]:
    close(1 / (1 - R2v), ev, 1e-9)
bars = pd.read_csv(HERE / "fig_se_bars.csv")
assert len(bars) == 4 and np.allclose(
    bars["se"], [s1[1], sb[1], s2o[1], sb[2]])
log("figure checks PASS: scatter 60 pts = shipped valid rows, corr 0.970; "
    "VIF curve = 1/(1-R2) on grid, landmarks 2/5/10/20; 4 SE bars = model SEs")

log("ALL CHECKS PASSED")
(HERE / "T11_4_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
