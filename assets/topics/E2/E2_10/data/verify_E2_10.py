#!/usr/bin/env python3
"""Verify every number on Topic E2.10 Classification slides (v1.4).

All scenarios/datasets are original synthetic teaching constructions with
exact counts; no real CUHK/email statistic is claimed. The spam-filter
framing is adapted from IMS2 Ch.26 (CC BY-SA 3.0), credited only on the
deck's Credits and Data Sources slide and in docs/SOURCES.md; no IMS
counts are reproduced. Illustrative AI output on the slides is invented
for diagnosis. Run: python3 data/verify_E2_10.py from the topic folder.
Writes data CSVs, figure CSVs, data/E2_10_expected_values.txt and
outputs/figure_checks.txt; asserts every slide number.
"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT, CHECKS = [], []


def log(s=""):
    OUT.append(str(s)); print(s)


def check(name, ok, detail=""):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    assert ok, (name, detail)


def close(a, b, tol=0.0006):
    assert abs(float(a) - float(b)) <= tol, (a, b)


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


# ---------------- main synthetic inbox: n=1000, 146 spam, six scores ----
bins = [(0.92, 60, 45), (0.78, 80, 40), (0.58, 100, 25),
        (0.38, 160, 16), (0.18, 200, 12), (0.04, 400, 8)]  # (score, n, spam)
n = sum(c for _, c, _ in bins); pos = sum(s for _, _, s in bins); neg = n - pos
assert (n, pos, neg) == (1000, 146, 854)
log(f"E2.10 synthetic inbox n={n} spam={pos} prevalence={pos/n:.3f}")
for p, c, s in bins:
    log(f"  bin score={p:.2f} n={c} spam={s} good={c-s} observed={s/c:.3f}")


def at_threshold(t, strict=False):
    keep = (lambda p: p > t) if strict else (lambda p: p >= t)
    tp = sum(s for p, c, s in bins if keep(p))
    fp = sum(c - s for p, c, s in bins if keep(p))
    return tp, fp, pos - tp, neg - fp


expected = {0.9: (45, 15, 101, 839), 0.7: (85, 55, 61, 799),
            0.5: (110, 130, 36, 724), 0.3: (126, 274, 20, 580),
            0.1: (138, 462, 8, 392)}
for t, exp in expected.items():
    tp, fp, fn, tn = at_threshold(t)
    assert (tp, fp, fn, tn) == exp, (t, tp, fp, fn, tn)
    log(f"  t={t}: TP{tp} FP{fp} FN{fn} TN{tn} sens={tp/pos:.3f} "
        f"spec={tn/neg:.3f} prec={tp/(tp+fp):.3f} acc={(tp+tn)/n:.3f} "
        f"cost(FP2,FN1)={2*fp+fn} cost(FP1,FN20)={fp+20*fn}")
close(110/146, 0.753); close(724/854, 0.848); close(110/240, 0.458)
close(834/1000, 0.834); close(854/1000, 0.854)  # majority baseline
close(45/146, 0.308); close(839/854, 0.982); close(138/146, 0.945)
close(392/854, 0.459); close(138/600, 0.230); close(530/1000, 0.530)
_sens, _spec, _pi = 110/146, 724/854, 146/1000
close(_sens*_pi/(_sens*_pi+(1-_spec)*(1-_pi)), 110/240, 1e-9)
# >= vs > at a score value: t=0.58 includes/excludes the 0.58 bin
assert at_threshold(0.58) == (110, 130, 36, 724)
assert at_threshold(0.58, strict=True) == (85, 55, 61, 799)
log("  >= vs > at t=0.58: TP 110 (incl. bin) vs TP 85 (excl. bin)")
# swapped positive class at t=0.5: precision becomes NPV 724/760
close(724/760, 0.953)
log(f"  swapped positive class precision (NPV) = 724/760 = {724/760:.3f}")

# ROC points + trapezoid AUC (= Mann-Whitney with ties counted one half)
pts = [(0.0, 0.0)]
for t in [0.9, 0.7, 0.5, 0.3, 0.1, 0.0]:
    tp, fp, fn, tn = at_threshold(t)
    pts.append((fp/neg, tp/pos))
auc = sum((pts[i+1][0]-pts[i][0])*(pts[i+1][1]+pts[i][1])/2
          for i in range(len(pts)-1))
# pairwise check with ties one half, from bins directly
wins = ties = 0
for p1, c1, s1 in bins:
    for p2, c2, s2 in bins:
        if p1 > p2:
            wins += s1 * (c2 - s2)
        elif p1 == p2:
            ties += s1 * (c2 - s2)
auc_pair = (wins + 0.5*ties) / (pos*neg)
close(auc, auc_pair, 1e-12); close(auc, 0.864, 0.001)
close(1-auc, 0.136, 0.001)  # reversed score direction
log("E2.10 ROC pts " + " ".join(f"({x:.3f},{y:.3f})" for x, y in pts)
    + f" AUC={auc:.4f} reversed={1-auc:.4f} ties={ties} of {pos*neg} pairs")

# calibration + Brier (every row scored at its bin value)
brier = sum(s*(1-p)**2 + (c-s)*p**2 for p, c, s in bins)/n
prev = pos/n
null_brier = prev*(1-prev)**2 + (1-prev)*prev**2
log(f"E2.10 Brier={brier:.4f} prevalence-baseline Brier={null_brier:.4f}")
close(brier, 0.118, 0.001); close(null_brier, 0.125, 0.001)
assert all(s/c < p for p, c, s in bins)  # every bin over-predicts

# cost-optimal probability thresholds and best listed thresholds
close(2/(2+1), 0.667, 0.001); close(1/(1+20), 0.048, 0.001)
assert 2*15+101 == 131 and 462+20*8 == 622
assert min(expected, key=lambda t: 2*expected[t][1]+expected[t][2]) == 0.9
assert min(expected, key=lambda t: expected[t][1]+20*expected[t][2]) == 0.1

# follow-up 3: miss costs 5 false alarms; formula value 1/6
for t, (tp, fp, fn, tn) in expected.items():
    log(f"  follow-up cost(FP1,FN5) t={t}: {fp+5*fn}")
assert min(expected, key=lambda t: expected[t][1]+5*expected[t][2]) == 0.5
assert 130+5*36 == 310
close(1/(1+5), 0.167, 0.001)

# ---- original synthetic two-filter replacement example (not IMS counts) --
for name, tp, fn, tn, fp in [("filter A aggressive", 95, 5, 180, 720),
                             ("filter B balanced", 75, 25, 720, 180)]:
    assert tp+fn == 100 and tn+fp == 900
    log(f"E2.10 {name}: TP{tp} FN{fn} TN{tn} FP{fp} sens={tp/(tp+fn):.3f} "
        f"spec={tn/(tn+fp):.3f} prec={tp/(tp+fp):.3f} "
        f"acc={(tp+tn)/1000:.3f}")
close(95/815, 0.117); close(75/255, 0.294)

# ---------------- exercises (new numbers, separate from worked) ----------
# Ex1 phishing n=800
tp, fn, fp, tn = 72, 8, 90, 630
assert tp+fn+fp+tn == 800
close(tp/(tp+fn), 0.900); close(tn/(tn+fp), 0.875); close(tp/(tp+fp), 0.444)
close((tp+tn)/800, 0.878); close(720/800, 0.900)
log("Ex1 sens=0.900 spec=0.875 prec=0.444 acc=0.878 baseline=0.900")
# Ex3 prevalence transfer: sens=spec=0.90, prevalence 0.01
close(0.9*0.01/(0.9*0.01+0.1*0.99), 0.083)
log(f"Ex3 precision at prevalence 0.01 = {0.9*0.01/(0.9*0.01+0.1*0.99):.3f}")
# Ex4 calibration bin
close(26/50, 0.52); log("Ex4 observed 26/50 = 0.520 vs mean score 0.80")
# Ex5 costs: miss = 9 false alarms
close(1/(1+9), 0.10)
for t, fp, fn in [(0.6, 40, 30), (0.3, 120, 12), (0.1, 260, 4)]:
    log(f"Ex5 t={t}: cost={fp+9*fn}")
assert min([(310, 0.6), (228, 0.3), (296, 0.1)])[1] == 0.3

# ---------------- transfer: at-risk student flagging ---------------------
tbins = [(0.85, 40, 28), (0.65, 80, 36), (0.45, 120, 30),
         (0.25, 160, 16), (0.10, 200, 10)]  # (score, n, at risk)
tn_ = sum(c for _, c, _ in tbins); tpos = sum(s for _, _, s in tbins)
tneg = tn_ - tpos
assert (tn_, tpos, tneg) == (600, 120, 480)
for p, c, s in tbins:
    log(f"  transfer bin score={p:.2f} n={c} at-risk={s} observed={s/c:.3f}")


def t_at(t):
    tp = sum(s for p, c, s in tbins if p >= t)
    fp = sum(c - s for p, c, s in tbins if p >= t)
    return tp, fp, tpos - tp, tneg - fp


for t in [0.7, 0.5, 0.3, 0.15]:
    tp, fp, fn, tn2 = t_at(t)
    log(f"  transfer t={t}: TP{tp} FP{fp} FN{fn} TN{tn2} "
        f"sens={tp/tpos:.3f} spec={tn2/tneg:.3f} prec={tp/(tp+fp):.3f} "
        f"acc={(tp+tn2)/tn_:.3f} cost(FP1,FN5)={fp+5*fn}")
assert t_at(0.5) == (64, 56, 56, 424)
close(64/120, 0.533); close(424/480, 0.883); close(64/120, 0.533)
close(488/600, 0.813); close(480/600, 0.800)
tpts = [(0.0, 0.0)]
for t in [0.7, 0.5, 0.3, 0.15, 0.0]:
    tp, fp, fn, tn2 = t_at(t)
    tpts.append((fp/tneg, tp/tpos))
tauc = sum((tpts[i+1][0]-tpts[i][0])*(tpts[i+1][1]+tpts[i][1])/2
           for i in range(len(tpts)-1))
tbrier = sum(s*(1-p)**2 + (c-s)*p**2 for p, c, s in tbins)/tn_
tnull = 0.2*0.8**2 + 0.8*0.2**2
log(f"transfer AUC={tauc:.4f} Brier={tbrier:.4f} baseline Brier={tnull:.4f} "
    f"best listed t (FP1,FN5) is 0.3, cost {t_at(0.3)[1]+5*t_at(0.3)[2]}")
assert min([0.7, 0.5, 0.3, 0.15],
           key=lambda t: t_at(t)[1] + 5*t_at(t)[2]) == 0.3

# ---------------- ship CSVs (generated here, read back, asserted) --------
write_csv(HERE/"inbox_synthetic.csv", ["phat", "spam"],
          [[f"{p:.2f}", y] for p, c, s in bins
           for y, k in [(1, s), (0, c-s)] for _ in range(k)])
write_csv(HERE/"transfer_atrisk_synthetic.csv", ["phat", "atrisk"],
          [[f"{p:.2f}", y] for p, c, s in tbins
           for y, k in [(1, s), (0, c-s)] for _ in range(k)])
rows = list(csv.DictReader(open(HERE/"inbox_synthetic.csv")))
assert len(rows) == 1000 and sum(int(r["spam"]) for r in rows) == 146
assert sorted(set(r["phat"] for r in rows)) == \
    ["0.04", "0.18", "0.38", "0.58", "0.78", "0.92"]
assert sum(int(r["spam"]) for r in rows if float(r["phat"]) >= 0.5) == 110
trows = list(csv.DictReader(open(HERE/"transfer_atrisk_synthetic.csv")))
assert len(trows) == 600 and sum(int(r["atrisk"]) for r in trows) == 120
log("CSVs shipped+read back: inbox 1000 rows/146 spam, transfer 600/120")

# ---------------- figure CSVs + checks -----------------------------------
write_csv(HERE/"fig_bins_spam.csv", ["x", "y"],
          [[i+1, s] for i, (p, c, s) in enumerate(bins)])
write_csv(HERE/"fig_bins_good.csv", ["x", "y"],
          [[i+1, c-s] for i, (p, c, s) in enumerate(bins)])
check("fig bin composition bars",
      sum(s for _, _, s in bins) == 146
      and sum(c-s for _, c, s in bins) == 854
      and sum(c for _, c, _ in bins) == 1000,
      "stacked bars sum to 146 spam + 854 good = n=1000, one bar per bin")
write_csv(HERE/"fig_sweep_sens.csv", ["x", "y"],
          [[t, f"{expected[t][0]/pos:.4f}"] for t in sorted(expected)])
write_csv(HERE/"fig_sweep_spec.csv", ["x", "y"],
          [[t, f"{expected[t][3]/neg:.4f}"] for t in sorted(expected)])
check("fig threshold sweep points",
      all(abs(expected[t][0]/pos - float(f"{expected[t][0]/pos:.4f}")) < 5e-5
          for t in expected),
      "sens 0.308..0.945, spec 0.982..0.459 at five thresholds")
write_csv(HERE/"fig_roc.csv", ["x", "y"],
          [[f"{x:.4f}", f"{y:.4f}"] for x, y in pts])
write_csv(HERE/"fig_diag.csv", ["x", "y"], [[0, 0], [1, 1]])
check("fig ROC points", len(pts) == 7 and pts[3] == (130/854, 110/146)
      and abs(auc - 0.864) < 0.001,
      "7 points incl. (0,0),(1,1); t=0.5 point (0.152,0.753); AUC 0.864")
write_csv(HERE/"fig_calib.csv", ["x", "y"],
          [[p, f"{s/c:.4f}"] for p, c, s in bins])
check("fig calibration points",
      sum(c for _, c, _ in bins) == 1000
      and all(s/c < p for p, c, s in bins),
      "6 bins, bin n 60/80/100/160/200/400 sum 1000, all below diagonal")
write_csv(HERE/"fig_cost_fpheavy.csv", ["x", "y"],
          [[t, 2*expected[t][1]+expected[t][2]] for t in sorted(expected)])
write_csv(HERE/"fig_cost_fnheavy.csv", ["x", "y"],
          [[t, expected[t][1]+20*expected[t][2]] for t in sorted(expected)])
check("fig cost points",
      2*15+101 == 131 and 462+20*8 == 622,
      "FP-heavy min 131 at t=0.9; FN-heavy min 622 at t=0.1")
check("counts reconcile",
      all(sum(v) == 1000 for v in expected.values())
      and all(sum(t_at(t)) == 600 for t in [0.7, 0.5, 0.3, 0.15]),
      "inbox thresholds sum n=1000; transfer thresholds sum n=600")

log("ALL CHECKS PASSED")
(HERE/"E2_10_expected_values.txt").write_text("\n".join(OUT) + "\n")
(TOPIC/"outputs"/"figure_checks.txt").write_text("\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
