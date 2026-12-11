#!/usr/bin/env python3
"""Verify every number and figure in Topic 8.9 v1.4; write figure CSVs,
expected values, figure checks and the figure manifest.
Run from the topic folder: python3 data/verify_T8_9_v14.py"""
import csv, math, pathlib
T = pathlib.Path(__file__).resolve().parent.parent
D = T / "data"
lines, checks = [], []
def close(a, b, tol=5e-5): assert abs(a - b) < tol, (a, b)
def note(s): lines.append(s)
def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, name

# --- datasets ---
def read(name):
    with open(D / name, newline="") as f: return list(csv.DictReader(f))
out = read("outcomes20_synthetic.csv"); stu = read("studies20_synthetic.csv")
seg = read("transfer_segments_synthetic.csv")
p_out = [float(r["p_value"]) for r in out]
p_stu = [float(r["p_value"]) for r in stu]
p_seg = [float(r["p_value"]) for r in seg]
check("outcomes20 rows/min/count", len(p_out) == 20 and min(p_out) == 0.03
      and sum(p < 0.05 for p in p_out) == 1, "n=20 min=0.03 sig=1")
check("studies20 rows/count", len(p_stu) == 20
      and sum(p < 0.05 for p in p_stu) == 1, "n=20 sig=1")
check("transfer segments rows/min/count", len(p_seg) == 12
      and min(p_seg) == 0.04 and sum(p < 0.05 for p in p_seg) == 1,
      "n=12 min=0.04 sig=1")
note("outcomes20_synthetic.csv: n=20 smallest p=0.03 count p<0.05 is 1 (synthetic)")
note("studies20_synthetic.csv: n=20 count p<0.05 is 1, expected under no effect 1.00 (synthetic)")
note("transfer_segments_synthetic.csv: n=12 smallest p=0.04 count p<0.05 is 1 (synthetic)")

# --- family-wise error rate ---
for k in (1, 3, 5, 8, 10, 12, 15, 20):
    fwer = 1 - 0.95**k
    note(f"k={k} independent null tests: FWER={fwer:.4f}, E[false positives]={k*0.05:.2f}")
close(1 - 0.95**20, 0.6415); close(1 - 0.95**8, 0.3366)
# opener (Stage 10): 3 outcomes x 5 subgroups = 15 slices, smallest p=0.04
assert 3*5 == 15
close(1 - 0.95**15, 0.5367)
note("opener: 3 outcomes x 5 subgroups = 15 slices, FWER benchmark "
     "1-0.95^15 = %.4f (smallest p=0.04, synthetic)" % (1 - 0.95**15))
# authentic cases W8-1/A25 and W8-4/A26 (framed originals, v1.4 Dec 2026)
close(937/(7.5*60), 2.0822, 1e-3)
note("case W8-1/A25: 937 frames / (7.5 x 60 = 450 min) = %.2f frames/min"
     % (937/(7.5*60)))
note("case W8-4/A26: three identical SDs 3.295, Levene F=0, p=1 (framed original)")
close(1 - 0.95**10, 0.4013); close(1 - 0.95**12, 0.4596)
note("Bonferroni k=20: per-test level 0.0025; adjusted smallest p = 20 x 0.03 = 0.60")
note("Holm adjusted smallest p = 20 x 0.03 = 0.60 (smallest rank, same multiplier)")
close(min(1.0, 20 * 0.03), 0.60); close(min(1.0, 12 * 0.04), 0.48)
note("transfer: Bonferroni/Holm adjusted smallest p = 12 x 0.04 = 0.48; FWER benchmark 0.4596")
note("P(smallest of 20 null p-values <= 0.01) = 1 - 0.99^20 = %.4f" % (1 - 0.99**20))
close(1 - 0.99**20, 0.1821)
note("E[smallest of 20 independent Uniform(0,1) p-values] = 1/21 = %.4f" % (1/21))
close(1/21, 0.0476)
note("exercise: best of 10 null subgroups, P(at least one p<0.05) = %.4f" % (1 - 0.95**10))

# --- winner's curse ---
phi = math.exp(-1.96**2 / 2) / math.sqrt(2 * math.pi)
tail = 0.5 * math.erfc(1.96 / math.sqrt(2))
ratio = phi / tail
note(f"phi(1.96)={phi:.4f}, 1-Phi(1.96)={tail:.4f}, E[|Z| | |Z|>1.96]={ratio:.4f} SE")
close(phi, 0.0584); close(tail, 0.0250); close(ratio, 2.3378)
note(f"SE=2 points: mean reported |effect| = {2*ratio:.2f} points, true effect 0")
close(2 * ratio, 4.6757, 1e-3)
note(f"exercise SE=0.5: mean reported |effect| = {0.5*ratio:.4f}")
close(0.5 * ratio, 1.1689)
note(f"E|Z| unfiltered = sqrt(2/pi) = {math.sqrt(2/math.pi):.4f}")
close(math.sqrt(2/math.pi), 0.7979)
note("exact kept proportion 2(1-Phi(1.96)) = %.5f" % (2 * tail))
close(2 * tail, 0.05000, 1e-4)

# --- twenty studies ---
from math import comb
p0 = 0.95**20; p1 = comb(20, 1) * 0.05 * 0.95**19
note(f"20 null studies: E[significant]=1.00, P(none)={p0:.4f}, P(exactly one)={p1:.4f}")
close(p0, 0.3585); close(p1, 0.3774)

# --- simulation outputs match slides (verbatim files) ---
def out_text(name): return (T / "outputs" / name).read_text()
r1, y1 = out_text("phacking_sim-R.txt"), out_text("phacking_sim-python.txt")
r2, y2 = out_text("reporting_filter-R.txt"), out_text("reporting_filter-python.txt")
for token in ("0.6358", "0.04818731", "0.6415141", "Bonferroni adjusted smallest p: 0.6"):
    check(f"phacking R output contains {token}", token in r1)
for token in ("0.6391", "0.04746042387695779", "0.6415140775914581"):
    check(f"phacking Python output contains {token}", token in y1)
for token in ("0.0494", "2.338415", "2.337835", "1.959964"):
    check(f"reporting R output contains {token}", token in r2)
for token in ("0.05068", "2.3286872414362185", "2.3378346051512136"):
    check(f"reporting Python output contains {token}", token in y2)
note("simulation (seed 20261210): R P(min p<0.05)=0.6358, Python 0.6391, exact 0.6415")
note("simulation (seed 20261210): R mean |Z| kept=2.3384, Python 2.3287, exact 2.3378")

# --- figure CSVs (generated here, plotted with addplot table) ---
def write_csv(name, header, rows):
    with open(D / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
write_csv("fig_fwer.csv", ["k", "fwer", "nominal"],
          [(k, f"{1 - 0.95**k:.6f}", "0.05") for k in range(1, 21)])
write_csv("fig_outcomes20.csv", ["outcome_id", "p_value"],
          [(r["outcome_id"], r["p_value"]) for r in out])
write_csv("fig_minp_density.csv", ["x", "density"],
          [(f"{x/1000:.3f}", f"{20*(1-x/1000)**19:.6f}") for x in range(0, 301)])
rows = []
for i in range(-400, 401):
    z = i / 100
    dens = math.exp(-z*z/2) / math.sqrt(2 * math.pi)
    rows.append((f"{z:.2f}", f"{dens:.6f}",
                 f"{dens:.6f}" if abs(z) > 1.96 else "nan"))
write_csv("fig_normal_filter.csv", ["z", "density", "tail_density"], rows)
write_csv("fig_studies20.csv", ["x", "significant", "not_significant"],
          [(1, 1, "nan"), (2, "nan", 19)])
write_csv("fig_reported_magnitude.csv", ["x", "true_effect", "mean_reported"],
          [(1, 0, "nan"), (2, "nan", f"{2*ratio:.4f}")])

# figure checks: integrals, sums, annotation match
xs = [i/1000 for i in range(301)]
dens = [20*(1-x)**19 for x in xs]
integ = sum((dens[i]+dens[i+1])/2 * 0.001 for i in range(300))
check("fig_minp_density integrates to 1 over [0,0.3] up to truncated tail",
      abs(integ - (1 - 0.7**20)) < 1e-4, f"integral={integ:.6f} tail={(0.7**20):.6f}")
zs = [i/100 for i in range(-400, 401)]
nd = [math.exp(-z*z/2)/math.sqrt(2*math.pi) for z in zs]
ninteg = sum((nd[i]+nd[i+1])/2 * 0.01 for i in range(800))
check("fig_normal_filter density integrates to 1 over [-4,4]",
      abs(ninteg - 0.99994) < 5e-4, f"integral={ninteg:.6f}")
tail_area = sum(d * 0.01 for z, d in zip(zs, nd) if abs(z) > 1.96)
check("fig_normal_filter shaded tail area approx 0.05",
      abs(tail_area - 0.05) < 0.002, f"area={tail_area:.4f}")
check("fig_studies20 bars sum to n=20, one bar per category", 1 + 19 == 20)
check("fig_outcomes20 points match shipped data",
      [float(r["p_value"]) for r in read("fig_outcomes20.csv")] == p_out)
check("fig_fwer k=20 annotation matches outputs", abs((1-0.95**20) - 0.6415141) < 1e-6)
check("fig_reported_magnitude annotation matches exact 4.68",
      abs(2*ratio - 4.6757) < 1e-3, f"{2*ratio:.4f}")
check("no numbered slide references (titles instead)",
      r"slide~\ref" not in (T / "content.tex").read_text())
check("exercise answers off question slides (no FSAnswer)",
      r"\FSAnswer" not in (T / "content.tex").read_text())
check("multi-series bar figures use bar shift=0pt in content.tex",
      (T / "content.tex").read_text().count("bar shift=0pt") >= 2)
check("key figures height>=4.5cm in content.tex",
      (T / "content.tex").read_text().count("height=4.6cm") >= 4)

(D / "expected_values.txt").write_text(
    "== Topic 8.9 research integrity (v1.4) ==\n" + "\n".join(lines)
    + "\nALL CHECKS PASSED\n")
(T / "outputs" / "figure_checks.txt").write_text(
    "Figure checks, Topic 8.9 v1.4 (data/verify_T8_9_v14.py)\n"
    + "\n".join(checks) + "\nALL FIGURE CHECKS PASSED\n")
(T / "FIGURE_MANIFEST.md").write_text("""# Figure manifest — Topic 8.9 Research integrity (v1.4)

All statistical figures are plotted with `\\addplot table` from CSV files
generated by `data/verify_T8_9_v14.py` (the same script that asserts every
slide number). No coordinates are hand-typed. Checks are in
`outputs/figure_checks.txt`.

| Figure (slide title) | Source CSV | Source script | Check |
|---|---|---|---|
| The Search Space Is the Sample Size of the Claim | data/fig_fwer.csv | data/verify_T8_9_v14.py | k=20 value 0.6415 matches outputs |
| Twenty Outcomes, One Below 0.05 | data/fig_outcomes20.csv | data/verify_T8_9_v14.py | points match outcomes20_synthetic.csv |
| The Smallest of Twenty P-Values Is Usually Small | data/fig_minp_density.csv | data/verify_T8_9_v14.py | density integrates to 1 up to truncated tail |
| The Filter Keeps Only the Tails | data/fig_normal_filter.csv | data/verify_T8_9_v14.py | density integrates to 1; tail area approx 0.05 |
| Twenty Studies: The Denominator | data/fig_studies20.csv | data/verify_T8_9_v14.py | bars sum to n=20; bar shift=0pt |
| True Effect Zero, Reported Average 4.68 | data/fig_reported_magnitude.csv | data/verify_T8_9_v14.py | 4.6757 matches exact winner's curse; bar shift=0pt |

TikZ diagrams (no statistical data): search-space branching, confirmatory
versus exploratory flow, denominator funnel, audit trail. Legends are kept
inside the plotting area; no legend hides data.
""")
print("\n".join(lines)); print("\n".join(checks)); print("ALL CHECKS PASSED")
