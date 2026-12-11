# Method transfer: canteen queue model card (checked by running).
# Run from the topic folder: python3 code/transfer_canteen.py
import csv, platform
print("Python", platform.python_version())
with open("data/transfer_canteen_synthetic.csv", newline="") as f:
    rows = list(csv.DictReader(f))
missing = sum(1 for r in rows for v in r.values() if v == "")
print("rows", len(rows), "cols", len(rows[0]), "missing", missing)
for r in rows:
    tp, fp, fn, tn, n = (int(r[k]) for k in ("tp", "fp", "fn", "tn", "n"))
    print(f"{r['scope']} thr {float(r['threshold']):.2f} n {n} "
          f"prev {int(r['positives']) / n:.3f} sens {tp / (tp + fn):.3f} "
          f"prec {tp / (tp + fp):.3f} acc {(tp + tn) / n:.3f} "
          f"cost {fp + 3 * fn}")
print("No AUC or Brier column: write MISSING on the card, do not invent.")
print("No randomness, so no seed is needed.")
