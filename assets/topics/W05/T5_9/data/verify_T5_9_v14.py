"""Assert every number in Topic 5.9 v1.4 (run from topic folder).

Figure protocol: the plotted CSVs in data/fig_*.csv are written by
code/screening_predictive_values.py (the same script whose output is on
the slides); this script recomputes them independently and asserts that
the shipped files, the annotations and the verbatim outputs all agree.
"""
import csv, re
from fractions import Fraction as F

def scenarios(path):
    out = {}
    for r in csv.DictReader(open(path)):
        se, sp = F(r["sensitivity"]), F(r["specificity"])
        pi, n = F(r["prevalence"]), int(r["n_total"])
        tp, fn = n * pi * se, n * pi * (1 - se)
        fp, tn = n * (1 - pi) * (1 - sp), n * (1 - pi) * sp
        out[r["scenario"]] = dict(se=se, sp=sp, pi=pi, n=n, tp=tp, fn=fn,
                                  fp=fp, tn=tn, ppv=tp / (tp + fp),
                                  npv=tn / (tn + fn))
    return out

S = scenarios("data/screening_scenarios_synthetic.csv")
E = scenarios("data/exercise_scenarios_synthetic.csv")
assert len(S) == 4 and len(E) == 5
for d in list(S.values()) + list(E.values()):
    assert d["tp"] + d["fn"] + d["fp"] + d["tn"] == d["n"]

# screening test at 1% and 10% prevalence (worked examples, table, curve)
a, b = S["screening_prev_1pct"], S["screening_prev_10pct"]
assert (a["tp"], a["fn"], a["fp"], a["tn"]) == (90, 10, 495, 9405)
assert a["tp"] + a["fp"] == 585 and a["fn"] + a["tn"] == 9415
assert a["ppv"] == F(90, 585) and abs(float(a["ppv"]) - 0.1538) < 5e-5
assert a["npv"] == F(9405, 9415) and abs(float(a["npv"]) - 0.9989) < 5e-5
assert a["fp"] / a["tp"] == F(11, 2)                      # 5.5 FP per TP
assert (a["tp"] + a["tn"]) / a["n"] == F(9495, 10000)     # accuracy 0.9495
assert (F("0.90") + F("0.95")) / 2 == F(925, 1000)        # AI "92%" average
assert (b["tp"], b["fn"], b["fp"], b["tn"]) == (900, 100, 450, 8550)
assert b["ppv"] == F(2, 3) and abs(float(b["npv"]) - 0.9884) < 5e-5
assert b["fp"] / b["tp"] == F(1, 2) and b["ppv"] > a["ppv"] > 0
# prevalence 0.1%: PPV approx 0.018, under 2%
c = E["screening_prev_0_1pct"]
assert abs(float(c["ppv"]) - 0.0177) < 5e-5 and c["ppv"] < F(2, 100)

# fraud filter and fare-gate flag (transfer + Hong Kong worked examples)
f = S["fraud_filter"]
assert (f["tp"], f["fn"], f["fp"], f["tn"]) == (95, 5, 999, 98901)
assert f["ppv"] == F(95, 1094) and abs(float(f["ppv"]) - 0.0868) < 5e-5
assert abs(float(f["fp"] / f["tp"]) - 10.52) < 0.01       # about 10.5
g = S["fare_gate_flag"]
assert (g["tp"], g["fn"], g["fp"], g["tn"]) == (92, 8, 398, 19502)
assert g["tp"] + g["fp"] == 490 and g["ppv"] == F(92, 490)
assert abs(float(g["ppv"]) - 0.1878) < 5e-5
assert abs(float(g["npv"]) - 0.9996) < 5e-5
assert abs(float(g["fp"] / g["tp"]) - 4.33) < 0.01        # about 4.3

# your-turn and exercises (separate numbers from the worked examples)
d2 = E["fare_gate_doubled"]
assert (d2["tp"], d2["fn"], d2["fp"], d2["tn"]) == (184, 16, 396, 19404)
assert d2["ppv"] == F(184, 580) and abs(float(d2["ppv"]) - 0.317) < 5e-4
e1 = E["exercise_prev_2pct"]
assert (e1["tp"], e1["fn"], e1["fp"], e1["tn"]) == (180, 20, 490, 9310)
assert abs(float(e1["ppv"]) - 0.269) < 5e-4
assert abs(float(e1["npv"]) - 0.998) < 5e-4
e3 = E["exercise_specificity_99pct"]
assert e3["fp"] == 99 and abs(float(e3["ppv"]) - 0.476) < 5e-4
e4 = E["exercise_plagiarism_flag"]
assert abs(float(e4["ppv"]) - 0.68) < 0.005

# verbatim outputs shipped contain the headline numbers, versions stated
for path in ["outputs/screening_predictive_values_r.txt",
             "outputs/screening_predictive_values_python.txt"]:
    t = open(path).read()
    for needle in ["rows in file: 4", "missing cells: 0", "TP=90", "FP=495",
                   "PPV=0.1538", "PPV=0.6667", "PPV=0.0868", "PPV=0.1878",
                   "NPV=0.9996", "FP per TP=5.50", "FP per TP=10.52",
                   "no randomness, so no seed is needed"]:
        assert needle in t, (path, needle)
assert "R version 4.3.3" in open("outputs/screening_predictive_values_r.txt").read()
pyt = open("outputs/screening_predictive_values_python.txt").read()
assert "Python 3.12.3" in pyt and "pandas 2.1.4" in pyt

# --- Figure protocol: plotted CSVs vs independent recomputation ---
tex = open("content.tex").read()
curve = [(float(r["prevalence"]), float(r["ppv"]))
         for r in csv.DictReader(open("data/fig_ppv_curve.csv"))]
assert len(curve) == 200 and abs(curve[0][0] - 0.001) < 1e-12
assert abs(curve[-1][0] - 0.20) < 1e-9
for pi, ppv in curve:  # every plotted point = Bayes formula, Se=.90 Sp=.95
    assert abs(ppv - 0.90 * pi / (0.90 * pi + 0.05 * (1 - pi))) < 1e-12
assert all(curve[i][1] < curve[i + 1][1] for i in range(len(curve) - 1))
markers = [(float(r["prevalence"]), float(r["ppv"]))
           for r in csv.DictReader(open("data/fig_ppv_markers.csv"))]
assert markers[0][0] == 0.01 and abs(markers[0][1] - float(a["ppv"])) < 1e-12
assert markers[1][0] == 0.10 and abs(markers[1][1] - float(b["ppv"])) < 1e-12
line = [(float(r["prevalence"]), float(r["sensitivity"]))
        for r in csv.DictReader(open("data/fig_sensitivity_line.csv"))]
assert line == [(0.0, 0.9), (0.2, 0.9)]                   # reference, not PPV
bars = [(int(r["position"]), float(r["tp"]), float(r["fp"]))
        for r in csv.DictReader(open("data/fig_positive_counts.csv"))]
assert [x[0] for x in bars] == [1, 2]                     # one bar per category
assert abs(bars[0][1] - 90) < 1e-9 and abs(bars[0][2] - 495) < 1e-9
assert abs(bars[1][1] - 900) < 1e-9 and abs(bars[1][2] - 450) < 1e-9
assert abs(sum(x[1] + x[2] for x in bars) - (585 + 1350)) < 1e-9  # bars sum
for path, cols in [("data/fig_ppv_curve.csv", "x=prevalence,y=ppv"),
                   ("data/fig_ppv_markers.csv", "x=prevalence,y=ppv"),
                   ("data/fig_sensitivity_line.csv", "x=prevalence,y=sensitivity"),
                   ("data/fig_positive_counts.csv", "x=position,y=tp"),
                   ("data/fig_positive_counts.csv", "x=position,y=fp")]:
    assert f"table[{cols},col sep=comma] {{{path}}}" in tex, path
for needle in [r"{$1\%$: PPV $0.15$}", r"{$10\%$: PPV $0.67$}",
               "{585 positives}", "{1,350 positives}", "{90}", "{495}",
               "{900}", "{450}", "sensitivity $0.90$ (not PPV)"]:
    assert needle in tex, needle                          # annotations = data

# --- v1.4 lint on this deck ---
assert not re.search(r"P\.\d", tex)                       # no hard-coded P.xx
for banned in ["SYNTHETIC", "Read:", "Source:", "planned", "jamovi"]:
    assert banned not in tex and banned not in open("main.tex").read(), banned
assert "instructor" not in tex.lower()
assert r"\FSVersion}{v1.4}" in open("main.tex").read()
assert tex.count(r"\FSPredict{") == 4  # every section but C.R.O.S.S. hand-off
assert r"\FSLO{W5.4" in tex and r"\FSSynthetic" in tex
assert "Prompt Card: Screening and Base Rates" in tex
assert "prompts/prompt_card.txt" in tex and "Credits and Data Sources" in tex
labels = re.findall(r"label=(fs59-[\w-]+)", tex)
assert len(labels) == len(set(labels)) == tex.count(r"\begin{frame}")
print("FIGURE CHECKS PASSED: PPV curve 200 pts = Bayes formula, markers "
      "0.1538/0.6667, bars 90+495=585 and 900+450=1350, annotations match")
print("ALL CHECKS PASSED: Topic 5.9 v1.4")
