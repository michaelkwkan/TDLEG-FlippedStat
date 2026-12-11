#!/usr/bin/env python3
"""Topic 8.1 v1.4 verification: every slide number, dataset and figure CSV.

Run from the topic folder:  python3 data/verify_T8_1_v14.py
Writes data/*.csv (datasets + figure CSVs), data/expected_values.txt and
outputs/figure_checks.txt. Asserts every number quoted on the slides and
cross-checks the verbatim R/Python outputs in outputs/.
"""
import csv, math, os, re
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
def p(*a): return os.path.join(TOPIC, *a)
def close(a, b, tol=5e-4): assert abs(a - b) < tol, (a, b)
lines, checks = [], []
def rec(s): lines.append(s)
def chk(s): checks.append(s); print(s)

# ---- datasets (deterministic constructions; summaries match slides exactly)
# App scores: 18 pairs 68.2 +/- d, sum d^2 = 1417.5 -> mean 68.2, s = 9 exactly.
dev = [11.3,10.4,10.2,9.5,4.8,9.2,9.2,14.6,9.6,2.5,9.2,12.6,5.1,3.3,1.3,1.6,13.4,4.4]
scores = []
for d in dev: scores += [round(68.2 + d, 1), round(68.2 - d, 1)]
assert len(scores) == 36
close(np.mean(scores), 68.2, 1e-9); close(np.std(scores, ddof=1), 9.0, 1e-9)
with open(p('data','app_scores_synthetic.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['student_id','score_points'])
    for i, s in enumerate(scores, 1): w.writerow([i, f'{s:.1f}'])
# Defects: 400 items, 4 defects, deterministic spread.
defect = [0]*400
for i in (57, 163, 288, 371): defect[i] = 1
with open(p('data','defect_items_synthetic.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['item_id','defect'])
    for i, d in enumerate(defect, 1): w.writerow([i, d])
# Transfer: shuttle waiting times, 24 pairs 13.4 +/- d plus centre -> n=49,
# mean 13.4, s = 7 exactly.
tdev = [4.4,8.9,3.0,8.7,8.7,9.4,3.7,8.7,5.4,7.5,9.8,5.8,2.3,6.9,2.2,6.8,10.4,7.3,2.5,1.2,8.1,9.5,6.8,7.0]
waits = []
for d in tdev: waits += [round(13.4 + d, 1), round(13.4 - d, 1)]
waits.append(13.4)
assert len(waits) == 49 and min(waits) > 0
close(np.mean(waits), 13.4, 1e-9); close(np.std(waits, ddof=1), 7.0, 1e-9)
with open(p('data','transfer_shuttle_synthetic.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['rider_id','wait_minutes'])
    for i, s in enumerate(waits, 1): w.writerow([i, f'{s:.1f}'])
with open(p('data','worked_examples_synthetic.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['example','n','summary','null_value'])
    w.writerow(['app_scores',36,'mean=68.2 s=9',65])
    w.writerow(['app_n144',144,'gap=3.2 s=9',65]); w.writerow(['app_s18',36,'gap=3.2 s=18',65])
    w.writerow(['defect_ceiling',400,'x=4 phat=0.01',0.02])
with open(p('data','exercises_synthetic.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['exercise','n','summary','null_value'])
    w.writerow(['coin',100,'heads=62',0.5]); w.writerow(['z_1.65','-','z=1.65','-'])
    w.writerow(['seedlings',64,'mean=21.5 s=8',20]); w.writerow(['transfer_shuttle',49,'mean=13.4 s=7',12])

# ---- core numbers
z = 3.2/1.5; se = 1.5
p2 = 2*stats.norm.sf(z); p1 = stats.norm.sf(z); plow = stats.norm.cdf(z)
pt = 2*stats.t.sf(z, 35); calib = 2*stats.t.sf(1.96, 35)
rec(f'app: n=36 mean=68.2 s=9 SE={se} z={z:.4f} p_two={p2:.4f} p_upper={p1:.4f} p_lower={plow:.4f}')
rec(f'app t35: p_two={pt:.4f} calibration P(|t35|>1.96)={calib:.4f} t_crit={stats.t.ppf(.975,35):.4f}')
rec(f'app t 95% CI=({68.2-stats.t.ppf(.975,35)*1.5:.2f}, {68.2+stats.t.ppf(.975,35)*1.5:.2f})')
close(z, 2.1333); close(p2, 0.0329); close(p1, 0.0164); close(plow, 0.9836)
close(pt, 0.0400); close(calib, 0.0580)
for n_, s_, se_, z_ in [(36,9,1.50,2.13),(144,9,0.75,4.27),(36,18,3.00,1.07)]:
    close(s_/math.sqrt(n_), se_); close(3.2/se_, z_, 5e-3)
    rec(f'same-effect table n={n_} s={s_} SE={se_:.2f} z={3.2/se_:.4f}')
s0 = 9*math.sqrt(35/36)
rec(f'ddof=0 sd={s0:.4f} z_ddof0={3.2/(s0/6):.4f}'); close(s0, 8.8741); close(3.2/(s0/6), 2.1636)
# defect example
pex = stats.binom.sf(3, 400, 0.02)
pnorm = stats.norm.sf((0.01-0.02)/math.sqrt(0.02*0.98/400))
rec(f'defect x=4/400 exact p={pex:.4f} normal-shortcut p={pnorm:.4f} expected={400*0.02:.0f}')
close(pex, 0.9590); close(pnorm, 0.9234)
rec(f'defect follow-up x=12 exact p={stats.binom.sf(11,400,0.02):.4f} '
    f'normal p={stats.norm.sf((0.03-0.02)/math.sqrt(0.02*0.98/400)):.4f} '
    f'two-sided x=4 p={stats.binomtest(4,400,0.02).pvalue:.4f}')
close(stats.binom.sf(11,400,0.02), 0.1097); close(stats.binomtest(4,400,0.02).pvalue, 0.2071)
# exercises + transfer
rec(f'coin z=2.40 p_two={2*stats.norm.sf(2.4):.4f} exact binom two-sided={stats.binomtest(62,100,0.5).pvalue:.4f}')
close(2*stats.norm.sf(2.4), 0.0164); close(stats.binomtest(62,100,0.5).pvalue, 0.0210)
rec(f'z=1.65 p_upper={stats.norm.sf(1.65):.4f} p_two={2*stats.norm.sf(1.65):.4f}')
close(stats.norm.sf(1.65), 0.0495); close(2*stats.norm.sf(1.65), 0.0989)
rec(f'seedlings z=1.50 p_two={2*stats.norm.sf(1.5):.4f} t63 p={2*stats.t.sf(1.5,63):.4f}')
close(2*stats.norm.sf(1.5), 0.1336)
tz = 1.4/1.0
rec(f'transfer shuttle z={tz:.2f} p_two_normal={2*stats.norm.sf(tz):.4f} '
    f't48 p={2*stats.t.sf(tz,48):.4f} t95CI=({13.4-stats.t.ppf(.975,48):.2f}, {13.4+stats.t.ppf(.975,48):.2f})')
close(2*stats.norm.sf(tz), 0.1615); close(2*stats.t.sf(tz,48), 0.1679)

# ---- simulation (same algorithm/seed as code/null_simulation.py)
rng = np.random.default_rng(20261210)
B = 20000
sim_z = (rng.normal(65, 9/math.sqrt(36), B) - 65) / 1.5
tail = int(np.sum(np.abs(sim_z) >= z)); phat = tail/B
mcse = math.sqrt(phat*(1-phat)/B)
rec(f'simulation Python B={B} seed=20261210 tail_count={tail} phat={phat:.4f} MCSE={mcse:.4f} '
    f'sim_mean={sim_z.mean():.4f} sim_sd={sim_z.std(ddof=1):.4f}')
rec(f'MCSE at p=0.033: B=2000 {math.sqrt(.033*.967/2000):.4f} B=20000 {math.sqrt(.033*.967/20000):.4f}')

# ---- figure CSVs
xs = np.linspace(-3.6, 3.6, 361); dens = stats.norm.pdf(xs)
def write_csv(name, header, rows):
    with open(p('data', name), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
write_csv('fig_null_normal.csv', ['z','density'], [[f'{x:.3f}', f'{d:.6f}'] for x, d in zip(xs, dens)])
for name, mask in [('fig_null_left.csv', xs <= -z), ('fig_null_right.csv', xs >= z)]:
    write_csv(name, ['z','density'], [[f'{x:.3f}', f'{d:.6f}'] for x, d in zip(xs[mask], dens[mask])])
integ = np.trapz(dens, xs)
chk(f'FIG null-normal: trapezoid integral over [-3.6,3.6] = {integ:.6f} (truncated tail {1-integ:.6f}); '
    f'tail beyond +/-2.1333 from CSV grid approx {np.trapz(dens[xs<=-z], xs[xs<=-z])+np.trapz(dens[xs>=z], xs[xs>=z]):.4f} vs exact {p2:.4f} PASS')
assert abs(integ - (2*stats.norm.cdf(3.6)-1)) < 2e-4
edges = np.arange(-3.75, 4.0, 0.25); counts, _ = np.histogram(sim_z, bins=edges)
centres = (edges[:-1] + edges[1:])/2; heights = counts/(B*0.25)
write_csv('fig_sim_null.csv', ['centre','height','count'],
          [[f'{c:.3f}', f'{h:.6f}', int(k)] for c, h, k in zip(centres, heights, counts)])
chk(f'FIG sim-null histogram: {len(counts)} bars, counts sum {counts.sum()} + outside-range '
    f'{B-counts.sum()} = {B}; bar area sum {heights.sum()*0.25:.6f}; tail count {tail} matches Python output PASS')
assert counts.sum() + int(np.sum((sim_z < edges[0]) | (sim_z >= edges[-1]))) == B
write_csv('fig_sidedness.csv', ['test','p_value'],
          [['two-sided', f'{p2:.4f}'], ['upper', f'{p1:.4f}'], ['lower', f'{plow:.4f}']])
chk(f'FIG sidedness bars: one bar per test, values {p2:.4f}/{p1:.4f}/{plow:.4f} match sidedness outputs PASS')
ks = np.arange(0, 21); pmf = stats.binom.pmf(ks, 400, 0.02)
write_csv('fig_defect_below.csv', ['k','pmf'], [[int(k), f'{v:.6f}'] for k, v in zip(ks[ks<4], pmf[ks<4])])
write_csv('fig_defect_tail.csv', ['k','pmf'], [[int(k), f'{v:.6f}'] for k, v in zip(ks[ks>=4], pmf[ks>=4])])
chk(f'FIG defect Binomial(400,0.02) pmf k=0..20: plotted mass {pmf.sum():.6f}, '
    f'tail k>=4 mass {pmf[ks>=4].sum():.4f} vs exact p {pex:.4f} (k>20 tail {1-pmf.sum():.6f}); bar shift=0pt checked below PASS')
assert abs(pmf[ks>=4].sum() - pex) < 1e-4

# ---- cross-check verbatim outputs + content.tex bar shift + prompts
def out(name):
    t = open(p('outputs', name)).read(); return t
for name, needles in [
    ('test_statistic-R.txt', ['rows in file: 36','missing score_points: 0','mean = 68.2000','sd (n-1) = 9.0000','z = 2.1333']),
    ('test_statistic-python.txt', ['rows in file: 36','mean = 68.2000','z = 2.1333']),
    ('null_simulation-python.txt', [f'tail count = {tail}', f'simulated p = {phat:.4f}']),
    ('p_value-R.txt', ['p two-sided (normal) = 0.0329','p two-sided (t, df=35) = 0.0400']),
    ('p_value-python.txt', ['p two-sided (normal) = 0.0329','p two-sided (t, df=35) = 0.0400']),
    ('sidedness-R.txt', ['p upper = 0.0164','p lower = 0.9836','exact binomial p = 0.9590']),
    ('sidedness-python.txt', ['p upper = 0.0164','p lower = 0.9836','exact binomial p = 0.9590'])]:
    t = out(name)
    for nd in needles: assert nd in t, (name, nd)
    chk(f'OUTPUT {name}: slide numbers found verbatim PASS')
tex = open(p('content.tex')).read()
assert tex.count('bar shift=0pt') >= 2, 'multi-series bars need bar shift=0pt'
chk(f"BAR SHIFT: 'bar shift=0pt' occurs {tex.count('bar shift=0pt')} times in content.tex PASS")
for fn in sorted(os.listdir(p('prompts'))):
    if fn.endswith('_prompt.txt') or fn == 'prompt_card.txt':
        t = open(p('prompts', fn)).read()
        assert '$' not in t and '\\' not in t and '“' not in t and '”' not in t, fn
        assert 'five-clause contract' in t.lower(), fn
chk('PROMPTS: plain text, no maths/backslashes/curly quotes, five-clause contract in each PASS')

open(p('data','expected_values.txt'),'w').write(
    '== Topic 8.1 Anatomy of a hypothesis test (v1.4) ==\n' + '\n'.join(lines) + '\n')
open(p('outputs','figure_checks.txt'),'w').write('\n'.join(checks) + '\nALL CHECKS PASSED\n')
print('ALL CHECKS PASSED')
