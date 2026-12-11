#!/usr/bin/env python3
"""Topic E4.7 k-means: generate shipped CSVs + figure CSVs, assert every
slide number. Run from the topic folder: python3 data/verify_E4_7.py
All data are synthetic teaching constructions invented for this topic."""
import csv, itertools, math, os
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
FIG = os.path.join(TOPIC, "figures"); os.makedirs(FIG, exist_ok=True)
checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); assert cond, name
def close(a, b, tol=5e-4): return abs(a - b) <= tol

# --- shipped datasets (synthetic, invented rows) ---
students = [(4,6.0),(5,6.5),(6,5.5),(5,7.0),(10,7.0),(11,7.5),(12,6.5),
            (10,8.0),(18,8.0),(19,8.5),(20,7.5),(17,9.0)]
flats = [(12000,320),(13500,350),(12800,300),(14200,380),(11800,340),
         (21000,550),(22500,600),(19800,520),(23500,640),(20500,580),
         (38000,950),(41000,1050),(36500,900),(43000,1100),(39500,980)]
def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
write_csv(os.path.join(HERE, "students_synthetic.csv"),
          ["student_id","study_h","sleep_h"],
          [(i+1, s, f"{t:.1f}") for i, (s, t) in enumerate(students)])
write_csv(os.path.join(HERE, "flats_synthetic.csv"),
          ["flat_id","rent_hkd","area_sqft"],
          [(i+1, r, a) for i, (r, a) in enumerate(flats)])

x = np.array(students, float); f = np.array(flats, float)

# --- six-student Lloyd example: D changes sides (verified content) ---
six = {"A":(4,6.0),"B":(5,6.5),"C":(10,7.0),"D":(11,7.5),"E":(18,8.0),"F":(19,8.5)}
def dist(p, q): return math.hypot(p[0]-q[0], p[1]-q[1])
chk("C nearer A sqrt37", close(dist(six["C"], six["A"]), math.sqrt(37), 1e-9))
chk("C to E sqrt65", close(dist(six["C"], six["E"]), math.sqrt(65), 1e-9))
chk("D to E sqrt49.25", close(dist(six["D"], six["E"]), math.sqrt(49.25), 1e-9))
chk("D to A sqrt51.25", close(dist(six["D"], six["A"]), math.sqrt(51.25), 1e-9))
chk("D first joins E side", dist(six["D"], six["E"]) < dist(six["D"], six["A"]))
c1 = np.mean([six[k] for k in "ABC"], axis=0); c2 = np.mean([six[k] for k in "DEF"], axis=0)
chk("centres after update 1", close(c1[0], 19/3, 1e-9) and close(c1[1], 6.5) and close(c2[0], 16) and close(c2[1], 8.0))
chk("D changes sides", dist(six["D"], tuple(c1)) < dist(six["D"], tuple(c2)))
c1 = np.mean([six[k] for k in "ABCD"], axis=0); c2 = np.mean([six[k] for k in "EF"], axis=0)
chk("final centres", tuple(c1) == (7.5, 6.75) and tuple(c2) == (18.5, 8.25))
wcss6 = sum(dist(six[k], tuple(c1))**2 for k in "ABCD") + sum(dist(six[k], tuple(c2))**2 for k in "EF")
chk("six-student WCSS 38.875", close(wcss6, 38.875, 1e-9))

# --- twelve students: scales, elbow (global optimum checked by brute force
#     over set partitions for k<=3 and by 500-start k-means for k=4..6) ---
chk("study sd sample 5.85", close(x[:,0].std(ddof=1), 5.8536))
chk("sleep sd sample 1.03", close(x[:,1].std(ddof=1), 1.0335))
z1 = (x[0] - x.mean(0)) / x.std(0, ddof=1)
chk("z of student 1", close(z1[0], -1.2670) and close(z1[1], -1.2094))
def wcss_of(labels, pts):
    return sum(((pts[labels == c] - pts[labels == c].mean(0))**2).sum()
               for c in set(labels))
def brute(k, pts):
    n = len(pts); N = 1 << n
    sub = [0.0] * N  # within-SS of each subset, from subset sums
    for mask in range(1, N):
        idx = [i for i in range(n) if mask >> i & 1]
        sub[mask] = float(((pts[idx] - pts[idx].mean(0))**2).sum())
    full = N - 1
    if k == 2:
        return min(sub[m] + sub[full ^ m] for m in range(N)
                   if m & 1 and m != full)
    best = math.inf
    for a in range(N):
        if not a & 1 or a == full: continue
        rest = full ^ a
        low = rest & -rest
        b = rest
        while b:
            if b & low and b != rest:
                best = min(best, sub[a] + sub[b] + sub[rest ^ b])
            b = (b - 1) & rest
    return best
elbow = {}
for k in range(1, 7):
    km = KMeans(n_clusters=k, n_init=500, random_state=20261210).fit(x)
    elbow[k] = km.inertia_
expected_elbow = {1:388.667, 2:81.625, 3:13.500, 4:9.250, 5:6.417, 6:4.333}
for k, v in expected_elbow.items():
    chk(f"elbow k={k} {v}", close(elbow[k], v, 1e-3))
chk("brute-force global k=2", close(brute(2, x), elbow[2], 1e-6))
chk("brute-force global k=3", close(brute(3, x), elbow[3], 1e-6))
chk("gain 2->3 is 68.125", close(elbow[2]-elbow[3], 68.125, 1e-6))
chk("gain 3->4 is 4.250", close(elbow[3]-elbow[4], 4.250, 1e-6))
chk("exercise gains", close(elbow[1]-elbow[2], 307.042, 1e-3) and close(elbow[4]-elbow[5], 2.833, 1e-3))
km3 = KMeans(n_clusters=3, n_init=50, random_state=20261210).fit(x)
order = np.argsort(km3.cluster_centers_[:,0])
centres = km3.cluster_centers_[order]
chk("k=3 sizes 4 4 4", [int((km3.labels_ == i).sum()) for i in order] == [4,4,4])
chk("k=3 centres", np.allclose(centres, [[5,6.25],[10.75,7.25],[18.5,8.25]]))
# standardised sensitivity: sample-sd (R scale) vs population-sd (StandardScaler)
for name, z, want in [("sample", (x-x.mean(0))/x.std(0, ddof=1), 3.80),
                      ("pop", StandardScaler().fit_transform(x), 4.14)]:
    km = KMeans(n_clusters=3, n_init=50, random_state=20261210).fit(z)
    chk(f"standardised WCSS {name} {want}", close(km.inertia_, want, 5e-3))
    chk(f"standardised sizes {name}", sorted(np.bincount(km.labels_)) == [4,4,4])
chk("ratio 12/11", close(4.1402/3.7952, 12/11, 1e-3))
km4 = KMeans(n_clusters=4, n_init=50, random_state=20261210).fit(x)
o4 = np.argsort(km4.cluster_centers_[:,0])
chk("k=4 sizes 4 4 2 2", [int((km4.labels_ == i).sum()) for i in o4] == [4,4,2,2])
chk("k=4 WCSS 9.25", close(km4.inertia_, 9.25, 1e-6))
# single random start can fail badly (follow-up): sklearn init='random'
vals = [KMeans(n_clusters=3, n_init=1, init="random", random_state=s).fit(x).inertia_
        for s in range(20)]
chk("single random start sometimes >70", max(vals) > 70 and close(min(vals), 13.5, 1e-6))

# --- household scaling flip ---
A, B, C = (20000,2), (21000,5), (30000,2)
chk("raw d(A,B) ~1000.00", close(dist(A,B), math.sqrt(1000**2+3**2), 1e-9))
chk("raw d(A,C) 10000", dist(A,C) == 10000)
chk("std d(A,B) 2.01", close(math.hypot(0.2, 2.0), 2.01, 5e-3))
chk("std d(A,C) 2.00", math.hypot(2.0, 0) == 2.0)
# rectangle trap
rect = np.array([(0,0),(0,2),(3,0),(3,2)], float)
chk("rectangle vertical WCSS 4", close(wcss_of(np.array([0,0,1,1]), rect), 4))
chk("rectangle horizontal WCSS 9", close(wcss_of(np.array([0,1,0,1]), rect), 9))
# exercises
chk("1-D exercise WCSS 1.0", close(wcss_of(np.array([0,0,1,1]),
    np.array([[0.],[1.],[10.],[11.]])), 1.0))
chk("rent z exercise", (30000-25000)/5000 == 1)

# --- transfer flats: standardise, k=3, sd convention changes WCSS only ---
chk("flats rent mean/sd", close(f[:,0].mean(), 24640) and close(f[:,0].std(ddof=1), 11656.75, 0.01))
chk("flats area mean/sd", close(f[:,1].mean(), 637.33, 0.01) and close(f[:,1].std(ddof=1), 286.14, 0.01))
for name, z, want in [("sample", (f-f.mean(0))/f.std(0, ddof=1), 0.7441),
                      ("pop", StandardScaler().fit_transform(f), 0.7972)]:
    km = KMeans(n_clusters=3, n_init=50, random_state=20261210).fit(z)
    o = np.argsort(km.cluster_centers_[:,0])
    chk(f"flats WCSS {name}", close(km.inertia_, want, 5e-4))
    chk(f"flats sizes {name}", [int((km.labels_ == i).sum()) for i in o] == [5,5,5])
    orig = np.array([f[km.labels_ == i].mean(0) for i in o])
    chk(f"flats centres {name}", np.allclose(orig, [[12860,338],[21460,578],[39600,996]]))
chk("flats ratio 15/14", close(0.7972/0.7441, 15/14, 1e-3))

# --- figure CSVs (plotted with \addplot table; no hand-typed coordinates) ---
lab = np.empty(12, int)
for new, old in enumerate(order): lab[km3.labels_ == old] = new + 1
for c in (1, 2, 3):
    write_csv(os.path.join(FIG, f"students_cluster{c}.csv"), ["study_h","sleep_h"],
              [(int(x[i,0]), f"{x[i,1]:.1f}") for i in range(12) if lab[i] == c])
write_csv(os.path.join(FIG, "students_centres.csv"), ["study_h","sleep_h"],
          [(f"{a:.2f}", f"{b:.2f}") for a, b in centres])
write_csv(os.path.join(FIG, "elbow.csv"), ["k","wcss"],
          [(k, f"{elbow[k]:.3f}") for k in range(1, 7)])
write_csv(os.path.join(FIG, "six_students.csv"), ["study_h","sleep_h","label"],
          [(six[k][0], six[k][1], k) for k in "ABCDEF"])
write_csv(os.path.join(FIG, "six_centres_path.csv"), ["study_h","sleep_h"],
          [(4,6.0),(19/3,6.5),(7.5,6.75),(18,8.0),(16,8.0),(18.5,8.25)])
write_csv(os.path.join(FIG, "rectangle.csv"), ["x","y"],
          [(int(a), int(b)) for a, b in rect])
write_csv(os.path.join(FIG, "households_std.csv"), ["z_income","z_size","label"],
          [(0,0,"A"),(0.2,2.0,"B"),(2.0,0,"C")])
# figure checks: plotted points match shipped data; elbow matches outputs
chk("figure scatter points = shipped rows",
    sorted(map(tuple, x.tolist())) == sorted(students))
chk("figure elbow k=3 = 13.500", close(elbow[3], 13.5, 1e-6))

with open(os.path.join(HERE, "E4_7_expected_values.txt"), "w") as fh:
    fh.write("Topic E4.7 expected values (asserted by data/verify_E4_7.py)\n")
    fh.write(f"six-student WCSS {wcss6:.3f}; D changes sides\n")
    fh.write("elbow WCSS " + " ".join(f"k={k}:{elbow[k]:.3f}" for k in elbow) + "\n")
    fh.write("k=3 centres (5,6.25) (10.75,7.25) (18.5,8.25); sizes 4 4 4\n")
    fh.write("standardised WCSS sample-sd 3.80, population-sd 4.14 (ratio 12/11)\n")
    fh.write("flats transfer WCSS sample-sd 0.7441, population-sd 0.7972 (ratio 15/14)\n")
    fh.write("flats centres (12860,338) (21460,578) (39600,996); sizes 5 5 5\n")
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as fh:
    for name, ok in checks: fh.write(f"{'PASS' if ok else 'FAIL'}  {name}\n")
print(f"verify_E4_7: {sum(ok for _, ok in checks)}/{len(checks)} checks PASS")
