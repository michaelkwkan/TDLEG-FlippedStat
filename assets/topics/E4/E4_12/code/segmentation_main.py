import pandas as pd, numpy as np, sklearn
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
d = pd.read_csv("data/customers_synthetic.csv")
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}")
z = (d - d.mean()) / d.std(ddof=1)  # match R scale()
fit = KMeans(n_clusters=3, n_init=20, algorithm="lloyd", init="random",
             random_state=412).fit(z)
order = d.groupby(fit.labels_).spend_hkd.mean().sort_values().index
lab = np.array([list(order).index(v) for v in fit.labels_])
for j in range(3):
    x = d[lab == j]
    print(f"segment {'ABC'[j]} n={len(x)} spend {x.spend_hkd.mean():.0f} "
          f"(SD {x.spend_hkd.std(ddof=1):.0f}) visits {x.visits.mean():.1f} "
          f"(SD {x.visits.std(ddof=1):.1f}) items {x['items'].mean():.1f} "
          f"(SD {x['items'].std(ddof=1):.1f})")
print(f"WCSS {fit.inertia_:.1f} mean silhouette "
      f"{silhouette_score(z, lab):.3f}")
import sys; print("Python", sys.version.split()[0],
                  "pandas", pd.__version__, "scikit-learn", sklearn.__version__)
