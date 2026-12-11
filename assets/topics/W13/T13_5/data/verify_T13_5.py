#!/usr/bin/env python3
"""Generate and verify every number for Topic 13.5 (v1.4).

All datasets are original synthetic teaching constructions, built
deterministically (no randomness, so no seed is needed).  The headline
counts preserve the previously verified deck numbers: 252 rows, 12
duplicates, 240 students, outcome missing 18 (12/120 Group A, 6/120
Group B), hours missing 15, both missing 6, 213 complete cases (88.8%),
join 235 matched / 5 capstone-only / 3 second-file-only, prior-score
means 61.4 (n=222) vs 57.0 (n=18), coding faults 9/7/2.
Note: the seed-137 file with 205 complete cases belongs to Topic 13.7,
not to this deck, and is not used here.
"""
import csv
import pathlib
import statistics

HERE = pathlib.Path(__file__).parent
OUT = []


def log(s):
    OUT.append(s)


def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def paired_values(n, base):
    """n values with mean exactly base (symmetric +/- pairs)."""
    vals, deltas, i = [], [2.0, 4.0, 6.0, 8.0, 3.0, 5.0], 0
    while len(vals) + 2 <= n:
        d = deltas[i % len(deltas)]
        vals += [base + d, base - d]
        i += 1
    if len(vals) < n:
        vals.append(base)
    assert abs(statistics.fmean(vals) - base) < 1e-9
    return vals


# ---------------- capstone audit file (240 students + 12 duplicates) ----
outcome_missing = set(range(1, 13)) | set(range(121, 127))      # 12 A + 6 B
hours_missing = set(range(1, 7)) | set(range(19, 28))          # 15, overlap 6
sci_rows = set(range(44, 53))                                  # 9 text codes
sleep_sentinel = set(range(40, 47))                            # 7 x -99
age_flag = {30: 0, 31: 150}                                    # 2 implausible
prior_missing = paired_values(18, 57.0)
prior_observed = paired_values(222, 61.4)
pm = iter(prior_missing)
po = iter(prior_observed)

students = []
for i in range(1, 241):
    students.append({
        "id": f"S{i:03d}",
        "group": "A" if i <= 120 else "B",
        "faculty_code": "SCI" if i in sci_rows else str(1 + i % 4),
        "age": age_flag.get(i, 18 + i % 6),
        "sleep_hours": -99 if i in sleep_sentinel else round(5.5 + (i * 3 % 7) * 0.5, 1),
        "prior_score": next(pm) if i in outcome_missing else next(po),
        "outcome": "" if i in outcome_missing else 50 + (i * 7) % 40,
        "hours": "" if i in hours_missing else 2 + (i * 3) % 12 + 0.5 * (i % 2),
    })
raw = students + students[:12]                                  # 252 rows
header = ["id", "group", "faculty_code", "age", "sleep_hours",
          "prior_score", "outcome", "hours"]
write_csv("capstone_audit_raw_synthetic.csv", header,
          [[r[h] for h in header] for r in raw])

att_ids = [f"S{i:03d}" for i in range(6, 241)] + ["X901", "X902", "X903"]
write_csv("attendance_synthetic.csv", ["id", "sessions_attended"],
          [[a, 4 + (k * 5) % 9] for k, a in enumerate(att_ids)])

# ---------------- assertions: headline reconciliation -------------------
assert len(raw) == 252 and len({r["id"] for r in raw}) == 240
assert len(raw) - len({r["id"] for r in raw}) == 12
assert len(outcome_missing) == 18 and len(hours_missing) == 15
assert len(outcome_missing & hours_missing) == 6
complete = 240 - 18 - 15 + 6
assert complete == 213 and abs(complete / 240 - 0.8875) < 1e-12
assert sum(1 for i in outcome_missing if i <= 120) == 12
assert sum(1 for i in outcome_missing if i > 120) == 6
assert abs(12 / 120 - 0.10) < 1e-12 and abs(6 / 120 - 0.05) < 1e-12
assert len(sci_rows) == 9 and len(sleep_sentinel) == 7 and len(age_flag) == 2
affected = sci_rows | sleep_sentinel | set(age_flag)
assert len(affected) == 15          # faults 9+7+2=18, affected rows 15
assert len(att_ids) == 238 and len(set(att_ids)) == 238
matched = {r["id"] for r in students} & set(att_ids)
assert len(matched) == 235 and 240 - len(matched) == 5 and 238 - len(matched) == 3
obs_prior = [r["prior_score"] for r in students if r["outcome"] != ""]
mis_prior = [r["prior_score"] for r in students if r["outcome"] == ""]
assert len(obs_prior) == 222 and len(mis_prior) == 18
assert round(statistics.fmean(obs_prior), 1) == 61.4
assert round(statistics.fmean(mis_prior), 1) == 57.0
assert round(statistics.fmean(obs_prior) - statistics.fmean(mis_prior), 1) == 4.4
outcomes = [r["outcome"] for r in students if r["outcome"] != ""]
outcome_mean = statistics.fmean(outcomes)
prior_all = [r["prior_score"] for r in students]
sd_prior_sample = statistics.stdev(prior_all)        # n-1 denominator
sd_prior_pop = statistics.pstdev(prior_all)          # n denominator
log("rows 252; duplicates 12; students 240")
log("missing outcome 18 (A 12/120=10.0%, B 6/120=5.0%); hours 15; both 6")
log(f"complete cases 240-18-15+6=213; share {213/240:.4f} = 88.8%")
log("coding faults SCI=9, sleep -99=7, age 0/150=2; fault sum 18, affected rows 15")
log("prior mean outcome observed 61.4 (n=222); outcome missing 57.0 (n=18); gap 4.4")
log("join: second file 238 ids, matched 235, capstone-only 5, second-only 3")
log(f"outcome mean over 222 observed = {outcome_mean:.4f} (pandas skipna default)")
log(f"prior sd n-1 denominator = {sd_prior_sample:.4f}; n denominator = {sd_prior_pop:.4f}")
log("exercise 1: 500-20=480 students; 480-30-25+10=435 complete; 435/480=0.90625=90.6%")
assert 500 - 20 == 480 and 480 - 30 - 25 + 10 == 435
assert abs(435 / 480 - 0.90625) < 1e-12
log("rubric marks 2+2+2+1+1+2=10")
assert 2 + 2 + 2 + 1 + 1 + 2 == 10

# ---------------- figure CSVs (plotted with addplot table) --------------
write_csv("fig_missing_by_group.csv", ["x", "pct", "label"],
          [[1, 10.0, "10.0"], [2, 5.0, "5.0"]])
write_csv("fig_row_funnel.csv", ["x", "count"],
          [[1, 252], [2, 240], [3, 213]])
write_csv("fig_coding_faults.csv", ["x", "count"],
          [[1, 9], [2, 7], [3, 2]])
write_csv("fig_missing_partition.csv", ["x", "complete", "outcome_only",
                                        "hours_only", "both"],
          [[1, 213, 12, 9, 6]])
assert 213 + 12 + 9 + 6 == 240
write_csv("fig_prior_means.csv", ["x", "mean"], [[1, 61.4], [2, 57.0]])
write_csv("fig_rubric_marks.csv", ["x", "marks"],
          [[1, 2], [2, 2], [3, 2], [4, 1], [5, 1], [6, 2]])
write_csv("fig_join_counts.csv", ["x", "count"],
          [[1, 240], [2, 238], [3, 235]])
log("figure checks: missing-by-group 10.0/5.0 from 12/120 and 6/120; "
    "partition 213+12+9+6=240; rubric bars sum to 10; funnel 252/240/213")

# ---------------- method-transfer file (separate exercise data) ---------
t_rating_missing = set(range(1, 10))          # 9
t_minutes_missing = set(range(7, 14))         # 7, overlap 3 (ids 7,8,9)
workshop = []
for i in range(1, 93):
    workshop.append({
        "id": f"W{i:03d}",
        "mode": "online" if i % 2 else "in_person",
        "rating": "" if i in t_rating_missing else 3 + i % 3,
        "minutes": "" if i in t_minutes_missing else 20 + (i * 7) % 50,
    })
t_raw = workshop + workshop[:4]               # 96 rows, 4 duplicates
write_csv("workshop_transfer_synthetic.csv",
          ["id", "mode", "rating", "minutes"],
          [[r[h] for h in ["id", "mode", "rating", "minutes"]] for r in t_raw])
t_complete = 92 - 9 - 7 + 3
assert len(t_raw) == 96 and len({r["id"] for r in t_raw}) == 92
assert len(t_rating_missing & t_minutes_missing) == 3
assert t_complete == 79 and abs(79 / 92 - 0.8587) < 5e-5
t_ratings = [r["rating"] for r in workshop if r["rating"] != ""]
log(f"transfer: rows 96; duplicates 4; participants 92; rating missing 9; "
    f"minutes missing 7; both 3; complete 79; share {79/92:.4f} = 85.9%")
log(f"transfer rating mean over 83 observed = {statistics.fmean(t_ratings):.4f} "
    f"(pandas skipna); R mean() default returns NA")

(HERE / "T13_5_expected_values.txt").write_text("\n".join(OUT) + "\n")
print("\n".join(OUT))
print("ALL CHECKS PASSED")
