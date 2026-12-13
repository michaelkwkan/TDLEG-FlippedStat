#!/usr/bin/env python3
"""Recompute every number shown in T6_2_video from deck 6.2 inputs.
Asserts against shipped figure CSVs, expected-values file, synthetic
tutorial CSV and verbatim Python/R outputs. Gated exercise/transfer
distributions (F66-F77) are NOT used; B14 doubling is EXTENSION unanswered."""
import csv, json, math, pathlib
from math import comb, sqrt
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W06/T6_2"
VDIR = pathlib.Path(__file__).resolve().parent.parent

def pmf(k, n, p): return comb(n, k) * p**k * (1-p)**(n-k)
def cdf(k, n, p): return sum(pmf(i, n, p) for i in range(k+1))

# survey model Bin(10,0.3)
n, p = 10, 0.3
bars = [pmf(k, n, p) for k in range(11)]
assert abs(sum(bars) - 1) < 1e-12
fig = list(csv.DictReader(open(DECK / "data/fig_bin10_p03.csv")))
assert len(fig) == 11
for row, b in zip(fig, bars):
    assert abs(float(row["pmf"]) - b) < 1.5e-6, row
pattern_price = p**3 * (1-p)**7
assert comb(10, 3) == 120
assert abs(pattern_price - 0.0022235661) < 1e-9
assert abs(120 * pattern_price - pmf(3, n, p)) < 1e-12
assert round(pmf(3, n, p), 4) == 0.2668 and round(pmf(2, n, p), 4) == 0.2335
assert max(range(11), key=lambda k: bars[k]) == 3
assert round(cdf(2, n, p), 4) == 0.3828
assert round(1 - cdf(4, n, p), 4) == 0.1503
assert round(p * (1-p), 10) == 0.21
assert n * p == 3.0 and round(n * p * (1-p), 10) == 2.1
assert round(sqrt(2.1), 3) == 1.449
# p=0.5 shape
bars05 = [pmf(k, 10, 0.5) for k in range(11)]
comp = list(csv.DictReader(open(DECK / "data/fig_bin10_compare.csv")))
for row, a, b in zip(comp, bars, bars05):
    assert abs(float(row["pmf_p03"]) - a) < 1.5e-6
    assert abs(float(row["pmf_p05"]) - b) < 1.5e-6
assert round(bars05[5], 4) == 0.2461 and abs(sum(bars05) - 1) < 1e-12
assert round(sqrt(10 * 0.5 * 0.5), 3) == 1.581
# audit traps
assert round(0.3**3, 10) == 0.027
# tutorial workflow Bin(12,0.4), assumed p
rows = list(csv.DictReader(open(DECK / "data/tutorial_attendance_synthetic.csv")))
assert len(rows) == 12
assert sum(int(r["attended"]) == -9 for r in rows) == 0
assert sum(int(r["attended"]) == 1 for r in rows) == 5
tn, tp = 12, 0.4
assert round(pmf(5, tn, tp), 4) == 0.2270
assert round(cdf(3, tn, tp), 4) == 0.2253
assert round(1 - cdf(4, tn, tp), 4) == 0.5618   # sf(4) = P(X>=5)
assert round(1 - cdf(5, tn, tp), 4) == 0.3348   # sf(5) trap = P(X>=6)
assert cdf(6, tn, tp) < 0.90 <= cdf(7, tn, tp)  # q90 = 7
assert round(cdf(7, tn, tp), 4) == 0.9427
assert round(tn*tp, 10) == 4.8 and round(tn*tp*(1-tp), 10) == 2.88
assert round(sqrt(2.88), 4) == 1.6971
py = (DECK / "outputs/binomial_tutorial_python.txt").read_text()
r = (DECK / "outputs/binomial_tutorial_r.txt").read_text()
for s in ("rows read: 12", "missing attended (-9): 0", "observed attended: 5 of 12",
          "P(X = 5)  binom.pmf       = 0.2270",
          "P(X <= 3) binom.cdf       = 0.2253",
          "P(X >= 5) binom.sf(4)     = 0.5618",
          "90th percentile binom.ppf = 7",
          "mean = 4.80  var = 2.88  sd = 1.6971"):
    assert s in py, s
for s in ("P(X >= 5) 1 - pbinom(4)   = 0.5618", "sd = 1.6971"):
    assert s in r, s
exp = (DECK / "data/T6_2_v14_expected_values.txt").read_text()
for s in ("P(X=3) Bin(10,0.3) = 0.266828", "P(X<=2) Bin(10,0.3) = 0.382783",
          "sd Bin(10,0.3) = 1.449138", "peak Bin(10,0.5) k=5 = 0.246094",
          "sf off-by-one trap sf(5)=P(X>5) = 0.334791", "ALL CHECKS PASSED"):
    assert s in exp, s

values = {
    "survey": {"n": n, "p": p, "pmf": [round(b, 6) for b in bars],
               "pmf_p05": [round(b, 6) for b in bars05],
               "pattern_price": round(pattern_price, 7), "patterns_k3": 120,
               "p_eq3": round(pmf(3, n, p), 6), "p_eq2": round(pmf(2, n, p), 6),
               "p_le2": round(cdf(2, n, p), 6), "p_ge5": round(1-cdf(4, n, p), 6),
               "mean": 3.0, "var": 2.1, "sd": round(sqrt(2.1), 6),
               "var_indicator": 0.21, "sd_p05": round(sqrt(2.5), 6)},
    "audit": {"cube_only": 0.027, "mislabelled_sd": 2.1},
    "workflow": {"rows": 12, "missing": 0, "observed": 5, "n": tn, "p": tp,
                 "output_lines": ["rows read: 12  missing: 0",
                                  "P(X = 5)  binom.pmf = 0.2270",
                                  "P(X >= 5) binom.sf(4) = 0.5618",
                                  "mean 4.80  var 2.88  sd 1.6971"]},
    "source": "deck T6_2 fig CSVs + expected values + verbatim outputs; gated F66-F77 not used",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
