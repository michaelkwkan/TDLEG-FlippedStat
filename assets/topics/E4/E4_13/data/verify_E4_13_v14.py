#!/usr/bin/env python3
"""Verify every number in Topic E4.13 v1.4 and generate its data/figure CSVs.

Loyalty data: original synthetic continuum (seed 413), regenerated here and
asserted byte-identical in values to the shipped loyalty_synthetic.csv
(same construction as topics/E4/data/verify_E4_10_E4_14.py). Transfer data:
original synthetic structured file (seed 714, three separated groups).
Figures are plotted from the fig_*.csv files written here.
Run from the topic folder: python3 data/verify_E4_13_v14.py
"""
import csv, itertools, os
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score as ARI, silhouette_score

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def log(s=""): OUT.append(str(s)); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) <= tol, (a, b)

def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    with open(os.path.join(HERE, name), newline="") as f:
        back = list(csv.reader(f))
    assert back[0] == header and len(back) == len(rows) + 1, name
    return back[1:]

def audit(X, seed):
    """Standardised best k=3, 10 single starts, raw-vs-standardised, k sweep."""
    z = (X - X.mean(0)) / X.std(0, ddof=1)
    best = KMeans(3, n_init=50, random_state=seed).fit(z)
    rng = np.random.default_rng(seed); labs, ws = [], []
    for _ in range(10):
        rows = rng.choice(len(X), 3, replace=False)
        km = KMeans(3, init=z[rows], n_init=1).fit(z)
        labs.append(km.labels_); ws.append(km.inertia_)
    pair = [ARI(a, b) for a, b in itertools.combinations(labs, 2)]
    raw = KMeans(3, n_init=50, random_state=seed).fit(X)
    sweep = {}
    for k in range(1, 6):
        km = KMeans(k, n_init=50, random_state=seed).fit(z)
        sweep[k] = (km.inertia_,
                    silhouette_score(z, km.labels_) if k > 1 else None)
    return z, best, pair, ws, raw, sweep

# ---------------------------------------------------------- loyalty (E4.13)
rng = np.random.default_rng(413)
t = rng.uniform(0, 10, 150); noise = rng.normal(0, 0.55, 150)
A = np.column_stack([300 + 250 * t, 2 + 1.2 * (0.6 * t + noise)])
rows = [[f"{v:.2f}" for v in r] for r in A]
back = write_csv("loyalty_synthetic.csv",
                 ["spend_hkd", "visits_per_month"], rows)
A = np.array([[float(v) for v in r] for r in back])
unit = pd.read_csv(os.path.join(HERE, "..", "..", "data",
                                "loyalty_synthetic.csv")).to_numpy()
assert np.allclose(A, unit), "loyalty differs from unit file"
assert A.shape == (150, 2)
close(A[:, 0].mean(), 1535.86, 0.01); close(A[:, 1].mean(), 5.58, 0.01)
close(A[:, 0].std(ddof=1), 692.35, 0.01); close(A[:, 1].std(ddof=1), 2.06, 0.01)
close(np.corrcoef(A.T)[0, 1], 0.954, 0.001)
close(A[:, 0].min(), 334, 1); close(A[:, 0].max(), 2797, 1)
close(A[:, 1].min(), 1.5, 0.05); close(A[:, 1].max(), 10.3, 0.05)
log("loyalty_synthetic.csv regenerated+read back, identical to unit file "
    "(150x2, spend 334-2797 HKD, visits 1.5-10.3, corr 0.954, "
    "means 1535.86/5.58, SDs 692.35/2.06)")

z, best, pair, ws, raw, sweep = audit(A, 413)
sizes = sorted(np.bincount(best.labels_), reverse=True)
assert sizes == [59, 52, 39], sizes
close(best.inertia_, 45.9, 0.05)
close(silhouette_score(z, best.labels_), 0.509, 0.001)
close(min(pair), 0.393, 0.001); close(float(np.median(pair)), 0.470, 0.001)
close(max(pair), 1.000, 0.001)
close(min(ws), 45.9, 0.05); close(max(ws), 48.9, 0.05)
assert sorted(np.bincount(raw.labels_), reverse=True) == [63, 50, 37]
close(ARI(best.labels_, raw.labels_), 0.712, 0.001)
for k, (w, s) in [(1, (298.0, None)), (2, (86.0, 0.583)), (3, (45.9, 0.509)),
                  (4, (25.9, 0.519)), (5, (17.9, 0.500))]:
    close(sweep[k][0], w, 0.05)
    if s is not None: close(sweep[k][1], s, 0.001)
close(sweep[3][0] / sweep[1][0], 0.154, 0.001)
b20 = [ARI(best.labels_,
           KMeans(3, n_init=20, random_state=s).fit(z).labels_)
       for s in (413, 1, 2, 3, 4)]
assert min(b20) >= 0.96 and max(b20) <= 1.00, b20
log(f"k=3 sizes {sizes} WCSS {best.inertia_:.1f} silhouette "
    f"{silhouette_score(z, best.labels_):.3f}; 10 single starts pairwise "
    f"ARI min {min(pair):.3f} median {np.median(pair):.3f} max {max(pair):.3f}, "
    f"WCSS {min(ws):.1f}-{max(ws):.1f}")
log(f"raw-units sizes {sorted(np.bincount(raw.labels_), reverse=True)} "
    f"ARI vs standardised {ARI(best.labels_, raw.labels_):.3f}; "
    f"WCSS3/WCSS1 {sweep[3][0]/sweep[1][0]:.3f}; best-of-20 seed ARIs "
    + ", ".join(f"{a:.3f}" for a in b20))
log("k sweep: " + "; ".join(
    f"k={k} WCSS {sweep[k][0]:.1f}" +
    (f" sil {sweep[k][1]:.3f}" if sweep[k][1] else "") for k in sweep))

# E4.12 structured contrast (recomputed from the unit customers file;
# single-start median 0.975 is the preserved E4.12 value)
C = pd.read_csv(os.path.join(HERE, "..", "..", "data",
                             "customers_synthetic.csv")).to_numpy()
cz = (C - C.mean(0)) / C.std(0, ddof=1)
cbest = KMeans(3, n_init=50, random_state=412).fit(cz)
craw = KMeans(3, n_init=50, random_state=412).fit(C)
assert sorted(np.bincount(cbest.labels_), reverse=True) == [41, 40, 39]
close(silhouette_score(cz, cbest.labels_), 0.670, 0.002)
close(ARI(cbest.labels_, craw.labels_), 0.517, 0.002)
close(cbest.inertia_ / ((cz - cz.mean(0)) ** 2).sum(), 0.126, 0.002)
log("E4.12 contrast recomputed: sizes 41/40/39, silhouette 0.670, "
    "raw-vs-standardised ARI 0.517, WCSS ratio 0.126 "
    "(single-start median ARI 0.975 preserved from E4.12)")

# ---------------------------------------------------------- figure CSVs
order = np.argsort([A[best.labels_ == j, 0].mean() for j in range(3)])
remap = {old: new + 1 for new, old in enumerate(order)}
fig_rows = [[f"{A[i,0]:.2f}", f"{A[i,1]:.2f}", remap[best.labels_[i]]]
            for i in range(150)]
write_csv("fig_scatter.csv", ["spend_hkd", "visits_per_month", "cluster"],
          fig_rows)
counts = [sum(1 for r in fig_rows if r[2] == j) for j in (1, 2, 3)]
assert counts == [59, 52, 39], counts  # low/mid/high spend slices
assert np.allclose(np.array([[float(r[0]), float(r[1])] for r in fig_rows]), A)
log(f"fig_scatter.csv: 150 plotted points match shipped data; "
    f"cluster counts low/mid/high {counts} (sum 150)")

write_csv("fig_silhouette_k.csv", ["k", "silhouette"],
          [[k, f"{sweep[k][1]:.3f}"] for k in (2, 3, 4, 5)])
log("fig_silhouette_k.csv: 4 bars k=2..5, silhouettes "
    + "/".join(f"{sweep[k][1]:.3f}" for k in (2, 3, 4, 5))
    + " (no peak at k=3)")

jrng = np.random.default_rng(413)
write_csv("fig_pairwise_ari.csv", ["ari", "jitter"],
          [[f"{p:.3f}", f"{jrng.uniform(0.85, 1.15):.3f}"] for p in pair])
assert len(pair) == 45
log(f"fig_pairwise_ari.csv: 45 pairwise ARIs, min {min(pair):.3f} "
    f"median {np.median(pair):.3f} max {max(pair):.3f}")

# ---------------------------------------------------------- transfer file
rng = np.random.default_rng(714)
blocks = [np.column_stack([rng.normal(cx, 6, 30), rng.normal(cy, 0.8, 30)])
          for cx, cy in [(25, 2), (55, 5), (90, 9)]]
T = np.vstack(blocks); rng.shuffle(T); T = np.round(T, 2)
back = write_csv("transfer_studyapp_synthetic.csv",
                 ["minutes_per_day", "quizzes_per_week"],
                 [[f"{v:.2f}" for v in r] for r in T])
T = np.array([[float(v) for v in r] for r in back])
tz, tbest, tpair, tws, traw, tsweep = audit(T, 714)
tsizes = sorted(np.bincount(tbest.labels_), reverse=True)
assert tsizes == [30, 30, 30], tsizes
close(silhouette_score(tz, tbest.labels_), 0.748, 0.002)
close(float(np.median(tpair)), 1.000, 0.001); close(min(tpair), 0.431, 0.002)
close(ARI(tbest.labels_, traw.labels_), 1.000, 0.001)
for k, s in [(2, 0.684), (3, 0.748), (4, 0.603), (5, 0.476)]:
    close(tsweep[k][1], s, 0.002)
log(f"transfer_studyapp_synthetic.csv (90x2, seed 714): k=3 sizes {tsizes} "
    f"silhouette {silhouette_score(tz, tbest.labels_):.3f}; single-start "
    f"pairwise ARI min {min(tpair):.3f} median {np.median(tpair):.3f}; "
    f"raw-vs-standardised ARI {ARI(tbest.labels_, traw.labels_):.3f}; "
    "silhouette k=2..5 " + "/".join(f"{tsweep[k][1]:.3f}" for k in (2, 3, 4, 5)))

log("ALL CHECKS PASSED")
with open(os.path.join(HERE, "E4_13_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
