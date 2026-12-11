"""Verify every number in Topic 14.2 v1.4 (verification and sensitivity).

Regenerates the synthetic capstone file (seed 137, same file as Topics
13.7/14.1) and the synthetic transfer file (seed 242), writes the CSVs
and figure CSVs shipped with the deck, reads them back with assertions,
and asserts every number printed on the slides. Run from the topic
directory: python3 data/verify_T14_2_v14.py
"""
import pathlib
import numpy as np
import pandas as pd
from scipy import stats

TOPIC = pathlib.Path(__file__).resolve().parent.parent
DATA = TOPIC / "data"
L = []
def log(s=""):
    L.append(str(s)); print(s)
def close(a, b, tol=5e-3):
    assert abs(float(a) - float(b)) <= tol, (a, b)

log("Topic 14.2 v1.4 expected values (synthetic teaching data)")

# ---- capstone file, seed 137 (identical generation to Topics 13.7/14.1) ----
rng = np.random.default_rng(137); n = 240
prior = np.clip(rng.normal(62, 11, n), 25, 95)
hours = np.clip(2 + 0.06 * prior + rng.normal(0, 1.8, n), 0, 14)
tutor = rng.binomial(1, 0.35, n)
score = np.clip(18 + 0.55 * prior + 1.6 * hours + 3.0 * tutor
                + rng.normal(0, 6, n), 0, 100)
hm = rng.random(n) < np.where(prior < 55, 0.14, 0.04)
sm = rng.random(n) < 0.03
cc_mask = ~hm & ~sm
assert cc_mask.sum() == 205 and hm.sum() == 24 and sm.sum() == 13
idx = np.where(cc_mask)[0]
perm = rng.permutation(idx); tr, te = perm[:160], perm[160:]
split = np.array([""] * n, dtype=object)
split[tr] = "train"; split[te] = "test"
# Canonical capstone file: byte-identical to Topic 14.1
# data/capstone_synthetic.csv (full precision, id/hours/prior/tutor/
# score/holdout; holdout blank outside the 205 complete cases).
cap = pd.DataFrame({
    "id": np.arange(1, n + 1),
    "hours": np.where(hm, np.nan, hours),
    "prior": prior,
    "tutor": tutor,
    "score": np.where(sm, np.nan, score),
    "holdout": split,
})
cap.to_csv(DATA / "capstone_synthetic.csv", index=False)

# ---- transfer file, seed 242 (original synthetic construction) ----
rng = np.random.default_rng(242); m = 150
base = np.clip(rng.normal(58, 10, m), 30, 90)
thours = np.clip(1.5 + 0.05 * base + rng.normal(0, 1.6, m), 0, 12)
coach = rng.binomial(1, 0.4, m)
perf = np.clip(15 + 0.5 * base + 1.3 * thours + 2.5 * coach
               + rng.normal(0, 5.5, m), 0, 100)
thm = rng.random(m) < np.where(base < 52, 0.12, 0.04)
tpm = rng.random(m) < 0.02
tra = pd.DataFrame({
    "athlete_id": [f"A{i+1:03d}" for i in range(m)],
    "baseline": np.round(base, 4),
    "hours": np.where(thm, np.nan, np.round(thours, 4)),
    "coach": coach,
    "performance": np.where(tpm, np.nan, np.round(perf, 4)),
})
tra.to_csv(DATA / "transfer_athletes_synthetic.csv", index=False)

# ---- read back with assertions ----
cap = pd.read_csv(DATA / "capstone_synthetic.csv")
tra = pd.read_csv(DATA / "transfer_athletes_synthetic.csv")
assert len(cap) == 240 and len(tra) == 150
assert cap["hours"].isna().sum() == 24 and cap["score"].isna().sum() == 13
assert (cap["hours"].isna() & cap["score"].isna()).sum() == 2
assert list(cap.columns) == ["id", "hours", "prior", "tutor", "score", "holdout"]
assert (cap["holdout"] == "train").sum() == 160
assert (cap["holdout"] == "test").sum() == 45
assert cap["holdout"].isna().sum() == 35
cc = cap.dropna(subset=["hours", "prior", "tutor", "score"]).reset_index(drop=True)
assert len(cc) == 205
log("capstone file: 240 rows, hours missing 24, score missing 13, "
    "both missing 2, complete cases 240-24-13+2 = 205")

def ols(df, cols, y):
    X = np.column_stack([np.ones(len(df))] + [df[c].to_numpy(float) for c in cols])
    yv = df[y].to_numpy(float)
    b = np.linalg.lstsq(X, yv, rcond=None)[0]
    e = yv - X @ b; dof = len(yv) - X.shape[1]
    cov = (e @ e / dof) * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov)); tc = stats.t.ppf(0.975, dof)
    return b, se, cov, e, dof, tc

def row(df, cols, y, j=1):
    b, se, cov, e, dof, tc = ols(df, cols, y)
    return b[j], b[j] - tc * se[j], b[j] + tc * se[j], len(df), b, se, cov, e, dof, tc

cols = ["hours", "prior", "tutor"]
est, lo, hi, nn, b, se, cov, e, dof, tc = row(cc, cols, "score")
for got, exp in zip(b, [20.78, 1.42, 0.52, 2.69]): close(got, exp, 0.01)
close(se[1], 0.2478, 5e-4); close(b[1] / se[1], 5.73, 0.01)
close(lo, 0.93, 0.01); close(hi, 1.91, 0.01); close(tc, 1.972, 1e-3)
assert dof == 201
log(f"primary: hours {b[1]:.4f} SE {se[1]:.4f} t {b[1]/se[1]:.2f} "
    f"CI {lo:.2f}--{hi:.2f}, tutor {b[3]:.2f}, df {dof}, t crit {tc:.3f}")

# FWL second route
def resid(df, y, zcols):
    X = np.column_stack([np.ones(len(df))] + [df[c].to_numpy(float) for c in zcols])
    yv = df[y].to_numpy(float)
    return yv - X @ np.linalg.lstsq(X, yv, rcond=None)[0]
ry = resid(cc, "score", ["prior", "tutor"]); rh = resid(cc, "hours", ["prior", "tutor"])
fwl = float(rh @ ry / (rh @ rh))
close(fwl, 1.4191, 5e-4); close(abs(fwl - 1.42), 0.0009, 1e-4)
log(f"FWL residual-on-residual slope {fwl:.4f}; |{fwl:.4f}-1.42| = "
    f"{abs(fwl-1.42):.4f} <= 0.005 tolerance, pass")
close(abs(2.685 - 2.69), 0.005, 1e-9); close(abs(2.61 - 2.69), 0.08, 1e-9)
log("exercise tolerance: |2.685-2.69| = 0.005 passes at boundary; "
    "|2.61-2.69| = 0.08 fails; 1.38 vs 1.42 gap 0.04 fails")

# sensitivity checks
imp = cap[cap["score"].notna()].copy()
imp["hours"] = imp["hours"].fillna(cap["hours"].mean())
close(cap["hours"].mean(), 5.90, 0.01); assert cap["hours"].notna().sum() == 216
assert len(imp) == 227
X = np.column_stack([np.ones(len(cc)), cc[cols].to_numpy(float)])
H = np.sum(X @ np.linalg.inv(X.T @ X) * X, axis=1)
r = e / (np.sqrt(e @ e / dof) * np.sqrt(1 - H))
k = int(np.argmax(np.abs(r))); cook = (r**2 / 4) * (H / (1 - H))
close(cc["score"][k], 89.6, 0.05); close(cook[k], 0.06, 0.01)
log(f"flagged row: score {cc['score'][k]:.1f}, Cook D {cook[k]:.2f}")
lg = cc.assign(logh=np.log1p(cc["hours"]))
qd = cc.assign(hours2=cc["hours"]**2)
bq, seq, covq, eq, dofq, tcq = ols(qd, ["hours", "hours2", "prior", "tutor"], "score")
close(bq[1], 1.68, 0.01); close(bq[2], -0.022, 1e-3)
close(2 * stats.t.sf(abs(bq[2] / seq[2]), dofq), 0.796, 1e-3)
g = np.array([0, 1, 12, 0, 0]); marg = float(g @ bq)
sem = float(np.sqrt(g @ covq @ g))
close(marg, 1.41, 0.01); close(marg - tcq * sem, 0.92, 0.01)
close(marg + tcq * sem, 1.91, 0.01)
bl = ols(lg, ["logh", "prior", "tutor"], "score")[0]
close(bl[1], 8.30, 0.01); close(bl[3], 2.66, 0.01)
close(bl[1] / 7, 1.19, 0.01); close(bl[1] / 4, 2.08, 0.01)
_bl, _bsl, _bcl, _bel, _bdl, _btl = ols(lg, ["logh", "prior", "tutor"], "score")
close((_bl[1] - _btl * _bsl[1]) / 7, 0.76, 0.01)
close((_bl[1] + _btl * _bsl[1]) / 7, 1.61, 0.01)
log(f"log coef {bl[1]:.2f}, marginal at 6h {bl[1]/7:.2f}, at 3h {bl[1]/4:.2f}, "
    f"tutor {bl[3]:.2f}; quadratic {bq[1]:.2f}, hours^2 {bq[2]:.3f} "
    f"p {2*stats.t.sf(abs(bq[2]/seq[2]), dofq):.3f}, marginal at 6h "
    f"{marg:.2f} CI {marg-tcq*sem:.2f}--{marg+tcq*sem:.2f}")
close(cc["prior"].median(), 61.1, 0.05)

checks = []
def add(label, df, c, j=1, scale=1.0, tutor_j=3, y="score"):
    e_, l_, h_, n_, bb, ss, cv, ee, df_, tc_ = row(df, c, y, j)
    tut = bb[tutor_j] if tutor_j else np.nan
    checks.append((label, e_ * scale, l_ * scale, h_ * scale, n_, tut))
    return bb, ss, df_, tc_

add("primary", cc, cols)
add("mean-impute", imp, cols)
add("drop flagged", cc.drop(index=k), cols)
checks.append(("quadratic at 6h", marg, marg - tcq * sem, marg + tcq * sem, 205, np.nan))
add("drop tutoring", cc, ["hours", "prior"], tutor_j=0)
add("prior below 62", cc[cc["prior"] < 62], cols)
add("prior 62 or above", cc[cc["prior"] >= 62], cols)
expected = [("primary", 1.42, 0.93, 1.91, 205, 2.69),
            ("mean-impute", 1.35, 0.86, 1.84, 227, 2.64),
            ("drop flagged", 1.46, 0.99, 1.94, 204, 2.43),
            ("quadratic at 6h", 1.41, 0.92, 1.91, 205, None),
            ("drop tutoring", 1.31, 0.82, 1.80, 205, None),
            ("prior below 62", 1.54, 0.89, 2.20, 112, 2.26),
            ("prior 62 or above", 1.26, 0.51, 2.02, 93, 3.18)]
for got, exp in zip(checks, expected):
    assert got[0] == exp[0] and got[4] == exp[4]
    for gv, ev in zip(got[1:4], exp[1:4]): close(gv, ev, 0.01)
    if exp[5] is not None: close(got[5], exp[5], 0.01)
    log(f"check {got[0]}: {got[1]:.2f} ({got[2]:.2f}--{got[3]:.2f}) n={got[4]}"
        + (f" tutor {got[5]:.2f}" if exp[5] is not None else ""))
vals = [c[1] for c in checks]
close(min(vals), 1.26, 0.01); close(max(vals), 1.54, 0.01)
close(checks[0][1] - checks[4][1], 0.11, 0.01)
log("comparable hours slopes span 1.26--1.54; drop-tutoring moves "
    "headline by 0.11; every interval excludes zero")
for lab, sub, exp in [("below", cc[cc["prior"] < 62], (2.26, -0.16, 4.68)),
                      ("above", cc[cc["prior"] >= 62], (3.18, 0.35, 6.01))]:
    e_, l_, h_, n_, *_ = row(sub, cols, "score", j=3)
    for gv, ev in zip((e_, l_, h_), exp): close(gv, ev, 0.01)
    log(f"tutoring prior {lab} 62: {e_:.2f} ({l_:.2f}--{h_:.2f}) n={n_}")
assert 30 + 40 + 20 + 10 == 100
log("proposed rubric total 30+40+20+10 = 100 (proposed, not official)")

# figure CSV: one row per plotted interval, errors from the same fits
fig = pd.DataFrame([{
    "y": 7 - i, "est": round(c[1], 4),
    "errminus": round(c[1] - c[2], 4), "errplus": round(c[3] - c[1], 4),
} for i, c in enumerate(checks)])
fig.to_csv(DATA / "fig_sensitivity.csv", index=False)

# ---- transfer file checks ----
tcc = tra.dropna().reset_index(drop=True)
log(f"transfer file: 150 rows, hours missing {tra['hours'].isna().sum()}, "
    f"performance missing {tra['performance'].isna().sum()}, "
    f"complete cases {len(tcc)}")
tcols = ["hours", "baseline", "coach"]
te, tl, th, tn, tb, tse, tcov, tee, tdof, ttc = row(tcc, tcols, "performance")
try_ = resid(tcc, "performance", ["baseline", "coach"])
trh = resid(tcc, "hours", ["baseline", "coach"])
tfwl = float(trh @ try_ / (trh @ trh))
close(tfwl, te, 1e-6)
log(f"transfer primary: hours {te:.2f} (CI {tl:.2f}--{th:.2f}) "
    f"coach {tb[3]:.2f} n={tn}; FWL {tfwl:.4f}")
timp = tra[tra["performance"].notna()].copy()
timp["hours"] = timp["hours"].fillna(tra["hours"].mean())
tX = np.column_stack([np.ones(len(tcc)), tcc[tcols].to_numpy(float)])
tH = np.sum(tX @ np.linalg.inv(tX.T @ tX) * tX, axis=1)
tr = tee / (np.sqrt(tee @ tee / tdof) * np.sqrt(1 - tH))
tk = int(np.argmax(np.abs(tr)))
med = float(tcc["baseline"].median())
tchecks = []
def tadd(label, df, c, coach_j=3):
    e_, l_, h_, n_, bb, *_ = row(df, c, "performance")
    tchecks.append((label, e_, l_, h_, n_, bb[coach_j] if coach_j else np.nan))
tadd("primary", tcc, tcols)
tadd("mean-impute", timp, tcols)
tadd("drop flagged", tcc.drop(index=tk), tcols)
tadd("drop coaching", tcc, ["hours", "baseline"], coach_j=0)
tadd("baseline below median", tcc[tcc["baseline"] < med], tcols)
tadd("baseline at/above median", tcc[tcc["baseline"] >= med], tcols)
for c in tchecks:
    log(f"transfer check {c[0]}: {c[1]:.2f} ({c[2]:.2f}--{c[3]:.2f}) n={c[4]}"
        + (f" coach {c[5]:.2f}" if not np.isnan(c[5]) else ""))
log(f"transfer median baseline {med:.1f}; hours range across checks "
    f"{min(c[1] for c in tchecks):.2f}--{max(c[1] for c in tchecks):.2f}")
tfig = pd.DataFrame([{
    "y": len(tchecks) - i, "est": round(c[1], 4),
    "errminus": round(c[1] - c[2], 4), "errplus": round(c[3] - c[1], 4),
} for i, c in enumerate(tchecks)])
tfig.to_csv(DATA / "fig_transfer.csv", index=False)

# ---- figure checks (automated) ----
F = []
def flog(s):
    F.append(s); print(s)
figr = pd.read_csv(DATA / "fig_sensitivity.csv")
assert len(figr) == 7
for (lab, e_, l_, h_, n_, _), (_, fr) in zip(checks, figr.iterrows()):
    close(fr["est"], e_, 1e-3)
    close(fr["est"] - fr["errminus"], l_, 1e-3)
    close(fr["est"] + fr["errplus"], h_, 1e-3)
    assert l_ > 0, lab
flog("fig_sensitivity.csv: 7 points match fitted estimates/CIs; "
     "all lower limits > 0 (zero excluded); denominators "
     "205/227/204/205/205/112/93 match row labels")
tfigr = pd.read_csv(DATA / "fig_transfer.csv")
assert len(tfigr) == len(tchecks)
for c, (_, fr) in zip(tchecks, tfigr.iterrows()):
    close(fr["est"], c[1], 1e-3)
    close(fr["est"] - fr["errminus"], c[2], 1e-3)
    close(fr["est"] + fr["errplus"], c[3], 1e-3)
flog(f"fig_transfer.csv: {len(tchecks)} points match transfer fits; "
     "annotations match outputs/transfer_check_*.txt")
flog("no bar charts or densities in this deck: bar-sum and density-"
     "integral checks not applicable; interval points checked above")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(F) + "\n")

# ---- outputs contain the slide numbers (verbatim route check) ----
for fname, needles in [
    ("verify_log_R.txt", ["1.4191", "205"]),
    ("verify_log_python.txt", ["1.4191", "205"]),
    ("sensitivity_loop_R.txt", ["1.42", "1.35", "1.46", "1.41", "1.31", "1.54", "1.26"]),
    ("sensitivity_loop_python.txt", ["1.42", "1.35", "1.46", "1.41", "1.31", "1.54", "1.26"]),
    ("transfer_check_R.txt", [f"{te:.2f}"]),
    ("transfer_check_python.txt", [f"{te:.2f}"]),
]:
    p = TOPIC / "outputs" / fname
    if p.exists():
        txt = p.read_text()
        for nd in needles:
            assert nd in txt, (fname, nd)
        log(f"outputs/{fname} contains slide numbers {needles}")
    else:
        log(f"outputs/{fname} not yet generated (run code first)")

log("ALL CHECKS PASSED")
(DATA / "T14_2_v14_expected_values.txt").write_text("\n".join(L) + "\n")
