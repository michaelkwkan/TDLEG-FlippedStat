#!/usr/bin/env python3
"""Assert every number on Topic 4.9 slides (v1.4); generate topic CSVs.

Datasets: groups/income/students/enrolments copied from topics/W04/data/
(synthetic); item counts/values transcribed from the exam items; post-check
gains synthetic (normal-quantile construction, mean 11, SD about 9, plus
3 blank non-completer rows). Figure CSVs written here, plotted with
\\addplot table; no hand-typed coordinates on slides.
"""
import csv, math, os, random, statistics as st
from statistics import NormalDist
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def close(a, b, tol=5e-3): assert abs(a - b) <= tol, (a, b)
def write(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# --- generated datasets -------------------------------------------------
write("item3_counts.csv", ["group", "joint", "total"],
      [["renter", 362, 3858], ["mortgage", 950, 4789]])
write("item4_values.csv", ["x"], [[v] for v in [3, 5, 6, 9, 12]])
gains = [round(11 + 9 * NormalDist().inv_cdf((i - 0.5) / 40), 1)
         for i in range(1, 41)]
random.Random(4909).shuffle(gains)
rows = [[i + 1, f"{g:.1f}"] for i, g in enumerate(gains)]
rows += [[41, ""], [42, ""], [43, ""]]          # non-completers: blank gain
write("postcheck_gains_synthetic.csv", ["id", "gain_points"], rows)
write("fig_pass_rates.csv", ["group_index", "pass_rate"], [[1, 82], [2, 85]])

# --- blueprint / timing -------------------------------------------------
marks = [10, 10, 15, 15, 15, 10, 15, 10]
assert sum(marks) == 100 and 5 + 0.6 * 100 + 5 == 70
assert [marks[0]+marks[4], marks[1]+marks[3],
        marks[2]+marks[6], marks[5]+marks[7]] == [25, 25, 30, 20]

# --- Items 3-6 ----------------------------------------------------------
close(362/3858, 0.0938); close(950/4789, 0.1984)
close(100*(950/4789 - 362/3858), 10.45, 0.01)
x = [3, 5, 6, 9, 12]
assert st.mean(x) == 7 and sum((v-7)**2 for v in x) == 50
close(st.stdev(x), 3.5355, 1e-4)
assert st.quantiles(x, n=4, method="inclusive") == [5.0, 6.0, 9.0]
assert (st.median(x[:2]), st.median(x[3:])) == (4, 10.5)   # median-of-halves
close(1.96*math.sqrt(0.3*0.7/400), 0.0449, 1e-4)
assert 85 - 82 == 3 and (82-81, 85-81) == (1, 4)           # truncated bars

# --- Items 7-8 from shipped CSVs ---------------------------------------
def read(name): return list(csv.DictReader(open(os.path.join(HERE, name))))
students, enrol = read("students_synthetic.csv"), read("enrolments_synthetic.csv")
joined = []
for s in students:
    m = [e for e in enrol if e["sid"] == s["sid"]]
    joined += [(s["sid"], e["course"]) for e in m] or [(s["sid"], "")]
assert len(students) == 4 and len(joined) == 5
assert [j[0] for j in joined].count("101") == 2
assert sum(1 for _, c in joined if c == "") == 2
groups = read("groups_synthetic.csv")
r = st.correlation([float(g["study_hours"]) for g in groups],
                   [float(g["score"]) for g in groups])
assert len(groups) == 45; close(r, 0.49, 0.01)
inc = [float(v["monthly_income_hkd_thousand"]) for v in read("income_synthetic.csv")]
assert len(inc) == 40; close(st.mean(inc), 34.1, 0.05)
close(st.median(inc), 28.55); close(math.exp(st.mean(map(math.log, inc))), 27.6, 0.05)

# --- post-check gain: illustrative summary and synthetic file ----------
se = 9 / math.sqrt(40); close(se, 1.42, 0.01)
close(11 - 1.96*se, 8.2, 0.05); close(11 + 1.96*se, 13.8, 0.05)
close(11 - 2.02*se, 8.1, 0.05); close(11 + 2.02*se, 13.9, 0.05)
assert 100 - 92 == 8                                        # ceiling
grows = read("postcheck_gains_synthetic.csv")
g = [float(v["gain_points"]) for v in grows if v["gain_points"] != ""]
assert len(grows) == 43 and len(g) == 40
close(st.mean(g), 11.0, 1e-9); close(st.stdev(g), 8.97, 0.01)
gse = st.stdev(g) / math.sqrt(len(g))
lo, hi = st.mean(g) - 1.96*gse, st.mean(g) + 1.96*gse
close(lo, 8.22, 0.01); close(hi, 13.78, 0.01)
write("fig_gain_interval.csv", ["y", "estimate", "lo", "hi"],
      [[1, f"{st.mean(g):.4f}", f"{lo:.4f}", f"{hi:.4f}"]])

# --- exercises (separate data from worked items) ------------------------
close(1.96*math.sqrt(0.4*0.6/625), 0.0384, 1e-4)            # transfer MOE
for gname, med, iqr in [("A", 63, 7), ("B", 67, 9), ("C", 61, 8)]:
    v = [float(v["score"]) for v in groups if v["group"] == gname]
    q = st.quantiles(v, n=4, method="inclusive")
    assert len(v) == 15 and st.median(v) == med; close(q[2]-q[0], iqr, 1e-9)

# --- figure checks -------------------------------------------------------
fig = read("fig_pass_rates.csv")
assert len(fig) == 2 and [float(v["pass_rate"]) for v in fig] == [82, 85]
fgi = read("fig_gain_interval.csv")[0]
close(float(fgi["estimate"]), st.mean(g), 1e-4)
close(float(fgi["lo"]), lo, 1e-4); close(float(fgi["hi"]), hi, 1e-4)
assert float(fgi["lo"]) < float(fgi["estimate"]) < float(fgi["hi"])

p("blueprint marks", marks, "strands 25/25/30/20 timing 5+60+5=70")
p("item3 props", round(362/3858, 4), round(950/4789, 4),
  "diff pp", round(100*(950/4789-362/3858), 2))
p("item4 mean 7 ss 50 s", round(st.stdev(x), 4), "IQR halves 6.5 inclusive 4")
p("item5 MOE", round(1.96*math.sqrt(.21/400), 4), "item6 gap 3 visible 1 vs 4")
p("item7 join rows", len(joined), "item8 r", round(r, 4),
  "income mean", round(st.mean(inc), 2), "median", st.median(inc),
  "geomean", round(math.exp(st.mean(map(math.log, inc))), 2))
p("gain illustrative SE", round(se, 4), "normal", round(11-1.96*se, 2),
  round(11+1.96*se, 2), "t39", round(11-2.02*se, 2), round(11+2.02*se, 2))
p("gain file rows 43 valid 40 mean", round(st.mean(g), 4),
  "sd", round(st.stdev(g), 4), "SE", round(gse, 4),
  "interval", round(lo, 4), round(hi, 4))
p("transfer MOE", round(1.96*math.sqrt(.24/625), 4),
  "groups A(63,7) B(67,9) C(61,8) n=15 each")
p("figures: fig_pass_rates 2 bars 82/85; fig_gain_interval endpoints match")
with open(os.path.join(HERE, "T4_9_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
print("ALL CHECKS PASSED (assertions, not prints)")
