# Follow-ups: AI-generated code, checked by running.
import numpy as np, pandas as pd
d = pd.read_csv("data/study_hours_synthetic.csv")
x, y = d["study_hours"], d["quiz_score"]
b, a = np.polyfit(x, y, 1)
print(f"Follow-up 1: fitted at x = 20 is {a + 20*b:.4f} marks")
print("  x range is 1 to 12 and the ceiling is 100 marks,")
print("  so this extrapolation must not be reported.")
b2, a2 = np.polyfit(x.iloc[:-1], y.iloc[:-1], 1)
print(f"Follow-up 2: without student 12, a = {a2:.4f}, "
      f"b = {b2:.4f}")
print(f"  slope moves {b:.4f} -> {b2:.4f} marks per hour.")
r = y - (a + b * x)
print("Follow-up 3: residual signs:",
      "".join("+" if v > 0 else "-" for v in r))
print(f"  mean |residual| halves: "
      f"{r.iloc[:6].abs().mean():.4f} / "
      f"{r.iloc[6:].abs().mean():.4f} marks")
