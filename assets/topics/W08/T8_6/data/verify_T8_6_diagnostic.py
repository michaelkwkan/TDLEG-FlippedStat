#!/usr/bin/env python3
"""Generate and verify the realistic unequal-spread diagnostic example (W8-I).

Topic 8.6, Stage 10 tester fix. The original quiz example is kept unchanged
(identical residual pattern in every group, flagged on the slides as a
construction artefact); this script adds a second, realistic dataset whose
diagnostics must actually be read: three study-support formats, n = 14
students each, with genuinely unequal spreads.

Data are synthetic and script-generated: normal draws with a fixed seed,
rounded to whole marks, written to data/diagnostic_formats_synthetic.csv,
read back, and every number quoted on the diagnostic slides is recomputed
from the shipped CSV and asserted. Figure CSVs for the residual strip plot
are written from the same read-back data.

Run from the T8_6 folder:
  python3 data/verify_T8_6_diagnostic.py
(Python 3.12.3, numpy 1.26.4, scipy 1.11.4; Welch's ANOVA is computed from
its defining formula so no statsmodels is needed.)
"""
import csv
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
checks = []


def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------- generate (fixed seed; generating values stated) ----------------
# Generating model: Worksheet ~ N(66, 2.5^2), Discussion ~ N(69, 4.5^2),
# Studio ~ N(71, 7.5^2), n = 14 each, rounded to whole marks.
SEED = 1286
GROUPS = [("Worksheet", 66, 2.5), ("Discussion", 69, 4.5), ("Studio", 71, 7.5)]
rng = np.random.default_rng(SEED)
generated = {g: np.round(rng.normal(mu, sd, 14)).astype(int)
             for g, mu, sd in GROUPS}
write_csv("diagnostic_formats_synthetic.csv",
          ["student_id", "format", "score"],
          [(i + 1, g, int(s)) for i, (g, s) in enumerate(
              (g, s) for g, _, _ in GROUPS for s in generated[g])])

# ---------------- read back and verify ----------------
with open(DATA / "diagnostic_formats_synthetic.csv") as f:
    rows = list(csv.DictReader(f))
data = {g: np.array([float(r["score"]) for r in rows if r["format"] == g])
        for g, _, _ in GROUPS}
check("diagnostic data read back",
      len(rows) == 42 and all(list(data[g]) == list(generated[g])
                              for g, _, _ in GROUPS),
      "42 rows, 14 per format, scores match the seeded generation")

names = [g for g, _, _ in GROUPS]
means = {g: data[g].mean() for g in names}
sds = {g: data[g].std(ddof=1) for g in names}
medians = {g: float(np.median(data[g])) for g in names}
iqrs = {g: float(np.percentile(data[g], 75) - np.percentile(data[g], 25))
        for g in names}  # linear (type 7) quartiles, numpy default
ranges = {g: (float(data[g].min()), float(data[g].max())) for g in names}
var_ratio = max(sds.values()) ** 2 / min(sds.values()) ** 2
check("group summaries",
      abs(means["Worksheet"] - 65.857143) < 1e-6
      and abs(means["Discussion"] - 66.857143) < 1e-6
      and abs(means["Studio"] - 70.928571) < 1e-6
      and abs(sds["Worksheet"] - 2.6561) < 5e-5
      and abs(sds["Discussion"] - 4.3120) < 5e-5
      and abs(sds["Studio"] - 7.4675) < 5e-5,
      "means 65.86/66.86/70.93; SDs 2.66/4.31/7.47 marks")
check("medians, IQRs, ranges",
      medians == {"Worksheet": 66.0, "Discussion": 67.5, "Studio": 70.0}
      and iqrs == {"Worksheet": 3.75, "Discussion": 6.0, "Studio": 10.5}
      and ranges == {"Worksheet": (61.0, 70.0), "Discussion": (59.0, 73.0),
                     "Studio": (58.0, 81.0)},
      "medians 66.0/67.5/70.0; IQRs 3.75/6.00/10.50; ranges "
      "61-70 / 59-73 / 58-81")
check("variance ratio", abs(var_ratio - 7.904) < 1e-3,
      f"largest/smallest sample variance = {var_ratio:.2f} (about 7.9)")

resid = np.concatenate([data[g] - means[g] for g in names])
lev = stats.levene(*data.values(), center="median")   # Brown-Forsythe
bart = stats.bartlett(*data.values())
shap = stats.shapiro(resid)
check("Brown-Forsythe Levene", abs(lev.statistic - 6.0400) < 5e-5
      and abs(lev.pvalue - 0.00519) < 5e-6,
      f"F(2,39) = {lev.statistic:.2f}, p = {lev.pvalue:.4f}")
check("Bartlett", abs(bart.statistic - 12.6340) < 5e-5
      and abs(bart.pvalue - 0.00181) < 5e-6,
      f"K^2 = {bart.statistic:.2f} on 2 df, p = {bart.pvalue:.4f}")
check("Shapiro-Wilk residuals", abs(shap.statistic - 0.9751) < 5e-5
      and abs(shap.pvalue - 0.481) < 5e-4,
      f"W = {shap.statistic:.3f}, p = {shap.pvalue:.3f} "
      "(no normality flag; spread is the problem, not shape)")

classic = stats.f_oneway(*data.values())


def welch_anova(gs):
    """Welch's one-way ANOVA from its defining formula."""
    k = len(gs)
    n = np.array([len(g) for g in gs], float)
    m = np.array([g.mean() for g in gs])
    v = np.array([g.var(ddof=1) for g in gs])
    w = n / v
    W = w.sum()
    mw = (w * m).sum() / W
    lam = (((1 - w / W) ** 2) / (n - 1)).sum()
    F = ((w * (m - mw) ** 2).sum() / (k - 1)) / (1 + 2 * (k - 2) / (k ** 2 - 1) * lam)
    df2 = (k ** 2 - 1) / (3 * lam)
    return F, df2, stats.f.sf(F, k - 1, df2)


wF, wdf2, wp = welch_anova([data[g] for g in names])
check("classic ANOVA", abs(classic.statistic - 3.7227) < 5e-5
      and abs(classic.pvalue - 0.03314) < 5e-6,
      f"F(2,39) = {classic.statistic:.2f}, p = {classic.pvalue:.4f}")
check("Welch ANOVA", abs(wF - 2.8357) < 5e-5 and abs(wdf2 - 22.94) < 1e-2
      and abs(wp - 0.07935) < 5e-6,
      f"F(2,{wdf2:.2f}) = {wF:.2f}, p = {wp:.4f} "
      "(denominator df spent from 39 to about 22.9)")

pairs = {}
for a, b in [("Discussion", "Worksheet"), ("Studio", "Worksheet"),
             ("Studio", "Discussion")]:
    r = stats.ttest_ind(data[a], data[b], equal_var=False)
    pairs[f"{a}-{b}"] = (means[a] - means[b], r.pvalue,
                         min(1.0, 3 * r.pvalue))
check("pairwise Welch t, Bonferroni",
      abs(pairs["Discussion-Worksheet"][0] - 1.0) < 1e-9
      and abs(pairs["Studio-Worksheet"][0] - 5.071429) < 1e-6
      and abs(pairs["Studio-Discussion"][0] - 4.071429) < 1e-6
      and abs(pairs["Discussion-Worksheet"][2] - 1.0) < 1e-12
      and abs(pairs["Studio-Worksheet"][2] - 0.0872) < 5e-5
      and abs(pairs["Studio-Discussion"][2] - 0.2759) < 5e-5,
      "; ".join(f"{k} diff={v[0]:.2f} Welch p={v[1]:.4f} Bonf={v[2]:.4f}"
                for k, v in pairs.items()))

# ---------------- figure CSVs (residual strip plot) ----------------
jit = np.linspace(-0.16, 0.16, 14)
for i, g in enumerate(names, start=1):
    write_csv(f"fig_diag_resid_{g}.csv", ["x", "resid"],
              [(f"{x:.3f}", f"{s - means[g]:.4f}")
               for x, s in zip(i + jit, data[g])])
pts = sum(1 for g in names
          for _ in open(DATA / f"fig_diag_resid_{g}.csv")) - 3
check("figure residual points", pts == 42,
      "42 plotted residuals match shipped data")

expected = [
    "Topic 8.6 diagnostic example expected values "
    "(verify_T8_6_diagnostic.py)",
    f"Seed {SEED}; generating N(66,2.5^2)/N(69,4.5^2)/N(71,7.5^2), "
    "n=14 each, rounded to whole marks; file "
    "diagnostic_formats_synthetic.csv",
    "Means 65.86/66.86/70.93; SDs 2.66/4.31/7.47; medians "
    "66.0/67.5/70.0; IQRs 3.75/6.00/10.50; ranges 61-70/59-73/58-81",
    f"Variance ratio largest/smallest = {var_ratio:.4f}",
    f"Brown-Forsythe Levene F(2,39)={lev.statistic:.4f} "
    f"p={lev.pvalue:.6f}; Bartlett K2={bart.statistic:.4f} "
    f"p={bart.pvalue:.6f}",
    f"Shapiro-Wilk residuals W={shap.statistic:.4f} p={shap.pvalue:.6f}",
    f"Classic F(2,39)={classic.statistic:.4f} p={classic.pvalue:.6f}; "
    f"Welch F(2,{wdf2:.4f})={wF:.4f} p={wp:.6f}",
    "; ".join(f"{k} diff={v[0]:.4f} Welch p={v[1]:.6f} Bonf={v[2]:.6f}"
              for k, v in pairs.items()),
    f"Versions: Python {platform.python_version()}, scipy "
    f"{scipy.__version__}, numpy {np.__version__}",
]
(DATA / "T8_6_diagnostic_expected_values.txt").write_text(
    "\n".join(expected) + "\n")
OUT.mkdir(exist_ok=True)
(OUT / "diagnostic_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(checks))
print(f"{len(checks)} checks, all PASS")
