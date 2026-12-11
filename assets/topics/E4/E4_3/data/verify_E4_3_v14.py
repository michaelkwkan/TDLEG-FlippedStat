#!/usr/bin/env python3
"""Verify every number in Topic E4.3 (v1.4) and generate all figure CSVs.

Main data: synthetic Hong Kong-style neighbourhoods, n=60, seed 41
(same generator as topics/E4/data/verify_E4_1_E4_3.py, so the shipped
CSV matches Topics E4.1-E4.2). Transfer data: synthetic student
profiles, n=48, seed 43. No real statistics are used.
"""
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
lines = []


def log(s):
    lines.append(s)
    print(s)


def close(a, b, tol=5e-3):
    assert abs(a - b) < tol, (a, b)


def pca_corr(X):
    """Correlation PCA with the deck's sign convention applied later."""
    means, sds = X.mean(0), X.std(0, ddof=1)
    Z = (X - means) / sds
    cor = np.corrcoef(X, rowvar=False)
    w, V = np.linalg.eigh(cor)
    idx = np.argsort(w)[::-1]
    return means, sds, Z, cor, w[idx], V[:, idx]


# ---- main dataset (seed 41, identical to E4.1/E4.2) ----
rng = np.random.default_rng(41)
n = 60
urban = rng.normal(size=n)
access = rng.normal(size=n)
noise = rng.normal(size=(n, 4))
rent = 14 + 3.2 * urban + 1.8 * access + 1.1 * noise[:, 0]
commute = 42 - 7 * access + 3 * urban + 5 * noise[:, 1]
density = np.exp(2.6 + 0.55 * urban + 0.25 * noise[:, 2])
green = np.clip(28 - 6 * urban + 3 * access + 4 * noise[:, 3], 3, 60)
X = np.column_stack([rent, commute, density, green])
names = ["rent", "commute", "density", "green"]

csv_path = HERE / "neighbourhoods_synthetic.csv"
np.savetxt(csv_path, X, delimiter=",", header=",".join(names),
           comments="", fmt="%.12g")
back = np.loadtxt(csv_path, delimiter=",", skiprows=1)
assert back.shape == (60, 4) and np.allclose(back, X, rtol=1e-9, atol=1e-9)
log("CSV shipped: neighbourhoods_synthetic.csv 60x4, read back ok")

means, sds, Z, cor, w, V = pca_corr(X)
# sign convention: density loading on PC1 positive, commute on PC2 positive
if V[2, 0] < 0:
    V[:, 0] *= -1
if V[1, 1] < 0:
    V[:, 1] *= -1
scores = Z @ V
log(f"means {np.round(means,2)} sds {np.round(sds,2)}")
for got, want in zip(means, [13.60, 42.49, 15.88, 27.67]):
    close(got, want, 0.01)
for got, want in zip(sds, [3.755, 7.987, 9.918, 7.309]):
    close(got, want, 0.001)
log(f"eigenvalues {np.round(w,3)} props {np.round(w/4,3)} "
    f"cum {np.round(np.cumsum(w/4),3)}")
for got, want in zip(w, [2.263, 1.255, 0.295, 0.187]):
    close(got, want, 0.005)
close(w.sum(), 4.0, 1e-10)
close(100 * w[0] / 4, 56.6, 0.05)
close(100 * w[1] / 4, 31.4, 0.05)
close(100 * np.cumsum(w / 4)[1], 87.9, 0.05)
close(100 * np.cumsum(w / 4)[2], 95.3, 0.05)
close(100 * (1 - np.cumsum(w / 4)[1]), 12.1, 0.05)
log("loadings PC1 " + str(np.round(V[:, 0], 2)) +
    " PC2 " + str(np.round(V[:, 1], 2)))
for got, want in zip(V[:, 0], [0.49, 0.28, 0.59, -0.58]):
    close(got, want, 0.01)
for got, want in zip(V[:, 1], [-0.54, 0.78, -0.19, -0.27]):
    close(got, want, 0.01)
assert np.allclose(V.T @ V, np.eye(4), atol=1e-10)
assert np.allclose(scores.var(0, ddof=1), w, atol=1e-8)
assert np.abs(np.corrcoef(scores, rowvar=False) - np.eye(4)).max() < 1e-10
log(f"score SDs {np.round(scores.std(0,ddof=1),2)}; scores uncorrelated")
for got, want in zip(scores.std(0, ddof=1), [1.50, 1.12, 0.54, 0.43]):
    close(got, want, 0.01)
close(scores[:, 0].min(), -3.09, 0.02)
close(scores[:, 0].max(), 4.17, 0.02)
cl = V * np.sqrt(w)
log("correlation loadings PC1 " + str(np.round(cl[:, 0], 2)))
close(cl[2, 0], 0.89, 0.01)
close(cl[3, 0], -0.87, 0.01)
close(cl[1, 0], 0.42, 0.01)
recon = scores[:, :2] @ V[:, :2].T
rmse = np.sqrt(np.mean((Z - recon) ** 2))
close(rmse, 0.34, 0.01)
log(f"k=2 reconstruction RMSE {rmse:.2f} z-units")

# covariance PCA (follow-up / defaults comparison)
cov = np.cov(X, rowvar=False)
w2, V2 = np.linalg.eigh(cov)
i2 = np.argsort(w2)[::-1]
w2, V2 = w2[i2], V2[:, i2]
if V2[3, 0] < 0:
    V2[:, 0] *= -1
log(f"cov-PCA eigenvalues {np.round(w2,1)} props {np.round(w2/w2.sum(),3)}")
close(w2[0] / w2.sum(), 0.621, 0.002)
close(cov[2, 2], 98.4, 0.1)
log(f"cov PC1 vector {np.round(V2[:,0],2)} density var {cov[2,2]:.1f}")
for got, want in zip(V2[:, 0], [-0.19, -0.35, -0.75, 0.52]):
    close(got, want, 0.02)

# worked profiles A and B (from Topic E4.2)
A = np.array([18., 30, 20, 15])
B = np.array([15., 45, 12, 25])
za, zb = (A - means) / sds, (B - means) / sds
log(f"zA {np.round(za,2)} PC1 {za @ V[:,0]:.2f}; "
    f"zB {np.round(zb,2)} PC1 {zb @ V[:,0]:.2f}")
for got, want in zip(za, [1.17, -1.56, 0.42, -1.73]):
    close(got, want, 0.01)
close(za @ V[:, 0], 1.38, 0.01)
close(zb @ V[:, 0], 0.25, 0.01)

# ---- exercise arithmetic (new numbers, separate from worked example) ----
ex_w = np.array([2.40, 0.90, 0.45, 0.25])
assert abs(ex_w.sum() - 4.0) < 1e-12
log(f"exercise cum props {np.round(np.cumsum(ex_w/4)*100,2)}")
close(100 * np.cumsum(ex_w / 4)[0], 60.0, 1e-9)
close(100 * np.cumsum(ex_w / 4)[1], 82.5, 1e-9)
close(100 * np.cumsum(ex_w / 4)[2], 93.75, 1e-9)
close(0.62 * np.sqrt(2.40), 0.96, 0.01)          # exercise corr loading
ex_score = 0.55 * 0.80 + 0.30 * (-0.60) + 0.62 * 1.10 - 0.44 * (-0.90)
close(ex_score, 1.34, 0.01)
log(f"exercise corr loading {0.62*np.sqrt(2.40):.2f}, score {ex_score:.2f}")

# ---- transfer dataset: synthetic student profiles, seed 43 ----
rng2 = np.random.default_rng(43)
m = 48
focus = rng2.normal(size=m)
load = rng2.normal(size=m)
nz = rng2.normal(size=(m, 4))
study = np.clip(4.5 + 1.6 * focus + 0.8 * nz[:, 0], 0.5, None)
sleep = np.clip(7.2 - 0.7 * focus + 0.6 * nz[:, 1], 4, 10)
screen = np.clip(3.8 - 1.2 * focus + 0.9 * nz[:, 2], 0.3, None)
commute_min = np.clip(38 + 14 * load + 8 * nz[:, 3], 5, None)
T = np.column_stack([study, sleep, screen, commute_min])
tnames = ["study_hours", "sleep_hours", "screen_hours", "commute_min"]
tpath = HERE / "transfer_student_profile_synthetic.csv"
np.savetxt(tpath, T, delimiter=",", header=",".join(tnames),
           comments="", fmt="%.12g")
tback = np.loadtxt(tpath, delimiter=",", skiprows=1)
assert tback.shape == (48, 4) and np.allclose(tback, T, rtol=1e-9, atol=1e-9)
tm, tsd, tZ, tcor, tw, tV = pca_corr(T)
if tV[0, 0] < 0:
    tV[:, 0] *= -1
if tV[3, 1] < 0:
    tV[:, 1] *= -1
tscores = tZ @ tV
trecon = tscores[:, :2] @ tV[:, :2].T
trmse = np.sqrt(np.mean((tZ - trecon) ** 2))
log(f"transfer means {np.round(tm,2)} sds {np.round(tsd,2)}")
log(f"transfer eigenvalues {np.round(tw,3)} props {np.round(tw/4,3)} "
    f"cum2 {np.cumsum(tw/4)[1]:.3f}")
log("transfer loadings PC1 " + str(np.round(tV[:, 0], 2)) +
    " PC2 " + str(np.round(tV[:, 1], 2)))
log(f"transfer score SDs {np.round(tscores.std(0,ddof=1),2)} "
    f"k=2 RMSE {trmse:.2f}")
close(tw.sum(), 4.0, 1e-10)

# ---- figure CSVs + automated figure checks ----
def write_csv(fname, header, rows):
    p = HERE / fname
    p.write_text(header + "\n" + "\n".join(
        ",".join(f"{v:.6f}" for v in r) for r in rows) + "\n")
    return p


pct = 100 * w / 4
write_csv("fig_variance.csv", "comp,pct",
          [(i + 1, pct[i]) for i in range(4)])
assert abs(pct.sum() - 100) < 1e-9          # bars sum to 100%
log(f"fig_variance: 4 bars, pct {np.round(pct,1)} sum {pct.sum():.1f} PASS")

write_csv("fig_scree.csv", "comp,eigenvalue",
          [(i + 1, w[i]) for i in range(4)])
log(f"fig_scree: points match eigenvalues {np.round(w,3)} PASS")

write_csv("fig_loadings.csv", "var,pc1,pc2",
          [(i + 1, V[i, 0], V[i, 1]) for i in range(4)])
assert abs(np.sum(V[:, 0] ** 2) - 1) < 1e-10
assert abs(np.sum(V[:, 1] ** 2) - 1) < 1e-10
log("fig_loadings: 4 categories x 2 series, each column norm 1 PASS")

write_csv("fig_score_sd.csv", "comp,sd",
          [(i + 1, scores[:, i].std(ddof=1)) for i in range(4)])
assert np.allclose(scores.std(0, ddof=1), np.sqrt(w), atol=1e-10)
log("fig_score_sd: bar heights equal sqrt(eigenvalues) PASS")

write_csv("fig_scores.csv", "pc1,pc2",
          [(scores[i, 0], scores[i, 1]) for i in range(n)])
chk = np.loadtxt(HERE / "fig_scores.csv", delimiter=",", skiprows=1)
assert chk.shape == (60, 2)
assert np.allclose(chk, scores[:, :2], atol=1e-6)
log("fig_scores: 60 plotted points match computed scores PASS")

out = HERE / "E4_3_v14_expected_values.txt"
out.write_text("\n".join(lines) + "\nALL CHECKS PASSED\n")
print("ALL CHECKS PASSED")
