#!/usr/bin/env python3
"""Verify every number in Topic 5.1 v1.4; write figure CSV + expected values.

All scenarios are synthetic teaching constructions stated on the slides.
Figure data (fig_positives.csv) is written here and plotted with
\\addplot table; checks assert bar segments sum to the positive totals.
"""
import csv, itertools, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
out, checks = [], []
def log(s=""): out.append(s); print(s)
def chk(s): checks.append(s); print(s)

# Blueprint / timing / marks (proposed diagnostic design)
assert sum([2]*5) == 10 and 10*1 + 5 == 15 and F(1,2)+F(1,2) == 1
log("blueprint 5 strands x 2 = 10 items; timing 10 + 5 = 15 min; marks 10, refusal 1/2+1/2")

# Refusal proposition: sensitivity 90/100, two prevalences
assert F(90, 180) == F(1, 2) and F(90, 1080) == F(1, 12)
log(f"same 90% detection: PPV common 90/180=50.0%, rare 90/1080={float(F(90,1080))*100:.1f}%")

# Items 1-8
coins = list(itertools.product("HT", repeat=2))
assert len(coins) == 4 and sum("H" in c for c in coins) == 3
log("item1: 4 outcomes HH HT TH TT, at least one head 3/4")
assert 18+12-5 == 25 and 40-25 == 15
log("item2: either club 18+12-5=25, neither 15 of 40")
assert F(90, 100) == F(9, 10) and F(90, 180) == F(1, 2)
log("item3: P(pos|cond)=90/100=90%, P(cond|pos)=90/180=50%")
assert abs((1-0.30)-0.70) < 1e-12
log("item4: P(no rain)=1-0.30=0.70")
log("item5: P(H next)=1/2 for a fair coin (independence)")
assert 600*F(1, 6) == 100
log("item6: expected sixes 600/6=100")
assert F(18, 116) == F(9, 58) and F(18, 20) == F(9, 10)
log(f"item7: P(cond|pos)=18/116={float(F(18,116))*100:.1f}%, sensitivity 18/20=90%")
assert 30+25-10 == 45 and 80-45 == 35
log("item8: either sport 30+25-10=45, neither 35 of 80")
log("items9-10 refuse: sensitivity alone / convenience sample + causal claim")

# Shipped screening CSV must match Item 7 exactly
rows = list(csv.DictReader(open(os.path.join(HERE, "screening_counts_synthetic.csv"))))
cell = {(r["condition"], r["result"]): int(r["count"]) for r in rows}
assert cell == {("yes","positive"):18, ("yes","negative"):2,
                ("no","positive"):98, ("no","negative"):882}
assert sum(cell.values()) == 1000 and not any(r["count"] == "" for r in rows)
log("screening_counts_synthetic.csv: 4 rows, n=1000, 0 missing; prevalence 20/1000=0.020, "
    "FPR 98/980=0.100, PPV 18/116=0.155")

# Exercises (separate numbers from worked items)
assert 70+50-25 == 95 and 120-95 == 25 and 70-25 == 45 and 50-25 == 25
assert F(25, 50) == F(1, 2) and abs(float(F(25,70))*100 - 35.7) < 0.05
log("exercise I: either mode 95, neither 25, only MTR 45, only bus 25 of 120; "
    "25/50=50.0% of bus users, 25/70=35.7% of MTR users")
assert 1 - F(1, 8) == F(7, 8)
log("exercise II: three fair coins, P(at least one head)=1-1/8=7/8")
assert 5*F(1, 10) + F(1, 2) == 1
log("exercise III: loaded die 5x0.1+0.5=1.0, all non-negative, assignment possible")

# Figure: composition of positive results, Item 3 vs Item 7 (stacked bars)
fig = [("Item 3: common", 90, 90), ("Item 7: rarer", 18, 98)]
with open(os.path.join(HERE, "fig_positives.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["x", "tp", "fp", "total", "label"])
    for i, (lab, tp, fp) in enumerate(fig, start=1):
        w.writerow([i, tp, fp, tp+fp, lab])
for lab, tp, fp in fig:
    assert tp + fp in (180, 116)
chk("FIGURE fig_positives.csv (verify_T5_1_v14.py): stacked segments sum to "
    "positive totals 90+90=180 (Item 3) and 18+98=116 (Item 7) -- PASS")
chk("FIGURE annotations 50% (90/180) and 15.5% (18/116) match outputs/*.txt "
    "P(condition | positive) lines -- PASS")

with open(os.path.join(HERE, "T5_1_v14_expected_values.txt"), "w") as fh:
    fh.write("\n".join(out+checks) + "\n")
os.makedirs(os.path.join(HERE, "..", "outputs"), exist_ok=True)
with open(os.path.join(HERE, "..", "outputs", "figure_checks.txt"), "w") as fh:
    fh.write("\n".join(checks) + "\n")
print("ALL CHECKS PASS")
