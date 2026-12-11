# AI-generated code, checked by running (Python 3.12.3, standard library).
import csv, math, statistics as st
def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))
counts = read("data/postcheck_counts_synthetic.csv")
inputs = {r["quantity"]: float(r["value"])
          for r in read("data/postcheck_inputs_synthetic.csv")}
seeds = [float(r["accuracy"])
         for r in read("data/seed_accuracies_synthetic.csv")]
miss = [sum(r[c] == "" for r in counts) for c in counts[0]]
print(f"counts rows/cols: {len(counts)} {len(counts[0])} "
      f"missing per column: {' '.join(map(str, miss))}")
print(f"Item 1 always-no baseline = {1 - inputs['item1_prevalence']:.3f} "
      f"(model {inputs['item1_model_accuracy']:.3f})")
r = {k: int(counts[0][k]) for k in ("tp", "fp", "fn", "tn")}
print(f"Item 2 sensitivity = {r['tp']}/{r['tp'] + r['fn']} = "
      f"{r['tp'] / (r['tp'] + r['fn']):.3f}; precision = "
      f"{r['tp']}/{r['tp'] + r['fp']} = {r['tp'] / (r['tp'] + r['fp']):.3f}")
print(f"Item 3 theory threshold = 1/(1+4) = "
      f"{1 / (1 + inputs['item3_cost_ratio_fn_to_fp']):.3f}")
p, n = inputs["item5_proportion"], inputs["item5_sample_size"]
print(f"Item 5 standard error = sqrt(0.5*0.5/400) = {math.sqrt(p*(1-p)/n):.3f}")
g = [inputs["item6_group1_rows"], inputs["item6_group2_rows"]]
rate = [inputs["item6_group1_rate"], inputs["item6_group2_rate"]]
print(f"Item 6 weighted rate = {sum(a*b for a, b in zip(g, rate))/sum(g):.3f}; "
      f"unweighted mean = {st.mean(rate):.3f}")
cost = [int(c["fp"]) + 2 * int(c["fn"]) for c in counts[1:]]
print(f"Item 7 costs: A = {cost[0]}, B = {cost[1]} (A cheaper)")
print(f"Item 8 seeds: mean {st.mean(seeds):.4f}, range {min(seeds):.3f} "
      f"to {max(seeds):.3f}, sd (sample) {st.stdev(seeds):.4f}, "
      f"sd (population) {st.pstdev(seeds):.4f}")
print(f"Item 8 median {st.median(seeds):.4f}, Q3 (exclusive) "
      f"{st.quantiles(seeds, n=4, method='exclusive')[2]:.5f}")
