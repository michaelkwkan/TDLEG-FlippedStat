# AI-generated code, checked by running (Python 3.12.3).
# Run from the topic folder: python3 code/seeded_reproducibility.py
import hashlib, platform
import numpy as np, pandas as pd
from scipy import stats
path = "data/lab_file_v1_synthetic.csv"
d = pd.read_csv(path)
print("file:", path, "rows:", len(d), "columns:", list(d.columns))
print("missing outcome:", int(d.outcome_score.isna().sum()),
      "analysed:", int(d.outcome_score.notna().sum()))
digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
print("sha256 first 16:", digest[:16])
print("versions: Python", platform.python_version(),
      "numpy", np.__version__, "pandas", pd.__version__)
app = d.loc[d.group == "app", "outcome_score"].dropna()
no = d.loc[d.group == "no_app", "outcome_score"].dropna()
# Welch two-sample t-test: equal_var=False must be set explicitly;
# the scipy default equal_var=True is the Student pooled test.
w = stats.ttest_ind(app, no, equal_var=False)
print("Welch diff:", round(app.mean() - no.mean(), 4),
      "t:", round(w.statistic, 4), "df:", round(w.df, 2),
      "p:", round(w.pvalue, 4))
def estimate(seed, p=0.51, B=10000):
    return float((np.random.default_rng(seed).random(B) < p).mean())
e1, e2, e3 = estimate(112), estimate(112), estimate(594)
print("Python PCG64, p=0.51, B=10000")
print("seed 112 run 1:", round(e1, 4), "run 2:", round(e2, 4),
      "identical:", e1 == e2)
print("seed 594:", round(e3, 4),
      "Monte Carlo SE:", round((e1 * (1 - e1) / 10000) ** 0.5, 4))
