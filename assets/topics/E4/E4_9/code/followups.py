# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scikit-learn 1.5.2
# Follow-up 1: halved noise. Follow-up 2: standardised
# silhouette. Follow-up 3: individual silhouette widths.
import itertools, random
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples, silhouette_score
from sklearn.preprocessing import StandardScaler

d = pd.read_csv("data/students_synthetic.csv")
x = d[["study_h", "sleep_h"]].to_numpy(float)
km = KMeans(n_clusters=3, n_init=50,
            random_state=20261210).fit(x)
order = np.argsort(km.cluster_centers_[:, 0])
lab = np.empty(12, int)
for new, old in enumerate(order):
    lab[km.labels_ == old] = new

def lloyd(P, starts):
    cen = P[list(starts)].copy()
    for _ in range(100):
        dist = ((P[:, None, :] - cen[None]) ** 2).sum(2)
        new_lab = dist.argmin(1)
        new_cen = np.array([P[new_lab == c].mean(0)
                            if (new_lab == c).any() else cen[c]
                            for c in range(3)])
        if np.allclose(new_cen, cen):
            cen = new_cen; break
        cen = new_cen
    return new_lab, ((P - cen[new_lab]) ** 2).sum()

rng = random.Random(7)
pairs = list(itertools.combinations(range(12), 2))
agree = []
for _ in range(200):
    P = np.array([(u + rng.gauss(0, 0.75),
                   v + rng.gauss(0, 0.2)) for u, v in x])
    cands = [lloyd(P, st) for st in
             [(0, 4, 8), (1, 5, 9), (2, 6, 10), (3, 7, 11)]]
    refit = min(cands, key=lambda t: t[1])[0]
    agree.append(np.mean([(lab[p] == lab[q]) ==
                          (refit[p] == refit[q])
                          for p, q in pairs]))
agree = np.array(agree)
print("halved noise stability (mean, 20th smallest,",
      "exact rate):", round(agree.mean(), 3),
      round(np.sort(agree)[19], 3),
      round((agree == 1).mean(), 3))
z = StandardScaler().fit_transform(x)  # population sd
print("standardised mean silhouette (population sd):",
      round(silhouette_score(z, lab), 3))
s = silhouette_samples(x, lab)
print("individual s by student_id:",
      [round(v, 3) for v in s])
print("smallest s: student", int(s.argmin()) + 1,
      "cluster", int(lab[s.argmin()]) + 1,
      "s =", round(s.min(), 3))
