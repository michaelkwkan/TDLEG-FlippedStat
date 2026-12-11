# AI-generated code, checked by running. Run from the topic directory.
import platform

import numpy as np
import pandas as pd
import scipy
from scipy import stats

print(f"Python {platform.python_version()}, scipy {scipy.__version__}")
waits = pd.read_csv("data/waits_synthetic.csv")
print(f"rows: {len(waits)}  missing wait_min: {waits['wait_min'].isna().sum()}")
peak = waits.loc[waits.period == "peak", "wait_min"].to_numpy()
off = waits.loc[waits.period == "off_peak", "wait_min"].to_numpy()
# ddof=1 matches R sd(); numpy's default ddof=0 would give 1.549, not 1.6.
print(f"peak: n = {len(peak)}  mean = {peak.mean():.4f}  sd = {peak.std(ddof=1):.4f}")
print(f"off-peak: n = {len(off)}  mean = {off.mean():.4f}  sd = {off.std(ddof=1):.4f}")
t_stat = (peak.mean() - 4.0) / (peak.std(ddof=1) / np.sqrt(len(peak)))
print(f"t statistic (df = 15): {t_stat:.4f}")
print(f"t_15,0.975: {stats.t.ppf(0.975, 15):.5f}  "
      f"two-sided p: {2 * stats.t.sf(abs(t_stat), 15):.5f}")
half = stats.t.ppf(0.975, 15) * peak.std(ddof=1) / np.sqrt(len(peak))
print(f"95% CI for mu: {peak.mean() - half:.4f} {peak.mean() + half:.4f}")
q = stats.chi2.ppf([0.025, 0.975], 15)
print(f"chi2_15 quantiles 0.025, 0.975: {q[0]:.5f} {q[1]:.5f}")
sigma_ci = np.sqrt(15 * peak.var(ddof=1) / q[::-1])
print(f"95% CI for sigma: {sigma_ci[0]:.4f} {sigma_ci[1]:.4f}")
f_stat = peak.var(ddof=1) / off.var(ddof=1)
print(f"F statistic (15, 15): {f_stat:.4f}  F_15,15,0.975: {stats.f.ppf(0.975, 15, 15):.5f}")
print(f"F upper tail: {stats.f.sf(f_stat, 15, 15):.5f}  "
      f"two-sided p: {2 * stats.f.sf(f_stat, 15, 15):.5f}")
