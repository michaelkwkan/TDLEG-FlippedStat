"""Assert every number in Topic 1.5 v1.4. Run from the topic folder:

    python3 data/verify_T1_5_v14.py

All datasets are synthetic teaching data shipped in data/. Illustrative
next-token probabilities and illustrative rerun values are invented for
teaching (labelled as such on the slides); they are only checked here
for internal consistency, never as measurements of any product.
Bootstrap values for Python are reproduced exactly with numpy's RNG;
R bootstrap values are read from the shipped verbatim R output, because
R and Python random streams differ even at the same seed value.
"""
import csv
import math
import statistics as st

import numpy as np
from scipy.stats import trim_mean

out = []


def show(label, value):
    out.append(f"{label} = {value}")
    print(out[-1])


def close(a, b, tol=5e-5):
    assert abs(a - b) < tol, (a, b)


# --- Quiz file: data/quiz_synthetic.csv (20 rows, blanks = missing) ---
rows = list(csv.DictReader(open("data/quiz_synthetic.csv")))
scores = [float(r["quiz_score"]) for r in rows if r["quiz_score"] != ""]
hours = [float(r["study_hours"]) for r in rows if r["quiz_score"] != ""]
assert len(rows) == 20 and len(scores) == 18
show("quiz_rows", len(rows))
show("quiz_missing_blank", len(rows) - len(scores))
show("quiz_valid_n", len(scores))
show("quiz_sum", sum(scores))
assert sum(scores) == 1083
show("quiz_mean", round(st.mean(scores), 4))          # 60.1667 -> 60.17
close(st.mean(scores), 60.1667)
show("quiz_median", st.median(scores))                # 61.0
assert st.median(scores) == 61.0
show("quiz_sd_n_minus_1", round(st.stdev(scores), 4))  # 10.4614 -> 10.46
close(st.stdev(scores), 10.4614)
show("quiz_sd_n_ddof0", round(st.pstdev(scores), 4))   # 10.1667
close(st.pstdev(scores), 10.1667)
show("quiz_trimmed_mean_10pct", trim_mean(scores, 0.1))  # 60.5
assert trim_mean(scores, 0.1) == 60.5  # floor(0.1*18)=1 removed per end
assert sorted(scores)[1:-1] and st.mean(sorted(scores)[1:-1]) == 60.5
q1, q3 = np.quantile(scores, [0.25, 0.75])  # linear = R type 7
show("quiz_Q1_type7", q1)
show("quiz_Q3_type7", q3)
assert (q1, q3) == (54.5, 65.75)
mh, ms = st.mean(hours), st.mean(scores)
r = (sum((h - mh) * (s - ms) for h, s in zip(hours, scores))
     / math.sqrt(sum((h - mh) ** 2 for h in hours)
                 * sum((s - ms) ** 2 for s in scores)))
show("quiz_corr_hours_score_n18", round(r, 4))         # -0.2394 -> -0.24
close(r, -0.2394)

# Wrong treatment audited on the slides: blanks treated as zeros.
wrong = scores + [0.0, 0.0]
show("quiz_mean_WRONG_blanks_as_zero", round(st.mean(wrong), 4))  # 54.15
assert st.mean(wrong) == 54.15
show("quiz_sd_WRONG_blanks_as_zero_1dp", round(st.stdev(wrong), 1))  # 21.0
assert round(st.stdev(wrong), 1) == 21.0
show("quiz_mean_error_correct_minus_wrong",
     round(st.mean(scores) - st.mean(wrong), 2))       # 6.02
assert round(st.mean(scores) - st.mean(wrong), 2) == 6.02

# --- Illustrative token probabilities / reruns (invented, labelled) ---
low, high = [0.62, 0.20, 0.10, 0.08], [0.34, 0.25, 0.22, 0.19]
assert round(sum(low), 10) == 1 and round(sum(high), 10) == 1
show("illustrative_low_temp_probs", low)
show("illustrative_high_temp_probs", high)
show("illustrative_candidate_values", [60.17, 60.2, 61.0, 59.8])
show("illustrative_rerun_values", [60.17, 61.0, 54.15])
show("illustrative_fabricated_survey", "2019, n=50000 (does not exist)")

# --- Transfer: clinic glucose, data/glucose_synthetic.csv ---
g = list(csv.DictReader(open("data/glucose_synthetic.csv")))
gv = [float(r["glucose_mmol_l"]) for r in g if r["glucose_mmol_l"] != ""]
assert len(g) == 10 and len(gv) == 8
show("glucose_recorded_n", len(gv))
show("glucose_missing", len(g) - len(gv))
show("glucose_sum", round(sum(gv), 4))                 # 44.8
close(sum(gv), 44.8, 1e-9)
show("glucose_mean_executed", round(st.mean(gv), 4))   # 5.60
close(st.mean(gv), 5.60, 1e-9)
show("glucose_AI_claim_illustrative", 5.90)
assert st.mean(gv + [0.0, 0.0]) < st.mean(gv)  # zeros pull mean down

# --- Transfer: Sha Tin PM2.5, data/pm25_shatin_synthetic.csv ---
p = list(csv.DictReader(open("data/pm25_shatin_synthetic.csv")))
pv = [float(r["pm25_ug_m3"]) for r in p if r["pm25_ug_m3"] != ""]
assert len(p) == 12 and len(pv) == 10
show("pm25_recorded_n", len(pv))
show("pm25_missing", len(p) - len(pv))
show("pm25_sum", sum(pv))                              # 240
assert sum(pv) == 240
show("pm25_mean_executed", st.mean(pv))                # 24.0
assert st.mean(pv) == 24.0
show("pm25_mean_WRONG_missing_as_zero", sum(pv) / 12)  # 20.0
assert sum(pv) / 12 == 20.0
show("pm25_understatement", st.mean(pv) - sum(pv) / 12)  # 4.0
assert min(pv) == 20  # claimed mean equals lowest recorded reading

# --- Exercise 5 (new data): data/exercise_queue_synthetic.csv ---
# 14 rows; queue_min in minutes; blank and -99 both mean missing.
e = list(csv.DictReader(open("data/exercise_queue_synthetic.csv")))
ev = [float(r["queue_min"]) for r in e
      if r["queue_min"] != "" and float(r["queue_min"]) != -99]
assert len(e) == 14 and len(ev) == 11
show("exercise_queue_rows", len(e))
show("exercise_queue_missing_blank_or_minus99", len(e) - len(ev))
show("exercise_queue_valid_n", len(ev))
show("exercise_queue_sum", sum(ev))                    # 114
assert sum(ev) == 114
show("exercise_queue_mean", round(st.mean(ev), 4))     # 10.3636 -> 10.36
close(st.mean(ev), 10.3636)
show("exercise_queue_median", st.median(ev))           # 10
assert st.median(ev) == 10
show("exercise_queue_sd_n_minus_1", round(st.stdev(ev), 4))  # 2.9077
close(st.stdev(ev), 2.9077)
show("exercise_queue_AI_claim_missing_as_zero",
     round(sum(ev) / 14, 4))                           # 8.1429 -> 8.14
close(sum(ev) / 14, 8.1429)

# --- Bootstrap: Python reproduced exactly; R read from shipped output ---
x = np.array(scores, dtype=float)
rng = np.random.default_rng(2026)
boot = rng.choice(x, size=(1000, len(x)), replace=True).mean(axis=1)
show("bootstrap_python_mean_of_means", round(float(boot.mean()), 4))
close(float(boot.mean()), 60.1816)
show("bootstrap_python_sd_of_means_ddof1",
     round(float(boot.std(ddof=1)), 4))
close(float(boot.std(ddof=1)), 2.3922)
bq = np.quantile(boot, [0.025, 0.975])
show("bootstrap_python_percentiles_2.5_97.5",
     [round(float(v), 4) for v in bq])
close(float(bq[0]), 55.3319)
close(float(bq[1]), 64.5000)
py_first8 = [f"{v:.2f}" for v in boot[:8]]
show("bootstrap_python_first8", py_first8)
# Theoretical scale: sd / sqrt(n) with the n-denominator sd.
show("bootstrap_theoretical_sd_over_sqrt_n",
     round(st.pstdev(scores) / math.sqrt(18), 4))      # 2.3963
close(st.pstdev(scores) / math.sqrt(18), 2.3963)

r_out = open("outputs/quiz_recompute_r.txt").read()
py_out = open("outputs/quiz_recompute_python.txt").read()
for needle in ["rows read: 20", "missing quiz_score: 2", "valid n: 18",
               "sum = 1083.00", "mean = 60.1667", "median = 61.0000",
               "10.4614", "60.5000", "54.5000", "65.7500", "-0.2394",
               "B = 1000, seed = 2026"]:
    assert needle in r_out and needle in py_out, needle
assert "numpy std (ddof=0, n denominator) = 10.1667" in py_out
for needle in ["mean of bootstrap means = 60.2395",
               "sd of bootstrap means = 2.3662", "55.5528, 64.7222"]:
    assert needle in r_out, needle
for needle in ["mean of bootstrap means = 60.1816",
               "sd of bootstrap means (ddof=1) = 2.3922",
               "55.3319, 64.5000"]:
    assert needle in py_out, needle
r_first8 = r_out.split("first 8 bootstrap means:")[1].split()
show("bootstrap_R_first8_from_output", r_first8)
assert r_first8 != py_first8  # same seed value, different RNG streams
# Figure CSVs (drawn with pgfplots addplot table) must match sources:
tex = open("content.tex").read()
assert "coordinates {" not in tex  # no hand-typed plot coordinates
ft = list(csv.DictReader(open("data/fig_temperature.csv")))
assert abs(sum(float(r["low"]) for r in ft) - 1) < 1e-12
assert abs(sum(float(r["high"]) for r in ft) - 1) < 1e-12
fc = list(csv.DictReader(open("data/fig_candidates.csv")))
assert [float(r["value"]) for r in fc] == [54.15, 59.8, 61.0, 60.17]
fd = list(csv.DictReader(open("data/fig_pm25_dots.csv")))
assert sorted(float(r["pm25"]) for r in fd) == sorted(pv)
assert len(fd) == 10  # one point per recorded reading
for name, expect in [("data/fig_bootstrap_r.csv", r_first8),
                     ("data/fig_bootstrap_python.csv", py_first8)]:
    got = [f"{float(r['value']):.2f}"
           for r in csv.DictReader(open(name))]
    assert got == expect, (name, got, expect)
show("figure_csvs_match_sources", "temperature/candidates/pm25/bootstrap")
show("bootstrap_R_mean_of_means_from_output", 60.2395)
show("bootstrap_R_sd_of_means_from_output", 2.3662)
show("bootstrap_R_percentiles_from_output", [55.5528, 64.7222])

print("ALL CHECKS PASSED: Topic 1.5 v1.4")
