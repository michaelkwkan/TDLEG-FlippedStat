# Model-card metrics from confusion counts (AI-generated code, checked
# by running). Standard library only. Run from the topic folder:
#   python3 code/model_card_metrics.py
import csv, platform
print("Python", platform.python_version())
with open("data/metrics_synthetic.csv", newline="") as f:
    rows = list(csv.DictReader(f))
missing = sum(1 for r in rows for v in r.values() if v == "")
print("rows", len(rows), "cols", len(rows[0]), "missing", missing)
for r in rows:
    tp, fp, fn, tn, n = (int(r[k]) for k in ("tp", "fp", "fn", "tn", "n"))
    sens = tp / (tp + fn); prec = tp / (tp + fp)
    acc = (tp + tn) / n;   cost = fp + 2 * fn
    print(f"{r['scope']} {r['model']} thr {float(r['threshold']):.2f} "
          f"n {n} prev {int(r['positives']) / n:.3f} sens {sens:.3f} "
          f"prec {prec:.3f} acc {acc:.3f} cost {cost}")
    assert abs(acc - float(r["accuracy"])) < 5e-4
    assert cost == int(r["cost_fp_plus_2fn"])
r35 = [r for r in rows if r["scope"] == "overall"
       and r["model"] == "logistic" and float(r["threshold"]) == 0.35][0]
flag = (int(r35["tp"]) + int(r35["fp"])) / int(r35["n"])
print(f"flag rate at 0.35: {flag:.3f} of {r35['n']} departures")
print(f"majority baseline accuracy: {1 - 110 / 301:.3f} (never flags)")
print("AUC and Brier are file values only: counts cannot recompute them.")
print("No randomness, so no seed is needed.")
