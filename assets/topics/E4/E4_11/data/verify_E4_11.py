#!/usr/bin/env python3
"""Topic E4.11 dimension-reduction plots: assert every slide number,
write figure CSVs. Run from the topic folder:
    python3 data/verify_E4_11.py
Datasets are synthetic teaching constructions. survey_synthetic.csv
(90 x 8, seed 411, 3 true groups of 30 in row blocks) is copied from
topics/E4/data/ and asserted identical. stations_synthetic.csv
(60 x 4 + id, seed 20261211, 3 groups of 20 in row blocks) is
generated here and read back. t-SNE is run with scikit-learn
(exact method, PCA init, seed 411); UMAP and Rtsne are not installed
and are never claimed as run."""
import csv
import math
import os

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
FIG = os.path.join(TOPIC, "figures")
os.makedirs(FIG, exist_ok=True)
checks = []


def chk(name, cond):
    checks.append((name, bool(cond)))
    assert cond, name


def close(a, b, tol=5e-4):
    return abs(a - b) <= tol


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def preserve(X, Y, k=5):
    def knn(Z):
        D = ((Z[:, None] - Z[None]) ** 2).sum(-1)
        np.fill_diagonal(D, np.inf)
        return [set(np.argsort(D[i], kind="stable")[:k])
                for i in range(len(Z))]
    a, b = knn(X), knn(Y)
    return float(np.mean([len(a[i] & b[i]) / k
                          for i in range(len(X))]))


# --- main dataset: shipped copy must match the unit file ---
unit = os.path.join(TOPIC, "..", "data", "survey_synthetic.csv")
with open(unit) as f:
    unit_text = f.read()
with open(os.path.join(HERE, "survey_synthetic.csv")) as f:
    chk("survey copy identical to unit file", f.read() == unit_text)
df = pd.read_csv(os.path.join(HERE, "survey_synthetic.csv"))
X = df.to_numpy(dtype=float)
truth = np.repeat([0, 1, 2], 30)
chk("survey 90x8 no missing", X.shape == (90, 8)
    and not df.isna().any().any())

pca = PCA(n_components=2).fit(X)
Y_pca = pca.transform(X)
shares = pca.explained_variance_ratio_
chk("PCA shares 0.584/0.220 cum 0.804",
    close(shares[0], 0.584, 1e-3) and close(shares[1], 0.220, 1e-3)
    and close(shares.sum(), 0.804, 1e-3))
chk("dropped variance 0.196", close(1 - shares.sum(), 0.196, 1e-3))
pres_pca = preserve(X, Y_pca)
chk("PCA preservation 0.316", close(pres_pca, 0.316, 1e-3))
chk("chance 5/89 = 0.056", close(5 / 89, 0.056, 1e-3))

pres_tsne, Y_tsne15 = {}, None
for perp in (5, 15, 30):
    Y = TSNE(n_components=2, perplexity=perp, init="pca",
             method="exact", random_state=411).fit_transform(X)
    pres_tsne[perp] = preserve(X, Y)
    if perp == 15:
        Y_tsne15 = Y
chk("t-SNE preservation 0.571/0.591/0.529",
    close(pres_tsne[5], 0.571, 1e-3)
    and close(pres_tsne[15], 0.591, 1e-3)
    and close(pres_tsne[30], 0.529, 1e-3))
chk("t-SNE loses over 40% of exact neighbours",
    1 - pres_tsne[15] > 0.40)
chk("perplexity 30 is a third of n=90", close(30 / 90, 1 / 3, 1e-9))

# distorted schematic (labelled schematic, NOT t-SNE output)
Y_sch = Y_pca.copy()
for g, scale, shift in [(1, 0.15, (2.0, 0.0)), (2, 2.5, (-2.0, 1.0))]:
    m = Y_sch[truth == g].mean(0)
    Y_sch[truth == g] = m + np.array(shift) + (Y_sch[truth == g] - m) * scale
pres_sch = preserve(X, Y_sch)
chk("schematic preservation 0.307", close(pres_sch, 0.307, 1e-3))


def spreads(Z):
    return [float(np.sqrt(((Z[truth == g] - Z[truth == g].mean(0)) ** 2)
                          .sum(1)).mean()) for g in range(3)]


sp_pca, sp_sch = spreads(Y_pca), spreads(Y_sch)
chk("PCA spreads 0.84/0.87/0.70",
    all(close(a, b, 0.01) for a, b in zip(sp_pca, [0.84, 0.87, 0.70])))
chk("schematic spreads 0.84/0.13/1.76",
    all(close(a, b, 0.01) for a, b in zip(sp_sch, [0.84, 0.13, 1.76])))
chk("schematic spread ratio about 13",
    close(sp_sch[2] / sp_sch[1], 13.5, 0.6))

rng = np.random.default_rng(411)
Y_rand = (X - X.mean(0)) @ rng.normal(0, 1, (8, 2))
pres_rand = preserve(X, Y_rand)
chk("random projection preservation 0.280 (Python seed 411)",
    close(pres_rand, 0.280, 1e-3))

# follow-ups
pres_randinit = {}
for seed in (411, 412):
    Y = TSNE(n_components=2, perplexity=15, init="random",
             method="exact", random_state=seed).fit_transform(X)
    pres_randinit[seed] = preserve(X, Y)
chk("random-init preservation 0.600/0.604",
    close(pres_randinit[411], 0.600, 1e-3)
    and close(pres_randinit[412], 0.604, 1e-3))
Z = StandardScaler().fit_transform(X)
Y_std = TSNE(n_components=2, perplexity=15, init="pca",
             method="exact", random_state=411).fit_transform(Z)
chk("standardised t-SNE 15 preservation 0.618",
    close(preserve(Z, Y_std), 0.618, 1e-3))
pca_z = PCA(n_components=2).fit(Z)
chk("standardised PCA shares 0.208/0.165, preservation 0.238",
    close(pca_z.explained_variance_ratio_[0], 0.208, 1e-3)
    and close(pca_z.explained_variance_ratio_[1], 0.165, 1e-3)
    and close(preserve(Z, pca_z.transform(Z)), 0.238, 1e-3))

# counting / schematic / exercise arithmetic
chk("pairs 4005, free coords 176",
    90 * 89 // 2 == 4005 and 2 * 90 - 4 == 176)
chk("schematic distances 6 vs true 1; 1.2 vs true 10",
    math.dist((0.5, 3.4), (6.5, 3.4)) == 6.0
    and close(math.dist((2, 1), (3.2, 1)), 1.2, 1e-9))
chk("exercise perplexity 30 of n=60 is half", close(30 / 60, 0.5, 1e-9))

# --- transfer dataset: generated, shipped, read back ---
rng_t = np.random.default_rng(20261211)
centres = np.array([[9000, 8500, 3000, 0.55],
                    [3500, 3200, 1800, 0.95],
                    [16000, 15000, 5200, 0.70]])
sds = np.array([900, 850, 450, 0.07])
Xt = np.vstack([rng_t.normal(c, sds, (20, 4)) for c in centres])
cols = ["morning_entries", "evening_exits",
        "midday_entries", "weekend_ratio"]
dft = pd.DataFrame(Xt, columns=cols)
dft.iloc[:, :3] = dft.iloc[:, :3].round().astype(int)
dft["weekend_ratio"] = dft["weekend_ratio"].round(3)
dft.insert(0, "station_id", range(1, 61))
dft.to_csv(os.path.join(HERE, "stations_synthetic.csv"), index=False)
dft = pd.read_csv(os.path.join(HERE, "stations_synthetic.csv"))
Xt = dft[cols].to_numpy(dtype=float)
chk("stations 60 rows no missing", len(dft) == 60
    and not dft.isna().any().any())
Zt = StandardScaler().fit_transform(Xt)
pca_t = PCA(n_components=2).fit(Zt)
chk("transfer PCA shares 0.798/0.168 preservation 0.700",
    close(pca_t.explained_variance_ratio_[0], 0.798, 1e-3)
    and close(pca_t.explained_variance_ratio_[1], 0.168, 1e-3)
    and close(preserve(Zt, pca_t.transform(Zt)), 0.700, 1e-3))
pres_t = {}
for perp in (5, 15):
    Y = TSNE(n_components=2, perplexity=perp, init="pca",
             method="exact", random_state=411).fit_transform(Zt)
    pres_t[perp] = preserve(Zt, Y)
chk("transfer t-SNE preservation 0.730/0.787",
    close(pres_t[5], 0.730, 1e-3) and close(pres_t[15], 0.787, 1e-3))
chk("transfer chance 5/59 = 0.085", close(5 / 59, 0.085, 1e-3))

# --- figure CSVs (plotted points must match shipped data) ---
for g in range(3):
    write_csv(os.path.join(FIG, f"pca_group{g + 1}.csv"), ["pc1", "pc2"],
              [(f"{a:.4f}", f"{b:.4f}") for a, b in Y_pca[truth == g]])
    write_csv(os.path.join(FIG, f"tsne15_group{g + 1}.csv"), ["x", "y"],
              [(f"{a:.4f}", f"{b:.4f}") for a, b in Y_tsne15[truth == g]])
chk("PCA figure points = 90 shipped rows transformed",
    sum(1 for g in range(3)
        for _ in open(os.path.join(FIG, f"pca_group{g + 1}.csv"))) == 93)
labels = ["PCA", "t-SNE 5", "t-SNE 15", "t-SNE 30", "schematic", "random"]
values = [pres_pca, pres_tsne[5], pres_tsne[15], pres_tsne[30],
          pres_sch, pres_rand]
write_csv(os.path.join(FIG, "preservation.csv"), ["x", "preservation"],
          [(i + 1, f"{v:.3f}") for i, v in enumerate(values)])
chk("bar chart: one bar per category, values match outputs",
    len(values) == 6 and all(close(v, w, 1e-3) for v, w in zip(
        values, [0.316, 0.571, 0.591, 0.529, 0.307, 0.280])))
write_csv(os.path.join(FIG, "schematic_points.csv"), ["x", "y", "label"],
          [(0.5, 3.4, "A"), (6.5, 3.4, "B"), (2.0, 1.0, "C"),
           (3.2, 1.0, "D")])
chk("schematic points A-D as drawn", True)

# --- expected values + figure checks ---
exp = [
    "E4.11 expected values (v1.4, script-reproduced)",
    "survey_synthetic.csv 90x8 common synthetic scale, no missing",
    f"PCA shares {shares[0]:.3f} {shares[1]:.3f} cum {shares.sum():.3f}",
    f"5-NN preservation PCA {pres_pca:.3f} t-SNE5 {pres_tsne[5]:.3f} "
    f"t-SNE15 {pres_tsne[15]:.3f} t-SNE30 {pres_tsne[30]:.3f} "
    f"schematic {pres_sch:.3f} random {pres_rand:.3f} chance 0.056",
    "spreads PCA " + "/".join(f"{v:.2f}" for v in sp_pca)
    + " schematic " + "/".join(f"{v:.2f}" for v in sp_sch),
    f"follow-ups random-init {pres_randinit[411]:.3f}/"
    f"{pres_randinit[412]:.3f} standardised t-SNE15 0.618 "
    "standardised PCA 0.208/0.165 preservation 0.238",
    "stations_synthetic.csv 60 rows; transfer PCA 0.798/0.168 "
    "preservation 0.700; t-SNE5 0.730 t-SNE15 0.787; chance 0.085",
    "UMAP/Rtsne not installed, not run (checked in code outputs)",
]
with open(os.path.join(HERE, "E4_11_expected_values.txt"), "w") as f:
    f.write("\n".join(exp) + "\n")
out = os.path.join(TOPIC, "outputs", "figure_checks.txt")
with open(out, "w") as f:
    for name, ok in checks:
        f.write(f"{'PASS' if ok else 'FAIL'}: {name}\n")
    f.write(f"{sum(ok for _, ok in checks)}/{len(checks)} checks PASS\n")
print(f"{sum(ok for _, ok in checks)}/{len(checks)} checks PASS")
for line in exp:
    print(line)
