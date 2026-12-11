# AI-generated code, checked by running (Python 3.12.3).
# Method transfer: new file, new event probability, new seeds.
# Run from the topic folder: python3 code/transfer_check.py
import hashlib, platform
import numpy as np, pandas as pd
from scipy import stats
path = "data/transfer_club_synthetic.csv"
d = pd.read_csv(path)
print("file:", path, "rows:", len(d),
      "missing outcome:", int(d.outcome_score.isna().sum()),
      "analysed:", int(d.outcome_score.notna().sum()))
digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
print("sha256 first 16:", digest[:16],
      "Python", platform.python_version(), "numpy", np.__version__)
club = d.loc[d.group == "club", "outcome_score"].dropna()
no = d.loc[d.group == "no_club", "outcome_score"].dropna()
w = stats.ttest_ind(club, no, equal_var=False)  # Welch, explicit
print("Welch diff:", round(club.mean() - no.mean(), 4),
      "t:", round(w.statistic, 4), "df:", round(w.df, 2),
      "p:", round(w.pvalue, 4))
def estimate(seed, p=0.30, B=5000):
    return float((np.random.default_rng(seed).random(B) < p).mean())
e1, e2, e3 = estimate(2026), estimate(2026), estimate(7)
print("Python PCG64, p=0.30, B=5000")
print("seed 2026 run 1:", round(e1, 4), "run 2:", round(e2, 4),
      "identical:", e1 == e2)
print("seed 7:", round(e3, 4),
      "Monte Carlo SE:", round((e1 * (1 - e1) / 5000) ** 0.5, 4))
