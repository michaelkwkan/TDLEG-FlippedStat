"""Topic 1.5: recompute quiz summaries, then bootstrap the mean.
AI-generated code, checked by running: python3 code/quiz_recompute.py
Synthetic teaching data; blanks in quiz_score mean missing."""
import sys
import numpy as np
import pandas as pd
import scipy
from scipy import stats
print(f"Python {sys.version.split()[0]}, pandas {pd.__version__}, "
      f"numpy {np.__version__}, scipy {scipy.__version__}")
quiz = pd.read_csv("data/quiz_synthetic.csv")  # blanks become NaN
scores = quiz["quiz_score"]
print("rows read:", len(quiz))
print("missing quiz_score:", int(scores.isna().sum()))
print("valid n:", int(scores.notna().sum()))
x = scores.dropna().to_numpy(dtype=float)      # recorded scores only
print(f"sum = {x.sum():.2f}")
print(f"mean = {x.mean():.4f}")
print(f"median = {np.median(x):.4f}")
print(f"pandas std (ddof=1, n - 1 denominator) = {scores.std(ddof=1):.4f}")
print(f"numpy std (ddof=0, n denominator) = {np.std(x, ddof=0):.4f}")
print(f"10% trimmed mean = {stats.trim_mean(x, 0.1):.4f}")
q1, q3 = np.quantile(x, [0.25, 0.75])          # default: linear
print(f"Q1 = {q1:.4f}  Q3 = {q3:.4f} (quantile method linear)")
print(f"corr(study_hours, quiz_score) = "
      f"{quiz['study_hours'].corr(scores):.4f}")
# Above is deterministic. Below is stochastic: bootstrap resampling
# of the 18 recorded scores, with replacement.
rng = np.random.default_rng(2026)
B = 1000
boot_means = rng.choice(x, size=(B, len(x)), replace=True).mean(axis=1)
print(f"bootstrap: B = {B}, seed = 2026, resample size = {len(x)}")
print(f"mean of bootstrap means = {boot_means.mean():.4f}")
print(f"sd of bootstrap means (ddof=1) = {boot_means.std(ddof=1):.4f}")
bq = np.quantile(boot_means, [0.025, 0.975])
print(f"bootstrap 2.5% and 97.5% percentiles = {bq[0]:.4f}, {bq[1]:.4f}")
print("first 8 bootstrap means:",
      " ".join(f"{v:.2f}" for v in boot_means[:8]))
