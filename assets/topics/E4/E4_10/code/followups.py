# AI-generated code, checked by running
# (Python 3.12.3, pandas 2.1.4)
import pandas as pd

d = pd.read_csv("data/baskets_synthetic.csv")
def rule(a, b, d):
    both = int(((d[a] == 1) & (d[b] == 1)).sum())
    return {"both": both, "support": round(both / len(d), 3),
            "confidence": round(both / d[a].sum(), 3),
            "lift": round((both / len(d)) /
                          (d[a].mean() * d[b].mean()), 3)}
print("F1 sauce->noodles at support >= 0.04:")
print(rule("xo_sauce", "instant_noodles", d))
print("F2 bun->noodles vs noodle base rate:")
print(rule("pineapple_bun", "instant_noodles", d))
print("noodle base rate:", d.instant_noodles.mean())
print("F3 tea->bun by time half (rows 1-100, 101-200):")
print(rule("milk_tea", "pineapple_bun", d.iloc[:100]))
print(rule("milk_tea", "pineapple_bun", d.iloc[100:]))
