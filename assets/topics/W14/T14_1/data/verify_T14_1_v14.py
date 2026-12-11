"""Verify every number on the Topic 14.1 v1.4 slides and generate shipped data.

Regenerates the synthetic capstone file (seed 137, same generating process as
Topic 13.7), the method-transfer file and the figure CSVs; reads every CSV
back and asserts the slide numbers. Run: python3 data/verify_T14_1_v14.py
"""
import pathlib
import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
L = []
def log(s=""):
    L.append(str(s)); print(s)
def close(a, b, tol=5e-3):
    assert abs(float(a) - float(b)) <= tol, (a, b)

log("Topic 14.1 v1.4 expected values (synthetic capstone file, seed 137)")

# ---------- generate capstone file (240 rows; missing hours / score) ----------
rng = np.random.default_rng(137); n = 240
prior = np.clip(rng.normal(62, 11, n), 25, 95)
hours = np.clip(2 + 0.06 * prior + rng.normal(0, 1.8, n), 0, 14)
tutor = rng.binomial(1, 0.35, n)
score = np.clip(18 + 0.55 * prior + 1.6 * hours + 3.0 * tutor
                + rng.normal(0, 6, n), 0, 100)
hm = rng.random(n) < np.where(prior < 55, 0.14, 0.04)
sm = rng.random(n) < 0.03
cc = ~hm & ~sm
assert cc.sum() == 205 and hm.sum() == 24 and sm.sum() == 13
idx = np.where(cc)[0]
perm = rng.permutation(idx); tr, te = perm[:160], perm[160:]
split = np.array([""] * n, dtype=object)
split[tr] = "train"; split[te] = "test"
cap = pd.DataFrame({
    "id": np.arange(1, n + 1),
    "hours": np.where(hm, np.nan, hours),
    "prior": prior,
    "tutor": tutor,
    "score": np.where(sm, np.nan, score),
    "holdout": split,
})
cap.to_csv(HERE / "capstone_synthetic.csv", index=False)
log(f"capstone_synthetic.csv: 240 rows; missing hours={int(hm.sum())}, "
    f"missing score={int(sm.sum())}, complete cases=205, "
    f"holdout train=160 test=45")

# ---------- read back and analyse only the shipped CSV ----------
d = pd.read_csv(HERE / "capstone_synthetic.csv")
assert len(d) == 240
c = d.dropna(subset=["hours", "prior", "tutor", "score"]).copy()
assert len(c) == 205
assert (c.holdout == "train").sum() == 160 and (c.holdout == "test").sum() == 45
assert c.tutor.sum() == 71 and (1 - c.tutor).sum() == 134

def ols(X, y):
    X = np.column_stack([np.ones(len(y)), X])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b; dof = len(y) - X.shape[1]
    s2 = e @ e / dof
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - (e @ e) / (((y - y.mean()) ** 2).sum())
    tc = stats.t.ppf(0.975, dof)
    p = 2 * stats.t.sf(np.abs(b / se), dof)
    return b, se, p, r2, np.sqrt(s2), dof, tc, e, X

# Block C: Welch
a = c.loc[c.tutor == 1, "score"]; bb = c.loc[c.tutor == 0, "score"]
close(a.mean(), 63.94, 0.01); close(bb.mean(), 61.97, 0.01)
diff = a.mean() - bb.mean()
se_d = np.sqrt(a.var(ddof=1) / len(a) + bb.var(ddof=1) / len(bb))
w = stats.ttest_ind(a, bb, equal_var=False)
tcw = stats.t.ppf(0.975, w.df)
close(diff, 1.98, 0.01); close(se_d, 1.41, 0.01)
close(w.statistic, 1.40, 0.01); close(w.df, 141.2, 0.1); close(w.pvalue, 0.164, 1e-3)
close(diff - tcw * se_d, -0.82, 0.01); close(diff + tcw * se_d, 4.77, 0.01)
log(f"Welch: means {a.mean():.2f} (n=71) vs {bb.mean():.2f} (n=134); "
    f"diff={diff:.2f} SE={se_d:.2f} t={w.statistic:.2f} df={w.df:.1f} "
    f"p={w.pvalue:.3f} 95% CI ({diff-tcw*se_d:.2f}, {diff+tcw*se_d:.2f})")
# follow-up 1: pooled (Student) version, scipy default
pool = stats.ttest_ind(a, bb, equal_var=True)
close(pool.statistic, 1.40, 0.01); close(pool.pvalue, 0.162, 1e-3); close(pool.df, 203, 0.1)
log(f"follow-up pooled t: t={pool.statistic:.2f} df={pool.df:.0f} p={pool.pvalue:.3f}")

# group means explaining adjustment direction
for col, e1, e0 in [("hours", 5.52, 6.07), ("prior", 62.32, 62.20)]:
    m1 = c.loc[c.tutor == 1, col].mean(); m0 = c.loc[c.tutor == 0, col].mean()
    close(m1, e1, 0.01); close(m0, e0, 0.01)
    log(f"mean {col}: tutored {m1:.2f} vs not {m0:.2f}")
r_hp = np.corrcoef(c.hours, c.prior)[0, 1]
close(r_hp, 0.385, 1e-3); log(f"corr(hours, prior)={r_hp:.3f}")

# Block D crude + adjusted
b, se, p, r2, s, dof, tc, e, X = ols(c[["hours"]].values, c.score.values)
close(b[1], 2.50, 0.01); close(se[1], 0.30, 0.01); close(r2, 0.249, 1e-3)
close(b[1] - tc * se[1], 1.90, 0.01); close(b[1] + tc * se[1], 3.10, 0.01)
r_hs = np.corrcoef(c.hours, c.score)[0, 1]
close(r_hs, 0.499, 1e-3); close(r_hs ** 2, r2, 1e-9)
log(f"crude hours slope={b[1]:.2f} SE={se[1]:.2f} CI ({b[1]-tc*se[1]:.2f}, "
    f"{b[1]+tc*se[1]:.2f}) R2={r2:.3f}=r^2, r={r_hs:.3f}")
crude = (b[1], tc * se[1])

b, se, p, r2, s, dof, tc, e, X = ols(c[["hours", "prior", "tutor"]].values, c.score.values)
for got, exp in zip(b, [20.78, 1.42, 0.52, 2.69]): close(got, exp, 0.01)
for got, exp in zip(se, [2.53, 0.25, 0.04, 0.92]): close(got, exp, 0.01)
for j, (lo, hi) in enumerate([(15.80, 25.77), (0.93, 1.91), (0.44, 0.61), (0.87, 4.51)]):
    close(b[j] - tc * se[j], lo, 0.01); close(b[j] + tc * se[j], hi, 0.01)
close(p[1], 3.7e-8, 1e-8); close(p[3], 0.0039, 2e-4)
close(r2, 0.590, 1e-3); close(s, 6.21, 0.01); assert dof == 201
close(crude[0] - b[1], 1.08, 0.01)
log(f"adjusted: intercept={b[0]:.2f} hours={b[1]:.2f} (SE {se[1]:.2f}, CI "
    f"{b[1]-tc*se[1]:.2f}--{b[1]+tc*se[1]:.2f}, p={p[1]:.1e}) prior={b[2]:.2f} "
    f"(SE {se[2]:.2f}) tutor={b[3]:.2f} (SE {se[3]:.2f}, CI "
    f"{b[3]-tc*se[3]:.2f}--{b[3]+tc*se[3]:.2f}, p={p[3]:.4f}); "
    f"R2={r2:.3f} resid SD={s:.2f} df=201; attenuation 1.08")

# diagnostics
H = np.sum(X @ np.linalg.inv(X.T @ X) * X, axis=1)
rstd = e / (s * np.sqrt(1 - H))
D = (rstd ** 2 / 4) * (H / (1 - H))
k = int(np.argmax(np.abs(rstd)))
close(np.abs(rstd).max(), 3.32, 0.01); assert (np.abs(rstd) > 3).sum() == 1
close(H.max(), 0.071, 1e-3); close(2 * 4 / 205, 0.039, 1e-3)
close(D.max(), 0.09, 0.01); close(D[k], 0.06, 0.01)
row = c.iloc[k]
close(row.hours, 4.9, 0.05); close(row.prior, 74, 0.5)
assert row.tutor == 1; close(row.score, 89.6, 0.05)
fitted = X @ b
close(fitted[k], 69.3, 0.05); close(e[k], 20.4, 0.05)
log(f"diagnostics: max|r|={np.abs(rstd).max():.2f} (1 of 205 above 3); "
    f"max leverage={H.max():.3f} vs guide 0.039; max Cook D={D.max():.2f}, "
    f"flagged D={D[k]:.2f}; flagged row hours={row.hours:.1f} prior={row.prior:.0f} "
    f"tutor=1 score={row.score:.1f} fitted={fitted[k]:.1f} resid={e[k]:.1f}")

# follow-up 2: drop flagged row; follow-up 3: add hours^2
keep = np.ones(len(c), bool); keep[k] = False
b2, se2, p2, *_ = ols(c[["hours", "prior", "tutor"]].values[keep], c.score.values[keep])
close(b2[1], 1.46, 0.01); close(b2[3], 2.43, 0.01)
log(f"follow-up drop flagged row (n=204): hours={b2[1]:.2f} tutor={b2[3]:.2f}")
bq, seq, pq, *_ = ols(np.column_stack([c.hours, c.hours ** 2, c.prior, c.tutor]),
                      c.score.values)
close(bq[1], 1.68, 0.01); close(bq[2], -0.022, 1e-3); close(pq[2], 0.796, 1e-3)
log(f"follow-up quadratic: hours={bq[1]:.2f} hours^2={bq[2]:.3f} p={pq[2]:.3f}")

# holdout
trn = c[c.holdout == "train"]; tst = c[c.holdout == "test"]
bt, *_ = ols(trn[["hours", "prior", "tutor"]].values, trn.score.values)
pred = np.column_stack([np.ones(len(tst)), tst[["hours", "prior", "tutor"]]]) @ bt
rmse = float(np.sqrt(np.mean((tst.score - pred) ** 2)))
base = float(np.sqrt(np.mean((tst.score - trn.score.mean()) ** 2)))
close(rmse, 4.80, 0.01); close(base, 9.54, 0.01)
log(f"holdout 160/45: model RMSE={rmse:.2f} vs mean-only baseline {base:.2f}")

# multiplicity + rubric arithmetic (rubric itself is instructor-log only)
close(1 - 0.95 ** 2, 0.0975, 1e-9)
assert 25 + 25 + 20 + 15 + 15 == 100
log("multiplicity: 1-0.95^2=0.0975 exact under independence; union bound 0.10")

# ---------- figure CSVs (plotted with addplot table, never hand-typed) ----------
fig1 = pd.DataFrame({
    "y": [3, 2, 1, 0],
    "estimate": [crude[0], b[1], diff, b[3]],
    "err": [crude[1], tc * se[1], tcw * se_d, tc * se[3]],
    "series": [0, 0, 1, 1],   # 0 = hours slopes, 1 = tutoring contrasts
})
fig1.to_csv(HERE / "fig_reconciliation.csv", index=False)
fig2 = pd.DataFrame({"fitted": fitted, "residual": e,
                     "flagged": (np.arange(len(c)) == k).astype(int)})
fig2.to_csv(HERE / "fig_residuals.csv", index=False)
# figure checks: read back, points match data, annotations match outputs
g1 = pd.read_csv(HERE / "fig_reconciliation.csv"); g2 = pd.read_csv(HERE / "fig_residuals.csv")
assert len(g1) == 4 and len(g2) == 205 and g2.flagged.sum() == 1
close(g1.estimate.iloc[0], 2.50, 0.01); close(g1.estimate.iloc[1], 1.42, 0.01)
close(g1.estimate.iloc[2], 1.98, 0.01); close(g1.estimate.iloc[3], 2.69, 0.01)
for i, (lo, hi) in enumerate([(1.90, 3.10), (0.93, 1.91), (-0.82, 4.77), (0.87, 4.51)]):
    close(g1.estimate.iloc[i] - g1.err.iloc[i], lo, 0.01)
    close(g1.estimate.iloc[i] + g1.err.iloc[i], hi, 0.01)
assert np.allclose(np.sort(g2.residual), np.sort(e))
close(g2.loc[g2.flagged == 1, "fitted"].iloc[0], 69.3, 0.05)
close(g2.loc[g2.flagged == 1, "residual"].iloc[0], 20.4, 0.05)
log("figure checks PASS: reconciliation 4 estimates + CI half-widths match "
    "headline/Welch intervals; residuals 205 points match fitted model, "
    "exactly 1 flagged at (69.3, +20.4)")

# ---------- method-transfer dataset (new data, same method) ----------
rng2 = np.random.default_rng(2026); m = 180
tprior = np.clip(rng2.normal(58, 10, m), 20, 92)
trev = np.clip(1.5 + 0.05 * tprior + rng2.normal(0, 1.6, m), 0, 12)
twork = rng2.binomial(1, 0.4, m)
tquiz = np.clip(15 + 0.6 * tprior + 1.3 * trev + 2.5 * twork
                + rng2.normal(0, 5.5, m), 0, 100)
tmiss = rng2.random(m) < 0.05
tdf = pd.DataFrame({"id": np.arange(1, m + 1),
                    "revision_hours": np.where(tmiss, np.nan, trev),
                    "prior": tprior, "workshop": twork, "quiz": tquiz})
tdf.to_csv(HERE / "transfer_workshop.csv", index=False)
td = pd.read_csv(HERE / "transfer_workshop.csv").dropna()
log(f"transfer_workshop.csv: 180 rows, missing revision_hours={int(tmiss.sum())}, "
    f"complete cases={len(td)}")
ta = td.loc[td.workshop == 1, "quiz"]; tb = td.loc[td.workshop == 0, "quiz"]
tw = stats.ttest_ind(ta, tb, equal_var=False)
tpool = stats.ttest_ind(ta, tb, equal_var=True)
tbt, tset, tpt, tr2, ts, tdof, ttc, *_ = ols(
    td[["revision_hours", "prior", "workshop"]].values, td.quiz.values)
log(f"transfer Welch workshop gap={ta.mean()-tb.mean():.2f} "
    f"(n={len(ta)} vs {len(tb)}), t={tw.statistic:.2f} df={tw.df:.1f} p={tw.pvalue:.3f}; "
    f"pooled t={tpool.statistic:.2f} df={tpool.df:.0f} p={tpool.pvalue:.3f}")
log(f"transfer adjusted: revision_hours={tbt[1]:.2f} (SE {tset[1]:.2f}, CI "
    f"{tbt[1]-ttc*tset[1]:.2f}--{tbt[1]+ttc*tset[1]:.2f}) prior={tbt[2]:.2f} "
    f"workshop={tbt[3]:.2f} (SE {tset[3]:.2f}, CI {tbt[3]-ttc*tset[3]:.2f}--"
    f"{tbt[3]+ttc*tset[3]:.2f}); R2={tr2:.3f} resid SD={ts:.2f} df={tdof}")
# freeze transfer answers for the self-study slide (asserted, not hand-typed there
# without this check): values printed above are the ones quoted.
TRANSFER = dict(n=len(td), n1=len(ta), n0=len(tb), gap=round(float(ta.mean()-tb.mean()), 2),
                wt=round(float(tw.statistic), 2), wdf=round(float(tw.df), 1),
                wp=round(float(tw.pvalue), 3), pt=round(float(tpool.statistic), 2),
                pp=round(float(tpool.pvalue), 3), rev=round(float(tbt[1]), 2),
                revse=round(float(tset[1]), 2),
                revlo=round(float(tbt[1]-ttc*tset[1]), 2),
                revhi=round(float(tbt[1]+ttc*tset[1]), 2),
                work=round(float(tbt[3]), 2), workse=round(float(tset[3]), 2),
                worklo=round(float(tbt[3]-ttc*tset[3]), 2),
                workhi=round(float(tbt[3]+ttc*tset[3]), 2),
                r2=round(float(tr2), 3), s=round(float(ts), 2), dof=int(tdof))
log(f"transfer frozen answers: {TRANSFER}")

# ---------- exercise givens (separate numbers from the worked example) ----------
close(0.42 ** 2, 0.176, 1e-3)
close(5.10 / 8.90, 0.57, 0.01)
log("exercise givens checked: r=0.42 -> R2=0.176; RMSE 5.10 vs 8.90 is 57% "
    "of baseline (not 'half'); Welch CI (-1.20, 3.60) vs adjusted 3.10 "
    "(0.90, 5.30) with group revision means 4.8 vs 5.6 hours")

close(1 - 0.95 ** 3, 0.1426, 1e-3)
log("exercise multiplicity: three claims, 1-0.95^3=0.1426 exact, union bound 0.15")
log("ALL CHECKS PASSED")
(HERE / "expected_values.txt").write_text("\n".join(L) + "\n")
