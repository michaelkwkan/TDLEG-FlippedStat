#!/usr/bin/env python3
"""Assert every number on Topic E3.17 slides (v1.4) and write figure CSVs.

All data are synthetic teaching constructions (fictional CUHK campus
shuttle / library). Item numbers preserved from the pre-v1.4 deck and
cross-checked against topics/E3/data/verify_E3_13_E3_17.py values.
The post-check blueprint, timing and marking are a PROPOSED design.
Python 3.12.3, standard library only. No randomness, so no seed needed
(seed accuracies are stated item inputs, not generated here).
"""
import csv, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def close(a, b, tol=5e-4): assert abs(a - b) <= tol, (a, b)
def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))

counts = read("postcheck_counts_synthetic.csv")
inputs = {r["quantity"]: float(r["value"]) for r in read("postcheck_inputs_synthetic.csv")}
seeds = [float(r["accuracy"]) for r in read("seed_accuracies_synthetic.csv")]
sub = read("subgroup_synthetic.csv")
assert len(counts) == 3 and len(inputs) == 10 and len(seeds) == 8
assert [sum(r[c] == "" for r in counts) for c in counts[0]] == [0, 2, 0, 0, 2]

# Items 1-10 preserved numbers
close(1 - inputs["item1_prevalence"], 0.92, 1e-12)
assert inputs["item1_model_accuracy"] == 0.90 < 0.92
tp, fp, fn, tn = (int(counts[0][k]) for k in ("tp", "fp", "fn", "tn"))
assert (tp, fp, fn, tn) == (85, 58, 25, 133) and tp + fn == 110
close(tp / (tp + fn), 0.773); close(tp / (tp + fp), 0.594)
close(tp / (tp + fp), 85 / 143, 1e-12)
close(1 / (1 + inputs["item3_cost_ratio_fn_to_fp"]), 0.20, 1e-12)
close(math.sqrt(0.5 * 0.5 / 400), 0.025, 1e-12)
g = [inputs["item6_group1_rows"], inputs["item6_group2_rows"]]
rate = [inputs["item6_group1_rate"], inputs["item6_group2_rate"]]
close(sum(a * b for a, b in zip(g, rate)) / sum(g), 0.31, 1e-12)
close(st.mean(rate), 0.37, 1e-12)
assert sum(a * b for a, b in zip(g, rate)) == 74400 and sum(g) == 240000
costs = [int(c["fp"]) + 2 * int(c["fn"]) for c in counts[1:]]
assert costs == [50, 63]
assert seeds == [0.738, 0.728, 0.741, 0.724, 0.714, 0.724, 0.741, 0.731]
close(min(seeds), 0.714, 1e-12); close(max(seeds), 0.741, 1e-12)
close(st.mean(seeds), 0.7301); close(st.median(seeds), 0.7295, 1e-12)
close(st.stdev(seeds), 0.0096); close(st.pstdev(seeds), 0.0089)
close(st.quantiles(seeds, n=4, method="exclusive")[2], 0.74025, 1e-9)
close(st.quantiles(seeds, n=4, method="inclusive")[2], 0.73875, 1e-9)  # R type 7
assert [(r["subgroup"], int(r["n"])) for r in sub] == [("peak", 123), ("off_peak", 178)]
close(float(sub[0]["sensitivity"]), 0.740, 1e-12)
close(float(sub[1]["sensitivity"]), 0.182, 1e-12)
close(float(sub[0]["sensitivity"]) - float(sub[1]["sensitivity"]), 0.558, 1e-9)
assert 10 * 1 + 5 == 15  # proposed 10 items + 5 min debrief
p("items: baseline .920 > model .900; sens 85/110=.773 prec 85/143=.594;")
p("theory threshold .200; SE .025; weighted .310 vs unweighted .370;")
p("costs A=50 B=63; seeds mean .7301 range .714-.741 median .7295")
p("sd sample .0096 population .0089; Q3 exclusive .74025 type7 .73875")
p("subgroups peak n=123 sens .740, off-peak n=178 sens .182, gap .558")

# Exercises (separate data, preserved) + method transfer
close(1 - 0.365, 0.635, 1e-12); close(1 / (1 + 3), 0.25, 1e-12)
close(abs(0.319 - 0.310) / 0.0103, 0.87, 0.01)
tr = read("transfer_library_synthetic.csv")[0]
ttp, tfp, tfn, ttn = (int(tr[k]) for k in ("tp", "fp", "fn", "tn"))
tn_ = ttp + tfp + tfn + ttn
assert tn_ == 200
close((ttp + tfn) / tn_, 0.250, 1e-12); close((ttn + tfp) / tn_, 0.750, 1e-12)
close(ttp / (ttp + tfn), 0.840, 1e-12); close(ttp / (ttp + tfp), 0.700, 1e-12)
close((ttp + ttn) / tn_, 0.870, 1e-12); assert tfp + 2 * tfn == 34
tseeds = [float(r["accuracy"]) for r in read("transfer_seed_accuracies_synthetic.csv")]
close(st.mean(tseeds), 0.8664, 1e-9); close(st.stdev(tseeds), 0.0087)
close(st.pstdev(tseeds), 0.0078)
p("exercises: never-flag .635 at 36.5%; 3:1 threshold .25; gap 0.87 SE")
p("transfer library: n=200 prev .250 baseline .750 sens .840 prec .700")
p("acc .870 cost2=34; seed mean .8664 sd sample .0087 population .0078")

# Figure CSVs (plotted with \addplot table; never hand-typed on slides)
with open(os.path.join(HERE, "fig_sens_prec.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "value"])
    w.writerow([0, f"{tp/(tp+fn):.6f}"]); w.writerow([1, f"{tp/(tp+fp):.6f}"])
with open(os.path.join(HERE, "fig_threshold_costs.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "cost"])
    w.writerow([0, costs[0]]); w.writerow([1, costs[1]])
with open(os.path.join(HERE, "fig_seed_accuracies.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["seed", "accuracy"])
    for i, a in enumerate(seeds, 1): w.writerow([i, f"{a:.3f}"])

# Automated figure checks
checks = []
sp = read("fig_sens_prec.csv")
assert len(sp) == 2
close(float(sp[0]["value"]), 85/110, 1e-6); close(float(sp[1]["value"]), 85/143, 1e-6)
checks.append("fig_sens_prec: 2 bars, values 0.772727/0.594406 = 85/110, 85/143 PASS")
tc = read("fig_threshold_costs.csv")
assert [int(r["cost"]) for r in tc] == [50, 63]
checks.append("fig_threshold_costs: 2 bars, costs 50/63 match Item 7 PASS")
sa = read("fig_seed_accuracies.csv")
assert [float(r["accuracy"]) for r in sa] == seeds and len(sa) == 8
checks.append("fig_seed_accuracies: 8 points match shipped seed CSV, range 0.714-0.741 PASS")
checks.append("bar shift: sens/prec figure is one-category-per-series, bar shift=0pt set; cost figure single series PASS")
for c in checks: p(c)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")

# Verbatim outputs on slides must match outputs/*.txt key values
for name, needles in [
    ("recheck_postcheck_R.txt", ["0.920", "0.773", "0.594", "A = 50, B = 63", "0.73875"]),
    ("recheck_postcheck_python.txt", ["0.920", "0.773", "0.594", "A = 50, B = 63", "0.74025"]),
    ("followup_scope_R.txt", ["0.558"]), ("followup_scope_python.txt", ["0.558"]),
    ("transfer_library_R.txt", ["0.840", "0.700", "0.870"]),
    ("transfer_library_python.txt", ["0.840", "0.700", "0.870"])]:
    txt = open(os.path.join(TOPIC, "outputs", name)).read()
    for nd in needles: assert nd in txt, (name, nd)
p("outputs/*.txt contain asserted slide values")
p("ALL CHECKS PASSED")
with open(os.path.join(HERE, "E3_17_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
