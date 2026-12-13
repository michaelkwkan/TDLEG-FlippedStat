#!/usr/bin/env python3
"""Recompute every number shown in T6_6_video from deck 6.6 inputs.
Asserts against shipped synthetic CSV, figure CSVs, expected-values file
and verbatim Python/R outputs (read-only; deck verify script not run).
Gated exercise answers F70-F75 NOT used; B16 hundredfold-B variant is an
unanswered EXTENSION and is deliberately not computed here."""
import csv, json, math, pathlib, random
from math import comb, sqrt
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W06/T6_6"
VDIR = pathlib.Path(__file__).resolve().parent.parent

def se(p, B): return sqrt(p * (1 - p) / B)

# --- dice: sum >= 10, exact referee ---
pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
fav = [q for q in pairs if sum(q) >= 10]
assert len(pairs) == 36 and len(fav) == 6
assert sorted(fav) == [(4, 6), (5, 5), (5, 6), (6, 4), (6, 5), (6, 6)]
p_dice = 6 / 36
assert abs(p_dice - 1 / 6) < 1e-15 and round(p_dice, 4) == 0.1667
# illustrative AI hook: B=100, phat=0.11
assert round(se(p_dice, 100), 4) == 0.0373
assert round(abs(0.11 - p_dice) / se(p_dice, 100), 1) == 1.5
assert abs(100 * p_dice - 16.7) < 0.05

# --- seeded dice runs reproduced fresh (deck scheme: random.Random,
#     randint pairs, without any reseeding between checkpoints) ---
def dice_run(seed, B):
    rng = random.Random(seed); hits = 0; ck = {}
    for i in range(1, B + 1):
        if rng.randint(1, 6) + rng.randint(1, 6) >= 10: hits += 1
        if i % 100 == 0: ck[i] = hits / i
    return hits, ck
hits1000, ck = dice_run(6606, 2000)
fig = list(csv.DictReader(open(DECK / "data/fig_running_proportion.csv")))
assert len(fig) == 20
for row in fig:
    assert abs(float(row["phat"]) - ck[int(row["B"])]) < 1.5e-6, row
assert round(ck[100], 3) == 0.110 and round(ck[1000], 3) == 0.159
assert round(ck[2000], 3) == 0.167
assert round(ck[500], 4) == 0.1660 and round(ck[700], 4) == 0.1586
assert abs(ck[700] - p_dice) > abs(ck[500] - p_dice)  # not monotone
phat = 159 / 1000
assert round(se(phat, 1000), 4) == 0.0116
lo, hi = phat - 1.96 * se(phat, 1000), phat + 1.96 * se(phat, 1000)
assert round(lo, 3) == 0.136 and round(hi, 3) == 0.182 and lo < p_dice < hi
assert round(abs(phat - p_dice) / se(phat, 1000), 2) == 0.66
hits6607, _ = dice_run(6607, 1000)
assert hits6607 == 171
assert round(se(0.171, 1000), 4) == 0.0119
assert round(0.171 - 0.159, 3) == 0.012

# --- pi transfer (seed 6616, pairs of rng.random()) ---
rng = random.Random(6616); pi_hits = 0
for _ in range(10000):
    x, y = rng.random(), rng.random()
    if x * x + y * y <= 1: pi_hits += 1
assert pi_hits == 7919
pi_hat = 4 * pi_hits / 10000
assert round(pi_hat, 4) == 3.1676
assert round(4 * se(0.7919, 10000), 4) == 0.0162
assert round(pi_hat - 1.96 * 4 * se(0.7919, 10000), 3) == 3.136
assert round(pi_hat + 1.96 * 4 * se(0.7919, 10000), 3) == 3.199
# weighted-area check: quarter-circle area / unit-square area = pi/4
assert abs(math.pi / 4 - 0.7853981634) < 1e-9

# --- choosing B ---
for s, worst, dice in [(0.01, 2500, 1389), (0.005, 10000, 5556),
                       (0.001, 250000, 138889)]:
    assert math.ceil(0.25 / s**2) == worst
    assert math.ceil(p_dice * (1 - p_dice) / s**2) == dice
assert round(se(p_dice, 1000), 4) == 0.0118
assert round(1.96 * se(p_dice, 1000), 3) == 0.023
# quadrupling halves SE (exact identity, several p)
for p in (0.001, 0.02, 1 / 6, 0.5):
    assert abs(se(p, 4000) - se(p, 1000) / 2) < 1e-15
# rare events: relative SE
assert round(sqrt((1 - 0.02) / (1000 * 0.02)), 2) == 0.22
assert math.ceil((1 - 0.02) / (0.02 * 0.10**2)) == 4900
assert math.ceil((1 - 0.001) / (0.001 * 0.10**2)) == 99900
assert math.ceil((1 - 0.001) / (0.001 * 0.05**2)) == 399600
assert se(0.0, 1000) == 0.0  # boundary collapse: zero hits prove nothing

# --- LLN bound (Chebyshev form in deck) ---
assert abs(0.25 / (1000 * 0.05**2) - 0.10) < 1e-12
assert abs(0.25 / (10000 * 0.05**2) - 0.01) < 1e-12

# --- shuffle workflow (synthetic; design adapted, deck F77 credits) ---
rows = list(csv.DictReader(open(DECK / "data/T6_6_hk_shuffle_synthetic.csv")))
assert len(rows) == 48 and len(rows[0]) == 3
assert sum(v == "" for r in rows for v in r.values()) == 0
assert sum(int(r["shortlisted"]) for r in rows) == 35
male = [r for r in rows if r["sex_label"] == "male"]
female = [r for r in rows if r["sex_label"] == "female"]
assert len(male) == len(female) == 24
assert sum(int(r["shortlisted"]) for r in male) == 21
assert sum(int(r["shortlisted"]) for r in female) == 14
assert abs((21 / 24 - 14 / 24) - 7 / 24) < 1e-15
exact = sum(comb(35, x) * comb(13, 24 - x) for x in range(21, 25)) / comb(48, 24)
assert round(exact, 4) == 0.0245
assert round(se(exact, 100), 4) == 0.0155
assert round(se(exact, 10000), 4) == 0.0015
counts = {int(r["x"]): int(r["count"])
          for r in csv.DictReader(open(DECK / "data/fig_shuffle_x_counts.csv"))}
assert sum(counts.values()) == 10000
assert sum(c for x, c in counts.items() if x >= 21) == 232
# weighted-area check: bar heights are counts/10000, total area 1,
# tail area equals phat exactly (true-height bars, no floor/pad)
assert abs(sum(c / 10000 for c in counts.values()) - 1) < 1e-12
assert abs(sum(c / 10000 for x, c in counts.items() if x >= 21) - 0.0232) < 1e-12
for hits, ph, s, a, b in [(232, 0.0232, 0.00151, 0.0202, 0.0262),
                          (244, 0.0244, 0.00154, 0.0214, 0.0274)]:
    assert hits / 10000 == ph and round(se(ph, 10000), 5) == s
    assert round(ph - 1.96 * se(ph, 10000), 4) == a
    assert round(ph + 1.96 * se(ph, 10000), 4) == b
    assert a < exact < b
assert round(0.0244 - 0.0232, 4) == 0.0012
assert round(abs(0.0232 - exact) / se(0.0232, 10000), 2) == 0.86
assert round(abs(0.0244 - exact) / se(0.0244, 10000), 2) == 0.06
assert round(1.96 * sqrt(2) * 0.00154, 4) == 0.0043
# SE is not SD
assert round(sqrt(0.0244 * 0.9756), 3) == 0.154
assert round(sqrt(0.0244 * 0.9756) / sqrt(10000), 5) == 0.00154
sd_diff = 2 / 24 * sqrt(24 * (35 / 48) * (13 / 48) * (24 / 47))
assert round(sd_diff, 3) == 0.130

py = (DECK / "outputs/shuffle_python.txt").read_text()
r = (DECK / "outputs/shuffle_r.txt").read_text()
py_lines = ["Python 3.12.3 numpy 1.26.4",
            "rows=48 cols=3 missing=0 shortlisted=35",
            "seed=6606 B=10000 hits=232",
            "phat=0.0232 SE=0.00151 95% interval=(0.0202, 0.0262)"]
r_lines = ["R version 4.3.3 (2024-02-29)",
           "rows=48 cols=3 missing=0 shortlisted=35",
           "seed=6606 B=10000 hits=244",
           "phat=0.0244 SE=0.00154 95% interval=(0.0214, 0.0274)"]
assert py.strip().splitlines() == py_lines, py
assert [ln.rstrip() for ln in r.strip().splitlines()] == r_lines, r
exp = (DECK / "data/T6_6_v14_expected_values.txt").read_text()
for s in ("exact shuffle p=0.024496", "ALL CHECKS PASSED",
          "seed=6606 B=10000 hits=232", "seed=6606 B=10000 hits=244"):
    assert s in exp, s

values = {
    "dice": {"p": round(p_dice, 6), "fav": 6, "pairs": 36,
             "hook_B": 100, "hook_phat": 0.11,
             "hook_se_true": round(se(p_dice, 100), 6),
             "seed": 6606, "hits1000": 159, "phat1000": 0.159,
             "se1000": round(se(phat, 1000), 6),
             "ci1000": [round(lo, 4), round(hi, 4)],
             "checkpoints": {str(k): round(v, 6) for k, v in ck.items()},
             "seed6607_hits": 171, "seed6607_phat": 0.171},
    "pi": {"B": 10000, "hits": 7919, "phat": 0.7919, "pi_hat": 3.1676,
           "se_pi": round(4 * se(0.7919, 10000), 6), "ci": [3.136, 3.199]},
    "choose_B": {"table": [[0.01, 2500, 1389], [0.005, 10000, 5556],
                           [0.001, 250000, 138889]],
                 "rare": {"p02_B1000_rel": 0.22, "p02_B_10pct": 4900,
                          "p001_B_10pct": 99900, "p001_B_5pct": 399600}},
    "lln": {"eps": 0.05, "bound_B1000": 0.10, "bound_B10000": 0.01},
    "shuffle": {"rows": 48, "cols": 3, "missing": 0, "shortlisted": 35,
                "male_short": 21, "female_short": 14, "exact": round(exact, 6),
                "counts": {str(k): v for k, v in counts.items() if v > 0},
                "py_hits": 232, "py_phat": 0.0232, "r_hits": 244,
                "r_phat": 0.0244, "sd_indicator": 0.154, "sd_diff": 0.130,
                "py_interval": [0.0202, 0.0262],
                "r_interval": [0.0214, 0.0274],
                "py_output_lines": py_lines,
                "r_output_lines": r_lines},
    "source": "deck T6_6 synthetic CSV + figure CSVs + expected values + "
              "verbatim outputs; gated F70-F75 not used",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
