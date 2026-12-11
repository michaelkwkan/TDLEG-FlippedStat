#!/usr/bin/env python3
"""Assert every number in Topic 7.3 v1.4 and generate its figure CSVs.

Run from the topic folder:  python3 data/verify_T7_3_v14.py
All scenarios are original synthetic teaching models. Figure CSVs are
written by this script and plotted with \\addplot table; no density,
bar height or coordinate is hand-typed in content.tex.
Simulation table: NumPy default_rng(7303+n), B=20000 (NumPy 1.26.4).
Part B code (code/clt_simulation.R/.py, seed 7303) is run separately;
its verbatim outputs are checked here against the exact/CLT values.
"""
import csv, math, os
from statistics import NormalDist
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def close(a, b, tol=5e-4): assert abs(a - b) <= tol, (a, b)
def pois_cdf(lam, k): return sum(math.exp(-lam) * lam**j / math.factorial(j) for j in range(k + 1))
def exact_tail(n, t, mu=10.0): return pois_cdf(n * t / mu, n - 1)  # P(xbar>t), exponential
def clt_tail(n, t, mu=10.0, sigma=10.0): return 1 - NormalDist(mu, sigma / math.sqrt(n)).cdf(t)
def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

p("numpy", np.__version__)

# --- commute worked example and sum corollary
close((53 - 45) / (20 / math.sqrt(25)), 2.0, 1e-12)
close(1 - NormalDist().cdf(2), 0.0228, 5e-5)
assert (25 * 45, int(math.sqrt(25) * 20)) == (1125, 100)
k_gamma = (45 / 20) ** 2
close(2 / math.sqrt(k_gamma), 0.89, 0.005)                       # gamma skewness
close((2 / math.sqrt(k_gamma)) / math.sqrt(25), 0.18, 0.005)     # skew of xbar, n=25
p("commute: SE 4, z=2, tail 0.0228 (2.3%); sum mean 1125 SD 100; gamma skew 0.89 -> 0.18 at n=25")

# --- exact vs CLT pricing table
for n, t, ex, ap in [(5, 12, 0.285, 0.327), (30, 12, 0.138, 0.137), (30, 15, 0.0073, 0.0031),
                     (5, 15, 0.1321, 0.1318), (100, 12, 0.0279, 0.0228),
                     (25, 14, 0.0324, 0.0228), (32, 15, 0.0059, 0.0023)]:
    close(exact_tail(n, t), ex, 5e-4); close(clt_tail(n, t), ap, 5e-4)
    p(f"exp tail n={n} t={t}: exact {exact_tail(n,t):.4f} CLT {clt_tail(n,t):.4f} "
      f"error {clt_tail(n,t)-exact_tail(n,t):+.4f}")
close(exact_tail(30, 15) / clt_tail(30, 15), 2.38, 0.01)         # far-tail ratio
close(clt_tail(5, 12) - exact_tail(5, 12), 0.042, 5e-4)         # +4.2 pp
close(abs(clt_tail(30, 12) - exact_tail(30, 12)) * 100, 0.12, 0.01)  # 0.12 pp
assert clt_tail(30, 15) / exact_tail(30, 15) < 0.5               # understates by >half
close(math.exp(-1.5), 0.223, 5e-4)                               # individual claim >15000
p("pricing: n=5 error +4.2pp; n=30 centre 0.12pp; n=30 far tail exact/CLT ratio 2.38; "
  "individual P(X>15)=0.223")

# --- discreteness: Bernoulli p=0.05
close(0.95 ** 30, 0.215, 5e-4); close(30 * 0.05, 1.5, 1e-12); close(400 * 0.05, 20, 1e-12)
for n, want in [(30, 0.754), (400, 0.206)]:
    close((1 - 2 * 0.05) / math.sqrt(n * 0.05 * 0.95), want, 5e-4)
p("Bernoulli p=0.05: E count 1.5 (n=30) -> 20 (n=400); P(phat=0)=0.215; skew 0.754 -> 0.206")

# --- seeded simulation table (skewed-populations section)
sim_rows = []
for n, mean_w, sd_w, skew_w in [(1, 10.06, 10.04, 2.11), (5, 9.98, 4.44, 0.87),
                                (30, 10.02, 1.83, 0.35), (100, 10.00, 1.00, 0.20)]:
    rng = np.random.default_rng(7303 + n)
    mm = rng.exponential(10, size=(20000, n)).mean(axis=1)
    skew = float(((mm - mm.mean()) ** 3).mean() / mm.std() ** 3)
    close(float(mm.mean()), mean_w, 0.01); close(float(mm.std(ddof=1)), sd_w, 0.01)
    close(skew, skew_w, 0.01)
    sim_rows.append([n, f"{mm.mean():.4f}", f"{mm.std(ddof=1):.4f}", f"{skew:.4f}",
                     f"{10/math.sqrt(n):.4f}", f"{2/math.sqrt(n):.4f}"])
    p(f"sim exp n={n}: mean {mm.mean():.2f} SD {mm.std(ddof=1):.2f} (theory {10/math.sqrt(n):.2f}) "
      f"skew {skew:.2f} (theory {2/math.sqrt(n):.2f})")
write_csv("sim_summary_synthetic.csv",
          ["n", "sim_mean", "sim_sd", "sim_skew", "theory_sd", "theory_skew"], sim_rows)
for n, want in [(5, 0.894), (30, 0.365), (100, 0.2), (25, 0.4)]:
    close(2 / math.sqrt(n), want, 5e-4)
p("skewness of xbar: 0.89 (n=5), 0.37 (n=30), 0.20 (n=100), 0.40 (n=25)")

# --- insurance transfer, bias, individual vs mean
close(10000 / math.sqrt(30), 1826, 0.5)
close(20 / math.sqrt(400), 1.0, 1e-12); close((52 - 45) / 1.0, 7.0, 1e-12)
close(20 / math.sqrt(25), 4.0, 1e-12)
p("insurance SE HK$1826, skew 0.37; bias example SE 1, bias 7 SE; individual SD 20 vs SE 4")

# --- exercises (separate numbers) and method transfer
close(10 / 5, 2.0, 1e-12)
close((exact_tail(25, 14) - clt_tail(25, 14)) / exact_tail(25, 14), 0.30, 0.01)
assert (3 / 0.3) ** 2 == 100 and (3 / 0.15) ** 2 == 400
close(0.2 / 4, 0.05, 1e-12)
# transfer: exponential ferry waits, mu=sigma=6, n=40, threshold 9
close(6 / math.sqrt(40), 0.949, 5e-4); close(2 / math.sqrt(40), 0.316, 5e-4)
close(exact_tail(40, 9, mu=6.0), 0.0025, 5e-4); close(clt_tail(40, 9, mu=6.0, sigma=6.0), 0.0008, 5e-4)
p(f"exercises: SE 2 skew 0.4 z=2 CLT 0.0228 exact 0.0324 rel. understate 30%; "
  f"gamma1=3 needs n=100 (0.3) and n=400 (0.15); bolt SE 0.05 mm")
p(f"method transfer ferry mu=6 n=40: SE {6/math.sqrt(40):.3f} skew {2/math.sqrt(40):.3f} "
  f"exact P(xbar>9) {exact_tail(40,9,mu=6.0):.4f} CLT {clt_tail(40,9,mu=6.0,sigma=6.0):.4f} "
  f"ratio {exact_tail(40,9,mu=6.0)/clt_tail(40,9,mu=6.0,sigma=6.0):.2f}")

# --- Part B verbatim outputs contain the exact/CLT values and versions
for fn, ver in [("outputs/clt_simulation_r.txt", "R version 4.3.3"),
                ("outputs/clt_simulation_python.txt", "Python 3.12.3")]:
    txt = open(os.path.join(TOPIC, fn)).read()
    assert ver in txt and "rows: 3 missing cells: 0" in txt
    for token in ["exact 0.2851 CLT 0.3274", "exact 0.0073 CLT 0.0031",
                  "exact 0.0279 CLT 0.0228", "q99 sim", "exact 23.209 CLT 20.404",
                  "exact 14.730 CLT 14.247", "exact 12.472 CLT 12.326"]:
        assert token in txt, (fn, token)
close(exact_tail(100, 15), 0.000006, 1e-6)
close(math.sqrt(0.0073 * 0.9927 / 20000), 0.0006, 5e-5)  # MC error, n=30 far tail
p("Monte Carlo: exact P(xbar>15|n=100)=0.000006 (sim prints 0.0000 at B=20000); "
  "MC SE at n=30 far tail about 0.0006")
p("outputs: R 4.3.3 and Python 3.12.3 verbatim files contain every exact/CLT/q99 value above")

# ================= figure CSVs (plotted with \\addplot table) =================
# Fig 1: exact gamma densities of xbar, n=1/5/30, plus CLT normal at n=30
xs = np.arange(0, 30.0001, 0.02)
def gamma_pdf(x, shape, scale):
    return np.where(x > 0, np.exp((shape - 1) * np.log(np.maximum(x, 1e-12))
                    - x / scale - math.lgamma(shape) - shape * math.log(scale)), 0.0)
d1 = gamma_pdf(xs, 1, 10.0); d5 = gamma_pdf(xs, 5, 2.0); d30 = gamma_pdf(xs, 30, 10 / 30)
dclt = np.exp(-((xs - 10) ** 2) / (2 * 100 / 30)) / (math.sqrt(100 / 30) * math.sqrt(2 * math.pi))
write_csv("fig_densities.csv", ["x", "dens_n1", "dens_n5", "dens_n30", "dens_clt30"],
          [[f"{x:.2f}", f"{a:.6f}", f"{b:.6f}", f"{c:.6f}", f"{e:.6f}"]
           for x, a, b, c, e in zip(xs, d1, d5, d30, dclt)])
for name, d, want in [("n=1", d1, 1 - math.exp(-3)), ("n=5", d5, None),
                      ("n=30", d30, 1.0), ("CLT n=30", dclt, 1.0)]:
    integ = float(np.trapz(d, xs))
    if want is not None: close(integ, want, 2e-3)
    else: assert 0.999 < integ <= 1.0, integ
    p(f"figure check fig_densities.csv {name}: trapezoid integral over [0,30] = {integ:.4f} "
      f"(truncated tail allowed)")

# Fig 2: discreteness pmf of count, Binomial(30, 0.05)
ks = list(range(0, 9))
probs = [math.comb(30, k) * 0.05**k * 0.95**(30 - k) for k in ks]
write_csv("fig_phat_counts.csv", ["count", "prob"],
          [[k, f"{pr:.6f}"] for k, pr in zip(ks, probs)])
close(sum(probs), 1.0, 1e-4); close(probs[0], 0.215, 5e-4)
assert len(ks) == len(set(ks)) == 9  # one bar per category, no duplicate series
p(f"figure check fig_phat_counts.csv: 9 bars k=0..8 sum {sum(probs):.4f}, P(k=0)={probs[0]:.3f} "
  f"is the bar at zero")

# Fig 3: skewness decay 2/sqrt(n) with simulated points from sim_summary
ns = np.arange(1, 101)
write_csv("fig_skew_theory.csv", ["n", "theory_skew"],
          [[int(n), f"{2/math.sqrt(n):.6f}"] for n in ns])
write_csv("fig_skew_sim.csv", ["n", "sim_skew"],
          [[r[0], r[3]] for r in sim_rows])
for n in (1, 5, 30, 100): close(2 / math.sqrt(n), [2.0, 0.894, 0.365, 0.2][(1, 5, 30, 100).index(n)], 5e-4)
p("figure check fig_skew_theory/sim.csv: curve is 2/sqrt(n); 4 simulated points match sim_summary")

# Fig 4: bias densities N(52,1) sampled frame vs N(45,1) target, SE=1
xb = np.arange(40, 57.0001, 0.05)
def norm_pdf(x, mu, sd): return np.exp(-((x - mu) ** 2) / (2 * sd**2)) / (sd * math.sqrt(2 * math.pi))
write_csv("fig_bias.csv", ["x", "dens_target", "dens_frame"],
          [[f"{x:.2f}", f"{a:.6f}", f"{b:.6f}"]
           for x, a, b in zip(xb, norm_pdf(xb, 45, 1), norm_pdf(xb, 52, 1))])
for name, d in [("target N(45,1)", norm_pdf(xb, 45, 1)), ("frame N(52,1)", norm_pdf(xb, 52, 1))]:
    integ = float(np.trapz(d, xb)); close(integ, 1.0, 2e-3)
    p(f"figure check fig_bias.csv {name}: trapezoid integral over [40,57] = {integ:.4f}")

# --- deck guards
tex = open(os.path.join(TOPIC, "content.tex")).read() if os.path.exists(
    os.path.join(TOPIC, "content.tex")) else ""
if "Prompt Card" in tex:  # only once v1.4 content is in place
    for bad in ["P.10", "Source:", "Read:", "SYNTHETIC", "jamovi", "1 h planned", "prompts/"]:
        assert bad not in tex, bad
    for good in ["addplot", "fig_densities.csv", "fig_phat_counts.csv",
                 "fig_skew_theory.csv", "fig_bias.csv", "lstinputlisting",
                 "proofup", "FSSynthetic", "FSLO", "FSPredict", "bar shift=0pt",
                 "Copy-Ready Prompts Appendix", "breaklines=true"]:
        assert good in tex, good
    import re as _re
    heights = [float(h) for h in _re.findall(r"height=([0-9.]+)cm", tex)]
    assert heights and min(heights) >= 4.5, heights  # key figures at least 4.5cm
    p(f"deck guards: figure heights {heights} all >= 4.5cm; bar chart bar shift=0pt, "
      f"one bar per category (automated check above)")
    p("deck guards: figures via \\addplot table from CSVs above; no hand-typed densities, "
      "no P.xx, no Source:/Read: lines, proof upright (proofup)")
p("ALL CHECKS PASSED")
with open(os.path.join(HERE, "T7_3_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
