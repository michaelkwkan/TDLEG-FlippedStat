#!/usr/bin/env python3
"""Topic 6.2 v1.4: assert every slide number; write figure CSVs + expected values.
Run from topics/W06/T6_2/:  python3 data/verify_T6_2_v14.py"""
import csv, math, pathlib, re
from scipy.stats import binom, norm

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
exp, checks = [], []
def close(name, got, want, tol=5e-5):
    ok = abs(got - want) <= tol
    checks.append((name, ok)); exp.append(f"{name} = {got:.6f} (slide {want})")
    assert ok, f"{name}: {got} != {want}"
def check(name, ok, detail=""):
    checks.append((name, bool(ok))); exp.append(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}")
    assert ok, name

# Bernoulli indicator / survey Bin(10,0.3)
close("Var(I) p=0.3", 0.3*0.7, 0.21)
close("P(X=3) Bin(10,0.3)", binom.pmf(3,10,0.3), 0.2668)
close("0.7^7 factor", 0.7**7, 0.0823543, 5e-8)
close("P(X<=2) Bin(10,0.3)", binom.cdf(2,10,0.3), 0.3828)
close("P(X>=5) Bin(10,0.3)", binom.sf(4,10,0.3), 0.1503)
for k,w in [(0,0.0282),(1,0.1211),(2,0.2335),(4,0.2001),(5,0.1029),(6,0.0368),(7,0.0090)]:
    close(f"pmf Bin(10,0.3) k={k}", binom.pmf(k,10,0.3), w)
close("peak Bin(10,0.5) k=5", binom.pmf(5,10,0.5), 0.2461)
close("mean Bin(10,0.3)", 10*0.3, 3); close("var Bin(10,0.3)", 10*0.3*0.7, 2.1)
close("sd Bin(10,0.3)", math.sqrt(2.1), 1.449, 5e-4)
close("sd Bin(10,0.5)", math.sqrt(2.5), 1.581, 5e-4)
# Large-n preview Bin(100,0.3)
close("sd Bin(100,0.3)", math.sqrt(21), 4.583, 5e-4)
close("exact P(X>=40) Bin(100,0.3)", binom.sf(39,100,0.3), 0.0210)
close("normal approx continuity-corrected", norm.sf((39.5-30)/math.sqrt(21)), 0.0191)
close("normal approx uncorrected", norm.sf((40-30)/math.sqrt(21)), 0.0145)
close("z continuity boundary", (39.5-30)/math.sqrt(21), 2.07, 5e-3)
# Seeds Bin(20,0.8)
close("mean seeds", 20*0.8, 16); close("sd seeds", math.sqrt(3.2), 1.789, 5e-4)
close("P(X>=18) seeds", binom.sf(17,20,0.8), 0.2061)
# Tutorial Bin(12,0.4) -- Part B worked example
close("mean tutorial", 12*0.4, 4.8); close("var tutorial", 12*0.4*0.6, 2.88)
close("sd tutorial", math.sqrt(2.88), 1.70, 5e-3)
close("sd tutorial 4dp", math.sqrt(2.88), 1.6971)
close("P(X=5) tutorial", binom.pmf(5,12,0.4), 0.2270)
close("P(X<=3) tutorial", binom.cdf(3,12,0.4), 0.2253)
close("P(X>=5) tutorial", binom.sf(4,12,0.4), 0.5618)
close("sf off-by-one trap sf(5)=P(X>5)", binom.sf(5,12,0.4), 0.3348)
check("q90 tutorial = 7", binom.ppf(0.90,12,0.4) == 7)
close("P(X<=7) tutorial", binom.cdf(7,12,0.4), 0.9427)
close("P(X<=6) tutorial below 0.90", binom.cdf(6,12,0.4), 0.8418)
# Exercises (separate data) Bin(12,0.25)
close("exercise P(X=3)", binom.pmf(3,12,0.25), 0.2581)
close("exercise 0.75^9 factor", 0.75**9, 0.0750847, 5e-8)
close("exercise P(X=0)", binom.pmf(0,12,0.25), 0.0317)
close("exercise P(X=1)", binom.pmf(1,12,0.25), 0.1267)
close("exercise P(X<=1)", binom.cdf(1,12,0.25), 0.1584)
close("exercise mean", 12*0.25, 3); close("exercise sd", math.sqrt(12*0.25*0.75), 1.5)
# Method-transfer exercise Bin(15,0.6)
close("transfer mean", 15*0.6, 9); close("transfer var", 15*0.6*0.4, 3.6)
close("transfer sd", math.sqrt(3.6), 1.897, 5e-4)
close("transfer P(X>=12)", binom.sf(11,15,0.6), 0.0905)
close("transfer sf(12) trap", binom.sf(12,15,0.6), 0.0271)

# Datasets: tutorial file reconciles with slides (12 rows, 0 missing, 5 attended)
rows = list(csv.DictReader(open(HERE/"tutorial_attendance_synthetic.csv")))
check("tutorial csv rows = 12", len(rows) == 12)
check("tutorial csv missing (-9) = 0", sum(int(r["attended"]) == -9 for r in rows) == 0)
check("tutorial csv attended sum = 5", sum(int(r["attended"]) for r in rows) == 5)
scen = list(csv.DictReader(open(HERE/"model_scenarios_synthetic.csv")))
check("scenario csv rows = 7", len(scen) == 7)

# Figure CSVs (plotted with \addplot table; never hand-typed coordinates)
def write_csv(name, header, data):
    with open(HERE/name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)
fig1 = [(k, f"{binom.pmf(k,10,0.3):.6f}") for k in range(11)]
write_csv("fig_bin10_p03.csv", ["k","pmf"], fig1)
check("fig1 pmf bars sum to 1 (11 bars)", abs(sum(float(v) for _,v in fig1)-1) < 1e-5,
      f"sum={sum(float(v) for _,v in fig1):.6f}")
fig2 = [(k, f"{binom.pmf(k,10,0.3):.6f}", f"{binom.pmf(k,10,0.5):.6f}") for k in range(11)]
write_csv("fig_bin10_compare.csv", ["k","pmf_p03","pmf_p05"], fig2)
check("fig2 p=0.3 bars sum to 1", abs(sum(float(r[1]) for r in fig2)-1) < 1e-5)
check("fig2 p=0.5 bars sum to 1", abs(sum(float(r[2]) for r in fig2)-1) < 1e-5)
fig3 = [(k, f"{binom.pmf(k,100,0.3):.6f}") for k in range(15,46)]
write_csv("fig_bin100_p03.csv", ["k","pmf"], fig3)
s3 = sum(float(v) for _,v in fig3)
check("fig3 truncated support k=15..45 sums to 0.9993 (tail 0.0007 omitted)",
      abs(s3-0.9993) < 5e-4, f"sum={s3:.6f}")
check("fig3 one bar per k, 31 bars", len(fig3) == 31 and [k for k,_ in fig3] == list(range(15,46)))
close("fig3 peak pmf k=30", binom.pmf(30,100,0.3), 0.0868)

# Annotated values match verbatim outputs
for fn in ["binomial_tutorial_r.txt","binomial_tutorial_python.txt"]:
    txt = (TOPIC/"outputs"/fn).read_text()
    for token in ["0.2270","0.2253","0.5618","0.9427","1.6971"]:
        check(f"{fn} contains {token}", token in txt)
check("R output version 4.3.3", "R version 4.3.3" in (TOPIC/"outputs/binomial_tutorial_r.txt").read_text())
check("Python output version 3.12.3", "Python 3.12.3" in (TOPIC/"outputs/binomial_tutorial_python.txt").read_text())

# Figure protocol automated checks (bar shift / height / legend / copy-ready prompts)
tex = (TOPIC/"content.tex").read_text()
shifts = re.findall(r"bar shift=(-?[0-9.]+pt)", tex)
check("bar shift: single-series plots 0pt, grouped pair symmetric -7/+7pt",
      shifts == ["0pt","0pt","-7pt","7pt","0pt"], str(shifts))
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
check("key figure heights >= 4.5cm", len(heights)==3 and all(h>=4.5 for h in heights), str(heights))
check("legend inside only where data low (fig2 north east, bars there < 0.05)",
      "legend pos=north east" in tex and binom.pmf(8,10,0.3) < 0.05)
listings = re.findall(r"\\begin\{lstlisting\}.*?\\end\{lstlisting\}", tex, flags=re.S)
check("copy-ready prompt listings present (>=8)", len(listings) >= 8, str(len(listings)))
check("prompt listings plain text: no maths $", all("$" not in b for b in listings))
check("prompt listings straight quotes used", any('"tutorial_attendance_synthetic.csv"' in b for b in listings))
check("prompt listings breaklines + small", tex.count("breaklines=true") >= 8 and "basicstyle=\\ttfamily\\small" in tex)
check("copy-ready appendix present", "Appendix: Copy-Ready Prompts" in tex)
check("no student referral to prompts/*.md", "prompts/" not in tex)
check("answer-only frame wrapped ifFSselfstudy", "\\ifFSselfstudy" in tex)

(HERE/"T6_2_v14_expected_values.txt").write_text("\n".join(exp)+"\nALL CHECKS PASSED\n")
print(f"{len(checks)} checks; ALL CHECKS PASSED")
