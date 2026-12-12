#!/usr/bin/env python3
"""Verify T7_3_clt v5 values against Topic 7.3 deck.

Deck scheme (F2, F4, F9, F21): individual service times are iid exponential
with mu = sigma = 10 minutes (synthetic model). Each sample is n independent
draws from that model (reset every sample; no finite-population replacement
question arises). Exact distribution of x-bar is Gamma(shape=n, scale=mu/n).
Simulation: B=20,000 samples at each n (deck F21), seed 7303 (deck prompt
F29-F30), numpy default_rng. Bias example F46-F47; far-tail pricing F12-F13.
Harder variant (skewness 0.1 target) is posed only and NOT computed here.
"""
import json, math, pathlib
import numpy as np
from scipy import stats

V = pathlib.Path(__file__).resolve().parent.parent
mu = sigma = 10.0
SEED = 7303
B = 20000
rng = np.random.default_rng(SEED)

xs = [round(0.25 * i, 2) for i in range(0, 121)]  # 0..30 minutes

def gamma_pdf_xbar(x, n):
    return float(stats.gamma.pdf(x, a=n, scale=mu / n))

# --- seeded simulation, deck scheme ---
sim = {}
hist = {}
rain_n5 = None
exemplars = None
dots_n1 = None
for n in (1, 5, 30, 100):
    draws = rng.exponential(scale=mu, size=(B, n))
    means = draws.mean(axis=1)
    m = float(means.mean()); sd = float(means.std(ddof=1))
    skew = float(((means - m) ** 3).mean() / ((means - m) ** 2).mean() ** 1.5)
    sim[str(n)] = {"mean": round(m, 4), "sd": round(sd, 4), "skew": round(skew, 4)}
    counts, edges = np.histogram(means, bins=np.arange(0, 31, 1.0))
    hist[str(n)] = [round(float(c / (B * 1.0)), 5) for c in counts]  # density, bin width 1
    if n == 1:
        dots_n1 = [round(float(x), 3) for x in means[:240] if x <= 30]
    if n == 5:
        rain_n5 = [round(float(x), 3) for x in means[:600]]
        exemplars = [
            {"jobs": [round(float(x), 2) for x in draws[i]],
             "mean": round(float(means[i]), 3)}
            for i in range(4)
        ]

vals = {
    "mu": mu, "sigma": sigma, "xs": xs,
    "dens_n1": [gamma_pdf_xbar(x, 1) for x in xs],
    "dens_n5": [gamma_pdf_xbar(x, 5) for x in xs],
    "dens_n30": [gamma_pdf_xbar(x, 30) for x in xs],
    "dens_n100": [gamma_pdf_xbar(x, 100) for x in xs],
    "dens_clt30": [float(stats.norm.pdf(x, mu, sigma / math.sqrt(30))) for x in xs],
    "sd": {str(n): sigma / math.sqrt(n) for n in (1, 5, 30, 100)},
    "skew": {str(n): 2 / math.sqrt(n) for n in (1, 5, 30, 100)},
    "sim": sim, "hist": hist, "hist_edges": list(range(0, 31)),
    "rain_n5": rain_n5, "exemplar_quintets": exemplars, "sim_n1_dots": dots_n1,
    "tail15": {
        "n": 30, "threshold": 15,
        "exact": float(stats.gamma.sf(15, a=30, scale=mu / 30)),
        "clt": float(stats.norm.sf(15, mu, sigma / math.sqrt(30))),
    },
    "bias": {"target": 45, "frame": 52, "sigma": 20, "n": 400,
             "se": 20 / math.sqrt(400), "bias_se": (52 - 45) / (20 / math.sqrt(400))},
    "bias_xs": [round(40 + 0.17 * i, 3) for i in range(101)],
    "seed": SEED, "B": B,
    "scheme": "iid exponential(mu=10) draws, independent samples reset each time; exact gamma densities",
    "source": "deck F2,F4-F5,F9-F10,F12-F14,F21,F23,F25,F45-F48,F51; seed 7303 from deck prompt",
}
vals["bias_curves"] = {
    "target": [float(stats.norm.pdf(x, 45, 1)) for x in vals["bias_xs"]],
    "frame": [float(stats.norm.pdf(x, 52, 1)) for x in vals["bias_xs"]],
}
vals["tail15"]["ratio"] = vals["tail15"]["exact"] / vals["tail15"]["clt"]

# --- cross-checks against deck expected values ---
assert abs(vals["sd"]["5"] - 4.47) < 0.01 and abs(vals["sd"]["30"] - 1.83) < 0.01
assert abs(vals["sd"]["100"] - 1.00) < 1e-9
assert abs(vals["skew"]["5"] - 0.89) < 0.01 and abs(vals["skew"]["30"] - 0.37) < 0.01
assert abs(vals["skew"]["100"] - 0.20) < 1e-9
assert abs(vals["tail15"]["exact"] - 0.0073) < 5e-5, vals["tail15"]
assert abs(vals["tail15"]["clt"] - 0.0031) < 5e-5, vals["tail15"]
assert abs(vals["tail15"]["ratio"] - 2.38) < 0.05
assert vals["bias"]["se"] == 1 and vals["bias"]["bias_se"] == 7
for k in ("dens_n5", "dens_n30", "dens_n100", "dens_clt30"):
    integ = sum(vals[k]) * 0.25
    assert abs(integ - 1) < 0.01, (k, integ)
# simulation tracks theory within Monte Carlo error (deck F21-F22 standard)
for n in (1, 5, 30, 100):
    s = sim[str(n)]
    assert abs(s["mean"] - mu) < 0.35, (n, s)
    assert abs(s["sd"] - vals["sd"][str(n)]) < 0.35, (n, s)
    assert abs(s["skew"] - vals["skew"][str(n)]) < 0.25, (n, s)
for q in exemplars:
    assert abs(sum(q["jobs"]) / 5 - q["mean"]) < 0.02, q
assert len(rain_n5) == 600 and all(0 < x < 30 for x in rain_n5)

(V / "values.json").write_text(json.dumps(vals, indent=1))
print("T7_3 verify PASS: sim", sim)
print("tail15 exact/clt/ratio", round(vals["tail15"]["exact"], 4),
      round(vals["tail15"]["clt"], 4), round(vals["tail15"]["ratio"], 2),
      "| bias SE", vals["bias"]["se"], "bias_se", vals["bias"]["bias_se"],
      "| exemplars", [q["mean"] for q in exemplars])
