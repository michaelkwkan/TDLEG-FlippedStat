#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.6 v1.4. Synthetic data only.

Generates the shipped CSVs and figure CSVs, reads them back, and asserts
all slide numbers (crossover trial, A/B/k experiment, transfer exercise,
figure checks). No randomness is used, so no seed is needed.
"""
import csv, math, re, statistics as st
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

# --- Crossover trial (preserved verified synthetic data, 16 students) ---
AB = [(52,57),(58,65),(61,65),(66,72),(70,73),(74,82),(79,84),(83,85)]
BA = [(54,56),(59,63),(63,64),(67,70),(71,73),(75,80),(80,80),(84,87)]
pairs = AB + BA
A = [a for a, b in pairs]; B = [b for a, b in pairs]
d = [b - a for a, b in pairs]
assert len(pairs) == 16
close(st.mean(A), 68.5); close(st.stdev(A), 10.2, 0.05)
close(st.mean(B), 72.25); close(st.stdev(B), 10.0, 0.05)
close(st.mean(d), 3.75); close(st.stdev(d), 2.18, 0.005)
se_d = st.stdev(d) / 4; close(se_d, 0.54, 0.005)
corr = stats.pearsonr(A, B).statistic; close(corr, 0.977, 0.0005)
assert sum(1 for x in d if x > 0) == 15 and sum(1 for x in d if x == 0) == 1
assert min(d) == 0 and max(d) == 8
d_ab = [b - a for a, b in AB]; d_ba = [b - a for a, b in BA]
close(st.mean(d_ab), 5.0); close(st.mean(d_ba), 2.5)
tau = (st.mean(d_ab) + st.mean(d_ba)) / 2; pi = (st.mean(d_ab) - st.mean(d_ba)) / 2
close(tau, 3.75); close(pi, 1.25)
paired = stats.ttest_rel(B, A)
close(paired.statistic, 6.89, 0.005); close(paired.df, 15)
close(paired.pvalue, 5.1e-6, 0.1e-6)
pci = paired.confidence_interval()
close(pci.low, 2.59, 0.005); close(pci.high, 4.91, 0.005)
close(stats.t.ppf(0.975, 15), 2.131, 0.0005)
# Fingerprint: pairing dropped (Welch and pooled unpaired)
welch = stats.ttest_ind(B, A, equal_var=False)
pooled = stats.ttest_ind(B, A, equal_var=True)
se_un = math.sqrt(st.variance(A)/16 + st.variance(B)/16)
close(se_un, 3.56, 0.005); close(welch.statistic, 1.05, 0.005)
close(welch.df, 30.0, 0.05); close(pooled.df, 30.0)
close(welch.pvalue, 0.301, 0.0005); close(pooled.pvalue, 0.301, 0.0005)
close(se_un / se_d, 6.55, 0.01)  # over six times wider
close(st.pstdev(d), 2.11, 0.005)  # ddof=0 contrast on defaults slide
# Carry-over screen: two-period totals by sequence (Welch)
tot_ab = [a + b for a, b in AB]; tot_ba = [a + b for a, b in BA]
close(st.mean(tot_ab), 140.75); close(st.mean(tot_ba), 140.75)
tot = stats.ttest_ind(tot_ab, tot_ba, equal_var=False)
close(tot.statistic, 0.0, 1e-9); close(tot.pvalue, 1.0, 1e-9)
close(tot.df, 14.0, 0.01)
log(f"crossover: A mean {st.mean(A):.1f} sd {st.stdev(A):.1f}, B mean "
    f"{st.mean(B):.2f} sd {st.stdev(B):.1f}, diff mean {st.mean(d):.2f} "
    f"sd {st.stdev(d):.2f} se {se_d:.2f}, corr {corr:.3f}, 15 rise 1 flat; "
    f"sequence diff means 5.0/2.5, tau {tau:.2f}, pi {pi:.2f}; paired "
    f"t {paired.statistic:.2f} df 15 p {paired.pvalue:.1e} CI "
    f"({pci.low:.2f}, {pci.high:.2f}); unpaired SE {se_un:.2f} Welch "
    f"t {welch.statistic:.2f} df {welch.df:.1f} p {welch.pvalue:.3f}, "
    f"pooled df 30; totals 140.75 vs 140.75, Welch t 0.00 df {tot.df:.1f} "
    f"p 1.000; population sd of diffs {st.pstdev(d):.2f}")

# Ship + read back the student CSV
csv_path = HERE / "crossover_synthetic.csv"
with csv_path.open("w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["student_id", "sequence", "score_a", "score_b"])
    for i, (a, b) in enumerate(pairs, 1):
        wr.writerow([i, "AB" if i <= 8 else "BA", a, b])
with csv_path.open(newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 16
assert [int(r["score_a"]) for r in rows] == A
assert [int(r["score_b"]) for r in rows] == B
assert [r["sequence"] for r in rows] == ["AB"]*8 + ["BA"]*8
log("crossover_synthetic.csv shipped in data/: 16 rows, 8 AB / 8 BA, "
    "no missing, read-back exact")

# --- A/B/k sign-up experiment (preserved verified synthetic counts) ---
conv = {"A": 480, "B": 560, "C": 520}; n_arm = 4000
rates = {k: v / n_arm for k, v in conv.items()}
close(rates["A"], 0.12); close(rates["B"], 0.14); close(rates["C"], 0.13)
tab = [[conv[k], n_arm - conv[k]] for k in "ABC"]
omni = stats.chi2_contingency(tab, correction=False)
close(omni.statistic, 7.07, 0.005); close(omni.pvalue, 0.029, 0.0005)
assert omni.dof == 2
assert all(abs(e - 520) < 1e-9 for e in omni.expected_freq[:, 0])
# Planned pair B vs A: pooled two-proportion z test; unpooled Wald CI
p_a, p_b = rates["A"], rates["B"]; diff = p_b - p_a
pp = (conv["A"] + conv["B"]) / (2 * n_arm)
se_pool = math.sqrt(pp * (1 - pp) * (2 / n_arm))
z = diff / se_pool; p_z = 2 * stats.norm.sf(z)
se_wald = math.sqrt(p_a*(1-p_a)/n_arm + p_b*(1-p_b)/n_arm)
wald_lo, wald_hi = diff - 1.959964*se_wald, diff + 1.959964*se_wald
close(100*diff, 2.0); close(100*se_pool, 0.75, 0.005)
close(z, 2.66, 0.005); close(p_z, 0.0078, 0.00005)
close(100*se_wald, 0.75, 0.005)
close(100*wald_lo, 0.53, 0.005); close(100*wald_hi, 3.47, 0.005)
close(diff / p_a, 1/6, 1e-9)  # about 17 percent relative lift
close(0.05/3, 0.0167, 0.00005)
assert p_z < 0.05/3  # survives Bonferroni over 3 pairs
# Yates continuity correction on the 2x2 B-vs-A table (defaults contrast)
yates = stats.chi2_contingency([[conv["A"], n_arm-conv["A"]],
                                [conv["B"], n_arm-conv["B"]]], correction=True)
noyates = stats.chi2_contingency([[conv["A"], n_arm-conv["A"]],
                                  [conv["B"], n_arm-conv["B"]]], correction=False)
close(yates.statistic, 6.90, 0.005); close(yates.pvalue, 0.0086, 0.00005)
close(noyates.statistic, z**2, 0.001); close(noyates.pvalue, p_z, 1e-9)
# Per-arm Wald intervals for the figure (percentage points)
arm_ci = {}
for k in "ABC":
    p = rates[k]; s = math.sqrt(p*(1-p)/n_arm)
    arm_ci[k] = (100*p, 100*1.959964*s)
close(arm_ci["A"][1], 1.01, 0.005); close(arm_ci["B"][1], 1.08, 0.005)
close(arm_ci["C"][1], 1.04, 0.005)
# Sample sizes: normal approximation, two-sided, 80 percent power
def n_req(alpha):
    za = stats.norm.ppf(1 - alpha/2); zb = stats.norm.ppf(0.80)
    pb = 0.13
    return (za*math.sqrt(2*pb*(1-pb)) +
            zb*math.sqrt(0.12*0.88 + 0.14*0.86))**2 / 0.02**2
close(n_req(0.05), 4437, 1); close(n_req(0.05/3), 5919, 1)
log(f"A/B/k: rates 12.0/14.0/13.0 percent of 4000/arm, omnibus chi2_2 "
    f"{omni.statistic:.2f} p {omni.pvalue:.3f} (expected 520/arm); B-A "
    f"+2.0 pp, pooled SE {100*se_pool:.2f} pp, z {z:.2f}, p {p_z:.4f}, "
    f"unpooled Wald 95% CI ({100*wald_lo:.2f}, {100*wald_hi:.2f}) pp, "
    f"relative lift {100*diff/p_a:.1f} percent, Bonferroni alpha 0.0167; "
    f"Yates chi2 {yates.statistic:.2f} p {yates.pvalue:.4f} vs uncorrected "
    f"chi2 {noyates.statistic:.2f} (= z^2); n/arm for 80% power about "
    f"{n_req(0.05):.0f} (single primary) and {n_req(0.05/3):.0f} (all pairs)")

ab_path = HERE / "ab_test_synthetic.csv"
with ab_path.open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["variant", "users", "conversions"])
    for k in "ABC": wr.writerow([k, n_arm, conv[k]])
with ab_path.open(newline="") as f:
    ab_rows = list(csv.DictReader(f))
assert [(r["variant"], int(r["users"]), int(r["conversions"]))
        for r in ab_rows] == [(k, n_arm, conv[k]) for k in "ABC"]
assert sum(int(r["users"]) for r in ab_rows) == 12000
log("ab_test_synthetic.csv shipped in data/: 3 rows, 4000 users/arm, "
    "conversions 480/560/520, read-back exact")

# --- Figure CSVs (same script; plotted via \addplot table) ---
with (HERE / "fig_paired.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "score"])
    for a, b in pairs:
        wr.writerow([1, a]); wr.writerow([2, b]); wr.writerow(["nan", "nan"])
with (HERE / "fig_paired.csv").open(newline="") as f:
    pr = [r for r in csv.DictReader(f) if r["x"] != "nan"]
assert [float(r["score"]) for r in pr if r["x"] == "1"] == [float(v) for v in A]
assert [float(r["score"]) for r in pr if r["x"] == "2"] == [float(v) for v in B]
log("fig_paired.csv: 16 lines, endpoints match shipped crossover data "
    "exactly (PASS)")

with (HERE / "fig_paired_means.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "mean"])
    wr.writerow([1, f"{st.mean(A):.2f}"]); wr.writerow([2, f"{st.mean(B):.2f}"])
log("fig_paired_means.csv: mean markers 68.50 (A), 72.25 (B) (PASS)")

bins = [-1, 1, 3, 5, 7, 9]  # width 2, centred 0,2,4,6,8
counts = [sum(1 for v in d if bins[i] <= v < bins[i+1]) for i in range(5)]
assert counts == [1, 4, 5, 4, 2] and sum(counts) == 16
with (HERE / "fig_diff_hist.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["bin_mid", "count"])
    for i, c in enumerate(counts): wr.writerow([2*i, c])
log(f"fig_diff_hist.csv: 5 bins width 2 marks, counts {counts} sum to 16, "
    "one bar per bin (PASS)")

with (HERE / "fig_rates.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "rate_pct", "err_pct"])
    for i, k in enumerate("ABC", 1):
        wr.writerow([i, f"{arm_ci[k][0]:.2f}", f"{arm_ci[k][1]:.2f}"])
log("fig_rates.csv: rates 12.00/14.00/13.00 percent, Wald 95% half-widths "
    f"{arm_ci['A'][1]:.2f}/{arm_ci['B'][1]:.2f}/{arm_ci['C'][1]:.2f} pp; "
    "conversions 480+560+520 = 1560 of 12000 (PASS)")
assert sum(conv.values()) == 1560

# Paired vs unpaired interval figure (unpaired: Welch)
wci = welch.confidence_interval()
with (HERE / "fig_ci_compare.csv").open("w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["y", "estimate", "err_minus", "err_plus"])
    wr.writerow([2, f"{st.mean(d):.2f}", f"{st.mean(d)-pci.low:.2f}",
                 f"{pci.high-st.mean(d):.2f}"])
    wr.writerow([1, f"{st.mean(d):.2f}", f"{st.mean(d)-wci.low:.2f}",
                 f"{wci.high-st.mean(d):.2f}"])
close(wci.low, -3.53, 0.005); close(wci.high, 11.03, 0.005)
log(f"fig_ci_compare.csv: paired 95% CI ({pci.low:.2f}, {pci.high:.2f}) vs "
    f"unpaired Welch 95% CI ({wci.low:.2f}, {wci.high:.2f}), same estimate "
    "3.75, matches verbatim outputs (PASS)")

# --- Method-transfer dataset: 14 runners, two shoe designs, 5 km (min) ---
shoe_a = [24.6,27.1,22.8,29.4,25.9,23.7,28.2,26.4,21.9,30.1,24.2,27.8,23.1,25.5]
shoe_d = [-0.8,-0.4,-1.1,-0.2,-0.6,-0.9,0.1,-0.5,-0.7,-0.3,-1.0,-0.6,-0.4,-0.8]
shoe_b = [round(a + x, 1) for a, x in zip(shoe_a, shoe_d)]
assert len(shoe_a) == 14
close(st.mean(shoe_a), 25.76, 0.005); close(st.stdev(shoe_a), 2.53, 0.005)
close(st.mean(shoe_b), 25.18, 0.005); close(st.stdev(shoe_b), 2.77, 0.005)
close(st.mean(shoe_d), -0.59, 0.005); close(st.stdev(shoe_d), 0.33, 0.005)
tr = stats.ttest_rel(shoe_b, shoe_a)
close(tr.statistic, -6.64, 0.005); close(tr.df, 13)
close(tr.pvalue, 1.6e-5, 0.1e-5)
tci = tr.confidence_interval()
close(tci.low, -0.78, 0.005); close(tci.high, -0.40, 0.005)
close(stats.pearsonr(shoe_a, shoe_b).statistic, 0.996, 0.0005)
close(st.mean(shoe_d[:7]), -0.56, 0.005); close(st.mean(shoe_d[7:]), -0.61, 0.005)
tun = stats.ttest_ind(shoe_b, shoe_a, equal_var=False)
close(tun.statistic, -0.58, 0.005); close(tun.df, 25.8, 0.05)
close(tun.pvalue, 0.564, 0.0005)
tpath = HERE / "transfer_shoe_trial_synthetic.csv"
with tpath.open("w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["runner_id", "sequence", "time_a_min", "time_b_min"])
    for i, (a, b) in enumerate(zip(shoe_a, shoe_b), 1):
        wr.writerow([i, "AB" if i <= 7 else "BA", a, b])
with tpath.open(newline="") as f:
    trows = list(csv.DictReader(f))
assert len(trows) == 14
assert [float(r["time_a_min"]) for r in trows] == shoe_a
assert [float(r["time_b_min"]) for r in trows] == shoe_b
log(f"transfer shoe trial: 14 runners 7 AB / 7 BA, means "
    f"{st.mean(shoe_a):.2f} vs {st.mean(shoe_b):.2f} min, diff mean "
    f"{st.mean(shoe_d):.2f} sd {st.stdev(shoe_d):.2f}, paired t "
    f"{tr.statistic:.2f} df 13 p {tr.pvalue:.1e} CI ({tci.low:.2f}, "
    f"{tci.high:.2f}), corr 0.996, sequence diff means -0.56/-0.61; "
    f"unpaired Welch t {tun.statistic:.2f} df {tun.df:.1f} p {tun.pvalue:.3f}")

# Follow-up outputs actually executed and quoted on the follow-up slides
sign_p = 2 * (math.comb(16, 15) + math.comb(16, 16)) / 2**16
close(sign_p, 0.00052, 0.000005)  # 15 of 16 differences positive
def pair_p(c1, c2):
    pp_ = (c1 + c2) / 8000
    z_ = (c2/4000 - c1/4000) / math.sqrt(pp_*(1-pp_)*2/4000)
    return 2 * stats.norm.sf(abs(z_))
bonf = [min(1, 3*pair_p(480, 560)), min(1, 3*pair_p(520, 560)),
        min(1, 3*pair_p(480, 520))]
close(bonf[0], 0.023, 0.0005); close(bonf[1], 0.572, 0.0005)
close(bonf[2], 0.529, 0.0005)
log(f"follow-ups executed: sign test 15/16 positive, two-sided "
    f"p {sign_p:.5f}; all-pairs Bonferroni-adjusted p B-A {bonf[0]:.3f}, "
    f"B-C {bonf[1]:.3f}, C-A {bonf[2]:.3f}")

# --- Other slide arithmetic ---
assert 25 * 0 + 4 / 5 == 0.8 and abs(2 / 0.8 - 2.5) < 1e-12  # Exercise 1
close(2 * stats.t.sf(2.5, 24), 0.0197, 0.00005)
assert 10 * 0.05 == 0.5  # peeking union bound, stated as a loose bound
log("slide arithmetic: Exercise 1 SE 0.80, t_24 = 2.50, p = 0.0197; "
    "10-look union bound 50 percent")

# --- Source guards (scoped lint) ---
tex = (TOPIC / "content.tex").read_text()
main = (TOPIC / "main.tex").read_text()
assert "\\FSVersion}{v1.4}" in main and "planned" not in main
for bad in ["Read:", "Source:", "\\FSSource", "jamovi", "SYNTHETIC",
            "\\tiny", "\\scriptsize", "\\resizebox", "BRU", "Bruce"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex), "hard-coded P.xx"
assert "E1.LO2" in tex and tex.count("\\FSPredict") >= 7
assert tex.count("\\begin{frame}") == tex.count("\\FSID{")
assert tex.count("bar shift=0pt") == tex.count("ybar") >= 2
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
assert heights and min(heights) >= 4.5, heights
for needle in ["3.75", "2.59", "4.91", "140.75", "7.07", "0.0078",
               "lstinputlisting", "outputs/crossover_r.txt",
               "outputs/crossover_python.txt", "outputs/ab_test_r.txt",
               "outputs/ab_test_python.txt", "Copy-Ready Prompts Appendix",
               "Credits and Data Sources", "\\ifFSselfstudy",
               "proofup", "Yates"]:
    assert needle in tex, needle
log(f"source guards PASS: frames={tex.count(chr(92)+'begin{frame}')}, "
    f"figure heights {heights} cm (all >= 4.5), bar shift=0pt on every "
    "ybar, no Read:/Source:/P.xx/jamovi")
log("ALL CHECKS PASSED")
(HERE / "E1_6_v14_expected_values.txt").write_text("\n".join(out) + "\n")
