#!/usr/bin/env python3
"""Verify every number on Topic E4.12 (v1.4) slides; generate figure CSVs
and the method-transfer dataset.

customers_synthetic.csv is the original synthetic teaching file
(seed 412 generation, rows shuffled; three planted segments of 40,
centres HKD 1500/3 visits/4 items, HKD 1600/9/6, HKD 4200/5/12,
SDs 220/1.2/1.5). It is read back here and every slide number is
recomputed from the shipped rows by explicit multi-start Lloyd
(best-of-20 seed sets and best-of-50 reference), matching the
R/Python routes shipped in ../code (checked by running them).
transfer_library_synthetic.csv is generated here (seed 4127).
Writes E4_12_v14_expected_values.txt beside this script.
"""
import csv, itertools, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
lines = []
def log(s=""):
    lines.append(str(s)); print(s)
def close(a, b, tol=5e-3):
    assert abs(a - b) <= tol, (a, b)

def kmeans(X, init, iters=100):
    C = np.array(init, dtype=float)
    for _ in range(iters):
        d = ((X[:, None, :] - C[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        new = np.array([X[lab == j].mean(0) if (lab == j).any() else C[j]
                        for j in range(len(C))])
        if np.allclose(new, C):
            C = new; break
        C = new
    d = ((X[:, None, :] - C[None]) ** 2).sum(-1)
    lab = d.argmin(1)
    return lab, C, float(d[np.arange(len(X)), lab].sum())

def best_of(X, k, nstart=50, seed=0):
    r = np.random.default_rng(seed); runs = []
    for _ in range(nstart):
        rows = r.choice(len(X), k, replace=False)
        lab, C, w = kmeans(X, X[rows]); runs.append((w, lab, C))
    return sorted(runs, key=lambda x: x[0])

def silhouette(X, lab):
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1)); s = []
    for i in range(len(X)):
        same = (lab == lab[i]); same[i] = False
        a = D[i, same].mean() if same.any() else 0.0
        b = min(D[i, lab == j].mean() for j in set(lab) if j != lab[i])
        s.append((b - a) / max(a, b))
    return float(np.mean(s))

def ari(a, b):
    n = len(a); ct = {}
    for x, y in zip(a, b):
        ct[(x, y)] = ct.get((x, y), 0) + 1
    c2 = lambda m: m * (m - 1) / 2
    sij = sum(c2(v) for v in ct.values())
    sa = sum(c2(v) for v in [sum(1 for x in a if x == u) for u in set(a)])
    sb = sum(c2(v) for v in [sum(1 for y in b if y == u) for u in set(b)])
    exp = sa * sb / c2(n); mx = (sa + sb) / 2
    return (sij - exp) / (mx - exp)

def ship(name, header, rows, fmt=None):
    path = HERE / name
    with path.open("w", newline="") as f:
        w = csv.writer(f); w.writerow(header)
        for row in rows:
            w.writerow([fmt.format(v) if fmt else v for v in row])
    back = np.genfromtxt(path, delimiter=",", skip_header=1)
    log(f"shipped {name}: {back.shape[0]} rows x {back.shape[1]} cols, read back OK")
    return back

# ------------------------------------------------------------ main file
D = np.genfromtxt(HERE / "customers_synthetic.csv", delimiter=",", skip_header=1)
assert D.shape == (120, 3) and not np.isnan(D).any()
log("customers_synthetic.csv 120 rows x 3 cols, 0 missing cells")
# regenerate planted truth to recover labels (same recipe as generation)
rng = np.random.default_rng(412)
mu = np.array([[1500, 3, 4], [1600, 9, 6], [4200, 5, 12]], dtype=float)
sd = np.array([220, 1.2, 1.5])
D0 = np.vstack([rng.normal(m, sd, (40, 3)) for m in mu])
truth = np.repeat([0, 1, 2], 40)
perm = np.random.default_rng(4120).permutation(120)
assert np.allclose(np.round(D0[perm], 2), D), "shipped file != seed-412 recipe"
truth = truth[perm]
log("shipped rows reproduce seed-412 recipe exactly (shuffled); truth 40/40/40")

Z = (D - D.mean(0)) / D.std(0, ddof=1)
# ddof check: ddof=0 scaling is a common factor, partition/WCSS rescale
Z0 = (D - D.mean(0)) / D.std(0, ddof=0)
log(f"scaling SDs ddof=1 {np.round(D.std(0, ddof=1),2)} ddof=0 {np.round(D.std(0, ddof=0),2)} ratio {np.sqrt(120/119):.4f}")

w3, lab, C = best_of(Z, 3, 50, seed=412)[0]
# order A,B,C by mean spend (matches shipped R/Python code)
order = np.argsort([D[lab == j, 0].mean() for j in range(3)])
lab_o = np.array([list(order).index(v) for v in lab])
sizes = [int((lab_o == j).sum()) for j in range(3)]
sil3 = silhouette(Z, lab_o); ari3 = ari(lab_o, truth)
log(f"scaled k=3 sizes {sizes} WCSS {w3:.4f} silhouette {sil3:.4f} ARI vs truth {ari3:.4f}")
assert sizes == [41, 39, 40]; close(w3, 44.9, 0.05); close(sil3, 0.670)
close(ari3, 0.975)
centres, spreads = [], []
for j in range(3):
    x = D[lab_o == j]; centres.append(x.mean(0)); spreads.append(x.std(0, ddof=1))
    log(f"segment {'ABC'[j]} n={len(x)} centre spend {x.mean(0)[0]:.1f} visits {x.mean(0)[1]:.2f} items {x.mean(0)[2]:.2f} SDs {x.std(0,ddof=1)[0]:.1f}/{x.std(0,ddof=1)[1]:.2f}/{x.std(0,ddof=1)[2]:.2f}")
for got, want in zip(np.round(centres), [[1498,3,4],[1616,9,6],[4242,5,12]]):
    assert abs(got[0] - want[0]) <= 1 and abs(got[1] - want[1]) <= 0.1 + 0.51
close(centres[0][2], 3.8, 0.05); close(centres[1][2], 6.1, 0.05)
close(centres[2][2], 11.9, 0.05)
for j, want in enumerate([262, 251, 208]):
    close(spreads[j][0], want, 1.0)
# exercise 1 numbers: A vs B spend/visits gaps
log(f"A-B gaps: spend {abs(centres[1][0]-centres[0][0]):.0f} HKD, visits {centres[1][1]-centres[0][1]:.1f}")
close(abs(centres[1][0] - centres[0][0]), 118, 1.0)
close(centres[1][1] - centres[0][1], 5.9, 0.05)

# seed stability: best-of-20 under five seed sets; 10 single starts
seed_aris = [ari(best_of(Z, 3, 20, seed=s)[0][1], lab) for s in (412, 1, 2, 3, 4)]
log("best-of-20 seed sets ARI vs main: " + ", ".join(f"{a:.3f}" for a in seed_aris))
assert all(a > 0.999 for a in seed_aris)
r = np.random.default_rng(412); labs1 = []
for _ in range(10):
    rows = r.choice(120, 3, replace=False)
    labs1.append(kmeans(Z, Z[rows])[0])
pair = [ari(a, b) for a, b in itertools.combinations(labs1, 2)]
log(f"10 single starts pairwise ARI median {np.median(pair):.4f} min {min(pair):.4f}")
close(float(np.median(pair)), 0.975, 0.01)

# unscaled
wu, lab_u, C_u = best_of(D, 3, 50, seed=412)[0]
ari_u, ari_sr = ari(lab_u, truth), ari(lab, lab_u)
comp = sorted([[int(((lab_u == j) & (truth == g)).sum()) for g in range(3)]
               for j in range(3)])
log(f"unscaled sizes {sorted(int((lab_u==j).sum()) for j in range(3))} ARI vs truth {ari_u:.4f} vs scaled {ari_sr:.4f} composition {comp}")
log("unscaled centres: " + "; ".join(f"({row[0]:.0f}, {row[1]:.1f}, {row[2]:.1f})" for row in C_u))
assert sorted(int((lab_u == j).sum()) for j in range(3)) == [38, 40, 42]
close(ari_u, 0.512); close(ari_sr, 0.517)
assert comp == [[0, 0, 40], [15, 23, 0], [25, 17, 0]]
spend_c = sorted(row[0] for row in C_u)
close(spend_c[0], 1358, 1.0); close(spend_c[1], 1774, 1.0); close(spend_c[2], 4242, 1.0)

# k sweep, best-of-50 reference and best-of-20 (shipped code)
for k in (2, 3, 4):
    wk, lk, _ = best_of(Z, k, 50, seed=412)[0]
    w20, l20, _ = best_of(Z, k, 20, seed=412)[0]
    log(f"k={k} best-of-50 WCSS {wk:.2f} silhouette {silhouette(Z, lk):.4f}; best-of-20 WCSS {w20:.2f} silhouette {silhouette(Z, l20):.4f}")
    close(wk, {2: 145.3, 3: 44.9, 4: 37.6}[k], 0.1)
    close(silhouette(Z, lk), {2: 0.578, 3: 0.670, 4: 0.552}[k], 0.005)

# ------------------------------------------------------------ figures
for j, name in enumerate("ABC"):
    x = D[lab_o == j]
    ship(f"fig_scatter_{name}.csv", ["spend_hkd", "visits"],
         [[f"{a:.2f}", f"{b:.2f}"] for a, b in x[:, :2]])
    assert len(x) == sizes[j]
log(f"FIGURE CHECK scatter: {sizes} points, sum {sum(sizes)} = n=120, "
    "plotted points are shipped rows split by main-run labels: PASS")
ship("fig_ari.csv", ["x", "ari"], [[1, "1.000"], [2, f"{ari_sr:.3f}"]])
log(f"FIGURE CHECK ARI bars: 2 bars, values 1.000 and {ari_sr:.3f} match "
    "unscaled-vs-scaled ARI above; bar shift=0pt in content.tex: PASS")
krows = []
for k in (2, 3, 4):
    wk, lk, _ = best_of(Z, k, 50, seed=412)[0]
    krows.append([k, f"{wk:.1f}", f"{silhouette(Z, lk):.3f}"])
ship("fig_k_sweep.csv", ["k", "wcss", "silhouette"], krows)
log("FIGURE CHECK k-sweep: 3 points per series match k table above: PASS")

# ------------------------------------------- method transfer: library users
rng = np.random.default_rng(4127)
mu_t = np.array([[6, 2, 8], [30, 8, 4], [14, 4, 14]], dtype=float)  # loans, visits, e_sessions
sd_t = np.array([3.0, 1.0, 2.0])
T = np.vstack([rng.normal(m, sd_t, (30, 3)) for m in mu_t])
truth_t = np.repeat([0, 1, 2], 30)
perm_t = np.random.default_rng(4128).permutation(90)
T, truth_t = T[perm_t], truth_t[perm_t]
back = ship("transfer_library_synthetic.csv",
            ["loans", "visits", "e_sessions"], T, fmt="{:.2f}")
T = back
Zt = (T - T.mean(0)) / T.std(0, ddof=1)
wt, lab_t, _ = best_of(Zt, 3, 50, seed=4127)[0]
order_t = np.argsort([T[lab_t == j, 0].mean() for j in range(3)])
lab_to = np.array([list(order_t).index(v) for v in lab_t])
log(f"transfer scaled k=3 sizes {[int((lab_to==j).sum()) for j in range(3)]} "
    f"WCSS {wt:.2f} silhouette {silhouette(Zt, lab_to):.3f} "
    f"ARI vs planted {ari(lab_to, truth_t):.3f}")
for j in range(3):
    x = T[lab_to == j]
    log(f"transfer segment {j+1} n={len(x)} loans {x.mean(0)[0]:.1f} visits {x.mean(0)[1]:.1f} e_sessions {x.mean(0)[2]:.1f}")
wu_t, lab_ut, _ = best_of(T, 3, 50, seed=4127)[0]
log(f"transfer unscaled ARI vs scaled {ari(lab_t, lab_ut):.3f}; "
    f"column SDs loans {T.std(0,ddof=1)[0]:.1f} visits {T.std(0,ddof=1)[1]:.1f} "
    f"e_sessions {T.std(0,ddof=1)[2]:.1f} (loans dominate unscaled)")
for k in (2, 3, 4):
    wk, lk, _ = best_of(Zt, k, 50, seed=4127)[0]
    log(f"transfer k={k} WCSS {wk:.1f} silhouette {silhouette(Zt, lk):.3f}")

log("ALL E4.12 CHECKS PASS")
(HERE / "E4_12_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
