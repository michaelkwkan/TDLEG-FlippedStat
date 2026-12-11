#!/usr/bin/env python3
"""Verify every number on Topic E4.4 (v1.4) slides and generate all
topic-local data and figure CSVs.

All data are SYNTHETIC teaching constructions (no real respondents or
districts): continuous rows constructed with fixed seeds to reproduce
stipulated correlation matrices and stated means/SDs essentially
exactly (whiten, then colour), shipped to CSV, read back and asserted.
Writes E4_4_v14_expected_values.txt beside this script.
"""
import csv
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
lines = []


def log(s=""):
    lines.append(s)
    print(s)


def close(a, b, tol=5e-3):
    assert abs(a - b) < tol, (a, b)


def exact_corr_data(n, Rm, seed, means, sds):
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
        for row in X:
            wr.writerow([fmt.format(v) if isinstance(v, float) else v
                         for v in row])
    back = np.genfromtxt(path, delimiter=",", skip_header=1)
    assert back.shape == np.asarray(X, dtype=float).shape, name
    log(f"shipped {name}: {back.shape[0]} rows x {back.shape[1]} cols, "
        "read back OK")
    return back


def pca_of_R(R):
    w, V = np.linalg.eigh(R)
    idx = np.argsort(w)[::-1]
    return w[idx], V[:, idx]


# ------------------------------------------------------------------ survey
# Synthetic CUHK survey, n=180; variables study, sleep, exercise, social
# (weekly hours; sleep is hours per night). Stipulated correlation matrix.
R = np.array([[1, .3, .2, -.1],
              [.3, 1, .4, .1],
              [.2, .4, 1, .2],
              [-.1, .1, .2, 1.]])
w, V = pca_of_R(R)
if V[0, 0] < 0:
    V[:, 0] *= -1          # convention: study loads positively on PC1
if V[3, 1] < 0:
    V[:, 1] *= -1          # convention: social loads positively on PC2
load = V * np.sqrt(w)
log("E4.4 eigenvalues " + " ".join(f"{x:.3f}" for x in w))
for got, want in zip(w, [1.636, 1.110, 0.674, 0.580]):
    close(got, want)
close(w.sum(), 4.0, 1e-9)
log("E4.4 variance % " + " ".join(f"{100*x/4:.1f}" for x in w))
log("E4.4 cumulative % " + " ".join(f"{100*x:.1f}" for x in np.cumsum(w)/4))
close(100*w[0]/4, 40.9, 0.05)
close(100*np.cumsum(w)[1]/4, 68.7, 0.05)
close(100*(1-np.cumsum(w)[1]/4), 31.3, 0.05)
log("E4.4 PC1 weights " + " ".join(f"{x:.2f}" for x in V[:, 0]))
for got, want in zip(V[:, 0], [0.45, 0.62, 0.60, 0.22]):
    close(got, want, 0.01)
log("E4.4 PC1 loadings " + " ".join(f"{x:.2f}" for x in load[:, 0]))
log("E4.4 PC2 loadings " + " ".join(f"{x:.2f}" for x in load[:, 1]))
for got, want in zip(load[:, 0], [0.57, 0.80, 0.77, 0.28]):
    close(got, want, 0.01)
for got, want in zip(load[:, 1], [-0.59, -0.07, 0.21, 0.85]):
    close(got, want, 0.01)
# rounded-weight multiplication quoted on the weights/loadings slide
rw = np.round(V[:, 0], 2) * np.sqrt(w[0])
log("E4.4 rounded weights x sqrt(lambda1): " +
    " ".join(f"{x:.2f}" for x in rw))
for got, want in zip(rw, [0.58, 0.79, 0.77, 0.28]):
    close(got, want, 0.01)
close(np.sqrt(w[0]), 1.28, 0.01)
# reconstruction loss keeping k=2
R2 = V[:, :2] @ np.diag(w[:2]) @ V[:, :2].T
resid = R - R2
log(f"E4.4 k=2 residual total variance {w[2:].sum():.3f} of 4")
close(w[2:].sum(), 1.254)
off = resid - np.diag(np.diag(resid))
log(f"E4.4 k=2 worst off-diagonal residual {np.abs(off).max():.2f}")
close(np.abs(off).max(), 0.24, 0.01)
comm2 = (load[:, :2] ** 2).sum(axis=1)
log("E4.4 k=2 communalities " + " ".join(f"{x:.2f}" for x in comm2))
for got, want in zip(comm2, [0.67, 0.64, 0.64, 0.79]):
    close(got, want, 0.01)
comm3 = (load[:, :3] ** 2).sum(axis=1)
log("E4.4 k=3 communalities " + " ".join(f"{x:.2f}" for x in comm3) +
    f"; cumulative share {100*np.cumsum(w)[2]/4:.1f}%")
# sign flip identity
rng = np.random.default_rng(44)
Z = rng.standard_normal((180, 4)) @ np.linalg.cholesky(R).T
s1 = Z @ V[:, 0]
assert np.allclose(Z @ (-V[:, 0]), -s1)
log("E4.4 sign flip negates scores exactly; corr(s,-s) = -1")

survey = ship_csv("pca_survey_synthetic.csv",
                  ["study", "sleep", "exercise", "social"],
                  exact_corr_data(180, R, 48, [14, 7.2, 7, 6],
                                  [5, 1.1, 2, 2]))
assert np.max(np.abs(np.corrcoef(survey, rowvar=False) - R)) < 2e-3
for got, want in zip(survey.mean(0), [14, 7.2, 7, 6]):
    close(got, want, 2e-3)
for got, want in zip(survey.std(0, ddof=1), [5, 1.1, 2, 2]):
    close(got, want, 2e-3)
log("E4.4 pca_survey_synthetic.csv reproduces R, means, SDs (seed 48)")

# unstandardised (covariance) PCA, quoted in the follow-up prompts:
# forgetting to standardise lets study hours (SD 5) dominate.
wc, _ = pca_of_R(np.cov(survey, rowvar=False))
log("E4.4 covariance-PCA eigenvalues " +
    " ".join(f"{x:.2f}" for x in wc) + "; shares % " +
    " ".join(f"{100*x/wc.sum():.1f}" for x in wc))
close(100*wc[0]/wc.sum(), 74.1, 0.1)

# ------------------------------------------------------------ figure CSVs
# Fig 1: PC2 score histogram, bins width 0.5, tails folded into end bins.
z = (survey - survey.mean(0)) / survey.std(0, ddof=1)
scores2 = z @ V[:, 1]
centres = np.arange(-2.5, 2.51, 0.5)
counts = np.histogram(np.clip(scores2, -2.75, 2.749999),
                      bins=np.arange(-2.75, 3.01, 0.5))[0]
assert counts.sum() == 180
log("E4.4 PC2 histogram counts " + " ".join(map(str, counts)) +
    f" (sum 180, score mean {scores2.mean():.3f}, "
    f"variance {scores2.var(ddof=1):.3f} = lambda2)")
for got, want in zip(counts, [3, 7, 11, 21, 28, 33, 34, 21, 13, 6, 3]):
    assert got == want, (got, want)   # preserved 14->11 correction
ship_csv("fig_pc2_hist.csv", ["centre", "count_a", "count_b"],
         [[float(c), float(a), float(b)]
          for c, a, b in zip(centres, counts, counts[::-1])],
         fmt="{:.2f}")
assert counts[::-1].sum() == 180  # mirrored package B, same students

# Fig 2: scree bars from the same eigenvalues.
ship_csv("fig_scree.csv", ["component", "eigenvalue"],
         [[float(i + 1), float(x)] for i, x in enumerate(w)], fmt="{:.4f}")
close(w.sum(), 4.0, 1e-9)

# Fig 3: grouped loadings bars, PC1 and PC2 by variable.
ship_csv("fig_loadings.csv", ["variable", "pc1", "pc2"],
         [[float(i + 1), float(load[i, 0]), float(load[i, 1])]
          for i in range(4)], fmt="{:.4f}")
for j in range(2):
    close((load[:, j] ** 2).sum(), w[j], 1e-9)
log("E4.4 loadings squared norms equal lambda1, lambda2 (figure check)")

# ------------------------------------------------- stipulated slide numbers
district = np.array([0.85, 0.78, 0.30, -0.55])
log(f"E4.4 district loadings illustrative: sum of squares "
    f"{(district**2).sum():.2f} (would be lambda1), each |loading| <= 1")
close((district ** 2).sum(), 1.72, 0.01)
close((2.4 + 1.2) / 4, 0.90, 1e-9)
log("E4.4 exercise eigenvalues 2.4 1.2 0.8 0.6: k=2 retains 90%")

# ------------------------------------------------------- transfer dataset
# Synthetic districts, n=120: rent (HK$000/month), mtr_density (stations
# per km2), school_places (thousands), elderly_share (percent).
Rt = np.array([[1, .55, .10, -.35],
               [.55, 1, .15, -.30],
               [.10, .15, 1, -.05],
               [-.35, -.30, -.05, 1.]])
wt, Vt = pca_of_R(Rt)
if Vt[0, 0] < 0:
    Vt[:, 0] *= -1          # convention: rent loads positively on PC1
if Vt[2, 1] < 0:
    Vt[:, 1] *= -1          # convention: school places positive on PC2
loadt = Vt * np.sqrt(wt)
log("E4.4 transfer eigenvalues " + " ".join(f"{x:.3f}" for x in wt))
log("E4.4 transfer variance % " + " ".join(f"{100*x/4:.1f}" for x in wt) +
    f"; k=2 cumulative {100*np.cumsum(wt)[1]/4:.1f}%")
log("E4.4 transfer PC1 loadings " + " ".join(f"{x:.2f}" for x in loadt[:, 0]))
log("E4.4 transfer PC2 loadings " + " ".join(f"{x:.2f}" for x in loadt[:, 1]))
commt = (loadt[:, :2] ** 2).sum(axis=1)
log("E4.4 transfer k=2 communalities " +
    " ".join(f"{x:.2f}" for x in commt))
for got, want in zip(wt, [1.848, 0.974, 0.733, 0.444]):
    close(got, want)
for got, want in zip(loadt[:, 0], [0.83, 0.82, 0.28, -0.65]):
    close(got, want, 0.01)
for got, want in zip(loadt[:, 1], [-0.12, 0.00, 0.94, 0.26]):
    close(got, want, 0.01)
for got, want in zip(commt, [0.70, 0.67, 0.97, 0.49]):
    close(got, want, 0.01)
transfer = ship_csv(
    "transfer_districts_synthetic.csv",
    ["rent", "mtr_density", "school_places", "elderly_share"],
    exact_corr_data(120, Rt, 444, [18, 0.8, 12, 16], [6, 0.5, 4, 5]))
assert np.max(np.abs(np.corrcoef(transfer, rowvar=False) - Rt)) < 2e-3
log("E4.4 transfer_districts_synthetic.csv reproduces Rt (seed 444)")

log("ALL CHECKS PASSED")
(HERE / "E4_4_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
