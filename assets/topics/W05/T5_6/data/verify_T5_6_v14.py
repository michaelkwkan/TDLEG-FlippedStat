"""Assert every number in Topic 5.6 v1.4 (run from topic folder).

Also generates every plotted figure CSV (figure protocol): bar heights are
computed here from the shipped tutorial table, never hand-typed into the
.tex, and are plotted with \\addplot table.
"""
import csv
from fractions import Fraction as F

def table(path, cols):
    rows = list(csv.DictReader(open(path)))
    return [[int(r[c]) for c in cols] for r in rows]

def margins(tab):
    rt = [sum(r) for r in tab]
    ct = [sum(tab[i][j] for i in range(len(tab))) for j in range(len(tab[0]))]
    return rt, ct, sum(rt)

# --- tutorial table (synthetic): 80/20, 45/55 ---
t = table("data/tutorial_synthetic.csv", ["pass", "fail"])
assert t == [[80, 20], [45, 55]]
rt, ct, n = margins(t)
assert (rt, ct, n) == ([100, 100], [125, 75], 200)
assert F(t[0][0], n) == F(40, 100)          # joint 0.40
assert F(ct[0], n) == F(625, 1000)          # marginal pass 0.625
assert F(t[0][0], rt[0]) == F(80, 100)      # P(pass|attended)=0.80
assert F(t[1][0], rt[1]) == F(45, 100)      # P(pass|not)=0.45
assert F(t[0][0], ct[0]) == F(64, 100)      # P(attended|pass)=0.64
assert F(80, 100) - F(45, 100) == F(35, 100)  # 35 percentage points
assert F(80, 100) / F(64, 100) == F(5, 4)   # ratio 1.25
assert F(ct[0], n) / F(rt[0], n) == F(5, 4)  # base-rate ratio 0.625/0.50

# --- email counts (IMS2 adapted, credited on Credits slide) ---
e = table("data/email_counts.csv", ["spam", "not_spam"])
assert e == [[209, 986], [158, 2568]]
rt, ct, n = margins(e)
assert (rt, ct, n) == ([1195, 2726], [367, 3554], 3921)
assert abs(e[0][0]/rt[0] - 0.175) < 0.001    # P(spam|text) ~0.175
assert abs(e[1][0]/rt[1] - 0.058) < 0.001    # P(spam|HTML) ~0.058
assert abs(e[0][0]/ct[0] - 0.569) < 0.001    # P(text|spam) ~0.569
assert abs(e[0][1]/rt[0] - 0.825) < 0.001    # P(not spam|text) ~0.825
assert abs((rt[0]/n)*(e[0][0]/rt[0]) - e[0][0]/n) < 1e-12
assert abs(e[0][0]/n - 0.053) < 0.001        # joint ~0.053
assert 2.9 < (e[0][0]/rt[0])/(e[1][0]/rt[1]) < 3.1  # about three times

# --- commute table (synthetic): Part B dataset ---
c = table("data/cuhk_commute_synthetic.csv", ["late", "on_time"])
assert c == [[18, 102], [24, 56]]
rt, ct, n = margins(c)
assert (rt, ct, n) == ([120, 80], [42, 158], 200)
assert F(c[0][0], rt[0]) == F(15, 100)      # P(late|MTR)=0.15
assert F(c[1][0], rt[1]) == F(30, 100)      # P(late|bus/minibus)=0.30
assert F(ct[0], n) == F(21, 100)            # P(late)=0.21
assert F(60, 100)*F(15, 100) + F(40, 100)*F(30, 100) == F(21, 100)
assert abs(c[0][0]/ct[0] - 0.429) < 0.001   # P(MTR|late)~0.429

# --- factory (synthetic) ---
f = table("data/factory_synthetic.csv", ["alarm", "no_alarm"])
assert f == [[9, 1], [99, 891]]
rt, ct, n = margins(f)
assert (rt, ct, n) == ([10, 990], [108, 892], 1000)
assert F(f[0][0], rt[0]) == F(90, 100)      # P(alarm|fault)=0.90
assert F(f[0][0], ct[0]) == F(1, 12)        # P(fault|alarm)=1/12~0.083

# --- seed trial (synthetic shares/rates) ---
s = list(csv.DictReader(open("data/seed_trial_synthetic.csv")))
assert sum(float(r["share"]) for r in s) == 1.0
assert abs(sum(float(r["share"])*float(r["prob_germinate"]) for r in s) - 0.68) < 1e-12

# --- die, cards, urn, exercises (small_examples.csv) ---
sm = {(r["example"], r["quantity"]): float(r["value"])
      for r in csv.DictReader(open("data/small_examples.csv"))}
assert sm[("die", "P_gt3")] == 3/6 and abs(sm[("die", "P_gt3_given_even")] - 2/3) < 1e-12
assert abs(sm[("two_aces", "P_both_aces")] - F(4, 52)*F(3, 51)) < 1e-12
assert abs(float(F(4, 52)*F(3, 51)) - 1/221) < 1e-12
assert abs(sm[("two_aces", "P_both_aces_with_replacement")] - 1/169) < 1e-12
assert abs(sm[("three_red", "P_all_red")] - float(F(26, 52)*F(25, 51)*F(24, 50))) < 1e-12
assert abs(float(F(26, 52)*F(25, 51)*F(24, 50)) - 2/17) < 1e-12
# urn 5R3B tree paths sum to 1; second red by total probability
paths = [F(5, 8)*F(4, 7), F(5, 8)*F(3, 7), F(3, 8)*F(5, 7), F(3, 8)*F(2, 7)]
assert paths == [F(20, 56), F(15, 56), F(15, 56), F(6, 56)] and sum(paths) == 1
assert F(5, 8)*F(4, 7) + F(3, 8)*F(5, 7) == F(5, 8) == F(625, 1000)
assert sm[("urn_5r3b", "P_second_red")] == 0.625
# exercises: new numbers, separate from worked examples
assert sm[("exercise_card", "P_red_given_ace")] == 2/4
assert abs(sm[("exercise_card", "P_ace_given_red")] - 2/26) < 1e-12
assert abs(float(F(6, 10)*F(5, 9) + F(4, 10)*F(6, 9)) - 0.6) < 1e-12  # 4R6B second blue
assert sm[("exercise_urn_4r6b", "P_second_blue")] == 0.6
assert sm[("exercise_clinic", "P_symptom_given_condition")] == 40/50
assert abs(sm[("exercise_clinic", "P_condition_given_symptom")] - 40/130) < 1e-12
x = table("data/exercise_table_synthetic.csv", ["pass", "fail"])
assert x == [[72, 18], [54, 66]]
rt, ct, n = margins(x)
assert (rt, ct, n) == ([90, 120], [126, 84], 210)
assert F(x[0][0], rt[0]) == F(80, 100)      # correct P(pass|attended)=0.80
assert F(x[0][0], ct[0]) == F(4, 7)         # classmate's 72/126~0.571

# --- figure CSVs: computed from tutorial table, plotted via \addplot table ---
fig1 = [("attended", t[0][0]/sum(t[0])), ("did_not_attend", t[1][0]/sum(t[1]))]
with open("data/fig_pass_rates.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["x", "rate"])
    for i, (_, r) in enumerate(fig1, 1):
        w.writerow([i, f"{r:.6f}"])
fig2 = [("pass_given_attended", t[0][0]/sum(t[0])),
        ("attended_given_pass", t[0][0]/(t[0][0]+t[1][0]))]
with open("data/fig_two_directions.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["x", "rate"])
    for i, (_, r) in enumerate(fig2, 1):
        w.writerow([i, f"{r:.6f}"])
# figure checks: one bar per category, heights in [0,1], match slide values,
# bar denominators sum consistently with shipped table
assert len(fig1) == 2 and len(fig2) == 2
assert all(0 <= r <= 1 for _, r in fig1 + fig2)
assert [round(r, 2) for _, r in fig1] == [0.80, 0.45]
assert [round(r, 2) for _, r in fig2] == [0.80, 0.64]
assert sum(t[0]) + sum(t[1]) == 200 and t[0][0] + t[1][0] == 125

# --- expected values file ---
lines = [
    "Topic 5.6 v1.4 expected values (verify_T5_6_v14.py)",
    "tutorial: P(pass|attended)=0.80 P(pass|not)=0.45 P(attended|pass)=0.64",
    "tutorial: joint=0.40 marginal pass=0.625 gap=0.35 ratio=1.25",
    "email: P(spam|text)=0.175 P(spam|HTML)=0.058 P(text|spam)=0.569 joint=0.053",
    "commute: P(late|MTR)=0.15 P(late|bus)=0.30 P(late)=0.21 P(MTR|late)=0.429",
    "factory: P(alarm|fault)=0.90 P(fault|alarm)=0.083 (1/12)",
    "seed: P(germinate)=0.68",
    "die: 0.50 -> 2/3; two aces 1/221~0.0045 (replaced 1/169~0.0059)",
    "three red 2/17~0.118; urn second red 5/8=0.625; tree paths 20,15,15,6 /56",
    "exercises: card 0.50 vs 1/13~0.077; urn 4R6B second blue 0.60",
    "exercises: clinic 0.80 vs 4/13~0.31; table 72/90=0.80 vs 72/126=4/7~0.571",
    "figures: fig_pass_rates.csv heights 0.80,0.45; fig_two_directions.csv 0.80,0.64",
]
open("data/T5_6_v14_expected_values.txt", "w").write("\n".join(lines) + "\n")
print("verify_T5_6_v14: ALL CHECKS PASSED")
print("fig_pass_rates:", fig1)
print("fig_two_directions:", fig2)
