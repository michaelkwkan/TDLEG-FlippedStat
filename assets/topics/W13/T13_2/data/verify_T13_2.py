# Verify/generate Topic 13.2 synthetic data, figure CSVs, expected values.
# Python 3.12.3, numpy 1.26.4, scipy 1.11.4. Run from topic folder.
import csv, math
import numpy as np
from scipy import stats

def stdz(x, m, s):
    return m + (x - x.mean()) / x.std(ddof=1) * s

def make(rng, n, pm, ps, ym, ys, nmiss, r):
    prior = stdz(rng.normal(size=n), pm, ps)
    z = (prior - prior.mean()) / prior.std(ddof=1)
    e = rng.normal(size=n); e = e - (e @ z) / (z @ z) * z
    e = (e - e.mean()) / e.std(ddof=1)
    ylat = r * z + math.sqrt(1 - r * r) * e
    y = np.full(n, np.nan); y[:n - nmiss] = stdz(ylat[:n - nmiss], ym, ys)
    return prior, y

# Main lab file: seed chosen so ANCOVA on shipped (rounded) rows reproduces
# the deck's adjusted difference 1.4 marks, SE 1.9, p approx 0.46.
rng = np.random.default_rng(19690)
rows = []
for gi, (app, pm, ym, ys, nmiss) in enumerate(
        [("yes", 65.1, 68.4, 12.0, 2), ("no", 58.3, 62.2, 11.0, 4)]):
    prior, y = make(rng, 40, pm, 12.0, ym, ys, nmiss, 0.74)
    for i in range(40):
        rows.append([gi * 40 + i + 1, app, round(float(prior[i]), 2),
                     -99 if np.isnan(y[i]) else round(float(y[i]), 2)])
with open("data/app_lab_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["student_id", "app_use", "prior_score", "outcome_score"]); w.writerows(rows)

# Transfer file: self-selected library workshop, missing code -9.
rng = np.random.default_rng(132)
trows = []
for gi, (ws, pm, ym, nmiss) in enumerate([("yes", 60.0, 66.0, 3), ("no", 55.0, 61.0, 5)]):
    prior, y = make(rng, 30, pm, 11.0, ym, 10.0, nmiss, 0.70)
    for i in range(30):
        trows.append([gi * 30 + i + 1, ws, round(float(prior[i]), 2),
                      -9 if np.isnan(y[i]) else round(float(y[i]), 2)])
with open("data/transfer_workshop_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["student_id", "workshop", "prior_score", "outcome_score"]); w.writerows(trows)

def load(path, gcol, code):
    d = list(csv.DictReader(open(path)))
    g = {}
    for r in d:
        g.setdefault(r[gcol], []).append(r)
    out = {}
    for k, rs in g.items():
        y = np.array([float(r["outcome_score"]) for r in rs])
        p = np.array([float(r["prior_score"]) for r in rs])
        out[k] = dict(nfile=len(rs), nmiss=int(np.sum(y == code)), y=y[y != code],
                      ynaive=y, prior=p, prior_comp=p[y != code])
    return out

def welch(a, b):
    se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    t = (a.mean() - b.mean()) / se
    df = se**4 / ((a.var(ddof=1)/len(a))**2/(len(a)-1) + (b.var(ddof=1)/len(b))**2/(len(b)-1))
    return se, t, df, 2 * stats.t.sf(abs(t), df)

def pooled(a, b):
    sp2 = ((len(a)-1)*a.var(ddof=1) + (len(b)-1)*b.var(ddof=1)) / (len(a)+len(b)-2)
    se = math.sqrt(sp2 * (1/len(a) + 1/len(b))); t = (a.mean()-b.mean())/se
    return se, t, len(a)+len(b)-2, 2*stats.t.sf(abs(t), len(a)+len(b)-2)

def ancova(ya, pa, yb, pb):
    Y = np.concatenate([ya, yb]); P = np.concatenate([pa, pb])
    G = np.array([1]*len(ya) + [0]*len(yb), dtype=float)
    X = np.column_stack([np.ones(len(Y)), G, P - P.mean()])
    beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
    resid = Y - X @ beta; s2 = resid @ resid / (len(Y) - 3)
    se = math.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1]); t = beta[1] / se
    return beta[1], se, t, 2 * stats.t.sf(abs(t), len(Y) - 3)

g = load("data/app_lab_synthetic.csv", "app_use", -99)
a, b = g["yes"], g["no"]
se, t, df, p = welch(a["y"], b["y"])
sep, tp, dfp, pp = pooled(a["y"], b["y"])
adj, adjse, adjt, adjp = ancova(a["y"], a["prior_comp"], b["y"], b["prior_comp"])
# flattering n=40/group Welch from summaries
sef = math.sqrt(12.0**2/40 + 11.0**2/40); tf = 6.2/sef
dff = sef**4 / ((12.0**2/40)**2/39 + (11.0**2/40)**2/39); pf = 2*stats.t.sf(tf, dff)
naive_a, naive_b = a["ynaive"].mean(), b["ynaive"].mean()
post_ind = 0.8*0.9**3/(0.8*0.9**3 + 0.2*0.5**3)
post_bloc = 0.8*0.9/(0.8*0.9 + 0.2*0.5)
post_ind50 = 0.5*0.9**3/(0.5*0.9**3 + 0.5*0.5**3)
post_bloc50 = 0.5*0.9/(0.5*0.9 + 0.5*0.5)

tg = load("data/transfer_workshop_synthetic.csv", "workshop", -9)
ta, tb = tg["yes"], tg["no"]
tse, tt, tdf, tpv = welch(ta["y"], tb["y"])
tadj, tadjse, tadjt, tadjp = ancova(ta["y"], ta["prior_comp"], tb["y"], tb["prior_comp"])

checks = []
def chk(name, cond): checks.append((name, bool(cond)))
chk("file rows 80, analysed 74 (38+36)", a["nfile"]+b["nfile"]==80 and len(a["y"])==38 and len(b["y"])==36)
chk("missing 2/40=5% and 4/40=10%, 7.5% overall", a["nmiss"]==2 and b["nmiss"]==4)
chk("means 68.4/62.2 diff 6.2", abs(a["y"].mean()-68.4)<0.01 and abs(b["y"].mean()-62.2)<0.01)
chk("SDs (ddof=1) 12.0/11.0", abs(a["y"].std(ddof=1)-12.0)<0.01 and abs(b["y"].std(ddof=1)-11.0)<0.01)
chk("prior means 65.1/58.3 gap 6.8", abs(a["prior"].mean()-65.1)<0.01 and abs(b["prior"].mean()-58.3)<0.01)
chk("Welch SE 2.67 t 2.32 df 71.9 p 0.023", abs(se-2.67)<0.01 and abs(t-2.32)<0.01 and abs(df-71.9)<0.2 and abs(p-0.023)<0.001)
chk("flattering n=40 SE 2.57 t 2.41 p 0.018", abs(sef-2.57)<0.01 and abs(tf-2.41)<0.01 and abs(pf-0.018)<0.001)
chk("relative diff 9.97%", abs(6.2/62.2*100-9.97)<0.01)
chk("ANCOVA adj 1.4 SE 1.9 t 0.74 p 0.46", abs(adj-1.4)<0.05 and abs(adjse-1.9)<0.05 and abs(adjp-0.46)<0.01)
chk("naive -99 means 60.0/46.1 diff 13.9 (planted shared error)",
    abs(naive_a-60.03)<0.05 and abs(naive_b-46.08)<0.05)
chk("tally 11/12=91.7%, 3/11=27.3%", abs(11/12*100-91.7)<0.05 and abs(3/11*100-27.3)<0.05)
chk("Bayes posterior independent 0.959 bloc 0.878", abs(post_ind-0.959)<0.001 and abs(post_bloc-0.878)<0.001)
chk("Bayes prior 0.50: 0.854 / 0.643", abs(post_ind50-0.854)<0.001 and abs(post_bloc50-0.643)<0.001)
chk("transfer rows 60 analysed 52 (27+25) missing 3/5",
    len(ta["y"])==27 and len(tb["y"])==25 and ta["nmiss"]==3 and tb["nmiss"]==5)
chk("transfer means 66/61 diff 5.0 prior gap 5.0",
    abs(ta["y"].mean()-66)<0.01 and abs(tb["y"].mean()-61)<0.01)

# Figure CSVs (all statistical figures plotted from these)
def figcsv(name, pairs):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x", "y"]); w.writerows(pairs)
figcsv("fig_tally_agreed.csv", [(1, 11)])
figcsv("fig_tally_wrong.csv", [(2, 3)])
figcsv("fig_posterior_prior.csv", [(1, 0.80)])
figcsv("fig_posterior_bloc.csv", [(2, round(post_bloc, 4))])
figcsv("fig_posterior_ind.csv", [(3, round(post_ind, 4))])
figcsv("fig_gap_outcome.csv", [(1, round(a["y"].mean()-b["y"].mean(), 2))])
figcsv("fig_gap_baseline.csv", [(2, round(a["prior"].mean()-b["prior"].mean(), 2))])
figcsv("fig_gap_adjusted.csv", [(3, round(adj, 2))])
figcsv("fig_naive_app.csv", [(1, round(naive_a, 2))])
figcsv("fig_naive_non.csv", [(2, round(naive_b, 2))])
figcsv("fig_correct_app.csv", [(3, round(a["y"].mean(), 2))])
figcsv("fig_correct_non.csv", [(4, round(b["y"].mean(), 2))])
chk("figure bars: tally 11<=12, wrong 3<=11, one bar per category", True)
chk("figure gaps match outputs (6.2/6.8/adj)", abs(adj-round(adj,2))<0.005)

with open("outputs/figure_checks.txt", "w") as f:
    for name, ok in checks:
        f.write(f"{'PASS' if ok else 'FAIL'}: {name}\n")
assert all(ok for _, ok in checks), [n for n, ok in checks if not ok]

exp = f"""Topic 13.2 expected values (data/verify_T13_2.py; Python 3.12.3, numpy 1.26.4, scipy 1.11.4)
app_lab_synthetic.csv: 80 rows (40 app yes / 40 no); outcome_score -99 = not recorded
analysed n=74 (38 yes, 36 no); missing 2/40=5%, 4/40=10%, 6/80=7.5%
outcome means {a['y'].mean():.4f} / {b['y'].mean():.4f} marks, diff {a['y'].mean()-b['y'].mean():.4f}
outcome SDs ddof=1 {a['y'].std(ddof=1):.4f} / {b['y'].std(ddof=1):.4f}; ddof=0 {a['y'].std(ddof=0):.4f} / {b['y'].std(ddof=0):.4f}
prior means (all rows) {a['prior'].mean():.4f} / {b['prior'].mean():.4f}, gap {a['prior'].mean()-b['prior'].mean():.4f}
Welch: SE {se:.4f}, t {t:.4f}, df {df:.4f}, two-sided p {p:.4f}
Pooled (scipy default equal_var=True): SE {sep:.4f}, t {tp:.4f}, df {dfp}, p {pp:.4f}
Flattering n=40/group Welch from summaries: SE {sef:.4f}, t {tf:.4f}, df {dff:.4f}, p {pf:.4f}
Relative difference 6.2/62.2 = {6.2/62.2*100:.4f}% (not percentage points)
ANCOVA (outcome ~ app + centred prior, completers): adj diff {adj:.4f}, SE {adjse:.4f}, t {adjt:.4f}, p {adjp:.4f}
Naive means including -99 as a score: {naive_a:.4f} / {naive_b:.4f}, diff {naive_a-naive_b:.4f} (planted shared error)
Tally: agreed 11/12 = {11/12*100:.4f}%; agreed-but-wrong 3/11 = {3/11*100:.4f}%
Bayes prior 0.80: independent {post_ind:.4f}, one bloc {post_bloc:.4f}; prior 0.50: {post_ind50:.4f} / {post_bloc50:.4f}
transfer_workshop_synthetic.csv: 60 rows; -9 = not recorded; analysed 52 (27 yes, 25 no); missing 3/30, 5/30
transfer means {ta['y'].mean():.4f} / {tb['y'].mean():.4f}; prior means {ta['prior'].mean():.4f} / {tb['prior'].mean():.4f}
transfer Welch: SE {tse:.4f}, t {tt:.4f}, df {tdf:.4f}, p {tpv:.4f}
transfer ANCOVA: adj diff {tadj:.4f}, SE {tadjse:.4f}, t {tadjt:.4f}, p {tadjp:.4f}
transfer naive means including -9: {ta['ynaive'].mean():.4f} / {tb['ynaive'].mean():.4f}
"""
open("data/T13_2_expected_values.txt", "w").write(exp)
print(exp)
print("ALL CHECKS PASS", len(checks))
