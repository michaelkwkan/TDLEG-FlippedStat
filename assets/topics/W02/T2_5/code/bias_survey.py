# AI-generated code, checked by running. Topic 2.5 bias in a synthetic survey.
# Run from this topic folder: python3 code/bias_survey.py
import platform
import numpy as np
import pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/survey_frame_synthetic.csv")  # synthetic teaching data
print("rows in file (invited):", len(d))
print("missing support (-99):", int((d["support"] == -99).sum()))
r = d[d["responded"] == 1]                          # respondents only
print("respondents:", len(r))
# Response rates and composition: frame versus respondents
for g in ["hall", "commuter"]:
    sub = d[d["residence"] == g]
    print(f"response rate {g:<8} {sub['responded'].sum()}/{len(sub)}"
          f" = {sub['responded'].mean():.3f}")
print(f"hall share of frame: {(d['residence'] == 'hall').mean():.3f}")
print(f"hall share of respondents: {(r['residence'] == 'hall').mean():.3f}")
# Support is wording-specific: frame-weight within each arm, never pooled
print(f"support, respondents pooled (descriptive): {r['support'].sum()}/{len(r)}"
      f" = {r['support'].mean():.3f}")
for w in ["A", "B"]:  # post-stratify by residence within wording arm
    ph = r.loc[(r["residence"] == "hall") & (r["wording"] == w), "support"].mean()
    pc = r.loc[(r["residence"] == "commuter") & (r["wording"] == w), "support"].mean()
    print(f"wording {w} hall {ph:.3f} commuter {pc:.3f} "
          f"frame-weighted {0.4 * ph + 0.6 * pc:.3f}")  # A: 0.680, B: 0.480
# Wording experiment among respondents; check response by wording first
for w in ["A", "B"]:
    print(f"response rate wording {w}:"
          f" {d.loc[d['wording'] == w, 'responded'].mean():.3f}")
ra, rb = r[r["wording"] == "A"], r[r["wording"] == "B"]
pa, pb, na, nb = ra["support"].mean(), rb["support"].mean(), len(ra), len(rb)
print(f"support wording A {ra['support'].sum()}/{na} = {pa:.3f}"
      f"  B {rb['support'].sum()}/{nb} = {pb:.3f}")
se = np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)  # unpooled Wald SE
print(f"difference A-B: {pa - pb:.3f}  unpooled Wald SE: {se:.4f}")
print(f"95% unpooled Wald CI: ({(pa-pb)-1.96*se:.3f}, {(pa-pb)+1.96*se:.3f})")
# Assumption check: every wording-by-support cell count (normal approx.)
tab = pd.crosstab(r["wording"], r["support"])
print(tab.to_string())
print("min cell count:", int(tab.to_numpy().min()))
