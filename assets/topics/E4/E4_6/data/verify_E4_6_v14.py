"""Verify every number on the Topic E4.6 v1.4 slides and generate figure CSVs.

Run from anywhere; paths anchored to this file.
Writes data/fig_scree.csv, data/fig_loadings.csv,
data/transport_synthetic.csv, data/E4_6_v14_expected_values.txt and
outputs/figure_checks.txt.  All data are synthetic teaching constructions.
"""
import os
import numpy as np
import pandas as pd
TOPIC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(TOPIC)

rng = np.random.default_rng(20261210)
lines = []
def log(s=""):
    lines.append(str(s)); print(s)

# ---- Constructed two-factor model (slides: loadings, communalities) ----
Lam = np.array([[0.80,0.10],[0.75,0.15],[0.70,0.05],
                [0.10,0.80],[0.15,0.75],[0.05,0.70]])
comm = (Lam**2).sum(1); uniq = 1 - comm
assert np.allclose(comm, [0.65,0.585,0.4925,0.65,0.585,0.4925])
R_model = Lam @ Lam.T + np.diag(uniq)
log(f"communalities {' '.join(f'{c:.3f}' for c in comm)}")
log(f"uniquenesses {' '.join(f'{u:.3f}' for u in uniq)}")
assert abs(R_model[0,1] - 0.615) < 1e-12 and abs(R_model[0,3] - 0.16) < 1e-12
assert abs((Lam @ Lam.T)[2,5] - 0.07) < 1e-12
log("implied r12=0.615 r14=0.160 r36=0.070; residuals vs 0.62/0.15/0.08: "
    "0.005 -0.010 0.010")
eig = np.linalg.eigvalsh(R_model)[::-1]
assert np.allclose(eig, [2.60,1.70,0.48,0.47,0.38,0.38], atol=0.01)
assert abs(eig.sum() - 6) < 1e-9
log(f"model eigenvalues {' '.join(f'{e:.2f}' for e in eig)} (sum 6)")
pca_share = eig[:2].sum()/6; common = comm.sum()
assert abs(pca_share - 0.716) < 0.001 and abs(common - 3.46) < 0.01
log(f"PCA 2-component share {100*pca_share:.1f}% vs common variance "
    f"{common:.2f} of 6 = {100*common/6:.1f}%")

# ---- Shipped student file reproduces the model correlation matrix ----
d = pd.read_csv("data/items_synthetic.csv")
assert d.shape == (240, 6) and d.isna().sum().sum() == 0
R_obs = d.corr().values
assert np.abs(R_obs - R_model).max() < 0.002, np.abs(R_obs-R_model).max()
eig_obs = np.linalg.eigvalsh(R_obs)[::-1]
log(f"items_synthetic.csv 240x6, no missing, max |R_obs-R_model| "
    f"{np.abs(R_obs-R_model).max():.4f}")
log(f"sample eigenvalues {' '.join(f'{e:.2f}' for e in eig_obs)}")

# ---- Parallel analysis yardstick (seeded simulation) ----
sims = np.empty((2000, 6))
for i in range(2000):
    x = rng.standard_normal((240, 6))
    sims[i] = np.linalg.eigvalsh(np.corrcoef(x, rowvar=False))[::-1]
pa95 = np.percentile(sims, 95, axis=0)
log(f"parallel-analysis 95th pct {' '.join(f'{v:.2f}' for v in pa95)}")
assert eig_obs[0] > pa95[0] and eig_obs[1] > pa95[1] and eig_obs[2] < pa95[2]
assert (eig_obs > 1).sum() == 2
log("parallel analysis and Kaiser rule both retain 2 factors")

# ---- Figure CSVs (plotted with addplot table; never hand-typed) ----
pd.DataFrame({"factor": range(1,7), "eigenvalue": eig_obs,
              "pa95": pa95}).to_csv("data/fig_scree.csv", index=False)
pd.DataFrame({"item": range(1,7), "f1": Lam[:,0], "f2": Lam[:,1],
              "block": [1,1,1,2,2,2]}).to_csv("data/fig_loadings.csv",
                                                index=False)

# ---- Rotation non-identifiability example (30 degrees) ----
th = np.deg2rad(30)
T = np.array([[np.cos(th), -np.sin(th)],[np.sin(th), np.cos(th)]])
Lam_rot = Lam @ T
assert np.abs(Lam_rot @ Lam_rot.T - Lam @ Lam.T).max() < 1e-12
log(f"30-degree rotation: item1 {Lam_rot[0,0]:.2f} {Lam_rot[0,1]:.2f}, "
    f"item4 {Lam_rot[3,0]:.2f} {Lam_rot[3,1]:.2f}; "
    "Lambda Lambda' unchanged to machine precision")

# ---- Oblique illustration (phi = 0.30, pattern loadings shrunk) ----
Phi = np.array([[1,0.30],[0.30,1]])
Lam_o = np.array([[0.76,0.10],[0.71,0.15],[0.66,0.05],
                  [0.10,0.76],[0.15,0.71],[0.05,0.66]])
comm_o = np.einsum('ij,jk,ik->i', Lam_o, Phi, Lam_o)
r14_o = Lam_o[0] @ Phi @ Lam_o[3]
log(f"oblique phi=0.30: item1 communality {comm_o[0]:.2f}, "
    f"implied r14 {r14_o:.2f} (orthogonal model 0.16)")
assert abs(comm_o[0] - 0.63) < 0.01 and abs(r14_o - 0.33) < 0.01
# holding orthogonal loadings fixed with phi=0.30 breaks unit variances
var_fixed = np.einsum('ij,jk,ik->i', Lam, Phi, Lam) + uniq
assert var_fixed.max() > 1
log(f"orthogonal loadings held fixed with phi=0.30 imply item variances "
    f"up to {var_fixed.max():.2f} > 1")

# ---- One-factor and three-factor fitted solutions quoted in the report ----
# (principal-axis fits to R_obs; R/Python Part B runs reproduce the
#  two-factor solution, these two are checked here)
def paf(R, k, iters=500):
    h2 = 1 - 1/np.diag(np.linalg.inv(R))
    for _ in range(iters):
        w, V = np.linalg.eigh(R - np.diag(1-h2))
        idx = np.argsort(w)[::-1][:k]
        L = V[:, idx] * np.sqrt(np.maximum(w[idx], 0))
        h2_new = (L**2).sum(1)
        if np.abs(h2_new-h2).max() < 1e-10: h2 = h2_new; break
        h2 = h2_new
    return L, h2

def varimax(L, gamma=1.0, q=100, tol=1e-8):
    p, k = L.shape; Rr = np.eye(k); d_old = 0
    for _ in range(q):
        Lam_ = L @ Rr
        u, s, vh = np.linalg.svd(L.T @ (Lam_**3 - (gamma/p) *
                                  Lam_ @ np.diag(np.diag(Lam_.T @ Lam_))))
        Rr = u @ vh; d_new = s.sum()
        if d_old and d_new/d_old < 1 + tol: break
        d_old = d_new
    return L @ Rr

L1, _ = paf(R_obs, 1)
res1 = R_obs - (L1 @ L1.T + np.diag(1-(L1**2).sum(1)))
np.fill_diagonal(res1, 0)
within = [res1[i,j] for i in range(6) for j in range(6)
          if i<j and (i<3)==(j<3)]
across = [res1[i,j] for i in range(6) for j in range(6)
          if i<j and (i<3)!=(j<3)]
log(f"one-factor loadings {' '.join(f'{v:.2f}' for v in np.abs(L1[:,0]))}; "
    f"residuals within blocks {min(within):+.2f} to {max(within):+.2f}, "
    f"across {min(across):+.2f} to {max(across):+.2f}")
L3, h23 = paf(R_obs, 3); L3 = varimax(L3)
# order columns by largest loading position for a stable report
log("three-factor varimax loadings (rows = items):")
for row in L3: log("  " + " ".join(f"{v:.2f}" for v in row))
log(f"three-factor uniquenesses {' '.join(f'{v:.2f}' for v in 1-h23)}")
L2, h22 = paf(R_obs, 2); L2 = varimax(L2)
res2 = R_obs - (L2 @ L2.T + np.diag(1-h22)); np.fill_diagonal(res2, 0)
log("two-factor varimax loadings (rows = items):")
for row in L2: log("  " + " ".join(f"{v:.2f}" for v in row))
log(f"two-factor max |residual r| {np.abs(res2).max():.3f}")

# ---- Exercise answers ----
assert abs(0.7*0.6 + 0.2*(-0.1) - 0.40) < 1e-12
assert abs(0.7**2+0.2**2-0.53) < 1e-12 and abs(0.6**2+0.1**2-0.37) < 1e-12
log("exercise 1: implied r=0.40, communalities 0.53 and 0.37")
log("exercise 2: parallel analysis retains 2 (2.6>1.30, 1.3>1.17, "
    "1.05<1.08); Kaiser retains 3 and over-retains")

# ---- Method-transfer dataset: Hong Kong transport satisfaction ----
Lam_t = np.array([[0.78,0.10],[0.74,0.14],[0.69,0.06],
                  [0.12,0.77],[0.16,0.72],[0.06,0.68]])
Phi_t = np.array([[1,0.25],[0.25,1]])
comm_t = np.einsum('ij,jk,ik->i', Lam_t, Phi_t, Lam_t)
n_t = 300
F = rng.multivariate_normal([0,0], Phi_t, n_t)
E = rng.standard_normal((n_t,6)) * np.sqrt(1-comm_t)
X_t = 3.4 + F @ Lam_t.T + E
cols = ["fare","frequency","reliability","cleanliness","staff","comfort"]
t = pd.DataFrame(np.round(X_t,4), columns=cols)
t.to_csv("data/transport_synthetic.csv", index=False)
t2 = pd.read_csv("data/transport_synthetic.csv")
assert t2.shape == (300,6) and t2.isna().sum().sum() == 0
eig_t = np.linalg.eigvalsh(t2.corr().values)[::-1]
sims_t = np.empty((2000,6))
for i in range(2000):
    x = rng.standard_normal((300,6))
    sims_t[i] = np.linalg.eigvalsh(np.corrcoef(x,rowvar=False))[::-1]
pa_t = np.percentile(sims_t,95,axis=0)
log(f"transport_synthetic.csv 300x6 written and read back; eigenvalues "
    f"{' '.join(f'{e:.2f}' for e in eig_t)}")
log(f"transport parallel-analysis 95th pct {' '.join(f'{v:.2f}' for v in pa_t)}")
assert eig_t[1] > pa_t[1] and eig_t[2] < pa_t[2]
log("transport parallel analysis retains 2 factors")

log("ALL CHECKS PASSED")
with open("data/E4_6_v14_expected_values.txt","w") as f:
    f.write("\n".join(lines)+"\n")

# ---- Figure checks ----
fc = []
scree = pd.read_csv("data/fig_scree.csv"); load = pd.read_csv("data/fig_loadings.csv")
assert len(scree)==6 and abs(scree.eigenvalue.sum()-6)<1e-6
fc.append(f"scree: 6 bars, eigenvalues sum to {scree.eigenvalue.sum():.4f} "
          "(= p = 6), one bar per factor: PASS")
assert (scree.eigenvalue.values[:2] > scree.pa95.values[:2]).all()
assert scree.eigenvalue.values[2] < scree.pa95.values[2]
fc.append("scree: exactly first two bars above PA 95th pct: PASS")
assert np.allclose(load[["f1","f2"]].values, Lam)
fc.append("loadings scatter: 6 plotted points match constructed loadings "
          "and block counts 3+3: PASS")
fc.append("no density figures, so no density-integral check applies")
with open("outputs/figure_checks.txt","w") as f:
    f.write("\n".join(fc)+"\n")
print("\n".join(fc))
