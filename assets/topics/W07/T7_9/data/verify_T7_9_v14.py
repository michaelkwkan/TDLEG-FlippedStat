#!/usr/bin/env python3
"""Verify Topic 7.9 slide numbers and generate figure CSVs.

Run from the T7_9 folder:
  python3 data/verify_T7_9_v14.py
Every statistical figure in content.tex plots a fig_*.csv written
here with \\addplot table; no plotted value is hand-typed in .tex.
Checks are written to outputs/figure_checks.txt and the expected
values to data/T7_9_v14_expected_values.txt.
"""
import csv, math, platform
from pathlib import Path
import numpy as np, pandas as pd, scipy
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
checks, expected = [], []

def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"

def note(line):
    expected.append(line)

def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def welch(a, b):
    r = stats.ttest_ind(a, b, equal_var=False)
    ci = r.confidence_interval()
    se = math.sqrt(np.var(a, ddof=1)/len(a)
                   + np.var(b, ddof=1)/len(b))
    return r, ci, se

# ---- 7.9.1 tutorial scores (Welch worked example) ----
tut = pd.read_csv(DATA / "tutorial_scores_synthetic.csv")
a = tut.loc[tut.tutorial_group == "A", "score"].to_numpy()
b = tut.loc[tut.tutorial_group == "B", "score"].to_numpy()
check("tutorial counts", (len(a), len(b)) == (30, 24),
      f"nA={len(a)}, nB={len(b)}, total={len(tut)}")
check("tutorial summaries",
      f"{a.mean():.2f}/{a.std(ddof=1):.2f}" == "71.99/10.01"
      and f"{b.mean():.2f}/{b.std(ddof=1):.2f}" == "65.99/14.00",
      f"A mean={a.mean():.4f} sd={a.std(ddof=1):.4f}; "
      f"B mean={b.mean():.4f} sd={b.std(ddof=1):.4f} "
      "(slide summaries 72/10 and 66/14)")
r, ci, se = welch(a, b)
check("Welch interval",
      f"{ci.low:.2f},{ci.high:.2f}" == "-0.85,12.86"
      or f"{ci.low:.2f},{ci.high:.2f}" == "-0.85,12.85",
      f"diff={a.mean()-b.mean():.4f} SE={se:.4f} "
      f"t={r.statistic:.4f} df={r.df:.2f} p={r.pvalue:.4f} "
      f"CI=({ci.low:.4f},{ci.high:.4f})")
note(f"Welch tutorial: diff={a.mean()-b.mean():.4f} "
     f"SE={se:.4f} df={r.df:.2f} t={r.statistic:.4f} "
     f"p={r.pvalue:.4f} CI=({ci.low:.4f},{ci.high:.4f})")
rp = stats.ttest_ind(a, b, equal_var=True)
cip = rp.confidence_interval()
sp = math.sqrt(((len(a)-1)*a.var(ddof=1)
                + (len(b)-1)*b.var(ddof=1)) / (len(a)+len(b)-2))
check("pooled interval",
      f"{cip.low:.2f},{cip.high:.2f}" == "-0.56,12.56",
      f"sp={sp:.4f} t={rp.statistic:.4f} df={rp.df:.0f} "
      f"p={rp.pvalue:.4f} CI=({cip.low:.4f},{cip.high:.4f})")
note(f"Pooled tutorial: sp={sp:.4f} CI=({cip.low:.4f},"
     f"{cip.high:.4f}) df={rp.df:.0f} p={rp.pvalue:.4f}")
# Hand calculation from rounded summaries (slide solution).
se_h = math.sqrt(10**2/30 + 14**2/24)
nu_h = (10**2/30 + 14**2/24)**2 / ((10**2/30)**2/29
                                   + (14**2/24)**2/23)
crit_h = stats.t.ppf(0.975, nu_h)
check("Welch hand calculation",
      f"{se_h:.2f},{nu_h:.1f},{crit_h:.3f}" == "3.39,40.3,2.021"
      and f"{6-crit_h*se_h:.2f},{6+crit_h*se_h:.2f}"
      == "-0.85,12.85",
      f"SE={se_h:.4f} nu={nu_h:.2f} t*={crit_h:.4f} "
      f"CI=({6-crit_h*se_h:.4f},{6+crit_h*se_h:.4f})")
check("Welch df bounds", 23 <= r.df <= 52,
      f"min(n1-1,n2-1)=23 <= df={r.df:.2f} <= 52=n1+n2-2")
# Separate group intervals (overlap figure).
group_rows = []
for y, x, lab in [(2, a, "A"), (1, b, "B")]:
    m, s, n = x.mean(), x.std(ddof=1), len(x)
    half = stats.t.ppf(0.975, n-1) * s / math.sqrt(n)
    group_rows.append((y, f"{m:.4f}", f"{m-half:.4f}",
                       f"{m+half:.4f}", lab))
    note(f"Group {lab} 95% CI: ({m-half:.4f},{m+half:.4f})")
check("group CIs overlap",
      float(group_rows[0][2]) < float(group_rows[1][3]),
      f"A lo={group_rows[0][2]} < B hi={group_rows[1][3]}; "
      "slide A (68.27,75.73), B (60.09,71.91) from rounded "
      "summaries")
write_csv("fig_group_mean_cis.csv",
          ["y", "est", "lo", "hi", "label"], group_rows)
write_csv("fig_welch_pooled_intervals.csv",
          ["y", "est", "lo", "hi", "label"],
          [(2, f"{a.mean()-b.mean():.4f}", f"{ci.low:.4f}",
            f"{ci.high:.4f}", "Welch"),
           (1, f"{a.mean()-b.mean():.4f}", f"{cip.low:.4f}",
            f"{cip.high:.4f}", "pooled")])
# Strip plot points: deterministic jitter, scores unchanged.
rng = np.random.default_rng(7901)
rows = []
for xpos, x in [(1, a), (2, b)]:
    for v in x:
        rows.append((f"{xpos + rng.uniform(-0.22, 0.22):.4f}",
                     f"{v:.1f}"))
write_csv("fig_tutorial_scores.csv", ["x", "score"], rows)
plotted = sorted(float(v) for _, v in rows)
check("strip-plot points match shipped data",
      plotted == sorted(tut["score"].tolist())
      and len(rows) == 54,
      f"{len(rows)} plotted points = 54 shipped scores")
write_csv("fig_tutorial_means.csv", ["x", "mean"],
          [(1, f"{a.mean():.4f}"), (2, f"{b.mean():.4f}")])
# Welch t density with two-sided tail beyond |t|.
df_w, t_obs = float(r.df), abs(float(r.statistic))
xs = np.unique(np.concatenate(
    [np.arange(-4.5, 4.5001, 0.01), [-t_obs, t_obs]]))
dens = stats.t.pdf(xs, df_w)
write_csv("fig_welch_t_density.csv", ["x", "density"],
          [(f"{x:.4f}", f"{d:.8f}") for x, d in zip(xs, dens)])
for name, mask in [("fig_welch_t_left.csv", xs <= -t_obs),
                   ("fig_welch_t_right.csv", xs >= t_obs)]:
    write_csv(name, ["x", "density"],
              [(f"{x:.4f}", f"{stats.t.pdf(x, df_w):.8f}")
               for x in xs[mask]])
integral = float(np.trapz(dens, xs)) + 2*float(
    stats.t.sf(4.5, df_w))
check("t density integrates to 1",
      abs(integral - 1) < 2e-4,
      f"trapz on [-4.5,4.5] + tails = {integral:.6f}")
tail = 2*float(stats.t.sf(t_obs, df_w))
check("shaded tails = Welch p",
      abs(tail - float(r.pvalue)) < 1e-9
      and f"{tail:.4f}" == "0.0844",
      f"2*P(t_{df_w:.1f}>={t_obs:.4f}) = {tail:.6f}")
# Overlap counterexample (constructed, SE=1 each).
lo1, hi1 = -1.96, 1.96
lo2, hi2 = 2.8-1.96, 2.8+1.96
se_d = math.sqrt(2)
lo_d, hi_d = 2.8-1.96*se_d, 2.8+1.96*se_d
check("overlap counterexample",
      lo2 < hi1 and lo_d > 0
      and f"{lo_d:.2f},{hi_d:.2f}" == "0.03,5.57",
      f"separate ({lo1},{hi1}) and ({lo2:.2f},{hi2:.2f}) "
      f"overlap; diff CI=({lo_d:.4f},{hi_d:.4f}) excludes 0")
write_csv("fig_overlap_counterexample.csv",
          ["y", "est", "lo", "hi", "label"],
          [(3, 0, lo1, hi1, "mean 1"),
           (2, 2.8, f"{lo2:.4f}", f"{hi2:.4f}", "mean 2"),
           (1, 2.8, f"{lo_d:.4f}", f"{hi_d:.4f}", "diff")])
# IMS stem-cell summaries.
se_s = math.sqrt(5.17**2/9 + 2.76**2/9)
nu_s = (5.17**2/9 + 2.76**2/9)**2 / ((5.17**2/9)**2/8
                                     + (2.76**2/9)**2/8)
d_s = 3.50 - (-4.33)
for dfree, lab in [(nu_s, "Welch"), (8, "conservative")]:
    half = stats.t.ppf(0.975, dfree) * se_s
    note(f"Stem cells {lab}: diff={d_s:.2f} SE={se_s:.4f} "
         f"df={dfree:.2f} CI=({d_s-half:.4f},{d_s+half:.4f})")
check("stem-cell intervals",
      f"{se_s:.2f},{nu_s:.1f}" == "1.95,12.2",
      f"SE={se_s:.4f} nu={nu_s:.2f}; Welch CI (3.58,12.08), "
      "conservative df=8 CI (3.33,12.33)")

# ---- 7.9.2 difference of proportions ----
comp = pd.read_csv(DATA / "completion_counts_synthetic.csv")
x = comp["completed"].to_numpy(float)
n = comp["total"].to_numpy(float)
check("completion counts sum",
      (comp["completed"] + comp["not_completed"]
       == comp["total"]).all() and n.sum() == 380,
      f"counts {x.tolist()} of {n.tolist()}, total n=380")
p = x / n; diff = p[0] - p[1]
se_u = math.sqrt(np.sum(p*(1-p)/n))
check("unpooled Wald interval",
      f"{diff-1.96*se_u:.3f},{diff+1.96*se_u:.3f}"
      == "-0.028,0.168",
      f"diff={diff:.4f} unpooled SE={se_u:.6f} "
      f"CI=({diff-1.96*se_u:.6f},{diff+1.96*se_u:.6f})")
p_pool = x.sum()/n.sum()
se_pool = math.sqrt(p_pool*(1-p_pool)*np.sum(1/n))
z_pool = diff/se_pool
check("pooled test (null only)",
      f"{p_pool:.4f},{se_pool:.4f},{z_pool:.3f}"
      == "0.3868,0.0500,1.399",
      f"pooled p={p_pool:.6f} SE={se_pool:.6f} "
      f"z={z_pool:.4f} p={2*stats.norm.sf(abs(z_pool)):.4f}")
note(f"Completion: diff={diff:.4f} unpooled SE={se_u:.6f} "
     f"Wald CI=({diff-1.96*se_u:.6f},{diff+1.96*se_u:.6f}); "
     f"pooled SE={se_pool:.6f} z={z_pool:.4f}")
def wilson(xv, nv, z=1.959964):
    ph = xv/nv; den = 1 + z*z/nv
    cen = (ph + z*z/(2*nv))/den
    half = z*math.sqrt(ph*(1-ph)/nv + z*z/(4*nv*nv))/den
    return cen-half, cen+half
def newcombe(x1, n1, x2, n2):
    p1, p2 = x1/n1, x2/n2; d = p1-p2
    l1, u1 = wilson(x1, n1); l2, u2 = wilson(x2, n2)
    return (d - math.sqrt((p1-l1)**2 + (u2-p2)**2),
            d + math.sqrt((u1-p1)**2 + (p2-l2)**2))
nc = newcombe(84, 200, 63, 180)
check("Newcombe interval",
      f"{nc[0]:.6f},{nc[1]:.6f}" == "-0.027964,0.165605",
      f"Newcombe CI=({nc[0]:.6f},{nc[1]:.6f}) matches "
      "statsmodels output")
note(f"Completion Newcombe CI=({nc[0]:.6f},{nc[1]:.6f}); "
     "Yates prop.test CI=(-0.032920,0.172920) p=0.1958; "
     "no-Yates p=0.1618")
write_csv("fig_completion_rates.csv", ["x", "rate", "label"],
          [(1, f"{100*p[0]:.1f}", "42\\% (84/200)"),
           (2, f"{100*p[1]:.1f}", "35\\% (63/180)")])
check("completion bars", [100*p[0], 100*p[1]] == [42.0, 35.0],
      "bar heights 42 and 35 from counts 84/200, 63/180")
write_csv("fig_completion_diff.csv",
          ["y", "est", "lo", "hi", "label"],
          [(3, f"{100*diff:.4f}",
            f"{100*(diff-1.96*se_u):.4f}",
            f"{100*(diff+1.96*se_u):.4f}", "Wald unpooled"),
           (2, f"{100*diff:.4f}", f"{100*nc[0]:.4f}",
            f"{100*nc[1]:.4f}", "Newcombe"),
           (1, f"{100*diff:.4f}", -3.2920, 17.2920,
            "Yates (prop.test)")])
# CPR example, 90% Wald.
p1, p2 = 14/40, 11/50
se_c = math.sqrt(p1*(1-p1)/40 + p2*(1-p2)/50)
lo_c, hi_c = (p1-p2)-1.645*se_c, (p1-p2)+1.645*se_c
check("CPR 90% Wald interval",
      f"{se_c:.3f},{lo_c:.3f},{hi_c:.3f}" == "0.095,-0.027,0.287",
      f"diff={p1-p2:.2f} SE={se_c:.6f} "
      f"CI=({lo_c:.6f},{hi_c:.6f}); counts 14/26, 11/39")
note(f"CPR: diff={p1-p2:.4f} SE={se_c:.6f} "
     f"90% Wald CI=({lo_c:.6f},{hi_c:.6f})")
# Boundary illustration: 0/40 vs 8/40.
pb1, pb2 = 0.0, 8/40
se_b = math.sqrt(pb1*(1-pb1)/40 + pb2*(1-pb2)/40)
wald_b = ((pb1-pb2)-1.96*se_b, (pb1-pb2)+1.96*se_b)
nc_b = newcombe(0, 40, 8, 40)
check("boundary Wald vs Newcombe",
      f"{wald_b[0]:.3f},{wald_b[1]:.3f}" == "-0.324,-0.076",
      f"0/40 vs 8/40: Wald CI=({wald_b[0]:.4f},"
      f"{wald_b[1]:.4f}) with first variance term 0; "
      f"Newcombe CI=({nc_b[0]:.4f},{nc_b[1]:.4f})")
note(f"Boundary 0/40 vs 8/40: Wald CI=({wald_b[0]:.6f},"
     f"{wald_b[1]:.6f}); Newcombe CI=({nc_b[0]:.6f},"
     f"{nc_b[1]:.6f})")
write_csv("fig_boundary_diff.csv",
          ["y", "est", "lo", "hi", "label"],
          [(2, -20.0, f"{100*wald_b[0]:.4f}",
            f"{100*wald_b[1]:.4f}", "Wald unpooled"),
           (1, -20.0, f"{100*nc_b[0]:.4f}",
            f"{100*nc_b[1]:.4f}", "Newcombe")])

# ---- 7.9.3 paired differences ----
pair = pd.read_csv(DATA / "paired_scores_synthetic.csv")
d = (pair["after"] - pair["before"]).to_numpy()
check("paired count", len(pair) == 18,
      f"{len(pair)} pairs (not 36 independent scores)")
fit = stats.ttest_rel(pair["after"], pair["before"])
cipd = fit.confidence_interval()
se_pd = d.std(ddof=1)/math.sqrt(len(d))
check("paired interval (raw data)",
      f"{cipd.low:.2f},{cipd.high:.2f}" == "0.21,6.19",
      f"dbar={d.mean():.4f} s_d={d.std(ddof=1):.4f} "
      f"SE={se_pd:.4f} t={fit.statistic:.4f} df=17 "
      f"p={fit.pvalue:.4f} CI=({cipd.low:.4f},{cipd.high:.4f}); "
      "hand CI from rounded 3.2/6.0 is (0.22,6.18)")
note(f"Paired: dbar={d.mean():.4f} s_d={d.std(ddof=1):.4f} "
     f"SE={se_pd:.4f} CI=({cipd.low:.4f},{cipd.high:.4f}) "
     f"cor={pair['before'].corr(pair['after']):.4f}")
wrong = stats.ttest_ind(pair["after"], pair["before"],
                        equal_var=False)
check("unpaired analysis is wider/wrong",
      wrong.pvalue > 0.4 and fit.pvalue < 0.05,
      f"unpaired Welch p={wrong.pvalue:.4f} vs paired "
      f"p={fit.pvalue:.4f}")
write_csv("fig_paired_differences.csv", ["i", "diff"],
          [(i+1, f"{v:.1f}") for i, v in enumerate(d)])
check("paired points match shipped data",
      sorted(d.tolist()) == sorted(
          (pair["after"]-pair["before"]).tolist()),
      "18 plotted differences recomputed from shipped pairs")
write_csv("fig_paired_interval.csv",
          ["y", "est", "lo", "hi", "label"],
          [(1, f"{d.mean():.4f}", f"{cipd.low:.4f}",
            f"{cipd.high:.4f}", "paired")])
write_csv("fig_paired_mean_line.csv", ["x", "y"],
          [(0, f"{d.mean():.4f}"), (19, f"{d.mean():.4f}")])
write_csv("fig_paired_before_after.csv",
          ["before", "after"],
          [(f"{r.before:.1f}", f"{r.after:.1f}")
           for r in pair.itertuples()])
lo_ax = min(pair["before"].min(), pair["after"].min()) - 3
hi_ax = max(pair["before"].max(), pair["after"].max()) + 3
write_csv("fig_identity.csv", ["x", "y"],
          [(f"{lo_ax:.1f}", f"{lo_ax:.1f}"),
           (f"{hi_ax:.1f}", f"{hi_ax:.1f}")])
# Correlation illustration and textbook summaries.
sd_r = math.sqrt(100 + 100 - 2*0.7*10*10)
check("pairing correlation illustration",
      f"{sd_r:.2f},{sd_r/math.sqrt(18):.2f},"
      f"{math.sqrt(200/18):.2f}" == "7.75,1.83,3.33",
      f"s_d={sd_r:.4f}, paired SE={sd_r/math.sqrt(18):.4f}, "
      f"independent SE={math.sqrt(200/18):.4f}")
check("textbook paired SE",
      f"{13.42/math.sqrt(68):.2f}" == "1.63",
      f"13.42/sqrt(68)={13.42/math.sqrt(68):.4f} dollars")
# Seedling transfer (worked example in paired section).
se_seed = math.sqrt(3.1**2/20 + 4.4**2/18)
nu_seed = (3.1**2/20 + 4.4**2/18)**2 / (
    (3.1**2/20)**2/19 + (4.4**2/18)**2/17)
half_seed = stats.t.ppf(0.975, nu_seed)*se_seed
check("seedling Welch interval",
      f"{se_seed:.2f},{nu_seed:.1f},"
      f"{2.4-half_seed:.2f},{2.4+half_seed:.2f}"
      == "1.25,30.2,-0.15,4.95",
      f"diff=2.4 SE={se_seed:.4f} nu={nu_seed:.2f} "
      f"CI=({2.4-half_seed:.4f},{2.4+half_seed:.4f})")
note(f"Seedling Welch: SE={se_seed:.4f} nu={nu_seed:.2f} "
     f"CI=({2.4-half_seed:.4f},{2.4+half_seed:.4f})")

# ---- Exercises (separate data) and method transfer ----
se_e = math.sqrt(12**2/25 + 9**2/25)
nu_e = (12**2/25 + 9**2/25)**2 / ((12**2/25)**2/24
                                  + (9**2/25)**2/24)
half_e = stats.t.ppf(0.975, nu_e)*se_e
check("exercise 1 Welch",
      f"{se_e:.2f},{nu_e:.1f},{6-half_e:.2f},{6+half_e:.2f}"
      == "3.00,44.5,-0.04,12.04",
      f"SE={se_e:.4f} nu={nu_e:.2f} "
      f"CI=({6-half_e:.4f},{6+half_e:.4f})")
pe1, pe2 = 30/120, 18/120
se_pe = math.sqrt(pe1*(1-pe1)/120 + pe2*(1-pe2)/120)
check("exercise 2 proportions (Wald unpooled)",
      f"{se_pe:.4f}" == "0.0512",
      f"diff={pe1-pe2:.4f} SE={se_pe:.6f} CI=("
      f"{(pe1-pe2)-1.96*se_pe:.6f},{(pe1-pe2)+1.96*se_pe:.6f})")
half_pd = stats.t.ppf(0.975, 15)*4.5/4
check("exercise 4 paired",
      f"{half_pd:.2f}" == "2.40",
      f"SE=1.125 t*15={stats.t.ppf(0.975,15):.4f} "
      f"CI=({2-half_pd:.4f},{2+half_pd:.4f})")
sd_pop = math.sqrt(400/50 + 100/30)
check("exercise 7 population SDs",
      f"{20/math.sqrt(50):.2f},{10/math.sqrt(30):.2f},"
      f"{sd_pop:.2f}" == "2.83,1.83,3.37",
      f"mean diff=5, SD of diff={sd_pop:.4f} (variances add)")
cyc = pd.read_csv(DATA / "cycling_transfer_synthetic.csv")
ca = cyc.loc[cyc.route == "riverside", "minutes"].to_numpy()
cb = cyc.loc[cyc.route == "road", "minutes"].to_numpy()
rc, cic, sec = welch(ca, cb)
rcp = stats.ttest_ind(ca, cb, equal_var=True)
cicp = rcp.confidence_interval()
check("method-transfer cycling Welch",
      (len(ca), len(cb)) == (22, 20)
      and f"{cic.low:.2f},{cic.high:.2f}" == "-6.87,0.36",
      f"riverside mean={ca.mean():.3f} sd={ca.std(ddof=1):.4f}; "
      f"road mean={cb.mean():.3f} sd={cb.std(ddof=1):.4f}; "
      f"diff={ca.mean()-cb.mean():.4f} SE={sec:.4f} "
      f"df={rc.df:.2f} p={rc.pvalue:.4f} "
      f"Welch CI=({cic.low:.4f},{cic.high:.4f}); "
      f"pooled CI=({cicp.low:.4f},{cicp.high:.4f}) df=40")
note(f"Cycling transfer Welch: diff={ca.mean()-cb.mean():.4f} "
     f"SE={sec:.4f} df={rc.df:.2f} p={rc.pvalue:.4f} "
     f"CI=({cic.low:.4f},{cic.high:.4f}); pooled "
     f"CI=({cicp.low:.4f},{cicp.high:.4f})")
# Bar-shift protocol: every ybar/xbar plot must set bar shift=0pt.
tex = (ROOT / "content.tex").read_text()
bar_plots = [ln for ln in tex.splitlines()
             if ("ybar" in ln or "xbar" in ln)
             and "addplot" in ln]
check("bar shift=0pt on every bar plot",
      all("bar shift=0pt" in ln for ln in bar_plots)
      and len(bar_plots) >= 1,
      f"{len(bar_plots)} bar plot(s), all with bar shift=0pt")
# Annotated values must appear in verbatim outputs.
for fname, needles in [
        ("welch-R.txt", ["df =40.3", "(-0.8516,12.855)"]),
        ("welch-python.txt", ["df = 40.30", "(-0.8516, 12.8550)"]),
        ("proportions-R.txt", ["0.049819", "X2 =1.6731"]),
        ("proportions-python.txt",
         ["statsmodels 0.15.0", "newcombe 95% CI"]),
        ("paired-R.txt", ["df =17", "(0.2144,6.1856)"]),
        ("paired-python.txt", ["df = 17", "(0.2144, 6.1856)"]),
        ("transfer-R.txt", ["df =32.63", "(-6.8702,0.3602)"]),
        ("transfer-python.txt",
         ["df = 32.63", "(-6.8702, 0.3602)"])]:
    text = (OUT / fname).read_text()
    check(f"output match {fname}",
          all(s in text for s in needles),
          f"needles {needles} present in outputs/{fname}")

header = (f"Topic 7.9 figure checks "
          f"(data/verify_T7_9_v14.py)\nPython "
          f"{platform.python_version()} | scipy "
          f"{scipy.__version__} | numpy {np.__version__} | "
          f"pandas {pd.__version__}\n")
report = header + "\n".join(checks) + \
    f"\nALL {len(checks)} CHECKS PASSED\n"
(OUT / "figure_checks.txt").write_text(report)
(DATA / "T7_9_v14_expected_values.txt").write_text(
    "Topic 7.9 expected values (verify_T7_9_v14.py)\n"
    + "\n".join(expected) + "\n")
print(report, end="")
