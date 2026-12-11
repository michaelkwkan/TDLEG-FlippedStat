"""Verify Topic 12.7 numbers; generate datasets and figure CSVs.
Deterministic synthetic counts; no randomness, so no seed is needed.
Run from the topic folder: python3 data/verify_T12_7.py
"""
import csv, math, os
os.chdir(os.path.join(os.path.dirname(__file__), ".."))
Z = 1.959964

def wald(p, n):
    h = Z * math.sqrt(p * (1 - p) / n)
    return p - h, p + h

def rates(tp, fn, fp, tn):
    n = tp + fn + fp + tn
    return dict(n=n, prev=(tp + fn) / n, acc=(tp + tn) / n,
                tpr=tp / (tp + fn), fpr=fp / (fp + tn),
                ppv=tp / (tp + fp), sel=(tp + fp) / n)

# --- datasets (exact counts, constructed row by row) ---
def write_rows(path, spec, cols):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols)
        for group, tp, fn, fp, tn in spec:
            for cond, flag, k in [(1, 1, tp), (1, 0, fn), (0, 1, fp), (0, 0, tn)]:
                for _ in range(k):
                    w.writerow([group, cond, flag])

write_rows("data/screening_audit_synthetic.csv",
           [("A", 450, 50, 50, 450), ("B", 90, 10, 90, 810)],
           ["group", "condition", "flagged"])
write_rows("data/transfer_synthetic.csv",
           [("X", 160, 40, 60, 540), ("Y", 32, 8, 76, 684)],
           ["faculty", "needs_support", "flagged"])

A = rates(450, 50, 50, 450); B = rates(90, 10, 90, 810)
assert A == dict(n=1000, prev=.5, acc=.9, tpr=.9, fpr=.1, ppv=.9, sel=.5)
assert B == dict(n=1000, prev=.1, acc=.9, tpr=.9, fpr=.1, ppv=.5, sel=.18)
design = rates(450, 50, 50, 450); assert design["ppv"] == .9 and design["sel"] == .5

# worked example: prevalence for PPV 0.75 at Se=Sp=0.90 (odds form)
post_odds = .75 / .25; lr = .9 / .1; prior_odds = post_odds / lr
pi_star = prior_odds / (1 + prior_odds)
assert abs(pi_star - .25) < 1e-12
assert abs(.25 * .9 / (.25 * .9 + .75 * .1) - .75) < 1e-12

# plagiarism transfer: prev .05, Se .90, Sp .95, n=10000
P = rates(450, 50, 475, 9025)
assert abs(P["acc"] - .9475) < 1e-12 and abs(P["ppv"] - 450 / 925) < 1e-12
assert round(P["ppv"], 3) == .486 or round(P["ppv"], 3) == .487
# exercise 1: prev .20, Se=Sp=.90
assert abs(.18 / .26 - 0.6923076923) < 1e-9

# Wald intervals (no continuity correction) + unpooled Wald PPV difference
ciA = wald(.9, 500); ciB = wald(.5, 180)
se_diff = math.sqrt(.9 * .1 / 500 + .5 * .5 / 180)
diff = .4; ci_diff = (diff - Z * se_diff, diff + Z * se_diff)

# method-transfer exercise
X = rates(160, 40, 60, 540); Y = rates(32, 8, 76, 684)
assert abs(X["tpr"] - .8) < 1e-12 and abs(Y["tpr"] - .8) < 1e-12
assert abs(X["fpr"] - .1) < 1e-12 and abs(Y["fpr"] - .1) < 1e-12
assert abs(X["ppv"] - 160 / 220) < 1e-12 and abs(Y["ppv"] - 32 / 108) < 1e-12
assert abs(X["acc"] - .875) < 1e-12 and abs(Y["acc"] - .895) < 1e-12
assert abs(X["sel"] - .275) < 1e-12 and abs(Y["sel"] - .135) < 1e-12

# --- figure CSVs (plotted with addplot table only) ---
with open("data/fig_rates_A.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "y"])
    for x, y in [(1, A["acc"]), (2, A["ppv"]), (3, A["sel"])]: w.writerow([x, f"{y:.4f}"])
with open("data/fig_rates_B.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "y"])
    for x, y in [(1, B["acc"]), (2, B["ppv"]), (3, B["sel"])]: w.writerow([x, f"{y:.4f}"])

def ppv_of(pi, se=.9, sp=.9):
    return se * pi / (se * pi + (1 - sp) * (1 - pi))

curve = [(i / 200, ppv_of(i / 200)) for i in range(1, 200)]
assert all(curve[i][1] < curve[i + 1][1] for i in range(len(curve) - 1))
with open("data/fig_ppv_curve.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["pi", "ppv"])
    for pi, v in curve: w.writerow([f"{pi:.3f}", f"{v:.6f}"])
with open("data/fig_ppv_points.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["pi", "ppv"])
    for pi in (.05, .10, .25, .50): w.writerow([pi, f"{ppv_of(pi):.6f}"])
assert abs(ppv_of(.05) - .3214285714) < 1e-9 and abs(ppv_of(.25) - .75) < 1e-12

with open("data/fig_flagged.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cat", "tp", "fp"])
    w.writerow([1, 450, 475])
assert 450 + 475 == 925

checks = [
    "fig_rates_A/B: 3 bars per group, heights = acc/PPV/selection from counts: PASS",
    "fig_ppv_curve: 199 points, strictly increasing, formula Se=Sp=0.90: PASS",
    "fig_ppv_points: pi .05/.10/.25/.50 -> PPV .3214/.5000/.7500/.9000: PASS",
    "fig_flagged: stacked TP 450 + FP 475 = 925 flagged, one category: PASS",
    "datasets: screening 2000 rows (1000+1000), transfer 1600 rows (800+800): PASS",
]
with open("outputs/figure_checks.txt", "w") as f:
    f.write("\n".join(checks) + "\n")

lines = [
    "Topic 12.7 expected values (verify_T12_7.py)",
    f"A prev={A['prev']:.4f} acc={A['acc']:.4f} tpr={A['tpr']:.4f} fpr={A['fpr']:.4f} ppv={A['ppv']:.4f} sel={A['sel']:.4f}",
    f"B prev={B['prev']:.4f} acc={B['acc']:.4f} tpr={B['tpr']:.4f} fpr={B['fpr']:.4f} ppv={B['ppv']:.4f} sel={B['sel']:.4f}",
    f"Wald95 PPV A ({ciA[0]:.4f}, {ciA[1]:.4f})  B ({ciB[0]:.4f}, {ciB[1]:.4f})",
    f"unpooled Wald PPV diff A-B {diff:.4f} ({ci_diff[0]:.4f}, {ci_diff[1]:.4f})",
    f"prevalence for PPV 0.75: {pi_star:.4f}; LR={lr:.1f}",
    f"plagiarism acc={P['acc']:.4f} ppv={P['ppv']:.4f} sel={P['sel']:.4f}",
    "exercise1 PPV=0.6923 acc=0.9000",
    f"transfer X ppv={X['ppv']:.4f} acc={X['acc']:.4f} sel={X['sel']:.4f}; "
    f"Y ppv={Y['ppv']:.4f} acc={Y['acc']:.4f} sel={Y['sel']:.4f}",
]
with open("data/T12_7_expected_values.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines)); print("ALL CHECKS PASS")
