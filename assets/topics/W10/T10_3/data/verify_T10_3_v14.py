#!/usr/bin/env python3
"""Generate/assert every number+figure CSV for Topic 10.3 v1.4. Synthetic/original; IMS possum+Elmhurst adapted (Credits)."""
import csv, math, os
H=os.path.dirname(os.path.abspath(__file__)); out=[]
def p(s=""): print(s); out.append(s)
def close(a,b,t=5e-4): assert abs(a-b)<=t,(a,b)
def write(name,rows):
    with open(os.path.join(H,name),"w",newline="") as f: csv.writer(f).writerows(rows)
def ols(x,y):
    n=len(x); xb=sum(x)/n; yb=sum(y)/n
    sxx=sum((v-xb)**2 for v in x); sxy=sum((u-xb)*(v-yb) for u,v in zip(x,y)); syy=sum((v-yb)**2 for v in y)
    b=sxy/sxx; a=yb-b*xb; fit=[a+b*v for v in x]; e=[v-f for v,f in zip(y,fit)]
    sse=sum(v*v for v in e); ssr=sum((f-yb)**2 for f in fit)
    return dict(n=n,a=a,b=b,xb=xb,yb=yb,sxx=sxx,sxy=sxy,syy=syy,fit=fit,e=e,sse=sse,ssr=ssr,
                se=math.sqrt(sse/(n-2)),r2=1-sse/syy,r=sxy/math.sqrt(sxx*syy),adj=1-(sse/(n-2))/(syy/(n-1)))
X=list(range(1,13)); Y=[49,39,54,52,51,69,60,70,77,67,82,80]; S=ols(X,Y)
# shipped data: 13 rows, one -99 missing (row 13), valid n=12
write("study_hours_synthetic.csv",[["student","hours","marks"]]+[[i+1,x,y] for i,(x,y) in enumerate(zip(X,Y))]+[[13,-99,-99]])
for k,v,t in [("a",39.9545,5e-5),("b",3.4685,5e-5),("sse",350.61,.005),("ssr",1720.39,.005),("syy",2071,1e-9),("se",5.9212,5e-5),("r2",0.8307,5e-5),("r",0.9114,5e-5)]: close(S[k],v,t)
close(S["adj"],0.8138,5e-5); close(math.sqrt(S["sse"]/12),5.4053,5e-5)
assert abs(sum(S["e"]))<1e-9 and abs(sum(u*v for u,v in zip(X,S["e"])))<1e-9
assert abs(S["ssr"]+S["sse"]-S["syy"])<1e-9 and abs(S["r2"]-S["r"]**2)<1e-12
for got,want in zip(S["fit"],[43.42,46.89,50.36,53.83,57.30,60.77,64.23,67.70,71.17,74.64,78.11,81.58]): close(got,want,.005)
for got,want in zip(S["e"],[5.58,-7.89,3.64,-1.83,-6.30,8.23,-4.23,2.30,5.83,-7.64,3.89,-1.58]): close(got,want,.005)
mx=max(range(12),key=lambda i:abs(S["e"][i])); assert X[mx]==6; close(abs(S["e"][mx]),8.23,.005)
p(f"main rows=13 missing=1 valid n=12 a={S['a']:.4f} b={S['b']:.4f} SSE={S['sse']:.2f} SSR={S['ssr']:.2f} SST={S['syy']:.0f}")
p(f"s_e={S['se']:.4f} (n divisor {math.sqrt(S['sse']/12):.4f}) R2={S['r2']:.4f} adjR2={S['adj']:.4f} r={S['r']:.4f} largest|e|={abs(S['e'][mx]):.2f} at x=6")
p("fitted="+str([round(v,2) for v in S['fit']])); p("resid="+str([round(v,2) for v in S['e']]))
# figure CSVs (plotted via addplot table; checks asserted)
write("fig_scatter.csv",[["x","y","fit"]]+[[x,y,f"{f:.4f}"] for x,y,f in zip(X,Y,S["fit"])])
write("fig_line.csv",[["x","fit"],[0,f"{S['a']:.4f}"],[13,f"{S['a']+13*S['b']:.4f}"]])
write("fig_residuals.csv",[["x","e","fit"]]+[[x,f"{e:.4f}",f"{f:.4f}"] for x,e,f in zip(X,S["e"],S["fit"])])
# residual histogram bins width 4 from -8: counts sum n
bins=[(-8,-4),(-4,0),(0,4),(4,8),(8,12)]; counts=[sum(lo<=e<hi for e in S["e"]) for lo,hi in bins]
assert sum(counts)==12,counts
write("fig_resid_hist.csv",[["mid","count"]]+[[(lo+hi)/2,c] for (lo,hi),c in zip(bins,counts)])
p(f"resid hist bins={bins} counts={counts} sum={sum(counts)}")
# sums of squares bars: one category per series handled in tex via x positions
write("fig_sumsq.csv",[["x_ssr","ssr","x_sse","sse","x_sst","sst"],[0,f"{S['ssr']:.2f}",1,f"{S['sse']:.2f}",2,f"{S['syy']:.2f}"]])
# slope-as-percent curve: 100*b/level for level 40..90
write("fig_slope_pct.csv",[["level","pct"]]+[[lv,f"{100*S['b']/lv:.4f}"] for lv in range(40,91,5)])
close(100*S["b"]/50,6.937,.001); close(100*S["b"]/80,4.336,.001)
p(f"slope pct at 50={100*S['b']/50:.2f}% at 80={100*S['b']/80:.2f}%")
# IMS possum + Elmhurst (adapted, Credits slide)
for xv,yv,wf,we in [(76.0,85.1,85.84,-0.74),(85.0,98.6,91.15,7.45),(95.5,94.0,97.35,-3.35)]:
    f=41+0.59*xv; close(f,wf,.006); close(yv-f,we,.006)
close((-0.499)**2,0.249001,1e-9); close(1-1098/1461,0.2485,5e-4)
p("possum fitted 85.84/91.15/97.35 resid -0.74/7.45/-3.35; Elmhurst R2=0.2490 both routes (0.25)")
# log slope + exercises
close(math.exp(0.034)-1,0.0346,5e-5); close(math.exp(0.08)-1,0.0833,5e-5)
E=ols([0,1,2,3,4],[3,5,6,9,11]); close(E["a"],2.8,1e-9); close(E["b"],2,1e-9); close(E["sse"],0.8,1e-9); close(E["se"],0.516,5e-4); close(E["r2"],0.980,5e-4)
close(8/S["se"],1.35,.005)
p(f"exercise2 resid={[round(v,2) for v in E['e']]} SSE=0.8 s_e={E['se']:.3f} R2={E['r2']:.3f}; 8/s_e={8/S['se']:.2f}")
# transfer dataset: practice questions -> score, n=14, no missing
TX=list(range(0,14)); TY=[42,48,47,55,58,57,64,63,70,72,71,78,80,83]; T=ols(TX,TY)
write("transfer_practice_synthetic.csv",[["student","questions","score"]]+[[i+1,x,y] for i,(x,y) in enumerate(zip(TX,TY))])
tmx=max(range(14),key=lambda i:abs(T["e"][i]))
p(f"transfer n=14 a={T['a']:.4f} b={T['b']:.4f} s_e={T['se']:.4f} R2={T['r2']:.4f} adjR2={T['adj']:.4f} largest|e|={abs(T['e'][tmx]):.2f} at x={TX[tmx]}")
close(30+0.8*70,86,1e-9); close(92-86,6,1e-9); close((-0.62)**2,0.3844,1e-9)
p("exercises: animal fitted 86 resid 6; bursary R2=0.3844")
p("ALL CHECKS PASSED")
open(os.path.join(H,"T10_3_v14_expected_values.txt"),"w").write("\n".join(out)+"\n")
