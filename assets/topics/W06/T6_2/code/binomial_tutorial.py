"""Binomial probabilities, tutorial model Bin(12, 0.4)."""
import csv, math, platform
from scipy.stats import binom

with open("data/tutorial_attendance_synthetic.csv") as f:
    rows = list(csv.DictReader(f))
attended = [int(r["attended"]) for r in rows]
print("rows read:", len(rows))
print("missing attended (-9):",
      sum(v == -9 for v in attended))
print("observed attended:",
      sum(v == 1 for v in attended), "of", len(rows))
n, p = 12, 0.4  # assumed, not estimated from file
print(f"model: Bin(n = {n}, p = {p})")
print(f"P(X = 5)  binom.pmf       = {binom.pmf(5, n, p):.4f}")
print(f"P(X <= 3) binom.cdf       = {binom.cdf(3, n, p):.4f}")
print(f"P(X >= 5) binom.sf(4)     = {binom.sf(4, n, p):.4f}")
q90 = int(binom.ppf(0.90, n, p))
print(f"90th percentile binom.ppf = {q90}")
print(f"P(X <= q90) check         = {binom.cdf(q90, n, p):.4f}")
print(f"mean = {n*p:.2f}  var = {n*p*(1-p):.2f}  "
      f"sd = {math.sqrt(n*p*(1-p)):.4f}")
print("Python", platform.python_version())
