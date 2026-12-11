# Loyalty audit: stability of a k = 3 partition (Python)
import itertools, platform
import numpy as np, pandas as pd, sklearn
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score as ARI
from sklearn.metrics import silhouette_score
d = pd.read_csv("data/loyalty_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print("means %.2f %.2f  SDs (ddof=1) %.2f %.2f  corr %.3f" % (
    d.spend_hkd.mean(), d.visits_per_month.mean(),
    d.spend_hkd.std(ddof=1), d.visits_per_month.std(ddof=1),
    d.spend_hkd.corr(d.visits_per_month)))
z = ((d - d.mean()) / d.std(ddof=1)).to_numpy()  # standardise
best = KMeans(3, n_init=50, random_state=413).fit(z)
print("k=3 sizes", sorted(np.bincount(best.labels_), reverse=True),
      "WCSS %.1f silhouette %.3f"
      % (best.inertia_, silhouette_score(z, best.labels_)))
rng = np.random.default_rng(413); labs, ws = [], []
for s in range(10):  # single starts from random initial rows
    rows = rng.choice(150, 3, replace=False)
    km = KMeans(3, init=z[rows], n_init=1).fit(z)
    labs.append(km.labels_); ws.append(km.inertia_)
pair = [ARI(a, b) for a, b in itertools.combinations(labs, 2)]
print("10 single starts: ARI min %.3f median %.3f max %.3f"
      % (min(pair), np.median(pair), max(pair)))
print("single-start WCSS %.1f to %.1f" % (min(ws), max(ws)))
raw = KMeans(3, n_init=50, random_state=413).fit(d.to_numpy())
print("ARI raw vs standardised %.3f" % ARI(best.labels_, raw.labels_))
sweep = [KMeans(k, n_init=50, random_state=413).fit(z)
         for k in range(1, 6)]
print("WCSS k=1..5:", " ".join("%.1f" % m.inertia_ for m in sweep))
print("silhouette k=2..5:", " ".join(
    "%.3f" % silhouette_score(z, m.labels_) for m in sweep[1:]))
print("Python", platform.python_version(), "pandas", pd.__version__,
      "numpy", np.__version__, "scikit-learn", sklearn.__version__)
