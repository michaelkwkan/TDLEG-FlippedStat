# Selective reporting and sample-size simulation (numpy, scipy)
import math
import platform
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(20261210)  # randomness: seed pinned
B, k = 20000, 10            # simulated trials; outcomes per trial
# All k null hypotheses true: independent standard normal statistics
z = rng.standard_normal((B, k))
reject = np.abs(z) > norm.ppf(0.975)   # two-sided level 0.05 each
print(f"primary-only rejection rate: {reject[:, 0].mean():.4f}")
print(f"any-of-10 rejection rate:    {(reject.sum(axis=1) > 0).mean():.4f}")
print(f"theory 1 - 0.95^10:          {1 - 0.95**k:.4f}")
bonf = np.abs(z) > norm.ppf(1 - 0.05 / (2 * k))  # Bonferroni 0.005
print(f"Bonferroni any-of-10 rate:   {(bonf.sum(axis=1) > 0).mean():.4f}")
# Sample size by formula, then power by simulation (normal approx.)
n = math.ceil(2 * ((1.96 + 0.84) * 10 / 5) ** 2)
se = 10 * math.sqrt(2 / n)
diff = rng.normal(loc=5, scale=se, size=B)  # true difference 5, SD 10
power = (np.abs(diff / se) > norm.ppf(0.975)).mean()
print(f"n per group (formula): {n}")
print(f"simulated power at n={n}: {power:.4f} "
      f"(MC SE {math.sqrt(power * (1 - power) / B):.4f})")
print("Python", platform.python_version())
