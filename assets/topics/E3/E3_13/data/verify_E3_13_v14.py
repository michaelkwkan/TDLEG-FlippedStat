#!/usr/bin/env python3
"""Re-assert every E3.13 slide number and generate figure CSVs.

Preserved numbers come from the shared verification
topics/E3/data/verify_E3_13_E3_17.py (synthetic shuttle, seed 20261210;
split seed 42). This script recomputes all count-based metrics from the
shipped data/metrics_synthetic.csv, asserts the validation-cost grid and
calibration bins against the shared expected values, writes the figure
CSVs plotted with addplot table, and asserts the exercise and
method-transfer numbers. AUC/Brier cannot be recomputed from counts;
they are asserted as shipped file values only.
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def p(s): print(s); out.append(s)
def close(a, b, tol=5e-4): assert abs(a-b) <= tol, (a, b)

rows = list(csv.DictReader(open(os.path.join(HERE, "metrics_synthetic.csv"))))
assert len(rows) == 8
for r in rows:
    for k in ("n","positives","tp","fp","fn","tn","cost_fp_plus_2fn"):
        r[k] = int(r[k])
    for k in ("threshold","accuracy","auc","brier","sensitivity","precision"):
        r[k] = float(r[k])
    assert r["tp"]+r["fp"]+r["fn"]+r["tn"] == r["n"]
    assert r["tp"]+r["fn"] == r["positives"]
    close((r["tp"]+r["tn"])/r["n"], r["accuracy"])
    close(r["tp"]/(r["tp"]+r["fn"]), r["sensitivity"])
    close(r["tp"]/(r["tp"]+r["fp"]), r["precision"])
    assert r["fp"]+2*r["fn"] == r["cost_fp_plus_2fn"]
p("metrics_synthetic.csv: 8 rows; counts sum to n, positives = TP+FN,")
p("accuracy/sensitivity/precision/cost recomputed from counts match file")

def get(scope, model, thr):
    return [r for r in rows if r["scope"]==scope and r["model"]==model
            and r["threshold"]==thr][0]
r50 = get("overall","logistic",0.5); r35 = get("overall","logistic",0.35)
assert (r50["tp"],r50["fp"],r50["fn"],r50["tn"]) == (63,33,47,158)
close(r50["accuracy"],0.734); close(r50["sensitivity"],0.573)
close(r50["precision"],0.656); close(r50["auc"],0.811); close(r50["brier"],0.170)
close(1-110/301, 0.635)                      # majority baseline accuracy
close(r50["accuracy"]-(1-110/301), 0.099)    # 9.9 points above baseline
close(47/110, 0.427)                         # misses 43% of crowded
assert (r35["tp"],r35["fp"],r35["fn"],r35["tn"]) == (85,58,25,133)
close(r35["sensitivity"],0.773); close(r35["precision"],0.594)
close((85+58)/301, 0.475); assert r35["cost_fp_plus_2fn"]==108
assert r50["cost_fp_plus_2fn"]==127
close(1/3, 0.333)                            # cost theory FN:FP = 2:1
p("test logistic thr 0.50: 63/33/47/158 acc .734 sens .573 prec .656")
p("AUC .811 Brier .170 (file values); baseline .635; gap 9.9 points")
p("test logistic thr 0.35: 85/58/25/133 sens .773 prec .594 flag 47.5%")
p("cost FP+2FN 108 vs 127 at 0.50; theory threshold 1/3 = 0.333")

tree = get("overall","tree",0.5)
close(tree["accuracy"],0.751)
assert tree["accuracy"] > r50["accuracy"] and r50["auc"] > tree["auc"]
assert r50["brier"] < tree["brier"]
p("criteria disagree: tree accuracy .751 best; logistic AUC .811 and")
p("Brier .170 best (file values, not recomputable from counts)")

# subgroups at threshold 0.50 (peak/off-peak and rain/dry partition test)
subs = {}
for name, n, prev, sens in [("peak",123,0.626,0.740),("off-peak",178,0.185,0.182),
                            ("rain",151,0.417,0.619),("dry",150,0.313,0.511)]:
    r = get(name,"logistic",0.5); subs[name]=r
    assert r["n"]==n; close(r["positives"]/n, prev); close(r["sensitivity"], sens)
assert subs["peak"]["n"]+subs["off-peak"]["n"]==301
assert subs["rain"]["n"]+subs["dry"]["n"]==301
for k in ("tp","fp","fn","tn"):
    assert subs["peak"][k]+subs["off-peak"][k]==r50[k]
    assert subs["rain"][k]+subs["dry"][k]==r50[k]
p("subgroups thr 0.50: peak n=123 prev .626 sens .740; off-peak n=178")
p("prev .185 sens .182; rain n=151 prev .417 sens .619; dry n=150")
p("prev .313 sens .511; both partitions sum to overall counts")

# validation cost grid + calibration bins: shared expected values
grid = [(0.25,72),(0.30,71),(0.35,67),(0.40,74),(0.45,79),(0.50,81)]
assert min(grid, key=lambda t: t[1]) == (0.35,67)
cal = [(115,0.125,0.087),(56,0.303,0.357),(68,0.511,0.515),
       (44,0.697,0.727),(18,0.867,0.722)]
assert sum(c[0] for c in cal)==301
p("validation cost grid .25-.50: 72/71/67/74/79/81, minimum 67 at 0.35")
p("calibration bins (n, mean predicted, observed): " + str(cal))

# figure CSVs (plotted with addplot table; never hand-typed coordinates)
with open(os.path.join(HERE,"fig_validation_cost.csv"),"w",newline="") as f:
    wtr=csv.writer(f); wtr.writerow(["threshold","cost"]); wtr.writerows(grid)
with open(os.path.join(HERE,"fig_subgroup_sensitivity.csv"),"w",newline="") as f:
    wtr=csv.writer(f); wtr.writerow(["x","sensitivity"])
    for i,name in enumerate(["peak","off-peak","rain","dry"],1):
        wtr.writerow([i, f"{subs[name]['sensitivity']:.3f}"])
with open(os.path.join(HERE,"fig_calibration.csv"),"w",newline="") as f:
    wtr=csv.writer(f); wtr.writerow(["mean_predicted","observed","n"])
    for n,mp,ob in cal: wtr.writerow([mp,ob,n])
# read-back checks: plotted points match asserted values; bars one per group
back=list(csv.DictReader(open(os.path.join(HERE,"fig_validation_cost.csv"))))
assert [(float(r["threshold"]),int(r["cost"])) for r in back]==grid
back=list(csv.DictReader(open(os.path.join(HERE,"fig_subgroup_sensitivity.csv"))))
assert len(back)==4
assert [float(r["sensitivity"]) for r in back]==[0.740,0.182,0.619,0.511]
back=list(csv.DictReader(open(os.path.join(HERE,"fig_calibration.csv"))))
assert [(int(r["n"]),float(r["mean_predicted"]),float(r["observed"]))
        for r in back]==cal
p("figure CSVs written and read back: validation cost (6 points),")
p("subgroup sensitivity (4 bars, one per subgroup), calibration (5 bins)")

# exercises (separate numbers) and method-transfer file
close(40/60,0.667); close(40/50,0.800); close(170/200,0.850)
assert 10+2*20==50; close(1/5,0.20)
p("Exercise 1: sens .667 prec .800 acc .850 cost 50; Exercise 3 thr 0.20")

trows=list(csv.DictReader(open(os.path.join(
    HERE,"transfer_canteen_synthetic.csv"))))
for r in trows:
    for k in ("n","positives","tp","fp","fn","tn"): r[k]=int(r[k])
    r["threshold"]=float(r["threshold"])
    assert r["tp"]+r["fp"]+r["fn"]+r["tn"]==r["n"]
    assert r["tp"]+r["fn"]==r["positives"]
def tget(scope,thr):
    return [r for r in trows if r["scope"]==scope and r["threshold"]==thr][0]
t40,t50=tget("overall",0.40),tget("overall",0.50)
close(t40["tp"]/(t40["tp"]+t40["fn"]),0.786); close(t40["tp"]/(t40["tp"]+t40["fp"]),0.635)
close((t40["tp"]+t40["tn"])/240,0.767); assert t40["fp"]+3*t40["fn"]==92
close(t50["tp"]/(t50["tp"]+t50["fn"]),0.619); close(t50["tp"]/(t50["tp"]+t50["fp"]),0.722)
close((t50["tp"]+t50["tn"])/240,0.783); assert t50["fp"]+3*t50["fn"]==116
for name,n,prev,sens,prec in [("lunch",140,0.450,0.762,0.667),
                              ("afternoon",100,0.210,0.857,0.563)]:
    r=tget(name,0.40); assert r["n"]==n
    close(r["positives"]/n,prev); close(r["tp"]/(r["tp"]+r["fn"]),sens)
    close(r["tp"]/(r["tp"]+r["fp"]),prec)
for k in ("tp","fp","fn","tn"):
    assert tget("lunch",0.40)[k]+tget("afternoon",0.40)[k]==t40[k]
p("transfer canteen thr 0.40: sens .786 prec .635 acc .767 cost FP+3FN 92")
p("thr 0.50: sens .619 prec .722 acc .783 cost 116; lunch n=140 prev")
p(".450 sens .762 prec .667; afternoon n=100 prev .210 sens .857 prec .563")
assert 58+4*25==158 and 33+4*47==221
p("follow-up cost FP+4FN: 158 at thr 0.35 vs 221 at 0.50, ranking same")
p("ALL CHECKS PASSED")
with open(os.path.join(HERE,"E3_13_v14_expected_values.txt"),"w") as f:
    f.write("\n".join(out)+"\n")
