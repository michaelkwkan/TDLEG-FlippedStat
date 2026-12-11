#!/usr/bin/env python3
"""Topic E4.9 cluster validity: generate shipped CSVs + figure CSVs,
assert every slide number. Run from the topic folder:
python3 data/verify_E4_9.py
All data are synthetic teaching constructions invented for this topic
(the twelve students are the same invented rows as Topic E4.7)."""
import csv, itertools, math, os, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
FIG = os.path.join(TOPIC, "figures"); os.makedirs(FIG, exist_ok=True)
checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); assert cond, name
def close(a, b, tol=5e-4): return abs(a - b) <= tol

students = [(4,6.0),(5,6.5),(6,5.5),(5,7.0),(10,7.0),(11,7.5),
            (12,6.5),(10,8.0),(18,8.0),(19,8.5),(20,7.5),(17,9.0)]
shops = [(420,18000),(380,16500),(520,21000),(400,17200),(480,19800),
         (820,31000),(900,34500),(760,29500),(980,37000),(860,32800),
         (1350,52000),(1480,56500),(1250,48500),(1420,54000),
         (1300,50500)]
exercise = [(0,0),(1,0),(10,0),(11,0)]  # 1-D points, clusters {0,1}|{10,11}
def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
write_csv(os.path.join(HERE, "students_synthetic.csv"),
          ["student_id","study_h","sleep_h"],
          [(i+1, s, f"{t:.1f}") for i, (s, t) in enumerate(students)])
write_csv(os.path.join(HERE, "shops_synthetic.csv"),
          ["shop_id","footfall_day","rent_hkd"],
          [(i+1, a, b) for i, (a, b) in enumerate(shops)])
write_csv(os.path.join(HERE, "exercise_points.csv"),
          ["point_id","x","cluster"],
          [(i+1, p[0], 1 if i < 2 else 2)
           for i, p in enumerate(exercise)])
# read back: shipped rows are exactly the invented rows
for fname, want in [("students_synthetic.csv", students),
                    ("shops_synthetic.csv", shops)]:
    with open(os.path.join(HERE, fname)) as f:
        rows = list(csv.reader(f))[1:]
    got = [(float(r[1]), float(r[2])) for r in rows]
    chk(f"{fname} read-back matches invented rows",
        got == [(float(a), float(b)) for a, b in want])

x = np.array(students, float); sh = np.array(shops, float)
TRUE3 = np.array([0]*4 + [1]*4 + [2]*4)

def lloyd(P, starts, k=3):
    cen = P[list(starts)].copy()
    for _ in range(100):
        lab = ((P[:, None, :] - cen[None])**2).sum(2).argmin(1)
        new = np.array([P[lab == c].mean(0) if (lab == c).any()
                        else cen[c] for c in range(k)])
        if np.allclose(new, cen):
            cen = new; break
        cen = new
    return lab, float(((P - cen[lab])**2).sum())

def best_partition(P, k):
    """Global optimum by exhaustive starts (n is tiny)."""
    return min((lloyd(P, s, k)
                for s in itertools.combinations(range(len(P)), k)),
               key=lambda t: t[1])

def silhouettes(P, lab):
    D = np.sqrt(((P[:, None, :] - P[None])**2).sum(2))
    out = []
    for i in range(len(P)):
        same = (lab == lab[i]); same[i] = False
        if not same.any():
            out.append(0.0)  # singleton convention s = 0
            continue
        a = D[i, same].mean()
        b = min(D[i, lab == c].mean()
                for c in set(lab) if c != lab[i])
        out.append((b - a) / max(a, b))
    return np.array(out), D

# --- silhouette: mean by k, per-cluster, student 7, standardised ---
sil_mean, parts = {}, {}
for k in (2, 3, 4):
    lab, w = best_partition(x, k)
    parts[k] = lab
    sil_mean[k] = silhouettes(x, lab)[0].mean()
for k, v in [(2, 0.669), (3, 0.751), (4, 0.594)]:
    chk(f"mean silhouette k={k} is {v}", close(sil_mean[k], v))
chk("k=3 partition is the three groups of four",
    sorted(np.bincount(parts[3])) == [4, 4, 4])
s3, D = silhouettes(x, TRUE3)
chk("k=3 s range 0.651 to 0.827",
    close(s3.min(), 0.651) and close(s3.max(), 0.827))
chk("smallest s is student 12", int(s3.argmin()) == 11)
per_cluster = [s3[TRUE3 == c].mean() for c in range(3)]
for c, v in enumerate([0.762, 0.737, 0.753]):
    chk(f"per-cluster mean silhouette {c+1} is {v}",
        close(per_cluster[c], v))
chk("mean of per-student s equals mean silhouette k=3",
    close(s3.mean(), sil_mean[3], 1e-9))
i = 6
a7 = D[i, [4, 5, 7]].mean()
b7 = min(D[i, 0:4].mean(), D[i, 8:12].mean())
chk("student 7 a = 1.992", close(a7, 1.992))
chk("student 7 b = 6.779 (right cluster is nearest rival)",
    close(b7, 6.779) and D[i, 8:12].mean() < D[i, 0:4].mean())
chk("student 7 s = 0.706", close((b7 - a7) / b7, 0.706))
chk("student 7 distances sqrt(4.25), sqrt(2), sqrt(6.25)",
    close(D[6, 4], math.sqrt(4.25), 1e-9) and
    close(D[6, 5], math.sqrt(2), 1e-9) and
    close(D[6, 7], math.sqrt(6.25), 1e-9))
for ddof in (1, 0):
    z = (x - x.mean(0)) / x.std(0, ddof=ddof)
    chk(f"standardised mean silhouette ddof={ddof} is 0.448",
        close(silhouettes(z, TRUE3)[0].mean(), 0.448))
chk("singleton convention s = 0",
    silhouettes(x[:4], np.array([0, 0, 0, 1]))[0][3] == 0.0)

# --- stability: Python protocol exactly as prompted ---
def stability(sd_study, sd_sleep, seed=7, reps=200):
    rng = random.Random(seed)
    pairs = list(itertools.combinations(range(12), 2))
    agree = []
    for _ in range(reps):
        P = np.array([(u + rng.gauss(0, sd_study),
                       v + rng.gauss(0, sd_sleep)) for u, v in x])
        cands = [lloyd(P, st) for st in
                 [(0,4,8), (1,5,9), (2,6,10), (3,7,11)]]
        refit = min(cands, key=lambda t: t[1])[0]
        agree.append(np.mean([(TRUE3[p] == TRUE3[q]) ==
                              (refit[p] == refit[q])
                              for p, q in pairs]))
    return np.array(agree)

ag = stability(1.5, 0.4)
chk("66 pairs, 18 same-cluster pairs",
    len(list(itertools.combinations(range(12), 2))) == 66 and
    sum(TRUE3[p] == TRUE3[q]
        for p, q in itertools.combinations(range(12), 2)) == 18)
chk("stability mean agreement 0.941", close(ag.mean(), 0.941))
chk("stability 20th smallest 0.818",
    close(np.sort(ag)[19], 0.818))
chk("stability exact recovery 58.0%",
    close((ag == 1).mean(), 0.580, 1e-9))
ag_half = stability(0.75, 0.2)
chk("halved-noise mean agreement 0.997",
    close(ag_half.mean(), 0.997))
chk("halved-noise 20th smallest 1.000",
    close(np.sort(ag_half)[19], 1.0, 1e-9))
chk("halved-noise exact recovery 97.5%",
    close((ag_half == 1).mean(), 0.975, 1e-9))

# --- exercises and stipulated scenario values ---
ex = np.array(exercise, float)
s_ex, _ = silhouettes(ex, np.array([0, 0, 1, 1]))
chk("exercise s(point at 1) = 0.895", close(s_ex[1], 0.895))
chk("exercise a = 1, b = 9.5 by hand",
    close((9.5 - 1) / 9.5, s_ex[1], 1e-9))
LIBRARY_SIL = 0.42   # stipulated invented scenario, not derived
chk("library scenario silhouette stipulated 0.42",
    LIBRARY_SIL == 0.42)

# --- transfer shops: standardised silhouette + stability ---
for ddof in (1, 0):
    z = (sh - sh.mean(0)) / sh.std(0, ddof=ddof)
    for k, v in [(2, 0.669), (3, 0.777), (4, 0.683)]:
        lab, w = best_partition(z, k)
        chk(f"shops ddof={ddof} mean silhouette k={k} is {v}",
            close(silhouettes(z, lab)[0].mean(), v))
z = (sh - sh.mean(0)) / sh.std(0, ddof=0)
lab_sh, _ = best_partition(z, 3)
centres = np.array([sh[lab_sh == c].mean(0) for c in range(3)])
order = np.argsort(centres[:, 0])
chk("shops k=3 sizes 5 5 5",
    [int((lab_sh == c).sum()) for c in order] == [5, 5, 5])
chk("shops centres (440,18500) (864,32960) (1360,52300)",
    np.allclose(centres[order],
                [[440,18500],[864,32960],[1360,52300]]))
s_sh = silhouettes(z, lab_sh)[0]
for j, c in enumerate(order):
    chk(f"shops per-cluster mean {j+1}",
        close(s_sh[lab_sh == c].mean(),
              [0.829, 0.726, 0.778][j]))
chk("shops s range 0.599 to 0.878",
    close(s_sh.min(), 0.599) and close(s_sh.max(), 0.878))
ref = np.empty(15, int)
for new, old in enumerate(order):
    ref[lab_sh == old] = new
rng = random.Random(11)
pairs15 = list(itertools.combinations(range(15), 2))
agree = []
for _ in range(200):
    P = np.array([(u + rng.gauss(0, 140),
                   v + rng.gauss(0, 5000)) for u, v in sh])
    zp = (P - P.mean(0)) / P.std(0, ddof=0)  # refit scaling
    cands = [lloyd(zp, st) for st in
             [(0,5,10), (1,6,11), (2,7,12), (3,8,13), (4,9,14)]]
    refit = min(cands, key=lambda t: t[1])[0]
    agree.append(np.mean([(ref[p] == ref[q]) ==
                          (refit[p] == refit[q])
                          for p, q in pairs15]))
agree = np.array(agree)
chk("shops 105 pairs", len(pairs15) == 105)
chk("shops stability mean 0.936", close(agree.mean(), 0.936))
chk("shops stability 20th smallest 0.838",
    close(np.sort(agree)[19], 0.838))
chk("shops stability exact recovery 46.5%",
    close((agree == 1).mean(), 0.465, 1e-9))

# --- figure CSVs (plotted with \addplot table) ---
write_csv(os.path.join(FIG, "silhouette_by_k.csv"),
          ["k", "mean_silhouette"],
          [(k, f"{sil_mean[k]:.4f}") for k in (2, 3, 4)])
for c in range(3):
    write_csv(os.path.join(FIG, f"silhouette_students_c{c+1}.csv"),
              ["student_id", "s"],
              [(i+1, f"{s3[i]:.4f}") for i in range(12)
               if TRUE3[i] == c])
vals, counts = np.unique(np.round(ag, 4), return_counts=True)
write_csv(os.path.join(FIG, "stability_values.csv"),
          ["agreement", "count"],
          [(f"{v:.4f}", int(c)) for v, c in zip(vals, counts)])
chk("figure by-k bars are the three mean silhouettes",
    all(close(sil_mean[k], v) for k, v in
        [(2,0.669),(3,0.751),(4,0.594)]))
chk("figure per-student bars sum to 12 students",
    sum(1 for c in range(3) for i in range(12)
        if TRUE3[i] == c) == 12)
chk("figure agreement-value counts sum to 200 repetitions",
    int(counts.sum()) == 200)
chk("figure agreement 1.000 count is the exact recoveries (116)",
    int(counts[-1]) == int((ag == 1).sum()) == 116)

# --- annotated slide values match the shipped verbatim outputs ---
def out_text(name):
    with open(os.path.join(TOPIC, "outputs", name)) as f:
        return f.read()
for name, needles in [
    ("py_students.txt", ["0.669", "0.751", "0.594", "0.941",
                         "0.818", "0.58"]),
    ("r_students.txt", ["0.669", "0.751", "0.594", "0.949",
                        "0.818", "0.65"]),
    ("py_followups.txt", ["0.997", "0.975", "0.448", "0.651"]),
    ("r_followups.txt", ["0.999", "0.99", "0.448", "0.651"]),
    ("py_transfer.txt", ["0.669", "0.777", "0.683", "0.936",
                         "0.838", "0.465"]),
    ("r_transfer.txt", ["0.669", "0.777", "0.683", "0.937",
                        "0.838", "0.475"]),
]:
    txt = out_text(name)
    chk(f"outputs/{name} contains slide values",
        all(n in txt for n in needles))

with open(os.path.join(HERE, "E4_9_expected_values.txt"), "w") as fh:
    fh.write("Topic E4.9 expected values (asserted by "
             "data/verify_E4_9.py)\n")
    fh.write("mean silhouette k=2:0.669 k=3:0.751 k=4:0.594 "
             "(raw hours, n=12)\n")
    fh.write("k=3 per-cluster means 0.762/0.737/0.753; "
             "individual s range 0.651..0.827; smallest student 12\n")
    fh.write("student 7 a=1.992 b=6.779 s=0.706; "
             "standardised mean silhouette 0.448 (both sd conventions)\n")
    fh.write("stability Python protocol: mean 0.941, 20th smallest "
             "0.818, exact 58.0%; R stream: 0.949, 0.818, 65%\n")
    fh.write("halved noise: Python 0.997/1.000/97.5%; "
             "R 0.999/1/99%\n")
    fh.write("exercise s(point at 1)=0.895; library scenario "
             "silhouette stipulated 0.42\n")
    fh.write("shops transfer: mean silhouette k=2:0.669 k=3:0.777 "
             "k=4:0.683 (standardised, both conventions)\n")
    fh.write("shops centres (440,18500) (864,32960) (1360,52300); "
             "sizes 5/5/5; per-cluster 0.829/0.726/0.778; "
             "s range 0.599..0.878\n")
    fh.write("shops stability Python: 0.936/0.838/46.5%; "
             "R stream: 0.937/0.838/47.5%\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"),
          "w") as fh:
    for name, ok in checks:
        fh.write(f"{'PASS' if ok else 'FAIL'}  {name}\n")
print(f"verify_E4_9: {sum(ok for _, ok in checks)}/{len(checks)} "
      "checks PASS")
