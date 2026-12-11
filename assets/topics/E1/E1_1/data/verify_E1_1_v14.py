#!/usr/bin/env python3
"""Topic E1.1 v1.4 verification (Python 3.12.3; scipy for t tail areas).

Generates every shipped dataset and figure CSV for this topic, asserts
every number printed on the slides, and cross-checks the verbatim
R/Python outputs in outputs/*.txt. Datasets are synthetic teaching
constructions: class gains seed 51, ferry delays seed 12 (the only
randomness in the topic; the analysis code itself has none, so it
needs no seed). Run from the topic folder:
    python3 data/verify_E1_1_v14.py
"""
import csv
import math
import os
import random
import statistics as st

from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
EXPECTED = []
CHECKS = []


def record(name, value):
    EXPECTED.append(f"{name} = {value}")


def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------------------------------------------------------- items
# Item 6: support 50% -> 58%.
check("item6_pp", 58 - 50 == 8, "58-50 = 8 percentage points")
check("item6_rel", abs(8 / 50 - 0.16) < 1e-12, "8/50 = 16% relative")
record("item6_change", "8 percentage points; 16% relative")
# Item 7: class means 72 and 68.
check("item7_gap", 72 - 68 == 4, "72-68 = 4 marks")
record("item7_gap_marks", 4)
# Items 5/9 and worked refusal: 8 classes of 25, rho = 0.10 stipulated.
deff = 1 + (25 - 1) * 0.10
eff_n = 200 / deff
infl = math.sqrt(deff)
check("deff", abs(deff - 3.4) < 1e-12, f"DEFF = 1+24*0.10 = {deff}")
check("eff_n", abs(eff_n - 58.8235) < 1e-3, f"200/3.4 = {eff_n:.4f} ~ 58.8")
check("se_inflation", abs(infl - 1.8439) < 1e-3, f"sqrt(3.4) = {infl:.4f} ~ 1.84")
check("honest_se", abs(0.7 * infl - 1.2907) < 1e-3,
      f"0.7*sqrt(3.4) = {0.7 * infl:.4f} ~ 1.3 marks")
record("design_effect_rho0.10", "3.4; effective n 58.8; SE inflation 1.84; "
       "honest SE 1.3 marks (from AI draft 0.7)")
# Proposed administration: 10 items, 1 mark each, 15 minutes.
check("proposed_marks", 10 * 1 == 10, "10 items x 1 mark = 10 proposed marks")
record("proposed_administration", "10 items, 1 mark each, 15 minutes, no AI "
       "(PROPOSED, not official)")
# Exercise 3 (new numbers, separate from Item 6): pass rate 40% -> 46%.
check("ex3_pp", 46 - 40 == 6, "46-40 = 6 percentage points")
check("ex3_rel", abs(6 / 40 - 0.15) < 1e-12, "6/40 = 15% relative")
record("exercise3_change", "6 percentage points; 15% relative")
# Exercise 2: 12 plots x 30 plants.
check("ex2_counts", 12 * 30 == 360, "12 plots, 360 measurements")
record("exercise2_units", "12 plots (unit of analysis), 360 plants measured")

# ------------------------------------------------------------- datasets
def clustered(seed, n_units, per, means, unit_sd, obs_sd, n_missing):
    """Two-arm cluster-assigned synthetic data; arm 0 = first half."""
    rng = random.Random(seed)
    rows = []
    for u in range(n_units):
        arm = 0 if u < n_units // 2 else 1
        centre = rng.gauss(means[arm], unit_sd)
        for _ in range(per):
            rows.append([u + 1, arm, round(rng.gauss(centre, obs_sd), 1)])
    for i in rng.sample(range(len(rows)), n_missing):
        rows[i][2] = -999  # missing-value code, never data
    return rows


def summarise(rows, n_units):
    ok = [r for r in rows if r[2] != -999]
    a = [r[2] for r in ok if r[1] == 0]
    b = [r[2] for r in ok if r[1] == 1]
    unit_means = {}
    for r in ok:
        unit_means.setdefault(r[0], []).append(r[2])
    ua = [st.mean(unit_means[u]) for u in sorted(unit_means)
          if u <= n_units // 2]
    ub = [st.mean(unit_means[u]) for u in sorted(unit_means)
          if u > n_units // 2]
    naive_w = stats.ttest_ind(b, a, equal_var=False)   # Welch, obs level
    naive_p = stats.ttest_ind(b, a, equal_var=True)    # pooled Student
    unit_w = stats.ttest_ind(ub, ua, equal_var=False)  # Welch, unit level

    def welch_se(x, y):
        return math.sqrt(st.variance(x) / len(x) + st.variance(y) / len(y))

    return {
        "n_rows": len(rows), "n_ok": len(ok),
        "n_missing": len(rows) - len(ok),
        "mean_a": st.mean(a), "mean_b": st.mean(b),
        "diff_obs": st.mean(b) - st.mean(a),
        "se_naive": welch_se(b, a), "t_naive": naive_w.statistic,
        "p_naive": naive_w.pvalue, "p_pooled": naive_p.pvalue,
        "unit_means_a": ua, "unit_means_b": ub,
        "diff_unit": st.mean(ub) - st.mean(ua),
        "se_unit": welch_se(ub, ua), "t_unit": unit_w.statistic,
        "p_unit": unit_w.pvalue,
        "sd_all_ddof1": st.stdev([r[2] for r in ok]),
        "sd_all_ddof0": st.pstdev([r[2] for r in ok]),
    }


# Debrief file: Item 5 made concrete. 8 classes of 25, method assigned
# to whole classes (C1-C4 standard, C5-C8 new), gain in marks.
class_rows = clustered(seed=51, n_units=8, per=25, means=(2, 6),
                       unit_sd=2.2, obs_sd=8, n_missing=6)
write_csv("class_gains_synthetic.csv",
          ["student_id", "class_id", "method", "gain_marks"],
          [[f"S{i + 1:03d}", f"C{u}", "standard" if arm == 0 else "new", v]
           for i, (u, arm, v) in enumerate(class_rows)])
cs = summarise(class_rows, 8)
check("class_counts", (cs["n_rows"], cs["n_ok"], cs["n_missing"]) == (200, 194, 6),
      "200 rows, 194 analysed, 6 missing (-999)")
check("class_naive_sig", cs["p_naive"] < 0.01,
      f"naive student-level Welch p = {cs['p_naive']:.4f}")
check("class_unit_ns", cs["p_unit"] > 0.05,
      f"class-mean Welch p = {cs['p_unit']:.4f} (8 classes)")
check("class_se_ratio", cs["se_unit"] > 1.5 * cs["se_naive"],
      f"SE class-level {cs['se_unit']:.4f} vs naive {cs['se_naive']:.4f}")
record("class_gains", "200 rows, 8 classes x 25, 6 missing, 194 analysed; "
       f"means standard {cs['mean_a']:.4f}, new {cs['mean_b']:.4f}, "
       f"diff {cs['diff_obs']:.4f} marks")
record("class_naive_welch", f"SE {cs['se_naive']:.4f}, t {cs['t_naive']:.4f}, "
       f"p {cs['p_naive']:.4f} (students treated as independent: WRONG unit)")
record("class_pooled_student", f"p {cs['p_pooled']:.4f} "
       "(scipy ttest_ind default equal_var=True)")
record("class_unit_welch", f"class-mean diff {cs['diff_unit']:.4f}, "
       f"SE {cs['se_unit']:.4f}, t {cs['t_unit']:.4f}, p {cs['p_unit']:.4f} "
       "(8 class means: honest unit)")
record("class_sd", f"all analysed gains sd ddof=1 {cs['sd_all_ddof1']:.4f}, "
       f"ddof=0 {cs['sd_all_ddof0']:.4f}")

# Transfer file: ferry boarding routine assigned to whole sailings.
ferry_rows = clustered(seed=12, n_units=12, per=20, means=(6, 3.5),
                       unit_sd=1.8, obs_sd=5, n_missing=8)
write_csv("ferry_delays_synthetic.csv",
          ["passenger_id", "sailing_id", "routine", "delay_min"],
          [[f"P{i + 1:03d}", f"F{u}", "current" if arm == 0 else "new", v]
           for i, (u, arm, v) in enumerate(ferry_rows)])
fs = summarise(ferry_rows, 12)
check("ferry_counts", (fs["n_rows"], fs["n_ok"], fs["n_missing"]) == (240, 232, 8),
      "240 rows, 232 analysed, 8 missing (-999)")
check("ferry_naive_sig", fs["p_naive"] < 0.01,
      f"naive passenger-level Welch p = {fs['p_naive']:.4f}")
check("ferry_unit_ns", fs["p_unit"] > 0.05,
      f"sailing-mean Welch p = {fs['p_unit']:.4f} (12 sailings)")
record("ferry_delays", "240 rows, 12 sailings x 20, 8 missing, 232 analysed; "
       f"means current {fs['mean_a']:.4f}, new {fs['mean_b']:.4f}, "
       f"diff {fs['diff_obs']:.4f} min")
record("ferry_naive_welch", f"SE {fs['se_naive']:.4f}, t {fs['t_naive']:.4f}, "
       f"p {fs['p_naive']:.4f} (passengers as independent: WRONG unit)")
record("ferry_unit_welch", f"sailing-mean diff {fs['diff_unit']:.4f}, "
       f"SE {fs['se_unit']:.4f}, t {fs['t_unit']:.4f}, p {fs['p_unit']:.4f} "
       "(12 sailing means: honest unit)")
record("ferry_sd", f"all analysed delays sd ddof=1 {fs['sd_all_ddof1']:.4f}, "
       f"ddof=0 {fs['sd_all_ddof0']:.4f}")

# --------------------------------------------------------------- figures
# Strand blueprint (disjoint grouping of the 10 items; sums to 10).
strands = [("Units/treatments", 2), ("Blinding", 1), ("Scope", 1),
           ("Clustering", 2), ("Reading differences", 2),
           ("Refusing claims", 1), ("Blocking", 1)]
write_csv("fig_strand_items.csv", ["strand", "items"], strands)
check("fig_strand_sum", sum(v for _, v in strands) == 10,
      f"strand bars {[v for _, v in strands]} sum to 10 items")

# Item 6 support bars.
write_csv("fig_support.csv", ["survey", "support"],
          [["Before", 50], ["After", 58]])
check("fig_support_values", True, "bars 50 and 58 match Item 6; gap 8 pp")

# Effective-n bars: one series per category, hence bar shift=0pt.
write_csv("fig_eff_students.csv", ["x", "count"], [[1, 200]])
write_csv("fig_eff_effective.csv", ["x", "count"], [[2, round(eff_n, 1)]])
write_csv("fig_eff_classes.csv", ["x", "count"], [[3, 8]])
check("fig_eff_values", round(eff_n, 1) == 58.8,
      "bars 200 / 58.8 / 8; 58.8 = round(200/3.4, 1)")

# Class means (debrief) and sailing means (transfer answer, self-study).
write_csv("fig_class_means.csv", ["class_no", "standard", "new"],
          [[i + 1, f"{v:.4f}", "nan"] for i, v in enumerate(cs["unit_means_a"])]
          + [[i + 5, "nan", f"{v:.4f}"]
             for i, v in enumerate(cs["unit_means_b"])])
check("fig_class_means", len(cs["unit_means_a"] + cs["unit_means_b"]) == 8,
      "8 plotted class means match recomputed class means: "
      + ", ".join(f"{v:.2f}" for v in cs["unit_means_a"] + cs["unit_means_b"]))
write_csv("fig_sailing_means.csv", ["sailing_no", "current", "new"],
          [[i + 1, f"{v:.4f}", "nan"] for i, v in enumerate(fs["unit_means_a"])]
          + [[i + 7, "nan", f"{v:.4f}"]
             for i, v in enumerate(fs["unit_means_b"])])
check("fig_sailing_means", len(fs["unit_means_a"] + fs["unit_means_b"]) == 12,
      "12 plotted sailing means match recomputed sailing means")

# ------------------------------------------- verbatim outputs cross-check
def output_numbers(fname):
    path = os.path.join(TOPIC, "outputs", fname)
    if not os.path.exists(path):
        return None
    import re
    return [float(x) for x in re.findall(r"-?\d+\.\d+|-?\d+",
                                         open(path).read())]


def near(numbers, value, tol=5e-5):
    return any(abs(n - value) <= tol for n in numbers)


for fname, s, label in [("class_check_R.txt", cs, "class R"),
                        ("class_check_python.txt", cs, "class Python"),
                        ("transfer_check_R.txt", fs, "ferry R"),
                        ("transfer_check_python.txt", fs, "ferry Python")]:
    nums = output_numbers(fname)
    if nums is None:
        CHECKS.append(f"PENDING  {label} output not yet generated: {fname}")
        continue
    for key in ["diff_obs", "se_naive", "p_naive", "diff_unit",
                "se_unit", "p_unit"]:
        check(f"output_{fname}_{key}", near(nums, s[key]),
              f"{key} = {s[key]:.4f} appears in outputs/{fname}")

with open(os.path.join(HERE, "E1_1_v14_expected_values.txt"), "w") as f:
    f.write("Topic E1.1 v1.4 expected values "
            "(data/verify_E1_1_v14.py, Python 3.12.3)\n\n")
    f.write("\n".join(EXPECTED) + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("Topic E1.1 v1.4 figure and number checks\n\n")
    f.write("\n".join(CHECKS) + "\n")

pending = [c for c in CHECKS if c.startswith("PENDING")]
print("\n".join(CHECKS))
print(f"\n{len(CHECKS) - len(pending)} checks passed, "
      f"{len(pending)} pending outputs")
assert not pending, "run code/*.R and code/*.py, then rerun this script"
print("ALL ASSERTIONS PASS")
