# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4).
# Follow-ups: sd denominator, recode counts, wide-to-long reshape.
import numpy as np
import pandas as pd

raw = pd.read_csv("data/mtr_commute_synthetic.csv")
dedup = raw.drop_duplicates()
dedup = dedup.assign(mode=dedup["mode"].str.lower())
clean = dedup[dedup["journey_min"].notna()
              & (dedup["journey_min"] > 0)]
print("pandas std (ddof=1, divides by n-1):")
print(clean.groupby("mode")["journey_min"].std())
print("numpy std default (ddof=0, divides by n):")
print(clean.groupby("mode")["journey_min"].apply(np.std))
print("direct vs interchange:")
print(np.where(clean["transfers"] == 0, "direct",
               "interchange").tolist().count("direct"),
      "direct,",
      np.where(clean["transfers"] > 0, "interchange",
               "direct").tolist().count("interchange"),
      "interchange")
print("mean skipping NaN by default:",
      pd.Series([30.0, 40.0, np.nan]).mean())
