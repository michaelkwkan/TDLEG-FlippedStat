import sys, math, numpy as np, scipy
from scipy import stats
print("Python", sys.version.split()[0], "scipy", scipy.__version__)
rng = np.random.default_rng(7707); B = 20000
for name, gen, mu in [("normal", lambda n: rng.normal(0, 1, (B, n)), 0.0),
                      ("exp", lambda n: rng.exponential(1, (B, n)), 1.0),
                      ("lognormal", lambda n: rng.lognormal(0, 1, (B, n)), math.exp(0.5))]:
    for n in (10, 40):
        x = gen(n); m = x.mean(1); s = x.std(1, ddof=1)
        cov = np.mean(np.abs(m - mu) <= stats.t.ppf(0.975, n - 1) * s / math.sqrt(n))
        print(name, "n =", n, "coverage", round(float(cov), 4))
