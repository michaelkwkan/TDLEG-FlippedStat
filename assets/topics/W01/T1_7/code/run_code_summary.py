# AI-generated code, checked by running. Run from the topic folder.
import platform, random
import pandas as pd
print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/w01_quiz_synthetic.csv")
print(list(d.columns))          # check column names first
s = d.quiz_score
print("rows read:", len(d), "blanks:", int(s.isna().sum()),
      "used:", int(s.count()))  # counts before any result
print("mean:", s.mean())        # pandas skips blanks by default
print("median:", s.median())
print("std (ddof=1):", s.std())
rng = random.Random(42)         # seed only because draws follow
print("random seed 42:", [round(rng.random(), 4) for _ in range(5)])
