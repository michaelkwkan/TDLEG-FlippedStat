#!/usr/bin/env python3
"""Generate every statistical-figure CSV for Topic 8.5 and verify the slides.

Run from the T8_5 folder:  python3 data/make_figure_data.py
Each fig_*.csv in data/ is plotted in content.tex with \\addplot table;
no density, bar height or plotted point is hand-typed in the .tex.
The assertions below tie the plotted values to the numbers printed on
the slides (expected values) and to the shipped synthetic datasets.
Check results are printed and written to outputs/figure_checks.txt.
"""
import csv
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.stats import chi2, chi2_contingency, fisher_exact, hypergeom

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
checks = []


def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def read_counts(name):
    with open(DATA / name) as f:
        return list(csv.DictReader(f))


# --- p.12: chi-square df=3 density and shaded right tail from 2.56 ---
# Slide numbers: X^2 = 2.56, df = 3, p = 0.465 (formats 42/58/50/50, E=50).
formats = [int(r["count"]) for r in read_counts("formats_synthetic.csv")]
check("formats data", formats == [42, 58, 50, 50] and sum(formats) == 200,
      f"counts {formats}, n={sum(formats)}")
x2_stat = sum((o - 50) ** 2 / 50 for o in formats)
check("X^2 statistic", abs(x2_stat - 2.56) < 1e-12, f"X^2={x2_stat:.4f} (slide 2.56)")

dist = chi2(3)
xs = np.unique(np.concatenate([np.arange(0.0, 12.0001, 0.01),
                               np.arange(0.0, 0.1001, 0.001), [1.0, 2.56]]))
dens = dist.pdf(xs)
write_csv("fig_chi2_df3.csv", ["x", "density"],
          [(f"{x:.4f}", f"{d:.8f}") for x, d in zip(xs, dens)])
tail_x = xs[xs >= 2.56]
write_csv("fig_chi2_df3_tail.csv", ["x", "density"],
          [(f"{x:.4f}", f"{dist.pdf(x):.8f}") for x in tail_x])

peak = float(dist.pdf(1.0))
at_stat = float(dist.pdf(2.56))
p_tail = float(dist.sf(2.56))
check("density peak at x=1", abs(peak - 0.242) < 5e-4,
      f"chi2(3).pdf(1)={peak:.6f} (expected 0.242)")
check("density height at 2.56", abs(at_stat - 0.177) < 5e-4,
      f"chi2(3).pdf(2.56)={at_stat:.6f} (expected 0.177)")
check("right-tail p-value", f"{p_tail:.3f}" == "0.465",
      f"P(chi2_3>=2.56)={p_tail:.6f} (slide p=0.465)")
integral = float(np.trapz(dens, xs)) + float(dist.sf(12.0))
check("density integral over [0,12] + tail beyond 12 = 1",
      abs(integral - 1.0) < 1e-4,
      f"trapz={np.trapz(dens, xs):.6f} + sf(12)={dist.sf(12.0):.6f} = {integral:.6f}")
tail_area = float(np.trapz(dist.pdf(tail_x), tail_x)) + float(dist.sf(12.0))
check("shaded tail area = p", abs(tail_area - p_tail) < 1e-4,
      f"shaded area={tail_area:.6f} vs sf(2.56)={p_tail:.6f}")

# --- p.15: Pearson residuals for the four formats ---
resid = [(o - 50) / np.sqrt(50) for o in formats]
check("residuals", [f"{r:+.2f}" for r in resid] == ["-1.13", "+1.13", "+0.00", "+0.00"],
      f"residuals {[round(r, 4) for r in resid]} (slide -1.13, +1.13, 0, 0)")
check("residual squares sum to X^2", abs(sum(r * r for r in resid) - 2.56) < 1e-12,
      f"sum r^2={sum(r * r for r in resid):.4f}")
write_csv("fig_residuals_neg.csv", ["x", "residual", "label"],
          [(i + 1, f"{r:.6f}" if r < 0 else "nan",
            f"{r:.2f}" if r < 0 else "") for i, r in enumerate(resid)])
write_csv("fig_residuals_pos.csv", ["x", "residual", "label"],
          [(i + 1, f"{r:.6f}" if r > 0 else "nan",
            f"+{r:.2f}" if r > 0 else "") for i, r in enumerate(resid)])

# --- p.16: four-format counts vs expected 50 ---
write_csv("fig_formats.csv", ["x", "count", "label"],
          [(i + 1, c, c) for i, c in enumerate(formats)])
check("formats bar sum", sum(formats) == 200, f"bar counts sum to n={sum(formats)}")

# --- p.27: study-mode pass rates vs expected 75% ---
study = read_counts("study_mode_synthetic.csv")
rates = [100 * int(r["pass"]) / (int(r["pass"]) + int(r["fail"])) for r in study]
check("study-mode rates", rates == [70.0, 80.0, 75.0],
      f"pass rates {rates} (slide 70/80/75, expected 75)")
write_csv("fig_study_mode.csv", ["x", "rate", "label"],
          [(i + 1, f"{r:.1f}", f"{r:.0f}\\%") for i, r in enumerate(rates)])

# --- p.34: MTR share by weather vs expected 56% ---
transport = read_counts("transport_synthetic.csv")
shares = [100 * int(r["mtr"]) / (int(r["mtr"]) + int(r["bus"])) for r in transport]
check("transport shares", shares == [68.0, 44.0],
      f"MTR shares {shares} (slide 68%/44%, expected 56%)")
write_csv("fig_rain_rainy.csv", ["x", "share", "label"], [(1, "68.0", "68\\%")])
write_csv("fig_rain_dry.csv", ["x", "share", "label"], [(2, "44.0", "44\\%")])

# --- p.40: sparse table, chi-square approx. vs Fisher exact p-values ---
sparse = np.array([[int(r["event"]), int(r["no_event"])]
                   for r in read_counts("sparse_table_synthetic.csv")])
check("sparse table", sparse.tolist() == [[4, 1], [1, 6]],
      f"table {sparse.tolist()}, n={sparse.sum()}")
_, p_approx, _, exp_sparse = chi2_contingency(sparse, correction=False)
_, p_exact = fisher_exact(sparse)
check("sparse p-values", f"{p_approx:.3f}" == "0.023" and f"{p_exact:.3f}" == "0.072",
      f"approx p={p_approx:.6f} (slide 0.023), Fisher p={p_exact:.6f} (slide 0.072), "
      f"min expected={exp_sparse.min():.2f} (slide 2.08)")
write_csv("fig_sparse_approx.csv", ["x", "p", "label"], [(1, f"{p_approx:.6f}", "0.023")])
write_csv("fig_sparse_exact.csv", ["x", "p", "label"], [(2, f"{p_exact:.6f}", "0.072")])

# --- p.50: Fisher hypergeometric bars, pilot trial margins fixed ---
pilot = np.array([[int(r["success"]), int(r["failure"])]
                  for r in read_counts("pilot_trial_synthetic.csv")])
check("pilot table", pilot.tolist() == [[8, 2], [3, 7]],
      f"table {pilot.tolist()}, n={pilot.sum()}")
# X = successes under treatment; margins: rows 10/10, successes total 11.
support = list(range(1, 11))  # min max(0, 10-9)=1, max min(10,11)=10
probs = [float(hypergeom.pmf(x, 20, 11, 10)) for x in support]
p_obs = probs[support.index(8)]
shaded = [p <= p_obs + 1e-15 for p in probs]
_, p_fisher = fisher_exact(pilot)
check("hypergeometric probs sum to 1", abs(sum(probs) - 1.0) < 1e-12,
      f"sum over x=1..10 = {sum(probs):.12f}")
check("P(X=8)", f"{p_obs:.4f}" == "0.0322", f"P(X=8)={p_obs:.6f} (slide 0.0322)")
check("shaded bars sum to Fisher p",
      abs(sum(p for p, s in zip(probs, shaded) if s) - p_fisher) < 1e-12
      and f"{p_fisher:.4f}" == "0.0698",
      f"shaded x={[x for x, s in zip(support, shaded) if s]} sum={p_fisher:.6f} "
      f"(slide p=0.0698)")
write_csv("fig_fisher_hypergeom.csv", ["x", "prob", "shaded"],
          [(x, f"{p:.8f}", int(s)) for x, p, s in zip(support, probs, shaded)])
write_csv("fig_fisher_central.csv", ["x", "prob"],
          [(x, "nan" if s else f"{p:.8f}") for x, p, s in zip(support, probs, shaded)])
write_csv("fig_fisher_shaded.csv", ["x", "prob"],
          [(x, f"{p:.8f}" if s else "nan") for x, p, s in zip(support, probs, shaded)])

# --- p.57: same percentages, different n (unpooled Wald 95% CIs) ---
# 70% vs 80%, equal groups: n=30 (15/group) and n=3000 (1500/group).
rows = {}
for total, y in ((30, 2), (3000, 1)):
    n = total // 2
    se = np.sqrt(0.70 * 0.30 / n + 0.80 * 0.20 / n) * 100
    rows[total] = (y, -10.0, -10.0 - 1.96 * se, -10.0 + 1.96 * se)
check("same-percentages CIs",
      (f"{rows[30][2]:.1f}", f"{rows[30][3]:.1f}",
       f"{rows[3000][2]:.1f}", f"{rows[3000][3]:.1f}")
      == ("-40.8", "20.8", "-13.1", "-6.9"),
      f"n=30 CI ({rows[30][2]:.2f}, {rows[30][3]:.2f}), "
      f"n=3000 CI ({rows[3000][2]:.2f}, {rows[3000][3]:.2f}) (slide endpoints)")
write_csv("fig_same_pct_n30.csv", ["y", "diff", "lo", "hi"],
          [(rows[30][0],) + tuple(f"{v:.4f}" for v in rows[30][1:])])
write_csv("fig_same_pct_n3000.csv", ["y", "diff", "lo", "hi"],
          [(rows[3000][0],) + tuple(f"{v:.4f}" for v in rows[3000][1:])])

header = (f"Topic 8.5 figure checks (data/make_figure_data.py)\n"
          f"Python {platform.python_version()} | scipy {scipy.__version__} | "
          f"numpy {np.__version__}\n")
report = header + "\n".join(checks) + f"\nALL {len(checks)} CHECKS PASSED\n"
(ROOT / "outputs" / "figure_checks.txt").write_text(report)
print(report, end="")
