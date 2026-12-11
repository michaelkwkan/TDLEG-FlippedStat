"""Assert every number in Topic 5.10 v1.4; generate figure CSVs + expected values.

Run from the topic folder: python3 data/verify_T5_10_v14.py
"""
import csv, re
from fractions import Fraction as F

def load(path):
    return {r["scenario"]: r for r in csv.DictReader(open(path))}

d = load("data/audit_counts_synthetic.csv")
ex = load("data/exercise_counts_synthetic.csv")
assert len(d) == 4 and len(ex) == 1

def vals(r):
    tp, fn, fp, tn = (int(r[k]) for k in ("tp", "fn", "fp", "tn"))
    n = int(r["population_n"])
    assert tp + fn + fp + tn == n
    # counts recover the stated row-wise rates and prevalence exactly
    assert F(tp, tp + fn) == F(r["sensitivity"]).limit_denominator(10**6)
    assert F(tn, tn + fp) == F(r["specificity"]).limit_denominator(10**6)
    assert F(tp + fn, n) == F(r["prevalence"]).limit_denominator(10**6)
    return dict(ppv=F(tp, tp + fp), npv=F(tn, tn + fn),
                acc=F(tp + tn, n), pos=tp + fp, neg=tn + fn)

v = {k: vals(r) for k, r in {**d, **ex}.items()}
A, B = v["A_general_screening"], v["B_referred_clinic"]
HK, PL, FR = v["HK_fare_flag"], v["plagiarism_flag"], v["fraud_alert_exercise"]

# headline values as printed on slides (4 dp / percentages)
def r4(x): return f"{float(x):.4f}"
assert (r4(A["ppv"]), r4(A["npv"]), r4(A["acc"])) == ("0.0876", "0.9994", "0.9005")
assert (r4(B["ppv"]), r4(B["npv"]), r4(B["acc"])) == ("0.7037", "0.9863", "0.9100")
assert (r4(PL["ppv"]), r4(PL["npv"]), r4(PL["acc"])) == ("0.4787", "0.9979", "0.9784")
assert (r4(HK["ppv"]), r4(HK["npv"]), r4(HK["acc"])) == ("0.3114", "0.9995", "0.9896")
assert float(HK["acc"]) == 0.98955                      # slide: 0.98955, about 99.0%
assert r4(FR["ppv"]) == "0.0902" and FR["ppv"] == F(99, 1098)
assert A["pos"] == 1085 and B["pos"] == 2700 and PL["pos"] == 376 and HK["pos"] == 289
assert f"{float(F(990, 1085)):.3f}" == "0.912"          # exercise: 91.2% of positives false
assert f"{float(F(199, 289)):.3f}" == "0.689"           # HK: 68.9% of flags false
assert f"{990/95:.2f}" == "10.42" and f"{800/1900:.2f}" == "0.42"   # FP per TP
# Bayes route and odds route agree with counts for A and B
for pi, vv in [(F(1, 100), A), (F(1, 5), B)]:
    bayes = F(95, 100) * pi / (F(95, 100) * pi + F(10, 100) * (1 - pi))
    odds = F(19, 2) * pi / (1 - pi)
    assert bayes == vv["ppv"] and odds / (1 + odds) == vv["ppv"]
lr = F(95, 100) / F(10, 100)
assert lr == F(19, 2) and float(lr) == 9.5
assert 1 / (1 + lr) == F(2, 21) and r4(1 / (1 + lr)) == "0.0952"   # PPV=50% prevalence
assert f"{float(F(19, 2) / 99):.4f}" == "0.0960" and float(F(19, 2) / 4) == 2.375

# Deliberate mirror swap vs Topic 5.9 (Se 0.90/Sp 0.95 there, swapped here):
# higher sensitivity but doubled false-positive rate, so PPV at 1% is lower.
lr59 = F(90, 100) / F(5, 100)
ppv59 = F(90, 100) * F(1, 100) / (F(90, 100) * F(1, 100) + F(5, 100) * F(99, 100))
assert lr59 == 18 and ppv59 == F(2, 13) and f"{float(ppv59):.3f}" == "0.154"
assert lr == F(19, 2) and A["ppv"] == F(19, 217) and A["ppv"] < ppv59
assert F(10, 100) == 2 * F(5, 100)               # false-positive rate doubled

# Sequential testing (conditional independence assumed): each + multiplies
# odds by LR+ again. A: pi=1%; B: pi=20%.
seq = {}
for name, pi in [("A", F(1, 100)), ("B", F(1, 5))]:
    odds = pi / (1 - pi)
    for k in (1, 2, 3):
        odds *= lr
        seq[(name, k)] = (odds, odds / (1 + odds))
assert f"{float(seq[('A',1)][0]):.4f}" == "0.0960"
assert f"{float(seq[('A',2)][0]):.4f}" == "0.9116" and f"{float(seq[('A',2)][1])*100:.1f}" == "47.7"
assert f"{float(seq[('A',3)][0]):.3f}" == "8.660" and f"{float(seq[('A',3)][1])*100:.1f}" == "89.6"
assert f"{float(seq[('B',2)][0]):.2f}" == "22.56" and f"{float(seq[('B',2)][1])*100:.1f}" == "95.8"
# expected counts per 10,000 in A after ++ agree with the odds route
tp2, fp2 = 100 * F(95, 100)**2, 9900 * F(10, 100)**2
assert (float(tp2), float(fp2)) == (90.25, 99.0) and tp2 / (tp2 + fp2) == seq[("A", 2)][1]
# two-positive rule: sensitivity 0.9025, specificity 0.99, missed cases 9.75%
assert F(95, 100)**2 == F(9025, 10000) and 1 - F(10, 100)**2 == F(99, 100)
assert 1 - F(95, 100)**2 == F(975, 10000)

# verbatim outputs contain the headline numbers and real versions
for f in ["outputs/audit_conditionals_r.txt", "outputs/audit_conditionals_python.txt"]:
    t = open(f).read()
    for needle in ["rows in file: 4", "missing cells: 0", "0.0876", "0.7037",
                   "0.4787", "0.3114", "0.9896", "LR+ main test 9.5000", "0.0952"]:
        assert needle in t, (f, needle)
assert "R version 4.3.3" in open("outputs/audit_conditionals_r.txt").read()
assert "Python 3.12.3" in open("outputs/audit_conditionals_python.txt").read()

# --- Figure protocol: generate plotted CSVs here, assert against shipped data ---
tex = open("content.tex").read()

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return list(csv.DictReader(open(path)))

# stacked bars of positive results, A and B: segments sum to positive-column totals
rows = [(1, 95, 990), (2, 1900, 800)]
fig = write_csv("data/fig_positive_stack.csv",
                ["position", "true_positives", "false_positives"], rows)
for r, (_, tp, fp) in zip(fig, rows):
    assert int(r["true_positives"]) + int(r["false_positives"]) == tp + fp
assert [int(r["true_positives"]) + int(r["false_positives"]) for r in fig] == [1085, 2700]
assert "table[x=position,y=true_positives,col sep=comma] {data/fig_positive_stack.csv}" in tex
assert "table[x=position,y=false_positives,col sep=comma] {data/fig_positive_stack.csv}" in tex
for needle in ["95 of 1,085", "1,900 of 2,700", "PPV 8.8", "70.4"]:
    assert needle in tex, needle

# PPV(prevalence) curve for the fixed test + marked A/B points
curve = [(i / 1000, 0.95 * (i / 1000) / (0.95 * (i / 1000) + 0.10 * (1 - i / 1000)))
         for i in range(1, 501)]
fig = write_csv("data/fig_ppv_curve.csv", ["prevalence", "ppv"],
                [(f"{x:.3f}", f"{y:.6f}") for x, y in curve])
ys = [float(r["ppv"]) for r in fig]
assert all(b > a for a, b in zip(ys, ys[1:]))           # strictly increasing (proposition)
assert abs(ys[9] - float(A["ppv"])) < 5e-7               # pi=0.01 point on curve
assert abs(ys[199] - float(B["ppv"])) < 5e-7             # pi=0.20 point on curve
pts = write_csv("data/fig_ppv_points.csv", ["prevalence", "ppv"],
                [("0.01", f"{float(A['ppv']):.6f}"), ("0.20", f"{float(B['ppv']):.6f}")])
assert [float(r["prevalence"]) for r in pts] == [0.01, 0.20]
assert "table[x=prevalence,y=ppv,col sep=comma] {data/fig_ppv_curve.csv}" in tex
assert "table[x=prevalence,y=ppv,col sep=comma] {data/fig_ppv_points.csv}" in tex
assert "coordinates {" not in tex                        # no hand-typed plot coordinates

# v1.4 lint on the deck source
for bad in ["SYNTHETIC", "Read:", "Source:", "instructor", "planned"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex)
assert "v1.4" in open("main.tex").read() and "planned" not in open("main.tex").read()
for needle in [r"\FSLO{W5.4", "prompts/audit_prompt.txt", "prompts/prompt_card.txt",
               "Deliberately Swapped", "Sequential Testing Twist",
               "code/audit_conditionals.R", "code/audit_conditionals.py",
               "outputs/audit_conditionals_r.txt", "outputs/audit_conditionals_python.txt"]:
    assert needle in tex, needle
assert tex.count(r"\FSPredict") == 4                     # one per section

# expected-values file (generated, not hand-typed)
with open("data/T5_10_v14_expected_values.txt", "w") as f:
    f.write("Topic 5.10 v1.4 expected values (generated by verify_T5_10_v14.py)\n")
    for k, vv in v.items():
        f.write(f"{k}: PPV {r4(vv['ppv'])} NPV {r4(vv['npv'])} accuracy {r4(vv['acc'])} "
                f"positives {vv['pos']} negatives {vv['neg']}\n")
    f.write(f"LR+ main test {float(lr):.4f}; prevalence for PPV=0.50 {r4(1/(1+lr))}\n")
    f.write("FP per TP: A 10.42, B 0.42; false share of positives A 0.912, HK flags 0.689\n")
    f.write("Mirror swap vs 5.9 (Se 0.90 Sp 0.95): LR+ 18, PPV at 1% 0.1538; "
            "5.10 swapped Se 0.95 Sp 0.90: LR+ 9.5, PPV at 1% 0.0876\n")
    f.write("Sequential (cond. indep.): A odds + 0.0960, ++ 0.9116 (PPV 47.7%), "
            "+++ 8.660 (PPV 89.6%); B ++ odds 22.56 (PPV 95.8%); "
            "expected ++ counts A TP 90.25 FP 99 per 10000; "
            "two-positive rule Se 0.9025 Sp 0.99 missed 9.75%\n")
print("FIGURE CHECKS PASSED: stacked positives sum 1085/2700; PPV curve strictly "
      "increasing, A/B points on curve; annotations match outputs")
print("ALL CHECKS PASSED: Topic 5.10 v1.4")
