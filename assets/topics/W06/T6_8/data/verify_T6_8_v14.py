#!/usr/bin/env python3
"""Assert every number in Topic 6.8 v1.4 and generate figure CSVs.

Run from the topic folder: python3 data/verify_T6_8_v14.py
Writes data/fig_*.csv and data/T6_8_v14_expected_values.txt.
"""
import csv, math
from fractions import Fraction as F
from statistics import NormalDist

def close(a, b, tol=5e-5):
    assert abs(a - b) < tol, (a, b)

# Items 1-8 (hand-worked practice)
close(0.01*0.90 + 0.99*0.05, 0.0585)
close(0.009/0.0585, 0.1538); assert 90+495 == 585
close(0.4*0.3, 0.12); close(0.4+0.3-0.12, 0.58); close(1-0.58, 0.42)
assert F(-2,2)+F(3,3)+F(10,6) == F(5,3)
assert F(4,2)+F(9,3)+F(100,6) == F(65,3)
assert F(65,3)-F(25,9) == F(170,9)
close(math.sqrt(170/9), 4.3461, 1e-4)
close(math.comb(20,6)*0.3**6*0.7**14, 0.1916)
assert math.comb(20,6) == 38760
close(20*0.3, 6); close(20*0.3*0.7, 4.2); close(math.sqrt(4.2), 2.0494, 1e-4)
pois = lambda k, lam=3: math.exp(-lam)*lam**k/math.factorial(k)
close(1-sum(pois(k) for k in range(6)), 0.0839)
close(1-sum(pois(k) for k in range(7)), 0.0335)   # follow-up P(X>6)
close(sum(pois(k) for k in range(6)), 0.9161)     # complement trap
nd = NormalDist(70, 10)
close(1-nd.cdf(85), 0.0668); close(nd.inv_cdf(0.90), 82.8155, 1e-3)
close(1-NormalDist().cdf(1.5), 1-0.9332, 1e-4)
close(math.exp(-10/6), 0.1889)  # item 7 (a); (b) P(T>16|T>6) is the same by memorylessness
close(math.exp(-16/6)/math.exp(-6/6), 0.1889)
close(100/2500, 0.04); close(math.sqrt(0.04*0.96/2500), 0.00392, 1e-5)
close(0.04-1.96*math.sqrt(0.04*0.96/2500), 0.0323, 1e-4)
close(0.04+1.96*math.sqrt(0.04*0.96/2500), 0.0477, 1e-4)
assert abs(0.04*0.96/0.002**2 - 9600) < 1e-6
assert sum([15,10,15,15,10,15,10,10]) == 100 and 5+60+5 == 70

# Transfer table + shipped dataset
rows = list(csv.DictReader(open("data/helpdesk_format_synthetic.csv")))
assert [int(r["total"]) for r in rows] == [600, 1400]
assert sum(int(r["spam"]) for r in rows) == 180
assert sum(int(r["total"]) for r in rows) == 2000
close(84/600, 0.1400); close(96/1400, 0.0686); close(84/180, 0.4667)
close(516/600, 0.86)
close(0.09/(0.09+0.90*0.05), 0.6667)              # follow-up prevalence

# Post-check illustration and exercises (separate data)
close(8/48, 0.1667, 1e-4)
close(math.comb(10,3)/1024, 0.1172); assert math.comb(10,3) == 120
close(0.019/0.117, 0.1624)
close(math.sqrt(0.031*0.969/500), 0.0078, 1e-4)
close(1-sum(pois(k,4) for k in range(7)), 0.1107)
close(sum(pois(k,4) for k in range(7)), 0.8893)
close(72/480, 0.1500); close(88/1100, 0.0800)     # method-transfer ex.

# Debrief check CSV and verbatim outputs agree with recomputation
chk = list(csv.DictReader(open("data/T6_8_debrief_check.csv")))
assert len(chk) == 9
out = open("outputs/debrief_check_6_8_python.txt").read()
out_r = open("outputs/debrief_check_6_8_R.txt").read()
assert out == out_r
for token in ["0.1538","0.1916","0.0839","0.0668","82.82",
              "0.1889","0.00392","0.1400","0.0686","0.0335","0.6667"]:
    assert token in out, token

# Figure CSVs (script-generated; plotted with \addplot table)
with open("data/fig_poisson3_body.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["k","pmf"])
    for k in range(6): w.writerow([k, f"{pois(k):.6f}"])
with open("data/fig_poisson3_tail.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["k","pmf"])
    for k in range(6,13): w.writerow([k, f"{pois(k):.6f}"])
with open("data/fig_transfer_rates.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["x","rate"])
    for x, r in [(1,84/600),(2,96/1400),(3,84/180)]:
        w.writerow([x, f"{r:.6f}"])

# Automated figure checks
body = [float(r["pmf"]) for r in
        csv.DictReader(open("data/fig_poisson3_body.csv"))]
tail = [float(r["pmf"]) for r in
        csv.DictReader(open("data/fig_poisson3_tail.csv"))]
assert len(body) == 6 and len(tail) == 7          # one bar per k
close(sum(body), 0.9161, 1e-4)                    # P(X<=5)
close(sum(tail), 0.0839, 1e-4)                    # annotated P(X>=6)
assert sum(body)+sum(tail) < 1                    # truncated at k=12
close(sum(body)+sum(tail)+sum(pois(k) for k in range(13,60)), 1, 1e-6)
rates = [float(r["rate"]) for r in
         csv.DictReader(open("data/fig_transfer_rates.csv"))]
assert len(rates) == 3
for got, want in zip(rates, [84/600, 96/1400, 84/180]):
    close(got, want, 1e-6)                        # points match data
assert "0.1400" in out and "0.0686" in out        # annotations match

tex = open("content.tex").read()
assert tex.count("bar shift=0pt") >= 2, "multi-series ybar needs bar shift=0pt"
assert "height=5.4cm" in tex
with open("data/T6_8_v14_expected_values.txt","w") as f:
    f.write("6.8 item1 P(+)=0.0585 PPV=0.1538 TP/FP per 10000 = 90/495\n")
    f.write("6.8 item2 0.12 0.58 0.42; item3 EV=5/3 E[X^2]=65/3 "
            "Var=170/9 SD=4.3461\n")
    f.write("6.8 item4 P(X=6)=0.1916 mean/var/SD=6/4.2/2.0494\n")
    f.write("6.8 item5 P(X>=6)=0.0839 P(X>6)=0.0335 complement=0.9161\n")
    f.write("6.8 item6 P(X>85)=0.0668 90th pct=82.82; "
            "item7 exp(-10/6)=0.1889 (memoryless part equal)\n")
    f.write("6.8 item8 phat=0.04 SE=0.00392 CI=(0.0323,0.0477) B=9600\n")
    f.write("6.8 transfer 0.1400 0.0686 reverse=0.4667 n=2000\n")
    f.write("6.8 post-check illustration 40/48 attrition=16.7% "
            "gain=11.0 SD=9.0\n")
    f.write("6.8 exercises 0.1172 0.1624 queue SE=0.0078 "
            "Poisson(4)>=7: 0.1107 complement 0.8893\n")
    f.write("6.8 method-transfer 72/480=0.1500 88/1100=0.0800\n")
    f.write("6.8 figures: Poisson bars body sum=0.9161 tail sum=0.0839; "
            "transfer rates match counts\n")
print("ALL CHECKS PASSED (Topic 6.8 v1.4)")
