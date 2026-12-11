# Power and sample size
# (pandas, scipy, statsmodels)
import math
import random
import sys

import pandas as pd
import statsmodels
from scipy import stats
from statsmodels.stats.power import (
    TTestIndPower, TTestPower)

d = pd.read_csv(
    "data/planning_inputs_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
print(d.to_string(index=False))
base = d[d.scenario ==
         "base_two_sample"].iloc[0]
delta, sd, alpha = base.delta, base.sd, base.alpha
# Normal (z) approximation, two-sided
n_z = (2 * sd**2 *
       (stats.norm.ppf(1 - alpha / 2) +
        stats.norm.ppf(0.80))**2 /
       delta**2)
print(f"z formula: n = {n_z:.2f} -> "
      f"{math.ceil(n_z)} per group")
# Exact t: effect_size = delta / sd
effect = delta / sd
print(f"effect_size = {delta:.0f}/{sd:.0f} "
      f"= {effect:.3f}")
exact = TTestIndPower().solve_power(
    effect_size=effect, alpha=alpha,
    power=0.80, alternative="two-sided")
print(f"exact t: n = {exact:.2f} -> "
      f"{math.ceil(exact)} per group")
for n in (142, 143):
    p = TTestIndPower().power(
        effect_size=effect, nobs1=n,
        alpha=alpha, alternative="two-sided")
    print(f"exact t power at n={n}: {p:.3f}")
paired = TTestPower().solve_power(
    effect_size=3 / 9, alpha=0.05,
    power=0.80, alternative="two-sided")
print(f"paired exact t: n = {paired:.2f} -> "
      f"{math.ceil(paired)} pairs")
one = TTestIndPower().solve_power(
    effect_size=effect, alpha=alpha,
    power=0.80, alternative="larger")
print(f"one-sided exact t (trap): "
      f"n = {one:.2f} -> {math.ceil(one)} "
      f"per group")
# Simulate the planned pooled t test exactly,
# via its sufficient statistics (normality)
rng = random.Random(20261210)
B, n, df = 10000, 142, 2 * 142 - 2
crit = stats.t.ppf(0.975, df)
hits = 0
for _ in range(B):
    diff = rng.gauss(delta,
                     sd * math.sqrt(2 / n))
    sp = sd * math.sqrt(
        2 * rng.gammavariate(df / 2, 1) / df)
    hits += abs(diff /
                (sp * math.sqrt(2 / n))) > crit
sim = hits / B
print(f"simulated power (B={B}, "
      f"seed 20261210): {sim:.3f}, "
      f"MC SE {math.sqrt(sim*(1-sim)/B):.3f}")
print("Python", sys.version.split()[0],
      "statsmodels", statsmodels.__version__)
