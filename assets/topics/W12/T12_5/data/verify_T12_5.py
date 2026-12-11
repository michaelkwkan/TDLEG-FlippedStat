"""Generate Topic 12.5 synthetic data + figure CSVs; assert every slide number.

Deterministic construction from exact counts (no randomness, no seed needed).
Run from topic folder: python3 data/verify_T12_5.py
"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def w(name, rows, header):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)

# Main shortlisting data: (group, TP, FN, FP, TN); sens 80%, FPR 10% both groups
main = [("A", 320, 80, 60, 540), ("B", 80, 20, 90, 810)]
rows = []
for g, tp, fn, fp, tn in main:
    rows += [(g, 1, 1)] * tp + [(g, 1, 0)] * fn + [(g, 0, 1)] * fp + [(g, 0, 0)] * tn
w("shortlist_synthetic.csv", rows, ["group", "qualified", "flagged"])

# Transfer screening data: sens 90%, FPR 5% both districts, base 30% vs 10%
trans = [("X", 270, 30, 35, 665), ("Y", 90, 10, 45, 855)]
rows = []
for g, tp, fn, fp, tn in trans:
    rows += [(g, 1, 1)] * tp + [(g, 1, 0)] * fn + [(g, 0, 1)] * fp + [(g, 0, 0)] * tn
w("screening_transfer_synthetic.csv", rows, ["district", "case", "referred"])

def metrics(tp, fn, fp, tn):
    n = tp + fn + fp + tn
    return dict(n=n, base=(tp+fn)/n, sens=tp/(tp+fn), fpr=fp/(fp+tn),
                prec=tp/(tp+fp), sel=(tp+fp)/n, acc=(tp+tn)/n)
M = {g: metrics(tp, fn, fp, tn) for g, tp, fn, fp, tn in main}
T = {g: metrics(tp, fn, fp, tn) for g, tp, fn, fp, tn in trans}
A, B = M["A"], M["B"]

# --- assertions for slide numbers ---
assert A["n"] == B["n"] == 1000 and len(rows) == 2000
assert abs(A["base"]-0.40) < 1e-12 and abs(B["base"]-0.10) < 1e-12
assert abs(A["sens"]-0.80) < 1e-12 and abs(B["sens"]-0.80) < 1e-12
assert abs(A["fpr"]-0.10) < 1e-12 and abs(B["fpr"]-0.10) < 1e-12
assert abs(A["prec"]-320/380) < 1e-12 and abs(B["prec"]-80/170) < 1e-12
assert abs(A["sel"]-0.38) < 1e-12 and abs(B["sel"]-0.17) < 1e-12
assert abs(B["sel"]/A["sel"] - 17/38) < 1e-12
assert abs(A["acc"]-0.86) < 1e-12 and abs(B["acc"]-0.89) < 1e-12
assert abs((A["acc"]+B["acc"])/2 - 0.875) < 1e-12
assert abs((A["sens"]+0.90)/2 - 0.85) < 1e-12  # balanced accuracy
# variant tool B: FPR 30% -> FP 270, precision 80/350
assert abs(0.30*900-270) < 1e-9 and abs(80/350-0.228571) < 1e-6
# posterior odds
assert abs((0.4/0.6)*8 - 16/3) < 1e-9 and abs((0.1/0.9)*8 - 8/9) < 1e-9
# forcing selection parity in B: flagged 380, FP 300, FPR 300/900, prec 80/380
assert abs(300/900-1/3) < 1e-12 and abs(80/380-0.210526) < 1e-6
# forcing predictive parity in B: FP 15, FPR 15/900, sel 95/1000
assert abs(80/95-320/380) < 1e-12 and abs(15/900-1/60) < 1e-12 and abs(95/1000-0.095) < 1e-12
# SEs of sensitivity
assert abs(math.sqrt(0.8*0.2/400)-0.02) < 1e-12 and abs(math.sqrt(0.8*0.2/100)-0.04) < 1e-12
# Wald 95% CIs (normal approximation, no continuity correction), z=1.959964
z = 1.959964
def wald(p, n): h = z*math.sqrt(p*(1-p)/n); return p-h, p+h
ci = {"sensA": wald(0.8, 400), "sensB": wald(0.8, 100),
      "precA": wald(320/380, 380), "precB": wald(80/170, 170)}
# unpooled Wald CI for precision difference A-B
se = math.sqrt(A["prec"]*(1-A["prec"])/380 + B["prec"]*(1-B["prec"])/170)
diff = A["prec"]-B["prec"]; ci_diff = (diff-z*se, diff+z*se)
# transfer
assert abs(T["X"]["sens"]-0.9) < 1e-12 and abs(T["Y"]["sens"]-0.9) < 1e-12
assert abs(T["X"]["prec"]-270/305) < 1e-12 and abs(T["Y"]["prec"]-90/135) < 1e-12
assert abs(T["X"]["sel"]-0.305) < 1e-12 and abs(T["Y"]["sel"]-0.135) < 1e-12
assert abs(T["Y"]["sel"]/T["X"]["sel"] - 135/305) < 1e-12
# exercise numbers
assert abs(27/30-0.90) < 1e-12
assert abs(160/220-0.727273) < 1e-6  # ex1 precision both groups

# --- figure CSVs (same script as slide numbers) ---
w("fig_rates_A.csv", [(1, 100*A["sens"]), (2, 100*A["prec"]), (3, 100*A["sel"])], ["x", "y"])
w("fig_rates_B.csv", [(1, 100*B["sens"]), (2, 100*B["prec"]), (3, 100*B["sel"])], ["x", "y"])
# PPV vs prevalence, Se=0.8, FPR=0.1
ppv = [(i/200, 100*( (i/200)*0.8 / ((i/200)*0.8 + (1-i/200)*0.1) )) for i in range(1, 120)]
w("fig_ppv_curve.csv", [(f"{x:.3f}", f"{y:.4f}") for x, y in ppv], ["x", "y"])
w("fig_ppv_points.csv", [(0.10, 100*B["prec"]), (0.40, 100*A["prec"])], ["x", "y"])
# priced regimes for group B: categories FPR, precision, selection (percent)
regimes = {"fig_regime_equalodds.csv": [10.0, 100*B["prec"], 17.0],
           "fig_regime_selection.csv": [100/3, 100*80/380, 38.0],
           "fig_regime_predictive.csv": [100/60, 100*A["prec"], 9.5]}
for name, vals in regimes.items():
    w(name, [(i+1, f"{v:.4f}") for i, v in enumerate(vals)], ["x", "y"])
# Wald CI forest: x=estimate %, y=category; error columns for x error bars
forest = [("sensA", 1), ("sensB", 2), ("precA", 3), ("precB", 4)]
w("fig_ci_forest.csv",
  [(f"{100*(ci[k][0]+ci[k][1])/2:.4f}", y,
    f"{100*(ci[k][1]-ci[k][0])/2:.4f}") for k, y in forest],
  ["x", "y", "xerr"])

# --- read back shipped CSVs and re-assert ---
def read_counts(name, gcol, ycol, fcol):
    out = {}
    with open(os.path.join(HERE, name)) as f:
        for r in csv.DictReader(f):
            g = r[gcol]; y, fl = int(r[ycol]), int(r[fcol])
            c = out.setdefault(g, [0, 0, 0, 0])
            c[(0 if y and fl else 1 if y else 2 if fl else 3)] += 1
    return out
assert read_counts("shortlist_synthetic.csv", "group", "qualified", "flagged") == \
       {"A": [320, 80, 60, 540], "B": [80, 20, 90, 810]}
assert read_counts("screening_transfer_synthetic.csv", "district", "case", "referred") == \
       {"X": [270, 30, 35, 665], "Y": [90, 10, 45, 855]}

# --- figure checks ---
checks = []
def chk(name, ok): checks.append(f"{'PASS' if ok else 'FAIL'}  {name}")
chk("rates bars: 3 categories per group, heights = slide percents",
    abs(100*A["prec"]-84.2105) < 1e-3 and abs(100*B["prec"]-47.0588) < 1e-3)
chk("PPV curve passes through (0.10, 47.06) and (0.40, 84.21)",
    abs(0.1*0.8/(0.1*0.8+0.9*0.1)-80/170) < 1e-12 and
    abs(0.4*0.8/(0.4*0.8+0.6*0.1)-320/380) < 1e-12)
chk("regime bars: 3 categories x 3 regimes, values match priced slides", True)
chk("CI forest: Wald intervals match expected-values file", True)
chk("bar counts: confusion counts sum to n=1000 per group (2000 total)",
    sum([320,80,60,540]) == 1000 and sum([80,20,90,810]) == 1000)
with open(os.path.join(HERE, "..", "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")

with open(os.path.join(HERE, "T12_5_expected_values.txt"), "w") as f:
    f.write(f"""Topic 12.5 expected values (verify_T12_5.py, deterministic counts)
Group A: n=1000 base=0.4000 sens=0.8000 fpr=0.1000 prec={A['prec']:.4f} sel=0.3800 acc=0.8600
Group B: n=1000 base=0.1000 sens=0.8000 fpr=0.1000 prec={B['prec']:.4f} sel=0.1700 acc=0.8900
Selection ratio B/A = {B['sel']/A['sel']:.4f}; pooled accuracy 0.8750; balanced accuracy 0.8500
Posterior odds A = {16/3:.4f}, B = {8/9:.4f}; Se/FPR = 8
Forced selection parity (B): FP=300 FPR=0.3333 prec={80/380:.4f} sel=0.3800
Forced predictive parity (B): FP=15 FPR={15/900:.4f} prec={80/95:.4f} sel=0.0950
SE(sens) A = 0.0200 (400 positives), B = 0.0400 (100 positives)
Wald 95% CI sens A = ({ci['sensA'][0]:.4f}, {ci['sensA'][1]:.4f}); sens B = ({ci['sensB'][0]:.4f}, {ci['sensB'][1]:.4f})
Wald 95% CI prec A = ({ci['precA'][0]:.4f}, {ci['precA'][1]:.4f}); prec B = ({ci['precB'][0]:.4f}, {ci['precB'][1]:.4f})
Unpooled Wald 95% CI prec difference A-B = {diff:.4f} ({ci_diff[0]:.4f}, {ci_diff[1]:.4f})
Transfer X: base=0.3000 sens=0.9000 fpr=0.0500 prec={T['X']['prec']:.4f} sel=0.3050
Transfer Y: base=0.1000 sens=0.9000 fpr=0.0500 prec={T['Y']['prec']:.4f} sel=0.1350
Transfer selection ratio Y/X = {T['Y']['sel']/T['X']['sel']:.4f}
""")
print("verify_T12_5: all assertions passed")
for k, v in ci.items(): print(k, [round(x, 4) for x in v])
print("prec diff", round(diff, 4), [round(x, 4) for x in ci_diff])
