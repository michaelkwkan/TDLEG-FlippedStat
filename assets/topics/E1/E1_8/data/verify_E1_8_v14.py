#!/usr/bin/env python3
"""Generate + assert every number/figure CSV for Topic E1.8 (v1.4).

Synthetic teaching data only. Row order shuffled with a stated seed
(construction only; the analysis itself uses no randomness).
Run from the topic folder:  python3 data/verify_E1_8_v14.py
"""
import csv, random, statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 1808

def build(counts, n_missing, n_na, id_col, val_col, fname):
    vals = []
    for score, c in enumerate(counts, start=1):
        vals += [score] * c
    rows = vals + [""] * n_missing + [99] * n_na   # blank = missing, 99 = not applicable
    random.Random(SEED).shuffle(rows)
    with open(HERE / fname, "w", newline="") as f:
        w = csv.writer(f); w.writerow([id_col, val_col])
        for i, v in enumerate(rows, start=1):
            w.writerow([i, v])
    return vals, len(rows)

def stats(vals):
    n = len(vals)
    counts = [vals.count(s) for s in range(1, 6)]
    pct = [100 * c / n for c in counts]
    mean = sum(vals) / n
    sd = statistics.stdev(vals)                    # ddof = 1
    qs = statistics.quantiles(vals, n=4, method="inclusive")  # = R type 7 / numpy linear
    agree = 100 * sum(c for c in counts[3:]) / n
    return counts, pct, mean, sd, qs, agree

# Main worked example: library hours, counts preserved from v1.2 deck
lib, lib_rows = build([12, 36, 72, 84, 36], 7, 5,
                      "respondent_id", "library_hours", "library_survey_synthetic.csv")
lc, lp, lm, lsd, lq, lagree = stats(lib)
assert lib_rows == 252 and len(lib) == 240
assert lc == [12, 36, 72, 84, 36] and sum(lc) == 240
assert lp == [5.0, 15.0, 30.0, 35.0, 15.0] and lagree == 50.0
assert abs(lm - 3.40) < 1e-12 and abs(lsd - 1.0699) < 5e-5
assert lq == [3.0, 3.5, 4.0], lq
assert abs(100 * 120 / 252 - 47.619) < 1e-3        # agree share of all asked

# Same-mean figure cohorts
pol = [60, 0, 0, 0, 60]; neu = [0, 0, 120, 0, 0]
assert sum(pol) == sum(neu) == 120
assert sum((i + 1) * c for i, c in enumerate(pol)) / 120 == 3.0
assert sum((i + 1) * c for i, c in enumerate(neu)) / 120 == 3.0

# Method-transfer dataset: canteen queues
can, can_rows = build([18, 36, 54, 45, 27], 6, 4,
                      "respondent_id", "canteen_queues", "transfer_canteen_synthetic.csv")
cc, cp, cm, csd, cq, cagree = stats(can)
assert can_rows == 190 and len(can) == 180
assert cc == [18, 36, 54, 45, 27] and sum(cc) == 180
assert cp == [10.0, 20.0, 30.0, 25.0, 15.0] and cagree == 40.0
assert abs(cm - 3.15) < 1e-12 and abs(csd - 1.1981) < 5e-5
assert cq == [2.0, 3.0, 4.0], cq

# Exercise II counts (separate data): 20,40,60,60,20 -> mean 3.1, agree 40%
ex = [20, 40, 60, 60, 20]
assert sum(ex) == 200 and sum((i + 1) * c for i, c in enumerate(ex)) / 200 == 3.1

# Figure CSVs (plotted via addplot table; bar counts asserted to sum to n)
with open(HERE / "fig_library.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["score", "count", "pct"])
    for s, c, p in zip(range(1, 6), lc, lp):
        w.writerow([s, c, p])
assert sum(lc) == 240  # one bar per category, heights sum to valid n
with open(HERE / "fig_same_mean.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["score", "polarised", "neutral"])
    for s, a, b in zip(range(1, 6), pol, neu):
        w.writerow([s, a, b])
assert sum(pol) == sum(neu) == 120

lines = [
    "Topic E1.8 v1.4 expected values (asserted by verify_E1_8_v14.py)",
    f"library: rows={lib_rows} valid=240 missing=7 not_applicable=5",
    f"library counts={lc} pct={lp} agree_pct={lagree:.1f} neutral_pct=30.0 disagree_pct=20.0",
    f"library coded mean={lm:.2f} sd(ddof=1)={lsd:.4f} median={lq[1]} Q1={lq[0]} Q3={lq[2]}",
    "library agree share of all 252 asked = 47.6% (120/252)",
    "same-mean cohorts: polarised [60,0,0,0,60] n=120 mean=3.0; neutral [0,0,120,0,0] n=120 mean=3.0",
    f"canteen transfer: rows={can_rows} valid=180 missing=6 not_applicable=4",
    f"canteen counts={cc} pct={cp} agree_pct={cagree:.1f} coded mean={cm:.2f} sd={csd:.4f} median={cq[1]} Q1={cq[0]} Q3={cq[2]}",
    "exercise counts [20,40,60,60,20] n=200 pct=[10,20,30,30,10] agree=40% mean=3.1",
    "reverse coding: raw 2 -> 4; raw 5 -> 1 (6 - raw)",
    "figure checks: fig_library bars sum 240; fig_same_mean panels sum 120+120; PASS",
]
(HERE / "E1_8_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
print("ALL CHECKS PASS")
