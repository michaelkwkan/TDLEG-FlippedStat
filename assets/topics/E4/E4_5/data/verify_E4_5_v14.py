#!/usr/bin/env python3
"""Verify every number on Topic E4.5 (v1.4) slides and generate its data.

All data are synthetic teaching constructions defined by the matrices
below (no real respondents). belonging_synthetic.csv reproduces the
stipulated covariance matrix (item 5 stored UNrecoded, as recorded) and
item means essentially exactly; transfer_studyspace_synthetic.csv does
the same for the method-transfer exercise (item 6 reverse-worded, stored
unrecoded). Both are continuous synthetic scores, not literal bounded
1-5 Likert responses. Figure CSVs are written here too, so every
statistical figure is plotted from the same script as the slide numbers.
Writes E4_5_v14_expected_values.txt beside this script.
"""
import csv
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
OUT = HERE / "E4_5_v14_expected_values.txt"
lines = []


def log(s=""):
    lines.append(s)
    print(s)


def close(a, b, tol=5e-3):
    assert abs(a - b) < tol, (a, b)


def exact_corr_data(n, Rm, seed, means, sds):
    """Continuous synthetic rows whose sample correlation is Rm and
    whose sample means/SDs are as stated (whiten, then colour)."""
    rng = np.random.default_rng(seed)
    Z = rng.standard_normal((n, Rm.shape[0]))
    Z = Z - Z.mean(0)
    w_, V_ = np.linalg.eigh(np.cov(Z, rowvar=False))
    Zw = Z @ V_ @ np.diag(1 / np.sqrt(w_)) @ V_.T
    return Zw @ np.linalg.cholesky(Rm).T * np.asarray(sds) + np.asarray(means)


def ship_csv(name, header, X, fmt="{:.4f}"):
    path = HERE / name
    with path.open("w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(header)
        wr.writerows([[fmt.format(v) for v in row] for row in X])
    back = np.genfromtxt(path, delimiter=",", skip_header=1)
    assert back.shape == X.shape
    log(f"shipped {name}: {back.shape[0]} rows x {back.shape[1]} cols, "
        f"read back OK")
    return back


def alpha(M):
    k = len(M)
    return k / (k - 1) * (1 - np.trace(M) / M.sum())


def item_stats(C):
    """Alpha-if-deleted and corrected item-total r from covariance C."""
    k = len(C)
    a_del, citc = [], []
    for i in range(k):
        keep = [j for j in range(k) if j != i]
        a_del.append(alpha(C[np.ix_(keep, keep)]))
        citc.append(C[i, keep].sum()
                    / np.sqrt(C[i, i] * C[np.ix_(keep, keep)].sum()))
    return np.array(a_del), np.array(citc)


# ------------------------------------------------- belonging scale (main)
# Synthetic 5-item belonging scale (1-5), n=240 stipulated; covariance
# matrix stipulated. Item 5 is reverse-worded; C holds it UNrecoded.
C = np.array([[1.44, .72, .66, .60, -.48],
              [.72, 1.21, .55, .50, -.40],
              [.66, .55, 1.00, .45, -.35],
              [.60, .50, .45, .81, -.30],
              [-.48, -.40, -.35, -.30, 1.00]])
means5 = np.array([3.8, 3.6, 3.1, 3.4, 2.7])
sds5 = np.sqrt(np.diag(C))
log("E4.5 item SDs " + " ".join(f"{x:.2f}" for x in sds5))
for got, want in zip(sds5, [1.20, 1.10, 1.00, 0.90, 1.00]):
    close(got, want)

log(f"E4.5 alpha item5 unrecoded {alpha(C):.3f}")
close(alpha(C), 0.521)
C2 = C.copy()
C2[4, :] *= -1
C2[:, 4] *= -1
log(f"E4.5 alpha item5 recoded {alpha(C2):.3f}")
close(alpha(C2), 0.809)
log(f"E4.5 total-score variance recoded {C2.sum():.2f}, "
    f"sum item variances {np.trace(C2):.2f}")
close(C2.sum(), 15.48, 0.01)
close(np.trace(C2), 5.46, 0.01)
close(1.25 * (1 - 5.46 / 15.48), 0.809, 0.01)

a_del, citc = item_stats(C2)
for i in range(5):
    log(f"E4.5 item{i+1} alpha-if-deleted {a_del[i]:.3f} "
        f"corrected item-total {citc[i]:.3f}")
    close(a_del[i], [0.75, 0.76, 0.76, 0.77, 0.81][i], 0.01)
    close(citc[i], [0.68, 0.63, 0.62, 0.62, 0.45][i], 0.01)
log(f"E4.5 alpha delete item5 {a_del[4]:.3f} vs recode {alpha(C2):.3f}, "
    f"difference {a_del[4] - alpha(C2):.3f}")
close(a_del[4], 0.813)
close(a_del[4] - alpha(C2), 0.004, 0.01)
unc = C2[4].sum() / np.sqrt(C2[4, 4] * C2.sum())
log(f"E4.5 item5 uncorrected item-total {unc:.3f} vs corrected "
    f"{citc[4]:.3f}")
close(unc, 0.64, 0.01)

d = np.sqrt(np.diag(C2))
Rc = C2 / np.outer(d, d)
rbar = (Rc.sum() - 5) / 20
log(f"E4.5 mean inter-item r {rbar:.3f}, standardised alpha "
    f"{5 * rbar / (1 + 4 * rbar):.3f}")
close(rbar, 0.460)
close(5 * rbar / (1 + 4 * rbar), 0.810)

# length effect at rbar = 0.30 (Spearman-Brown / standardised form)
for k, want in [(3, 0.56), (5, 0.68), (10, 0.81), (20, 0.90)]:
    val = k * 0.3 / (1 + (k - 1) * 0.3)
    log(f"E4.5 alpha k={k} rbar=0.30 -> {val:.3f}")
    close(val, want, 0.01)

# multidimensional counterexample: two blocks, within r=.6, between r=.3
R6 = np.full((6, 6), 0.3)
R6[:3, :3] = 0.6
R6[3:, 3:] = 0.6
np.fill_diagonal(R6, 1.0)
rb6 = (R6.sum() - 6) / 30
log(f"E4.5 two-block scale rbar {rb6:.3f} alpha "
    f"{6 * rb6 / (1 + 5 * rb6):.3f} (two dimensions, alpha still > 0.8)")
close(rb6, 0.42, 0.01)
close(6 * rb6 / (1 + 5 * rb6), 0.81, 0.01)

# exercises
close(4 * 0.25 / (1 + 3 * 0.25), 0.57, 0.01)
close(12 * 0.25 / (1 + 11 * 0.25), 0.80, 0.01)
close(1.25 * (1 - 6.0 / 15.0), 0.75, 0.01)
close(20 * 0.55 / (1 + 19 * 0.55), 0.96, 0.01)
log("E4.5 exercises: k=4 rbar=0.25 alpha 0.571; k=12 for 0.80; "
    "sum var 6.0 total 15.0 k=5 alpha 0.75; k=20 rbar=0.55 alpha 0.961")

# shipped belonging file: exact stipulated covariance (item 5 unrecoded)
Rc_unrec = C / np.outer(sds5, sds5)
belong = ship_csv("belonging_synthetic.csv",
                  [f"item{i}" for i in range(1, 6)],
                  exact_corr_data(240, Rc_unrec, 45, means5, sds5))
assert np.max(np.abs(np.cov(belong, rowvar=False) - C)) < 2e-3
for got, want in zip(belong.mean(0), means5):
    close(got, want, 2e-3)
close(6 - belong[:, 4].mean(), 3.3, 2e-3)
rec = belong.copy()
rec[:, 4] = 6 - rec[:, 4]
close(alpha(np.cov(belong, rowvar=False)), 0.521, 2e-3)
close(alpha(np.cov(rec, rowvar=False)), 0.809, 2e-3)
a_del_f, citc_f = item_stats(np.cov(rec, rowvar=False))
assert np.max(np.abs(a_del_f - a_del)) < 2e-3
assert np.max(np.abs(citc_f - citc)) < 2e-3
log("E4.5 belonging_synthetic.csv reproduces C, item means "
    "3.8 3.6 3.1 3.4 2.7 (recoded item5 mean 3.3), alpha 0.521 "
    "unrecoded / 0.809 recoded, item table as above")

# ------------------------------------------- transfer scale (new dataset)
# Synthetic 6-item study-space satisfaction scale (1-5), n=180; item 6
# reverse-worded, stored unrecoded. Correlations stipulated: 0.45 among
# items 1-5, -0.35 between item 6 (raw) and each of items 1-5.
Rt = np.full((6, 6), 0.45)
Rt[5, :] = -0.35
Rt[:, 5] = -0.35
np.fill_diagonal(Rt, 1.0)
means_t = np.array([3.9, 3.7, 3.5, 3.8, 3.4, 2.8])
sds_t = np.array([1.1, 1.0, 0.9, 1.0, 1.2, 1.0])
Ct = Rt * np.outer(sds_t, sds_t)
Ct2 = Ct.copy()
Ct2[5, :] *= -1
Ct2[:, 5] *= -1
log(f"E4.5 transfer alpha item6 unrecoded {alpha(Ct):.3f}, "
    f"recoded {alpha(Ct2):.3f}")
rbar_t = ((np.where(np.eye(6, dtype=bool), 0, np.abs(Rt))).sum()) / 30
log(f"E4.5 transfer recoded mean inter-item r {rbar_t:.3f}, "
    f"standardised alpha {6 * rbar_t / (1 + 5 * rbar_t):.3f}")
a_del_t, citc_t = item_stats(Ct2)
log("E4.5 transfer corrected item-total "
    + " ".join(f"{x:.3f}" for x in citc_t))
log("E4.5 transfer alpha-if-deleted "
    + " ".join(f"{x:.3f}" for x in a_del_t))
log(f"E4.5 transfer recoded item6 mean {6 - means_t[5]:.1f}")
transfer = ship_csv("transfer_studyspace_synthetic.csv",
                    [f"item{i}" for i in range(1, 7)],
                    exact_corr_data(180, Rt, 20261210, means_t, sds_t))
assert np.max(np.abs(np.cov(transfer, rowvar=False) - Ct)) < 2e-3
for got, want in zip(transfer.mean(0), means_t):
    close(got, want, 2e-3)
trec = transfer.copy()
trec[:, 5] = 6 - trec[:, 5]
close(alpha(np.cov(transfer, rowvar=False)), alpha(Ct), 2e-3)
close(alpha(np.cov(trec, rowvar=False)), alpha(Ct2), 2e-3)
log("E4.5 transfer_studyspace_synthetic.csv reproduces stipulated "
    "covariance and means; alpha values as above")

# ------------------------------------------------------------- figures
# Fig 1: recoded item means (bars) with SDs, from the shipped file.
rec_means = rec.mean(0)
rec_sds = rec.std(0, ddof=1)
fig1 = np.column_stack([np.arange(1, 6), rec_means, rec_sds])
ship_csv("fig_item_means.csv", ["item", "mean_recoded", "sd"], fig1)
assert np.max(np.abs(rec_means - [3.8, 3.6, 3.1, 3.4, 3.3])) < 2e-3
assert np.max(np.abs(rec_sds - sds5)) < 2e-3
log("FIGURE fig_item_means.csv: 5 bars, one per item; plotted means "
    "3.8 3.6 3.1 3.4 3.3 and SDs match shipped belonging file PASS")

# Fig 2: standardised alpha vs k at rbar=0.30 (curve + marked points).
ks = np.arange(2, 22)
curve = ks * 0.3 / (1 + (ks - 1) * 0.3)
ship_csv("fig_alpha_length.csv", ["k", "alpha"], np.column_stack([ks, curve]))
marks = np.array([[k, k * 0.3 / (1 + (k - 1) * 0.3)]
                  for k in (3, 5, 10, 20)])
ship_csv("fig_alpha_marks.csv", ["k", "alpha"], marks)
for k, want in [(3, 0.56), (5, 0.68), (10, 0.81), (20, 0.90)]:
    close(k * 0.3 / (1 + (k - 1) * 0.3), want, 0.01)
assert np.all(np.diff(curve) > 0) and curve[-1] < 1.0
log("FIGURE fig_alpha_length.csv + fig_alpha_marks.csv: curve values "
    "match k*rbar/(1+(k-1)*rbar) at rbar=0.30, strictly increasing, "
    "marks 0.56/0.68/0.81/0.90 PASS")

# Fig 3: corrected item-total r (bars) and alpha-if-deleted (points),
# from the shipped file after recoding.
fig3 = np.column_stack([np.arange(1, 6), citc_f, a_del_f])
ship_csv("fig_item_total.csv",
         ["item", "corrected_r", "alpha_if_deleted"], fig3)
assert np.max(np.abs(citc_f - citc)) < 2e-3
assert np.max(np.abs(a_del_f - a_del)) < 2e-3
log("FIGURE fig_item_total.csv: 5 bars, one per item; corrected r "
    "0.68 0.63 0.62 0.62 0.45 and alpha-if-deleted match item table "
    "and verbatim outputs PASS")

log("ALL CHECKS PASSED")
OUT.write_text("\n".join(lines) + "\n")
