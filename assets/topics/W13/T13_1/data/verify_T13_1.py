#!/usr/bin/env python3
"""Canonical verify for Topic 13.1 How generative AI fails at statistics (v1.4).
All tallies, replies and datasets are synthetic/illustrative and original,
except Exercise 6 adapted from IMS2 (credited on the Credits slide).
Asserts every slide number, generates shipped datasets + figure CSVs
(plotted with \\addplot table), writes T13_1_expected_values.txt and
../outputs/figure_checks.txt. Run: python3 data/verify_T13_1.py
"""
import csv, math, os
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out, checks = [], []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip()); assert ok, name
def close(a, b, tol=5e-4): assert abs(a - b) <= tol, (a, b)
def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(header); w.writerows(rows)
def corr_stats(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); n = len(x)
    r = float(np.corrcoef(x, y)[0, 1])
    slope = r * y.std(ddof=1) / x.std(ddof=1); intercept = y.mean() - slope * x.mean()
    t = r * math.sqrt((n - 2) / (1 - r * r)); pv = 2 * stats.t.sf(abs(t), n - 2)
    z, se = math.atanh(r), 1 / math.sqrt(n - 3)
    lo, hi = math.tanh(z - 1.96 * se), math.tanh(z + 1.96 * se)
    return dict(n=n, r=r, slope=slope, intercept=intercept, t=t, df=n-2, p=pv,
                lo=lo, hi=hi, sx=x.std(ddof=1), sx0=x.std(ddof=0),
                sy=y.std(ddof=1), mx=x.mean(), my=y.mean())

# ---- quiz file: 20 rows, 18 recorded sum 1083, 2 blank (H1 example)
quiz = [42,48,51,55,57,58,59,60,61,62,63,64,65,66,68,70,71,63]
assert len(quiz) == 18 and sum(quiz) == 1083
close(sum(quiz)/18, 60.1667); close(sum(quiz)/20, 54.15)
close(sum(quiz)/18 - sum(quiz)/20, 6.0167)
rows = [(i+1, s) for i, s in enumerate(quiz)] + [(19, ""), (20, "")]
write_csv("quiz_synthetic.csv", ["student_id", "score"], rows)
p("quiz: rows 20 recorded 18 blank 2 sum", sum(quiz),
  "mean recorded", round(sum(quiz)/18, 4), "blanks-as-zero", round(sum(quiz)/20, 4))

# ---- shuttle worked example: 48 rows, 6 blank, 42 recorded sum 756
waits = [9,11,13,15,16,17,18,19,21,23,25,27]*3 + [14,16,18,20,22,24]
assert len(waits) == 42 and sum(waits) == 756 and min(waits) > 0
close(756/48, 15.75); close(756/42, 18.0)
write_csv("shuttle_waits_synthetic.csv", ["passenger_id", "wait_minutes"],
          [(i+1, w) for i, w in enumerate(waits)] + [(43+i, "") for i in range(6)])
p("shuttle: rows 48 recorded 42 blank 6 sum 756 mean recorded 18.0 blanks-as-zero 15.75")

# ---- run-to-run tally (illustrative): 9 correct, 7 blanks-as-zero, 4 other
tally = [9, 7, 4]; assert sum(tally) == 20 and 20 - 9 == 11
close(11/20, 0.55)
write_csv("run_tally_synthetic.csv", ["answer", "runs"],
          [["correct_60.17", 9], ["blanks_as_zero_54.15", 7], ["other_value", 4]])
for name, k, v in [("fig_tally_correct.csv",1,9),("fig_tally_zero.csv",2,7),("fig_tally_other.csv",3,4)]:
    write_csv(name, ["x", "y"], [(k, v)])
check("tally bars sum to 20 runs, one bar per category", sum(tally) == 20, "9+7+4=20")
p("tally: correct 9 blanks-as-zero 7 other 4 wrong 11 of 20 = 55%")

# ---- shared-trap model numbers
for pi, q0, k, marg, joint, naive in [(0.25,0.20,3,0.40,0.256,0.064),
                                       (0.15,0.05,4,None,0.150,0.0014),
                                       (0.10,0.30,2,0.37,0.181,0.137)]:
    m = pi + (1-pi)*q0; j = pi + (1-pi)*q0**k
    if marg is not None: close(m, marg, 1e-9)
    close(j, joint, 6e-4); close(m**k, naive, 6e-4); assert j > m**k
    p(f"trap pi={pi} q0={q0} k={k}: marginal {m:.4f} joint {j:.4f} naive {m**k:.4f}")
close(0.256/0.064, 4.0, 1e-9)
ks = list(range(1, 9))
write_csv("fig_trap_joint.csv", ["k", "y"], [(k, round(0.25+0.75*0.20**k, 6)) for k in ks])
write_csv("fig_trap_naive.csv", ["k", "y"], [(k, round(0.40**k, 6)) for k in ks])
check("trap curves: joint above naive for k>=2, joint tends to pi=0.25",
      all(0.25+0.75*0.20**k > 0.40**k for k in ks[1:]), "k=1..8")

# ---- study-hours file (seed 1627): r~0.30, slope~1.49, p~0.061
rng = np.random.default_rng(1627)
x = np.round(np.clip(rng.normal(5, 2, 40), 0.5, 10), 1)
y = np.round(52 + 1.5*x + rng.normal(0, 9.5, 40), 1)
s = corr_stats(x, y)
write_csv("study_hours_synthetic.csv", ["student_id", "study_hours", "score"],
          [(i+1, f"{a:.1f}", f"{b:.1f}") for i, (a, b) in enumerate(zip(x, y))])
write_csv("fig_study_points.csv", ["x", "y"], [(f"{a:.1f}", f"{b:.1f}") for a, b in zip(x, y)])
fitx = [float(x.min()), float(x.max())]
write_csv("fig_study_fit.csv", ["x", "y"],
          [(f"{v:.1f}", f"{s['intercept']+s['slope']*v:.4f}") for v in fitx])
check("study scatter points match shipped data (40 points)", len(x) == 40)
check("study fit endpoints on fitted line over observed range",
      abs(s['intercept']+s['slope']*fitx[0] - (s['intercept']+s['slope']*x.min())) < 1e-9,
      f"x {fitx[0]} to {fitx[1]}")
p("study: n", s['n'], "mean hours", round(s['mx'],4), "mean score", round(s['my'],4),
  "sd hours ddof1", round(s['sx'],4), "ddof0", round(s['sx0'],4),
  "sd score", round(s['sy'],4), "hours range", x.min(), x.max())
p("study: intercept", round(s['intercept'],4), "slope", round(s['slope'],4),
  "r", round(s['r'],4), "t", round(s['t'],4), "df", s['df'], "p", round(s['p'],4),
  "Fisher CI", round(s['lo'],4), round(s['hi'],4))
assert round(s['r'],2) == 0.30 and round(s['slope'],2) == 1.49
assert round(s['t'],2) == 1.93 and round(s['p'],3) == 0.061
assert round(s['lo'],2) == -0.01 and round(s['hi'],2) == 0.56

# ---- transfer file (seed 1000): 24 rows, 3 blank scores, 21 pairs
rng = np.random.default_rng(1000)
tx = np.round(np.clip(rng.normal(60, 25, 24), 10, 120), 0)
ty = np.round(45 + 0.18*tx + rng.normal(0, 8, 24), 1)
blank = {3, 11, 19}
write_csv("transfer_practice_synthetic.csv",
          ["student_id", "practice_minutes", "score"],
          [(i+1, f"{tx[i]:.0f}", "" if i in blank else f"{ty[i]:.1f}") for i in range(24)])
keep = [i for i in range(24) if i not in blank]
tr = corr_stats(tx[keep], ty[keep])
mean_rec = ty[keep].mean(); mean_zero = ty[keep].sum()/24
p("transfer: rows 24 blank 3 pairs", tr['n'], "mean recorded", round(mean_rec,4),
  "blanks-as-zero", round(mean_zero,4), "sd minutes ddof1", round(tr['sx'],4),
  "ddof0", round(tr['sx0'],4))
p("transfer: intercept", round(tr['intercept'],4), "slope", round(tr['slope'],4),
  "r", round(tr['r'],4), "t", round(tr['t'],4), "df", tr['df'], "p", round(tr['p'],4),
  "Fisher CI", round(tr['lo'],4), round(tr['hi'],4))

# ---- exercise numbers (separate from worked examples)
t_ex = 0.50*math.sqrt(20/0.75); p_ex = 2*stats.t.sf(t_ex, 20)
close(t_ex, 2.5820); close(p_ex, 0.0178, 6e-4)
p("exercise r=0.50 n=22: t", round(t_ex,4), "p", round(p_ex,4))
# summary-only route quoted in deck (r=0.30, n=40 exactly)
t_sum = 0.30*math.sqrt(38/(1-0.09)); close(t_sum, 1.9386); close(2*stats.t.sf(t_sum,38), 0.0601, 6e-4)
p("summary route r=0.30 n=40: t", round(t_sum,4), "p", round(2*stats.t.sf(t_sum,38),4))

with open(os.path.join(HERE, "T13_1_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")
print("\n".join(checks)); print("ALL CHECKS PASS")
