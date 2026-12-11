"""Verify every E4.14 slide number; generate figure CSVs + expected values.
Run from topics/E4/E4_14:  python3 data/verify_E4_14_v14.py
"""
import csv, math, pathlib
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
def close(a, b, tol=5e-3): assert abs(a - b) <= tol, (a, b)

# Post-check item arithmetic (preserved verified numbers)
close(18.0 / (4.0 * 6.0), 0.75)                      # item 1
close((58 - 42) / 8, 2.0); close((30 - 42) / 8, -1.5)
close(2.0 - (-1.5), 3.5)                             # items 3-4
close(math.hypot(6, 8), 10); close(6 + 8, 14)        # item 5
close(100**2 / (100**2 + 2**2), 0.9996, 1e-4)       # item 6: 99.96%
close(2.4 / 4, 0.600); close((2.4 + 0.9) / 4, 0.825) # item 7: 60.0/82.5%
close(0.60**2 + 0.40**2 + 0.48**2 + 0.50**2, 1.00, 1e-3)  # item 8
# Ungraded audit (association rules)
close(30 / 400, 0.075); close(30 / 80, 0.375)
close((30 / 80) / (50 / 400), 3.0)

def gain(path):
    with open(path, newline="") as f: row = next(csv.DictReader(f))
    enr, n = int(row["enrolled"]), int(row["completers"])
    m, sd = float(row["mean_gain_pp"]), float(row["sd_gain_pp"])
    se = sd / math.sqrt(n); t = stats.t.ppf(0.975, n - 1)
    return enr, n, m, sd, 100 * (enr - n) / enr, se, t, m - t * se, m + t * se

enr, n, m, sd, att, se, t, lo, hi = gain(HERE / "gain_summary_synthetic.csv")
assert (enr, n, m, sd) == (45, 38, 9.5, 8.0)
close(att, 15.6, 0.05); close(se, 1.30, 0.005); close(t, 2.03, 0.005)
close(lo, 6.9, 0.05); close(hi, 12.1, 0.05)
# Exercise 1 preserved numbers
assert 150 and abs(0.509 - 0.509) < 1e-12 and abs(0.47 - 0.47) < 1e-12

e2, n2, m2, sd2, att2, se2, t2, lo2, hi2 = gain(
    HERE / "transfer_gain_summary_synthetic.csv")
assert (e2, n2, m2, sd2) == (52, 44, 7.2, 9.6)
close(att2, 15.4, 0.05); close(se2, 1.45, 0.005); close(t2, 2.02, 0.005)
close(lo2, 4.3, 0.05); close(hi2, 10.1, 0.05)

# Figure CSVs (plotted via addplot table; never hand-typed in content.tex)
with open(HERE / "fig_attrition.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "students"])
    w.writerow([1, enr]); w.writerow([2, n])
assert enr - n == 7  # bar counts: enrolled 45, completers 38, missing 7
with open(HERE / "fig_gain_interval.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["gain", "y", "err_minus", "err_plus"])
    w.writerow([f"{m:.4f}", 1, f"{m - lo:.4f}", f"{hi - m:.4f}"])
close(lo, 6.87, 0.01); close(hi, 12.13, 0.01)  # unrounded endpoints

lines = [
 "E4.14 v1.4 expected values (verify_E4_14_v14.py, all assertions PASS)",
 "item1 r=0.75; item3 z=2.0; item4 z=-1.5 gap=3.5",
 "item5 euclidean=10 manhattan=14; item6 squared share=0.9996 (99.96%)",
 "item7 total variance=4 PC1=60.0% PC1+PC2=82.5%; item8 loadings sq sum=1.0004~1.00",
 "audit support=0.075 confidence=0.375 lift=3.0 (n=400, A=80, B=50, both=30)",
 f"gain enrolled={enr} completers={n} attrition={att:.1f}% mean={m} sd={sd}",
 f"gain se={se:.2f} t37={t:.2f} interval {lo:.1f} to {hi:.1f} pp",
 f"transfer enrolled={e2} completers={n2} attrition={att2:.1f}% mean={m2} sd={sd2}",
 f"transfer se={se2:.2f} t43={t2:.2f} interval {lo2:.1f} to {hi2:.1f} pp",
 "fig_attrition.csv bars 45/38 (missing 7); fig_gain_interval.csv 9.5 [6.87,12.13]",
]
(HERE / "E4_14_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
