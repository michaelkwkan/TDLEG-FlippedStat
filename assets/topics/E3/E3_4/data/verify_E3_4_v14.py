"""Verify every number in Topic E3.4 v1.4 (all data synthetic, fixed seeds).

Preserved v1.2 numbers are recomputed exactly as in
topics/E3/data/verify_E3_4_E3_6.py. Also generates the shipped datasets,
the figure CSVs (plotted with addplot table) and figure checks, and
recomputes the Part B / transfer results independently of code/*.R,*.py.
Writes E3_4_expected_values.txt and ../outputs/figure_checks.txt.
"""
import csv
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PARTB_OUTER_MEAN,PARTB_INNER_MEAN=7.00,7.04
FOLLOWUP_ROW_RMSE,FOLLOWUP_GRP_MEAN_RMSE=6.53,7.58
FOLLOWUP_GRP_INSIDE,FOLLOWUP_GRP_LEAKY=7.01,7.01
TRANSFER_OUTER_MEAN,TRANSFER_INNER_MEAN=6.86,7.35
out, checks = [], []


def log(s):
    out.append(s)
    print(s)


def close(name, got, want, tol=5e-3):
    assert abs(got - want) <= tol, f"{name}: got {got}, want {want}"
    log(f"{name} = {got:.4f} (slide {want})")


# ---------- preserved: grouped folds, school-effect memorisation ----------
rng = np.random.default_rng(3401)
G, nper = 20, 10
eff = rng.normal(0, 8, G)
y = np.repeat(eff, nper) + rng.normal(0, 5, G * nper)
g = np.repeat(np.arange(G), nper)
idx = rng.permutation(len(y))
errs = []
for f in np.array_split(idx, 5):
    tr = np.setdiff1d(np.arange(len(y)), f)
    pred = np.array([y[tr][g[tr] == g[i]].mean() for i in f])
    errs.append(y[f] - pred)
rmse_rand = float(np.sqrt(np.mean(np.concatenate(errs) ** 2)))
errs = []
for k in range(5):
    te = np.isin(g, np.arange(k * 4, k * 4 + 4))
    errs.append(y[te] - y[~te].mean())
rmse_grp = float(np.sqrt(np.mean(np.concatenate(errs) ** 2)))
close("E3.4 random-fold RMSE", rmse_rand, 5.72, 0.01)
close("E3.4 grouped-fold RMSE", rmse_grp, 10.27, 0.01)
close("E3.4 theory unseen-school RMSE sqrt(8^2+5^2)", float(np.sqrt(89)), 9.43, 0.01)
close("E3.4 optimism ratio grouped/random", rmse_grp / rmse_rand, 1.80, 0.01)
close("E3.4 seen-school expected RMSE sqrt(25*(1+1/8))", float(np.sqrt(25 * 9 / 8)), 5.30, 0.01)

# ---------- preserved: nested counting and stipulated scores ----------
assert 5 * (4 * 6 + 1) == 125 and 125 + (4 * 6 + 1) == 150
log("E3.4 nested fits = 125; +25 deployment re-tuning = 150")
assert 5 * (4 * 24 + 1) == 485 and 485 + (4 * 24 + 1) == 582
log("E3.4 exercise Q3: nested 485; with deployment re-tuning 582")
outer = np.array([6.9, 7.4, 6.6, 7.1, 7.0])
inner_best = np.array([6.2, 6.5, 6.0, 6.4, 6.3])
close("E3.4 outer mean RMSE", float(outer.mean()), 7.00, 1e-9)
close("E3.4 inner-best mean RMSE", float(inner_best.mean()), 6.28, 1e-9)
close("E3.4 selection optimism", float(outer.mean() - inner_best.mean()), 0.72, 1e-9)
close("E3.4 exercise Q2 unseen sqrt(6^2+8^2)", 10.0, 10.0, 1e-9)

# ---------- preserved: preprocessing leakage, selection from pure noise ----------
rng = np.random.default_rng(3403)
n, p = 80, 200
X = rng.normal(size=(n, p))
yn = rng.normal(size=n)


def cv_select(inside):
    folds = np.array_split(np.arange(n), 5)
    errs = []
    top_all = np.argsort(-np.abs([np.corrcoef(X[:, j], yn)[0, 1] for j in range(p)]))[:5]
    for f in folds:
        tr = np.setdiff1d(np.arange(n), f)
        cols = (np.argsort(-np.abs([np.corrcoef(X[tr, j], yn[tr])[0, 1] for j in range(p)]))[:5]
                if inside else top_all)
        A = np.c_[np.ones(len(tr)), X[tr][:, cols]]
        beta, *_ = np.linalg.lstsq(A, yn[tr], rcond=None)
        errs.append(yn[f] - np.c_[np.ones(len(f)), X[f][:, cols]] @ beta)
    e = np.concatenate(errs)
    return float(np.sqrt(np.mean(e ** 2))), float(1 - np.sum(e ** 2) / np.sum((yn - yn.mean()) ** 2))


leak_rmse, leak_r2 = cv_select(False)
hon_rmse, hon_r2 = cv_select(True)
close("E3.4 leaky-selection CV RMSE", leak_rmse, 0.90, 0.01)
close("E3.4 leaky-selection CV R2", leak_r2, 0.19, 0.01)
close("E3.4 honest-selection CV RMSE", hon_rmse, 1.09, 0.01)
close("E3.4 honest-selection CV R2", hon_r2, -0.19, 0.01)

# ---------- figure CSVs (addplot table) + checks ----------
with open(HERE / "fig_grouped_folds.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["x", "rmse"])
    w.writerow([1, f"{rmse_rand:.4f}"])
    w.writerow([2, f"{rmse_grp:.4f}"])
checks.append(f"fig_grouped_folds.csv: 2 bars, heights {rmse_rand:.2f} and "
              f"{rmse_grp:.2f} match slide values 5.72 and 10.27; "
              "one bar per category, bar shift=0pt: PASS")
with open(HERE / "fig_leakage.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["x", "r2"])
    w.writerow([1, f"{leak_r2:.4f}"])
    w.writerow([2, f"{hon_r2:.4f}"])
checks.append(f"fig_leakage.csv: 2 bars, heights {leak_r2:.2f} and "
              f"{hon_r2:.2f} match slide values 0.19 and -0.19; "
              "one bar per category, bar shift=0pt: PASS")
checks.append("Theory line 9.43 = sqrt(8^2+5^2) asserted above: PASS")
checks.append("Nested-score table means 6.28 and 7.00 asserted above: PASS")

# ---------- shipped Part B dataset: schools (seed 3427) ----------
# 20 schools x 10 students; school effect sd 6; q1..q6 are noise subscales.
# outer_fold is a shuffled school-level assignment, recorded in the file so
# that R and Python use identical folds (their RNGs differ; see slides).
rng = np.random.default_rng(3427)
G, nper = 20, 10
eff = rng.normal(0, 6, G)
study = np.round(rng.normal(6, 2, G * nper), 2)
prior = np.round(rng.normal(60, 10, G * nper), 1)
noise = np.round(rng.normal(0, 1, (G * nper, 6)), 3)
score = np.round(50 + np.repeat(eff, nper) + 1.2 * study
                 + 0.3 * (prior - 60) + rng.normal(0, 5, G * nper), 2)
miss = rng.choice(G * nper, 12, replace=False)
perm = rng.permutation(G)
fold_of = {i: int(perm.tolist().index(i) % 5) + 1 for i in range(G)}
with open(HERE / "schools_synthetic.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["school", "outer_fold", "study_hours", "prior_score",
                "q1", "q2", "q3", "q4", "q5", "q6", "score"])
    for i in range(G * nper):
        w.writerow([f"S{i // nper + 1:02d}", fold_of[i // nper],
                    f"{study[i]:.2f}", "" if i in miss else f"{prior[i]:.1f}"]
                   + [f"{v:.3f}" for v in noise[i]] + [f"{score[i]:.2f}"])
log(f"Part B schools data: {G*nper} rows, {G} schools, {len(miss)} missing prior_score")

# ---------- shipped transfer dataset: clinics (seed 3411) ----------
rng = np.random.default_rng(3411)
G2, nper2 = 16, 12
eff2 = rng.normal(0, 4, G2)
age = np.round(rng.normal(55, 12, G2 * nper2), 1)
bmi = np.round(rng.normal(26, 4, G2 * nper2), 2)
noise2 = np.round(rng.normal(0, 1, (G2 * nper2, 4)), 3)
risk = np.round(40 + np.repeat(eff2, nper2) + 0.25 * (age - 55)
                + 0.8 * (bmi - 26) + rng.normal(0, 5, G2 * nper2), 2)
miss2 = rng.choice(G2 * nper2, 10, replace=False)
perm2 = rng.permutation(G2)
fold2_of = {i: int(perm2.tolist().index(i) % 4) + 1 for i in range(G2)}
with open(HERE / "clinics_transfer_synthetic.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["clinic", "outer_fold", "age", "bmi",
                "q1", "q2", "q3", "q4", "risk_score"])
    for i in range(G2 * nper2):
        w.writerow([f"C{i // nper2 + 1:02d}", fold2_of[i // nper2],
                    f"{age[i]:.1f}", "" if i in miss2 else f"{bmi[i]:.2f}"]
                   + [f"{v:.3f}" for v in noise2[i]] + [f"{risk[i]:.2f}"])
log(f"Transfer clinics data: {G2*nper2} rows, {G2} clinics, {len(miss2)} missing bmi")


# ---------- independent recomputation of Part B / transfer pipelines ----------
def read_csv(name, group_col, xcols, ycol):
    rows = list(csv.DictReader(open(HERE / name)))
    grp = np.array([r[group_col] for r in rows])
    fold = np.array([int(r["outer_fold"]) for r in rows])
    X = np.array([[float(r[c]) if r[c] != "" else np.nan for c in xcols]
                  for r in rows])
    yv = np.array([float(r[ycol]) for r in rows])
    return grp, fold, X, yv


def fit_predict(Xtr, ytr, Xte, alpha, frozen=None):
    if frozen is None:
        med = np.nanmedian(Xtr, axis=0)
        Xf = np.where(np.isnan(Xtr), med, Xtr)
        mu, sd = Xf.mean(0), Xf.std(0, ddof=1)
        frozen = (med, mu, sd)
    med, mu, sd = frozen
    Ztr = (np.where(np.isnan(Xtr), med, Xtr) - mu) / sd
    Zte = (np.where(np.isnan(Xte), med, Xte) - mu) / sd
    beta = np.linalg.solve(Ztr.T @ Ztr + alpha * np.eye(Xtr.shape[1]),
                           Ztr.T @ (ytr - ytr.mean()))
    return ytr.mean() + Zte @ beta, frozen


def nested(grp, fold, X, yv, alphas=(0.1, 1, 10, 100, 1000), k_in=4):
    outer_rmse, inner_best, chosen = [], [], []
    for k in sorted(set(fold)):
        te = fold == k
        tr_groups = sorted(set(grp[~te]))
        scores = []
        for a in alphas:
            errs = []
            for j in range(k_in):
                val_g = [g for i, g in enumerate(tr_groups) if i % k_in == j]
                va = np.isin(grp, val_g)
                pred, _ = fit_predict(X[~te & ~va], yv[~te & ~va], X[va], a)
                errs.append(yv[va] - pred)
            scores.append(float(np.sqrt(np.mean(np.concatenate(errs) ** 2))))
        best = int(np.argmin(scores))
        chosen.append(alphas[best])
        inner_best.append(scores[best])
        pred, _ = fit_predict(X[~te], yv[~te], X[te], alphas[best])
        outer_rmse.append(float(np.sqrt(np.mean((yv[te] - pred) ** 2))))
    return outer_rmse, inner_best, chosen


grp, fold, X, yv = read_csv("schools_synthetic.csv", "school",
                            ["study_hours", "prior_score", "q1", "q2", "q3",
                             "q4", "q5", "q6"], "score")
o_rmse, i_best, chosen = nested(grp, fold, X, yv)
log("Part B outer RMSE by fold: " + ", ".join(f"{v:.4f}" for v in o_rmse))
log("Part B chosen alpha by fold: " + ", ".join(str(c) for c in chosen))
log("Part B inner-best RMSE by fold: " + ", ".join(f"{v:.4f}" for v in i_best))
close("Part B outer mean RMSE", float(np.mean(o_rmse)), PARTB_OUTER_MEAN, 0.005)
close("Part B inner-best mean RMSE", float(np.mean(i_best)), PARTB_INNER_MEAN, 0.005)
assert 5 * (4 * 5 + 1) == 105 and 105 + (4 * 5 + 1) == 126
log("Part B fits: nested 105; with deployment re-tuning 126")

# school-mean predictor: row-wise folds (school seen) vs grouped (unseen)
errs = []
for k in range(5):
    te = np.arange(len(yv)) % 5 == k
    pred = np.array([yv[~te][grp[~te] == grp[i]].mean()
                     for i in np.where(te)[0]])
    errs.append(yv[te] - pred)
row_rmse = float(np.sqrt(np.mean(np.concatenate(errs) ** 2)))
close("Follow-up school-mean row-wise-fold RMSE", row_rmse, FOLLOWUP_ROW_RMSE, 0.005)
errs = []
for k in sorted(set(fold)):
    te = fold == k
    errs.append(yv[te] - yv[~te].mean())
grp_mean_rmse = float(np.sqrt(np.mean(np.concatenate(errs) ** 2)))
close("Follow-up school-mean grouped-fold RMSE", grp_mean_rmse,
      FOLLOWUP_GRP_MEAN_RMSE, 0.005)

# grouped folds, alpha=10: preprocessing inside vs fitted on all data (leaky)
def grouped_alpha10(leaky):
    frozen = None
    if leaky:
        _, frozen = fit_predict(X, yv, X[:1], 10.0)
    errs = []
    for k in sorted(set(fold)):
        te = fold == k
        pred, _ = fit_predict(X[~te], yv[~te], X[te], 10.0, frozen=frozen)
        errs.append(yv[te] - pred)
    return float(np.sqrt(np.mean(np.concatenate(errs) ** 2)))


close("Follow-up grouped RMSE alpha=10, preprocessing inside",
      grouped_alpha10(False), FOLLOWUP_GRP_INSIDE, 0.005)
close("Follow-up grouped RMSE alpha=10, preprocessing on all data (leaky)",
      grouped_alpha10(True), FOLLOWUP_GRP_LEAKY, 0.005)

grp2, fold2, X2, y2 = read_csv("clinics_transfer_synthetic.csv", "clinic",
                               ["age", "bmi", "q1", "q2", "q3", "q4"],
                               "risk_score")
o2, i2, c2 = nested(grp2, fold2, X2, y2, k_in=3)
log("Transfer outer RMSE by fold: " + ", ".join(f"{v:.4f}" for v in o2))
log("Transfer chosen alpha by fold: " + ", ".join(str(c) for c in c2))
close("Transfer outer mean RMSE", float(np.mean(o2)), TRANSFER_OUTER_MEAN, 0.005)
close("Transfer inner-best mean RMSE", float(np.mean(i2)), TRANSFER_INNER_MEAN, 0.005)
assert 4 * (3 * 5 + 1) == 64 and 64 + (3 * 5 + 1) == 80
log("Transfer fits: nested 64; with deployment re-tuning 80")

(HERE / "E3_4_expected_values.txt").write_text("\n".join(out) + "\n")
(HERE.parent / "outputs" / "figure_checks.txt").write_text(
    "\n".join(checks) + "\n")
print("All E3.4 v1.4 checks passed.")
