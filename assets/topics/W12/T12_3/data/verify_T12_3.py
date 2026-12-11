#!/usr/bin/env python3
"""Canonical verify for Topic 12.3 Baselines and metrics (v1.4).

All Hong Kong scenarios and datasets are original synthetic teaching
constructions with exact counts chosen so students can recompute by hand.
The email/spam counts are adapted from IMS2 (CC BY-SA 3.0), credited only
on the deck's Credits and Data Sources slide and in docs/SOURCES.md.
This script asserts every number on the slides, generates the shipped
datasets and every figure CSV (plotted with \\addplot table), reads the
shipped CSVs back with assertions, and writes T12_3_expected_values.txt
plus ../outputs/figure_checks.txt.
Run from the topic folder: python3 data/verify_T12_3.py
"""
import csv
import math
import os
import random
import statistics as st
from fractions import Fraction as F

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


def metrics(tp, fn, fp, tn):
    n = tp + fn + fp + tn
    return dict(n=n, acc=F(tp + tn, n), prec=F(tp, tp + fp),
                rec=F(tp, tp + fn), spec=F(tn, tn + fp),
                fpr=F(fp, fp + tn), fnr=F(fn, fn + tp),
                npv=F(tn, tn + fn),
                bal=(F(tp, tp + fn) + F(tn, tn + fp)) / 2,
                f1=F(2 * tp, 2 * tp + fp + fn), prev=F(tp + fn, n))


def show(tag, m):
    p(f"{tag} n={m['n']} prev={float(m['prev']):.4f} acc={float(m['acc']):.4f} "
      f"prec={float(m['prec']):.4f} rec={float(m['rec']):.4f} "
      f"spec={float(m['spec']):.4f} fpr={float(m['fpr']):.4f} "
      f"npv={float(m['npv']):.4f} bal={float(m['bal']):.4f} "
      f"F1={float(m['f1']):.4f}")


# ---------------------------------------------------------- fraud file
# Loose threshold TP30 FN10 FP60 TN900; strict TP20 FN20 FP10 TN950.
# Strict flags are a subset of loose flags, as a raised threshold implies.
rows = []
for i in range(40):            # actual fraud
    rows.append((1, 1 if i < 30 else 0, 1 if i < 20 else 0))
for i in range(960):           # actual genuine
    rows.append((0, 1 if i < 60 else 0, 1 if i < 10 else 0))
random.Random(20261210).shuffle(rows)   # generation seed only
write_csv("fraud_synthetic.csv", ["actual", "flagged_loose", "flagged_strict"],
          rows)
back = read_csv("fraud_synthetic.csv")
assert len(back) == 1000
assert all(r["actual"] in "01" and r["flagged_loose"] in "01"
           and r["flagged_strict"] in "01" for r in back)
assert all(int(r["flagged_strict"]) <= int(r["flagged_loose"]) for r in back)


def counts(col):
    tp = sum(1 for r in back if r["actual"] == "1" and r[col] == "1")
    fn = sum(1 for r in back if r["actual"] == "1" and r[col] == "0")
    fp = sum(1 for r in back if r["actual"] == "0" and r[col] == "1")
    tn = sum(1 for r in back if r["actual"] == "0" and r[col] == "0")
    return tp, fn, fp, tn


assert counts("flagged_loose") == (30, 10, 60, 900)
assert counts("flagged_strict") == (20, 20, 10, 950)
mod = metrics(30, 10, 60, 900)
strict = metrics(20, 20, 10, 950)
show("fraud loose TP30 FN10 FP60 TN900", mod)
show("fraud strict TP20 FN20 FP10 TN950", strict)
assert mod["acc"] == F(93, 100) and mod["prec"] == F(1, 3)
assert mod["rec"] == F(3, 4) and mod["spec"] == F(15, 16)
assert mod["fpr"] == F(1, 16) and mod["bal"] == F(27, 32)
assert mod["f1"] == F(6, 13) and mod["npv"] == F(90, 91)
close(mod["bal"], 0.84375, 1e-12)
close(mod["npv"], 0.9890)
assert strict["acc"] == F(97, 100) and strict["prec"] == F(2, 3)
assert strict["rec"] == F(1, 2) and strict["f1"] == F(4, 7)
close(strict["bal"], 143 / 192, 1e-12)
close(strict["bal"], 0.7448)
for m in (mod, strict):        # F1 is the harmonic mean of prec and rec
    assert m["f1"] == 2 * m["prec"] * m["rec"] / (m["prec"] + m["rec"])

# Majority-class baseline: predict genuine for everyone.
maj_acc, maj_rec, maj_spec = F(960, 1000), F(0, 40), F(960, 960)
maj_bal = (maj_rec + maj_spec) / 2
p(f"majority baseline acc={float(maj_acc):.3f} rec=0 spec=1 "
  f"bal={float(maj_bal):.3f} precision undefined (0 alerts)")
assert maj_bal == F(1, 2) and maj_acc > mod["acc"] and mod["bal"] > maj_bal

# F1 ignores TN: add 9000 genuine, correctly passed.
padded = metrics(30, 10, 60, 9900)
show("padded TN9900", padded)
assert padded["f1"] == mod["f1"] and padded["acc"] == F(993, 1000)
assert padded["prec"] == mod["prec"] and padded["rec"] == mod["rec"]
assert padded["n"] == 10000

# Costs: FN = 20 x FP (stated synthetic ratio); tie at ratio 5.
assert 60 + 20 * 10 == 260 and 10 + 20 * 20 == 410
assert 60 + 5 * 10 == 110 and 10 + 5 * 20 == 110
assert 5 * 60 + 10 == 310 and 5 * 10 + 20 == 70
p("cost FN=20xFP loose=260 strict=410; tie at 5x (110 each); "
  "FP=5xFN loose=310 strict=70")
# Swapped positive class (follow-up): genuine as positive, loose threshold.
swap = metrics(900, 60, 10, 30)
show("swapped positive (genuine) TP900 FN60 FP10 TN30", swap)
close(swap["prec"], 0.9890)
assert swap["rec"] == F(15, 16)

# ------------------------------------------------------------- spam counts
# Adapted IMS2 counts (credits slide only): 3921 emails, 367 spam.
assert 367 + 3554 == 3921 and 209 + 158 == 367 and 1195 + 2726 == 3921
close(367 / 3921, 0.0936)
close(209 / 1195, 0.1749)
close(158 / 2726, 0.0580)
close(1 - 209 / 1195, 0.8251)
p(f"spam prev={367/3921:.4f} plain={209/1195:.4f} html={158/2726:.4f} "
  f"plain not spam={1-209/1195:.4f}")
write_csv("spam_counts.csv", ["format", "spam", "total"],
          [["plain_text", 209, 1195], ["html", 158, 2726]])

# ------------------------------------------------- small delivery example
y = [30, 35, 40, 45, 50, 55, 60, 95]
write_csv("delivery_small_synthetic.csv", ["order", "minutes"],
          list(enumerate(y, 1)))
mean_y, med_y = st.mean(y), st.median(y)
assert mean_y == 51.25 and med_y == 47.5
mse = lambda c: sum((v - c) ** 2 for v in y) / len(y)
mae = lambda c: sum(abs(v - c) for v in y) / len(y)
for c in [40, 45, 47.5, 50, 55, 60]:
    assert mse(mean_y) <= mse(c) + 1e-12 and mae(med_y) <= mae(c) + 1e-12
close(mse(mean_y), 360.9375, 1e-9)
close(math.sqrt(mse(mean_y)), 19.00, 0.005)
close(mae(med_y), 13.75, 1e-12)
close(mae(mean_y), 14.0625, 1e-12)
p(f"small delivery mean={mean_y} median={med_y} "
  f"mean-baseline RMSE={math.sqrt(mse(mean_y)):.4f} "
  f"MAE median={mae(med_y):.2f} MAE mean={mae(mean_y):.4f}")

# RMSE punishes one large miss: same MAE, different RMSE.
e1, e2 = [0, 0, 0, 10], [2.5, 2.5, 2.5, 2.5]
rmse = lambda e: math.sqrt(sum(v * v for v in e) / len(e))
mae_e = lambda e: sum(abs(v) for v in e) / len(e)
assert rmse(e1) == 5.0 and mae_e(e1) == 2.5
assert rmse(e2) == 2.5 and mae_e(e2) == 2.5
p("errors (0,0,0,10): RMSE 5.0 MAE 2.5; (2.5,2.5,2.5,2.5): RMSE 2.5 MAE 2.5")

# ------------------------------------------------ delivery train/test files
# Train: 40 orders, mean exactly 48.0, median 46.5 (constructed pattern).
train = [28, 31, 33, 34, 36, 37, 38, 39, 40, 41, 41, 42, 42, 43, 43, 44,
         44, 45, 46, 46, 47, 47, 48, 48, 49, 50, 50, 51, 52, 53, 54, 55,
         56, 57, 58, 62, 66, 70, 74, 80]
random.Random(123).shuffle(train)
assert len(train) == 40 and st.mean(train) == 48.0
train_med = st.median(train)
p(f"delivery train n=40 mean={st.mean(train):.4f} median={train_med:.4f} "
  f"sd(n-1)={st.stdev(train):.4f} sd(n)={st.pstdev(train):.4f}")
write_csv("delivery_train_synthetic.csv", ["minutes"],
          [[v] for v in train])

# Test: 50 held-out orders. Residual magnitudes are a constructed pattern
# (x5, permuted with signs) so SSEs are exact: baseline 18000, model 9800.
base_mag = [31, 27, 22, 20, 20, 14, 13, 12, 9, 6]
mod_mag = [25, 21, 17, 15, 15, 9, 8, 3, 1, 0]
assert sum(v * v for v in base_mag) * 5 == 18000
assert sum(v * v for v in mod_mag) * 5 == 9800
assert sum(base_mag) * 5 == 870 and sum(mod_mag) * 5 == 570
pairs = []
for block in range(5):
    idx = list(range(10))
    random.Random(1000 + block).shuffle(idx)
    signs = [1, -1, 1, -1, -1, 1, -1, 1, 1, -1]
    random.Random(2000 + block).shuffle(signs)
    for j, i in enumerate(idx):
        dev = signs[j] * base_mag[i]          # actual - train mean
        resid = signs[j] * mod_mag[i]         # actual - predicted
        actual = 48 + dev
        predicted = actual - resid
        pairs.append((actual, predicted))
assert all(a > 0 and pr > 0 for a, pr in pairs)
write_csv("delivery_test_synthetic.csv",
          ["actual_minutes", "predicted_minutes"], pairs)
tback = read_csv("delivery_test_synthetic.csv")
actual = [float(r["actual_minutes"]) for r in tback]
pred = [float(r["predicted_minutes"]) for r in tback]
assert len(actual) == 50
sse_base = sum((a - 48.0) ** 2 for a in actual)
sse_mod = sum((a - pr) ** 2 for a, pr in zip(actual, pred))
sse_med = sum((a - train_med) ** 2 for a in actual)
mae_base = sum(abs(a - 48.0) for a in actual) / 50
mae_mod = sum(abs(a - pr) for a, pr in zip(actual, pred)) / 50
mae_med = sum(abs(a - train_med) for a in actual) / 50
assert sse_base == 18000 and sse_mod == 9800
close(mae_base, 17.4, 1e-12)
close(mae_mod, 11.4, 1e-12)
skill = 1 - sse_mod / sse_base
close(math.sqrt(sse_base / 50), 18.97, 0.005)
assert math.sqrt(sse_mod / 50) == 14.0
close(skill, 0.4556)
resids = [a - pr for a, pr in zip(actual, pred)]
largest = sorted(resids, key=abs, reverse=True)[:3]
p(f"delivery test n=50 SSE base={sse_base:.0f} model={sse_mod:.0f} "
  f"RMSE base={math.sqrt(sse_base/50):.4f} model=14.0000 "
  f"MAE base={mae_base:.4f} model={mae_mod:.4f} skill={skill:.4f}")
p(f"median-baseline SSE={sse_med:.2f} RMSE={math.sqrt(sse_med/50):.4f} "
  f"MAE={mae_med:.4f}; largest |residuals|={largest}")
p(f"test actual mean={st.mean(actual):.4f} sd(n-1)={st.stdev(actual):.4f} "
  f"sd(n)={st.pstdev(actual):.4f}")

# ------------------------------------------------------------- exercises
ex = metrics(45, 5, 50, 900)
show("exercise inbox TP45 FN5 FP50 TN900", ex)
assert ex["acc"] == F(189, 200) and ex["prec"] == F(9, 19)
assert ex["rec"] == F(9, 10) and ex["f1"] == F(18, 29)
assert F(950, 1000) > ex["acc"]
eco = metrics(20, 5, 45, 430)
show("exercise ecology TP20 FN5 FP45 TN430", eco)
assert eco["acc"] == F(9, 10) and eco["prec"] == F(4, 13)
assert eco["rec"] == F(4, 5) and eco["f1"] == F(4, 9)
assert F(475, 500) == F(19, 20)
assert 1 - (420 / 600) ** 2 == 0.51
p("exercise housing skill 1-(420/600)^2=0.5100")

# Method-transfer file: library seat no-show detector, n=800.
# TP56 FN24 FP72 TN648 (positive = no-show).
trows = ([(1, 1)] * 56 + [(1, 0)] * 24 + [(0, 1)] * 72 + [(0, 0)] * 648)
random.Random(777).shuffle(trows)
write_csv("transfer_noshow_synthetic.csv", ["actual", "flagged"], trows)
tb = read_csv("transfer_noshow_synthetic.csv")
assert len(tb) == 800
ttp = sum(1 for r in tb if r["actual"] == "1" and r["flagged"] == "1")
tfn = sum(1 for r in tb if r["actual"] == "1" and r["flagged"] == "0")
tfp = sum(1 for r in tb if r["actual"] == "0" and r["flagged"] == "1")
ttn = sum(1 for r in tb if r["actual"] == "0" and r["flagged"] == "0")
assert (ttp, tfn, tfp, ttn) == (56, 24, 72, 648)
tr = metrics(56, 24, 72, 648)
show("transfer noshow TP56 FN24 FP72 TN648", tr)
assert tr["acc"] == F(704, 800) and tr["prec"] == F(56, 128)
assert tr["rec"] == F(7, 10) and tr["f1"] == F(112, 208)
assert F(720, 800) > tr["acc"]          # majority baseline 90.0% > 88.0%
close(tr["bal"], (0.7 + 648 / 720) / 2, 1e-12)
p(f"transfer majority acc=0.9000 bal={float(tr['bal']):.4f} "
  f"alerts={56+72}")

# ------------------------------------------------------------ figure CSVs
def fig(name, rows):
    write_csv(name, ["x", "y"], rows)


fig("fig_baseline_baseline.csv",
    [(1, 96.0), (2, 50.0), (3, 0.0)])
fig("fig_baseline_model.csv",
    [(1, 93.0), (2, round(100 * float(mod["bal"]), 1)),
     (3, 75.0)])
fig("fig_delivery_small.csv", list(enumerate(y, 1)))
fig("fig_delivery_mean.csv", [(0.6, 51.25), (8.4, 51.25)])
fig("fig_delivery_median.csv", [(0.6, 47.5), (8.4, 47.5)])
fig("fig_spam.csv", [(1, round(100 * 209 / 1195, 1)),
                     (2, round(100 * 158 / 2726, 1))])
fig("fig_conditioning.csv",
    [(1, 75.0), (2, round(100 * float(mod["spec"]), 1)),
     (3, round(100 * float(mod["prec"]), 1)),
     (4, round(100 * float(mod["npv"]), 1))])
fig("fig_threshold_loose.csv", [(75.0, round(100 * float(mod["prec"]), 1))])
fig("fig_threshold_strict.csv", [(50.0, round(100 * float(strict["prec"]), 1))])
fig("fig_cost_loose.csv", [(r, 60 + 10 * r) for r in range(0, 31, 5)])
fig("fig_cost_strict.csv", [(r, 10 + 20 * r) for r in range(0, 31, 5)])
fig("fig_f1pad_accuracy.csv", [(1, 93.0), (2, 99.3)])
fig("fig_f1pad_f1.csv", [(1, round(100 * float(mod["f1"]), 1)),
                         (2, round(100 * float(padded["f1"]), 1))])
fig("fig_errors_a.csv", list(enumerate(e1, 1)))
fig("fig_errors_b.csv", list(enumerate(e2, 1)))
fig("fig_delivery_resid.csv",
    [(i + 1, r) for i, r in enumerate(resids)])
fig("fig_delivery_zero.csv", [(1, 0), (50, 0)])
fig("fig_skill_rmse.csv", [(1, round(math.sqrt(sse_base / 50), 2)),
                           (2, 14.0)])

# ---------------------------------------------------------- figure checks
def figrows(name):
    return [(float(r["x"]), float(r["y"])) for r in read_csv(name)]


bb, bm = figrows("fig_baseline_baseline.csv"), figrows("fig_baseline_model.csv")
check("fig baseline bars", bb == [(1, 96.0), (2, 50.0), (3, 0.0)]
      and bm[0] == (1, 93.0) and bm[2] == (3, 75.0)
      and abs(bm[1][1] - 84.4) < 1e-9,
      "baseline 96.0/50.0/0 vs model 93.0/84.4/75.0")
check("fig delivery small points",
      [v for _, v in figrows("fig_delivery_small.csv")] == y
      and figrows("fig_delivery_mean.csv")[0][1] == 51.25
      and figrows("fig_delivery_median.csv")[0][1] == 47.5,
      "8 points match delivery_small_synthetic.csv; mean/median lines")
sp = figrows("fig_spam.csv")
check("fig spam bars", sp == [(1, 17.5), (2, 5.8)]
      and 209 + 158 == 367 and 1195 + 2726 == 3921,
      "17.5% plain, 5.8% HTML; counts sum to 367/3921")
cond = figrows("fig_conditioning.csv")
check("fig conditioning bars",
      [v for _, v in cond] == [75.0, 93.8, 33.3, 98.9],
      "recall/specificity (column) vs precision/NPV (row)")
check("fig threshold points",
      figrows("fig_threshold_loose.csv") == [(75.0, 33.3)]
      and figrows("fig_threshold_strict.csv") == [(50.0, 66.7)],
      "two operating points only, no curve")
cl, cs = figrows("fig_cost_loose.csv"), figrows("fig_cost_strict.csv")
check("fig cost lines", cl[1] == (5, 110) and cs[1] == (5, 110)
      and cl[4] == (20, 260) and cs[4] == (20, 410),
      "cross at ratio 5 (110 each); at 20x loose 260 < strict 410")
check("fig F1 padding bars",
      figrows("fig_f1pad_accuracy.csv") == [(1, 93.0), (2, 99.3)]
      and figrows("fig_f1pad_f1.csv") == [(1, 46.2), (2, 46.2)],
      "accuracy rises, F1 flat when TN grows")
check("fig error bars",
      [v for _, v in figrows("fig_errors_a.csv")] == e1
      and [v for _, v in figrows("fig_errors_b.csv")] == e2
      and sum(e1) == sum(e2) == 10,
      "same total absolute error 10, different spread")
fr = figrows("fig_delivery_resid.csv")
check("fig delivery residuals",
      len(fr) == 50 and [v for _, v in fr] == resids
      and abs(sum(v * v for _, v in fr) - 9800) < 1e-9,
      "50 points match delivery_test_synthetic.csv; SSE 9800")
check("fig skill RMSE bars",
      figrows("fig_skill_rmse.csv") == [(1, 18.97), (2, 14.0)],
      "baseline 18.97 vs model 14.00 minutes, same 50 test rows")
check("counts reconcile", 30 + 10 + 60 + 900 == 1000
      and 56 + 24 + 72 + 648 == 800,
      "fraud n=1000, transfer n=800")

with open(os.path.join(HERE, "T12_3_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")
p(f"figure checks: {len(checks)} PASS")
print("ALL CHECKS PASSED")
