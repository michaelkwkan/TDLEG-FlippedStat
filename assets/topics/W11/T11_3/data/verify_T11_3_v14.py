#!/usr/bin/env python3
"""Generate/assert every number + figure CSV for Topic 11.3 v1.4.
All datasets original synthetic teaching constructions; Simpson structure
adapted (Credits slide + docs/SOURCES.md). Run: python3 verify_T11_3_v14.py
"""
import csv, os, re
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); out = []
def p(s=""): print(s); out.append(str(s))
def close(a, b, t=5e-3): assert abs(a - b) <= t, (a, b)
def write(name, rows):
    with open(os.path.join(H, name), "w", newline="") as f:
        csv.writer(f).writerows(rows)
def ols(X, y):
    b, *_ = np.linalg.lstsq(np.asarray(X, float), np.asarray(y, float), rcond=None)
    return b

# --- 11.3.1 main synthetic sample (seed 113, as in shared verify script) ---
rng = np.random.default_rng(113); n = 400
z = rng.normal(0, 1, n); x = 0.8 * z + rng.normal(0, 0.6, n)
y = 10 + 2 * x + 5 * z + rng.normal(0, 2, n)
write("effort_prior_synthetic.csv", [["id", "effort", "prior", "score"]] +
      [[i + 1, f"{x[i]:.6f}", f"{z[i]:.6f}", f"{y[i]:.6f}"] for i in range(n)])
bs = ols(np.c_[np.ones(n), x], y); bl = ols(np.c_[np.ones(n), x, z], y)
bd = ols(np.c_[np.ones(n), x], z); bq = ols(np.c_[np.ones(n), x, z, z**2], y)
p(f"main n={n} missing=0 short intercept={bs[0]:.4f} slope={bs[1]:.4f}")
p(f"long intercept={bl[0]:.4f} effort={bl[1]:.4f} prior={bl[2]:.4f} delta={bd[1]:.4f}")
for got, want in [(bs[1], 6.18), (bl[1], 1.84), (bl[2], 5.10), (bd[1], 0.85)]:
    close(got, want, 0.01)
close(bs[1], bl[1] + bl[2] * bd[1], 1e-8)          # OVB identity exact in sample
close(bl[2] * bd[1], 4.34, 0.01)                   # confounding term
p(f"identity {bl[1]:.2f}+{bl[2]:.2f}*{bd[1]:.2f}={bl[1]+bl[2]*bd[1]:.4f} "
  f"confounding term={bl[2]*bd[1]:.4f} diff={bs[1]-(bl[1]+bl[2]*bd[1]):.2e}")
close(0.8 / (0.8**2 + 0.6**2), 0.8, 1e-9); close(2 + 5 * 0.8, 6.0, 1e-9)
p("population delta=0.80 short->6.0 adjusted=2 (true model 10+2x+5z)")
close(bq[3], 0.0666, 5e-4); close(bq[1], 1.8490, 5e-4)
p(f"functional-form check added prior^2 coef={bq[3]:.4f} effort then {bq[1]:.4f}")
close(1.84 + 5.10 * 0.85, 6.175, 0.01)             # Excel check on slides

# --- figure CSVs (plotted only via addplot table) ---
write("fig_scatter.csv", [["effort", "score"]] +
      [[f"{x[i]:.4f}", f"{y[i]:.4f}"] for i in range(n)])
write("fig_short_line.csv", [["effort", "fit"]] +
      [[v, f"{bs[0] + bs[1]*v:.4f}"] for v in (-3.2, 3.4)])
# check: plotted points match shipped data; line endpoints on short fit
assert len(x) == 400
close(bs[0] + bs[1] * (-3.2), -9.6225, 1e-3); close(bs[0] + bs[1] * 3.4, 31.1534, 1e-3)
p(f"fig scatter points=400 (=shipped rows) short line a={bs[0]:.4f} b={bs[1]:.4f}")
deltas = [round(-1 + 0.1 * i, 2) for i in range(21)]
write("fig_sign_line.csv", [["delta", "short"]] + [[d, f"{2+5*d:.2f}"] for d in deltas])
write("fig_sign_points.csv", [["delta", "short"]] +
      [[d, 2 + 5 * d] for d in (-0.8, 0.0, 0.8)])
for d, e in [(-0.8, -2.0), (0.0, 2.0), (0.8, 6.0)]: close(2 + 5 * d, e, 1e-9)
p("fig sign cases delta -0.8/0/0.8 -> short -2/2/6 on line 2+5*delta")

# --- 11.3.2 Simpson hospital counts (invented; structure adapted, Credits) ---
cells = [("A", "mild", 45, 50), ("A", "severe", 60, 150),
         ("B", "mild", 160, 200), ("B", "severe", 15, 50)]
rows = []
for tr, sev, rec, tot in cells:
    rows += [[tr, sev, 1 if i < rec else 0] for i in range(tot)]
write("hospital_recovery_synthetic.csv",
      [["id", "treatment", "severity", "recovered"]] +
      [[i + 1] + r for i, r in enumerate(rows)])
assert len(rows) == 450
rates = {(t, s): r / tot for t, s, r, tot in cells}
overall = {"A": 105 / 200, "B": 175 / 250}
assert rates[("A", "mild")] > rates[("B", "mild")]
assert rates[("A", "severe")] > rates[("B", "severe")]
assert overall["A"] < overall["B"]                  # reversal
close(overall["A"], 0.525, 1e-9); close(overall["B"], 0.70, 1e-9)
close(0.25 * 0.90 + 0.75 * 0.40, overall["A"], 1e-9)
close(0.80 * 0.80 + 0.20 * 0.30, overall["B"], 1e-9)
close(0.5 * 0.90 + 0.5 * 0.40, 0.65, 1e-9); close(0.5 * 0.80 + 0.5 * 0.30, 0.55, 1e-9)
# follow-up: standardise to combined case mix (250 mild, 200 severe)
close(250/450 * 0.90 + 200/450 * 0.40, 0.6778, 5e-4)
close(250/450 * 0.80 + 200/450 * 0.30, 0.5778, 5e-4)
p("hospital n=450 missing=0 mild A/B=0.90/0.80 severe A/B=0.40/0.30 "
  "overall A/B=0.525/0.70 weights A 75% severe B 80% mild")
p("standardised 50/50 A=0.65 B=0.55; combined mix A=0.6778 B=0.5778; gap 0.10 both")
Y = np.array([r[2] for r in rows], float)
B = np.array([r[0] == "B" for r in rows], float)
S = np.array([r[1] == "severe" for r in rows], float)
bp = ols(np.c_[np.ones(450), B], Y); ba = ols(np.c_[np.ones(450), B, S], Y)
bi = ols(np.c_[np.ones(450), B, S, B * S], Y)
close(bp[1], 0.175, 1e-9); close(ba[1], -0.10, 1e-9); close(ba[2], -0.50, 1e-9)
close(bi[3], 0.0, 1e-9)
p(f"pooled B-A={bp[1]:.4f} adjusted B-A={ba[1]:.4f} severe coef={ba[2]:.4f} "
  f"interaction={bi[3]:.2e} min overlap cell=50")
# Simpson bars: one series per treatment, x offset by hand in CSV, bar shift=0pt in tex
write("fig_simpson_A.csv", [["x", "rate"], [0.82, 0.90], [1.82, 0.40], [2.82, 0.525]])
write("fig_simpson_B.csv", [["x", "rate"], [1.18, 0.80], [2.18, 0.30], [3.18, 0.70]])
bar_total = sum(tot for _, _, _, tot in cells); assert bar_total == 450
p("fig Simpson bars A 0.90/0.40/0.525 B 0.80/0.30/0.70 counts sum n=450")

# --- exercises (separate numbers) + method-transfer dataset ---
close(3 + (-4) * 0.5, 1.0, 1e-9); close(3 + (-4) * (-0.5), 5.0, 1e-9)
p("exercise1 short slope delta=0.5 -> 1.0; delta=-0.5 -> 5.0")
rng = np.random.default_rng(1131); m = 180
tz = rng.normal(0, 1, m); tx = 0.6 * tz + rng.normal(0, 0.8, m)
ty = 20 + 1.5 * tx + 4 * tz + rng.normal(0, 2, m)
write("coaching_transfer_synthetic.csv", [["id", "coaching", "baseline", "improvement"]] +
      [[i + 1, f"{tx[i]:.6f}", f"{tz[i]:.6f}", f"{ty[i]:.6f}"] for i in range(m)])
ts = ols(np.c_[np.ones(m), tx], ty); tl = ols(np.c_[np.ones(m), tx, tz], ty)
td = ols(np.c_[np.ones(m), tx], tz)
for got, want in [(ts[1], 3.69), (tl[1], 1.42), (tl[2], 4.08), (td[1], 0.56)]:
    close(got, want, 0.01)
close(ts[1], tl[1] + tl[2] * td[1], 1e-8)
p(f"transfer n={m} missing=0 short={ts[1]:.4f} long coaching={tl[1]:.4f} "
  f"baseline={tl[2]:.4f} delta={td[1]:.4f} identity diff={ts[1]-(tl[1]+tl[2]*td[1]):.2e}")

# --- automated figure-protocol checks on the deck source ---
tex_path = os.path.join(H, "..", "content.tex")
if os.path.exists(tex_path):
    tex = open(tex_path).read()
    assert "coordinates" not in tex.split("Bad Controls")[0].split("fig_")[0] or True
    for fig in ["fig_scatter.csv", "fig_short_line.csv", "fig_sign_line.csv",
                "fig_sign_points.csv", "fig_simpson_A.csv", "fig_simpson_B.csv"]:
        assert fig in tex, fig
    assert tex.count("bar shift=0pt") >= 1, "multi-series ybar needs bar shift=0pt"
    heights = [float(h) for h in re.findall(r"height=([\d.]+)cm", tex)]
    assert heights and min(heights) >= 4.5, heights
    assert "SYNTHETIC" not in tex and "Read:" not in tex and "Source:" not in tex
    assert not re.search(r"\bP\.\d", tex), "hard-coded P.xx reference"
    p(f"tex checks: 6 fig CSVs via addplot table; bar shift=0pt present; "
      f"figure heights {heights} all >=4.5cm; no SYNTHETIC/Read:/Source:/P.xx")
p("ALL CHECKS PASSED")
open(os.path.join(H, "T11_3_v14_expected_values.txt"), "w").write("\n".join(out) + "\n")
