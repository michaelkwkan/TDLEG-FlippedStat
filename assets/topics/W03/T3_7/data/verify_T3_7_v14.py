#!/usr/bin/env python3
"""Assert every number on Topic 3.7 slides (style v1.4).

Dataset provenance: data/survey_sleep_commute_synthetic.csv is an exact copy
of topics/W02/data/w02_survey_synthetic.csv (60 synthetic rows; sleep missing
as 3 blanks + 1 'unknown', commute missing as 2 x -99), copied into this
topic's data/ folder so the deck is self-contained. Constructed/clinic/
finance/exercise aggregates are invented teaching numbers shipped as summary
CSVs in this folder. Writes T3_7_v14_expected_values.txt next to this script.
Run: python3 data/verify_T3_7_v14.py  (from the topic folder)
"""
import csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
lines = []
def log(s):
    lines.append(s); print(s)
def close(a, b, tol=5e-4):
    assert abs(a - b) < tol, (a, b)

rows = list(csv.DictReader(open(os.path.join(
    HERE, "survey_sleep_commute_synthetic.csv"))))
sleep = [float(r["sleep_hours"]) for r in rows
         if r["sleep_hours"] not in ("", "unknown")]
comm = [float(r["commute_min"]) for r in rows if r["commute_min"] != "-99"]
both = [r for r in rows if r["sleep_hours"] not in ("", "unknown")
        and r["commute_min"] != "-99"]
bs = [float(r["sleep_hours"]) for r in both]
bc = [float(r["commute_min"]) for r in both]
assert len(rows) == 60
assert sum(r["sleep_hours"] == "" for r in rows) == 3
assert sum(r["sleep_hours"] == "unknown" for r in rows) == 1
assert sum(r["commute_min"] == "-99" for r in rows) == 2
assert (len(sleep), len(comm), len(both)) == (56, 58, 54)
assert 56 + 58 - 60 == 54                      # overlap bound, equality
assert (56 - 54, 58 - 54, 60 - 54 - 2 - 4) == (2, 4, 0)   # Venn counts
log("survey: file=60 sleep valid=56 (3 blank + 1 unknown) "
    "commute valid=58 (2 x -99) both=54; bound 56+58-60=54 (equality)")
close(st.mean(sleep), 6.91, 0.005); assert st.median(sleep) == 7.0
close(st.stdev(sleep), 0.83, 0.005); close(st.stdev(sleep), 0.831, 0.001)
assert (min(sleep), max(sleep), round(sum(sleep), 1)) == (5.2, 9.0, 386.8)
close(st.mean(comm), 45.45, 0.005); assert st.median(comm) == 45.5
log(f"available-case: sleep mean={st.mean(sleep):.2f} median=7.0 "
    f"sd={st.stdev(sleep):.3f} range=[5.2,9.0] total=386.8 (n=56); "
    f"commute mean={st.mean(comm):.2f} median=45.5 (n=58)")
close(st.mean(bs), 6.93, 0.005); close(st.stdev(bs), 0.820, 0.001)
close(st.mean(bc), 44.59, 0.005); assert st.median(bc) == 45.0
close(st.stdev(bc), 20.459, 0.001); close(st.stdev(comm), 20.178, 0.001)
r = st.correlation(bs, bc); close(r, 0.25, 0.005)
log(f"complete-case (both valid, n=54): sleep mean={st.mean(bs):.2f} "
    f"sd={st.stdev(bs):.3f}; commute mean={st.mean(bc):.2f} median=45.0 "
    f"sd={st.stdev(bc):.3f}; r={r:.2f}")
# sensitivity bounds, missing sleep assumed in [4, 10] h
lo, hi = (386.8 + 16) / 60, (386.8 + 40) / 60
close(lo, 6.71, 0.005); close(hi, 7.11, 0.005)
log(f"sensitivity bounds [4,10] h: [{lo:.2f}, {hi:.2f}] around 6.91")
# mean-filling audit
ss = sum((v - st.mean(sleep)) ** 2 for v in sleep)
close(ss, 37.96, 0.005)
s_obs, s_fill = math.sqrt(ss / 55), math.sqrt(ss / 59)
close(s_fill, 0.802, 0.001); close(s_fill / s_obs, math.sqrt(55 / 59), 1e-12)
close(math.sqrt(55 / 59), 0.966, 0.001)
se_o, se_f = s_obs / math.sqrt(56), s_fill / math.sqrt(60)
close(se_o, 0.111, 0.001); close(se_f, 0.104, 0.001)
close(100 * (1 - se_f / se_o), 6.7, 0.05)
hist = [sum(a <= x < a + 1 for x in sleep) for a in range(5, 10)]
assert hist == [7, 19, 25, 4, 1] and hist[1] + 4 == 23
log(f"mean-fill: SS={ss:.2f} sd {s_obs:.3f}->{s_fill:.3f} "
    f"(factor {math.sqrt(55/59):.3f}); naive SE {se_o:.3f}->{se_f:.3f} "
    f"({100*(1-se_f/se_o):.1f}% smaller); hist {hist}, bin [6,7) 19->23")
# numpy ddof comparison printed by the Python code
close(st.pstdev(sleep), 0.823, 0.001)
log(f"sleep sd ddof=0: {st.pstdev(sleep):.3f} vs ddof=1: {s_obs:.3f}")
# constructed example (summary CSV)
overall = (80 * 7.0 + 20 * 5.5) / 100
close(overall, 6.7, 1e-12); close(7.0 - overall, 0.3, 1e-12)
log("constructed: 80x7.0 + 20x5.5 -> overall 6.7, complete-case bias +0.3")
# clinic (summary CSV)
close((96 * 8.0 + 24 * 2.0) / 120, 6.8, 1e-12)
close((96 * 8.0 - 24 * 5) / 120, 5.4, 1e-12)
close((96 * 8.0 + 24 * 15) / 120, 9.4, 1e-12)
log("clinic: CC 8.0 (n=96/120); scenario overall 6.8; bounds [-5,15] "
    "-> [5.4, 9.4] mmHg")
# finance (summary CSV)
f = math.sqrt(39 / 49); close(f, 0.892, 0.001)
close(1.20 * f, 1.07, 0.005)
close(1.20 / math.sqrt(40), 0.190, 0.001)
close(1.20 * f / math.sqrt(50), 0.151, 0.001)
close(100 * (1 - (1.20 * f / math.sqrt(50)) / (1.20 / math.sqrt(40))),
      20, 0.5)
log(f"finance: factor sqrt(39/49)={f:.3f}, sd 1.20%->{1.20*f:.2f}%, "
    "naive SE 0.190%->0.151% (about 20% smaller)")
# correlation/slope mean-fill check (synthetic check data, caution slide)
xs = [2, 4, 5, 7, 8, 10, 11, 13]; yo = [3, 5, 6, 9, 10, 13, 14, 17]
ym = [4, 8, 12, 15]
def slope_corr(X, Y):
    mx, my = st.mean(X), st.mean(Y)
    return (sum((a - mx) * (b - my) for a, b in zip(X, Y))
            / sum((a - mx) ** 2 for a in X)), st.correlation(X, Y)
b_cc, r_cc = slope_corr(xs, yo)
b_x, r_x = slope_corr(xs + [st.mean(xs)] * 4, yo + ym)
b_y, r_y = slope_corr(xs + [3, 6, 9, 12], yo + [st.mean(yo)] * 4)
close(b_x, b_cc, 1e-12); assert abs(b_y) < abs(b_cc)
assert abs(r_x) < abs(r_cc) and abs(r_y) < abs(r_cc)
log(f"mean-fill check: CC slope={b_cc:.4f} r={r_cc:.3f}; fill X slope "
    f"unchanged r={r_x:.3f}; fill Y slope={b_y:.4f} r={r_y:.3f}")
# exercises (separate data from worked examples; summary CSV)
close(10.46 * math.sqrt(17 / 19), 9.89, 0.005)  # 9.894 from stated s
close(math.sqrt(17 / 19), 0.946, 0.001)
assert max(0, 180 + 170 - 200) == 150
tot2 = 43 * 142
close(tot2 / 48, 127.2, 0.05); close((tot2 + 5 * 300) / 48, 158.5, 0.05)
log(f"exercises: quiz filled sd=10.46*sqrt(17/19)="
    f"{10.46*math.sqrt(17/19):.2f}; overlap bound 150; exercise-minutes "
    f"bounds [0,300] -> [{tot2/48:.1f}, {(tot2+1500)/48:.1f}] min")


# ---- figure CSVs (script-generated; slides plot these via \addplot table) ----
def write_fig(name, header, rows_):
    with open(os.path.join(HERE, name), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows_)
    return name
figs = []
figs.append(write_fig("fig_analysed_n.csv", ["pos", "n"],
    [[1, len(both)], [2, len(comm)], [3, len(sleep)], [4, len(rows)]]))
figs.append(write_fig("fig_correlation.csv", ["x", "y"], [[f"{r:.4f}", 0]]))
figs.append(write_fig("fig_constructed_cc.csv", ["pos", "mean"], [[1, 7.0]]))
figs.append(write_fig("fig_constructed_all.csv", ["pos", "mean"], [[2, overall]]))
figs.append(write_fig("fig_bounds_sleep_interval.csv", ["x", "y"],
    [[f"{lo:.4f}", 0], [f"{hi:.4f}", 0]]))
figs.append(write_fig("fig_bounds_sleep_points.csv", ["x", "y"],
    [[f"{lo:.4f}", 0], [f"{st.mean(sleep):.4f}", 0], [f"{hi:.4f}", 0]]))
c_lo, c_hi = (96 * 8.0 - 24 * 5) / 120, (96 * 8.0 + 24 * 15) / 120
figs.append(write_fig("fig_bounds_clinic_interval.csv", ["x", "y"],
    [[c_lo, 0], [c_hi, 0]]))
figs.append(write_fig("fig_bounds_clinic_points.csv", ["x", "y"],
    [[c_lo, 0], [6.8, 0], [8.0, 0], [c_hi, 0]]))
figs.append(write_fig("fig_spike.csv", ["centre", "observed", "invented"],
    [[a + 0.5, h, 4 if a == 6 else 0] for a, h in zip(range(5, 10), hist)]))
figs.append(write_fig("fig_naive_se_honest.csv", ["pos", "se"], [[1, f"{se_o:.4f}"]]))
figs.append(write_fig("fig_naive_se_filled.csv", ["pos", "se"], [[2, f"{se_f:.4f}"]]))
figs.append(write_fig("fig_finance.csv", ["pos", "honest", "filled"],
    [[1, 1.20, f"{1.20 * f:.4f}"], [2, f"{1.20 / math.sqrt(40):.4f}",
      f"{1.20 * f / math.sqrt(50):.4f}"]]))
# automated figure checks: read back, one bar per category, sums, data match
def read_fig(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))
an = read_fig("fig_analysed_n.csv")
assert len({d["pos"] for d in an}) == len(an) == 4          # one bar/category
assert [int(d["n"]) for d in an] == [54, 58, 56, 60]       # match shipped data
sp = read_fig("fig_spike.csv")
assert len({d["centre"] for d in sp}) == len(sp) == 5
assert sum(int(d["observed"]) for d in sp) == 56            # bar counts sum to n
assert sum(int(d["invented"]) for d in sp) == 4
assert sum(int(d["observed"]) + int(d["invented"]) for d in sp) == 60
assert [int(d["observed"]) for d in sp] == hist             # points match data
close(float(read_fig("fig_correlation.csv")[0]["x"]), r, 1e-4)
bp = [float(d["x"]) for d in read_fig("fig_bounds_sleep_points.csv")]
close(bp[0], lo, 1e-4); close(bp[1], st.mean(sleep), 1e-4); close(bp[2], hi, 1e-4)
cp = [float(d["x"]) for d in read_fig("fig_bounds_clinic_points.csv")]
assert cp == [5.4, 6.8, 8.0, 9.4]
close(float(read_fig("fig_constructed_all.csv")[0]["mean"]), 6.7, 1e-12)
fin = read_fig("fig_finance.csv")
close(float(fin[0]["filled"]), 1.07, 0.005); close(float(fin[1]["honest"]), 0.190, 0.001)
# annotations match verbatim outputs
out_r = open(os.path.join(HERE, "..", "outputs", "missing_data_r.txt")).read()
out_p = open(os.path.join(HERE, "..", "outputs", "missing_data_python.txt")).read()
for token in ["rows in file: 60", "complete cases (both valid): 54",
              "mean = 6.91", "mean = 6.93", "[6.71, 7.11]",
              "sd 0.831 (n=56) -> 0.802 (n=60)"]:
    assert token in out_r and token in out_p, token
log("figures: " + ", ".join(figs) + " generated; bar sums, category "
    "uniqueness, data match and output-annotation checks PASS; "
    "no density figures in this deck (integral check vacuous)")

with open(os.path.join(HERE, "T3_7_v14_expected_values.txt"), "w") as fh:
    fh.write("\n".join(lines) + "\nALL CHECKS PASSED\n")
print("ALL CHECKS PASSED")
