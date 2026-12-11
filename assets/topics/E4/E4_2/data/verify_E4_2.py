#!/usr/bin/env python3
"""Verify every number in Topic E4.2 (v1.4) and generate figure CSVs.

Main file: neighbourhoods_synthetic.csv (n=60, seed 41 in the shared
E4 generator topics/E4/data/verify_E4_1_E4_3.py; copied here and read
back). Transfer file: stations_synthetic.csv generated here, seed 7.
IMS SAT/ACT Z-scores recomputed. No real Hong Kong statistics.
"""
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
lines = []
def log(s): lines.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

d = np.loadtxt(HERE / "neighbourhoods_synthetic.csv", delimiter=",", skiprows=1)
assert d.shape == (60, 4)
names = ["rent", "commute", "density", "green"]
means, sds = d.mean(0), d.std(0, ddof=1)
for got, want in zip(means, [13.60, 42.49, 15.88, 27.67]): close(got, want, 0.01)
for got, want in zip(sds, [3.755, 7.987, 9.918, 7.309]): close(got, want, 0.001)
log(f"means {np.round(means,2)} sds(n-1) {np.round(sds,3)}")
log(f"sds(ddof=0) {np.round(d.std(0,ddof=0),3)} ratio sqrt(59/60)={np.sqrt(59/60):.4f}")
close(sds[0] * np.sqrt(59/60), d.std(0, ddof=0)[0], 1e-12)

cov = np.cov(d, rowvar=False); cor = np.corrcoef(d, rowvar=False)
log("cov\n" + str(np.round(cov, 2))); log("cor\n" + str(np.round(cor, 2)))
close(cov[0,2], 25.7, 0.1); close(cor[0,2], 0.69, 0.01); close(cor[2,3], -0.60, 0.01)
close(cor[1,3], -0.55, 0.01); close(cor[0,1], -0.16, 0.01); close(cor[0,3], -0.45, 0.01)
close(cor[1,2], 0.20, 0.01)
# PSD check + impossible-matrix check (0.9, 0.9, -0.9)
assert np.linalg.eigvalsh(cor).min() > 0
bad = np.array([[1,.9,.9],[.9,1,-.9],[.9,-.9,1.]])
log(f"min eigenvalue cor {np.linalg.eigvalsh(cor).min():.3f}; impossible matrix min eig {np.linalg.eigvalsh(bad).min():.3f}")
assert np.linalg.eigvalsh(bad).min() < 0
# rescaling
d2 = d.copy(); d2[:,0] *= 1000
close(np.cov(d2, rowvar=False)[0,2], 1000*cov[0,2], 1.0)
close(np.corrcoef(d2, rowvar=False)[0,2], cor[0,2], 1e-12)
log(f"rent x1000: cov {cov[0,2]:.2f} -> {np.cov(d2,rowvar=False)[0,2]:.0f}, cor unchanged {cor[0,2]:.2f}")

close((1800-1500)/300, 1.0); close((24-21)/5, 0.6)
z20 = (20-means[0])/sds[0]; close(z20, 1.70, 0.01); log(f"IMS z SAT 1.0 ACT 0.6; z(rent=20)={z20:.2f}")
Z = (d-means)/sds
assert np.allclose(np.cov(Z, rowvar=False), cor); log("cov(Z)=cor(X) asserted")

A = np.array([18.,30,20,15]); B = np.array([15.,45,12,25]); C = np.array([17.,32,9,30])
res = {}
for nm, P in [("B",B),("C",C)]:
    raw = np.linalg.norm(A-P); std = np.linalg.norm((A-P)/sds)
    man = np.abs((A-P)/sds).sum(); res[nm] = (raw, std, man)
    log(f"A-{nm} raw {raw:.2f} std-euclid {std:.2f} std-manhattan {man:.2f}")
close(res["B"][0],19.95,0.01); close(res["C"][0],18.73,0.01)
close(res["B"][1],2.59,0.01); close(res["C"][1],2.36,0.01)
close(res["B"][2],4.85,0.01); close(res["C"][2],3.68,0.01)
close(15**2/np.linalg.norm(A-B)**2, 0.565, 0.01)
log(f"commute share squared raw A-B {15**2/np.linalg.norm(A-B)**2:.3f} (225/398)")
dd = (A-B)/sds; maha = np.sqrt(dd @ np.linalg.inv(cor) @ dd)
close(maha, 3.91, 0.01); log(f"Mahalanobis A-B {maha:.2f}")
za, zb = (A-means)/sds, (B-means)/sds
cos = za@zb/(np.linalg.norm(za)*np.linalg.norm(zb)); close(cos, 0.22, 0.02)
log(f"zA {np.round(za,2)} zB {np.round(zb,2)} cosine(zA,zB) {cos:.3f}")
# centred-only cosine differs (slide claim)
ca, cb = A-means, B-means
log(f"cosine centred-only {ca@cb/(np.linalg.norm(ca)*np.linalg.norm(cb)):.3f} (differs)")

# exercises (separate numbers)
close(-32.0/(7.99*7.31), -0.55, 0.01); close((58-42.49)/7.99, 1.94, 0.01)
close(17/11,1.55,0.01); close(21/14,1.50,0.01)
close(np.sqrt(5.25),2.29,0.01); close(np.sqrt(17.25),4.15,0.01)
log(f"exercises: r={-32.0/(7.99*7.31):.2f} z58={(58-42.49)/7.99:.2f} "
    f"euclid {np.sqrt(5.25):.2f}->{np.sqrt(17.25):.2f} (+{(np.sqrt(17.25)/np.sqrt(5.25)-1)*100:.0f}%) "
    f"manhattan 3.5->5.5 (+{(5.5/3.5-1)*100:.0f}%)")

# figure CSVs (plotted via addplot table; checks asserted here)
pairs = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
with open(HERE/"fig_correlations.csv","w") as f:
    f.write("x,r\n")
    for i,(i1,i2) in enumerate(pairs,1): f.write(f"{i},{cor[i1,i2]:.4f}\n")
with open(HERE/"fig_distances.csv","w") as f:
    f.write("x,euclid,manhattan\n")
    f.write(f"1,{res['B'][1]:.4f},{res['B'][2]:.4f}\n2,{res['C'][1]:.4f},{res['C'][2]:.4f}\n")
log("figure CSVs written: fig_correlations.csv (6 bars), fig_distances.csv (2x2 grouped)")

# transfer dataset: synthetic stations, seed 7, n=40
rng = np.random.default_rng(7); n = 40
size = rng.normal(size=n); hub = rng.normal(size=n); noise = rng.normal(size=(n,4))
entries = np.round(np.exp(9.2 + 0.7*size + 0.3*hub + 0.25*noise[:,0]))
exits = np.round(entries * np.exp(0.30*noise[:,1]))
interchange = np.clip(np.round(1 + (hub > 0.2) + (hub > 1.0) + 0.3*noise[:,2]), 0, 4)
crowding = np.round(np.clip(55 + 12*size + 8*hub + 6*noise[:,3], 10, 98), 1)
S = np.column_stack([entries, exits, interchange, crowding])
np.savetxt(HERE/"stations_synthetic.csv", S, delimiter=",",
           header="entries,exits,interchange,crowding", comments="", fmt="%.6g")
back = np.loadtxt(HERE/"stations_synthetic.csv", delimiter=",", skiprows=1)
assert back.shape == (40,4) and np.allclose(back, S)
sm, ss = S.mean(0), S.std(0, ddof=1)
log(f"transfer stations n=40 means {np.round(sm,1)} sds {np.round(ss,1)}")
log("transfer cor\n" + str(np.round(np.corrcoef(S,rowvar=False),2)))
P = np.array([20000.,19000,2,80]); Q = np.array([8000.,8200,0,45]); Rr = np.array([21000.,15000,3,60])
for nm, X in [("Q",Q),("R",Rr)]:
    log(f"transfer P-{nm} raw {np.linalg.norm(P-X):.0f} std-euclid {np.linalg.norm((P-X)/ss):.2f} "
        f"std-manhattan {np.abs((P-X)/ss).sum():.2f}")
log("ALL CHECKS PASSED")
(HERE/"E4_2_expected_values.txt").write_text("\n".join(lines)+"\n")
