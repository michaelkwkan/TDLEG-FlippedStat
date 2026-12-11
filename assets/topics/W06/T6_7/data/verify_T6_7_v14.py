"""Topic 6.7 v1.4 verification: assert every number shown in content.tex.

Run from the topic folder:
    python3 data/verify_T6_7_v14.py

Unlike data/make_figure_data.py (which regenerates the figure CSVs,
expected values and figure_checks.txt, and shells out to Rscript), this
script is read-only: it recomputes each slide number from first
principles, replays the seeded Python streams, checks the shipped CSVs
and verbatim outputs against the recomputation, and asserts that the
rounded values as printed actually occur in content.tex, so a slide edit
that drifts from the arithmetic fails here.  R-stream hits (1906 for the
lab, 2580 for the method transfer) cannot be replayed in Python, so they
are asserted against the shipped verbatim R outputs and for internal
consistency (phat, SE, discrepancy in SE units); make_figure_data.py
replays them with Rscript.

Environment pinned: Python 3.12.3, numpy 1.26.4 (the seeded hits depend
on the numpy PCG64 stream; a different numpy that changes the stream
should fail loudly here, not silently).
"""
import csv
import math
import platform
from pathlib import Path

import numpy as np

assert platform.python_version() == "3.12.3", platform.python_version()
assert np.__version__ == "1.26.4", np.__version()

TOPIC = Path(__file__).resolve().parent.parent
TEX = (TOPIC / "content.tex").read_text()

checks = []


def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def close(a, b, tol):
    return abs(a - b) <= tol


def on_slide(*strings):
    """Every printed form must occur verbatim in content.tex."""
    missing = [s for s in strings if s not in TEX]
    return not missing, missing


def binom_pmf(k, n, p):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def binom_sf(k, n, p):  # P(X >= k)
    return 1.0 - sum(binom_pmf(j, n, p) for j in range(k))


def poisson_sf(k, lam):  # P(X >= k)
    return 1.0 - sum(math.exp(-lam) * lam ** j / math.factorial(j)
                     for j in range(k))


def mc_se(phat, B):
    return math.sqrt(phat * (1 - phat) / B)


# ---------------------------------------------------------------- lab model
with open(TOPIC / "data/lab_parameters_synthetic.csv", newline="") as f:
    rows = list(csv.DictReader(f))
r = rows[0]
n, p, k = int(r["n_items"]), float(r["p_event"]), int(r["threshold"])
B, seed = int(r["replications_B"]), int(r["seed"])
check("parameter file", len(rows) == 1
      and (n, p, k, B, seed) == (1000, 0.001, 4, 100000, 6707)
      and all(v != "" for v in r.values()),
      f"1 row, 0 missing, n={n} p={p} k={k} B={B} seed={seed}")

terms = [binom_pmf(j, n, p) for j in range(4)]
exact = binom_sf(k, n, p)
ok, miss = on_slide("0.3677", "0.3681", "0.1840", "0.0613",
                    "0.98107", "0.01893")
check("exact tail and terms",
      [round(t, 4) for t in terms] == [0.3677, 0.3681, 0.1840, 0.0613]
      and close(sum(terms), 0.98107, 5e-6)
      and close(exact, 0.01893, 5e-6) and ok,
      f"P(X>=4)={exact:.5f}, terms={[round(t, 4) for t in terms]}, "
      f"sum={sum(terms):.5f}; missing on slide: {miss}")
check("model mean", n * p == 1.0, "E[X] = np = 1")

pois = poisson_sf(4, 1.0)
ok, miss = on_slide("0.01899", "0.000061", "0.32\\%")
check("Poisson approximation",
      close(pois, 0.01899, 5e-6) and close(pois - exact, 0.000061, 5e-6)
      and close(100 * (pois - exact) / exact, 0.32, 0.005) and ok,
      f"Poisson(1)={pois:.5f}, error={pois - exact:.6f} "
      f"({100 * (pois - exact) / exact:.2f}% relative); missing: {miss}")

# ------------------------------------------------------- audit fingerprints
fp = {">=3": binom_sf(3, n, p), ">4": binom_sf(5, n, p),
      "n=100,p=0.01": binom_sf(4, 100, 0.01),
      "p=0.002": binom_sf(4, n, 0.002)}
ok, miss = on_slide("0.08021", "0.00364", "0.01837", "0.14270")
check("audit fingerprints",
      close(fp[">=3"], 0.08021, 5e-6) and close(fp[">4"], 0.00364, 5e-6)
      and close(fp["n=100,p=0.01"], 0.01837, 5e-6)
      and close(fp["p=0.002"], 0.14270, 5e-6) and ok,
      ", ".join(f"{a}={b:.5f}" for a, b in fp.items())
      + f"; missing: {miss}")
check("wrong-model row keeps the mean; wrong p is >7x",
      100 * 0.01 == n * p and fp["p=0.002"] / exact > 7,
      f"100*0.01 = 1000*0.001 = 1; 0.14270/0.01893 = "
      f"{fp['p=0.002'] / exact:.2f} > 7")

se_b1000 = math.sqrt(exact * (1 - exact) / 1000)
ok, miss = on_slide("0.0043", "23\\%", "18.9")
check("B=1000 is too coarse (fingerprint row and flawed output)",
      close(se_b1000, 0.0043, 5e-5)
      and close(se_b1000 / exact, 0.23, 0.005)
      and close(1000 * exact, 18.9, 0.05) and ok,
      f"SE(B=1000)={se_b1000:.4f}, relative {100 * se_b1000 / exact:.1f}%, "
      f"expected hits={1000 * exact:.1f}; missing: {miss}")
check("flawed-output estimate as a percentage",
      close(0.019 * 100, 1.9, 1e-12) and "1.9\\%" in TEX,
      "phat=0.019 is 1.9%, and the invented 2% threshold is not in the model")

# ------------------------------------------------------------- seeded runs
x = np.random.default_rng(seed).binomial(n, p, size=B)
hits = int((x >= k).sum())
phat, se = hits / B, mc_se(hits / B, B)
lo, hi = phat - 1.96 * se, phat + 1.96 * se
z = (phat - exact) / se
ok, miss = on_slide("1851", "0.01851", "0.00043", "0.99894",
                    "0.01767", "0.01935", "-0.00042", "-0.98",
                    "2.2\\%", "2.3\\%", "1.85\\%")
check("seeded Python run (seed 6707, B=100000)",
      hits == 1851 and close(phat, 0.01851, 1e-12)
      and close(se, 0.00043, 5e-6) and close(float(x.mean()), 0.99894, 1e-9)
      and close(lo, 0.01767, 5e-6) and close(hi, 0.01935, 5e-6)
      and lo < exact < hi and lo < pois < hi
      and close(phat - exact, -0.00042, 5e-6) and close(z, -0.98, 0.01)
      and close(100 * abs(phat - exact) / exact, 2.2, 0.05)
      and close(100 * se / phat, 2.3, 0.05) and ok,
      f"hits={hits} phat={phat:.5f} SE={se:.5f} mean={x.mean():.5f} "
      f"CI=({lo:.5f},{hi:.5f}) z={z:+.2f}; missing: {miss}")
# "Roughly a third of honest reruns land at least this far" (normal approx).
third = 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))
check("roughly-a-third claim", close(third, 1 / 3, 0.02),
      f"2(1-Phi(|z|)) = {third:.3f} at |z|={abs(z):.2f}")

b5 = math.ceil((1 - exact) / (exact * 0.05 ** 2))
b2 = math.ceil((1 - exact) / (exact * 0.02 ** 2))
ok, miss = on_slide("20{,}735", "129{,}588")
check("B for 5% / 2% relative SE", (b5, b2) == (20735, 129588) and ok,
      f"B(5%)={b5}, B(2%)={b2}; missing: {miss}")

# R stream: asserted against the shipped verbatim output + consistency.
r_out = (TOPIC / "outputs/simulate-R.txt").read_text()
r_hits, r_phat = 1906, 1906 / B
r_se = mc_se(r_phat, B)
r_lo, r_hi = r_phat - 1.96 * r_se, r_phat + 1.96 * r_se
ok, miss = on_slide("1906", "0.01906")
check("seeded R run (verbatim output, SE-unit agreement)",
      "hits=1906" in r_out and "phat=0.01906" in r_out
      and "mean events per batch = 1.00401" in r_out
      and "(0.01821, 0.01991)" in r_out
      and close(r_se, 0.00043, 5e-6)
      and close(r_lo, 0.01821, 5e-6) and close(r_hi, 0.01991, 5e-6)
      and abs((r_phat - exact) / r_se) < 1 and ok,
      f"R hits={r_hits} phat={r_phat:.5f} SE={r_se:.5f} "
      f"z={(r_phat - exact) / r_se:+.2f}; missing: {miss}")

# ---------------------------------------------------------- shipped files
with open(TOPIC / "data/simulated_summary_synthetic.csv", newline="") as f:
    srow = list(csv.DictReader(f))[0]
check("shipped simulated summary matches replay",
      int(srow["seed"]) == seed and int(srow["replications_B"]) == B
      and int(srow["hits"]) == hits
      and close(float(srow["phat"]), phat, 1e-12)
      and close(float(srow["mc_se"]), se, 1e-12)
      and close(float(srow["mean_events"]), float(x.mean()), 1e-12),
      f"summary row = seed {seed}, B {B}, hits {hits}, phat {phat:.5f}")

with open(TOPIC / "data/fig_count_distribution.csv", newline="") as f:
    bars = list(csv.DictReader(f))
counts = [int((x == j).sum()) for j in range(9)]
check("figure bars k=0..8 match replay and sum to B",
      [int(b["simulated_batches"]) for b in bars] == counts
      and sum(counts) == B and int(x.max()) == 8
      and sum(counts[4:]) == hits
      and all(close(float(b["exact_expected_batches"]),
                    B * binom_pmf(j, n, p), 1e-6)
              for j, b in enumerate(bars)),
      f"bars={counts}, k>=4 sum={sum(counts[4:])}=hits")

with open(TOPIC / "data/fig_interval.csv", newline="") as f:
    irow = list(csv.DictReader(f))[0]
check("figure interval row matches recomputation",
      close(float(irow["phat"]), phat, 1e-12)
      and close(float(irow["ci_lo"]), lo, 1e-12)
      and close(float(irow["ci_hi"]), hi, 1e-12)
      and close(float(irow["exact"]), exact, 1e-12)
      and close(float(irow["poisson_approx"]), pois, 1e-12),
      f"phat={phat:.5f} CI=({lo:.5f},{hi:.5f}) exact={exact:.5f}")

for name in ("compare-python.txt", "compare-R.txt"):
    out = (TOPIC / "outputs" / name).read_text()
    check(f"verbatim output {name}",
          "0.01893" in out and "0.01899" in out,
          "exact/Poisson values present as printed on the slides")
py_out = (TOPIC / "outputs/simulate-python.txt").read_text()
check("verbatim Python output numbers",
      "hits=1851" in py_out and "phat=0.01851" in py_out
      and "MC_SE=0.00043" in py_out and "0.99894" in py_out
      and "(0.01767, 0.01935)" in py_out,
      "hits/phat/SE/mean/interval as shown on the slides")

# ---------------------------------------------------------------- transfer
pois2 = poisson_sf(6, 2.0)
b_need = math.ceil((1 - pois2) / (pois2 * 0.05 ** 2))
ok, miss = on_slide("0.01656", "0.0166", "23{,}750", "25{,}000")
check("transfer Poisson(2) design",
      close(pois2, 0.01656, 5e-6) and close(pois2, 0.0166, 5e-5)
      and b_need == 23750 and 25000 >= b_need and ok,
      f"P(X>=6)={pois2:.5f}, B needed={b_need}, rounded up to 25000; "
      f"missing: {miss}")

# --------------------------------------------------------------- exercises
e_phat = 412 / 20000
e_se = mc_se(e_phat, 20000)
e_z = (e_phat - exact) / e_se
ok, miss = on_slide("412", "0.0206", "0.00100", "+1.67", "0.0184")
check("exercise 1 (classmate run) and exercise 2 fingerprint",
      close(e_phat, 0.0206, 1e-12) and close(e_se, 0.00100, 5e-6)
      and close(e_z, 1.67, 0.01)
      and close(fp["n=100,p=0.01"], 0.0184, 5e-5) and ok,
      f"phat={e_phat:.4f} SE={e_se:.5f} z={e_z:+.2f}; "
      f"wrong-model exact 0.01837 rounds to the quoted 0.0184; "
      f"missing: {miss}")

tn, tp, tk, tB, tseed = 500, 0.004, 5, 50000, 6717
t_exact = binom_sf(tk, tn, tp)
tx = np.random.default_rng(tseed).binomial(tn, tp, size=tB)
t_hits = int((tx >= tk).sum())
t_phat, t_se = t_hits / tB, mc_se(t_hits / tB, tB)
t_z = (t_phat - t_exact) / t_se
tr_hits, tr_phat = 2580, 2580 / tB
tr_se = mc_se(tr_phat, tB)
tr_z = (tr_phat - t_exact) / tr_se
ok, miss = on_slide("0.05229", "2608", "0.05216", "2580", "0.05160",
                    "0.00099", "-0.13", "-0.70")
check("method-transfer exercise (Binomial(500,0.004), seed 6717)",
      close(t_exact, 0.05229, 5e-6) and t_hits == 2608
      and close(t_phat, 0.05216, 1e-12) and close(t_se, 0.00099, 5e-6)
      and close(t_z, -0.13, 0.01)
      and close(tr_phat, 0.05160, 1e-12) and close(tr_se, 0.00099, 5e-6)
      and close(tr_z, -0.70, 0.01) and tr_hits != t_hits
      and abs(t_z) < 1 and abs(tr_z) < 1 and ok,
      f"exact={t_exact:.5f}; Python hits={t_hits} z={t_z:+.2f}; "
      f"R hits={tr_hits} z={tr_z:+.2f} (R stream asserted from the "
      f"shipped answer, replayed by make_figure_data.py); missing: {miss}")

# Printed versions on the slides are the pinned environment.
ok, miss = on_slide("3.12.3", "1.26.4", "2.1.4", "4.3.3")
check("versions printed on slides", ok,
      f"Python 3.12.3 / numpy 1.26.4 / pandas 2.1.4 / R 4.3.3; "
      f"missing: {miss}")

print("\n".join(checks))
print(f"ALL {len(checks)} CHECKS PASSED")
