# Figure data for Topic 2.5: every statistical figure is drawn by
# \addplot table from a CSV written here (mirror: code/figure_data.R).
# Run from topic folder: python3 code/figure_data.py
import csv, math, os
import pandas as pd
os.makedirs("data", exist_ok=True)
def write(name, header, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print("wrote", name, len(rows), "rows")
NAN = "nan"
# 1936 polls: Digest about 10m mailed; Gallup tens of thousands (sources
# conflict, about 50k secondary vs about 200k reached per Stephan 1938), so
# the Gallup bar at 50000 shows order of magnitude only, no precise size
write("fig_polls.csv", ["cat", "gallup", "digest"], [[1, 50000, NAN], [2, NAN, 10000000]])
# Sensor calibration recorded = 1.2*true + 5, marks at true 10/20/30
rows = []
for t in range(0, 41, 4):
    rows.append([t, t, 1.2 * t + 5, NAN, NAN])
# exact marks 10/20/30 as extra rows for the points series
rows += [[NAN, NAN, NAN, t, 1.2 * t + 5] for t in (10, 20, 30)]
write("fig_sensor.csv", ["true", "perfect", "sensor", "mark_true", "mark_sensor"], rows)
assert [1.2 * t + 5 for t in (10, 20, 30)] == [17, 29, 41]
# MSE curve: RMSE = sqrt(0.25/n + b^2), b = 0.03; marks at n=100, 1e6
rows = []
for i in range(81):
    n = 10 ** (2 + 4 * i / 80)
    rows.append([n, math.sqrt(0.25 / n + 0.0009), math.sqrt(0.25 / n), 0.03, NAN, NAN])
rows += [[NAN, NAN, NAN, NAN, n, math.sqrt(0.25 / n + 0.0009)] for n in (100, 1000000)]
write("fig_mse_curve.csv", ["n", "biased", "unbiased", "floor", "mark_n", "mark_rmse"], rows)
# Sensitivity: overall = (180 + 700q)/1000, reported 0.60, marks q=0.4/0.6
rows = [[q / 20, (180 + 700 * q / 20) / 1000, 0.60, NAN, NAN] for q in range(21)]
rows += [[NAN, NAN, NAN, q, (180 + 700 * q) / 1000] for q in (0.4, 0.6)]
write("fig_sensitivity.csv", ["q", "overall", "reported", "mark_q", "mark_overall"], rows)
# Assumption-free bounds segment 0.18-0.88 and points 0.46/0.60
write("fig_bounds.csv", ["seg_x", "seg_y", "blue_x", "blue_y", "red_x", "red_y"],
      [[0.18, 1, 0.46, 1, NAN, NAN], [0.88, 1, NAN, NAN, 0.60, 1]])
# Clinical dropout: completer means 8/5; all-randomised 6.8/4.7 (dropouts=2)
treat_all = (160 * 8 + 40 * 2) / 200; ctrl_all = (180 * 5 + 20 * 2) / 200
assert 160 + 40 == 200 and 180 + 20 == 200
write("fig_dropout.csv", ["x", "completer", "allrand"],
      [[0.82, 8, NAN], [1.18, NAN, treat_all], [1.82, 5, NAN], [2.18, NAN, ctrl_all]])
# AI test accuracy: reported 0.9*95+0.1*70, deployed 0.5*95+0.5*70
rep, dep = 0.9 * 95 + 0.1 * 70, 0.5 * 95 + 0.5 * 70
write("fig_ai_accuracy.csv", ["x", "reported", "deployed"], [[1, rep, NAN], [2, NAN, dep]])
# Split-ballot wording: 72% vs 41%, n=400 each; counts sum to 800
assert 0.72 * 400 + 0.28 * 400 == 400 and 0.41 * 400 + 0.59 * 400 == 400
write("fig_wording.csv", ["x", "a", "b", "count", "n"],
      [[1, 72, NAN, 288, 400], [2, NAN, 41, 164, 400]])
# Wording gap with unpooled Wald interval
se = math.sqrt(0.72 * 0.28 / 400 + 0.41 * 0.59 / 400)
write("fig_gap.csv", ["est", "y", "err", "zero_x", "zero_y"],
      [[0.31, 1, 1.96 * se, 0, 0.55], [NAN, NAN, NAN, 0, 1.45]])
print(f"gap 0.31 SE {se:.4f} CI ({0.31-1.96*se:.3f}, {0.31+1.96*se:.3f})")
# Survey-file figures, computed from the shipped dataset itself
d = pd.read_csv("data/survey_frame_synthetic.csv"); r = d[d.responded == 1]
assert len(d) == 1000 and len(r) == 420
hall_frame = 100 * (d.residence == "hall").mean()
hall_resp = 100 * (r.residence == "hall").mean()
# Support is wording-specific, so the second pair shows wording A only:
# respondent-only 150/210 vs frame-weighted within arm A (never pooled)
ra = r[r.wording == "A"]
sup_resp = 100 * ra.support.mean()
ph = ra.loc[ra.residence == "hall", "support"].mean()       # 96/120 = 0.80
pc = ra.loc[ra.residence == "commuter", "support"].mean()   # 54/90 = 0.60
sup_w = 100 * (0.4 * ph + 0.6 * pc)                         # 68.0
assert abs(sup_w - 68.0) < 1e-9
write("fig_dataset.csv", ["x", "frame_or_resp", "resp_or_weighted", "count", "n"],
      [[0.82, hall_frame, NAN, 400, 1000], [1.18, NAN, hall_resp, 240, 420],
       [1.82, sup_resp, NAN, 150, 210], [2.18, NAN, sup_w, NAN, NAN]])
rr_h = 100 * d.loc[d.residence == "hall", "responded"].mean()
rr_c = 100 * d.loc[d.residence == "commuter", "responded"].mean()
pa = 100 * r.loc[r.wording == "A", "support"].mean()
pb = 100 * r.loc[r.wording == "B", "support"].mean()
assert 240 + 180 == 420 and 150 + 108 == 258  # bars' counts sum to respondents/supporters
write("fig_two_biases.csv", ["x", "first", "second", "count", "n"],
      [[0.82, rr_h, NAN, 240, 400], [1.18, NAN, rr_c, 180, 600],
       [1.82, pa, NAN, 150, 210], [2.18, NAN, pb, 108, 210]])
print(f"dataset bars: hall {hall_frame:.1f}/{hall_resp:.1f} support {sup_resp:.1f}/{sup_w:.1f}")
print(f"two biases: response {rr_h:.1f}/{rr_c:.1f} wording {pa:.1f}/{pb:.1f}")
# Exercise MSE budget: variance 0.16/n, bias^2 = 0.0016
write("fig_exercise_mse.csv", ["y", "var", "bias2"],
      [[1, 0.16 / 10000, 0.0016], [2, 0.16 / 400, 0.0016]])
print("all figure-data checks passed")
