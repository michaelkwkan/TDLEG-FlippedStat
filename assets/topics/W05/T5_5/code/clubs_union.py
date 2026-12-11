# AI-generated code, checked by running (Python 3.12.3). Run from topic folder.
import pandas as pd

clubs = pd.read_csv("data/clubs_synthetic.csv", na_values=[-99])
print("rows read:", len(clubs))
print("missing values:", int(clubs.isna().sum().sum()))
n = len(clubs)
single = [int(clubs[c].sum()) for c in ["club_a", "club_b", "club_c"]]
pair = [int((clubs[a] & clubs[b]).sum()) for a, b in
        [("club_a", "club_b"), ("club_a", "club_c"), ("club_b", "club_c")]]
triple = int((clubs.club_a & clubs.club_b & clubs.club_c).sum())
union = sum(single) - sum(pair) + triple
direct = int((clubs.club_a | clubs.club_b | clubs.club_c).sum())
print("single counts:", single)
print("pairwise counts:", pair, "triple:", triple)
print("union (inclusion-exclusion):", union)
print("union (direct row count):", direct)
print("P(at least one club):", union / n)
print("P(no club):", 1 - union / n)
print("naive sum of singles / n:", sum(single) / n)
print("union bounds: lower", max(single) / n,
      "upper", min(1, sum(single) / n))
