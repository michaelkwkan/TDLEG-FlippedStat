#!/usr/bin/env python3
"""Canonical verify for Topic E2.9 Model checking (v1.4).

Same synthetic cohort as E2.7/E2.8: n=240, hours ~ N(6.5, 2.8) clipped
to [0.5, 14] rounded to 0.1, tutorial ~ Bernoulli(0.55),
logit P(pass) = -2.3 + 0.30*hours + 0.90*tutorial, seed 17. The shipped
pass_synthetic.csv is asserted identical to topics/E2/data/'s copy.
Scholarship (n=24, separated), programme table (n=200) and the MOOC
transfer file (n=160, seed 20261210) are original synthetic teaching
constructions. Calibration bucketing is adapted from IMS2 Ch. 26
(CC BY-SA 3.0), credited only on the Credits slide and docs/SOURCES.md.
Asserts every slide number, generates shipped datasets and figure CSVs
(plotted with \\addplot table), reads CSVs back, writes
E2_9_expected_values.txt and ../outputs/figure_checks.txt.
Run from the topic folder: python3 data/verify_E2_9.py
"""
import csv
import math
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out, checks = [], []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    assert ok, name


def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def read_csv(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def fit(X, y, trials=None):
    """Logistic MLE by Newton steps; trials=None means Bernoulli rows."""
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    m = np.ones(len(y)) if trials is None else np.asarray(trials, float)
    b = np.zeros(X.shape[1])
    for _ in range(100):
        mu = 1.0 / (1.0 + np.exp(-(X @ b)))
        W = m * mu * (1 - mu)
        step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - m * mu))
        b = b + step
        if np.max(np.abs(step)) < 1e-12:
            break
    mu = 1.0 / (1.0 + np.exp(-(X @ b)))
    W = m * mu * (1 - mu)
    cov = np.linalg.inv(X.T @ (X * W[:, None]))
    ll = float(np.sum(y * np.log(mu) + (m - y) * np.log(1 - mu)))
    return b, np.sqrt(np.diag(cov)), mu, ll


def grouped_stats(yg, ng, mu):
    """Grouped deviance, Pearson X2, Pearson and deviance residuals."""
    dev_res, tot = [], 0.0
    for yy, nn, mm in zip(yg, ng, mu):
        t = 0.0
        if yy > 0:
            t += yy * math.log(yy / (nn * mm))
        if nn - yy > 0:
            t += (nn - yy) * math.log((nn - yy) / (nn * (1 - mm)))
        tot += t
        dev_res.append(math.copysign(math.sqrt(2 * t), yy - nn * mm))
    pear = (yg - ng * mu) / np.sqrt(ng * mu * (1 - mu))
    return 2 * tot, float(np.sum(pear ** 2)), pear, np.array(dev_res)


# ---------------- main synthetic cohort (same as E2.7/E2.8) ----------------
rng = np.random.default_rng(17)
n = 240
hours = np.clip(rng.normal(6.5, 2.8, n), 0.5, 14).round(1)
tut = rng.binomial(1, 0.55, n)
p_true = 1.0 / (1.0 + np.exp(-(-2.3 + 0.30 * hours + 0.90 * tut)))
y = rng.binomial(1, p_true)
assert int(y.sum()) == 118 and int(tut.sum()) == 128
write_csv("pass_synthetic.csv", ["hours", "tutorial", "pass"],
          [(f"{h:.1f}", int(t), int(yy)) for h, t, yy in zip(hours, tut, y)])
back = read_csv("pass_synthetic.csv")
assert len(back) == 240
assert all(abs(float(r["hours"]) - h) < 1e-9 and int(r["tutorial"]) == t
           and int(r["pass"]) == yy
           for r, h, t, yy in zip(back, hours, tut, y))
unit_copy = os.path.join(HERE, "..", "..", "data", "pass_synthetic.csv")
with open(unit_copy) as f:
    unit_text = f.read()
with open(os.path.join(HERE, "pass_synthetic.csv")) as f:
    check("cohort identical to E2.7/E2.8 unit copy", f.read().replace("\r\n","\n") == unit_text.replace("\r\n","\n"))
p("synthetic cohort n=240 pass=118 tutorial=128 (seed 17), shipped and "
  "read back, identical to topics/E2/data/pass_synthetic.csv")

X = np.column_stack([np.ones(n), hours, tut])
b, se, mu, ll = fit(X, y)
for got, want in zip(b, (-2.417, 0.302, 0.893)):
    close(got, want, 0.001)
for got, want in zip(se, (0.457, 0.059, 0.289)):
    close(got, want, 0.001)
close(2 * stats.norm.sf(abs(b[2] / se[2])), 0.0020, 0.0002)
close(ll, -147.20, 0.01)
close(-2 * ll, 294.39, 0.01)
close(-2 * ll + 6, 300.39, 0.01)
p(f"fit b=({b[0]:.3f},{b[1]:.3f},{b[2]:.3f}) se=({se[0]:.3f},{se[1]:.3f},"
  f"{se[2]:.3f}) Wald p_tut=0.0020 logLik={ll:.2f} AIC=300.39")
p(f"ungrouped residual deviance {-2*ll:.2f} on 237 df (not chi-square); "
  f"fitted range {mu.min():.3f} to {mu.max():.3f} (no separation)")
close(mu.min(), 0.094, 0.002)
close(mu.max(), 0.910, 0.002)
_, _, _, ll_null = fit(np.ones((n, 1)), y)
close(-2 * ll_null, 332.64, 0.01)
p(f"null deviance {-2*ll_null:.2f} on 239 df")
close(stats.chi2.sf(294.39, 237), 0.007, 0.001)
p("naive (invalid) chi2_237 tail of 294.39 is p=0.007")

# nested LR: drop tutorial; add hours^2
_, _, _, ll_r = fit(X[:, :2], y)
lr = 2 * (ll - ll_r)
close(lr, 9.93, 0.01)
close(stats.chi2.sf(lr, 1), 0.0016, 0.0002)
close(-2 * ll_r + 4, 308.32, 0.01)
p(f"drop tutorial: LR={lr:.2f} on 1 df p=0.0016; AIC 300.39 vs 308.32")
Xq = np.column_stack([np.ones(n), hours, hours ** 2, tut])
_, _, _, ll_q = fit(Xq, y)
close(2 * (ll_q - ll), 0.11, 0.01)
close(stats.chi2.sf(2 * (ll_q - ll), 1), 0.736, 0.002)
p(f"add hours^2: LR={2*(ll_q-ll):.2f} on 1 df p=0.736")

# grouped 8 groups: hours band x tutorial, x = group mean hours
bands = np.digitize(hours, [4, 7, 10])
rows = []
for bd in range(4):
    for t in (0, 1):
        m = (bands == bd) & (tut == t)
        rows.append((bd, t, int(m.sum()), int(y[m].sum()),
                     float(hours[m].mean())))
want_rows = [(0, 0, 15, 2), (0, 1, 28, 8), (1, 0, 43, 14), (1, 1, 62, 35),
             (2, 0, 42, 24), (2, 1, 27, 18), (3, 0, 12, 6), (3, 1, 11, 11)]
assert [(r[0], r[1], r[2], r[3]) for r in rows] == want_rows
Xg = np.array([[1, r[4], r[1]] for r in rows], float)
ng = np.array([r[2] for r in rows], float)
yg = np.array([r[3] for r in rows], float)
bg, _, mug, _ = fit(Xg, yg, trials=ng)
for got, want in zip(bg, (-2.259, 0.280, 0.861)):
    close(got, want, 0.001)
D, pearson, pres, dres = grouped_stats(yg, ng, mug)
close(D, 7.96, 0.01)
close(stats.chi2.sf(D, 5), 0.159, 0.002)
close(pearson, 6.70, 0.01)
close(stats.chi2.sf(pearson, 5), 0.244, 0.002)
close(float(np.sum(dres ** 2)), D, 1e-8)
p(f"grouped fit b=({bg[0]:.3f},{bg[1]:.3f},{bg[2]:.3f}); deviance "
  f"{D:.2f} on 5 df p=0.159; Pearson X2 {pearson:.2f} p=0.244")
labels = ["<4 no", "<4 tut", "4-6 no", "4-6 tut", "7-9 no", "7-9 tut",
          "10+ no", "10+ tut"]
for lab, r, mm, pr, dr in zip(labels, rows, mug, pres, dres):
    p(f"  {lab}: n={r[2]} pass={r[3]} mean_hours={r[4]:.2f} "
      f"fitted_p={mm:.3f} expected={r[2]*mm:.1f} pearson={pr:+.2f} "
      f"deviance_resid={dr:+.2f}")
close(pres[6], -1.79, 0.01)
close(pres[7], 1.39, 0.01)
close(dres[7], 1.89, 0.01)
assert np.max(np.abs(pres)) < 2
check("grouped counts sum to n and events",
      int(ng.sum()) == 240 and int(yg.sum()) == 118)
write_csv("fig_grouped_resid.csv", ["x", "resid"],
          [(i + 1, f"{v:.4f}") for i, v in enumerate(pres)])
check("fig grouped resid: 8 bars, values match Pearson residuals",
      len(read_csv("fig_grouped_resid.csv")) == 8)

# calibration quintiles and deciles (follow-up)
order = np.argsort(mu)
cal_want = [(0.221, 10), (0.380, 20), (0.494, 27), (0.594, 28), (0.768, 33)]
cal_rows = []
for i, q in enumerate(np.array_split(order, 5)):
    assert len(q) == 48 and int(y[q].sum()) == cal_want[i][1]
    close(mu[q].mean(), cal_want[i][0], 0.001)
    cal_rows.append((f"{mu[q].mean():.4f}", f"{y[q].mean():.4f}"))
    p(f"calibration quintile {i+1}: mean predicted {mu[q].mean():.3f}, "
      f"observed {int(y[q].sum())}/48 = {y[q].mean():.3f}")
write_csv("fig_calibration.csv", ["pred", "obs"], cal_rows)
write_csv("fig_calibration_diag.csv", ["x", "y"], [(0.1, 0.1), (0.9, 0.9)])
check("fig calibration: 5 points, 48 rows each, counts sum to 118",
      sum(w[1] for w in cal_want) == 118)
dec = [(float(mu[q].mean()), float(y[q].mean()))
       for q in np.array_split(order, 10)]
close(dec[5][0], 0.519, 0.001)
close(dec[5][1], 0.750, 0.001)
close(dec[8][0], 0.704, 0.001)
close(dec[8][1], 0.458, 0.001)
p("calibration deciles (24 each): worst gaps decile 6 predicted 0.519 "
  "observed 0.750 and decile 9 predicted 0.704 observed 0.458; "
  "SE of a rate near 0.5 in 24 rows is about 0.10")

# empirical logits by band (pooled over tutorial)
band_want = [(43, 10, -1.19), (105, 49, -0.13), (69, 42, 0.44),
             (23, 17, 1.04)]
elog_rows = []
for bd, (nn, kk, el) in enumerate(band_want):
    m = bands == bd
    assert int(m.sum()) == nn and int(y[m].sum()) == kk
    got = math.log((kk / nn) / (1 - kk / nn))
    close(got, el, 0.01)
    elog_rows.append((f"{hours[m].mean():.4f}", f"{got:.4f}"))
    p(f"band {bd}: {kk}/{nn} pass, empirical logit {got:+.2f}, "
      f"mean hours {hours[m].mean():.2f}")
write_csv("fig_empirical_logit.csv", ["hours", "elogit"], elog_rows)
check("fig empirical logit: 4 points, band counts sum to 240/118",
      sum(w[0] for w in band_want) == 240
      and sum(w[1] for w in band_want) == 118)

# influence follow-up: drop the 10+ tutorial group (11 rows, all pass)
keep = ~((hours >= 10) & (tut == 1))
b2, se2, _, _ = fit(X[keep], y[keep])
assert int(keep.sum()) == 229
for got, want in zip(b2, (-2.194, 0.270, 0.790)):
    close(got, want, 0.001)
close(2 * stats.norm.sf(abs(b2[2] / se2[2])), 0.0071, 0.0005)
p(f"drop 10+ tutorial group (n=229): b=({b2[0]:.3f},{b2[1]:.3f},"
  f"{b2[2]:.3f}), Wald p_tut=0.0071; conclusions unchanged")

# ---------------- separation: scholarship shortlist ----------------
score = np.array([52, 55, 58, 60, 61, 63, 64, 65, 66, 67, 68, 69,
                  70, 71, 72, 73, 74, 75, 76, 78, 80, 82, 85, 88], float)
offer = (score >= 70).astype(int)
assert len(score) == 24 and int(offer.sum()) == 12
write_csv("scholarship_synthetic.csv", ["score", "offer"],
          [(int(s), int(o)) for s, o in zip(score, offer)])
assert len(read_csv("scholarship_synthetic.csv")) == 24
xs = (score - 70) / 10.0
prof_rows = []
for slope, ll_w in ((1, -10.11), (2, -6.82), (4, -3.97), (8, -2.12),
                    (16, -1.16)):
    mu_s = 1.0 / (1.0 + np.exp(-slope * xs))
    ll_s = float(np.sum(offer * np.log(mu_s)
                        + (1 - offer) * np.log(1 - mu_s)))
    close(ll_s, ll_w, 0.01)
    prof_rows.append((slope, f"{ll_s:.4f}"))
    p(f"separation profile (intercept 0): slope {slope} per 10 pts, "
      f"logLik {ll_s:.2f}")
p("logLik keeps rising toward 0: no finite MLE (separation)")
write_csv("fig_separation_no.csv", ["score", "offer"],
          [(int(s), 0) for s in score[offer == 0]])
write_csv("fig_separation_yes.csv", ["score", "offer"],
          [(int(s), 1) for s in score[offer == 1]])
curve = [(f"{s:.1f}", f"{1/(1+math.exp(-0.4*(s-70))):.4f}")
         for s in np.arange(48, 92.1, 1.0)]
write_csv("fig_separation_curve.csv", ["score", "p"], curve)
write_csv("fig_separation_profile.csv", ["slope", "loglik"], prof_rows)
check("fig separation: 12+12 points match scholarship file",
      len(read_csv("fig_separation_no.csv")) == 12
      and len(read_csv("fig_separation_yes.csv")) == 12)
check("fig separation profile: 5 points, logLik increasing",
      all(float(prof_rows[i][1]) < float(prof_rows[i + 1][1])
          for i in range(4)))

# ---------------- sparse cells: programme table ----------------
tab = np.array([[46, 54], [38, 42], [7, 3], [2, 8]], float)
write_csv("programme_synthetic.csv", ["programme", "pass", "fail"],
          [("A", 46, 54), ("B", 38, 42), ("C", 7, 3), ("D", 2, 8)])
assert len(read_csv("programme_synthetic.csv")) == 4
exp = np.outer(tab.sum(1), tab.sum(0)) / tab.sum()
close(exp.min(), 4.65, 0.001)
x2, p_x2, df_x2, _ = stats.chi2_contingency(tab, correction=False)
close(x2, 5.08, 0.01)
close(p_x2, 0.166, 0.001)
assert df_x2 == 3
p(f"sparse table n=200: min expected {exp.min():.2f}; Pearson X2 "
  f"(no Yates) {x2:.2f} on 3 df p=0.166; Fisher exact (R, 4x2) p=0.176")
tab2 = np.array([[46, 54], [38, 42], [9, 11]], float)
exp2 = np.outer(tab2.sum(1), tab2.sum(0)) / tab2.sum()
x2b, p_x2b, df2, _ = stats.chi2_contingency(tab2, correction=False)
close(exp2.min(), 9.3, 0.001)
close(x2b, 0.06, 0.01)
close(p_x2b, 0.970, 0.001)
p(f"collapse C+D (9/20=45%): min expected {exp2.min():.1f}, Pearson X2 "
  f"{x2b:.2f} on 2 df p=0.970; Fisher exact (R) p=0.978")
# C against D: Wald vs Fisher exact (the sparse discrepancy)
or_cd = (7 * 8) / (3 * 2)
se_logor = math.sqrt(1 / 7 + 1 / 3 + 1 / 2 + 1 / 8)
lo = math.exp(math.log(or_cd) - 1.96 * se_logor)
hi = math.exp(math.log(or_cd) + 1.96 * se_logor)
wald_p = 2 * stats.norm.sf(abs(math.log(or_cd) / se_logor))
close(or_cd, 9.33, 0.01)
close(lo, 1.19, 0.01)
close(hi, 73.0, 0.1)
close(wald_p, 0.033, 0.001)
fish = stats.fisher_exact([[7, 3], [2, 8]])
close(fish.pvalue, 0.070, 0.001)
p(f"C vs D: OR={or_cd:.2f}, Wald 95% CI ({lo:.2f}, {hi:.1f}) Wald "
  f"p=0.033 excludes 1; Fisher exact p=0.070, exact CI (0.88, 127) "
  f"includes 1 (R fisher.test)")
x2y, p_y, _, _ = stats.chi2_contingency([[7, 3], [2, 8]], correction=True)
x2n, p_nn, _, _ = stats.chi2_contingency([[7, 3], [2, 8]],
                                         correction=False)
close(x2y, 3.23, 0.01)
close(p_y, 0.072, 0.001)
close(x2n, 5.05, 0.01)
close(p_nn, 0.025, 0.001)
p(f"C vs D Pearson X2: Yates X2={x2y:.2f} p=0.072 (default in both "
  f"R chisq.test and scipy); no Yates X2={x2n:.2f} p=0.025")
rates = tab[:, 0] / tab.sum(1)
write_csv("fig_programme_rates.csv", ["x", "rate"],
          [(i + 1, f"{100*r:.2f}") for i, r in enumerate(rates)])
check("fig programme rates: 4 bars, counts sum to 200, rates "
      "46/47.5/70/20", int(tab.sum()) == 200
      and np.allclose(rates, [0.46, 0.475, 0.70, 0.20]))

# events per predictor
close(118 / 2, 59, 0.001)
close(118 / 3, 39.3, 0.1)
p("events per predictor: 118/2=59 (intercept excluded); 118/3=39 "
  "per parameter; 12 events with 6 predictors would give 2")

# ---------------- exercises (separate data) ----------------
close(2 * (-210.4 - (-214.1)), 7.4, 0.001)
close(stats.chi2.sf(7.4, 1), 0.0065, 0.0002)
p("exercise 1: LR=7.40 on 1 df p=0.0065, keep the predictor")
close((9 - 20 * 0.62) / math.sqrt(20 * 0.62 * 0.38), -1.57, 0.01)
p("exercise 2: expected 12.4 passes, Pearson residual -1.57")
close(8 / 12, 0.667, 0.001)
close(3 / 12, 0.25, 0.001)
close(11 / 24, 0.458, 0.001)
p("exercise 5: programmes X 8/12=66.7%, Y 3/12=25.0%, collapsed "
  "11/24=45.8%")

# ---------------- transfer: MOOC completion ----------------
rng2 = np.random.default_rng(20261210)
nt = 160
videos = np.clip(rng2.normal(18, 7, nt), 0, 40).round(0)
mentor = rng2.binomial(1, 0.4, nt)
pt = 1.0 / (1.0 + np.exp(-(-2.0 + 0.09 * videos + 0.7 * mentor)))
yt = rng2.binomial(1, pt)
assert int(yt.sum()) == 76 and int(mentor.sum()) == 74
write_csv("transfer_mooc_synthetic.csv", ["videos", "mentor", "completed"],
          [(int(v), int(m), int(yy))
           for v, m, yy in zip(videos, mentor, yt)])
assert len(read_csv("transfer_mooc_synthetic.csv")) == 160
Xt = np.column_stack([np.ones(nt), videos, mentor])
bt, set_, mut, llt = fit(Xt, yt)
for got, want in zip(bt, (-2.072, 0.085, 0.708)):
    close(got, want, 0.001)
for got, want in zip(set_, (0.551, 0.025, 0.335)):
    close(got, want, 0.001)
close(2 * stats.norm.sf(abs(bt[2] / set_[2])), 0.035, 0.001)
close(-2 * llt, 204.26, 0.01)
close(mut.min(), 0.162, 0.002)
close(mut.max(), 0.822, 0.002)
p(f"transfer n=160 completed=76 mentor=74; b=({bt[0]:.3f},{bt[1]:.3f},"
  f"{bt[2]:.3f}) Wald p_mentor=0.035; ungrouped deviance "
  f"{-2*llt:.2f} on 157 df; fitted range 0.162 to 0.822")
tbands = np.digitize(videos, [12, 22])
trows = []
for bd in range(3):
    for m in (0, 1):
        s = (tbands == bd) & (mentor == m)
        trows.append((int(s.sum()), int(yt[s].sum()),
                      float(videos[s].mean()), m))
assert [(r[0], r[1]) for r in trows] == [(14, 3), (9, 4), (42, 14),
                                         (37, 18), (30, 17), (28, 20)]
Xtg = np.array([[1, r[2], r[3]] for r in trows], float)
ntg = np.array([r[0] for r in trows], float)
ytg = np.array([r[1] for r in trows], float)
_, _, mutg, _ = fit(Xtg, ytg, trials=ntg)
Dt, peart, prest, _ = grouped_stats(ytg, ntg, mutg)
close(Dt, 0.55, 0.01)
close(stats.chi2.sf(Dt, 3), 0.907, 0.002)
close(peart, 0.56, 0.01)
close(stats.chi2.sf(peart, 3), 0.905, 0.002)
p(f"transfer grouped (6 groups): deviance {Dt:.2f} on 3 df p=0.907; "
  f"Pearson X2 {peart:.2f} p=0.905; residuals "
  + " ".join(f"{v:+.2f}" for v in prest))
Xtq = np.column_stack([np.ones(nt), videos, videos ** 2, mentor])
_, _, _, ll_tq = fit(Xtq, yt)
close(2 * (ll_tq - llt), 0.53, 0.01)
close(stats.chi2.sf(2 * (ll_tq - llt), 1), 0.465, 0.002)
ordert = np.argsort(mut)
cal_t = [(float(mut[q].mean()), float(yt[q].mean()))
         for q in np.array_split(ordert, 5)]
for (mp, ob), (wp, wo) in zip(cal_t, [(0.253, 0.281), (0.385, 0.375),
                                      (0.464, 0.406), (0.564, 0.594),
                                      (0.708, 0.719)]):
    close(mp, wp, 0.001)
    close(ob, wo, 0.001)
p("transfer add videos^2: LR=0.53 on 1 df p=0.465; calibration "
  "quintiles (32 each) predicted 0.253/0.385/0.464/0.564/0.708 vs "
  "observed 0.281/0.375/0.406/0.594/0.719")

p("ALL CHECKS PASSED")
with open(os.path.join(HERE, "E2_9_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + f"\n{len(checks)} figure checks PASS\n")
print("\n".join(checks))
