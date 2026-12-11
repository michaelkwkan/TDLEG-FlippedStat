"""Verify every number on Topic 1.9 v1.4 slides from the shipped CSVs.
All datasets are synthetic teaching data. Run from topic folder:
  python3 data/verify_T1_9_v14.py
Writes data/T1_9_v14_expected_values.txt."""
import csv, statistics as st, pathlib
D = pathlib.Path(__file__).parent
out = []
def load(name, col):
    rows = list(csv.DictReader(open(D / name)))
    vals = [float(r[col]) for r in rows if r[col].strip() != ""]
    return rows, vals
def rec(s): out.append(s); print(s)

# Capability probe / Part B dataset
rows, q = load("w01_quiz_synthetic.csv", "quiz_score")
_, hrs = load("w01_quiz_synthetic.csv", "study_hours")
rec(f"quiz rows={len(rows)} cols={len(rows[0])} missing_score={len(rows)-len(q)} "
    f"missing_hours={len(rows)-len(hrs)} valid_n={len(q)} sum={sum(q):.0f} "
    f"mean={st.mean(q):.4f} mean_2dp={st.mean(q):.2f} median={st.median(q):.1f} "
    f"sd_n-1={st.stdev(q):.5f} sd_n={st.pstdev(q):.5f} below60={sum(v<60 for v in q)} "
    f"wrong_blanks_zero={sum(q)/len(rows):.2f} mean-median={st.mean(q)-st.median(q):.4f} "
    f"diff_rounded={round(st.mean(q),2)-round(sum(q)/len(rows),2):.2f}")
assert (len(rows), len(q), sum(q)) == (20, 18, 1083)
assert round(st.mean(q), 2) == 60.17 and st.median(q) == 61
assert round(st.stdev(q), 5) == 10.46141 and round(st.pstdev(q), 5) == 10.16667
assert sum(v < 60 for v in q) == 8 and sum(q) / 20 == 54.15
assert round(round(st.mean(q), 2) - 54.15, 2) == 6.02

# Ecology transfer
rows, e = load("ecology_quadrats_synthetic.csv", "species_count")
rec(f"ecology rows={len(rows)} surveyed={len(e)} sum={sum(e):.0f} mean={st.mean(e):.4f} "
    f"mean_2dp={st.mean(e):.2f} median={st.median(e):.0f} wrong={sum(e)/len(rows):.1f}")
assert (len(rows), len(e), sum(e)) == (10, 9, 43)
assert round(st.mean(e), 2) == 4.78 and st.median(e) == 5 and sum(e) / 10 == 4.3

# Clinic audit
rows, bp = load("clinic_bp_synthetic.csv", "systolic_bp_mmhg")
rec(f"clinic rows={len(rows)} recorded={len(bp)} sum={sum(bp):.0f} mean={st.mean(bp):.1f} "
    f"median={st.median(bp):.0f} wrong={sum(bp)/len(rows):.2f} "
    f"diff={st.mean(bp)-sum(bp)/len(rows):.2f} ge140={sum(v>=140 for v in bp)} "
    f"pct_ge140={100*sum(v>=140 for v in bp)/len(bp):.0f}")
assert (len(rows), len(bp), sum(bp)) == (12, 10, 1310)
assert st.mean(bp) == 131.0 and st.median(bp) == 130
assert round(sum(bp) / 12, 2) == 109.17 and round(st.mean(bp) - sum(bp) / 12, 2) == 21.83
assert sum(v >= 140 for v in bp) == 2

# Suspended shares
rows, r = load("share_returns_synthetic.csv", "daily_return_percent")
rec(f"returns rows={len(rows)} recorded={len(r)} sum={sum(r):.1f} mean={st.mean(r):.2f} "
    f"median={st.median(r):.1f} wrong={sum(r)/len(rows):.2f} positive={sum(v>0 for v in r)}")
assert (len(rows), len(r)) == (8, 7) and round(sum(r), 10) == 5.6
assert round(st.mean(r), 2) == 0.80 and round(sum(r) / 8, 2) == 0.70
assert st.median(r) == 0.6 and sum(v > 0 for v in r) == 5
# Denominator-rule sensitivity quoted on the suspended-shares slides:
# declared traded-days rule (n=7) vs carried-forward 0% rule (n=8).
rec(f"returns_rule_sensitivity traded_days_n={len(r)} mean={st.mean(r):.2f} "
    f"carried_forward_n={len(rows)} mean={sum(r)/len(rows):.2f} "
    f"diff_pp={st.mean(r)-sum(r)/len(rows):.2f}")
assert round(st.mean(r) - sum(r) / len(rows), 2) == 0.10

# Exercise-only dataset (separate from worked examples)
rows, loans = load("exercise_library_loans_synthetic.csv", "loans")
rec(f"exercise_loans rows={len(rows)} recorded={len(loans)} sum={sum(loans):.0f} "
    f"mean={st.mean(loans):.2f} median={st.median(loans):.1f} wrong={sum(loans)/len(rows):.1f}")
assert (len(rows), len(loans), sum(loans)) == (10, 8, 362)
assert st.mean(loans) == 45.25 and st.median(loans) == 45.0 and sum(loans) / 10 == 36.2

# Quiz blueprint arithmetic
rec(f"blueprint items={2*5} areas=5 per_area=2")
assert 2 * 5 == 10
# --- Figure protocol: figure CSVs generated here, plotted via addplot table ---
# Clinic denominator bars: reported (blanks as zero) vs corrected (recorded only)
_, bpv = load("clinic_bp_synthetic.csv", "systolic_bp_mmhg")
clinic_fig = [(0, sum(bpv) / 12, None), (1, None, st.mean(bpv))]
with open(D / "fig_clinic_means.csv", "w") as f:
    f.write("x,reported,corrected\n")
    for x, rep, cor in clinic_fig:
        f.write(f"{x},{'nan' if rep is None else repr(rep)},{'nan' if cor is None else repr(cor)}\n")
# Returns denominator bars
_, rv = load("share_returns_synthetic.csv", "daily_return_percent")
with open(D / "fig_returns_means.csv", "w") as f:
    f.write("x,reported,corrected\n")
    f.write(f"0,{sum(rv) / 8!r},nan\n1,nan,{st.mean(rv)!r}\n")
# Quiz blueprint bars: one bar per area, counts sum to 10
blueprint = [2, 2, 2, 2, 2]
with open(D / "fig_blueprint.csv", "w") as f:
    f.write("x,items\n")
    for i, v in enumerate(blueprint):
        f.write(f"{i},{v}\n")
# Automated figure checks: plotted values match shipped data; bar counts sum n;
# one bar per category; no density figures in this deck (nothing to integrate).
def fig_rows(name):
    return list(csv.DictReader(open(D / name)))
cr = fig_rows("fig_clinic_means.csv")
assert len(cr) == 2 and abs(float(cr[0]["reported"]) - 1310 / 12) < 1e-12
assert abs(float(cr[1]["corrected"]) - 131.0) < 1e-12
rr = fig_rows("fig_returns_means.csv")
assert len(rr) == 2 and abs(float(rr[0]["reported"]) - 0.70) < 1e-12
assert abs(float(rr[1]["corrected"]) - 0.80) < 1e-12
br = fig_rows("fig_blueprint.csv")
assert len(br) == 5 and sum(int(r["items"]) for r in br) == 10
rec("figures: fig_clinic_means.csv, fig_returns_means.csv, fig_blueprint.csv "
    "generated by this script; plotted values match shipped CSVs; "
    "blueprint bars=5 sum=10; no density figures")
rec("ALL CHECKS PASSED")
(D / "T1_9_v14_expected_values.txt").write_text("\n".join(out) + "\n")
