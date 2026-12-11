#!/usr/bin/env python3
"""Generate every statistical-figure CSV for Topic 9.1 v1.4 from the
shipped synthetic datasets / verified summaries, and run automated
figure checks. Writes data/fig_*.csv and outputs/figure_checks.txt.
No hand-typed coordinates reach the slides: figures use addplot table.
"""
import csv, math, statistics
from collections import defaultdict
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "outputs"
checks = []
def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'}: {name} {detail}")
    assert ok, name

def write(fn, header, rows):
    with open(HERE / fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def summaries(fn, gcol, vcol, rcol):
    rows = list(csv.DictReader(open(HERE / fn)))
    vals, resp = defaultdict(list), defaultdict(int)
    for r in rows:
        vals[r[gcol]].append(float(r[vcol])); resp[r[gcol]] += int(r[rcol])
    keys = list(vals)
    return keys, [statistics.mean(vals[k]) for k in keys], \
        [statistics.stdev(vals[k]) for k in keys], \
        [len(vals[k]) for k in keys], [resp[k] for k in keys]

def mean_ci_rows(means, sds, ns):
    rows = []
    for i, (m, s, n) in enumerate(zip(means, sds, ns)):
        half = stats.t.ppf(0.975, n - 1) * s / math.sqrt(n)
        rows.append([i, f"{m:.4f}", f"{half:.4f}", f"{half:.4f}",
                     f"{m-half:.4f}", f"{m+half:.4f}"])
    return rows

# Trial figures
keys, m, s, n, r = summaries("trial_synthetic.csv", "arm", "improvement", "responder")
write("fig_trial_means.csv", ["arm", "mean", "err_lo", "err_hi", "lo", "hi"], mean_ci_rows(m, s, n))
check("trial means match slide", all(abs(a-b) < 1e-3 for a, b in zip(m, [5.2, 7.1, 7.8])))
write("fig_trial_responders.csv", ["arm", "pct", "expected_pct"],
      [[i, f"{100*ri/ni:.2f}", f"{100*sum(r)/sum(n):.2f}"] for i, (ri, ni) in enumerate(zip(r, n))])
check("responder counts sum", sum(r) == 73 and sum(n) == 120, f"{sum(r)}/120")
pairs = [(1, 0), (2, 0), (2, 1)]; diffs, raws = [], []
for idx, (i, j) in enumerate(pairs):
    d = m[i] - m[j]; vi, vj = s[i]**2/n[i], s[j]**2/n[j]; se = math.sqrt(vi+vj)
    df = (vi+vj)**2 / (vi**2/(n[i]-1) + vj**2/(n[j]-1))
    half = stats.t.ppf(0.975, df) * se
    diffs.append([idx, f"{d:.4f}", f"{half:.4f}", f"{half:.4f}"])
    raws.append(2 * stats.t.sf(abs(d/se), df))
write("fig_trial_diffs.csv", ["pair", "diff", "err_lo", "err_hi"], diffs)
def holm(p):
    order = sorted(range(len(p)), key=lambda i: p[i]); out, run = [0]*len(p), 0
    for rank, i in enumerate(order):
        run = max(run, (len(p)-rank)*p[i]); out[i] = min(1.0, run)
    return out
write("fig_trial_pvalues.csv", ["pair", "raw", "holm"],
      [[i, f"{a:.4f}", f"{b:.4f}"] for i, (a, b) in enumerate(zip(raws, holm(raws)))])
check("Holm >= raw", all(b >= a - 1e-12 for a, b in zip(raws, holm(raws))))
# F and chi-square densities with shaded tails
xs = [i * 0.02 for i in range(0, 401)]
write("fig_f_density.csv", ["x", "density"],
      [[f"{x:.2f}", f"{stats.f.pdf(x,2,117):.6f}"] for x in xs])
tail = [(x, stats.f.pdf(x, 2, 117)) for x in xs if x >= 4.0304]
write("fig_f_tail.csv", ["x", "density"], [[f"{x:.2f}", f"{y:.6f}"] for x, y in tail])
area = sum(stats.f.pdf(x, 2, 117) for x in xs) * 0.02 - 0.5*0.02*(stats.f.pdf(0,2,117)+stats.f.pdf(xs[-1],2,117))
check("F density integrates to ~1", abs(area - 1) < 0.01, f"area={area:.4f}")
check("F tail = ANOVA p", abs(stats.f.sf(4.0304, 2, 117) - 0.0203) < 5e-4)
xs2 = [i * 0.05 for i in range(0, 301)]
write("fig_chi2_density.csv", ["x", "density"],
      [[f"{x:.2f}", f"{stats.chi2.pdf(x,2):.6f}"] for x in xs2 if x > 0])
tail2 = [(x, stats.chi2.pdf(x, 2)) for x in xs2 if x >= 6.7852]
write("fig_chi2_tail.csv", ["x", "density"], [[f"{x:.2f}", f"{y:.6f}"] for x, y in tail2])
area2 = sum(stats.chi2.pdf(x, 2) for x in xs2) * 0.05 - 0.5*0.05*(stats.chi2.pdf(0,2)+stats.chi2.pdf(xs2[-1],2))
check("chi2 density integrates to ~1", abs(area2 - 1) < 0.01, f"area={area2:.4f}")
check("chi2 tail = responder p", abs(stats.chi2.sf(6.7852, 2) - 0.0336) < 5e-4)

# Hong Kong revision figures
keys, m, s, n, r = summaries("hk_revision_synthetic.csv", "format", "score_gain", "passed")
write("fig_hk_means.csv", ["grp", "mean", "err_lo", "err_hi", "lo", "hi"], mean_ci_rows(m, s, n))
write("fig_hk_pass.csv", ["grp", "pct", "expected_pct"],
      [[i, f"{100*ri/ni:.2f}", f"{100*sum(r)/sum(n):.2f}"] for i, (ri, ni) in enumerate(zip(r, n))])
check("hk pass counts sum", sum(r) == 56 and sum(n) == 90, f"{sum(r)}/90")
check("hk means match slide", all(abs(a-b) < 1e-3 for a, b in zip(m, [4.8, 6.0, 6.4])))

OUT.mkdir(exist_ok=True)
(OUT / "figure_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(checks))
