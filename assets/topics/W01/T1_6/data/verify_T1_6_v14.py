#!/usr/bin/env python3
"""Verify every number in Topic 1.6 (v1.4) from the shipped topic data.

Reads data/w01_quiz_synthetic.csv, data/clinic_waits_synthetic.csv and
data/minibus_headways_synthetic.csv (all synthetic teaching data),
asserts the values shown on the slides, and writes
data/T1_6_v14_expected_values.txt. Run from the topic folder:
    python3 data/verify_T1_6_v14.py
"""
import csv
import math
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def show(label, value):
    out.append(f"{label} = {value}")
    print(out[-1])


def approx(a, b, tol=5e-5):
    assert abs(a - b) < tol, (a, b)


# --- Quiz file: 20 rows, 18 scores, 2 blanks (blank = missing, no -99) ---
rows = list(csv.DictReader(open(os.path.join(HERE, "w01_quiz_synthetic.csv"))))
cells = [r["quiz_score"] for r in rows]
scores = [float(c) for c in cells if c != ""]
assert len(rows) == 20 and len(scores) == 18 and cells.count("") == 2
assert all(float(r["study_hours"]) > 0 for r in rows)  # no missing hours
show("quiz_rows", len(rows)); show("quiz_COUNT", len(scores))
show("quiz_COUNTA", sum(c != "" for c in cells))
show("quiz_COUNTBLANK", cells.count(""))
show("quiz_SUM", sum(scores)); approx(sum(scores), 1083)
show("quiz_mean", round(st.mean(scores), 4)); approx(st.mean(scores), 60.1667)
show("quiz_mean_2dp", round(st.mean(scores), 2))
srt = sorted(scores)
show("quiz_sorted", [int(v) for v in srt])
show("quiz_median_middle_two", (srt[8], srt[9]))
show("quiz_median", st.median(scores)); assert st.median(scores) == 61
show("quiz_STDEV_S", round(st.stdev(scores), 4))
approx(st.stdev(scores), 10.4614)
show("quiz_STDEV_P", round(st.pstdev(scores), 4))
approx(st.pstdev(scores), 10.1667)
show("quiz_sum_sq_dev", sum((v - st.mean(scores)) ** 2 for v in scores))
show("quiz_MIN_MAX", (min(scores), max(scores)))
# Wrong treatments shown on slides
wrong = scores + [0.0, 0.0]
show("quiz_mean_blanks_as_zero_WRONG", round(st.mean(wrong), 4))
approx(st.mean(wrong), 54.15)
show("quiz_STDEV_S_blanks_as_zero_WRONG_1dp", round(st.stdev(wrong), 1))
show("quiz_median_blanks_as_zero_WRONG", st.median(wrong))
assert st.median(wrong) == 59.0  # fingerprint alongside mean 54.15, SD 21.0
show("quiz_mean_drop_from_zeros", round(st.mean(scores) - st.mean(wrong), 2))
absent = list(cells); absent[absent.index("")] = "absent"
show("quiz_with_absent_COUNT_COUNTA_COUNTBLANK",
     (len(scores), sum(c != "" for c in absent), absent.count("")))
assert absent.count("") == 1
# Bands / pivot table
bands = {}
for v in scores:
    bands.setdefault(int(v // 10) * 10, []).append(v)
counts = [len(bands[b]) for b in sorted(bands)]
means = [st.mean(bands[b]) for b in sorted(bands)]
show("band_counts", counts); assert counts == [1, 1, 6, 7, 2, 1]
show("band_means", [round(m, 4) for m in means])
show("band_50s_sum_mean", (sum(bands[50]), round(st.mean(bands[50]), 4)))
show("weighted_grand_mean", round(
    sum(len(bands[b]) * st.mean(bands[b]) for b in bands) / 18, 4))
show("unweighted_band_means_WRONG", round(st.mean(means), 4))
approx(st.mean(means), 58.7222)
show("weighted_minus_unweighted", round(st.mean(scores) - st.mean(means), 2))
# First five rows (hand-check subset)
first5 = [float(c) for c in cells[:5]]
show("first5", [int(v) for v in first5])
assert first5 == [82, 68, 56, 66, 53]
show("first5_sum_mean_median", (sum(first5), st.mean(first5),
                                st.median(first5)))
show("first5_deviations", [int(v - 65) for v in first5])
show("first5_sum_sq_dev", sum((v - 65) ** 2 for v in first5))
show("first5_STDEV_S", round(st.stdev(first5), 4))
show("first5_STDEV_P", round(st.pstdev(first5), 4))
# Quartiles: linear interpolation (R type 7 / numpy linear / Excel
# QUARTILE.INC) versus R type 6 / Excel QUARTILE.EXC, computed directly.
def quantile_type7(v, p):
    h = (len(v) - 1) * p; lo = math.floor(h)
    return v[lo] + (h - lo) * (v[min(lo + 1, len(v) - 1)] - v[lo])
def quantile_type6(v, p):
    h = (len(v) + 1) * p; lo = math.floor(h)
    return v[lo - 1] + (h - lo) * (v[lo] - v[lo - 1])
q_inc = [quantile_type7(srt, p) for p in (0.25, 0.5, 0.75)]
q_exc = [quantile_type6(srt, p) for p in (0.25, 0.5, 0.75)]
show("quartiles_INC_type7_linear", q_inc); assert q_inc == [54.5, 61.0, 65.75]
show("quartiles_EXC_type6", q_exc); assert q_exc == [54.0, 61.0, 66.5]

# --- Clinic waits: 10 appointments, 8 recorded, 2 blank ---
crows = list(csv.DictReader(open(os.path.join(
    HERE, "clinic_waits_synthetic.csv"))))
waits = [float(r["wait_min"]) for r in crows if r["wait_min"] != ""]
assert len(crows) == 10 and len(waits) == 8
show("clinic_rows_COUNT_COUNTBLANK", (len(crows), len(waits), 2))
show("clinic_waits", [int(v) for v in waits])
show("clinic_sum_mean_median", (sum(waits), st.mean(waits),
                                st.median(waits)))
assert sum(waits) == 148 and st.mean(waits) == 18.5
assert st.median(waits) == 17.5
show("clinic_mean_blanks_as_zero_WRONG", sum(waits) / 10)

# --- Minibus headways: 18 scheduled, 12 morning + 4 evening, 2 cancelled ---
mrows = list(csv.DictReader(open(os.path.join(
    HERE, "minibus_headways_synthetic.csv"))))
morning = [float(r["headway_min"]) for r in mrows if r["period"] == "morning"]
evening = [float(r["headway_min"]) for r in mrows if r["period"] == "evening"]
headways = morning + evening
assert len(mrows) == 18 and len(morning) == 12 and len(evening) == 4
assert sum(1 for r in mrows if r["status"] == "cancelled") == 2
show("minibus_morning_n_sum_mean", (len(morning), sum(morning),
                                    st.mean(morning)))
show("minibus_evening_n_sum_mean", (len(evening), sum(evening),
                                    st.mean(evening)))
show("minibus_weighted_grand_mean", st.mean(headways))
show("minibus_median", st.median(headways))
assert st.mean(headways) == 7.0 and st.median(headways) == 6.5
show("minibus_unweighted_WRONG", (st.mean(morning) + st.mean(evening)) / 2)
show("minibus_blanks_as_zero_WRONG", round(sum(headways) / 18, 4))


# --- Figure data (same script as the numbers; slides use addplot table) ---
def write_fig(name, header, rows_):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows_)
    show(f"figure_csv_{name}_rows", len(rows_))

# Histogram / pivot / weights: band counts must sum to n; density integrates to 1
band_rows = [(b + 5, len(bands[b]), round(st.mean(bands[b]), 4),
              round(len(bands[b]) / (len(scores) * 10), 8))
             for b in sorted(bands)]
assert sum(r[1] for r in band_rows) == len(scores) == 18
assert abs(sum(r[3] * 10 for r in band_rows) - 1.0) < 1e-6
write_fig("fig_quiz_bands.csv",
          ["band_mid", "count", "band_mean", "density"], band_rows)
show("figure_bands_sum_n", sum(r[1] for r in band_rows))
show("figure_density_integral", round(sum(r[3] * 10 for r in band_rows), 6))
# Dot plots: points must match the data exactly, with stacking levels
def stacked(values):
    seen, rows_ = {}, []
    for v in sorted(values):
        seen[v] = seen.get(v, 0) + 1
        rows_.append((int(v), seen[v]))
    return rows_
score_rows = stacked(scores)
assert [r[0] for r in score_rows] == [int(v) for v in srt]
write_fig("fig_quiz_scores.csv", ["score", "stack"], score_rows)
first5_rows = stacked(first5)
assert sorted(r[0] for r in first5_rows) == [53, 56, 66, 68, 82]
write_fig("fig_first5_scores.csv", ["score", "stack"], first5_rows)
# Mean/median annotation lines (values asserted against outputs above)
write_fig("fig_quiz_annotations.csv", ["mean_x", "median_x", "y"],
          [(round(st.mean(scores), 4), st.median(scores), 0),
           (round(st.mean(scores), 4), st.median(scores), 9)])
write_fig("fig_first5_annotations.csv", ["mean_x", "median_x", "y"],
          [(st.mean(first5), st.median(first5), 0),
           (st.mean(first5), st.median(first5), 2)])
# Two-bar comparisons (nan pattern gives each bar its own colour/legend)
def two_bar(name, col_a, val_a, col_b, val_b):
    write_fig(name, ["x", col_a, col_b],
              [(0, round(val_a, 4), "nan"), (1, "nan", round(val_b, 4))])
two_bar("fig_blank_vs_zero.csv", "correct", st.mean(scores),
        "zeros", st.mean(wrong))
two_bar("fig_sd_compare.csv", "stdev_s", st.stdev(scores),
        "stdev_p", st.pstdev(scores))
two_bar("fig_clinic_means.csv", "correct", st.mean(waits),
        "claimed", sum(waits) / 10)
two_bar("fig_minibus_groups.csv", "morning", st.mean(morning),
        "evening", st.mean(evening))
# Weighted grand-mean line for the minibus chart
write_fig("fig_minibus_weighted.csv", ["x", "weighted"],
          [(-0.55, st.mean(headways)), (1.55, st.mean(headways))])
# Three candidate minibus means, squared deviations, count reconciliation,
# predict-pivot band sizes, even-n median points
write_fig("fig_minibus_candidates.csv", ["x", "weighted", "unweighted", "zeros"],
          [(0, st.mean(headways), "nan", "nan"),
           (1, "nan", (st.mean(morning) + st.mean(evening)) / 2, "nan"),
           (2, "nan", "nan", round(sum(headways) / 18, 4))])
sq_rows = [(i, int((v - 65) ** 2)) for i, v in enumerate(first5)]
assert sum(r[1] for r in sq_rows) == 524
write_fig("fig_squared_deviations.csv", ["x", "sq_dev"], sq_rows)
write_fig("fig_count_reconciliation.csv", ["x", "scores", "blanks"],
          [(0, len(scores), len(rows) - len(scores))])
assert len(scores) + (len(rows) - len(scores)) == len(rows)
write_fig("fig_predict_bands.csv", ["x", "low_band", "high_band"],
          [(0, len(bands[30]), "nan"), (1, "nan", len(bands[60]))])
write_fig("fig_median_middle.csv", ["score", "y"],
          [(srt[8], 1), (st.median(scores), 1), (srt[9], 1)])
show("figure_annotations_mean_median",
     (round(st.mean(scores), 2), st.median(scores)))

with open(os.path.join(HERE, "T1_6_v14_expected_values.txt"), "w") as f:
    f.write("Expected values for Topic 1.6 (v1.4)\n")
    f.write("Generated by verify_T1_6_v14.py from the shipped synthetic "
            "CSVs in this folder.\n\n")
    f.write("\n".join(out) + "\n")
print("All Topic 1.6 v1.4 assertions passed; wrote "
      "T1_6_v14_expected_values.txt")
