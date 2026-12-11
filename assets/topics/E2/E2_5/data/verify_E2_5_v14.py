"""Generate E2.5 synthetic data + figure CSVs; assert every slide number.
Run: python3 data/verify_E2_5_v14.py  (from topic folder)"""
import csv, math, os
from math import comb, exp, log, sqrt
from scipy.stats import chi2, chi2_contingency, fisher_exact, binomtest, beta
from scipy.stats.contingency import odds_ratio

HERE = os.path.dirname(os.path.abspath(__file__))
def write(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
def read(name):
    with open(os.path.join(HERE, name)) as f: return list(csv.DictReader(f))

# --- datasets (deterministic synthetic constructions) ---
rows, i = [], 0
for att, npass, nfail in [("yes", 96, 24), ("no", 48, 32)]:
    for p, k in [(1, npass), (0, nfail)]:
        for _ in range(k): i += 1; rows.append([i, att, p])
write("review_session_synthetic.csv", ["student_id","attended","passed"], rows)
rows, i = [], 0
for grp, npref, nnot in [("sample", 7, 1), ("control", 2, 6)]:
    for p, k in [(1, npref), (0, nnot)]:
        for _ in range(k): i += 1; rows.append([i, grp, p])
write("tasting_synthetic.csv", ["student_id","group","prefer_new"], rows)
rows, i = [], 0
for (b, a), k in [((1,1),55), ((0,1),18), ((1,0),6), ((0,0),21)]:
    for _ in range(k): i += 1; rows.append([i, b, a])
write("workshop_synthetic.csv", ["student_id","before_pass","after_pass"], rows)
rows, i = [], 0
for (b, a), k in [((1,1),38), ((0,1),14), ((1,0),5), ((0,0),33)]:
    for _ in range(k): i += 1; rows.append([i, b, a])
write("transfer_campaign_synthetic.csv",
      ["resident_id","before_support","after_support"], rows)

# --- read back and assert tables ---
rev = read("review_session_synthetic.csv"); assert len(rev) == 200
T1 = [[96,24],[48,32]]
assert sum(r["attended"]=="yes" and r["passed"]=="1" for r in rev) == 96
assert sum(r["attended"]=="no" and r["passed"]=="0" for r in rev) == 32
tas = read("tasting_synthetic.csv"); assert len(tas) == 16
assert sum(r["group"]=="sample" and r["prefer_new"]=="1" for r in tas) == 7
wk = read("workshop_synthetic.csv"); assert len(wk) == 100
assert sum(r["before_pass"]=="0" and r["after_pass"]=="1" for r in wk) == 18
assert sum(r["before_pass"]=="1" and r["after_pass"]=="0" for r in wk) == 6
tr = read("transfer_campaign_synthetic.csv"); assert len(tr) == 90
assert sum(r["before_support"]=="0" and r["after_support"]=="1" for r in tr) == 14
assert sum(r["before_support"]=="1" and r["after_support"]=="0" for r in tr) == 5

def close(a, b, tol=5e-4): assert abs(a-b) < tol, (a, b)
E = {}
r = chi2_contingency(T1, correction=False); ry = chi2_contingency(T1, correction=True)
close(r.statistic, 9.5238); close(r.pvalue, 0.002028); close(ry.statistic, 8.5576)
close(ry.pvalue, 0.003441); assert r.expected_freq.tolist() == [[86.4,33.6],[57.6,22.4]]
contrib = [(96-86.4)**2/86.4,(24-33.6)**2/33.6,(48-57.6)**2/57.6,(32-22.4)**2/22.4]
for c, v in zip(contrib, [1.0667,2.7429,1.6000,4.1143]): close(c, v)
p1, p2, rd = .8, .6, .2
se_rd = sqrt(p1*.2/120 + p2*.4/80); close(se_rd, 0.06583)
close(rd-1.96*se_rd, 0.07098); close(rd+1.96*se_rd, 0.32902)  # unpooled Wald RD CI
OR = 96*32/(24*48); se = sqrt(1/96+1/24+1/48+1/32)
close(OR, 2.6667); close(exp(log(OR)-1.96*se), 1.4166); close(exp(log(OR)+1.96*se), 5.0199)
cond = odds_ratio(T1, kind="conditional"); close(cond.statistic, 2.6528)
ci = cond.confidence_interval(); close(ci.low, 1.3503); close(ci.high, 5.2799, 2e-3)
close(fisher_exact(T1).pvalue, 0.002374)
close(sqrt(r.statistic/200), 0.21822)  # Cramer's V, uncorrected Pearson
T2 = [[7,1],[2,6]]
assert chi2_contingency(T2, correction=False).expected_freq.tolist() == [[4.5,3.5],[4.5,3.5]]
close(fisher_exact(T2).pvalue, 0.040559); close(fisher_exact(T2, alternative="greater").pvalue, 0.020280)
close(comb(9,7)*comb(7,1)/comb(16,8), 252/12870)
OR2 = 21.0; se2 = sqrt(1/7+1+1/2+1/6)
close(exp(log(OR2)-1.96*se2), 1.5038); close(exp(log(OR2)+1.96*se2), 293.25, .05)
cond2 = odds_ratio(T2, kind="conditional"); close(cond2.statistic, 16.1957, 2e-3)
ci2 = cond2.confidence_interval(); close(ci2.low, 1.0876); assert 1000 < ci2.high < 1200
close(chi2_contingency(T2, correction=False).pvalue, 0.011743)
close(chi2_contingency(T2, correction=True).pvalue, 0.043820)
# McNemar workshop
close(chi2.sf(6.0,1), 0.014306); close(chi2.sf(121/24,1), 0.024745)
close(binomtest(18,24,.5).pvalue, 0.022656); close(binomtest(18,24,.5,alternative="greater").pvalue, 0.011328)
lo, hi = beta.ppf(.025,18,7), beta.ppf(.975,19,6)
close(lo/(1-lo), 1.1408); close(hi/(1-hi), 9.2322)  # exact matched-OR CI
se_m = sqrt(1/18+1/6); close(3*exp(-1.96*se_m), 1.1908); close(3*exp(1.96*se_m), 7.5577)
wrong = chi2_contingency([[61,39],[73,27]], correction=False)
close(wrong.statistic, 3.2564); close(wrong.pvalue, 0.071143)
close(chi2_contingency([[61,39],[73,27]], correction=True).pvalue, 0.098091)
# exercises (separate data)
ex1 = chi2_contingency([[42,18],[25,35]], correction=False)
assert ex1.expected_freq.tolist() == [[33.5,26.5],[33.5,26.5]]
close((18-26.5)**2/26.5, 2.7264); close(ex1.statistic, 9.7663); close(ex1.pvalue, 0.001777)
close(fisher_exact([[9,3],[4,8]]).pvalue, 0.099533)
close(chi2_contingency([[9,3],[4,8]], correction=False).pvalue, 0.040524)
close(chi2_contingency([[9,3],[4,8]], correction=True).pvalue, 0.101277)
close(chi2.sf(3.0,1), 0.083265); close(binomtest(9,12,.5).pvalue, 0.145996)
close(fisher_exact([[5,1],[1,5]]).pvalue, 0.080087, 1e-3)
close(fisher_exact([[5,1],[1,5]], alternative="greater").pvalue, 0.040043, 1e-3)
# transfer
close(binomtest(14,19,.5).pvalue, 0.063568); close(chi2.sf(81/19,1), 0.038947)
close(chi2.sf(64/19,1), 0.066457)
lo, hi = beta.ppf(.025,14,6), beta.ppf(.975,15,5)
close(lo/(1-lo), 0.9530); close(hi/(1-hi), 9.9331)

# --- figure CSVs ---
write("fig_review_obs_exp.csv", ["x","observed","expected"],
      [[1,96,86.4],[2,24,33.6],[3,48,57.6],[4,32,22.4]])
probs = [(a, comb(9,a)*comb(7,8-a)/comb(16,8)) for a in range(1,9)]
assert abs(sum(p for _,p in probs)-1) < 1e-12
write("fig_fisher_hypergeom.csv", ["a","prob","tail"],
      [[a, f"{p:.6f}", f"{p:.6f}" if a in (1,2,7,8) else "nan"] for a,p in probs])
write("fig_mcnemar_rates.csv", ["x","rate"], [[1,61],[2,73]])
write("fig_mcnemar_discordant.csv", ["x","count"], [[1,18],[2,6]])
write("fig_effects_or.csv", ["y","estimate","err_minus","err_plus"],
      [[4, OR, OR-exp(log(OR)-1.96*se), exp(log(OR)+1.96*se)-OR],
       [3, cond.statistic, cond.statistic-ci.low, ci.high-cond.statistic],
       [2, OR2, OR2-exp(log(OR2)-1.96*se2), exp(log(OR2)+1.96*se2)-OR2],
       [1, cond2.statistic, cond2.statistic-ci2.low, ci2.high-cond2.statistic]])
# figure checks: bar sums
assert 96+24+48+32 == 200 and abs(86.4+33.6+57.6+22.4-200) < 1e-9
assert 18+6+55+21 == 100
with open(os.path.join(HERE,"E2_5_v14_expected_values.txt"),"w") as f:
    f.write("E2.5 v1.4 expected values (asserted by verify_E2_5_v14.py)\n")
    f.write(f"review Pearson X2={r.statistic:.4f} p={r.pvalue:.6f}; Yates X2={ry.statistic:.4f} p={ry.pvalue:.6f}\n")
    f.write(f"review RD=0.2000 unpooled Wald 95% CI ({rd-1.96*se_rd:.4f},{rd+1.96*se_rd:.4f}); "
            f"OR sample={OR:.4f} Wald CI (1.4166,5.0199); conditional MLE={cond.statistic:.4f} "
            f"exact CI ({ci.low:.4f},{ci.high:.4f}); Fisher p={fisher_exact(T1).pvalue:.6f}; V=0.2182\n")
    f.write(f"tasting Fisher two-sided p={fisher_exact(T2).pvalue:.6f} one-sided 0.020280; "
            f"OR sample=21 Wald CI (1.5038,293.25); conditional MLE={cond2.statistic:.4f} "
            f"exact CI ({ci2.low:.4f},{ci2.high:.1f})\n")
    f.write("McNemar 18/6: X2=6 p=0.014306; Yates 5.0417 p=0.024745; exact p=0.022656; "
            "matched OR=3 exact CI (1.1408,9.2322) Wald CI (1.1908,7.5577); wrong unpaired X2=3.2564 p=0.071143\n")
    f.write("Transfer 14/5 n=90: exact p=0.063568; asymp p=0.038947; Yates p=0.066457; "
            "matched OR=2.8 exact CI (0.9530,9.9331)\n")
print("ALL E2.5 CHECKS PASSED")
