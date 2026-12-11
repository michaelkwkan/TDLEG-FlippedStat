# Normal calculations (AI-generated code, checked by running)
# Run from the topic folder: python3 code/normal_calculations.py
import platform
import numpy as np
import pandas as pd
import scipy
from scipy.stats import binom, norm

print(f"Python {platform.python_version()}, "
      f"scipy {scipy.__version__}, numpy {np.__version__}")
d = pd.read_csv("data/exam_scores_synthetic.csv")
print("rows read:", len(d))
print("missing (-99):", int((d["score_marks"] == -99).sum()))
x = d.loc[d["score_marks"] != -99, "score_marks"].to_numpy(float)
print("valid n:", len(x))
# numpy std defaults to ddof=0 (divide by n); R sd uses n - 1
print(f"mean = {x.mean():.2f} marks, "
      f"sd (ddof=1) = {x.std(ddof=1):.2f} marks")
print(f"numpy default std (ddof=0) = {x.std():.2f} marks")
# Model X ~ N(65, 8^2); norm.sf is the upper tail P(X > x)
print(f"P(X > 78) = {norm.sf(78, 65, 8):.4f}")
print(f"P(57 < X < 73) = "
      f"{norm.cdf(73, 65, 8) - norm.cdf(57, 65, 8):.4f}")
print(f"90th percentile = {norm.ppf(0.90, 65, 8):.2f} marks")
# Binomial(100, 0.5): exact vs normal approximation
print(f"exact P(X >= 60) = {binom.sf(59, 100, 0.5):.4f}")
print(f"corrected approx = {norm.sf(59.5, 50, 5):.4f}")
print(f"uncorrected approx = {norm.sf(60, 50, 5):.4f}")
# QQ check: standardised scores vs normal quantiles
z = np.sort((x - x.mean()) / x.std(ddof=1))
theo = norm.ppf((np.arange(1, len(x) + 1) - 0.5) / len(x))
print(f"top score {int(x.max())}: sample z = {z.max():.2f}, "
      f"theo = {theo.max():.2f}")
print("no randomness, so no seed is needed")
