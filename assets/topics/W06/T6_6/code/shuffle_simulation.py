import csv, math, platform
import numpy as np

path = "data/T6_6_hk_shuffle_synthetic.csv"
rows = list(csv.DictReader(open(path)))
y = np.array([int(r["shortlisted"]) for r in rows])
missing = sum(v == "" for r in rows for v in r.values())
print(f"Python {platform.python_version()} numpy {np.__version__}")
print(f"rows={len(rows)} cols={len(rows[0])} missing={missing} "
      f"shortlisted={y.sum()}")
rng = np.random.default_rng(6606)   # seed fixed in advance
B = 10000                           # replications, fixed in advance
x = np.array([rng.permutation(y)[:24].sum() for _ in range(B)])
hits = int((x >= 21).sum())         # estimator: proportion of hits
phat = hits / B
se = math.sqrt(phat * (1 - phat) / B)   # Monte Carlo SE
print(f"seed=6606 B={B} hits={hits}")
print(f"phat={phat:.4f} SE={se:.5f} "
      f"95% interval=({phat - 1.96 * se:.4f}, {phat + 1.96 * se:.4f})")
counts = np.bincount(x, minlength=25)
np.savetxt("data/fig_shuffle_x_counts.csv",
           np.column_stack([np.arange(25), counts]),
           delimiter=",", header="x,count", comments="", fmt="%d")
