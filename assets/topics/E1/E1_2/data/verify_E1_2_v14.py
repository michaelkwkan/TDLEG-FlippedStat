#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.2 v1.4. Synthetic data only.

Generates the shipped CSVs and figure CSVs, reads them back, and asserts
all slide numbers (drink trial, transfer exercise, figure checks).
No randomness is used, so no seed is needed (jitter is a fixed cycle).
"""
import csv, math, re, statistics as st
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

# --- Drink trial (preserved verified synthetic data, n=20/arm) ---
drink = [6,48,64,25,3,36,50,67,6,4,56,50,78,64,35,31,105,30,18,8]
placebo = [18,19,8,15,23,33,42,21,-27,33,-18,12,-19,16,-3,21,95,15,36,-16]
assert len(drink) == len(placebo) == 20
close(st.mean(drink), 39.2); close(st.mean(placebo), 16.2)
close(st.stdev(drink), 28.1, 0.05); close(st.stdev(placebo), 26.9, 0.05)
close(st.median(drink), 35.5); close(st.median(placebo), 17.0)
diff = st.mean(drink) - st.mean(placebo); close(diff, 23.0)
se = math.sqrt(st.variance(drink)/20 + st.variance(placebo)/20)
close(se, 8.69, 0.01)
vt, vp = st.variance(drink)/20, st.variance(placebo)/20
welch_df = (vt+vp)**2 / (vt**2/19 + vp**2/19)
close(welch_df, 37.92, 0.01)
mult = stats.t.ppf(0.975, welch_df); close(mult, 2.02, 0.01)
lo, hi = diff - mult*se, diff + mult*se
close(lo, 5.4, 0.05); close(hi, 40.6, 0.05)
w = stats.ttest_ind(drink, placebo, equal_var=False)
p = stats.ttest_ind(drink, placebo, equal_var=True)
close(w.statistic, 2.65, 0.01); close(w.pvalue, 0.0118, 0.0005)
close(p.statistic, w.statistic, 1e-9)          # equal n: same t
close(p.df, 38.0); close(p.pvalue, 0.0118, 0.0005)
close(p.confidence_interval().low, 5.41, 0.01)
close(p.confidence_interval().high, 40.59, 0.01)
# ddof contrast quoted on defaults slide
close(st.pstdev(drink), 27.4, 0.05); close(st.pstdev(placebo), 26.2, 0.05)
log(f"drink trial: means {st.mean(drink):.1f} vs {st.mean(placebo):.1f} s, "
    f"SDs {st.stdev(drink):.1f}/{st.stdev(placebo):.1f}, medians 35.5/17.0, "
    f"diff {diff:.1f}, SE {se:.2f}, Welch df {welch_df:.2f}, t {w.statistic:.2f}, "
    f"p {w.pvalue:.4f}, Welch 95% CI ({lo:.1f}, {hi:.1f}); "
    f"pooled df 38, p {p.pvalue:.4f}, CI (5.41, 40.59); "
    f"population SDs (ddof=0) {st.pstdev(drink):.1f}/{st.pstdev(placebo):.1f}")

# Ship + read back the student CSV
csv_path = HERE / "drink_trial_synthetic.csv"
with csv_path.open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["runner_id", "group", "improvement"])
    for i, v in enumerate(drink, 1): wr.writerow([i, "drink", v])
    for i, v in enumerate(placebo, 21): wr.writerow([i, "placebo", v])
with csv_path.open(newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 40 and [int(r["runner_id"]) for r in rows] == list(range(1, 41))
assert all(r["improvement"] != "" for r in rows)
by = {g: [float(r["improvement"]) for r in rows if r["group"] == g]
      for g in ("drink", "placebo")}
assert by["drink"] == [float(v) for v in drink]
assert by["placebo"] == [float(v) for v in placebo]
log("drink_trial_synthetic.csv shipped in data/: 40 rows, 20/20, no missing, read-back exact")

# --- Figure CSVs (same script; plotted via \\addplot table) ---
jit = [-0.18, -0.09, 0.0, 0.09, 0.18]  # fixed cycle, no randomness
with (HERE / "fig_points.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["placebo_x", "placebo_y", "drink_x", "drink_y"])
    for i in range(20):
        wr.writerow([f"{1+jit[i%5]:.2f}", placebo[i], f"{2+jit[i%5]:.2f}", drink[i]])
with (HERE / "fig_points.csv").open(newline="") as f:
    pr = list(csv.DictReader(f))
assert [float(r["placebo_y"]) for r in pr] == [float(v) for v in placebo]
assert [float(r["drink_y"]) for r in pr] == [float(v) for v in drink]
log("fig_points.csv: 20+20 plotted points match shipped data exactly (PASS)")

with (HERE / "fig_means.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "mean"])
    wr.writerow([1, f"{st.mean(placebo):.1f}"]); wr.writerow([2, f"{st.mean(drink):.1f}"])
log("fig_means.csv: mean markers 16.2 (placebo), 39.2 (drink) (PASS)")

bins = list(range(-40, 121, 20))
def counts(x): return [sum(1 for v in x if bins[i] <= v < bins[i+1])
                       for i in range(len(bins)-1)]
cd, cp = counts(drink), counts(placebo)
assert cd == [0,0,6,5,4,4,0,1] and cp == [1,4,7,6,1,0,1,0]
assert sum(cd) == sum(cp) == 20
with (HERE / "fig_hist.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["bin_mid", "placebo_count", "drink_count"])
    for i in range(8):
        wr.writerow([(bins[i]+bins[i+1])//2, cp[i], cd[i]])
log(f"fig_hist.csv: 8 bins width 20 s, counts placebo {cp} drink {cd}, "
    f"each sums to 20, one bar per bin per panel (PASS)")

with (HERE / "fig_ci.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["y", "estimate", "err_minus", "err_plus"])
    wr.writerow([1, f"{diff:.2f}", f"{diff-lo:.2f}", f"{hi-diff:.2f}"])
log(f"fig_ci.csv: estimate {diff:.1f}, Welch 95% CI ({lo:.2f}, {hi:.2f}) (PASS)")

# --- Method-transfer dataset: nap vs control, reaction-time improvement (ms) ---
nap = [42,18,55,30,12,48,36,22,60,28,44,16,38,52,24,34,46,20]
control = [20,8,28,14,2,32,18,10,36,12,24,6,22,30,16,4,26,12]
assert len(nap) == len(control) == 18
close(st.mean(nap), 34.7, 0.05); close(st.mean(control), 17.8, 0.05)
close(st.stdev(nap), 14.4, 0.05); close(st.stdev(control), 10.1, 0.05)
tdiff = st.mean(nap) - st.mean(control); close(tdiff, 16.9, 0.05)
tw = stats.ttest_ind(nap, control, equal_var=False)
tp = stats.ttest_ind(nap, control, equal_var=True)
close(tw.statistic, 4.09, 0.01); close(tw.df, 30.50, 0.01)
close(tw.confidence_interval().low, 8.49, 0.01)
close(tw.confidence_interval().high, 25.40, 0.01)
close(tp.df, 34.0); close(tp.confidence_interval().low, 8.53, 0.01)
close(tp.confidence_interval().high, 25.36, 0.01)
tpath = HERE / "transfer_nap_trial_synthetic.csv"
with tpath.open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["student_id", "group", "improvement_ms"])
    for i, v in enumerate(nap, 1): wr.writerow([i, "nap", v])
    for i, v in enumerate(control, 19): wr.writerow([i, "control", v])
with tpath.open(newline="") as f:
    trows = list(csv.DictReader(f))
assert len(trows) == 36
assert [float(r["improvement_ms"]) for r in trows if r["group"] == "nap"] == \
       [float(v) for v in nap]
log(f"transfer nap trial: 36 rows 18/18, means {st.mean(nap):.1f} vs "
    f"{st.mean(control):.1f} ms, SDs {st.stdev(nap):.1f}/{st.stdev(control):.1f}, "
    f"diff {tdiff:.1f}, Welch t {tw.statistic:.2f} df {tw.df:.1f} "
    f"CI (8.49, 25.40); pooled df 34 CI (8.53, 25.36)")

# --- Other slide arithmetic ---
assert 40 * 5 == 200 and 2 * 2 == 4 and 20 + 20 == 40
log("slide arithmetic: 40 runners x 5 laps = 200 measurements; 2x2 factorial = 4 treatments")

# --- Source guards (scoped lint) ---
tex = (TOPIC / "content.tex").read_text()
main = (TOPIC / "main.tex").read_text()
assert "\\FSVersion}{v1.4}" in main and "planned" not in main
for bad in ["Read:", "Source:", "\\FSSource", "jamovi", "SYNTHETIC",
            "\\tiny", "\\scriptsize", "\\resizebox"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex), "hard-coded P.xx"
assert "E1.LO1" in tex and tex.count("\\FSPredict") >= 8
assert tex.count("\\begin{frame}") == tex.count("\\FSID{")
assert tex.count("bar shift=0pt") == tex.count("ybar") >= 1
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
assert heights and min(heights) >= 4.5, heights
for needle in ["39.2", "16.2", "23.0", "5.4", "40.6", "Welch",
               "lstinputlisting", "outputs/drink_trial_r.txt",
               "outputs/drink_trial_python.txt", "Copy-Ready Prompts Appendix",
               "Credits and Data Sources", "\\ifFSselfstudy"]:
    assert needle in tex, needle
log(f"source guards PASS: frames={tex.count(chr(92)+'begin{frame}')}, "
    f"figure heights {heights} cm (all >= 4.5), bar shift=0pt on every ybar, "
    "no Read:/Source:/P.xx/jamovi")
log("ALL CHECKS PASSED")
(HERE / "E1_2_v14_expected_values.txt").write_text("\n".join(out) + "\n")
