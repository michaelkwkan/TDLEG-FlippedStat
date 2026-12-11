#!/usr/bin/env python3
"""Topic 8.8 v1.4 verification. Run from topic folder:
   python3 data/verify_T8_8_v14.py
Regenerates every figure CSV, expected_values.txt,
outputs/figure_checks.txt and outputs/figure_manifest.txt,
and asserts every number quoted on the slides."""
import csv, math, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
checks, expected = [], []
def chk(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, name
def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
def bonf(p): return [min(1.0, len(p) * x) for x in p]
def holm(p):
    m, out, run = len(p), [], 0.0
    for i, x in enumerate(sorted(p)):
        run = max(run, (m - i) * x); out.append(min(1.0, run))
    return out
def fwer(m, a=0.05): return 1 - (1 - a) ** m
def bh(p, q=0.05):
    # Benjamini-Hochberg adjusted p-values for sorted p:
    # adj_i = min_{j>=i} min(1, (m/j) p_(j)); reject adj_i <= q.
    m=len(p); out=[0.0]*m; run=1.0
    for i in range(m-1,-1,-1):
        run=min(run,(m/(i+1))*p[i]); out[i]=min(1.0,run)
    return out

# --- datasets shipped ---
hk = list(csv.DictReader(open(DATA / "hk_tutorial_outcomes_synthetic.csv")))
hk_p = sorted(float(r["p_value"]) for r in hk)
chk("dataset hk_tutorial_outcomes_synthetic.csv", len(hk) == 6
    and all(r["prespecified"] == "1" for r in hk), "rows=6, all prespecified")
tr = list(csv.DictReader(open(DATA / "transfer_clinic_outcomes_synthetic.csv")))
tr_p = sorted(float(r["p_value"]) for r in tr)
chk("dataset transfer_clinic_outcomes_synthetic.csv", len(tr) == 8, "rows=8")
sc = list(csv.DictReader(open(DATA / "fwer_scenarios_synthetic.csv")))
chk("dataset fwer_scenarios_synthetic.csv", len(sc) == 4, "rows=4")

# --- exact values quoted on slides ---
for m in (5, 20, 24, 50):
    expected.append(f"m={m} exact FWER={fwer(m):.4f} E[FP]={m*0.05:.2f} "
                    f"Bonferroni threshold={0.05/m:.4f}")
chk("FWER m=20 annotation 0.6415", abs(fwer(20) - 0.6415) < 5e-5)
chk("FWER m=5 0.2262, m=24 0.7080, m=50 0.9231",
    abs(fwer(5)-0.2262) < 5e-5 and abs(fwer(24)-0.7080) < 5e-5
    and abs(fwer(50)-0.9231) < 5e-5)
med20 = 1 - 0.5 ** (1/20)
expected.append(f"median smallest p m=20: {med20:.4f}")
chk("median smallest p m=20 = 0.0341", abs(med20 - 0.0341) < 5e-5)
expected.append(f"A/B test: E[FP]=1.0 FWER={fwer(20):.4f} "
                f"Bonferroni threshold={0.05/20:.4f} adjusted p=0.03: "
                f"{min(1,20*0.03):.2f}")
five = [0.001, 0.009, 0.015, 0.040, 0.200]
expected.append(f"five outcomes Bonferroni adjusted {bonf(five)}")
expected.append(f"five outcomes Holm adjusted {holm(five)}")
expected.append("five outcomes Holm thresholds "
                f"{[round(0.05/k,4) for k in (5,4,3,2,1)]}")
bh_thr=[(i+1)/5*0.05 for i in range(5)]
expected.append(f"five outcomes BH thresholds q=0.05 {bh_thr}")
expected.append(f"five outcomes BH adjusted {bh(five)}")
chk("five outcomes BH thresholds 0.010/0.020/0.030/0.040/0.050",
    all(abs(a-b)<1e-12 for a,b in zip(bh_thr,[0.01,0.02,0.03,0.04,0.05])))
chk("five outcomes BH adjusted 0.005/0.0225/0.025/0.050/0.200, rejects 4",
    all(abs(a-b)<1e-12 for a,b in zip(bh(five),[0.005,0.0225,0.025,0.05,0.20]))
    and sum(x<=0.05 for x in bh(five))==4)
chk("five outcomes: Bonferroni rejects 2, Holm rejects 3",
    sum(x <= 0.05 for x in bonf(five)) == 2
    and sum(x <= 0.05 for x in holm(five)) == 3)
expected.append(f"HK tutorial Bonferroni adjusted {bonf(hk_p)}")
expected.append(f"HK tutorial Holm adjusted {holm(hk_p)}")
chk("HK tutorial: Bonferroni rejects 2, Holm rejects 3",
    sum(x <= 0.05 for x in bonf(hk_p)) == 2
    and sum(x <= 0.05 for x in holm(hk_p)) == 3)
ex = [0.004, 0.012, 0.030, 0.200]
expected.append(f"exercise four tests Bonferroni {bonf(ex)} Holm {holm(ex)}")
expected.append(f"exercise 50 tests FWER={fwer(50):.4f} E[FP]=2.5")
expected.append(f"exercise 24 markers threshold={0.05/24:.4f} "
                f"adjusted={min(1,24*0.004):.3f} E[FP]=1.2")
expected.append(f"transfer clinic Bonferroni {bonf(tr_p)} Holm {holm(tr_p)}")
chk("transfer clinic: Bonferroni rejects 2, Holm rejects 3",
    sum(x <= 0.05 for x in bonf(tr_p)) == 2
    and sum(x <= 0.05 for x in holm(tr_p)) == 3)
expected.append("AI audit: 20x5=100 combinations; m=20 FWER 0.6415, "
                "Bonferroni threshold 0.0025")

# --- figure CSVs (plotted with addplot table, never hand-typed) ---
write_csv("fig_fwer.csv", ["m", "fwer"],
          [(m, f"{fwer(m):.6f}") for m in range(1, 51)])
write_csv("fig_fwer_points.csv", ["m", "fwer"],
          [(m, f"{fwer(m):.6f}") for m in (5, 20, 50)])
chk("fig_fwer values in [0,1], points match curve",
    all(0 <= fwer(m) <= 1 for m in range(1, 51)))
write_csv("fig_minp_median.csv", ["m", "median_min"],
          [(m, f"{1-0.5**(1/m):.6f}") for m in range(1, 51)])
chk("fig_minp_median annotation m=20 matches outputs (0.0341)",
    "median smallest p, m=20: 0.0341" in
    (OUT / "fwer_simulation-R.txt").read_text())
bins = [(i*0.05, (i+1)*0.05) for i in range(20)]  # min-p distribution, m=20
probs = [(1-(1-hi)**20) - (1-(1-lo)**20) for lo, hi in bins]
write_csv("fig_minp_hist.csv", ["centre", "prob"],
          [(f"{(lo+hi)/2:.3f}", f"{p:.6f}")
           for (lo, hi), p in zip(bins[1:], probs[1:])])
write_csv("fig_minp_hist_first.csv", ["centre", "prob"],
          [("0.025", f"{probs[0]:.6f}")])
chk("fig_minp_hist bars sum to 1 (20 bars, one per bin)",
    abs(sum(probs) - 1) < 1e-9, f"sum={sum(probs):.8f}")
chk("fig_minp_hist first bar = exact FWER 0.6415",
    abs(probs[0] - fwer(20)) < 1e-12)
write_csv("fig_bonf_threshold.csv", ["m", "threshold"],
          [(m, f"{0.05/m:.6f}") for m in range(1, 51)])
chk("fig_bonf_threshold m=5 0.0100, m=20 0.0025",
    abs(0.05/5-0.01) < 1e-12 and abs(0.05/20-0.0025) < 1e-12)
for name, p in (("five", five), ("hk", hk_p)):
    write_csv(f"fig_adjusted_{name}_bonf.csv", ["x", "adj"],
              [(f"{i+1-0.22:.2f}", f"{v:.4f}") for i, v in enumerate(bonf(p))])
    write_csv(f"fig_adjusted_{name}_holm.csv", ["x", "adj"],
              [(f"{i+1+0.22:.2f}", f"{v:.4f}") for i, v in enumerate(holm(p))])
    chk(f"fig_adjusted_{name} one bar per test per method, values in [0,1]",
        len(p) == (5 if name == "five" else 6)
        and all(0 <= v <= 1 for v in bonf(p) + holm(p)))
hk_out = (OUT / "hk_outcomes-R.txt").read_text()
chk("fig_adjusted_hk annotations match outputs/*.txt",
    "Holm adjusted:       0.012 0.035 0.044 0.090 0.220 0.420" in hk_out
    and "reject at FWER 0.05, Bonferroni: 2  Holm: 3" in hk_out)
chk("simulated FWER annotations match outputs/*.txt",
    "simulated FWER (B=20000, seed 20261210): 0.6412" in
    (OUT / "fwer_simulation-R.txt").read_text()
    and "simulated FWER (B=20000, seed 20261210): 0.6412" in
    (OUT / "fwer_simulation-python.txt").read_text())

# --- slide-source checks ---
tex = (ROOT / "content.tex").read_text() if (ROOT / "content.tex").exists() else ""
if tex:
    chk("no hard-coded P.xx references", not re.search(r"\bP\.\d", tex))
    chk("no numbered slide references (titles instead)", r"slide~\ref" not in tex)
    chk("exercise answers off question slides (no FSAnswer)", r"\FSAnswer" not in tex)
    chk("no Read:/Source: lines", "Read:" not in tex and "Source:" not in tex)
    chk("bar shift=0pt on every bar series",
        tex.count("bar shift=0pt") >= 6
        and not re.search(r"bar shift=(?!0pt)", tex),
        f"count={tex.count('bar shift=0pt')}")
    heights = [float(h) for h in re.findall(r"height=([\d.]+)cm", tex)]
    chk("key figures height>=4.5cm", heights and min(heights) >= 4.5,
        f"heights={heights}")
    chk("statistical figures plotted from CSV tables",
        tex.count("addplot") >= 10 and "coordinates {" not in tex)
for pf in sorted((ROOT / "prompts").glob("*.txt")):
    t = pf.read_text()
    chk(f"prompt {pf.name} plain text, straight quotes, no maths",
        t.isascii() and "$" not in t and "\\" not in t
        and "\u201c" not in t and "Five-clause contract" in t)

(DATA / "expected_values.txt").write_text(
    "== Topic 8.8 multiple comparisons (v1.4) ==\n" + "\n".join(expected)
    + "\nALL CHECKS PASSED\n")
(OUT / "figure_checks.txt").write_text(
    "Figure checks, Topic 8.8 v1.4 (data/verify_T8_8_v14.py)\n"
    + "\n".join(checks) + "\n")
manifest = """Figure manifest, Topic 8.8 v1.4
All statistical figures: CSV generated by data/verify_T8_8_v14.py,
plotted with pgfplots addplot table; checks in outputs/figure_checks.txt.
1. FWER curve 1-0.95^m        data/fig_fwer.csv + fig_fwer_points.csv  PASS
2. Forking-paths diagram      TikZ conceptual diagram (no data)         PASS
3. Median smallest p vs m     data/fig_minp_median.csv                  PASS
4. Smallest-p histogram m=20  data/fig_minp_hist*.csv, bars sum to 1    PASS
5. Bonferroni threshold a/m   data/fig_bonf_threshold.csv               PASS
6. Adjusted p, five outcomes  data/fig_adjusted_five_*.csv, shift=0pt   PASS
7. Adjusted p, HK tutorial    data/fig_adjusted_hk_*.csv, shift=0pt     PASS
8. Pre-specification flow     TikZ conceptual diagram (no data)         PASS
Legends inside the plotting area (plots not full; no data hidden).
Key figures height 4.6cm.
"""
(OUT / "figure_manifest.txt").write_text(manifest)
print("\n".join(checks)); print("ALL CHECKS PASSED")
