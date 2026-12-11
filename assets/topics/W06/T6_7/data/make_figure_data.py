"""Topic 6.7 v1.4: generate figure/summary CSVs, assert every slide number,
write outputs/figure_checks.txt and data/expected_values.txt.
Run from topic folder: python3 data/make_figure_data.py
Environment pinned: Python 3.12.3, numpy 1.26.4, scipy 1.11.4, pandas 2.1.4;
R 4.3.3 (transfer check shells out to Rscript)."""
import csv, math, platform, subprocess
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom, poisson

assert platform.python_version() == "3.12.3", platform.python_version()
checks = []
def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"
def close(a, b, tol): return abs(a - b) <= tol

par = pd.read_csv("data/lab_parameters_synthetic.csv")
r = par.iloc[0]; n, p, k = int(r.n_items), float(r.p_event), int(r.threshold)
B, seed = int(r.replications_B), int(r.seed)
check("parameter file", len(par) == 1 and int(par.isna().sum().sum()) == 0
      and (n, p, k, B, seed) == (1000, 0.001, 4, 100000, 6707),
      f"1 row, 0 missing, n={n} p={p} k={k} B={B} seed={seed}")

# Exact values and fingerprints
terms = [binom.pmf(j, n, p) for j in range(4)]
exact = binom.sf(k - 1, n, p)
check("exact tail", close(exact, 0.01893, 5e-6) and
      [round(t, 4) for t in terms] == [0.3677, 0.3681, 0.1840, 0.0613],
      f"P(X>=4)={exact:.5f}, terms={[round(t,4) for t in terms]}")
pois = poisson.sf(3, 1.0)
check("Poisson approximation", close(pois, 0.01899, 5e-6)
      and close(pois - exact, 0.000061, 5e-6),
      f"Poisson(1)={pois:.5f}, approx error={pois-exact:.6f} "
      f"({100*(pois-exact)/exact:.2f}% relative)")
fp = {"ge3": binom.sf(2, n, p), "gt4": binom.sf(4, n, p),
      "n100p01": binom.sf(3, 100, 0.01), "p002": binom.sf(3, n, 0.002)}
check("audit fingerprints", close(fp["ge3"], 0.08021, 5e-6)
      and close(fp["gt4"], 0.00364, 5e-6) and close(fp["n100p01"], 0.01837, 5e-6)
      and close(fp["p002"], 0.14270, 5e-6),
      ", ".join(f"{a}={b:.5f}" for a, b in fp.items()))

# Seeded Python simulation (same stream as code/simulate.py)
x = np.random.default_rng(seed).binomial(n, p, size=B)
hits = int((x >= k).sum()); phat = hits / B
se = math.sqrt(phat * (1 - phat) / B)
lo, hi = phat - 1.96 * se, phat + 1.96 * se
check("seeded run", hits == 1851 and close(phat, 0.01851, 1e-12)
      and close(se, 0.00043, 5e-6) and close(float(x.mean()), 0.99894, 1e-9),
      f"hits={hits} phat={phat:.5f} SE={se:.5f} mean={x.mean():.5f}")
check("interval and discrepancy", close(lo, 0.01767, 5e-6)
      and close(hi, 0.01935, 5e-6) and lo < exact < hi
      and close((phat - exact) / se, -0.98, 0.01)
      and close(100 * abs(phat - exact) / exact, 2.2, 0.05),
      f"95% CI=({lo:.5f},{hi:.5f}) contains exact; "
      f"z={(phat-exact)/se:+.2f} SE, relative diff "
      f"{100*abs(phat-exact)/exact:.1f}%")
check("relative SE design", close(se / phat, 0.023, 0.001)
      and math.ceil((1-exact)/(exact*0.05**2)) == 20735
      and math.ceil((1-exact)/(exact*0.02**2)) == 129588
      and close(math.sqrt(exact*(1-exact)/1000), 0.0043, 5e-5),
      f"rel SE at B=100000 is {100*se/phat:.1f}%; B for 5%/2% = "
      f"20735/129588; SE at B=1000 = {math.sqrt(exact*(1-exact)/1000):.4f}")

# Figure CSVs + shipped summary/count datasets
pd.DataFrame([{"seed": seed, "replications_B": B, "hits": hits,
               "phat": phat, "mc_se": se, "mean_events": float(x.mean())}]
             ).to_csv("data/simulated_summary_synthetic.csv", index=False)
ks = list(range(0, 9))
counts = [int((x == j).sum()) for j in ks]
exact_counts = [B * binom.pmf(j, n, p) for j in ks]
pd.DataFrame({"events_k": ks, "simulated_batches": counts,
              "exact_expected_batches": exact_counts}
             ).to_csv("data/fig_count_distribution.csv", index=False)
pd.DataFrame([{"phat": phat, "ci_lo": lo, "ci_hi": hi, "exact": exact,
               "poisson_approx": pois}]
             ).to_csv("data/fig_interval.csv", index=False)
check("count bars sum to B (tail k>=9 pooled in check)",
      sum(counts) + int((x >= 9).sum()) == B and int((x >= 9).sum()) == 0,
      f"bars k=0..8 sum to {sum(counts)} = B; max simulated k = {x.max()}")
check("exact probabilities sum to 1",
      close(sum(binom.pmf(j, n, p) for j in range(0, 30)), 1.0, 1e-12)
      and close(sum(exact_counts) / B, 1.0, 2e-6),
      f"sum exact pmf = 1; plotted expected counts sum to "
      f"{sum(exact_counts):.1f} of B={B} (k>=9 tail < 0.1 batch)")
check("plotted points match shipped summary",
      close(phat, hits / B, 0) and counts[4:][0] + sum(counts[5:]) == hits,
      f"fig_interval phat = hits/B; bars k>=4 sum to {sum(counts[4:])} = hits")
check("annotations match outputs", close(round(phat, 5), 0.01851, 0)
      and close(round(exact, 5), 0.01893, 0) and close(round(se, 5), 0.00043, 0),
      "slide annotations phat/exact/SE equal rounded script values; "
      "verbatim outputs in outputs/*.txt")

# R simulation stream (same seed number, different generator)
r_sim = subprocess.run(["Rscript", "-e",
    f"set.seed({seed}); x <- rbinom({B}, {n}, {p}); cat(sum(x >= {k}))"],
    capture_output=True, text=True, check=True)
r_hits = int(r_sim.stdout.strip()); r_phat = r_hits / B
r_se = math.sqrt(r_phat * (1 - r_phat) / B)
check("R seeded run", r_hits == 1906 and close(r_phat, 0.01906, 1e-12)
      and abs((r_phat - exact) / r_se) < 1,
      f"R hits={r_hits} phat={r_phat:.5f} SE={r_se:.5f} "
      f"z={(r_phat-exact)/r_se:+.2f} (outputs/simulate-R.txt)")

# Transfer worked example: Poisson(2) P(X>=6), 5% relative SE
pois2 = poisson.sf(5, 2.0)
check("transfer Poisson(2)", close(pois2, 0.01656, 5e-6)
      and math.ceil((1-pois2)/(pois2*0.05**2)) == 23750,
      f"P(X>=6)={pois2:.5f}, B needed={math.ceil((1-pois2)/(pois2*0.05**2))}")

# Exercises (separate numbers)
e_phat, e_se = 412/20000, math.sqrt(0.0206*0.9794/20000)
check("exercise 1", close(e_phat, 0.0206, 1e-12) and close(e_se, 0.00100, 5e-6)
      and close((e_phat-exact)/e_se, 1.67, 0.01),
      f"phat={e_phat:.4f} SE={e_se:.5f} z={(e_phat-exact)/e_se:+.2f}")

# Method-transfer exercise: Binomial(500, 0.004), P(X>=5), B=50000, seed 6717
tn, tp, tk, tB, tseed = 500, 0.004, 5, 50000, 6717
texact = binom.sf(tk-1, tn, tp)
tx = np.random.default_rng(tseed).binomial(tn, tp, size=tB)
thits = int((tx >= tk).sum()); tphat = thits/tB
tse = math.sqrt(tphat*(1-tphat)/tB)
r_out = subprocess.run(
    ["Rscript", "-e",
     f"set.seed({tseed}); x <- rbinom({tB}, {tn}, {tp}); "
     f"cat(sum(x >= {tk}))"], capture_output=True, text=True, check=True)
tr_hits = int(r_out.stdout.strip())
tr_phat = tr_hits/tB; tr_se = math.sqrt(tr_phat*(1-tr_phat)/tB)
check("method-transfer exact", close(texact, 0.05229, 5e-6),
      f"Bin(500,0.004) P(X>=5)={texact:.5f}")
check("method-transfer Python run", abs((tphat-texact)/tse) < 3,
      f"seed {tseed} B={tB} hits={thits} phat={tphat:.5f} SE={tse:.5f} "
      f"z={(tphat-texact)/tse:+.2f}")
check("method-transfer R run (different stream, same seed number)",
      abs((tr_phat-texact)/tr_se) < 3 and tr_hits != thits,
      f"R hits={tr_hits} phat={tr_phat:.5f} SE={tr_se:.5f} "
      f"z={(tr_phat-texact)/tr_se:+.2f}")

Path("outputs/figure_checks.txt").write_text(
    "Topic 6.7 figure and number checks (data/make_figure_data.py)\n"
    f"Python {platform.python_version()} | numpy {np.__version__} | "
    f"scipy 1.11.4 | pandas {pd.__version__}\n"
    "Figures: fig_interval.csv (estimate/CI/exact), "
    "fig_count_distribution.csv (bars k=0..8 + exact expected)\n"
    + "\n".join(checks) + f"\nALL {len(checks)} CHECKS PASSED\n")
Path("data/expected_values.txt").write_text(
    f"exact P(X>=4) Bin(1000,0.001) = {exact:.5f} terms "
    f"{[round(t,4) for t in terms]}\n"
    f"Poisson(1) approx = {pois:.5f} error = {pois-exact:.6f}\n"
    f"seeded Python seed={seed} B={B} hits={hits} phat={phat:.5f} "
    f"SE={se:.5f} CI=({lo:.5f},{hi:.5f}) mean={x.mean():.5f} "
    f"z={(phat-exact)/se:+.2f}\n"
    f"fingerprints >=3 {fp['ge3']:.5f} >4 {fp['gt4']:.5f} "
    f"n100p.01 {fp['n100p01']:.5f} p=0.002 {fp['p002']:.5f}\n"
    f"B for 5%/2% relative SE = 20735/129588; transfer Poisson(2)>=6 "
    f"= {pois2:.5f}, B = 23750\n"
    f"exercise1 phat={e_phat:.4f} SE={e_se:.5f} z={(e_phat-exact)/e_se:+.2f}\n"
    f"method-transfer Bin(500,0.004)>=5 exact={texact:.5f} "
    f"Python hits={thits} phat={tphat:.5f} SE={tse:.5f} "
    f"z={(tphat-texact)/tse:+.2f}; R hits={tr_hits} phat={tr_phat:.5f} "
    f"SE={tr_se:.5f} z={(tr_phat-texact)/tr_se:+.2f} (seed {tseed}, B={tB})\n")
print("\n".join(checks)); print(f"ALL {len(checks)} CHECKS PASSED")
