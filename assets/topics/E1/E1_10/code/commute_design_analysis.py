# Commute survey design: allocation, DEFF, sample size (pandas)
import math
import pandas as pd

d = pd.read_csv("data/commute_strata_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
print("shares sum:", d["share"].sum())
W, mu, s, n = d["share"], d["mean_min"], d["sd_min"], 400
wmean = (W * mu).sum()
within = (W * s**2).sum(); between = (W * (mu - wmean)**2).sum()
print(f"weighted mean {wmean:.2f}, within {within:.1f}, "
      f"between {between:.1f}")
print(f"SRS SE {math.sqrt((within + between) / n):.3f}")
prop_n = (n * W).round().astype(int)
prop_var = (W**2 * s**2 / prop_n).sum()
print("proportional n:", list(prop_n), f"SE {math.sqrt(prop_var):.3f}")
ney_n = (n * W * s / (W * s).sum()).round().astype(int)
print("Neyman n:", list(ney_n),
      f"SE {(W * s).sum() / math.sqrt(n):.3f}")
print(f"unweighted mean (rounded Neyman n) "
      f"{(ney_n * mu).sum() / n:.2f}")
deff = 1 + (20 - 1) * 0.05
print(f"DEFF (m=20, rho=0.05) {deff:.2f}, n_eff {n / deff:.1f}")
n0 = 1.96**2 * 0.25 / 0.03**2
r1 = math.ceil(n0 / (1 + (n0 - 1) / 12000))
r2 = math.ceil(r1 * deff); inv = math.ceil(r2 / 0.70)
print(f"n0 {n0:.1f}, after FPC {r1}, after DEFF {r2}, "
      f"invitations {inv}")
import sys; print("Python", sys.version.split()[0])
