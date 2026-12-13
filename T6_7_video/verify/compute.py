#!/usr/bin/env python3
"""Recompute every number shown in T6_7_video from deck 6.7 inputs.
Asserts against shipped synthetic CSVs, figure CSVs, expected-values
file and verbatim R/Python outputs (read-only; deck verify not run).
Gated exercise answers F64-F68 NOT used; B17 at-least-five variant is
an unanswered EXTENSION and is deliberately not computed here."""
import csv, json, math, pathlib
from math import comb, exp, factorial, sqrt
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W06/T6_7"
VDIR = pathlib.Path(__file__).resolve().parent.parent

def se(p, B): return sqrt(p * (1 - p) / B)
def binom_pmf(k, n, p): return comb(n, k) * p**k * (1 - p)**(n - k)
def binom_tail(k, n, p): return 1 - sum(binom_pmf(j, n, p) for j in range(k))

# --- synthetic parameters from shipped CSV ---
par = list(csv.DictReader(open(DECK / "data/lab_parameters_synthetic.csv")))
assert len(par) == 1
r = par[0]
n, p, k = int(r["n_items"]), float(r["p_event"]), int(r["threshold"])
B, seed = int(r["replications_B"]), int(r["seed"])
assert (n, p, k, B, seed) == (1000, 0.001, 4, 100000, 6707)
assert n * p == 1.0  # mean events per batch

# --- exact referee + terms ---
terms = [binom_pmf(j, n, p) for j in range(4)]
assert [round(t, 4) for t in terms] == [0.3677, 0.3681, 0.1840, 0.0613]
exact = binom_tail(4, n, p)
assert round(exact, 5) == 0.01893
assert abs(sum(terms) + exact - 1) < 1e-12  # weighted-area: bars + tail = 1
# Poisson(1) approximation, error kept separate from Monte Carlo error
pois = 1 - sum(exp(-1) / factorial(j) for j in range(4))
assert round(pois, 5) == 0.01899
assert round(pois - exact, 6) == 0.000061
assert round((pois - exact) / exact * 100, 2) == 0.32

# --- fingerprints of wrong code ---
assert round(binom_tail(3, n, p), 5) == 0.08021          # >=3 off by one
assert round(binom_tail(5, n, p), 5) == 0.00364          # >4 strict
wrong = binom_tail(4, 100, 0.01)                          # same mean trap
assert 100 * 0.01 == n * p == 1.0
assert round(wrong, 5) == 0.01837
assert abs(wrong - exact) < 0.001  # close enough to look like success
# coarse B fingerprint / flawed hook precision
assert round(se(exact, 1000), 4) == 0.0043
assert round(se(exact, 1000) / exact * 100) == 23
assert abs(1000 * exact - 18.9) < 0.05  # expected hits at B=1000

# --- design: relative SE at chosen B, B for targets ---
assert round(se(exact, B) / exact * 100, 1) == 2.3
for rel, need in [(0.05, 20735), (0.02, 129588)]:
    assert math.ceil((1 - exact) / (exact * rel**2)) == need

# --- seeded Python run: shipped summary + figure CSVs ---
summ = list(csv.DictReader(open(DECK / "data/simulated_summary_synthetic.csv")))
assert len(summ) == 1
s = summ[0]
hits = int(s["hits"]); phat = float(s["phat"]); mc_se = float(s["mc_se"])
mean_ev = float(s["mean_events"])
assert (int(s["seed"]), int(s["replications_B"])) == (6707, 100000)
assert hits == 1851 and phat == hits / B == 0.01851
assert abs(mc_se - se(phat, B)) < 1e-12 and round(mc_se, 5) == 0.00043
assert mean_ev == 0.99894
lo, hi = phat - 1.96 * mc_se, phat + 1.96 * mc_se
assert (round(lo, 5), round(hi, 5)) == (0.01767, 0.01935)
assert lo < exact < hi and lo < pois < hi  # Poisson inside, still approx
z = (phat - exact) / mc_se
assert round(phat - exact, 5) == -0.00042 and round(z, 2) == -0.98
assert round(abs(phat - exact) / exact * 100, 1) == 2.2
# roughly a third of honest reruns land at least this far (normal approx)
assert abs(2 * (1 - 0.5 * (1 + math.erf(abs(z) / sqrt(2)))) - 0.33) < 0.01
fig = list(csv.DictReader(open(DECK / "data/fig_interval.csv")))[0]
assert abs(float(fig["phat"]) - phat) < 1e-12
assert abs(float(fig["ci_lo"]) - lo) < 1e-9 and abs(float(fig["ci_hi"]) - hi) < 1e-9
assert abs(float(fig["exact"]) - exact) < 1e-9
assert abs(float(fig["poisson_approx"]) - pois) < 1e-9

# fresh reproduction of the seeded stream (numpy PCG64, deck scheme)
try:
    import numpy as np
    rng = np.random.default_rng(6707)
    x = rng.binomial(1000, 0.001, size=100000)
    assert int((x >= 4).sum()) == 1851
    assert abs(float(x.mean()) - 0.99894) < 1e-12
    fresh = True
except ImportError:
    fresh = False

# --- whole distribution: true-height bars, weighted area ---
dist = list(csv.DictReader(open(DECK / "data/fig_count_distribution.csv")))
counts = {int(d["events_k"]): int(d["simulated_batches"]) for d in dist}
expected = {int(d["events_k"]): float(d["exact_expected_batches"]) for d in dist}
assert sum(counts.values()) == B
assert sum(c for kk, c in counts.items() if kk >= 4) == hits
assert abs(sum(c / B for c in counts.values()) - 1) < 1e-12
assert abs(sum(c / B for kk, c in counts.items() if kk >= 4) - phat) < 1e-12
for kk in counts:
    assert abs(expected[kk] - B * binom_pmf(kk, n, p)) < 1e-6

# --- R run: same seed number, different stream ---
r_hits, r_phat = 1906, 0.01906
assert r_phat == r_hits / B and round(se(r_phat, B), 5) == 0.00043
assert round((r_phat - exact) / se(r_phat, B), 2) == 0.31
assert abs(r_phat - phat) < 2 * mc_se  # agreement judged in SE units

# --- scope: wrong p defeats large B ---
assert round(binom_tail(4, n, 0.002), 5) == 0.14270
assert binom_tail(4, n, 0.002) / exact > 7

# --- verbatim outputs + expected values (read-only assertions) ---
py = (DECK / "outputs/simulate-python.txt").read_text()
rr = (DECK / "outputs/simulate-R.txt").read_text()
cp = (DECK / "outputs/compare-python.txt").read_text()
cr = (DECK / "outputs/compare-R.txt").read_text()
for s_ in ("seed=6707 B=100000 hits=1851 phat=0.01851 MC_SE=0.00043",
           "mean events per batch = 0.99894",
           "approx 95% interval = (0.01767, 0.01935)"):
    assert s_ in py, s_
for s_ in ("seed=6707 B=100000 hits=1906 phat=0.01906 MC_SE=0.00043",
           "mean events per batch = 1.00401"):
    assert s_ in rr, s_
for txt in (cp, cr):
    for s_ in ("exact P(X>=4) = 0.01893 | Poisson approx = 0.01899",
               "discrepancy = -0.98 SE units",
               "B for 5% relative SE = 20735",
               "B for 2% relative SE = 129588"):
        assert s_ in txt, s_
exp_txt = (DECK / "data/expected_values.txt").read_text()
for s_ in ("exact P(X>=4) Bin(1000,0.001) = 0.01893", "hits=1851"):
    assert s_ in exp_txt, s_

values = {
    "model": {"n": n, "p": p, "k": k, "B": B, "seed": seed, "mean": 1.0,
              "exact": round(exact, 6),
              "terms": [round(t, 6) for t in terms],
              "poisson": round(pois, 6), "poisson_error": round(pois - exact, 6)},
    "fingerprints": {"ge3": round(binom_tail(3, n, p), 5),
                     "gt4": round(binom_tail(5, n, p), 5),
                     "n100_p01": round(wrong, 5),
                     "coarse_B": 1000, "coarse_se": round(se(exact, 1000), 6),
                     "coarse_rel_pct": 23, "expected_hits_1000": round(1000 * exact, 2)},
    "design": {"rel_se_pct": 2.3, "B_5pct": 20735, "B_2pct": 129588},
    "run": {"hits": hits, "phat": phat, "se": round(mc_se, 6),
            "ci": [round(lo, 5), round(hi, 5)], "mean_events": mean_ev,
            "z": round(z, 2), "rel_diff_pct": 2.2, "fresh_reproduced": fresh,
            "counts": {str(kk): c for kk, c in counts.items()},
            "expected_counts": {str(kk): round(v, 1) for kk, v in expected.items()}},
    "r_run": {"hits": r_hits, "phat": r_phat, "se": 0.00043, "z": 0.31},
    "scope": {"wrong_p": 0.002, "wrong_p_exact": round(binom_tail(4, n, 0.002), 5)},
    "output_lines": ["seed=6707 B=100000 hits=1851 phat=0.01851 MC_SE=0.00043",
                     "seed=6707 B=100000 hits=1906 phat=0.01906 MC_SE=0.00043",
                     "exact P(X>=4) = 0.01893 | Poisson approx = 0.01899",
                     "discrepancy = -0.98 SE units"],
    "source": "deck T6_7 synthetic CSVs + figure CSVs + expected values + "
              "verbatim outputs; gated F64-F68 not used",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed; fresh numpy reproduction:", fresh)
