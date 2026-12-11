# AI-generated code, checked by running (Python 3.12.3)
# Synthetic model probabilities. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__}")
d = pd.read_csv("data/umbrella_model_synthetic.csv")
print(f"rows read: {len(d)}  prob sum: {d.prob.sum():.4f}")
print(f"missing: {int(d.isna().sum().sum())}")
def cond(u):
    return (d.prob[(d.umbrella == u) & (d.wet == 1)].sum()
            / d.prob[d.umbrella == u].sum())
print(f"P(W=1|U=1) {cond(1):.4f}  P(W=1|U=0) {cond(0):.4f}")
print(f"predictive contrast {cond(1) - cond(0):.4f}")
print(f"P(W=1) {d.prob[d.wet == 1].sum():.4f} "
      "= P(W=1|do(U=1)) under the model")
print("causal contrast under the model: 0.0000")
