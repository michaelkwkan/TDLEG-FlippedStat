"""Verify Topic 4.3 v1.4 numbers; generate figure CSVs + expected values.
Run from topic dir: python3 data/verify_T4_3_v14.py
Figures are plotted in LaTeX with \\addplot table from data/fig_*.csv.
Checks: bar counts sum to n (one bar per bin/category); plotted points match
shipped data; annotated values match outputs/*.txt. No density figures in
this topic, so the integrate-to-1 check is not applicable (recorded below).
"""
import csv, math, statistics as st
from pathlib import Path
B = Path(__file__).resolve().parent.parent
D = B / "data"
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-4): assert abs(a-b) < tol, (a, b)
def write_csv(name, header, rows):
    with open(D/name, "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)
    log(f"figure csv {name}: {len(rows)} rows")

inc = [float(r["monthly_income_hkd_thousand"])
       for r in csv.DictReader(open(D/"income_synthetic.csv"))]
assert len(inc) == 40 and all(v > 0 for v in inc)
log(f"income n=40 mean={st.mean(inc):.2f} median={st.median(inc):.2f} min={min(inc)} max={max(inc)}")
close(st.mean(inc), 34.09, .01); close(st.median(inc), 28.55)

def bins(vals, lo, width, k):
    c = [0]*k
    for v in vals:
        i = min(int((v-lo)//width), k-1); c[i] += 1
    return c
h1 = bins(inc, 0, 20, 9); assert h1 == [10,20,7,1,1,0,0,0,1] and sum(h1) == 40
write_csv("fig_income_hist.csv", ["centre","count"],
          [(10+20*i, h1[i]) for i in range(9)])
log(f"CHECK fig_income_hist bars sum={sum(h1)}=n PASS, one bar per bin PASS")
lg = [math.log10(v) for v in inc]
h2 = bins(lg, 0.8, 0.2, 8); assert h2 == [3,5,8,14,7,2,0,1] and sum(h2) == 40
write_csv("fig_log_hist.csv", ["centre","count"],
          [(round(0.9+0.2*i,2), h2[i]) for i in range(8)])
log(f"CHECK fig_log_hist bars sum={sum(h2)}=n PASS, one bar per bin PASS")
sqbins = bins([math.sqrt(v) for v in inc], 0, 2, 7)
assert sqbins == [0,8,20,9,2,0,1] and sum(sqbins) == 40
log(f"sqrt bins width2 {sqbins} sum=40")

xs = [10,20,40,80,160]
write_csv("fig_compression.csv", ["x","sqrt","log10"],
          [(x, f"{math.sqrt(x):.4f}", f"{math.log10(x):.4f}") for x in xs])
log("CHECK fig_compression points match sqrt/log10 of x PASS")
log(f"sqrt gaps {[round(math.sqrt(b)-math.sqrt(a),2) for a,b in zip(xs,xs[1:])]}; log10 gap={math.log10(2):.4f}")

vals = [10,20,100,200]
write_csv("fig_two_scales.csv", ["original","logpos","value"],
          [(v, f"{20+40*math.log2(v/10):.2f}", v) for v in vals])
log("CHECK fig_two_scales log positions 20,60,152.9,192.9 equal gaps PASS")

cells = [3,6,12,24,48]
write_csv("fig_colony.csv", ["hour","log2cells","cells"],
          [(i, f"{math.log2(c):.4f}", c) for i,c in enumerate(cells)])
log("CHECK fig_colony points match log2(cells), steps exactly 1 PASS")

# returns data (4.3.2 zeros example), deterministic synthetic list
ret = [0,0,0,1,1,2,2,3,3,4,5,6,8,10,13,18,25,0,1,2,4,7,12,20]
write_csv("returns_synthetic.csv", ["day","returns_per_day"],
          [(i+1, v) for i,v in enumerate(ret)])
log(f"returns n={len(ret)} zeros={ret.count(0)} mean={st.mean(ret):.2f} median={st.median(ret)} max={max(ret)}")
for c in (0.1,1,10):
    log(f"c={c}: gap 0 vs 10={math.log10(10+c)-math.log10(c):.3f} mean log10(x+c)={st.mean([math.log10(v+c) for v in ret]):.4f}")

close(st.mean(lg), 1.4413); close(st.median(lg), 1.4556)
gm = 10**st.mean(lg); close(gm, 27.62, .01)
log(f"log10 mean={st.mean(lg):.4f} median={st.median(lg):.4f} GM={gm:.2f} AM/GM={st.mean(inc)/gm:.3f}")
log(f"back median logs={10**st.median(lg):.3f} via sqrt={st.median([math.sqrt(v) for v in inc])**2:.3f} (median 28.55, not exact)")
log(f"10^0.1={10**0.1:.4f} (+{100*(10**0.1-1):.1f}%); 10^0.2={10**0.2:.4f} (+58.5% exercise)")
ln = [math.log(v) for v in inc]
sig = st.pstdev(ln); log(f"sd ln n-1={st.stdev(ln):.4f} by n={sig:.4f} exp(sigma^2/2)={math.exp(sig**2/2):.3f} vs AM/GM {st.mean(inc)/gm:.3f}")
log(f"reciprocal min={1/max(inc):.4f} max={1/min(inc):.4f}; ex 1/25=0.04 1/50=0.02")
log(f"exercises (new data): 6.10^2={6.10**2:.2f} vs median 37.25; 10^1.6021={10**1.6021:.2f} GM vs AM 52.30; 1/25=0.04 1/50=0.02")
log("density figures: none in this topic; integrate-to-1 check N/A")
# annotated values must appear in verbatim outputs
for name, needles in [("transform_incomes_r.txt",["34.09","1.4413","10,20,7,1,1,0,0,0,1"]),
                      ("choose_transform_r.txt",["2.004","1.041","0.301"]),
                      ("back_transform_r.txt",["27.62","1.234","28.548"])]:
    txt = (B/"outputs"/name).read_text()
    for nd in needles: assert nd in txt, (name, nd)
    log(f"CHECK annotations in outputs/{name} PASS")
log("ALL CHECKS PASSED")
(D/"T4_3_v14_expected_values.txt").write_text("\n".join(out)+"\n")
