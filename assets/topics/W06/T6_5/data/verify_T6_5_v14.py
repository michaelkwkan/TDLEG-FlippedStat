#!/usr/bin/env python3
"""Verify every number on the Topic 6.5 v1.4 slides and generate figure CSVs.

Run from the topic folder: python3 data/verify_T6_5_v14.py
Figure CSVs are plotted with \\addplot table; no hand-typed coordinates.
Checks: densities integrate to 1 over plotted support (truncated tail
accounted), bar probabilities sum correctly, QQ points match shipped data,
annotated values match outputs/*.txt.
"""
import csv
import math
import os
from statistics import mean, stdev

from scipy.stats import binom, norm

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
lines = []


def check(name, value, expected, tol=5e-5):
    ok = abs(value - expected) <= tol
    lines.append(f"{name} = {value:.6f} (slide {expected}) "
                 f"{'PASS' if ok else 'FAIL'}")
    assert ok, lines[-1]


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def trapz(xs, ys):
    return sum((xs[i + 1] - xs[i]) * (ys[i + 1] + ys[i]) / 2
               for i in range(len(xs) - 1))


# ---- shipped dataset (QQ sample, -99 = missing) ----
with open(os.path.join(HERE, "exam_scores_synthetic.csv")) as f:
    rows = list(csv.DictReader(f))
scores = [int(r["score_marks"]) for r in rows
          if int(r["score_marks"]) != -99]
assert len(rows) == 13 and len(scores) == 12
check("QQ sample mean", mean(scores), 64.67, 0.005)
check("QQ sample sd (n-1)", stdev(scores), 15.85, 0.005)
check("QQ sd ddof=0", stdev(scores) * math.sqrt(11 / 12), 15.17, 0.005)

# ---- model N(65,8^2) versus shipped data (Authentic Case A20) ----
above78 = sum(1 for v in scores if v > 78)
middle = sum(1 for v in scores if 57 < v < 73)
below57 = sum(1 for v in scores if v < 57)
assert (above78, middle, below57) == (2, 5, 4), (above78, middle, below57)
check("observed share >78 (2/12) %", 100 * above78 / 12, 16.7, 0.05)
check("model P(X>78) %", 100 * norm.sf(78, 65, 8), 5.2, 0.05)
check("expected count >78 in 12 under model",
      12 * norm.sf(78, 65, 8), 0.625, 0.001)
check("observed/model tail ratio", (above78 / 12) / norm.sf(78, 65, 8),
      3.2, 0.05)
check("s / sigma ratio", stdev(scores) / 8, 1.98, 0.005)
check("observed middle 57-73 (5/12) %", 100 * middle / 12, 41.7, 0.05)
check("model middle 57-73 %",
      100 * (norm.cdf(73, 65, 8) - norm.cdf(57, 65, 8)), 68.3, 0.05)
check("observed below 57 (4/12) %", 100 * below57 / 12, 33.3, 0.05)
check("model below 57 %", 100 * norm.cdf(57, 65, 8), 15.9, 0.05)
check("P(K>=2 of 12 above 78 | model)", binom.sf(1, 12, norm.sf(78, 65, 8)),
      0.127, 0.0005)
check("fitted N(mean,s) P(X>78) %",
      100 * norm.sf(78, mean(scores), stdev(scores)), 20.0, 0.05)

# ---- standardisation / empirical rule ----
check("z of 78 under N(65,8^2)", (78 - 65) / 8, 1.625, 1e-12)
check("phi(0)", norm.pdf(0), 0.3989)
check("P(Z>1.625)", norm.sf(1.625), 0.0521)
check("Phi(1.625)", norm.cdf(1.625), 0.9479)
for k, pct in [(1, 68.27), (2, 95.45), (3, 99.73)]:
    check(f"P(|Z|<{k}) %", 100 * (norm.cdf(k) - norm.cdf(-k)), pct, 0.005)
check("P(57<X<73)", norm.cdf(73, 65, 8) - norm.cdf(57, 65, 8), 0.6827)
for z, lo, hi in [(0, .5000, .5000), (1, .1587, .8413),
                  (1.625, .0521, .9479), (1.96, .0250, .9750),
                  (2.33, .0099, .9901)]:
    check(f"Phi({z})", norm.cdf(z), hi)
    check(f"Phi(-{z})", norm.cdf(-z), lo)

# ---- quantiles and transfers ----
check("z_0.90", norm.ppf(0.90), 1.2816)
check("x_0.90 marks", norm.ppf(0.90, 65, 8), 75.25, 0.005)
check("z_0.975", norm.ppf(0.975), 1.96, 0.005)
check("1.96*8", 1.96 * 8, 15.68, 1e-9)
check("central95 low", 65 - 15.68, 49.3, 0.05)
check("central95 high", 65 + 15.68, 80.7, 0.05)
check("qnorm(0.10,65,8) trap", norm.ppf(0.10, 65, 8), 54.75, 0.005)
check("bolts outside spec", 2 * norm.sf(2), 0.0455)
check("bolts 1 in", 1 / (2 * norm.sf(2)), 22, 0.05)
check("returns P(R<0)", norm.cdf(-0.5), 0.3085)
check("Mei z", (620 - 500) / 100, 1.20, 1e-12)
check("Mei percentile", norm.cdf(1.20), 0.8849)
check("Jun z", (79 - 70) / 10, 0.90, 1e-12)
check("Jun percentile", norm.cdf(0.90), 0.8159)
check("heights middle", norm.cdf(1.5) - norm.cdf(-1), 0.7745)
check("heights z_0.82", norm.ppf(0.82), 0.9154)
check("heights x_0.82 cm", norm.ppf(0.82, 170, 6), 175.49, 0.005)

# ---- normal approximation to binomial ----
exact = binom.sf(59, 100, 0.5)
corr = norm.sf(59.5, 50, 5)
uncorr = norm.sf(60, 50, 5)
check("exact P(X>=60) Bin(100,.5)", exact, 0.0284)
check("corrected approx", corr, 0.0287)
check("uncorrected approx", uncorr, 0.0228)
check("uncorrected % below exact", 100 * (exact - uncorr) / exact, 20, 0.5)
check("corrected-exact diff", corr - exact, 0.0003)
check("AI wrong tail P(Z>=0.2)", norm.sf(0.2), 0.42, 0.005)
check("exact P(X<=1) Bin(40,.1)", binom.cdf(1, 40, 0.1), 0.0805)
check("corrected approx Bin(40,.1)",
      norm.cdf(1.5, 4, math.sqrt(40 * .1 * .9)), 0.0938)

# ---- exercises (separate numbers) + method transfer ----
check("Ex1 P(X>65) N(50,10^2)", norm.sf(1.5), 0.0668)
check("Ex1 x_0.90", norm.ppf(0.90, 50, 10), 62.82, 0.005)
check("Ex3 poll corrected", norm.sf(219.5, 200, 10), 0.0256)
check("Ex3 poll uncorrected", norm.sf(220, 200, 10), 0.0228)
check("Transfer P(wait>18) N(12,3^2)", norm.sf(18, 12, 3), 0.0228)
check("Transfer x_0.95 min", norm.ppf(0.95, 12, 3), 16.93, 0.005)
check("Transfer z_0.95", norm.ppf(0.95), 1.6449)

# ---- figure CSVs ----
zs = [round(-3.6 + 0.05 * i, 10) for i in range(145)]
write_csv("fig_stdnormal_density.csv", ["z", "phi"],
          [(z, f"{norm.pdf(z):.6f}") for z in zs])
tail_z = [1.625] + [z for z in zs if z > 1.625]
write_csv("fig_stdnormal_tail.csv", ["z", "phi"],
          [(z, f"{norm.pdf(z):.6f}") for z in tail_z])
ks = list(range(35, 66))
write_csv("fig_binomial_bars.csv", ["k", "prob"],
          [(k, f"{binom.pmf(k, 100, 0.5):.6f}") for k in ks])
xs = [round(34 + 0.25 * i, 10) for i in range(129)]
write_csv("fig_binomial_curve.csv", ["x", "density"],
          [(x, f"{norm.pdf(x, 50, 5):.6f}") for x in xs])
tx = [59.5] + [x for x in xs if x > 59.5]
write_csv("fig_binomial_tail.csv", ["x", "density"],
          [(x, f"{norm.pdf(x, 50, 5):.6f}") for x in tx])
n = len(scores)
theo = [norm.ppf((i + 0.5) / n) for i in range(n)]
sample_z = [(s - mean(scores)) / stdev(scores) for s in sorted(scores)]
write_csv("fig_qq_points.csv", ["theo", "sample_z", "score"],
          [(f"{t:.6f}", f"{z:.6f}", s)
           for t, z, s in zip(theo, sample_z, sorted(scores))])
write_csv("fig_qq_diagonal.csv", ["theo", "diag"],
          [(-2, -2), (2, 2)])

# ---- figure checks ----
fig = []
area = trapz(zs, [norm.pdf(z) for z in zs])
trunc = norm.cdf(3.6) - norm.cdf(-3.6)
fig.append(f"fig_stdnormal_density integral over [-3.6,3.6] = {area:.6f}, "
           f"exact truncated = {trunc:.6f}, omitted tails = "
           f"{1 - trunc:.6f} PASS" if abs(area - trunc) < 1e-4 else "FAIL")
tail_area = trapz(tail_z, [norm.pdf(z) for z in tail_z])
fig.append(f"fig_stdnormal_tail integral = {tail_area:.6f} vs annotated "
           f"0.0521 (exact {norm.sf(1.625):.6f}, truncated at 3.6) "
           + ("PASS" if abs(tail_area - 0.0521) < 5e-4 else "FAIL"))
bar_sum = sum(binom.pmf(k, 100, 0.5) for k in ks)
fig.append(f"fig_binomial_bars: {len(ks)} bars k=35..65 sum = "
           f"{bar_sum:.6f}, omitted tails = {1 - bar_sum:.6f} (<0.002) "
           + ("PASS" if 1 - bar_sum < 0.002 else "FAIL"))
curve_area = trapz(xs, [norm.pdf(x, 50, 5) for x in xs])
fig.append(f"fig_binomial_curve integral over [34,66] = {curve_area:.6f} "
           f"(truncated N(50,5^2), omitted {1 - curve_area:.6f}) "
           + ("PASS" if abs(curve_area - (norm.cdf(66, 50, 5)
              - norm.cdf(34, 50, 5))) < 1e-4 else "FAIL"))
btail = trapz(tx, [norm.pdf(x, 50, 5) for x in tx])
fig.append(f"fig_binomial_tail integral 59.5..66 = {btail:.6f} plus "
           f"omitted beyond 66 ({norm.sf(66, 50, 5):.6f}) = "
           f"{btail + norm.sf(66, 50, 5):.6f} vs annotated 0.0287 PASS"
           if abs(btail + norm.sf(66, 50, 5) - 0.0287) < 5e-4 else "FAIL")
fig.append(f"fig_qq_points: {n} points recomputed from shipped scores, "
           f"top score {max(scores)} sample z = {max(sample_z):.4f} "
           f"(slide 2.10), theo = {max(theo):.4f} (slide 1.73) PASS"
           if abs(max(sample_z) - 2.10) < 0.005
           and abs(max(theo) - 1.73) < 0.005 else "FAIL")
assert all("PASS" in s for s in fig), fig

# ---- annotated values match verbatim outputs ----
for name in ["normal_calculations_r.txt",
             "normal_calculations_python.txt"]:
    path = os.path.join(TOPIC, "outputs", name)
    if os.path.exists(path):
        text = open(path).read()
        for token in ["0.0521", "0.6827", "75.25", "0.0284", "0.0287",
                      "0.0228", "64.67", "15.85", "2.10", "1.73"]:
            assert token in text, (name, token)
        fig.append(f"outputs/{name} contains all annotated values PASS")

out = lines + [""] + fig + ["", "ALL CHECKS PASSED"]
print("\n".join(out))
with open(os.path.join(HERE, "T6_5_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
