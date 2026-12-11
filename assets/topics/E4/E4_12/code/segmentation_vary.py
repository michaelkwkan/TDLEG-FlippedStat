import pandas as pd, numpy as np, sklearn, sys
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
d = pd.read_csv("data/customers_synthetic.csv")
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}")
z = (d - d.mean()) / d.std(ddof=1)
def run(x, k, seed):
    return KMeans(n_clusters=k, n_init=20, algorithm="lloyd", init="random",
                  random_state=seed).fit(x)
main = run(z, 3, 412).labels_
for s in (412, 1, 2, 3, 4):
    lab = run(z, 3, s).labels_
    print(f"seed {s} best-of-20 ARI vs main "
          f"{adjusted_rand_score(main, lab):.3f}")
raw = run(d, 3, 412)
print("raw-units sizes:", sorted(np.bincount(raw.labels_)),
      f"ARI vs standardised {adjusted_rand_score(main, raw.labels_):.3f}")
for k in (2, 3, 4):
    f = run(z, k, 412)
    print(f"k={k} WCSS {f.inertia_:.1f} mean silhouette "
          f"{silhouette_score(z, f.labels_):.3f}")
print("Python", sys.version.split()[0], "pandas", pd.__version__,
      "scikit-learn", sklearn.__version__)
