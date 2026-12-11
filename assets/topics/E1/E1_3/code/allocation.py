# Allocation: complete + blocked randomisation (pandas)
import random, sys
import pandas as pd
d = pd.read_csv("data/runners_baseline_synthetic.csv")
print("rows:", len(d), " missing cells:", int(d.isna().sum().sum()))
print("baseline mean %.2f SD %.2f" % (d.baseline_s.mean(),
                                      d.baseline_s.std(ddof=1)))
ids = list(d.runner_id)
shuffled = ids[:]; random.Random(2026).shuffle(shuffled)
drink = sorted(shuffled[:20]); placebo = sorted(shuffled[20:])
print("complete: drink n =", len(drink), drink)
m = d.set_index("runner_id").baseline_s
print("baseline diff drink-placebo: %.2f s"
      % (m[drink].mean() - m[placebo].mean()))
ranked = d.sort_values("baseline_s", kind="mergesort").runner_id.tolist()
fast, slow = ranked[:20], ranked[20:]
rng = random.Random(2026); f, s = fast[:], slow[:]
rng.shuffle(f); rng.shuffle(s)
blocked = sorted(f[:10] + s[:10]); rest = sorted(set(ids) - set(blocked))
print("blocked drink n =", len(blocked), blocked)
print("blocked fast/slow in drink:",
      len(set(blocked) & set(fast)), len(set(blocked) & set(slow)))
print("blocked baseline diff: %.2f s" % (m[blocked].mean() - m[rest].mean()))
print("Python", sys.version.split()[0])
