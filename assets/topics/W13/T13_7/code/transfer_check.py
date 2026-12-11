# Transfer exploration, same discipline.
import numpy as np
import pandas as pd

d = pd.read_csv("data/transfer_workshop_synthetic.csv")
print("rows", len(d), "cols", d.shape[1])
print("missing per column:")
print(d.isna().sum().to_string())
cc = d.notna().all(axis=1)
print("complete cases", int(cc.sum()), "of", len(d))
lo = d.baseline < 52
for name, m in [("baseline<52", lo), ("baseline>=52", ~lo)]:
    miss = int(d.practice[m].isna().sum())
    print(f"practice missing, {name}: {miss} of {int(m.sum())} "
          f"= {100 * miss / m.sum():.1f}%")
for name in ["baseline", "practice", "quiz"]:
    v = d[name].dropna()
    print(f"{name}: n={len(v)} mean={v.mean():.2f} "
          f"median={v.median():.2f} sd={v.std(ddof=1):.2f} "
          f"Q1={v.quantile(0.25):.2f} Q3={v.quantile(0.75):.2f}")
print(f"mean quiz, complete cases: {d.quiz[cc].mean():.2f} "
      f"observed: {d.quiz.mean():.2f}")
v = d.quiz.dropna()
q1, q3 = v.quantile(0.25), v.quantile(0.75)
iqr = q3 - q1
lf, hf = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"quiz fences {lf:.2f} {hf:.2f} "
      f"flagged {int(((v < lf) | (v > hf)).sum())} of {len(v)}")
c = d[cc]
print(f"r(practice,quiz) cc: {c.practice.corr(c.quiz):.3f} "
      f"r(baseline,quiz) cc: {c.baseline.corr(c.quiz):.3f}")
for t in [0, 1]:
    w = c.quiz[c.attended == t]
    print(f"attended {t} n {len(w)} mean {w.mean():.2f} "
          f"sd {w.std(ddof=1):.2f}")
