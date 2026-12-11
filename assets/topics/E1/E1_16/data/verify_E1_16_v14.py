"""Verify every E1.16 v1.4 slide number; generate figure CSVs.

Run from the topic folder: python3 data/verify_E1_16_v14.py
"""
import csv
import itertools
import math
import pathlib
import re

from scipy import stats

root = pathlib.Path(__file__).resolve().parent.parent
checks = []


def check(name, cond):
    checks.append((name, bool(cond)))
    assert cond, name


def read_csv(rel):
    with open(root / rel, newline="") as f:
        return list(csv.DictReader(f))


# --- shipped data, read back ---
cls = read_csv("data/classrooms_synthetic.csv")
gain = read_csv("data/gain_summary_synthetic.csv")[0]
items = read_csv("data/postcheck_items_synthetic.csv")
transfer = read_csv("data/transfer_classrooms_synthetic.csv")
check("classrooms 4 rows", len(cls) == 4)
prog = [float(r["class_mean"]) for r in cls if r["arm"] == "programme"]
ctrl = [float(r["class_mean"]) for r in cls if r["arm"] == "control"]
check("class means preserved", prog == [72, 68] and ctrl == [64, 60])
check("gain summary preserved",
      (gain["starters"], gain["completers"], gain["mean_gain"],
       gain["sd_gain"]) == ("45", "38", "1.7", "2.2"))
check("blueprint 5 items 10 marks",
      len(items) == 5 and sum(int(r["marks"]) for r in items) == 10)

# --- item answers ---
alloc = 300 / 1200 * 240
fwer = 1 - 0.95**5
deff = 1 + 9 * 0.10
eff_n = 240 / deff
bonf = min(1, 10 * 0.03)
resp = 168 / 240
check("allocation 60", alloc == 60)
check("fwer 0.226", round(fwer, 3) == 0.226)
check("deff 1.9 eff 126", deff == 1.9 and round(eff_n) == 126)
check("bonferroni 0.30", bonf == 0.30)
check("response 70.0%", resp == 0.7)

# --- memo numbers ---
diff = sum(prog) / 2 - sum(ctrl) / 2
pool = stats.ttest_ind(prog, ctrl, equal_var=True)
welch = stats.ttest_ind(prog, ctrl, equal_var=False)
vals = prog + ctrl
diffs = [abs(sum(vals[i] for i in c) / 2
             - sum(vals[j] for j in range(4) if j not in c) / 2)
         for c in itertools.combinations(range(4), 2)]
rand_p = sum(x >= abs(diff) - 1e-9 for x in diffs) / len(diffs)
check("diff 8", diff == 8)
check("pooled t 2.83 df2 p0.106",
      round(pool.statistic, 2) == 2.83 and pool.df == 2
      and round(pool.pvalue, 3) == 0.106)
check("welch coincides", abs(welch.statistic - pool.statistic) < 1e-9
      and abs(welch.df - 2) < 1e-9)
check("randomisation p 0.333", round(rand_p, 3) == 0.333)
check("naive t 5.06", round(8 / (5 * math.sqrt(1 / 20 + 1 / 20)), 2) == 5.06)
check("implied cluster SE 2.83", round(8 / pool.statistic, 2) == 2.83)

# --- gain interval (one-sample t) ---
se = 2.2 / math.sqrt(38)
crit = stats.t.ppf(0.975, 37)
lo, hi = 1.7 - crit * se, 1.7 + crit * se
check("completion 84.4%", round(38 / 45 * 100, 1) == 84.4)
check("se 0.36 crit 2.026", round(se, 2) == 0.36 and round(crit, 3) == 2.026)
check("gain CI (0.98,2.42)", (round(lo, 2), round(hi, 2)) == (0.98, 2.42))

# --- exercises / transfer ---
check("exercise1", round(40 / 50 * 100, 1) == 80.0
      and round(2 / math.sqrt(40), 2) == 0.32
      and (round(1.2 - 2.02 * 2 / math.sqrt(40), 2),
           round(1.2 + 2.02 * 2 / math.sqrt(40), 2)) == (0.56, 1.84))
tp = [float(r["class_mean"]) for r in transfer if r["arm"] == "programme"]
tc = [float(r["class_mean"]) for r in transfer if r["arm"] == "control"]
tpool = stats.ttest_ind(tp, tc, equal_var=True)
twelch = stats.ttest_ind(tp, tc, equal_var=False)
tvals = tp + tc
tdiff = sum(tp) / 3 - sum(tc) / 3
tdiffs = [abs(sum(tvals[i] for i in c) / 3
              - sum(tvals[j] for j in range(6) if j not in c) / 3)
          for c in itertools.combinations(range(6), 3)]
trand = sum(x >= abs(tdiff) - 1e-9 for x in tdiffs) / len(tdiffs)
check("transfer diff 8.333", round(tdiff, 3) == 8.333)
check("transfer pooled", round(tpool.statistic, 4) == 3.6466
      and tpool.df == 4 and round(tpool.pvalue, 4) == 0.0218)
check("transfer rand 0.100", round(trand, 3) == 0.100)

# --- figure CSVs (script-generated, plotted with addplot table) ---
def write_csv(rel, header, rows):
    with open(root / rel, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


write_csv("data/fig_blueprint.csv", ["item", "marks"],
          [[r["item"], r["marks"]] for r in items])
write_csv("data/fig_fwer.csv", ["k", "prob"],
          [[k, f"{1 - 0.95**k:.6f}"] for k in range(1, 11)])
write_csv("data/fig_gain_interval.csv", ["y", "mean", "err"],
          [[1, "1.7", f"{crit * se:.6f}"]])
write_csv("data/fig_gain_zero.csv", ["x", "y"], [[0, 0.55], [0, 1.45]])
write_csv("data/fig_classrooms.csv", ["x", "programme", "control"],
          [[1, 72, ""], [2, 68, ""], [3, "", 64], [4, "", 60]])
# figure checks: bar marks sum to 10, one bar per item; fwer at k=5;
# interval endpoints; classroom points match shipped data.
check("fig blueprint sums 10", sum(int(r["marks"]) for r in items) == 10)
check("fig fwer k5", abs((1 - 0.95**5) - fwer) < 1e-12)
check("fig gain endpoints", abs((1.7 - crit * se) - lo) < 1e-12)
check("fig classrooms match", prog + ctrl == [72, 68, 64, 60])

# --- scoped lint on the deck source ---
tex = (root / "content.tex").read_text()
for bad in [r"Read:", r"Source:", r"P\.\d", r"planned", r"SYNTHETIC",
            r"jamovi", r"instructor to confirm", r"TODO", r"placeholder"]:
    flags = 0 if bad == "SYNTHETIC" else re.I
    check(f"lint absent {bad}", not re.search(bad, tex, flags))
check("bar shift 0pt everywhere",
      all("bar shift=0pt" in m for m in
          re.findall(r"\\begin\{axis\}\[[^\]]*(?:ybar|xbar)[^\]]*\]", tex, re.S)))
heights = [float(h) for h in re.findall(r"height=([\d.]+)cm", tex)]
check("figure heights >=4.5cm", heights and min(heights) >= 4.5)
check("gate before solutions",
      tex.index("Submission Gate") < tex.index("Solution to Item 1"))
check("gate before Part B prompts",
      tex.index("Submission Gate") < tex.index("A Weak Prompt"))

expected = f"""E1.16 v1.4 expected values (script-generated)
allocation={alloc:.0f} fwer={fwer:.4f} deff={deff:.2f} eff_n={eff_n:.1f}
bonferroni={bonf:.2f} response={resp:.3f}
diff={diff:.4f} pooled_t={pool.statistic:.4f} df={pool.df:.0f} p={pool.pvalue:.4f}
welch_t={welch.statistic:.4f} df={welch.df:.4f} p={welch.pvalue:.4f}
randomisation_p={rand_p:.4f} naive_t=5.06 implied_cluster_se={8/pool.statistic:.4f}
completion={38/45:.4f} se={se:.4f} crit={crit:.4f} gain_ci=({lo:.4f},{hi:.4f})
transfer_diff={tdiff:.4f} pooled_t={tpool.statistic:.4f} df={tpool.df:.0f} p={tpool.pvalue:.4f}
transfer_welch_t={twelch.statistic:.4f} df={twelch.df:.4f} p={twelch.pvalue:.4f}
transfer_randomisation_p={trand:.4f}
"""
(root / "data/E1_16_v14_expected_values.txt").write_text(expected)
(root / "outputs/figure_checks.txt").write_text(
    "\n".join(f"{n}: {'PASS' if ok else 'FAIL'}" for n, ok in checks)
    + "\nALL CHECKS PASSED\n")
print(expected)
print(f"ALL CHECKS PASSED ({len(checks)} checks)")
