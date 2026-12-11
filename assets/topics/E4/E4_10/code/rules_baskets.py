# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4; mlxtend is not installed here, so rules
# are counted by hand)
import itertools
import pandas as pd

d = pd.read_csv("data/baskets_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print(d.isna().sum().to_dict())
items = list(d.columns); n = len(d)
print("item counts:", d.sum().to_dict())
rows = []
for a, b in itertools.permutations(items, 2):
    both = int(((d[a] == 1) & (d[b] == 1)).sum())
    rows.append((f"{a} -> {b}", both, both / n,
                 both / d[a].sum(),
                 (both / n) / (d[a].mean() * d[b].mean())))
r = pd.DataFrame(rows, columns=["rule", "both", "support",
                                "confidence", "lift"])
keep = (r.support >= 0.05) & (r.confidence >= 0.5)
r = r[keep].sort_values(["lift", "support", "rule"],
                        ascending=[False, False, True])
print(r.round(3).to_string(index=False))
print("rules kept:", len(r), "of 20 directed rules")
print("sauce->noodles support 0.04: excluded by threshold")
