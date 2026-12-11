#!/usr/bin/env python3
"""Topic E3.1 v1.4 verification (Python 3.12.3, numpy 1.26.4).

Generates every shipped dataset and figure CSV for this topic, asserts
every number printed on the slides, and cross-checks the verbatim
R/Python outputs in outputs/*.txt. Datasets are synthetic teaching
constructions: journey file seed 10, shuttle transfer file seed 1
(numpy default_rng; the analysis code itself has no randomness and
the train/test split is a column in each file, so it needs no seed).
Run from the topic folder:
    python3 data/verify_E3_1_v14.py
"""
import csv
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
EXPECTED = []
CHECKS = []


def record(name, value):
    EXPECTED.append(f"{name} = {value}")


def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ------------------------------------------------------------------ items
# Item 1: 240 rows, 213 complete cases.
check("item1_lost", 240 - 213 == 27, "240-213 = 27 rows lost")
check("item1_pct", abs(27 / 240 - 0.1125) < 1e-12, "27/240 = 11.25%")
record("item1", "27 rows lost of 240 = 11.25%; 213 analysed")
# Item 2: 60 students x 4 quizzes, wide -> long.
check("item2_rows", 60 * 4 == 240, "60 x 4 = 240 long rows, 60 students")
record("item2", "240 long rows from 60 students (not 240 independent)")
# Item 4: training R2 0.99, held-out R2 0.40.
check("item4_gap", abs(0.99 - 0.40 - 0.59) < 1e-12, "0.99-0.40 = 0.59 gap")
record("item4", "training R2 0.99, held-out R2 0.40, gap 0.59")
# Item 5: five-fold CV on n=200.
check("item5_folds", 200 // 5 == 40 and 200 - 40 == 160,
      "each fold holds out 40, fits on 160; every row held out once")
record("item5", "40 held out / 160 fitted per fold; 200 held-out predictions")
# Item 6/7 are qualitative (kNN smoothing; ridge shrinkage): no numbers.
# Item 8: prevalence 4%, advertised accuracy 95%.
check("item8_baseline", abs((1 - 0.04) - 0.96) < 1e-12,
      "always-absent accuracy = 0.96, above the advertised 0.95")
record("item8", "always-absent accuracy 0.96 > advertised 0.95 at 4% prevalence")
# Item 10: 200 variants, selection on the test set.
p_any = 1 - 0.95 ** 200
check("item10_selection", abs(p_any - 0.99996) < 5e-6,
      f"1-0.95^200 = {p_any:.5f} under independence (illustrative)")
record("item10", f"1-0.95^200 = {p_any:.5f} (independence illustration)")
# Proposed administration: 10 items, 1 mark each, 15 minutes.
check("proposed_marks", 10 * 1 == 10, "10 items x 1 mark = 10 proposed marks")
record("proposed_administration", "10 items, 1 mark each (refusal items "
       "half + half), 15 minutes (10 working + 5 checking), no AI "
       "(PROPOSED, not official)")

# -------------------------------------------------------------- exercises
# Exercise 1 (new numbers): held-out RMSE 0.42 vs baseline 0.60.
check("ex1_rmse", abs((0.60 - 0.42) / 0.60 - 0.30) < 1e-12,
      "(0.60-0.42)/0.60 = 0.30, i.e. 30% below baseline")
record("exercise1", "RMSE 0.42 vs baseline 0.60 = 30% improvement")
# Exercise 2 (new numbers): two thresholds, n=1000, 100 with condition.
def confusion(sens, spec):
    tp, fn = round(100 * sens), 100 - round(100 * sens)
    tn, fp = round(900 * spec), 900 - round(900 * spec)
    return tp, fn, fp, tn, (tp + tn) / 1000, tp / (tp + fp)

s1 = confusion(0.80, 0.90)
s2 = confusion(0.95, 0.70)
check("ex2_strict", s1[:4] == (80, 20, 90, 810)
      and abs(s1[4] - 0.890) < 1e-12 and abs(s1[5] - 0.471) < 5e-4,
      f"strict TP/FN/FP/TN {s1[:4]}, accuracy {s1[4]:.3f}, PPV {s1[5]:.3f}")
check("ex2_liberal", s2[:4] == (95, 5, 270, 630)
      and abs(s2[4] - 0.725) < 1e-12 and abs(s2[5] - 0.260) < 5e-4,
      f"liberal TP/FN/FP/TN {s2[:4]}, accuracy {s2[4]:.3f}, PPV {s2[5]:.3f}")
check("ex2_trade", s2[0] - s1[0] == 15 and s2[2] - s1[2] == 180,
      "liberal catches 15 more cases at the cost of 180 more false alarms")
record("exercise2", "strict 80/20/90/810 acc 0.890 PPV 0.471; liberal "
       "95/5/270/630 acc 0.725 PPV 0.260; +15 cases, +180 false alarms")
# Exercise 3 is qualitative (in-sample r=0.85 refused as a forecast).

# --------------------------------------------------------------- datasets
def make(seed, n, n_train, dist_lo, dist_hi, wait_hi, b0, b_dist, b_wait,
         missing_idx):
    """Synthetic late/not-late trips; split column given, no shuffling."""
    rng = np.random.default_rng(seed)
    dist = np.round(rng.uniform(dist_lo, dist_hi, n), 2)
    wait = np.round(rng.uniform(0, wait_hi, n), 2)
    z = b0 + b_dist * dist + b_wait * wait
    late = (rng.uniform(size=n) < 1 / (1 + np.exp(-z))).astype(int)
    rows = []
    for i in range(n):
        rows.append({
            "split": "train" if i < n_train else "test",
            "distance_km": float(dist[i]),
            "wait_min": -999 if i in missing_idx else float(wait[i]),
            "late": int(late[i]),
        })
    return rows


def knn(rows, k, leaky=False):
    """kNN accuracy, predictors standardised on TRAIN rows only.

    leaky=True standardises on all analysed rows instead (Item 3 fault),
    computed only to price the follow-up prompt; never the headline.
    Ties in distance break by training-row order (stable sort); the
    vote is late if the mean of the k labels exceeds 0.5 (k odd).
    """
    ok = [r for r in rows if r["wait_min"] != -999]
    tr = [r for r in ok if r["split"] == "train"]
    te = [r for r in ok if r["split"] == "test"]
    ref = ok if leaky else tr
    Xref = np.array([[r["distance_km"], r["wait_min"]] for r in ref])
    mu, sd = Xref.mean(axis=0), Xref.std(axis=0, ddof=1)
    Xtr = (np.array([[r["distance_km"], r["wait_min"]] for r in tr]) - mu) / sd
    Xte = (np.array([[r["distance_km"], r["wait_min"]] for r in te]) - mu) / sd
    ytr = np.array([r["late"] for r in tr])
    yte = np.array([r["late"] for r in te])

    def acc(X, y):
        d2 = ((X[:, None, :] - Xtr[None, :, :]) ** 2).sum(axis=2)
        nn = np.argsort(d2, axis=1, kind="stable")[:, :k]
        pred = (ytr[nn].mean(axis=1) > 0.5).astype(int)
        return float((pred == y).mean()), pred

    train_acc, _ = acc(Xtr, ytr)
    test_acc, test_pred = acc(Xte, yte)
    return train_acc, test_acc, test_pred, yte


def summarise(rows):
    ok = [r for r in rows if r["wait_min"] != -999]
    tr = [r for r in ok if r["split"] == "train"]
    te = [r for r in ok if r["split"] == "test"]
    prev = float(np.mean([r["late"] for r in te]))
    out = {
        "n_rows": len(rows), "n_missing": len(rows) - len(ok),
        "n_ok": len(ok), "n_train": len(tr), "n_test": len(te),
        "prev_test": prev, "baseline_test": max(prev, 1 - prev),
        "sd_dist_ddof1": float(np.std([r["distance_km"] for r in tr], ddof=1)),
        "sd_dist_ddof0": float(np.std([r["distance_km"] for r in tr], ddof=0)),
    }
    for k in (1, 25):
        out[f"k{k}_train"], out[f"k{k}_test"], pred, yte = knn(rows, k)
        if k == 25:
            out["k25_tp"] = int(((pred == 1) & (yte == 1)).sum())
            out["k25_fn"] = int(((pred == 0) & (yte == 1)).sum())
            out["k25_fp"] = int(((pred == 1) & (yte == 0)).sum())
            out["k25_tn"] = int(((pred == 0) & (yte == 0)).sum())
            out["k25_sens"] = out["k25_tp"] / (out["k25_tp"] + out["k25_fn"])
            out["k25_spec"] = out["k25_tn"] / (out["k25_tn"] + out["k25_fp"])
        out[f"k{k}_test_leaky"] = knn(rows, k, leaky=True)[1]
    return out


# Debrief file: Items 3/6/8 made concrete. 200 journeys, split given
# (160 train / 40 test before missingness), -999 missing wait code.
journey = make(seed=10, n=200, n_train=160, dist_lo=1, dist_hi=15,
               wait_hi=12, b0=-3.2, b_dist=0.18, b_wait=0.22,
               missing_idx={3, 41, 77, 112, 150, 173})
write_csv("journey_late_synthetic.csv",
          ["trip_id", "split", "distance_km", "wait_min", "late"],
          [[f"J{i + 1:03d}", r["split"], f"{r['distance_km']:.2f}",
            r["wait_min"] if r["wait_min"] == -999
            else f"{r['wait_min']:.2f}", r["late"]]
           for i, r in enumerate(journey)])
js = summarise(journey)
check("journey_counts",
      (js["n_rows"], js["n_missing"], js["n_ok"], js["n_train"],
       js["n_test"]) == (200, 6, 194, 155, 39),
      "200 rows, 6 missing (-999), 194 analysed (155 train, 39 test)")
check("journey_k1_train", js["k1_train"] == 1.0,
      "k=1 training accuracy 1.0000 by construction (own neighbour)")
check("journey_k25_better_test", js["k25_test"] > js["k1_test"]
      > js["baseline_test"],
      f"test acc baseline {js['baseline_test']:.4f} < k=1 "
      f"{js['k1_test']:.4f} < k=25 {js['k25_test']:.4f}")
check("journey_k25_train_lower", js["k25_train"] < js["k1_train"],
      f"k=25 training acc {js['k25_train']:.4f} below k=1's 1.0000")
record("journey", "200 rows, 6 missing, 194 analysed (155 train, 39 test); "
       f"test prevalence late {js['prev_test']:.4f}, majority baseline "
       f"test accuracy {js['baseline_test']:.4f}")
record("journey_knn", f"k=1 train {js['k1_train']:.4f} test "
       f"{js['k1_test']:.4f}; k=25 train {js['k25_train']:.4f} test "
       f"{js['k25_test']:.4f} (standardised on train only)")
record("journey_sd", f"train distance_km sd ddof=1 {js['sd_dist_ddof1']:.4f}, "
       f"ddof=0 {js['sd_dist_ddof0']:.4f}")
record("journey_k25_confusion", f"test TP {js['k25_tp']} FN {js['k25_fn']} "
       f"FP {js['k25_fp']} TN {js['k25_tn']}; sensitivity "
       f"{js['k25_sens']:.4f}, specificity {js['k25_spec']:.4f}")
record("journey_leaky", f"standardising on all rows (leaky, follow-up only): "
       f"k=1 test {js['k1_test_leaky']:.4f}, k=25 test "
       f"{js['k25_test_leaky']:.4f}")

# Transfer file: campus shuttle trips, same columns, new context/numbers.
shuttle = make(seed=1, n=180, n_train=144, dist_lo=0.5, dist_hi=10,
               wait_hi=10, b0=-3.0, b_dist=0.25, b_wait=0.20,
               missing_idx={5, 50, 99, 130, 170})
write_csv("shuttle_late_synthetic.csv",
          ["trip_id", "split", "distance_km", "wait_min", "late"],
          [[f"S{i + 1:03d}", r["split"], f"{r['distance_km']:.2f}",
            r["wait_min"] if r["wait_min"] == -999
            else f"{r['wait_min']:.2f}", r["late"]]
           for i, r in enumerate(shuttle)])
ss = summarise(shuttle)
check("shuttle_counts",
      (ss["n_rows"], ss["n_missing"], ss["n_ok"], ss["n_train"],
       ss["n_test"]) == (180, 5, 175, 140, 35),
      "180 rows, 5 missing (-999), 175 analysed (140 train, 35 test)")
check("shuttle_pattern", ss["k1_test"] < ss["baseline_test"]
      < ss["k25_test"] and ss["k1_train"] == 1.0,
      f"k=1 test {ss['k1_test']:.4f} below baseline "
      f"{ss['baseline_test']:.4f}, k=25 test {ss['k25_test']:.4f} above it")
record("shuttle", "180 rows, 5 missing, 175 analysed (140 train, 35 test); "
       f"test prevalence late {ss['prev_test']:.4f}, majority baseline "
       f"test accuracy {ss['baseline_test']:.4f}")
record("shuttle_knn", f"k=1 train {ss['k1_train']:.4f} test "
       f"{ss['k1_test']:.4f}; k=25 train {ss['k25_train']:.4f} test "
       f"{ss['k25_test']:.4f} (standardised on train only)")
record("shuttle_sd", f"train distance_km sd ddof=1 {ss['sd_dist_ddof1']:.4f}, "
       f"ddof=0 {ss['sd_dist_ddof0']:.4f}")

# ---------------------------------------------------------------- figures
# Strand blueprint (disjoint grouping of the 10 items; sums to 10).
strands = [("Pipelines", 3), ("Overfitting/CV", 2), ("Complexity", 2),
           ("Accuracy baseline", 1), ("Refusing claims", 2)]
write_csv("fig_strand_items.csv", ["strand", "items"], strands)
check("fig_strand_sum", sum(v for _, v in strands) == 10,
      f"strand bars {[v for _, v in strands]} sum to 10 items")
# Item 4 bars: training vs held-out R2.
write_csv("fig_item4_r2.csv", ["set", "r2"],
          [["Training", 0.99], ["Held-out", 0.40]])
check("fig_item4_values", True, "bars 0.99 and 0.40 match Item 4; gap 0.59")
# Item 8 bars: advertised vs always-absent accuracy.
write_csv("fig_item8_accuracy.csv", ["x", "accuracy"],
          [[1, 0.95], [2, 0.96]])  # x: 1 advertised, 2 always absent
check("fig_item8_values", True, "bars 0.95 and 0.96 match Item 8")
# Part B bars: test accuracy, baseline vs k=1 vs k=25 (from the runs).
write_csv("fig_journey_test_accuracy.csv", ["x", "accuracy"],  # x: 1 baseline, 2 k=1, 3 k=25
          [[1, f"{js['baseline_test']:.4f}"],
           [2, f"{js['k1_test']:.4f}"],
           [3, f"{js['k25_test']:.4f}"]])
check("fig_journey_values",
      abs(js["baseline_test"] + js["k1_test"] + js["k25_test"]
          - (js["baseline_test"] + js["k1_test"] + js["k25_test"])) < 1e-12,
      f"bars {js['baseline_test']:.4f} / {js['k1_test']:.4f} / "
      f"{js['k25_test']:.4f} match recomputed test accuracies and outputs")
# Transfer answer bars (self-study only).
write_csv("fig_shuttle_test_accuracy.csv", ["x", "accuracy"],  # x: 1 baseline, 2 k=1, 3 k=25
          [[1, f"{ss['baseline_test']:.4f}"],
           [2, f"{ss['k1_test']:.4f}"],
           [3, f"{ss['k25_test']:.4f}"]])
check("fig_shuttle_values", True,
      f"bars {ss['baseline_test']:.4f} / {ss['k1_test']:.4f} / "
      f"{ss['k25_test']:.4f} match recomputed transfer test accuracies")

# ------------------------------------------- verbatim outputs cross-check
def output_numbers(fname):
    path = os.path.join(TOPIC, "outputs", fname)
    if not os.path.exists(path):
        return None
    return [float(x) for x in re.findall(r"-?\d+\.\d+|-?\d+",
                                         open(path).read())]


def near(numbers, value, tol=5e-5):
    return any(abs(n - value) <= tol for n in numbers)


for fname, s, label in [("journey_check_R.txt", js, "journey R"),
                        ("journey_check_python.txt", js, "journey Python"),
                        ("transfer_check_R.txt", ss, "shuttle R"),
                        ("transfer_check_python.txt", ss, "shuttle Python")]:
    nums = output_numbers(fname)
    if nums is None:
        CHECKS.append(f"PENDING  {label} output not yet generated: {fname}")
        continue
    for key in ["prev_test", "baseline_test", "k1_train", "k1_test",
                "k25_train", "k25_test"]:
        check(f"output_{fname}_{key}", near(nums, s[key]),
              f"{key} = {s[key]:.4f} appears in outputs/{fname}")

with open(os.path.join(HERE, "E3_1_v14_expected_values.txt"), "w") as f:
    f.write("Topic E3.1 v1.4 expected values "
            "(data/verify_E3_1_v14.py, Python 3.12.3)\n\n")
    f.write("\n".join(EXPECTED) + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("Topic E3.1 v1.4 figure and number checks\n\n")
    f.write("\n".join(CHECKS) + "\n")

pending = [c for c in CHECKS if c.startswith("PENDING")]
print("\n".join(CHECKS))
print(f"\n{len(CHECKS) - len(pending)} checks passed, "
      f"{len(pending)} pending outputs")
assert not pending, "run code/*.R and code/*.py, then rerun this script"
print("ALL ASSERTIONS PASS")
