"""Verify every number in Topic 13.7 v1.4 (Capstone: exploration).

Regenerates the synthetic capstone file (seed 137) and the method-transfer
file (seed 138), writes the shipped CSVs and every figure CSV, reads the
CSVs back with assertions, checks the figures, and writes expected values.
Run: python3 verify_T13_7_v14.py   (Python 3.12.3)
"""
import csv
import pathlib

import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
L, F = [], []


def log(s=""):
    L.append(str(s)); print(s)


def flog(s):
    F.append(str(s)); print(s)


def close(a, b, tol=5e-3):
    assert abs(float(a) - float(b)) <= tol, (a, b)


def write_csv(path, header, rows):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)


def read_csv(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


# ---------------------------------------------------------------- main file
log("Topic 13.7 v1.4 expected values (synthetic capstone file, seed 137)")
rng = np.random.default_rng(137); n = 240
prior = np.clip(rng.normal(62, 11, n), 25, 95)
hours = np.clip(2 + 0.06 * prior + rng.normal(0, 1.8, n), 0, 14)
tutor = rng.binomial(1, 0.35, n)
score = np.clip(18 + 0.55 * prior + 1.6 * hours + 3.0 * tutor
                + rng.normal(0, 6, n), 0, 100)
hm = rng.random(n) < np.where(prior < 55, 0.14, 0.04)
sm = rng.random(n) < 0.03
cc = ~hm & ~sm
write_csv(HERE / "capstone_exploration_synthetic.csv",
          ["prior", "hours", "tutor", "score"],
          [[f"{prior[i]:.4f}", "" if hm[i] else f"{hours[i]:.4f}",
            int(tutor[i]), "" if sm[i] else f"{score[i]:.4f}"]
           for i in range(n)])
# read back: the shipped CSV (4 dp) must reproduce every slide number
rows = read_csv(HERE / "capstone_exploration_synthetic.csv")
assert len(rows) == 240
def col(name):
    return np.array([float(r[name]) if r[name] != "" else np.nan
                     for r in rows])
P, H, T, S = col("prior"), col("hours"), col("tutor"), col("score")
assert np.isnan(H).sum() == 24 and np.isnan(S).sum() == 13
assert (np.isnan(H) & np.isnan(S)).sum() == 2
CC = ~np.isnan(H) & ~np.isnan(S)
assert CC.sum() == 205 and 240 - 24 - 13 + 2 == 205
close(24 / 240, 0.100); close(13 / 240, 0.054, 1e-3); close(T.sum(), 84)
log("rows=240; hours missing=24 (10.0%); score missing=13 (5.4%); "
    "both=2; complete cases=205; tutoring uptake 84/240=35.0%")

for name, v, vals in [
        ("prior", P, (240, 61.79, 60.90, 11.41, 54.94, 69.07, 29, 95)),
        ("hours", H[~np.isnan(H)], (216, 5.90, 5.84, 1.92, 4.66, 7.10, 1, 11)),
        ("score", S[~np.isnan(S)], (227, 62.28, 62.31, 9.89, 56.59, 68.45, 32, 98))]:
    got = (len(v), v.mean(), np.median(v), v.std(ddof=1),
           np.percentile(v, 25), np.percentile(v, 75),
           round(v.min()), round(v.max()))
    assert got[0] == vals[0] and got[6:] == vals[6:], (name, got)
    for g, e in zip(got[1:6], vals[1:6]):
        close(g, e, 0.01)
    log(f"{name}: n={got[0]} mean={got[1]:.2f} median={got[2]:.2f} "
        f"SD={got[3]:.2f} Q1={got[4]:.2f} Q3={got[5]:.2f} "
        f"range(rounded) {got[6]}--{got[7]}")

lo = P < 55
assert lo.sum() == 62 and (np.isnan(H) & lo).sum() == 13
assert (np.isnan(H) & ~lo).sum() == 11 and (~lo).sum() == 178
close(np.isnan(H)[lo].mean(), 0.210, 1e-3)
close(np.isnan(H)[~lo].mean(), 0.062, 1e-3)
close(P[np.isnan(H)].mean(), 56.46, 0.01)
close(P[~np.isnan(H)].mean(), 62.38, 0.01)
log("hours missing 13/62=21.0% (prior<55) vs 11/178=6.2% (prior>=55); "
    "mean prior 56.46 missing vs 62.38 observed")
close(S[CC].mean(), 62.65, 0.01); close(np.nanmean(S), 62.28, 0.01)
log("mean score 62.65 on 205 complete cases vs 62.28 on 227 observed")

hc, _ = np.histogram(S[~np.isnan(S)], bins=np.arange(20, 110, 10))
assert list(hc) == [0, 4, 22, 63, 89, 43, 5, 1] and hc.sum() == 227
hh, _ = np.histogram(H[~np.isnan(H)], bins=np.arange(0, 16, 2))
assert list(hh) == [4, 26, 87, 67, 28, 4, 0] and hh.sum() == 216
log(f"score hist 10-pt bins {list(hc)} (n=227); hours hist 2-h bins "
    f"{list(hh)[:6]} (n=216)")

v = S[~np.isnan(S)]
q1, q3 = np.percentile(v, [25, 75]); iqr = q3 - q1
lf, hf = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outs = np.sort(v[(v < lf) | (v > hf)])
close(iqr, 11.86, 0.01); close(lf, 38.81, 0.01); close(hf, 86.23, 0.01)
assert len(outs) == 6
for g, e in zip(outs, [32.1, 33.7, 34.5, 86.4, 89.6, 97.9]):
    close(g, e, 0.05)
inside = v[(v >= lf) & (v <= hf)]
close(inside.min(), 39.34, 0.01); close(inside.max(), 82.27, 0.01)
log(f"score IQR={iqr:.2f}; fences {lf:.2f}/{hf:.2f}; 6 of 227 flagged "
    f"(2.6%); whiskers {inside.min():.2f}/{inside.max():.2f}; "
    f"flagged {list(np.round(outs,1))}")
z75 = stats.norm.ppf(0.75); fz = z75 + 1.5 * 2 * z75
tail = 2 * stats.norm.sf(fz)
close(fz, 2.70, 0.01); close(tail, 0.0070, 0.0002); close(227 * tail, 1.6, 0.05)
log(f"normal fence benchmark mu+/-{fz:.2f}sigma, {tail*100:.2f}% outside, "
    f"expect {227*tail:.1f} of 227")

r_hs = np.corrcoef(H[CC], S[CC])[0, 1]
r_ps = np.corrcoef(P[CC], S[CC])[0, 1]
r_hp = np.corrcoef(H[CC], P[CC])[0, 1]
rho = stats.spearmanr(H[CC], S[CC]).statistic
close(r_hs, 0.499, 1e-3); close(r_ps, 0.717, 1e-3)
close(r_hp, 0.385, 1e-3); close(rho, 0.498, 1e-3); close(r_hs**2, 0.25, 0.01)
log(f"complete-case r(hours,score)={r_hs:.3f} Spearman={rho:.3f} "
    f"r(prior,score)={r_ps:.3f} r(hours,prior)={r_hp:.3f} r^2={r_hs**2:.2f}")
bins = [0, 3, 5, 7, 9, 14]
expect = [(15, 2.13, 54.61), (52, 4.29, 59.04), (83, 5.95, 62.39),
          (42, 7.83, 67.91), (13, 9.73, 71.05)]
bin_rows = []
for i, (en, ex, ey) in enumerate(expect):
    m = CC & (H >= bins[i]) & (H < bins[i + 1])
    assert m.sum() == en
    close(H[m].mean(), ex, 0.01); close(S[m].mean(), ey, 0.01)
    bin_rows.append([f"{H[m].mean():.4f}", f"{S[m].mean():.4f}", en,
                     f"n={en}"])
    log(f"hours bin [{bins[i]},{bins[i+1]}): n={en} mean hours={ex} "
        f"mean score={ey}")
assert sum(e[0] for e in expect) == 205
for t, en, em, esd in [(0, 134, 61.97, 9.56), (1, 71, 63.94, 9.68)]:
    w = S[CC & (T == t)]
    assert len(w) == en; close(w.mean(), em, 0.01)
    close(w.std(ddof=1), esd, 0.01)
    log(f"tutor={t}: n={en} mean={em} SD={esd}")
gap = S[CC & (T == 1)].mean() - S[CC & (T == 0)].mean()
close(gap, 1.98, 0.01); log(f"tutoring gap (unrounded means) = {gap:.2f}")

# defaults follow-up values
close(np.percentile(v, 25), 56.592, 1e-3)
close(np.quantile(v, 0.25, method="inverted_cdf"), 56.581, 1e-3)
close(v.std(ddof=1), 9.893, 1e-3); close(v.std(ddof=0), 9.871, 1e-3)
right_closed = [int(((v > 20 + 10 * i) & (v <= 30 + 10 * i)).sum())
                for i in range(8)]
assert right_closed == list(hc)
assert not np.any(np.isin(v, np.arange(20, 110, 10)))
log("defaults: score Q1 type-7/linear=56.592 vs inverted-CDF=56.581; "
    "SD ddof=1 9.893 vs ddof=0 9.871; right-closed hist counts identical "
    "(no score on a bin edge)")

# multiplicity + exercise arithmetic (separate data from worked example)
close(20 * 0.05, 1.0); close(1 - 0.95**20, 0.642, 1e-3)
close(10 * 0.05, 0.5); close(1 - 0.95**10, 0.401, 1e-3)
assert 180 - 15 - 6 + 3 == 162
close(15 / 180, 0.083, 1e-3); close(6 / 180, 0.033, 1e-3)
close(200 * 0.0070, 1.4, 0.01)
log("multiplicity: 20 looks E=1.0 P>=1 0.642; 10 looks E=0.5 P>=1 0.401; "
    "exercise MTR 162 complete, 8.3%/3.3%; exercise fence benchmark "
    "200x0.70%=1.4")

# ------------------------------------------------------------- transfer file
rng = np.random.default_rng(138); m = 180
base = np.clip(rng.normal(58, 10, m), 25, 92)
prac = np.clip(1 + 0.05 * base + rng.normal(0, 1.6, m), 0, 12)
att = rng.binomial(1, 0.4, m)
quiz = np.clip(20 + 0.5 * base + 1.8 * prac + 2.5 * att
               + rng.normal(0, 5.5, m), 0, 100)
pm = rng.random(m) < np.where(base < 52, 0.12, 0.04)
qm = rng.random(m) < 0.03
write_csv(HERE / "transfer_workshop_synthetic.csv",
          ["baseline", "practice", "attended", "quiz"],
          [[f"{base[i]:.4f}", "" if pm[i] else f"{prac[i]:.4f}",
            int(att[i]), "" if qm[i] else f"{quiz[i]:.4f}"]
           for i in range(m)])
trows = read_csv(HERE / "transfer_workshop_synthetic.csv")
assert len(trows) == 180
def tcol(name):
    return np.array([float(r[name]) if r[name] != "" else np.nan
                     for r in trows])
B, PR, A, Q = tcol("baseline"), tcol("practice"), tcol("attended"), tcol("quiz")
TCC = ~np.isnan(PR) & ~np.isnan(Q)
assert np.isnan(PR).sum() == 16 and np.isnan(Q).sum() == 8
assert (np.isnan(PR) & np.isnan(Q)).sum() == 0 and TCC.sum() == 156
assert A.sum() == 75
blo = B < 52
assert blo.sum() == 48 and (np.isnan(PR) & blo).sum() == 10
assert (np.isnan(PR) & ~blo).sum() == 6 and (~blo).sum() == 132
close(np.isnan(PR)[blo].mean(), 0.208, 1e-3)
close(np.isnan(PR)[~blo].mean(), 0.045, 1e-3)
for name, w, vals in [
        ("baseline", B, (180, 58.12, 58.11, 9.66, 51.18, 64.45)),
        ("practice", PR[~np.isnan(PR)], (164, 3.79, 3.84, 1.53, 2.76, 4.73)),
        ("quiz", Q[~np.isnan(Q)], (172, 57.43, 58.03, 8.20, 50.94, 62.68))]:
    got = (len(w), w.mean(), np.median(w), w.std(ddof=1),
           np.percentile(w, 25), np.percentile(w, 75))
    assert got[0] == vals[0]
    for g, e in zip(got[1:], vals[1:]):
        close(g, e, 0.01)
    log(f"transfer {name}: n={got[0]} mean={got[1]:.2f} "
        f"median={got[2]:.2f} SD={got[3]:.2f} Q1={got[4]:.2f} Q3={got[5]:.2f}")
close(Q[TCC].mean(), 57.72, 0.01); close(np.nanmean(Q), 57.43, 0.01)
close(np.corrcoef(PR[TCC], Q[TCC])[0, 1], 0.553, 1e-3)
close(np.corrcoef(B[TCC], Q[TCC])[0, 1], 0.680, 1e-3)
tq1, tq3 = np.percentile(Q[~np.isnan(Q)], [25, 75])
tlf, thf = tq1 - 1.5 * (tq3 - tq1), tq3 + 1.5 * (tq3 - tq1)
close(tlf, 33.33, 0.01); close(thf, 80.29, 0.01)
assert int(((Q[~np.isnan(Q)] < tlf) | (Q[~np.isnan(Q)] > thf)).sum()) == 0
for t, en, em, esd in [(0, 93, 56.85, 7.36), (1, 63, 59.00, 9.08)]:
    w = Q[TCC & (A == t)]
    assert len(w) == en; close(w.mean(), em, 0.01)
    close(w.std(ddof=1), esd, 0.01)
    log(f"transfer attended={t}: n={en} mean quiz={em} SD={esd}")
log("transfer: rows=180 practice missing=16 quiz missing=8 both=0 "
    "complete=156 attended 75/180; practice missing 10/48=20.8% "
    "(baseline<52) vs 6/132=4.5%; quiz mean 57.72 cc vs 57.43 observed; "
    "r(practice,quiz)=0.553 r(baseline,quiz)=0.680; fences 33.33/80.29, "
    "0 of 172 flagged")

# --------------------------------------------------------------- figure CSVs
write_csv(HERE / "fig_missing.csv", ["x", "pct", "label"],
          [[1, "21.0", "13/62 = 21.0\%"], [2, "6.2", "11/178 = 6.2\%"]])
write_csv(HERE / "fig_score_hist.csv", ["centre", "count"],
          [[25 + 10 * i, int(hc[i])] for i in range(8)])
# box segments: rectangle, median, whiskers, caps (nan breaks); fences apart
med = float(np.median(v))
seg = [(q1, -0.28), (q3, -0.28), (q3, 0.28), (q1, 0.28), (q1, -0.28),
       (np.nan, np.nan), (med, -0.28), (med, 0.28), (np.nan, np.nan),
       (inside.min(), 0), (q1, 0), (np.nan, np.nan),
       (q3, 0), (inside.max(), 0), (np.nan, np.nan),
       (inside.min(), -0.14), (inside.min(), 0.14), (np.nan, np.nan),
       (inside.max(), -0.14), (inside.max(), 0.14)]
write_csv(HERE / "fig_box_segments.csv", ["x", "y"],
          [["nan" if np.isnan(a) else f"{a:.4f}",
            "nan" if np.isnan(b) else f"{b:.4f}"] for a, b in seg])
write_csv(HERE / "fig_fences.csv", ["x", "y"],
          [[f"{lf:.2f}", -0.55], [f"{lf:.2f}", 0.55], ["nan", "nan"],
           [f"{hf:.2f}", -0.55], [f"{hf:.2f}", 0.55]])
write_csv(HERE / "fig_outliers.csv", ["x", "y"],
          [[f"{o:.4f}", 0] for o in outs])
write_csv(HERE / "fig_binned_means.csv",
          ["mean_hours", "mean_score", "n", "label"], bin_rows)
for t, fn in [(0, "fig_scatter_no_tutor.csv"), (1, "fig_scatter_tutor.csv")]:
    write_csv(HERE / fn, ["hours", "score"],
              [[f"{H[i]:.4f}", f"{S[i]:.4f}"]
               for i in range(n) if CC[i] and T[i] == t])

# ------------------------------------------------------------ figure checks
flog("Topic 13.7 figure checks (data/verify_T13_7_v14.py, Python 3.12.3)")
fm = read_csv(HERE / "fig_missing.csv")
assert [r["label"] for r in fm] == ["13/62 = 21.0\%", "11/178 = 6.2\%"]
close(float(fm[0]["pct"]), 100 * 13 / 62, 0.05)
close(float(fm[1]["pct"]), 100 * 11 / 178, 0.05)
assert 62 + 178 == 240 and 13 + 11 == 24
flog("PASS fig_missing.csv: bars 21.0/6.2 match 13/62, 11/178; "
     "denominators sum 240, missing sum 24; bar shift=0pt in deck")
fh = read_csv(HERE / "fig_score_hist.csv")
assert sum(int(r["count"]) for r in fh) == 227
assert [int(r["count"]) for r in fh] == list(hc)
flog("PASS fig_score_hist.csv: 8 bars sum to n=227; peak 60-70 bin = 89")
fb = read_csv(HERE / "fig_box_segments.csv")
xs = [float(r["x"]) for r in fb if r["x"] != "nan"]
for val in [q1, q3, med, inside.min(), inside.max()]:
    assert any(abs(x - val) < 0.01 for x in xs), val
ff = read_csv(HERE / "fig_fences.csv")
fx = sorted({float(r["x"]) for r in ff if r["x"] != "nan"})
close(fx[0], lf, 0.01); close(fx[1], hf, 0.01)
fo = read_csv(HERE / "fig_outliers.csv")
assert len(fo) == 6
for r, e in zip(fo, outs):
    close(float(r["x"]), e, 0.01)
flog("PASS fig_box_segments/fences/outliers: Q1/Q3/median/whiskers match "
     "summaries; fences 38.81/86.23; 6 outlier points match flagged scores")
fbin = read_csv(HERE / "fig_binned_means.csv")
assert sum(int(r["n"]) for r in fbin) == 205
for r, (en, ex, ey) in zip(fbin, expect):
    assert int(r["n"]) == en and r["label"] == f"n={en}"
    close(float(r["mean_hours"]), ex, 0.01)
    close(float(r["mean_score"]), ey, 0.01)
flog("PASS fig_binned_means.csv: 5 points match bin means; n labels "
     "15/52/83/42/13 sum to 205")
for t, fn, en in [(0, "fig_scatter_no_tutor.csv", 134),
                  (1, "fig_scatter_tutor.csv", 71)]:
    fs = read_csv(HERE / fn)
    assert len(fs) == en
    ship = sorted((f"{H[i]:.4f}", f"{S[i]:.4f}")
                  for i in range(n) if CC[i] and T[i] == t)
    assert sorted((r["hours"], r["score"]) for r in fs) == ship
    flog(f"PASS {fn}: {en} points match shipped CSV complete cases "
         f"(tutor={t})")
flog("ALL FIGURE CHECKS PASSED")

log("ALL CHECKS PASSED")
(HERE / "T13_7_v14_expected_values.txt").write_text("\n".join(L) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(F) + "\n")
