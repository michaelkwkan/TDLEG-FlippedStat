#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.9 v1.4. Synthetic data only.

Generates the shipped CSVs and figure CSVs (fixed seeds, stated below),
reads them back, and asserts all slide numbers: test-retest correlation
and Bland-Altman limits, Cronbach alpha (raw/standardised, correct and
forgotten recoding), split-half, length/reverse-item/attenuation
arithmetic, exercises, and the method-transfer dataset.
"""
import csv, math, re
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

def alpha_stats(X):
    """Return (raw alpha, standardised alpha, mean inter-item r)."""
    X = np.asarray(X, dtype=float); k = X.shape[1]
    C = np.cov(X, rowvar=False, ddof=1)
    raw = k / (k - 1) * (1 - np.trace(C) / C.sum())
    R = np.corrcoef(X, rowvar=False)
    rbar = (R.sum() - k) / (k * (k - 1))
    std = k * rbar / (1 + (k - 1) * rbar)
    return raw, std, rbar

def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)
    with (HERE / name).open(newline="") as f:
        return list(csv.DictReader(f))

# --- Test-retest totals: n=60, engineered r=0.82, mean diff 0.4, SD diff 3.2
# (seed 20261210; scores rounded to 0.1 point in the shipped CSV) ---
rng = np.random.default_rng(20261210); n = 60
z1 = rng.standard_normal(n); z1 = (z1 - z1.mean()) / z1.std(ddof=1)
z2 = rng.standard_normal(n)
z2 = z2 - (z2 @ z1) / (z1 @ z1) * z1; z2 = (z2 - z2.mean()) / z2.std(ddof=1)
r_target = 0.82; s = 3.2 / math.sqrt(2 * (1 - r_target))
first = np.round(55 + s * z1, 1)
retest = np.round(55.4 + s * (r_target * z1 + math.sqrt(1 - r_target**2) * z2), 1)
rows = write_csv("confidence_test_retest_synthetic.csv",
                 ["student_id", "first_score", "retest_score"],
                 [[i, f"{a:.1f}", f"{b:.1f}"] for i, (a, b) in
                  enumerate(zip(first, retest), 1)])
assert len(rows) == 60 and all(r["first_score"] and r["retest_score"] for r in rows)
F = np.array([float(r["first_score"]) for r in rows])
T = np.array([float(r["retest_score"]) for r in rows])
assert np.allclose(F, first) and np.allclose(T, retest)  # read-back exact
r = np.corrcoef(F, T)[0, 1]; d = T - F
z = np.arctanh(r); se = 1 / math.sqrt(n - 3)
ci = (np.tanh(z - 1.96 * se), np.tanh(z + 1.96 * se))
lo, hi = d.mean() - 1.96 * d.std(ddof=1), d.mean() + 1.96 * d.std(ddof=1)
close(F.mean(), 55.0, 0.05); close(T.mean(), 55.4, 0.05)
close(F.std(ddof=1), 5.3, 0.05); close(T.std(ddof=1), 5.3, 0.05)
close(r, 0.819, 0.001); close(r, 0.82, 0.01)
close(ci[0], 0.71, 0.01); close(ci[1], 0.89, 0.01)
close(d.mean(), 0.40, 0.01); close(d.std(ddof=1), 3.21, 0.01)
close(lo, -5.90, 0.01); close(hi, 6.70, 0.01)
# Hand calculation from the rounded summaries (preserved original numbers)
close(0.4 - 1.96 * 3.2, -5.87, 0.01); close(0.4 + 1.96 * 3.2, 6.67, 0.01)
# Follow-up shift check: +5 to every retest score
r_shift = np.corrcoef(F, T + 5)[0, 1]
close(r_shift, r, 1e-12); close((T + 5 - F).mean(), 5.40, 0.01)
close(lo + 5, -0.90, 0.01); close(hi + 5, 11.70, 0.01)
log(f"test-retest: n=60, means {F.mean():.1f}/{T.mean():.1f}, SDs "
    f"{F.std(ddof=1):.1f}/{T.std(ddof=1):.1f}, r={r:.3f}, Fisher 95% CI "
    f"({ci[0]:.2f}, {ci[1]:.2f}), mean diff {d.mean():.2f}, SD diff "
    f"{d.std(ddof=1):.2f}, limits ({lo:.2f}, {hi:.2f}); +5 shift: r "
    f"unchanged {r_shift:.3f}, mean diff 5.40, limits (-0.90, 11.70)")

# --- Six-item short form: item6 reverse-worded, shipped raw (seed 137) ---
rng = np.random.default_rng(137); theta = rng.standard_normal(n)
loads = [0.85, 0.80, 0.90, 0.75, 0.85, 0.80]; cols = []
for j in range(6):
    cont = 3.4 + 0.75 * loads[j] * theta + 0.55 * rng.standard_normal(n)
    cols.append(np.clip(np.round(cont), 1, 5))
X = np.array(cols).T  # correctly coded items (item6 already recoded here)
shipped = X.copy(); shipped[:, 5] = 6 - X[:, 5]  # raw reverse item as shipped
rows = write_csv("confidence_items_synthetic.csv",
                 ["student_id"] + [f"item{j}" for j in range(1, 6)] +
                 ["item6_reverse_raw"],
                 [[i] + [int(v) for v in row] for i, row in
                  enumerate(shipped, 1)])
assert len(rows) == 60
S = np.array([[float(r[c]) for c in
               [f"item{j}" for j in range(1, 6)] + ["item6_reverse_raw"]]
              for r in rows])
assert np.allclose(S, shipped)  # read-back exact
recoded = S.copy(); recoded[:, 5] = 6 - S[:, 5]
assert np.allclose(recoded, X)
raw, std, rbar = alpha_stats(recoded)
raw_b, std_b, rbar_b = alpha_stats(S)  # forgotten recoding
close(rbar, 0.450, 0.001); close(std, 0.831, 0.001); close(raw, 0.830, 0.001)
close(rbar_b, 0.148, 0.001); close(std_b, 0.510, 0.001); close(raw_b, 0.462, 0.001)
item_total = [np.corrcoef(recoded[:, j], recoded.sum(1) - recoded[:, j])[0, 1]
              for j in range(6)]
close(min(item_total), 0.44, 0.01); close(max(item_total), 0.69, 0.01)
assert int(np.argmin(item_total)) == 4  # item5 weakest
del5 = alpha_stats(np.delete(recoded, 4, axis=1))
close(del5[0], 0.834, 0.001); close(del5[1], 0.836, 0.001)
odd = recoded[:, [0, 2, 4]].sum(1); even = recoded[:, [1, 3, 5]].sum(1)
r_hh = np.corrcoef(odd, even)[0, 1]; sb = 2 * r_hh / (1 + r_hh)
close(r_hh, 0.642, 0.001); close(sb, 0.782, 0.001)
log(f"items: n=60, k=6, item means {np.round(recoded.mean(0),2)}, SDs "
    f"{np.round(recoded.std(0,ddof=1),2)}; recoded rbar={rbar:.3f} raw "
    f"alpha={raw:.3f} std alpha={std:.3f}; forgotten rbar={rbar_b:.3f} raw "
    f"{raw_b:.3f} std {std_b:.3f}; item-total "
    f"{[round(v,2) for v in item_total]}; alpha if item5 deleted raw "
    f"{del5[0]:.3f} std {del5[1]:.3f}; split-half r_hh={r_hh:.3f} "
    f"Spearman-Brown={sb:.3f}")

# --- Theoretical arithmetic on slides (preserved) ---
def std_alpha(k, rb): return k * rb / (1 + (k - 1) * rb)
close(std_alpha(3, 0.45), 0.71, 0.01); close(std_alpha(6, 0.45), 0.83, 0.01)
close(std_alpha(12, 0.45), 0.91, 0.01); close(std_alpha(6, 0.20), 0.60, 0.01)
close((10 * 0.45 - 5 * 0.45) / 15, 0.15, 1e-12)
close(std_alpha(6, 0.15), 0.51, 0.01)
close(2 * 0.70 / 1.70, 0.82, 0.01)                      # split-half example
close(0.50 * math.sqrt(0.80 * 0.90), 0.42, 0.01)        # attenuation
close(0.50 * math.sqrt(0.72), 0.424, 0.001)
log("theory: alpha k=3/6/12 at rbar 0.45 = 0.71/0.83/0.91; k=6 rbar 0.20 "
    "= 0.60; reverse-item rbar 0.15 alpha 0.51; Spearman-Brown 0.70 -> "
    "0.82; attenuation 0.50*sqrt(0.72) = 0.42")

# --- Exercises (separate numbers) ---
close(std_alpha(8, 0.35), 0.81, 0.01); close(std_alpha(4, 0.35), 0.68, 0.01)
close(0.30 / math.sqrt(0.75), 0.35, 0.01); close(2 * 0.70 / 1.70, 0.82, 0.01)
log("exercises: rbar 0.35 alpha k=8 0.81, k=4 0.68; disattenuated "
    "0.30/sqrt(0.75) = 0.35; Spearman-Brown 0.82")

# --- Method-transfer dataset: 5-item belonging scale, item5 reverse (seed 9006)
rng = np.random.default_rng(9006); th = rng.standard_normal(48); cols = []
for j in range(5):
    cont = 3.2 + 0.65 * th + 0.60 * rng.standard_normal(48)
    cols.append(np.clip(np.round(cont), 1, 5))
Y = np.array(cols).T; ship_y = Y.copy(); ship_y[:, 4] = 6 - Y[:, 4]
rows = write_csv("transfer_belonging_items_synthetic.csv",
                 ["student_id"] + [f"item{j}" for j in range(1, 5)] +
                 ["item5_reverse_raw"],
                 [[i] + [int(v) for v in row] for i, row in
                  enumerate(ship_y, 1)])
assert len(rows) == 48
SY = np.array([[float(r[c]) for c in
                [f"item{j}" for j in range(1, 5)] + ["item5_reverse_raw"]]
               for r in rows])
assert np.allclose(SY, ship_y)
rec_y = SY.copy(); rec_y[:, 4] = 6 - SY[:, 4]
t_raw, t_std, t_rbar = alpha_stats(rec_y)
tb_raw, tb_std, tb_rbar = alpha_stats(SY)
close(t_rbar, 0.375, 0.001); close(t_std, 0.750, 0.001); close(t_raw, 0.752, 0.001)
close(tb_rbar, 0.054, 0.001); close(tb_std, 0.222, 0.001); close(tb_raw, 0.171, 0.001)
log(f"transfer belonging: n=48, k=5, recoded rbar={t_rbar:.3f} raw "
    f"{t_raw:.3f} std {t_std:.3f}; forgotten rbar={tb_rbar:.3f} raw "
    f"{tb_raw:.3f} std {tb_std:.3f}")

# --- Figure CSVs (same script; plotted via \\addplot table) ---
rows = write_csv("fig_scatter.csv", ["first", "retest"],
                 [[f"{a:.1f}", f"{b:.1f}"] for a, b in zip(F, T)])
assert [float(r["first"]) for r in rows] == list(F)
assert [float(r["retest"]) for r in rows] == list(T)
write_csv("fig_identity.csv", ["x", "y"], [[40, 40], [72, 72]])
log("fig_scatter.csv: 60 plotted points match shipped test-retest CSV (PASS)")

mids = (F + T) / 2
rows = write_csv("fig_bland_altman.csv", ["mean_score", "diff"],
                 [[f"{a:.2f}", f"{b:.2f}"] for a, b in zip(mids, d)])
assert len(rows) == 60
write_csv("fig_ba_lines.csv", ["x", "mean_diff", "lower", "upper"],
          [[40, f"{d.mean():.2f}", f"{lo:.2f}", f"{hi:.2f}"],
           [72, f"{d.mean():.2f}", f"{lo:.2f}", f"{hi:.2f}"]])
log(f"fig_bland_altman.csv: 60 points; lines mean {d.mean():.2f}, limits "
    f"({lo:.2f}, {hi:.2f}) match outputs (PASS)")

bins = list(range(-9, 13, 3))
counts = [int(sum(1 for v in d if bins[i] <= v < bins[i + 1]))
          for i in range(len(bins) - 1)]
assert sum(counts) == 60
write_csv("fig_diff_hist.csv", ["bin_mid", "count"],
          [[(bins[i] + bins[i + 1]) / 2, counts[i]]
           for i in range(len(counts))])
log(f"fig_diff_hist.csv: 7 bins width 3 points, counts {counts} sum to 60, "
    "one bar per bin (PASS)")

ks = list(range(2, 21))
write_csv("fig_alpha_length.csv", ["k", "alpha_r45", "alpha_r20"],
          [[k, f"{std_alpha(k, 0.45):.4f}", f"{std_alpha(k, 0.20):.4f}"]
           for k in ks])
close(std_alpha(6, 0.45), std, 0.002)  # curve passes through dataset alpha
log("fig_alpha_length.csv: alpha(k) for rbar 0.45/0.20, k=2..20; at k=6 "
    "rbar 0.45 gives 0.831, matching dataset std alpha (PASS)")

write_csv("fig_alpha_bars.csv", ["x", "raw", "std"],
          [[1, f"{raw:.3f}", f"{std:.3f}"], [2, f"{raw_b:.3f}", f"{std_b:.3f}"]])
log(f"fig_alpha_bars.csv: recoded raw/std {raw:.3f}/{std:.3f}, forgotten "
    f"{raw_b:.3f}/{std_b:.3f} match outputs (PASS)")

write_csv("fig_item_total.csv", ["item", "item_total_r"],
          [[j + 1, f"{v:.3f}"] for j, v in enumerate(item_total)])
log(f"fig_item_total.csv: corrected item-total r "
    f"{[round(v,2) for v in item_total]}, 6 bars (PASS)")

rels = [i / 20 for i in range(6, 21)]  # 0.30 .. 1.00
write_csv("fig_attenuation.csv", ["reliability", "r_obs"],
          [[f"{v:.2f}", f"{0.50 * v:.4f}"] for v in rels])  # equal rel: sqrt(v*v)=v
close(0.50 * math.sqrt(0.80 * 0.90), 0.424, 0.001)
log("fig_attenuation.csv: r_obs = 0.50 * reliability (equal reliabilities), "
    "reliability 0.30..1.00; marked example 0.80/0.90 gives 0.42 (PASS)")

# --- Source guards (scoped lint) ---
tex = (TOPIC / "content.tex").read_text()
main = (TOPIC / "main.tex").read_text()
assert "\\FSVersion}{v1.4}" in main and "planned" not in main
for bad in ["Read:", "Source:", "\\FSSource", "jamovi", "SYNTHETIC",
            "\\tiny", "\\scriptsize", "\\resizebox", "prompts/"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex), "hard-coded P.xx"
assert "E1.LO4" in tex and tex.count("\\FSPredict") >= 6
assert tex.count("\\begin{frame}") == tex.count("\\FSID{"), \
    (tex.count("\\begin{frame}"), tex.count("\\FSID{"))
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
assert heights and min(heights) >= 4.5, heights
for needle in ["0.82", "0.83", "0.51", "lstinputlisting",
               "outputs/test_retest_r.txt", "outputs/test_retest_python.txt",
               "outputs/alpha_r.txt", "outputs/alpha_python.txt",
               "Copy-Ready Prompts Appendix", "Credits and Data Sources",
               "\\ifFSselfstudy", "addplot"]:
    assert needle in tex, needle
assert "coordinates" not in tex, "hand-typed coordinates"
log(f"source guards PASS: frames={tex.count(chr(92)+'begin{frame}')}, "
    f"figure heights {heights} cm (all >= 4.5), no Read:/Source:/P.xx/"
    "jamovi/hand-typed coordinates")
log("ALL CHECKS PASSED")
(HERE / "E1_9_v14_expected_values.txt").write_text("\n".join(out) + "\n")
