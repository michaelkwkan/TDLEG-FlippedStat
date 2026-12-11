#!/usr/bin/env python3
"""Topic 13.6 v1.4 verification: asserts every slide number, writes all
datasets and figure CSVs, expected values and figure checks.
Python 3.12.3, standard library only. All data synthetic/invented."""
import csv, math, os, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
def close(a, b, tol=5e-5): assert abs(a-b) < tol, (a, b)
def write_csv(path, header, rows):
    with open(os.path.join(HERE, path), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# ---- quiz design (post-gate facts) ----
assert 7 + 3 == 10
close(7*0.5, 3.5)                      # all-"flawed" verdict-mark cap /10
assert 252 - 12 == 240                 # Item 2 distinct records
# Item 5
close((20+9780)/10000, 0.98); close(20/(20+80), 0.20)
close(9900/10000, 0.99); assert 20+80+120+9780 == 10000
close(100/10000, 0.01)                 # prevalence
# Item 7: Wald (normal approximation) and Wilson score intervals
p = 232/400; close(p, 0.58)
se = math.sqrt(p*(1-p)/400); close(se, 0.0246779, 1e-6)
wald = (p-1.96*se, p+1.96*se); close(wald[0], 0.5316); close(wald[1], 0.6284)
z = 1.96; d = 1+z*z/400
cen = (p+z*z/(2*400))/d
half = z*math.sqrt(p*(1-p)/400 + z*z/(4*400**2))/d
wilson = (cen-half, cen+half); close(wilson[0], 0.5311); close(wilson[1], 0.6274)

# ---- one synthetic student ----
conf = [0.9,0.8,0.8,0.7,0.7,0.6,0.6,0.9,0.8,0.5]
y    = [1,1,0,1,1,1,0,0,1,1]
close(sum(conf), 7.3); close(sum(conf)/10, 0.73); close(sum(y)/10, 0.70)
close(sum(conf)/10 - sum(y)/10, 0.03)
terms = [(q-v)**2 for q, v in zip(conf, y)]
close(sum(terms), 2.49); close(sum(terms)/10, 0.249)
close(terms[2], 0.64); close(terms[7], 0.81)
close(statistics.stdev(conf), 0.1337)   # n-1 denominator
close(statistics.pstdev(conf), 0.1269)  # n denominator
close(statistics.median(conf), 0.75)
write_csv("student_verdicts_synthetic.csv", ["item","confidence","correct"],
          [[i+1, f"{q:.2f}", v] for i, (q, v) in enumerate(zip(conf, y))])

# ---- Brier properness benchmarks (p = 0.7) ----
def exp_brier(q, p=0.7): return p*(1-q)**2 + (1-p)*q**2
close(exp_brier(0.7), 0.210); close(exp_brier(0.9), 0.250); close(exp_brier(0.5), 0.250)
close(0.9**2, 0.81); close(0.95**2, 0.9025)
qs = [i/100 for i in range(50, 101)]
assert min(qs, key=exp_brier) == 0.70  # curve minimum at honest q=p
write_csv("fig_brier_curve.csv", ["q","expected_brier"],
          [[f"{q:.2f}", f"{exp_brier(q):.6f}"] for q in qs])
write_csv("fig_brier_points.csv", ["q","expected_brier"],
          [["0.70", f"{exp_brier(0.7):.6f}"], ["0.90", f"{exp_brier(0.9):.6f}"]])

# ---- synthetic cohort bins ----
bins = [(0.55,40,24),(0.65,50,31),(0.75,50,36),(0.85,40,33),(0.95,20,17)]
def cohort_stats(b):
    N = sum(n for _,n,_ in b); K = sum(k for _,_,k in b)
    acc = K/N; mc = sum(c*n for c,n,_ in b)/N
    br = sum(k*(c-1)**2+(n-k)*c*c for c,n,k in b)/N
    return N, K, acc, mc, br
N, K, acc, mc, br = cohort_stats(bins)
assert (N, K) == (200, 141); close(acc, 0.705); close(mc, 0.725)
close(mc-acc, 0.020); close(br, 0.201)
fracs = [k/n for _,n,k in bins]
for got, want in zip(fracs, [0.60,0.62,0.72,0.825,0.85]): close(got, want)
top_se = math.sqrt(0.85*0.15/20); close(top_se, 0.0798)  # Wald binomial SE
close(math.sqrt(0.7*0.3/10), 0.1449)                     # rough noise scale
write_csv("cohort_bins_synthetic.csv", ["bin_centre","n","correct"],
          [[f"{c:.2f}", n, k] for c,n,k in bins])
write_csv("fig_calibration.csv", ["confidence_pct","correct_pct","n"],
          [[f"{100*c:.0f}", f"{100*k/n:.2f}", n] for c,n,k in bins])
write_csv("fig_cohort_bins.csv", ["bin","n","correct"],
          [[f"{100*c:.0f}", n, k] for c,n,k in bins])
assert sum(n for _,n,_ in bins) == 200 and sum(k for _,_,k in bins) == 141

# ---- Item 5 / Item 7 figures ----
write_csv("fig_item5_bars.csv", ["metric","pct"],
          [["Accuracy", "98"], ["Recall", "20"], ["All-negative", "99"]])
assert 98+20+99 == 217
write_csv("fig_item7_intervals.csv",
          ["method","estimate","lo","hi","row","errplus","errminus"],
          [["Wald", "58.00", f"{100*wald[0]:.2f}", f"{100*wald[1]:.2f}", 2,
            f"{100*wald[1]-58:.2f}", f"{58-100*wald[0]:.2f}"],
           ["Wilson", "58.00", f"{100*wilson[0]:.2f}", f"{100*wilson[1]:.2f}", 1,
            f"{100*wilson[1]-58:.2f}", f"{58-100*wilson[0]:.2f}"]])

# ---- illustrative ordinal survey counts (invented teaching example) ----
survey = [8, 22, 55, 70, 45]
assert sum(survey) == 200
cum = []
s = 0
for c in survey: s += c; cum.append(s)
assert cum == [8, 30, 85, 155, 200]
median_cat = next(i+1 for i, c in enumerate(cum) if c >= 100)
assert median_cat == 4
pcts = [100*c/200 for c in survey]
for got, want in zip(pcts, [4.0,11.0,27.5,35.0,22.5]): close(got, want)
write_csv("survey_ordinal_illustrative.csv", ["category","count","pct"],
          [[i+1, c, f"{100*c/200:.1f}"] for i, c in enumerate(survey)])
write_csv("fig_survey_ordinal.csv", ["category","count"],
          [[i+1, c] for i, c in enumerate(survey)])

# ---- exercise 3 (new numbers) ----
close((6*0.04 + 4*0.64)/10, 0.280); close(0.80-0.60, 0.20)

# ---- transfer cohort (method-transfer exercise, new file) ----
tr = [(0.55,30,18),(0.65,40,26),(0.75,60,45),(0.85,50,42),(0.95,20,18)]
N2, K2, acc2, mc2, br2 = cohort_stats(tr)
assert (N2, K2) == (200, 149); close(acc2, 0.745); close(mc2, 0.745)
close(mc2-acc2, 0.0); close(br2, 0.181)
for got, want in zip([k/n for _,n,k in tr], [0.60,0.65,0.75,0.84,0.90]): close(got, want)
close(math.sqrt(0.90*0.10/20), 0.0671)
write_csv("transfer_bins_synthetic.csv", ["bin_centre","n","correct"],
          [[f"{c:.2f}", n, k] for c,n,k in tr])

expected = f"""Topic 13.6 v1.4 expected values (synthetic/invented data only)
quiz: 10 items = 7 flawed + 3 sound (post-gate); all-flawed cap 3.5/10
item2 distinct records = 240
item5 accuracy = 0.9800 recall = 0.2000 all-negative = 0.9900
item7 p = 0.5800 Wald 95% CI = ({wald[0]:.4f}, {wald[1]:.4f}) Wilson = ({wilson[0]:.4f}, {wilson[1]:.4f})
student mean confidence = 0.7300 accuracy = 0.7000 gap = +0.0300 Brier = 0.2490
student confidence sd (n-1) = {statistics.stdev(conf):.4f} sd (n) = {statistics.pstdev(conf):.4f} median = 0.7500
brier benchmarks p=0.7: honest q=0.7 -> 0.2100 inflated q=0.9 -> 0.2500 q=0.5 -> 0.2500
cohort N = 200 correct = 141 accuracy = 0.7050 mean confidence = 0.7250 gap = +0.0200 Brier = 0.2010
cohort bin fractions = 0.6000 0.6200 0.7200 0.8250 0.8500
top-bin Wald binomial SE = {top_se:.4f}; ten-item rough noise scale = {math.sqrt(0.7*0.3/10):.4f}
survey illustrative counts = 8 22 55 70 45 (sum 200) median category = 4 pct = 4.0 11.0 27.5 35.0 22.5
exercise3 Brier = 0.2800 gap = +0.2000
transfer N = 200 correct = 149 accuracy = 0.7450 mean confidence = 0.7450 gap = 0.0000 Brier = 0.1810
transfer top-bin fraction = 0.9000 Wald SE = {math.sqrt(0.9*0.1/20):.4f}
"""
with open(os.path.join(HERE, "T13_6_v14_expected_values.txt"), "w") as f: f.write(expected)
checks = """Topic 13.6 figure checks (data/verify_T13_6_v14.py)
fig_item5_bars.csv: bars 98/20/99 match asserted Item 5 values; one bar per metric
fig_item7_intervals.csv: Wald endpoints 53.16/62.84 and Wilson 53.11/62.74 match asserted intervals
fig_brier_curve.csv: expected-Brier curve minimum at q=0.70 (honest), value 0.2100; q=0.90 point 0.2500
fig_calibration.csv: 5 points match cohort bin fractions; n labels 40/50/50/40/20 sum to 200
fig_cohort_bins.csv: n bars sum to 200, correct bars sum to 141, one bar per bin per series
fig_survey_ordinal.csv: counts 8/22/55/70/45 sum to 200, one bar per category
bar-shift: multi-series figure (cohort bins) has 5 categories per series, so one-category-per-series bar shift=0pt case not triggered
ALL ASSERTIONS PASS
"""
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f: f.write(checks)
print(expected); print("ALL ASSERTIONS PASS")
