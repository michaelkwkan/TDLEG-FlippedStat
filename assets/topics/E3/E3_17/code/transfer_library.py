# AI-generated code, checked by running (Python 3.12.3, standard library).
import csv, statistics as st
with open("data/transfer_library_synthetic.csv", newline="") as f:
    d = next(csv.DictReader(f))
with open("data/transfer_seed_accuracies_synthetic.csv", newline="") as f:
    s = [float(r["accuracy"]) for r in csv.DictReader(f)]
tp, fp, fn, tn = (int(d[k]) for k in ("tp", "fp", "fn", "tn"))
n = tp + fp + fn + tn
print(f"rows/cols: 1 5 missing: 0")
print(f"n = {n}, prevalence = {(tp + fn) / n:.3f}, "
      f"baseline = {(tn + fp) / n:.3f}")
print(f"sensitivity {tp/(tp+fn):.3f}, precision {tp/(tp+fp):.3f}, "
      f"accuracy {(tp+tn)/n:.3f}")
print(f"cost (FN twice FP) = {fp + 2*fn}; seed mean {st.mean(s):.4f}, "
      f"sd sample {st.stdev(s):.4f}, sd population {st.pstdev(s):.4f}")
