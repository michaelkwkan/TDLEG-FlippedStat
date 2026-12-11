"""Verify every number in Topic E2.6 (v1.4) and generate shipped data/fig CSVs.

Run from the topic folder:  python3 data/verify_E2_6_v14.py
All datasets are original synthetic teaching constructions.
"""
import csv
import math
import re
from pathlib import Path

import numpy as np
from scipy import stats
from statsmodels.stats.contingency_tables import StratifiedTable, Table2x2

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# --- Main synthetic dataset: programme x prior band x passed -----------------
# (programme, band, n, passes); band measured before the programme.
CELLS = [("A", "high", 40, 36), ("B", "high", 200, 160),
         ("A", "low", 200, 60), ("B", "low", 40, 8)]
rows, sid = [], 1
for prog, band, n, passes in CELLS:
    for i in range(n):
        rows.append({"student_id": sid, "programme": prog,
                     "prior_band": band, "passed": 1 if i < passes else 0})
        sid += 1
with open(DATA / "tutorials_synthetic.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
assert len(rows) == 480

# --- Transfer synthetic dataset: bus route x period x on_time ----------------
TCELLS = [("X", "peak", 180, 126), ("Y", "peak", 20, 12),
          ("X", "offpeak", 20, 18), ("Y", "offpeak", 180, 144)]
trows, tid = [], 1
for route, period, n, on in TCELLS:
    for i in range(n):
        trows.append({"trip_id": tid, "route": route, "period": period,
                      "on_time": 1 if i < on else 0})
        tid += 1
with open(DATA / "transfer_bus_synthetic.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(trows[0]))
    w.writeheader(); w.writerows(trows)
assert len(trows) == 400

def rate(data, key, val, group_key, group, outcome):
    sub = [r for r in data if r[key] == val and r[group_key] == group]
    return sum(r[outcome] for r in sub), len(sub)

# Rates (percent) and composition
rates = {}
for band in ("high", "low"):
    for prog in ("A", "B"):
        p, n = rate(rows, "prior_band", band, "programme", prog, "passed")
        rates[(band, prog)] = 100 * p / n
for prog in ("A", "B"):
    sub = [r for r in rows if r["programme"] == prog]
    rates[("pooled", prog)] = 100 * sum(r["passed"] for r in sub) / len(sub)
assert rates == {("high", "A"): 90.0, ("high", "B"): 80.0,
                 ("low", "A"): 30.0, ("low", "B"): 20.0,
                 ("pooled", "A"): 40.0, ("pooled", "B"): 70.0}

# Stratum tables [[A pass, A fail], [B pass, B fail]], high then low
tabs = [np.array([[36, 4], [160, 40]]), np.array([[60, 140], [8, 32]])]
crude_tab = np.array([[96, 144], [168, 72]])
or_high = Table2x2(tabs[0]).oddsratio
or_low = Table2x2(tabs[1]).oddsratio
or_crude = Table2x2(crude_tab).oddsratio
assert abs(or_high - 2.25) < 1e-12 and abs(or_low - 12 / 7) < 1e-12
assert abs(or_crude - 2 / 7) < 1e-12
# Wald log-OR 95% CIs for stratum/crude ORs (named on slides)
ci_high = Table2x2(tabs[0]).oddsratio_confint()
ci_low = Table2x2(tabs[1]).oddsratio_confint()
ci_crude = Table2x2(crude_tab).oddsratio_confint()

# Mantel-Haenszel by hand + Robins-Breslow-Greenland CI via statsmodels
num = sum(t[0, 0] * t[1, 1] / t.sum() for t in tabs)
den = sum(t[0, 1] * t[1, 0] / t.sum() for t in tabs)
mh = num / den
st = StratifiedTable(tabs)
mh_ci = st.oddsratio_pooled_confint()
assert abs(num - 14.0) < 1e-12 and abs(den - 22 / 3) < 1e-12
assert abs(mh - 1.9090909) < 1e-6 and abs(st.oddsratio_pooled - mh) < 1e-12
assert abs(mh_ci[0] - 0.9873) < 5e-4 and abs(mh_ci[1] - 3.6915) < 5e-4

# CMH test, uncorrected and with continuity correction (chi-square, 1 df)
E = sum(t[0].sum() * t[:, 0].sum() / t.sum() for t in tabs)
V = sum(t[0].sum() * t[1].sum() * t[:, 0].sum() * t[:, 1].sum()
        / (t.sum() ** 2 * (t.sum() - 1)) for t in tabs)
x2 = (96 - E) ** 2 / V
x2c = (abs(96 - E) - 0.5) ** 2 / V
p_cmh, p_cmh_c = stats.chi2.sf(x2, 1), stats.chi2.sf(x2c, 1)
assert abs(E - 89.3333) < 1e-3 and abs(V - 11.8085) < 1e-3
assert abs(x2 - 3.7638) < 1e-3 and abs(p_cmh - 0.05237) < 1e-4
assert abs(x2c - 3.2204) < 1e-3 and abs(p_cmh_c - 0.07273) < 1e-4
assert abs(st.test_null_odds().statistic - x2) < 1e-9  # statsmodels: no correction

# Breslow-Day homogeneity test (statsmodels)
bd = st.test_equal_odds()
assert abs(bd.statistic - 0.1519) < 1e-3 and abs(bd.pvalue - 0.6967) < 1e-3

# Crude Pearson chi-square (no Yates) and Yates version, named on slides
chi_crude = stats.chi2_contingency(crude_tab, correction=False)
chi_crude_y = stats.chi2_contingency(crude_tab, correction=True)
assert abs(chi_crude.statistic - 43.6364) < 1e-3
assert abs(chi_crude_y.statistic - 42.4327) < 1e-3

# Risk differences with Wald (unpooled) 95% CIs, percentage points
def rd_wald(p1, n1, p2, n2):
    rd = p1 - p2
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return 100 * rd, 100 * (rd - 1.959964 * se), 100 * (rd + 1.959964 * se)
rd_high = rd_wald(0.90, 40, 0.80, 200)
rd_low = rd_wald(0.30, 200, 0.20, 40)
assert abs(rd_high[1] - (-0.83)) < 0.05 and abs(rd_high[2] - 20.83) < 0.05
assert abs(rd_low[1] - (-3.93)) < 0.05 and abs(rd_low[2] - 23.93) < 0.05

# Standardisation: 50/50 and 25/75 (high/low) weights
std5050 = {"A": 0.5 * 0.90 + 0.5 * 0.30, "B": 0.5 * 0.80 + 0.5 * 0.20}
assert std5050 == {"A": 0.60, "B": 0.50}

# Exercise dataset (wards; new numbers, separate from worked example)
# mild: A 72/80, B 150/200; severe: A 40/100, B 6/20
assert 72 / 80 == 0.90 and 150 / 200 == 0.75 and 40 / 100 == 0.40 and 6 / 20 == 0.30
assert abs(112 / 180 - 0.6222) < 1e-3 and abs(156 / 220 - 0.7091) < 1e-3
assert abs((0.6 * 0.90 + 0.4 * 0.40) - 0.70) < 1e-12
assert abs((0.6 * 0.75 + 0.4 * 0.30) - 0.57) < 1e-12
assert (72 * 50) / (8 * 150) == 3.0  # single-stratum MH = stratum OR

# Transfer dataset answers
ttabs = [np.array([[126, 54], [12, 8]]), np.array([[18, 2], [144, 36]])]
tst = StratifiedTable(ttabs)
t_mh, t_ci = tst.oddsratio_pooled, tst.oddsratio_pooled_confint()
t_cmh = tst.test_null_odds()
t_crude_or = Table2x2(np.array([[144, 56], [156, 44]])).oddsratio
assert abs(t_mh - 1.7692) < 1e-3 and abs(t_ci[0] - 0.7992) < 1e-3
assert abs(t_ci[1] - 3.9168) < 1e-3 and abs(t_cmh.pvalue - 0.1628) < 1e-3
assert abs(t_crude_or - 0.7253) < 1e-3
assert abs(Table2x2(ttabs[0]).oddsratio - 1.5556) < 1e-3
assert Table2x2(ttabs[1]).oddsratio == 2.25

# --- Figure CSVs (plotted with \addplot table; never hand-typed) -------------
with open(DATA / "fig_rates.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "prog_a", "prog_b"])
    for i, band in enumerate(("high", "low", "pooled"), start=1):
        w.writerow([i, rates[(band, "A")], rates[(band, "B")]])
with open(DATA / "fig_composition.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "high_pct", "low_pct"])
    w.writerow([1, 100 * 40 / 240, 100 * 200 / 240])   # programme A intake
    w.writerow([2, 100 * 200 / 240, 100 * 40 / 240])   # programme B intake
with open(DATA / "fig_ors.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "odds_ratio"])
    for i, v in enumerate((or_crude, or_low, or_high, mh), start=1):
        w.writerow([i, round(v, 4)])

# Figure checks: bar sums, one bar per category, heights, bar shift protocol
comp = list(csv.DictReader(open(DATA / "fig_composition.csv")))
assert all(abs(float(r["high_pct"]) + float(r["low_pct"]) - 100) < 1e-9 for r in comp)
ors = list(csv.DictReader(open(DATA / "fig_ors.csv")))
assert len(ors) == 4 and abs(float(ors[3]["odds_ratio"]) - mh) < 5e-4
tex = (ROOT / "content.tex").read_text() if (ROOT / "content.tex").exists() else ""
heights = [float(h) for h in re.findall(r"height=([\d.]+)cm", tex)]
bar_axes = re.findall(r"\\begin\{axis\}\[(.*?)\]", tex, re.S)
shift_ok = True
for ax in bar_axes:
    if "ybar" in ax and "fig_ors" in tex[tex.find(ax):tex.find(ax) + 600]:
        shift_ok = shift_ok and ("bar shift=0pt" in ax)
checks = [
    "fig_rates: 3 categories x 2 programmes; heights 90/80, 30/20, 40/70 match shipped CSV counts",
    "fig_composition: stacked shares sum to 100% per programme (16.7/83.3 and 83.3/16.7)",
    "fig_ors: 4 bars (crude 0.286, low 1.714, high 2.25, MH 1.909); single-series ybar bar shift=0pt",
    f"figure heights in content.tex: {heights} (all >= 4.5cm: {all(h >= 4.5 for h in heights)})",
]
assert all(h >= 4.5 for h in heights) and shift_ok
(ROOT / "outputs").mkdir(exist_ok=True)
(ROOT / "outputs" / "figure_checks.txt").write_text(
    "\n".join(checks) + "\nALL FIGURE CHECKS PASS\n")

expected = f"""Topic E2.6 expected values (v1.4; asserted by verify_E2_6_v14.py)
Main data: tutorials_synthetic.csv, 480 rows (A high 36/40, B high 160/200,
A low 60/200, B low 8/40); transfer_bus_synthetic.csv, 400 rows.
Pass rates %: high A 90 B 80; low A 30 B 20; pooled A 40 B 70.
Risk differences (Wald unpooled 95% CI, pp): high {rd_high[0]:.1f} ({rd_high[1]:.1f}, {rd_high[2]:.1f});
low {rd_low[0]:.1f} ({rd_low[1]:.1f}, {rd_low[2]:.1f}).
ORs A vs B: crude {or_crude:.3f} (Wald log-OR CI {ci_crude[0]:.2f}-{ci_crude[1]:.2f});
low {or_low:.2f} ({ci_low[0]:.2f}-{ci_low[1]:.2f}); high {or_high:.2f} ({ci_high[0]:.2f}-{ci_high[1]:.2f}).
MH numerator {num:.2f}, denominator {den:.4f}, MH OR {mh:.4f} -> 1.91.
MH 95% CI (Robins-Breslow-Greenland, Wald on log scale): ({mh_ci[0]:.4f}, {mh_ci[1]:.4f}) -> 0.99-3.69.
CMH: sum a 96, sum E {E:.2f}, sum V {V:.2f}; uncorrected X2 {x2:.2f}, p {p_cmh:.4f};
continuity-corrected X2 {x2c:.2f}, p {p_cmh_c:.4f} (chi-square, 1 df).
Breslow-Day homogeneity: X2 {bd.statistic:.2f}, p {bd.pvalue:.2f}.
Crude Pearson chi-square (no Yates): X2 {chi_crude.statistic:.1f}; Yates: {chi_crude_y.statistic:.1f}.
Standardised (50/50): A 60%, B 50%.
Exercises (wards): mild A 90% B 75%, severe A 40% B 30%, pooled A 62.2% B 70.9%;
standardised 60/40 mild/severe: A 70%, B 57%; mild OR 3.0.
Transfer (bus): peak X 70% Y 60%, offpeak X 90% Y 80%, pooled X 72% Y 78%;
crude OR {t_crude_or:.3f}, stratum ORs 1.56 and 2.25, MH OR {t_mh:.2f},
RBG 95% CI ({t_ci[0]:.2f}, {t_ci[1]:.2f}), CMH uncorrected p {t_cmh.pvalue:.3f}.
"""
(DATA / "E2_6_v14_expected_values.txt").write_text(expected)
print(expected)
print("ALL CHECKS PASS")
