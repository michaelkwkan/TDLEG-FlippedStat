"""Deterministically build design_population_synthetic.csv (Topic 2.3, v1.4).

400 synthetic students. Preparation is the confounder: strong students
self-choose the app far more often. The app's true effect is harmful in
both preparation groups (pass_if_app < pass_if_no_app in aggregate), yet
the observational comparison favours the app (Simpson reversal).
Counts (both / pass-only-without-app / neither):
  strong, chose app  (150): 126 / 9 / 15   observed pass 126/150 = 84%
  strong, no app     ( 50):  42 / 3 /  5   observed pass  45/50  = 90%
  weak,   chose app  ( 50):  10 / 5 / 35   observed pass  10/50  = 20%
  weak,   no app     (150):  30 /15 /105   observed pass  45/150 = 30%
True effect: mean(pass_if_app - pass_if_no_app) = 208/400 - 240/400 = -8 pp.
"""
import csv, random
rows = []
groups = [("strong",1,126,9,15),("strong",0,42,3,5),
          ("weak",1,10,5,35),("weak",0,30,15,105)]
for prep, chose, both, only_no, neither in groups:
    for pa, pn, k in [(1,1,both),(0,1,only_no),(0,0,neither)]:
        for _ in range(k):
            rows.append([prep, chose, pa, pn, pa if chose else pn])
assert len(rows) == 400
random.Random(20261210).shuffle(rows)
with open("data/design_population_synthetic.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow(["student_id","preparation","app_selfchosen","pass_if_app",
                "pass_if_no_app","observed_pass","prior_score"])
    for i,r in enumerate(rows,1):
        base = 80 if r[0]=="strong" else 55
        prior = -99 if i % 50 == 0 else base + ((i*7) % 11) - 5
        w.writerow([i]+r+[prior])
print("wrote 400 rows")
