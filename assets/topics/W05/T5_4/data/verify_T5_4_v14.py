#!/usr/bin/env python3
"""Topic 5.4 Counting v1.4: generate all datasets/figure CSVs, verify every
slide number, run automated figure checks, write expected values.
Run from topic folder: python3 data/verify_T5_4_v14.py"""
import csv, itertools, math, os
from fractions import Fraction as F
D = os.path.join(os.path.dirname(os.path.abspath(__file__)))
def w(name, header, rows):
    with open(os.path.join(D, name), "w", newline="") as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)
    print("wrote", name, len(rows), "rows")
lines = []
def log(s): lines.append(s); print(s)

# --- datasets shipped with the deck ---
w("t5_4_society_synthetic.csv", ["member", "senior"],
  [[i, 1 if i <= 2 else 0] for i in range(1, 13)])
w("committee_group_synthetic.csv", ["person", "group"],
  [[i, "woman" if i <= 4 else "man"] for i in range(1, 11)])
w("exercise_society_synthetic.csv", ["member", "senior"],
  [[i, 1 if i <= 3 else 0] for i in range(1, 15)])

# --- figure CSVs (plotted with \addplot table; no hand coordinates) ---
fact = [(n, math.factorial(n)) for n in range(1, 9)]
w("fig_factorial.csv", ["n", "factorial"], fact)
comp = [("no senior", math.comb(10, 3)), ("at least one senior",
        math.comb(12, 3) - math.comb(10, 3))]
w("fig_complement.csv", ["group", "teams"], comp)
pascal = [(n, k, math.comb(n, k)) for n in range(7) for k in range(n + 1)]
w("fig_pascal.csv", ["n", "k", "value"], pascal)

# --- slide numbers ---
assert 4*3*2 == 24 and 4+3 == 7 and 10**4 == 10000
assert len(list(itertools.product("ABC", "XY"))) == 6
assert 26**2*10**3 == 676000 and 26*25*10*9*8 == 468000
assert F(1000, 10000) == F(1, 10) and 4**3 == 64
log("5.4.1 meals 24; main-or-drink 7; PINs 10000, P(first 0)=0.10; tree leaves 6;")
log("      course codes 676000 / 468000; codons 64")
assert math.perm(8, 3) == 336 and math.factorial(8) == 40320
assert math.factorial(10) == 3628800
assert math.factorial(10)//(math.factorial(3)**2*math.factorial(2)) == 50400
assert len(set(itertools.permutations("AAB"))) == 3
log("5.4.2 P(8,3)=336; 8!=40320; 10!=3628800; STATISTICS 50400; AAB check 3")
assert math.comb(10, 3) == 120 and math.perm(10, 3) == 720 == 120*6
for n in range(13):
    for k in range(n + 1):
        assert math.comb(n, k) == math.comb(n, n - k)
        if 0 < k < n:
            assert math.comb(n, k) == math.comb(n-1, k-1) + math.comb(n-1, k)
assert math.comb(10, 8) == math.comb(10, 2) == 45
assert [math.comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1]
assert sum(math.comb(5, k) for k in range(6)) == 32
assert F(math.comb(4, 3), math.comb(10, 3)) == F(1, 30)
assert F(math.comb(4, 2)*math.comb(6, 1), math.comb(10, 3)) == F(3, 10)
assert F(3, 720) == F(1, 240) and abs(3/720*100 - 0.4167) < 1e-3
log("5.4.3 C(10,3)=120, P(10,3)=720; symmetry+Pascal n<=12; C(10,8)=45;")
log("      (1+x)^5 coeffs sum 32; P(all women)=1/30~0.033, P(2 women)=0.30;")
log("      AI-error 3/720=0.417% vs symmetry 3/10=30%")
assert math.comb(12, 3) == 220 and math.comb(10, 3) == 120
assert F(100, 220) == F(5, 11)
teams = list(itertools.combinations(range(12), 3))
assert len(teams) == 220
assert sum(1 for t in teams if not ({0, 1} & set(t))) == 120
log("HK society 12/2: total 220, none 120, at least one 100, P=5/11~0.455; enumeration agrees")
# exercises (separate data/numbers from worked examples)
assert 5*4*3 == 60 and 5+4+3 == 12
assert math.factorial(6)//(math.factorial(3)*math.factorial(2)) == 60
assert math.comb(12, 5) == 792 and math.perm(12, 5) == 95040
assert 26**3*10**2 == 1757600
assert math.comb(3, 2)*math.comb(11, 1) == 33 and math.comb(14, 3) == 364
assert abs(33/364-0.0907)<1e-4 and math.perm(14, 3) == 2184 == 364*6
log("exercises: 60 meals/12 choices; BANANA 60; C(12,5)=792, P(12,5)=95040;")
log("           codes 1757600; HK ex 14/3: exactly-2-seniors 33/364~0.091, officers 2184")

# --- automated figure checks ---
assert fact == [(n, math.factorial(n)) for n in range(1, 9)]
log("FIG factorial: 8 plotted points match n! exactly (log scale) PASS")
assert sum(v for _, v in comp) == 220 and len(comp) == 2
log("FIG complement bar: 2 segments sum to 220 = all teams PASS")
for n in range(7):
    row = [v for (nn, k, v) in pascal if nn == n]
    assert row == [math.comb(n, k) for k in range(n + 1)]
    assert sum(row) == 2**n
assert math.comb(5, 2) == math.comb(4, 1) + math.comb(4, 2) == 10
log("FIG Pascal: rows 0-6 match C(n,k), row sums 2^n, highlight 10=4+6 PASS")
leaves = [a+b for a in "ABC" for b in "XY"]
assert leaves == ["AX", "AY", "BX", "BY", "CX", "CY"]
log("FIG tree: 6 leaves AX..CY = 3x2 PASS")
log("ALL CHECKS PASSED")
with open(os.path.join(D, "T5_4_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
