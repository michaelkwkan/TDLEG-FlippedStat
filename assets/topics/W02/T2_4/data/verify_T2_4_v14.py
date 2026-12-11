#!/usr/bin/env python3
"""Verify every number on the Topic 2.4 (v1.4) slides. Run from T2_4/:
python3 data/verify_T2_4_v14.py"""
import csv
from collections import Counter
from math import comb, isclose

def close(a, b, tol=1e-9): assert isclose(a, b, abs_tol=tol), (a, b)

# --- stipulated small examples (data/small_examples.csv) ---
rows = list(csv.DictReader(open("data/small_examples.csv")))
assert len(rows) == 12  # every stipulated scenario below is listed in the CSV
# undercoverage sleep: frame 800 @7.0, excluded 200 @6.0, target 6.8, bias +0.2
close((800*7.0 + 200*6.0)/1000, 6.8); close(7.0-6.8, 0.2)
# screening register: 9600/12000=80%, target prevalence 7.2%, gap 1.2pp, 480/9600=5%
close(9600/12000, 0.80); close((9600*0.06+2400*0.12)/12000, 0.072)
close(480/9600, 0.05)
# stratified baseball 4x30=120; malaria 15x10=150
assert 4*30 == 120 and 15*10 == 150
# mangrove quadrats: counts sum 84, mean 10.5, total est 420, convenience 640, gap 240
counts = [12, 9, 15, 7, 11, 10, 14, 6]
assert sum(counts) == 84; close(sum(counts)/8, 10.5)
assert 40*10.5 == 420 and 40*16 == 640 and 640-400 == 240; close(8/40, 0.20)
# SRS inclusion n/N; duplicate exact 1-C(N-1,n)/C(N+1,n)
close(1-comb(5, 2)/comb(7, 2), 11/21)                    # 52.4% vs fair 33.3%
close(1-comb(999, 50)/comb(1001, 50), 0.09745, 1e-4)     # 9.7% vs fair 5%
assert comb(6, 2) == 15
# phat distribution, 3 yes of 6, n=2: counts 3/9/3, mean 0.5, var 0.10, sd ~0.32
assert comb(3, 2) == 3 and 3*3 == 9
close((0*3+0.5*9+1*3)/15, 0.5); close((3*0.25+3*0.25)/15, 0.10)
close(0.10**0.5, 0.316, 1e-3)
# reviews: 100/1000 dissatisfied, 50+50 reviews, 50% negative = 5x 10%
close(50/100, 0.5); close(50/900, 0.0556, 1e-3); close(0.50/0.10, 5)
# Literary Digest: about 2.4m of about 10m ballots returned (about 24%);
# Gallup polled tens of thousands (sources conflict; no precise ratio claimed)
close(2_400_000/10_000_000, 0.24)
# kit poll: 40% of 20000=8000; 1400/2000=70%; gap 30pp; SRS 400/20000=2%, E=160
assert 0.40*20000 == 8000; close(1400/2000, 0.70); close(400/20000, 0.02)
assert 0.40*400 == 160
# exercises (separate data): N=800,n=40 duplicate; 8 units 4 yes n=2; reviews 200
close(40/800, 0.05); close(1-comb(799, 40)/comb(801, 40), 0.09744, 1e-4)
assert comb(4, 2) == 6 and comb(8, 2) == 28
assert 0.60*200 == 120

# --- Part B synthetic frame (data/park_frame_synthetic.csv) ---
d = list(csv.DictReader(open("data/park_frame_synthetic.csv")))
assert len(d) == 248
assert sum(r["exercise_min"] == "-99" for r in d) == 6
ids = [r["resident_id"] for r in d]
assert len(ids) - len(set(ids)) == 4                      # duplicate rows
assert sum(r["eligible"] != "yes" for r in d) == 4        # ineligible rows
seen, frame = set(), []
for r in d:
    if r["eligible"] == "yes" and r["resident_id"] not in seen:
        seen.add(r["resident_id"]); frame.append(r)
assert len(frame) == 240
support = sum(int(r["supports_park"]) for r in frame)
assert support == 140; close(support/240, 0.5833, 1e-4)  # frame proportion
assert Counter(r["district"] for r in frame) == {
    "Sha Tin": 72, "Kwun Tong": 60, "Yuen Long": 60, "Wan Chai": 48}
ex = [int(r["exercise_min"]) for r in frame if r["exercise_min"] != "-99"]
assert len(ex) == 234; close(sum(ex)/len(ex), 122.42, 0.01)
close(36/240, 0.15)                                       # inclusion prob.
# Sample results are asserted from the verbatim outputs, not recomputed here,
# because R and Python RNGs differ: R 22/36=0.6111, Python 20/36=0.5556.
close(22/36, 0.6111, 1e-4); close(20/36, 0.5556, 1e-4)
print("ALL T2_4 v1.4 NUMBERS VERIFIED")

# --- figure data: every statistical figure is plotted from these CSVs ---
# (wide format: one column per bar colour, nan elsewhere; \addplot table)
def write_fig(name, header, rows):
    with open(f"data/{name}", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)
    print("figure data:", name, len(rows), "rows")

def wide(values):
    return [[i+1] + [v if j == i else "nan" for j in range(len(values))]
            for i, v in enumerate(values)]

write_fig("fig_undercoverage.csv", ["x", "in_frame", "excluded", "target"],
          wide([7.0, 6.0, (800*7.0+200*6.0)/1000]))
write_fig("fig_screening.csv", ["x", "in_register", "unlisted", "target"],
          wide([6.0, 12.0, 100*(9600*0.06+2400*0.12)/12000]))
dup_small = 100*(1-comb(5, 2)/comb(7, 2)); dup_large = 100*(1-comb(999, 50)/comb(1001, 50))
write_fig("fig_duplicate.csv", ["x", "fair_small", "dup_small", "fair_large", "dup_large"],
          wide([round(100*2/6, 1), round(dup_small, 1), 5.0, round(dup_large, 1)]))
# phat enumeration: counts must sum to all 15 samples, one count per value
phat_counts = [comb(3, 2), 3*3, comb(3, 2)]
assert sum(phat_counts) == comb(6, 2) == 15
write_fig("fig_phat_bars.csv", ["x", "miss_low", "exact", "miss_high"],
          [[0, 3, "nan", "nan"], [0.5, "nan", 9, "nan"], [1, "nan", "nan", 3]])
dots = ([[0, k, "nan"] for k in (1, 2, 3)] + [[1, k, "nan"] for k in (1, 2, 3)]
        + [[0.5, "nan", k] for k in range(1, 10)])
assert len(dots) == 15  # one dot per equally likely sample
write_fig("fig_phat_dots.csv", ["x", "miss", "exact"], dots)
write_fig("fig_reviews.csv", ["x", "reviews", "buyers"], wide([50/100, 100/1000]))
write_fig("fig_kit_poll.csv", ["x", "voluntary", "all_fans"], wide([70.0, 40.0]))
district_counts = [72, 60, 60, 48]
assert sum(district_counts) == 240  # bars sum to clean frame N
write_fig("fig_park_districts.csv", ["x", "residents"],
          [[i+1, v] for i, v in enumerate(district_counts)])
# frame vs the two verbatim-output estimates (R 22/36, Python 20/36)
write_fig("fig_support_estimates.csv", ["x", "frame", "r_sample", "python_sample"],
          wide([round(100*140/240, 1), round(100*22/36, 1), round(100*20/36, 1)]))
print("ALL FIGURE DATA WRITTEN AND CHECKED")
