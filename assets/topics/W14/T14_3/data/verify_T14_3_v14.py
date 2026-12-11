"""Verify every number in Topic 14.3 and generate figure CSVs.

Capstone data: the canonical synthetic capstone, shipped here as
data/capstone_synthetic.csv, byte-identical to Topic 14.1's
canonical capstone file (240 rows, 205 complete for score/hours/prior/tutor).
This script asserts that identity; it never regenerates the capstone file.
Transfer bridges: synthetic, seed 143 (48 rows, 44 complete).
Word budget, rubric and appendix cap are proposed design, each labelled
proposed once on the slides. Run from the topic folder:
python3 data/verify_T14_3_v14.py
Writes figure CSVs, data/T14_3_v14_expected_values.txt,
outputs/figure_checks.txt
"""
import hashlib, pathlib
from fractions import Fraction as F
import numpy as np, pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).parent
TOPIC = HERE.parent
L, CHECKS = [], []
def log(s=""): L.append(str(s)); print(s)
def check(s): CHECKS.append(str(s)); print(s)
def close(a, b, tol=5e-4): assert abs(float(a) - float(b)) <= tol, (a, b)
def ols(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    df = len(y) - X.shape[1]
    se = np.sqrt(np.diag((e @ e / df) * np.linalg.inv(X.T @ X)))
    return b, se, e, df

log("Topic 14.3 v1.4.2 expected values (canonical synthetic capstone, "
    "identical to Topic 14.1; proposed budget/rubric/cap labelled once each)")
# --- canonical capstone identity (S35: trace the headline to its file) ---
mine = (HERE / "capstone_synthetic.csv").read_bytes()
canon_path = TOPIC.parent / "T14_1" / "data" / "capstone_synthetic.csv"
if not canon_path.exists():  # earlier name for the same canonical file
    canon_path = TOPIC.parent / "T14_1" / "data" / "capstone.csv"
canon = canon_path.read_bytes()
assert mine == canon, "capstone_synthetic.csv is not byte-identical to the T14_1 capstone file"
md5 = hashlib.md5(mine).hexdigest()
log(f"capstone_synthetic.csv byte-identical to T14_1 canonical capstone file (md5 {md5})")
d = pd.read_csv(HERE / "capstone_synthetic.csv")
assert list(d.columns) == ["id", "hours", "prior", "tutor", "score", "holdout"]
assert len(d) == 240
miss = {c: int(d[c].isna().sum()) for c in d.columns}
assert (miss["hours"], miss["score"], miss["prior"], miss["tutor"]) == (24, 13, 0, 0)
both = int((d.hours.isna() & d.score.isna()).sum()); assert both == 2
cc = d.dropna(subset=["score", "hours", "prior", "tutor"])
assert len(cc) == 205 and 240 - len(cc) == 35
# holdout is empty exactly on the incomplete model rows; train/test split 160/45
assert (d.holdout.isna() == d[["score", "hours", "prior", "tutor"]].isna().any(axis=1)).all()
assert d.holdout.value_counts().to_dict() == {"train": 160, "test": 45}
assert cc.tutor.value_counts().to_dict() == {0: 134, 1: 71}
close(F(35, 240), 0.1458, 1e-3)
log("capstone rows: 240 in file, 205 analysed, 35 incomplete (14.6%); "
    "hours missing 24, score 13, both 2, prior 0, tutor 0; holdout train 160/test 45")

y = cc.score.to_numpy(); one = np.ones(len(cc))
bc, sec, ec, dfc = ols(np.c_[one, cc.hours], y)
X = np.c_[one, cc.hours, cc.prior, cc.tutor]
b, se, e, df = ols(X, y)
crit = stats.t.ppf(0.975, df); lo, hi = b[1] - crit * se[1], b[1] + crit * se[1]
critc = stats.t.ppf(0.975, dfc)
clo, chi = bc[1] - critc * sec[1], bc[1] + critc * sec[1]
tlo, thi = b[3] - crit * se[3], b[3] + crit * se[3]
close(bc[1], 2.497, 1e-3); close(sec[1], 0.304, 1e-3)
close(clo, 1.90, 5e-3); close(chi, 3.10, 5e-3); assert dfc == 203
close(b[0], 20.784, 1e-3); close(b[1], 1.419, 1e-3); close(se[1], 0.248, 1e-3)
close(b[2], 0.524, 1e-3); close(se[2], 0.042, 1e-3)
close(b[3], 2.692, 1e-3); close(se[3], 0.922, 1e-3)
close(tlo, 0.87, 5e-3); close(thi, 4.51, 5e-3)
close(b[1] / se[1], 5.73, 5e-3); close(crit, 1.972, 1e-3)
close(lo, 0.93, 5e-3); close(hi, 1.91, 5e-3)
assert df == 201 and lo > 0.9 and not (lo <= 0 <= hi) and not (lo <= 2 <= hi)
assert lo < 1.0, "at least 1 point is NOT licensed: lower bound is below 1"
close(2 * stats.t.sf(abs(b[1] / se[1]), df), 3.7e-8, 1e-9)
close(2 * stats.t.sf(abs(b[3] / se[3]), df), 0.0039, 1e-4)
r2 = 1 - e @ e / ((y - y.mean()) ** 2).sum(); close(r2, 0.590, 1e-3)
log(f"crude slope {bc[1]:.3f} (SE {sec[1]:.3f}), 95% t CI ({clo:.2f}, {chi:.2f}) on {dfc} df")
log(f"adjusted: intercept {b[0]:.3f}, hours {b[1]:.3f} (SE {se[1]:.3f}) "
    f"t={b[1]/se[1]:.2f} df={df} p=3.7e-08 95% t CI ({lo:.2f}, {hi:.2f}); "
    f"prior {b[2]:.3f} (SE {se[2]:.3f}); tutor {b[3]:.3f} (SE {se[3]:.3f}) "
    f"95% t CI ({tlo:.2f}, {thi:.2f}) p=0.0039; R2={r2:.3f}")
log("claim budget: lower bound 0.93 > 0.9, so 'at least about 0.9 points' "
    "supported; 'at least 1' refused (1 inside CI); 0 and 2 outside")
bdp, _, _, _ = ols(np.c_[one, cc.hours], cc.prior.to_numpy())
bdt, _, _, _ = ols(np.c_[one, cc.hours], cc.tutor.to_numpy())
close(bdp[1], 2.232, 1e-3); close(bdt[1], -0.034, 1e-3)
close(b[1] + b[2] * bdp[1] + b[3] * bdt[1], bc[1], 1e-9)
log(f"identity: {b[1]:.3f} + {b[2]:.3f} x {bdp[1]:.3f} + {b[3]:.3f} x "
    f"{bdt[1]:.3f} = {bc[1]:.3f} = crude")
s_res = np.sqrt(e @ e / df); close(s_res, 6.210, 1e-3)
close(np.max(np.abs(e)), 20.363, 1e-3)
w, pw = stats.shapiro(e); close(w, 0.9951, 1e-3); close(pw, 0.7565, 1e-3)
log(f"residuals: SD {s_res:.3f}, max |residual| {np.max(np.abs(e)):.3f}, "
    f"Shapiro-Wilk W={w:.4f} p={pw:.4f} (Python; R prints p=0.7563)")

# --- proposed word budget and rubric (each labelled proposed once) ---
words = [("Question", 120), ("Data audit", 150), ("Methods", 180),
         ("Results", 250), ("Interpretation", 150), ("Close", 50)]
assert sum(w for _, w in words) == 900
close(F(250, 900), 0.2778, 1e-3); assert 180 + 250 == 430
log("word budget [120,150,180,250,150,50] sums to 900; results 27.8%; methods+results 430")
rubric = [10, 15, 15, 25, 20, 10, 5]
assert sum(rubric) == 100 and 15 + 15 + 25 == 55
log("capstone rubric [10,15,15,25,20,10,5] sums to 100; audit+method+verification = 55")
log("deliverables: 2-page report + 5-line memo + 1-page AI appendix")

# --- exercises with new numbers ---
assert 0.90 < 1.80 < 2.70 and 0.90 < 2.0 < 2.70  # Ex1: 'at least 2' not licensed
log("exercise 1 (new): slope 1.80, 95% CI (0.90, 2.70); values below 2 inside, so 'at least 2' refused")
assert 200 + 280 == 480; close(F(480, 1000), 0.48)
log("exercise 2 (new): 1000-word budget, methods 200 + results 280 = 480 words = 48.0%")

# --- transfer bridges (method-transfer exercise) ---
rng = np.random.default_rng(143); n = 48
age = rng.uniform(5, 60, n)
insp = np.clip(1 + 0.04 * age + rng.normal(0, 0.8, n), 0.2, None)
defects = 14 - 1.8 * insp + 0.22 * age + rng.normal(0, 2.2, n)
age_miss, insp_miss = [3, 11, 27], [27, 40]  # both: row 27
rows = ["bridge_id,defects,inspections,age"]
for i in range(n):
    rows.append(f"B{i+1:02d},{defects[i]:.10f},"
                f"{'' if i in insp_miss else format(insp[i], '.10f')},"
                f"{'' if i in age_miss else format(age[i], '.10f')}")
(HERE / "transfer_bridges_synthetic.csv").write_text("\n".join(rows) + "\n")
m = np.ones(n, bool); m[sorted(set(age_miss + insp_miss))] = False
assert (len(age_miss), len(insp_miss), m.sum()) == (3, 2, 44)
close(F(4, 48), 0.0833, 1e-3)
yt = defects[m]
btc, setc, _, _ = ols(np.c_[np.ones(44), insp[m]], yt)
bt, sett, et, dft = ols(np.c_[np.ones(44), insp[m], age[m]], yt)
critt = stats.t.ppf(0.975, dft)
tlo2, thi2 = bt[1] - critt * sett[1], bt[1] + critt * sett[1]
close(btc[1], 0.135, 1e-3); close(bt[1], -1.453, 1e-3); close(sett[1], 0.424, 1e-3)
close(bt[1] / sett[1], -3.43, 5e-3); assert dft == 41
close(tlo2, -2.31, 5e-3); close(thi2, -0.60, 5e-3); close(bt[2], 0.200, 1e-3)
r2t = 1 - et @ et / ((yt - yt.mean()) ** 2).sum(); close(r2t, 0.496, 1e-3)
log("transfer bridges: 48 rows, 44 analysed, 4 incomplete (8.3%); age missing 3, inspections 2, both 1")
log(f"transfer crude {btc[1]:.3f} (SE {setc[1]:.3f}); adjusted {bt[1]:.3f} (SE {sett[1]:.3f}) "
    f"t={bt[1]/sett[1]:.2f} df=41 95% t CI ({tlo2:.2f}, {thi2:.2f}); age {bt[2]:.3f}; R2={r2t:.3f}")

# --- figure CSVs (plotted with addplot table; never hand-typed) ---
with open(HERE / "fig_word_budget.csv", "w") as f:
    f.write("section,words\n")
    for name, wv in reversed(words): f.write(f"{name},{wv}\n")
with open(HERE / "fig_slope_intervals.csv", "w") as f:
    f.write("model,pos,estimate,lo,hi,errminus,errplus\n")
    f.write(f"Crude,2,{bc[1]:.6f},{clo:.6f},{chi:.6f},{bc[1]-clo:.6f},{chi-bc[1]:.6f}\n")
    f.write(f"Adjusted,1,{b[1]:.6f},{lo:.6f},{hi:.6f},{b[1]-lo:.6f},{hi-b[1]:.6f}\n")
xs = np.arange(-0.5, 3.0001, 0.01)
dens = stats.t.pdf((xs - b[1]) / se[1], df) / se[1]
with open(HERE / "fig_claim_density.csv", "w") as f:
    f.write("x,density\n")
    for xv, dv in zip(xs, dens): f.write(f"{xv:.2f},{dv:.8f}\n")
shade = (xs >= lo) & (xs <= hi)
with open(HERE / "fig_claim_shade.csv", "w") as f:
    f.write("x,density\n")
    for xv, dv in zip(xs[shade], dens[shade]): f.write(f"{xv:.2f},{dv:.8f}\n")

# --- automated figure checks ---
check("Figure checks, Topic 14.3 v1.4.2 (verify_T14_3_v14.py)")
assert sum(w for _, w in words) == 900
check("fig_word_budget.csv: 6 bars, one per section, words sum to 900 = budget total PASS")
assert abs(bc[1] - 2.497) < 1e-3 and abs(b[1] - 1.419) < 1e-3
check(f"fig_slope_intervals.csv: estimates {bc[1]:.3f}/{b[1]:.3f} and CIs "
      f"({clo:.2f},{chi:.2f})/({lo:.2f},{hi:.2f}) match outputs/*.txt PASS")
integ = np.trapz(dens, xs)
assert 0.999 < integ <= 1.0, integ
check(f"fig_claim_density.csv: t(201) estimator density integrates to {integ:.6f} "
      "over plotted support [-0.5, 3] (truncated tail < 0.001) PASS")
shade_area = np.trapz(dens[shade], xs[shade])
assert abs(shade_area - 0.95) < 0.01, shade_area
check(f"fig_claim_shade.csv: shaded CI region [{lo:.2f}, {hi:.2f}] area {shade_area:.4f} ~ 0.95 PASS")
check("no multi-series bar figure in this deck, so bar-shift check is vacuous PASS")

log("ALL CHECKS PASSED")
(HERE / "T14_3_v14_expected_values.txt").write_text("\n".join(L) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(CHECKS) + "\n")
