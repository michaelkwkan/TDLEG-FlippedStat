# AI-generated code, checked by running (Python 3, standard library + pandas).
# Run from the topic folder: python3 code/counting_teams.py
import itertools
import math
import platform

import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/t5_4_society_synthetic.csv")
print("rows:", len(d), "missing senior:", int(d["senior"].isna().sum()))
n = len(d)
seniors = int((d["senior"] == 1).sum())
others = n - seniors
total = math.comb(n, 3)
none = math.comb(others, 3)
at_least_one = total - none
print("members:", n, "seniors:", seniors, "non-seniors:", others)
print("unordered teams total:", total)
print("teams with no senior:", none)
print("teams with at least one senior:", at_least_one)
print(f"P(at least one senior) = {at_least_one} / {total} "
      f"= {at_least_one / total:.4f}")
# Enumeration cross-check: combinations() is unordered by construction.
teams = list(itertools.combinations(d.index, 3))
enum_none = sum(d.loc[list(t), "senior"].sum() == 0 for t in teams)
print("enumeration check: teams =", len(teams),
      "no-senior teams =", int(enum_none))
print("ordered triples (for contrast):", math.perm(n, 3))
