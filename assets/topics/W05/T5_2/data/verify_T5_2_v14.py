#!/usr/bin/env python3
"""Assert every number in Topic 5.2 v1.4 and generate its figure CSVs.

Run from the topic folder:  python3 data/verify_T5_2_v14.py
All scenarios are original/synthetic teaching constructions. Figure CSVs
are written here and plotted in the deck with \\addplot table; no plotted
coordinate is hand-typed in the .tex. Writes
data/T5_2_v14_expected_values.txt.
"""
import csv, itertools, random, re
from collections import Counter
from fractions import Fraction as F

out = []
def log(s=""):
    out.append(s); print(s)

# --- Two dice: ordered pairs, totals, events A and B ---
pairs = [(i, j) for i in range(1, 7) for j in range(1, 7)]
assert len(pairs) == 36
totals = Counter(i + j for i, j in pairs)
assert [totals[t] for t in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
assert totals[7] == 6 and totals[2] == 1
assert F(6, 36) == F(1, 6) and F(1, 36) == F(1, 36)
log("two dice: 36 ordered pairs; total counts 2..12 are "
    "1,2,3,4,5,6,5,4,3,2,1; P(total 7)=6/36=1/6, P(total 2)=1/36")
with open("data/fig_dice_totals.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["total", "count"])
    w.writerows((t, totals[t]) for t in range(2, 13))
back = list(csv.DictReader(open("data/fig_dice_totals.csv")))
assert len(back) == 11 and sum(int(r["count"]) for r in back) == 36
assert [(int(r["total"]), int(r["count"])) for r in back] == \
       [(t, totals[t]) for t in range(2, 13)]
log("figure check: fig_dice_totals.csv has one bar per total 2..12, "
    "counts sum to 36, and every plotted point matches the enumeration")

A = [p for p in pairs if sum(p) >= 10]
B = [p for p in pairs if p[0] == p[1]]
assert A == [(4, 6), (5, 5), (5, 6), (6, 4), (6, 5), (6, 6)] and len(A) == 6
assert B == [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)] and len(B) == 6
assert sorted(set(A) & set(B)) == [(5, 5), (6, 6)]
assert len(set(A) | set(B)) == 6 + 6 - 2 == 10
assert F(10, 36) == F(5, 18) and abs(10 / 36 * 100 - 27.8) < 0.05
log("events: A (total>=10) and B (doubles) each have 6 outcomes, "
    "overlap {(5,5),(6,6)} has 2, union 6+6-2=10, P(union)=10/36=27.8%")
assert 2 ** 6 == 64 and 2 ** 36 == 68719476736
log("number of events: one die 2^6=64; two dice 2^36=68,719,476,736")

# --- Two-set region scenarios (clubs, quadrats, commute, library) ---
def regions(n, a, b, both):
    only_a, only_b = a - both, b - both
    neither = n - only_a - both - only_b
    assert only_a + both + only_b + neither == n
    assert only_a + both + only_b == a + b - both
    return only_a, both, only_b, neither

scenarios = [
    # name, n, |A|, |B|, both, expected (only A, both, only B, neither)
    ("clubs", 40, 18, 12, 5, (13, 5, 7, 15)),
    ("quadrats", 50, 22, 17, 9, (13, 9, 8, 20)),
    ("commute", 120, 78, 52, 34, (44, 34, 18, 24)),
    ("library_exercise", 90, 54, 41, 23, (31, 23, 18, 18)),
]
with open("data/region_counts_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["scenario", "n", "a_total", "b_total", "both",
                "only_a", "only_b", "neither", "at_least_one", "not_both"])
    for name, n, a, b, both, exp in scenarios:
        r = regions(n, a, b, both)
        assert r == exp, (name, r, exp)
        w.writerow([name, n, a, b, both, r[0], r[2], r[3],
                    r[0] + r[1] + r[2], n - both])
        log(f"{name}: n={n}, only A={r[0]}, both={r[1]}, only B={r[2]}, "
            f"neither={r[3]} (sum {n}); at least one={r[0]+r[1]+r[2]}, "
            f"not both={n-both}")
assert 40 - 5 == 35 and 40 - 18 == 22 and 18 + 12 - 5 == 25
log("clubs audit: at least one 18+12-5=25 (not 30), neither 15 (not 10), "
    "not in coding 40-18=22 (not 30); not both 40-5=35, neither 15")
assert 78 + 52 == 130 and 120 - 34 == 86
log("commute audit: margin sum 78+52=130 double-counts the 34 in both "
    "and exceeds n=120; not both 120-34=86, neither 24")
assert 90 - 23 == 67 and 67 - 18 == 49
log("library exercise (separate data): neither 18, not both 90-23=67, "
    "difference 49")

# --- Shipped commute file and its bar figure ---
rows = list(csv.DictReader(open("data/t5_2_commute_synthetic.csv")))
assert len(rows) == 120 and set(rows[0]) == {"mtr", "bus"}
cells = Counter((int(r["mtr"]), int(r["bus"])) for r in rows)
assert cells == {(1, 0): 44, (1, 1): 34, (0, 1): 18, (0, 0): 24}
assert sum(cells.values()) == 120
fig = [(1, cells[(1, 0)]), (2, cells[(1, 1)]),
       (3, cells[(0, 1)]), (4, cells[(0, 0)])]
with open("data/fig_commute_regions.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "count"]); w.writerows(fig)
back = list(csv.DictReader(open("data/fig_commute_regions.csv")))
assert [(int(r["x"]), int(r["count"])) for r in back] == fig
assert sum(c for _, c in fig) == 120 and len(fig) == 4
log("figure check: fig_commute_regions.csv bars 44,34,18,24 are the four "
    "cells of the shipped 120-row file, one bar per region, sum 120")

# --- One die: even or greater than four; De Morgan on the clubs ---
S = set(range(1, 7)); Ae, Be = {2, 4, 6}, {5, 6}
assert Ae | Be == {2, 4, 5, 6} and Ae & Be == {6} and S - Ae == {1, 3, 5}
assert F(4, 6) == F(2, 3) and F(3, 6) == F(1, 2)
log("one die: A={2,4,6}, B={5,6}, union {2,4,5,6} P=4/6=2/3, "
    "intersection {6}, A^c={1,3,5} P=3/6=1/2")

# --- Exercises (separate data from the worked examples) ---
coins = list(itertools.product("HT", repeat=2))
assert coins == [("H", "H"), ("H", "T"), ("T", "H"), ("T", "T")]
assert sum(c.count("H") == 2 for c in coins) == 1
assert sum(c.count("H") == 1 for c in coins) == 2
assert F(6, 36) != F(1, 11) and F(1, 36) != F(1, 11)
log("exercise coins: S={HH,HT,TH,TT}, exactly two heads 1 outcome, "
    "exactly one head 2 outcomes; totals claim 1/11 refuted by 6/36, 1/36")

# --- Method-transfer exercise (new dataset, shipped for both languages) ---
transfer = [(1, 1)] * 12 + [(1, 0)] * 20 + [(0, 1)] * 28 + [(0, 0)] * 30
random.Random(20261210).shuffle(transfer)
with open("data/t5_2_transfer_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["ferry", "tram"]); w.writerows(transfer)
trows = list(csv.DictReader(open("data/t5_2_transfer_synthetic.csv")))
tcells = Counter((int(r["ferry"]), int(r["tram"])) for r in trows)
assert len(trows) == 90
assert tcells == {(1, 1): 12, (1, 0): 20, (0, 1): 28, (0, 0): 30}
assert regions(90, 32, 40, 12) == (20, 12, 28, 30)
log("method-transfer exercise: 90 rows ferry/tram; ferry only 20, both 12, "
    "tram only 28, neither 30 (sum 90); margins 32 and 40, at least one "
    "60, not both 78")

# --- Part B outputs shipped verbatim contain the headline numbers ---
for path, version in [("outputs/region_counts_r.txt", "R version 4.3.3"),
                      ("outputs/region_counts_python.txt", "Python 3.12.3")]:
    t = open(path).read()
    assert version in t, (path, version)
    for needle in ["rows in file: 120", "missing values: 0",
                   "both: 34", "MTR only: 44", "bus only: 18",
                   "neither: 24", "regions sum to: 120",
                   "at least one: 96", "not both: 86"]:
        assert needle in t, (path, needle)
log("outputs: R 4.3.3 and Python 3.12.3 verbatim files contain every "
    "headline number above; figure annotations 44/34/18/24 match them")

# --- Deck-source guards (v1.4) ---
tex = open("content.tex").read()
for figfile in ["data/fig_dice_totals.csv", "data/fig_commute_regions.csv"]:
    assert "table[" in tex and figfile in tex, figfile
assert "coordinates" not in tex, "hand-typed plotted coordinates remain"
assert "SYNTHETIC" not in tex and not re.search(r"\bP\.\d", tex)
assert "Source:" not in tex and "Read:" not in tex
assert "proof*" not in tex
log("deck guards: statistical figures via \\addplot table from the CSVs "
    "above; no hand-typed coordinates, no SYNTHETIC caps, no P.xx, "
    "no Source:/Read: lines, proofs upright (proofup)")

log("")
log("ALL CHECKS PASSED")
with open("data/T5_2_v14_expected_values.txt", "w") as f:
    f.write("\n".join(out) + "\n")
