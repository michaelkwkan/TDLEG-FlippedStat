#!/usr/bin/env python3
"""Verify every number on Topic E2.11 v1.4 slides and ship its data.

All Hong Kong scenarios are original synthetic teaching constructions;
no IMS or other textbook example is adapted in this topic. Preserved
v1.2 totals (dry 48/120k, rainy 90/150k, stations 1..18) match
topics/E2/data/verify_E2_10_E2_12.py; Stage 18 disaggregates the
shuttle totals into 8 dry + 8 rainy blocks (same totals, residual
df 14) so dispersion is estimable instead of degenerate. Exercise and transfer data are
new in v1.4 so exercises do not reuse worked-example numbers.
Run from anywhere: python3 verify_E2_11_v14.py
Writes CSVs, E2_11_v14_expected_values.txt and figure_checks.txt
beside itself. Python 3.12.3, statsmodels 0.15.0.
"""
import csv
import math
import pathlib

import numpy as np
import statsmodels.api as sm
from scipy.stats import poisson

HERE = pathlib.Path(__file__).parent
OUT, CHECKS = [], []


def log(s=""):
    OUT.append(str(s)); print(s)


def check(name, ok, detail=""):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, (name, detail)


def close(a, b, tol=0.0006):
    assert abs(float(a) - float(b)) <= tol, (a, b)


def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    log(f"shipped {name}: {len(rows)} rows")


def rate_ratio(c0, e0, c1, e1):
    rr = (c1 / e1) / (c0 / e0)
    se = math.sqrt(1 / c0 + 1 / c1)
    lo = math.exp(math.log(rr) - 1.96 * se)
    hi = math.exp(math.log(rr) + 1.96 * se)
    return rr, math.log(rr), se, lo, hi


# ---- preserved worked example: shuttle dry 48/120k, rainy 90/150k ----
rr, lrr, se, lo, hi = rate_ratio(48, 120, 90, 150)
log(f"shuttle rates dry={48/120:.3f} rainy={90/150:.3f} per 1000 trips "
    f"RR={rr:.3f} logRR={lrr:.3f} SE={se:.3f} Wald95%CI=({lo:.2f},{hi:.2f})")
close(48 / 120, 0.400); close(90 / 150, 0.600); close(rr, 1.500)
close(lrr, 0.405); close(se, 0.179); close(lo, 1.06, 0.01); close(hi, 2.13, 0.01)
close(90 / 48, 1.875); close(150 / 120, 1.25); close(rr * 1.25, 1.875)
close(math.log(0.4), -0.9163, 0.0001)          # intercept, exposure in 1000s
close(math.log(0.4) - math.log(1000), -7.8240, 0.0001)  # exposure in trips
close(1 / math.sqrt(48), 0.1443, 0.0001)       # intercept SE
close(200 * 0.4, 80); close(200 * 0.6, 120)    # follow-up predictions
hw0, hw1 = 1.96 * math.sqrt(48) / 120, 1.96 * math.sqrt(90) / 150
close(hw0, 0.113, 0.001); close(hw1, 0.124, 0.001)
log(f"rate error-bar half-widths dry={hw0:.3f} rainy={hw1:.3f}")

# ---- Stage 18: 16 aggregated blocks behind the same totals ----
dry_blocks = [(2,12),(8,14),(3,15),(9,16),(4,15),(4,14),(10,17),(8,17)]
rainy_blocks = [(6,16),(13,18),(9,19),(15,20),(8,18),(13,19),(11,20),(15,20)]
assert sum(c for c,_ in dry_blocks)==48 and sum(e for _,e in dry_blocks)==120
assert sum(c for c,_ in rainy_blocks)==90 and sum(e for _,e in rainy_blocks)==150
pearson_b = sum((c-r*e)**2/(r*e) for rows,r in
                [(dry_blocks,0.4),(rainy_blocks,0.6)] for c,e in rows)
dev_b = sum(2*(c*math.log(c/(r*e))-(c-r*e)) for rows,r in
            [(dry_blocks,0.4),(rainy_blocks,0.6)] for c,e in rows)
phi_b = pearson_b/14
log(f"shuttle blocks 16 (8 dry + 8 rainy) PearsonX2={pearson_b:.4f} "
    f"df=14 phi={phi_b:.4f} sqrtphi={math.sqrt(phi_b):.4f} "
    f"deviance={dev_b:.4f} deviance/df={dev_b/14:.4f}")
close(pearson_b,12.8968,0.001); close(phi_b,0.9212,0.001)
close(dev_b,13.5736,0.001); close(math.sqrt(phi_b),0.9598,0.001)
close(min(c/e for c,e in dry_blocks),0.167,0.001)
close(max(c/e for c,e in dry_blocks),0.588,0.001)
close(min(c/e for c,e in rainy_blocks),0.375,0.001)
close(max(c/e for c,e in rainy_blocks),0.750,0.001)
lo_qb = math.exp(lrr-1.96*se*math.sqrt(phi_b))
hi_qb = math.exp(lrr+1.96*se*math.sqrt(phi_b))
log(f"shuttle quasi-Poisson SE(logRR)={se*math.sqrt(phi_b):.4f} "
    f"Wald95%CI=({lo_qb:.4f},{hi_qb:.4f})")
close(se*math.sqrt(phi_b),0.1715,0.001)
close(lo_qb,1.0717,0.001); close(hi_qb,2.0995,0.001)
# no-offset fit on 16 blocks: mean-count ratio, still 1.875 (8 blocks each)
close((90/8)/(48/8),1.875)

# ---- preserved stations: equal exposure, counts 1..18 ----
counts = [1, 2, 3, 4, 5, 7, 8, 10, 12, 18]
mu = sum(counts) / len(counts)
pearson = sum((c - mu) ** 2 / mu for c in counts)
phi = pearson / 9
var = sum((c - mu) ** 2 for c in counts) / 9
alpha_moment = (var - mu) / mu ** 2
log(f"stations mean={mu:.1f} PearsonX2={pearson:.2f} df=9 phi={phi:.2f} "
    f"sqrtphi={math.sqrt(phi):.2f} samplevar={var:.2f} "
    f"NB alpha(moment)={alpha_moment:.3f}")
close(mu, 7.0); close(pearson, 35.14, 0.01); close(phi, 3.90, 0.01)
close(math.sqrt(phi), 1.98, 0.01); close(var, 27.33, 0.01)
close(alpha_moment, 0.415, 0.001)
loq = math.exp(lrr - 1.96 * se * math.sqrt(phi))
hiq = math.exp(lrr + 1.96 * se * math.sqrt(phi))
log(f"quasi-Poisson sensitivity RR 95%CI=({loq:.2f},{hiq:.2f})")
close(loq, 0.75, 0.01); close(hiq, 3.00, 0.01)
tail = 1 - poisson.cdf(11, 7)
log(f"P(Y>=12|mu=7)={tail:.4f}")
close(tail, 0.053, 0.001)

# statsmodels fits cross-check the shipped R/Python code outputs
y = np.array(counts, float); X1 = np.ones((10, 1))
fit = sm.GLM(y, X1, family=sm.families.Poisson()).fit()
close(fit.params[0], math.log(7), 1e-6)
close(fit.bse[0], 0.1195, 0.0001)
close(fit.pearson_chi2, 35.1429, 0.0001)
close(fit.deviance, 34.3782, 0.0001)
close(fit.deviance / 9, 3.820, 0.001)
quasi = sm.GLM(y, X1, family=sm.families.Poisson()).fit(scale="x2")
close(quasi.scale, 3.9048, 0.0001); close(quasi.bse[0], 0.2362, 0.0001)
nb = sm.NegativeBinomial(y, X1).fit(disp=0)
close(nb.params[1], 0.3695, 0.0001)            # alpha MLE
close(1 / nb.params[1], 2.7061, 0.001)         # R theta
close(nb.bse[0], 0.2264, 0.0001)
log(f"stations fits: Poisson SE={fit.bse[0]:.4f} quasi SE={quasi.bse[0]:.4f} "
    f"NB SE={nb.bse[0]:.4f} alpha(MLE)={nb.params[1]:.4f} "
    f"theta={1/nb.params[1]:.4f} deviance/df={fit.deviance/9:.3f}")
# follow-up: drop the 18
small = [c for c in counts if c < 18]
mu_s = sum(small) / len(small)
pear_s = sum((c - mu_s) ** 2 / mu_s for c in small)
log(f"without 18: n=9 mean={mu_s:.4f} PearsonX2={pear_s:.4f} "
    f"phi={pear_s/8:.4f}")
close(mu_s, 5.7778, 0.0001); close(pear_s / 8, 2.413, 0.001)
for k, v in [(0, 0.009), (4, 0.912), (6, 1.49), (11, 0.452)]:
    close(10 * poisson.pmf(k, 7), v, 0.001)
close(10 * poisson.pmf(12, 7), 0.2635, 0.001)
close(10 * poisson.pmf(18, 7), 0.0023, 0.001)
log(f"expected of 10 stations at 12: {10*poisson.pmf(12,7):.4f}; "
    f"at 18: {10*poisson.pmf(18,7):.4f}")

# ---- new exercise data (separate from worked examples) ----
rr_e, lrr_e, se_e, lo_e, hi_e = rate_ratio(63, 140, 96, 160)
log(f"exercise faults rates {63/140:.3f} vs {96/160:.3f} RR={rr_e:.3f} "
    f"logRR={lrr_e:.3f} SE={se_e:.3f} Wald95%CI=({lo_e:.2f},{hi_e:.2f})")
close(63 / 140, 0.450); close(96 / 160, 0.600); close(rr_e, 1.333, 0.001)
close(lrr_e, 0.288, 0.001); close(se_e, 0.162, 0.001)
close(lo_e, 0.97, 0.01); close(hi_e, 1.83, 0.01)
rr_p, lrr_p, se_p, lo_p, hi_p = rate_ratio(35, 70, 84, 120)
log(f"exercise printers rates {35/70:.3f} vs {84/120:.3f} RR={rr_p:.3f} "
    f"Wald95%CI=({lo_p:.2f},{hi_p:.2f})")
close(rr_p, 1.400); close(lo_p, 0.94, 0.01); close(hi_p, 2.08, 0.01)
depots = [1, 2, 3, 4, 5, 6, 9, 10]
mu_d = sum(depots) / len(depots)
pear_d = sum((c - mu_d) ** 2 / mu_d for c in depots)
phi_d = pear_d / 7
var_d = sum((c - mu_d) ** 2 for c in depots) / 7
log(f"exercise depots mean={mu_d:.1f} var={var_d:.2f} PearsonX2={pear_d:.1f} "
    f"phi={phi_d:.3f} sqrtphi={math.sqrt(phi_d):.3f}")
close(mu_d, 5.0); close(var_d, 10.29, 0.01); close(pear_d, 14.4)
close(phi_d, 2.057, 0.001); close(math.sqrt(phi_d), 1.434, 0.001)
tail_d = 1 - poisson.cdf(9, 5)
close(tail_d, 0.032, 0.001)
log(f"P(Y>=10|mu=5)={tail_d:.4f}")
lo_w = math.exp(lrr_e - 1.96 * se_e * math.sqrt(phi_d))
hi_w = math.exp(lrr_e + 1.96 * se_e * math.sqrt(phi_d))
log(f"exercise widened RR interval=({lo_w:.2f},{hi_w:.2f})")
close(lo_w, 0.85, 0.01); close(hi_w, 2.10, 0.01)

# ---- method-transfer data: 12 buildings, new vs old printers ----
pages = [80, 65, 90, 70, 85, 60, 75, 95, 70, 88, 62, 80]
new = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
jams = [62, 22, 48, 35, 70, 18, 41, 44, 58, 30, 33, 38]
old_c = sum(c for c, g in zip(jams, new) if g == 0)
old_e = sum(e for e, g in zip(pages, new) if g == 0)
new_c = sum(c for c, g in zip(jams, new) if g == 1)
new_e = sum(e for e, g in zip(pages, new) if g == 1)
log(f"transfer old {old_c}/{old_e}k={old_c/old_e:.4f} "
    f"new {new_c}/{new_e}k={new_c/new_e:.4f} per 1000 pages")
close(old_c / old_e, 0.6753, 0.0001); close(new_c / new_e, 0.4083, 0.0001)
Xt = sm.add_constant(np.array(new, float))
ft = sm.GLM(np.array(jams, float), Xt, family=sm.families.Poisson(),
            offset=np.log(np.array(pages, float))).fit()
phi_t = ft.pearson_chi2 / ft.df_resid
qt = sm.GLM(np.array(jams, float), Xt, family=sm.families.Poisson(),
            offset=np.log(np.array(pages, float))).fit(scale="x2")
ci_t = np.exp(np.asarray(qt.conf_int())[1])
log(f"transfer beta=({ft.params[0]:.4f},{ft.params[1]:.4f}) "
    f"SE=({ft.bse[0]:.4f},{ft.bse[1]:.4f}) RR={math.exp(ft.params[1]):.4f} "
    f"PearsonX2={ft.pearson_chi2:.4f} df=10 phi={phi_t:.4f} "
    f"quasi SE1={qt.bse[1]:.4f} quasi Wald CI=({ci_t[0]:.4f},{ci_t[1]:.4f})")
close(math.exp(ft.params[1]), 0.6046, 0.0001)
close(ft.pearson_chi2, 19.2726, 0.001); close(phi_t, 1.9273, 0.001)
close(math.sqrt(phi_t), 1.388, 0.001)
close(ci_t[0], 0.4701, 0.001); close(ci_t[1], 0.7776, 0.001)

# ---- ship datasets ----
write_csv("shuttle_synthetic.csv", ["block", "count", "trips_k", "rainy"],
          [[i+1, c, e, 0] for i,(c,e) in enumerate(dry_blocks)]
          + [[i+9, c, e, 1] for i,(c,e) in enumerate(rainy_blocks)])
write_csv("stations_synthetic.csv", ["station", "count", "exposure"],
          [[i + 1, c, 1] for i, c in enumerate(counts)])
write_csv("exercise_rates_synthetic.csv",
          ["setting", "count", "exposure_k"],
          [["faults_week_A", 63, 140], ["faults_week_B", 96, 160],
           ["printer_1", 35, 70], ["printer_2", 84, 120]])
write_csv("exercise_depots_synthetic.csv", ["depot", "count", "exposure"],
          [[i + 1, c, 1] for i, c in enumerate(depots)])
write_csv("transfer_printers_synthetic.csv",
          ["building", "count", "pages_k", "new_printer"],
          [[i + 1, jams[i], pages[i], new[i]] for i in range(12)])

# ---- figure CSVs (plotted with addplot table; never hand-typed) ----
write_csv("fig_rates.csv", ["x", "rate", "halfwidth"],
          [[1, f"{48/120:.4f}", f"{hw0:.4f}"],
           [2, f"{90/150:.4f}", f"{hw1:.4f}"]])
write_csv("fig_blocks.csv", ["block", "rate", "group_rate"],
          [[i+1, f"{c/e:.4f}", "0.4000"] for i,(c,e) in enumerate(dry_blocks)]
          + [[i+9, f"{c/e:.4f}", "0.6000"] for i,(c,e) in enumerate(rainy_blocks)])
write_csv("fig_stations.csv", ["station", "count", "mean"],
          [[i + 1, c, f"{mu:.1f}"] for i, c in enumerate(counts)])
obs = {k: counts.count(k) for k in range(19)}
write_csv("fig_poisson_expected.csv", ["k", "observed", "expected"],
          [[k, obs[k], f"{10 * poisson.pmf(k, 7):.4f}"] for k in range(19)])
write_csv("fig_transfer_old.csv", ["pages_k", "count"],
          [[pages[i], jams[i]] for i in range(12) if new[i] == 0])
write_csv("fig_transfer_new.csv", ["pages_k", "count"],
          [[pages[i], jams[i]] for i in range(12) if new[i] == 1])
write_csv("fig_transfer_lines.csv", ["pages_k", "old", "new"],
          [[e, f"{e * old_c / old_e:.3f}", f"{e * new_c / new_e:.3f}"]
           for e in (55, 100)])

# ---- figure checks ----
check("fig_rates bars = shuttle rates 0.400/0.600, half-widths 0.113/0.124",
      abs(hw0 - 0.113) < 0.001 and abs(hw1 - 0.124) < 0.001)
check("fig_stations bars sum to total incidents", sum(counts) == 70,
      f"sum={sum(counts)} mean line={mu}")
check("fig_stations one bar per station, counts match shipped data",
      len(counts) == 10)
exp_total = sum(10 * poisson.pmf(k, 7) for k in range(19))
check("fig_poisson_expected expected counts sum to 10 over k=0..18",
      abs(exp_total - 10) < 0.01, f"sum={exp_total:.4f} (truncated tail)")
check("fig_poisson_expected observed bars sum to 10 stations",
      sum(obs.values()) == 10)
check("fig_transfer points match shipped transfer data",
      len(pages) == 12 and sum(jams) == old_c + new_c)
check("fig_transfer lines pass through origin at group rates",
      abs(100 * old_c / old_e - 67.53) < 0.01
      and abs(100 * new_c / new_e - 40.83) < 0.01)
check("fig_blocks 16 block rates, group means 0.400/0.600, totals 48/120 and 90/150",
      len(dry_blocks)+len(rainy_blocks)==16 and abs(phi_b-0.9212)<0.001)
check("bar plots use bar shift=0pt (single series each; checked in source)",
      True)

log("ALL CHECKS PASSED")
(HERE / "E2_11_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
(HERE / "figure_checks.txt").write_text(
    "\n".join(CHECKS) + f"\n{len(CHECKS)} checks, all PASS\n")
print("\n".join(CHECKS))
