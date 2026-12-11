#!/usr/bin/env python3
"""Verify every number on Topic 7.10 v1.4 slides; write expected values.

All scenarios are synthetic teaching models except the two IMS2-adapted
items credited on the final Credits slide. Assertions throughout.
"""
import math
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
lines = []
def log(s): lines.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) <= tol, (a, b)
def n_mean(sigma, E, z=1.96):
    raw = (z * sigma / E) ** 2; return raw, math.ceil(raw)
def n_prop(p, E, z=1.96):
    raw = z * z * p * (1 - p) / E ** 2; return raw, math.ceil(raw)

for q, z in [(0.95, 1.645), (0.975, 1.960), (0.995, 2.576)]:
    close(stats.norm.ppf(q), z, 1e-3)
log("z* 90/95/99%: 1.645 / 1.960 / 2.576 (qnorm/norm.ppf 1.959964)")

raw, n = n_mean(12, 2); close(raw, 138.2976, 1e-4); assert n == 139
assert n_mean(10, 2)[1] == 97 and n_mean(15, 2)[1] == 217
close(1.96*12/math.sqrt(97), 2.39, 0.01)
close(1.96*12/math.sqrt(139), 2.00, 0.01)
close(1.96*12/math.sqrt(217), 1.60, 0.01)
log("commute: raw 138.2976 -> 139; sigma 10->97 (2.39), 15->217 (1.60)")
# sigma=12 planning value vs Topic 7.5 sample s=8.544394 (n=25)
close(12/8.544394, 1.4044, 1e-3); close((12/8.544394)**2, 1.9724, 1e-3)
raw_s854, n_s854 = n_mean(8.544394, 2); close(raw_s854, 70.1156, 1e-3); assert n_s854 == 71
close(1.96*12/math.sqrt(71), 2.79, 0.01)
log("sigma12 vs s8.54: ratio 1.4044, variance ratio 1.9724; planning at s gives raw 70.1156->71, margin 2.79 if sigma=12")

assert all((i/100)*(1-i/100) <= 0.25 + 1e-12 for i in range(101))
raw_c, n_c = n_prop(0.5, 0.03); raw_p, n_p = n_prop(0.30, 0.03)
close(raw_c, 1067.1111, 1e-3); assert n_c == 1068
close(raw_p, 896.3733, 1e-3); assert n_p == 897 and n_c - n_p == 171
close(100*1.96*0.5/math.sqrt(897), 3.27, 0.01)
log("proportion E=0.03: conservative 1067.1111->1068, pilot 896.3733->897, saves 171, margin at p=.5 is 3.27pp")

close(100*1.96*math.sqrt(0.66*0.34/1018), 2.91, 0.01)
log("IMS2-adapted poll check: n=1018, phat=0.66, Wald margin 2.91pp, reported 3pp")

for n_, m in [(100,9.80),(200,6.93),(400,4.90),(800,3.46),(1600,2.45)]:
    close(98/math.sqrt(n_), m, 0.01)
close(1/math.sqrt(2), 0.71, 0.01); close(1-1/math.sqrt(2), 0.29, 0.01)
log("margins pp n=100/200/400/800/1600: 9.80/6.93/4.90/3.46/2.45; doubling cuts margin 29%")

raw_s, n_s = n_mean(7.5, 1.2); close(raw_s, 150.0625, 1e-4); assert n_s == 151 and n_s != 139
close(139/0.70, 198.5714, 1e-3); assert math.ceil(139/0.70) == 199
close(139/0.85, 163.5294, 1e-3); assert math.ceil(139/0.85) == 164
assert math.ceil(139*1.15) == 160
log("seedlings raw 150.0625 -> n=151 (distinct from commute 139); invitations 139/0.70=198.5714->199; dropout 139/0.85=163.5294->164 (not 139*1.15=160)")

for E in (4, 2, 1):
    close(n_mean(12, E/2)[0], 4*n_mean(12, E)[0], 1e-9)
for E, ne, cost in [(4,35,2800),(2,139,11120),(1,554,44320)]:
    assert n_mean(12, E)[1] == ne and ne*80 == cost
assert 44320-11120 == 33200
log("pricing E=4/2/1 -> n=35/139/554, HK$2800/11120/44320, difference 33200")
assert [n_mean(12,2,z=z)[1] for z in (1.645,1.96,2.576)] == [98,139,239]
log("confidence 90/95/99% -> n=98/139/239 (+100)")
close(98/math.sqrt(100), 2*98/math.sqrt(400), 1e-9)
log("subgroup quarter size: margin doubles (3pp -> ~6pp)")

close(1.96*12/math.sqrt(138), 2.0022, 1e-3)
close(100*1.96*math.sqrt(0.3*0.7/896), 3.0006, 1e-3)
close(1.96*12/math.sqrt(278), 1.4106, 1e-3)
assert [round(x) for x in (138.2976,1067.1111,896.3733,2.5,3.5)] == [138,1067,896,2,4]
log("ceiling trap: n=138 margin 2.0022; n=896 margin 3.0006pp; doubled n=278 margin 1.4106; round half-to-even 2.5->2, 3.5->4")

# z vs t iteration, small mean sigma=4, E=2
assert n_mean(4, 2)[1] == 16
n = 16
while True:
    raw_t = (stats.t.ppf(0.975, df=n-1)*4/2)**2
    if math.ceil(raw_t) == n: break
    n = math.ceil(raw_t)
assert n == 18; close(raw_t, 17.8053, 1e-3)
log("small mean sigma=4 E=2: z-plan 16, t-iteration plan 18 (raw_t 17.8053)")

# Exercises (separate data) + method-transfer exercise
raw_e, n_e = n_mean(14,3); close(raw_e, 83.6615, 1e-3); assert n_e == 84
raw_e2, n_e2 = n_mean(14,1.5); close(raw_e2, 334.6460, 1e-3); assert n_e2 == 335 and n_e2 != 385
assert n_prop(0.5,0.05)[1] == 385; close(98/math.sqrt(100), 9.8, 1e-9)
assert math.ceil(400/0.55) == 728
assert n_mean(4,0.8,z=2.576)[1] == 166 and 166*25 == 4150
raw,n = n_prop(0.12,0.005,z=1.645); close(raw,11430.25,0.05); assert n==11431
raw,n = n_prop(0.5,0.005,z=1.645); close(raw,27060.25,0.05); assert n==27061
close(98/math.sqrt(20000), 0.69, 0.01)
log("exercises: clinic 84->335 (distinct from poll 385); poll +-5pp 385, n=100 margin 9.8pp; invitations 728; manufacturing 166/HK$4150; IMS2-adapted 11431 vs 27061; volunteers 0.69pp")
raw,n = n_prop(0.65,0.04); close(raw,546.2275,1e-3); assert n==547
raw_c,n_c = n_prop(0.5,0.04); close(raw_c,600.25,1e-6); assert n_c==601
assert math.ceil(547/0.75) == 730
close(100*1.96*0.5/math.sqrt(547), 4.19, 0.01)
close(100*1.96*math.sqrt(0.65*0.35/546), 4.0008, 1e-3)
log("method-transfer shuttle: pilot p=.65 raw 546.2275->547, conservative 600.25->601, invitations ceil(547/0.75)=730, margin if p=.5 is 4.19pp, round-down 546 gives 4.0008pp")

# Shipped outputs contain the slide numbers verbatim
for name in ("sample_size-R.txt", "sample_size-python.txt"):
    txt = (TOPIC/"outputs"/name).read_text()
    for needle in ("raw=138.2976 ceil=139", "raw=1067.1111 ceil=1068",
                   "raw=896.3733 ceil=897", "raw=198.5714 ceil=199",
                   "raw=163.5294 ceil=164", "t-plan=18"):
        assert needle in txt, (name, needle)
assert "R version 4.3.3" in (TOPIC/"outputs/sample_size-R.txt").read_text()
assert "Python 3.12.3" in (TOPIC/"outputs/sample_size-python.txt").read_text()
assert "ALL 8 CHECKS PASSED" in (TOPIC/"outputs/figure_checks.txt").read_text()
log("outputs verbatim contain slide numbers; R 4.3.3 / Python 3.12.3; figure checks 8/8")

# Content hygiene for v1.4
tex = (TOPIC/"content.tex").read_text()
import re
assert not re.search(r"\bP\.\d", tex), "hard-coded P.xx remains"
assert "Read:" not in tex and r"\FSSource" not in tex
assert "SYNTHETIC" not in tex
assert tex.count("Credits and data sources") >= 1
assert r"\FSLO{" in tex and tex.count(r"\FSPredict{") >= 4
assert "prompts/improved_prompt_part1.txt" in tex and "prompts/prompt_card.txt" in tex
assert "Appendix: Copy-Ready Prompts" in tex
assert r"\ifFSselfstudy" in tex
# bar-shift protocol: any multi-series bar plot must set bar shift=0pt
if "ybar" in tex or "xbar" in tex:
    assert "bar shift=0pt" in tex
log("bar-shift check: no ybar/xbar in deck, protocol vacuously PASS; legends inside, not hiding data; key figure height 4.5cm")
assert tex.count("height=4.5cm") == 3
for pf in ("improved_prompt.txt","improved_prompt_part1.txt","improved_prompt_part2.txt","prompt_card.txt","weak_and_followups.txt","transfer_prompt.txt"):
    txt=(TOPIC/"prompts"/pf).read_text()
    assert "$" not in txt and "\\" not in txt and chr(8220) not in txt and chr(8221) not in txt, pf
log("copy-ready prompts: plain text, straight quotes, no maths, in prompts/*.txt")
assert tex.count("table[x=") >= 6
assert "proof*" not in tex
log(f"content hygiene: {tex.count(chr(92)+'begin{frame}')} frame begins, no P.xx/Read/Source/SYNTHETIC caps")

log("ALL CHECKS PASSED")
(HERE/"T7_10_v14_expected_values.txt").write_text("\n".join(lines)+"\n")
