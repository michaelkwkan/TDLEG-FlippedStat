# Transfer cohort check (pandas, numpy; no randomness)
import numpy as np
import pandas as pd
bins = pd.read_csv("data/transfer_bins_synthetic.csv")
print(f"bin rows: {len(bins)}")
print("missing per column:", bins.isna().sum().tolist())
assert (bins["correct"] <= bins["n"]).all()
N = bins["n"].sum(); K = bins["correct"].sum()
acc = K / N
mc = (bins["bin_centre"] * bins["n"]).sum() / N
brier = (bins["correct"] * (bins["bin_centre"] - 1) ** 2
         + (bins["n"] - bins["correct"])
         * bins["bin_centre"] ** 2).sum() / N
print(f"cohort N={N} correct={K} accuracy={acc:.4f}")
print(f"mean confidence={mc:.4f} gap={mc-acc:+.4f} "
      f"Brier={brier:.4f}")
top = bins.loc[bins["bin_centre"].idxmax()]
p_top = top["correct"] / top["n"]
se_top = np.sqrt(p_top * (1 - p_top) / top["n"])  # Wald SE
print(f"top bin {top['correct']}/{top['n']} = {p_top:.4f}, "
      f"Wald SE = {se_top:.4f}")
