#!/usr/bin/env python3
"""Topic 6.3 v1.4: generate all topic-local CSVs and assert every slide number.
Run from topics/W06/T6_3/:  python3 data/verify_T6_3_v14.py
Statistical figures are plotted with \\addplot table from the fig_*.csv files
written here; no density/bar height/coordinate is hand-typed in content.tex.
"""
import csv, math, os, random, re, statistics
from scipy.stats import poisson, binom, chi2

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    assert cond, f"FAIL {name} {detail}"
def close(a, b, tol=5e-5): return abs(a - b) <= tol
def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# ---------- datasets (original synthetic teaching data) ----------
freq = {0:2, 1:7, 2:12, 3:15, 4:11, 5:7, 6:4, 7:1, 8:1}   # 60 valid hours
calls = [k for k, v in freq.items() for _ in range(v)]
random.Random(20261210).shuffle(calls)
rows, miss_at = [], {9, 31, 52}
it = iter(calls)
for i in range(1, 64):
    rows.append([i, -99 if i in miss_at else next(it)])
write_csv("clinic_hourly_synthetic.csv", ["hour_id", "calls"], rows)

daily = [0,0,1,1,1,3,3,3,3,5,5,5,8,8,8,11,11,14,16,16]      # overdispersion
write_csv("daily_counts_synthetic.csv", ["day", "count"],
          [[i+1, v] for i, v in enumerate(daily)])

tfreq = {0:14, 1:15, 2:7, 3:3, 4:1}                          # method transfer
transfer = [k for k, v in tfreq.items() for _ in range(v)]
random.Random(63).shuffle(transfer)
write_csv("transfer_printer_synthetic.csv", ["day", "jams"],
          [[i+1, v] for i, v in enumerate(transfer)])

# ---------- figure CSVs ----------
ks = list(range(0, 11))
write_csv("fig_pmf_lambda2_lambda4.csv", ["k", "k_lambda2", "k_lambda4", "p_lambda2", "p_lambda4"],
          [[k, k-0.18, k+0.18, f"{poisson.pmf(k,2):.6f}", f"{poisson.pmf(k,4):.6f}"] for k in ks])
write_csv("fig_clinic_pmf.csv", ["k", "p_body", "p_tail"],
          [[k, f"{poisson.pmf(k,3.2) if k<6 else 0:.6f}",
               f"{poisson.pmf(k,3.2) if k>=6 else 0:.6f}"] for k in range(0, 12)])
write_csv("fig_limit.csv", ["n", "value", "limit"],
          [[n, f"{(1-2/n)**n:.6f}", f"{math.exp(-2):.6f}"] for n in (5,10,20,50,200,2000)])
scen = [(200,0.01),(50,0.10),(20,0.25)]
write_csv("fig_approx.csv", ["x", "x_exact", "x_poisson", "exact", "poisson"],
          [[i+1, i+0.82, i+1.18, f"{binom.sf(4,n,p):.6f}", f"{poisson.sf(4,n*p):.6f}"]
           for i,(n,p) in enumerate(scen)])
bins = [(0,2),(3,5),(6,8),(9,11),(12,10**9)]
obs = [sum(a <= v <= b for v in daily) for a,b in bins]
exp = [20*(poisson.cdf(b,6.1)-poisson.cdf(a-1,6.1)) for a,b in bins]
write_csv("fig_overdispersion.csv", ["x", "x_observed", "x_expected", "observed", "expected"],
          [[i+1, i+0.82, i+1.18, obs[i], f"{exp[i]:.4f}"] for i in range(5)])
lam_hat = statistics.mean(calls)
write_csv("fig_hourly_obs_exp.csv", ["k", "k_observed", "k_expected", "observed", "expected"],
          [[k, k-0.18, k+0.18, freq.get(k,0), f"{60*poisson.pmf(k,lam_hat):.4f}"] for k in range(0,9)])

# ---------- figure checks ----------
for lam, kmax in [(2,10),(4,10),(3.2,11)]:
    s = poisson.cdf(kmax, lam); tail = poisson.sf(kmax, lam)
    chk(f"pmf lambda={lam} plotted+tail=1", close(s+tail, 1, 1e-12),
        f"plotted={s:.6f} tail={tail:.6f}")
chk("overdispersion observed bars sum n=20", sum(obs) == 20, str(obs))
chk("overdispersion expected bars sum 20", close(sum(exp), 20, 1e-9), f"{sum(exp):.6f}")
chk("hourly observed bars sum n=60", sum(freq.values()) == 60)
chk("hourly expected bars sum 60 (k=0..8 + tail)",
    close(sum(60*poisson.pmf(k,lam_hat) for k in range(9)) + 60*poisson.sf(8,lam_hat), 60, 1e-9))
chk("limit points match (1-2/n)^n",
    all(close((1-2/n)**n, v) for n,v in [(20,0.1216),(200,0.1340),(2000,0.1352)]))
chk("approx points match exact/Poisson table",
    close(binom.sf(4,200,0.01),0.0517) and close(poisson.sf(4,2),0.0527)
    and close(binom.sf(4,50,0.10),0.5688) and close(poisson.sf(4,5),0.5595)
    and close(binom.sf(4,20,0.25),0.5852))

# ---------- slide numbers ----------
N = {}
def rec(k, v, shown, tol=5e-5): N[k] = (v, shown); chk(k, close(v, shown, tol), f"{v:.6f} vs {shown}")
rec("clinic P(X=0) lam3.2", poisson.pmf(0,3.2), 0.0408)
rec("clinic P(X<=2)", poisson.cdf(2,3.2), 0.3799)
rec("clinic P(X<=5)", poisson.cdf(5,3.2), 0.8946)
rec("clinic P(X>=6)", poisson.sf(5,3.2), 0.1054)
rec("clinic SD sqrt3.2", math.sqrt(3.2), 1.79, 5e-3)
rec("half-hour P(X=0) lam1.6", poisson.pmf(0,1.6), 0.2019)
rec("half-hour P(X>=4) lam1.6", poisson.sf(3,1.6), 0.0788)
rec("seedlings P(X=0) lam1.5", poisson.pmf(0,1.5), 0.2231)
rec("seedlings P(X>=4)", poisson.sf(3,1.5), 0.0656)
rec("lam4 P(X>=8) about .05", poisson.sf(7,4), 0.0511)
rec("1000 items exact Bin(1000,.002) P>=5", binom.sf(4,1000,0.002), 0.0525)
rec("HK P(X=0) lam2.4", poisson.pmf(0,2.4), 0.0907)
rec("HK P(X>=5) lam2.4", poisson.sf(4,2.4), 0.0959)
rec("HK half-hour P(X=0) lam1.2", poisson.pmf(0,1.2), 0.3012)
rec("exercise1 P(X=0) lam2.5", poisson.pmf(0,2.5), 0.0821)
rec("exercise1 P(X>=5) lam2.5", poisson.sf(4,2.5), 0.1088)
rec("exercise4 P(X=3) lam3.2", poisson.pmf(3,3.2), 0.2226)
# overdispersion summaries
m, v = statistics.mean(daily), statistics.variance(daily)
chk("daily mean 6.1", close(m, 6.1, 1e-12)); chk("daily var 26.94", close(v, 26.94, 5e-3), f"{v:.4f}")
chk("daily var/mean 4.42", close(v/m, 4.42, 5e-3), f"{v/m:.4f}")
chk("dispersion stat 83.9", close(19*v/m, 83.9, 0.05), f"{19*v/m:.2f}")
chk("ratio 1.2 stat 22.8", close(19*1.2, 22.8, 1e-9))
chk("expected bins 1.15/7.44/8.14/2.82/0.45",
    all(close(e,s,5e-3) for e,s in zip(exp,[1.15,7.44,8.14,2.82,0.45])), str(exp))
chk("two-rate var 13 ratio 3.25", 4+9 == 13 and close(13/4, 3.25, 1e-12))
# Part B dataset summaries (must match outputs/*.txt annotations)
s2 = statistics.variance(calls)
chk("hourly n=60 mean", len(calls) == 60 and close(lam_hat, 194/60, 1e-12), f"{lam_hat:.4f}")
chk("hourly var/ratio", close(s2, 2.8938, 5e-4) and close(s2/lam_hat, 0.8950, 5e-4),
    f"var={s2:.4f} ratio={s2/lam_hat:.4f}")
disp = 59*s2/lam_hat
chk("hourly dispersion stat + chi2 approx p",
    close(disp, 52.80, 5e-3) and close(chi2.sf(disp, 59), 0.7018, 5e-4),
    f"D={disp:.2f} p={chi2.sf(disp,59):.4f}")
for name, val in [("P(X=0)", poisson.pmf(0,lam_hat)), ("P(X<=2)", poisson.cdf(2,lam_hat)),
                  ("P(X>=6)", poisson.sf(5,lam_hat)), ("half P(X=0)", poisson.pmf(0,lam_hat/2))]:
    N[f"PartB {name} lam_hat"] = (val, round(val,4))
chk("PartB qpois .95 = 6", poisson.ppf(0.95, lam_hat) == 6)
chk("sf off-by-one: sf(5)=P>=6, sf(6)=P>=7",
    close(poisson.sf(5,lam_hat), 1-poisson.cdf(5,lam_hat), 1e-12)
    and not close(poisson.sf(6,lam_hat), poisson.sf(5,lam_hat), 1e-3))
# method-transfer answers
tm, tv = statistics.mean(transfer), statistics.variance(transfer)
chk("transfer n=40 mean1.05 var1.07 ratio1.02",
    len(transfer)==40 and close(tm,1.05,1e-12) and close(tv,1.0744,5e-4)
    and close(tv/tm,1.0232,5e-4), f"mean={tm} var={tv:.4f}")
N["transfer P(X>=3) lam1.05"] = (poisson.sf(2,1.05), round(poisson.sf(2,1.05),4))
N["transfer P(X=0) lam1.05"] = (poisson.pmf(0,1.05), round(poisson.pmf(0,1.05),4))
# annotations match verbatim outputs, when present
for fn, needles in [("outputs/poisson_clinic_r.txt",
                     [f"{lam_hat:.4f}", f"{poisson.sf(5,lam_hat):.4f}"]),
                    ("outputs/poisson_clinic_python.txt",
                     [f"{lam_hat:.4f}", f"{poisson.sf(5,lam_hat):.4f}"])]:
    p = os.path.join(TOPIC, fn)
    if os.path.exists(p):
        txt = open(p).read()
        chk(f"annotations in {fn}", all(s in txt for s in needles), str(needles))

# automated figure-protocol checks on content.tex
tex = open(os.path.join(TOPIC, "content.tex")).read()
shifts = re.findall(r"bar shift=([^,\]]+)", tex)
chk("all bar shifts are 0pt", shifts and all(v.strip() == "0pt" for v in shifts), str(shifts))
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
chk("key figure heights >= 4.5cm", heights and min(heights) >= 4.5, str(heights))
chk("no hand-typed bar coordinates", "coordinates {" not in tex)
chk("copy-ready prompt listings present",
    all(f"prompts/{n}" in tex for n in
        ["weak_prompt.txt","improved_prompt.txt","followup_prompts.txt",
         "transfer_prompt.txt","prompt_card.txt"]))
chk("students not referred to prompts/*.md", "prompts/poisson_clinic_prompts.md" not in tex)

with open(os.path.join(HERE, "T6_3_v14_expected_values.txt"), "w") as f:
    f.write("Topic 6.3 v1.4 expected values (verify_T6_3_v14.py)\n")
    for k,(v,s) in N.items(): f.write(f"{k}: computed={v:.6f} shown={s}\n")
    f.write(f"daily: mean={m:.4f} var={v:.4f} ratio={v/m:.4f} D={19*v/m:.2f}\n")
    f.write(f"hourly: n=60 mean={lam_hat:.4f} var={s2:.4f} ratio={s2/lam_hat:.4f} "
            f"D={disp:.2f} chi2approx_p={chi2.sf(disp,59):.4f} q95=6\n")
    f.write(f"transfer: n=40 mean={tm:.4f} var={tv:.4f} ratio={tv/tm:.4f}\n")
    for name, ok, detail in checks:
        f.write(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}\n")
print(f"ALL CHECKS PASSED ({len(checks)} checks)")
for name, ok, detail in checks: print(f"  PASS {name} {detail}")
print(f"hourly mean={lam_hat:.4f} var={s2:.4f} ratio={s2/lam_hat:.4f} "
      f"P0={poisson.pmf(0,lam_hat):.4f} P<=2={poisson.cdf(2,lam_hat):.4f} "
      f"P>=6={poisson.sf(5,lam_hat):.4f} halfP0={poisson.pmf(0,lam_hat/2):.4f}")
print(f"transfer P>=3={poisson.sf(2,1.05):.4f} P0={poisson.pmf(0,1.05):.4f}")
