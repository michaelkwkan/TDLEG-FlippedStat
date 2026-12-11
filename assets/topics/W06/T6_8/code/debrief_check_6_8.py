# AI-generated code, checked by running (Python 3.12.3, stdlib only)
# Debrief check for Topic 6.8; run from the topic folder.
import csv
from math import comb, exp, factorial, sqrt
from statistics import NormalDist

rows = list(csv.DictReader(
    open("data/helpdesk_format_synthetic.csv")))
print("rows:", len(rows),
      "messages:", sum(int(r["total"]) for r in rows))
print("missing cells:",
      sum(v == "" for r in rows for v in r.values()))
ppv = 0.01 * 0.90 / (0.01 * 0.90 + 0.99 * 0.05)
print(f"Item 1 P(condition|positive) = {ppv:.4f}")
print(f"Item 4 P(X=6) Bin(20,0.3) = "
      f"{comb(20, 6) * 0.3**6 * 0.7**14:.4f}")
pois = lambda k: exp(-3) * 3**k / factorial(k)
print(f"Item 5 P(X>=6) Poisson(3) = "
      f"{1 - sum(pois(k) for k in range(6)):.4f}")
nd = NormalDist(70, 10)
print(f"Item 6 P(X>85) = {1 - nd.cdf(85):.4f}, "
      f"90th pct = {nd.inv_cdf(0.90):.2f}")
print(f"Item 7 P(T>10) Exp(mean 6) = {exp(-10 / 6):.4f}")
print(f"Item 8 MC SE = {sqrt(0.04 * 0.96 / 2500):.5f}")
for r in rows:
    rate = int(r["spam"]) / int(r["total"])
    print(f"Transfer P(spam|{r['format']}) = {rate:.4f}")
# Follow-up checks requested after the first run:
print(f"Follow-up natural freq: 90/(90+495) = {90/585:.4f}")
print(f"Follow-up P(X>6) Poisson(3) = "
      f"{1 - sum(pois(k) for k in range(7)):.4f}")
print(f"Follow-up PPV if prevalence 0.10 = "
      f"{0.09 / (0.09 + 0.90 * 0.05):.4f}")
