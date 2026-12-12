#!/usr/bin/env python3
"""Verify CI pilot values against Topic 7.6 deck (frames 3-5,9-11,20-25,34-38,45-48).
Coverage simulation replicates deck verify script exactly: random.Random(7606), gauss."""
import json, math, pathlib, random, statistics as st
from scipy import stats
V=pathlib.Path(__file__).resolve().parent.parent
rng=random.Random(7606); mu,sig,n,B=50.0,10.0,16,2000
tc=float(stats.t.ppf(0.975,n-1)); Z=float(stats.norm.ppf(0.975)); cov=[0,0,0]; first20=[]; flags=[]; widths=[]
for i in range(B):
    x=[rng.gauss(mu,sig) for _ in range(n)]; m,s=st.mean(x),st.stdev(x)
    cov[0]+=abs(m-mu)<=Z*sig/math.sqrt(n); cov[1]+=abs(m-mu)<=tc*s/math.sqrt(n); cov[2]+=abs(m-mu)<=Z*s/math.sqrt(n)
    flags.append("1" if abs(m-mu)<=tc*s/math.sqrt(n) else "0"); widths.append(2*tc*s/math.sqrt(n))
    if i<20:
        h=tc*s/math.sqrt(n); first20.append({"i":i+1,"mid":m,"half":h,"cover":bool(abs(m-mu)<=h)})
assert tuple(cov)==(1919,1908,1870),cov
assert [r["i"] for r in first20 if not r["cover"]]==[4,16]
ex={"n":25,"xbar":52.4,"s":10,"se":2.0,"tcrit":float(stats.t.ppf(0.975,24))}
ex["lo"]=ex["xbar"]-ex["tcrit"]*ex["se"]; ex["hi"]=ex["xbar"]+ex["tcrit"]*ex["se"]
assert abs(ex["tcrit"]-2.064)<5e-4 and abs(ex["lo"]-48.27)<0.01 and abs(ex["hi"]-56.53)<0.01
sleep={"n":28,"xbar":6.393,"s":1.021,"se":1.021/math.sqrt(28),"tcrit":float(stats.t.ppf(0.975,27)),"min":4.4,"max":8.2}
sleep["lo"]=sleep["xbar"]-sleep["tcrit"]*sleep["se"]; sleep["hi"]=sleep["xbar"]+sleep["tcrit"]*sleep["se"]
assert abs(sleep["lo"]-6.00)<0.01 and abs(sleep["hi"]-6.79)<0.01
assert abs(tc-2.131)<5e-4 and abs(sum(widths)/B-10.46)<0.02, (tc,sum(widths)/B)
vals={"mu":mu,"tcrit16":tc,"zcrit":Z,"t_miss":B-cov[1],"first20_cover":sum(r["cover"] for r in first20),"mean_width_t":sum(widths)/B,"cover_flags_t":"".join(flags),"cumulative_t_per250":[flags[:k].count("1") for k in range(250,B+1,250)],"sigma":sig,"n":n,"B":B,"seed":7606,"first20":first20,
 "coverage":{"z_known":cov[0],"t":cov[1],"z_with_s":cov[2],
             "z_known_rate":cov[0]/B,"t_rate":cov[1]/B,"z_with_s_rate":cov[2]/B},
 "example":ex,"sleep":sleep,
 "width":{"double_n_ratio":1/math.sqrt(2),"halve_n_multiplier":4,
          "curve_n":[10,25,50,100,200,400],"curve_margin":[Z*10/math.sqrt(k) for k in (10,25,50,100,200,400)]},
 "source":"deck frames 3-5,9-11,20-25,34-38,45-48; seed 7606 as deck"}
assert abs(vals["width"]["double_n_ratio"]-0.71)<0.01
(V/"values.json").write_text(json.dumps(vals,indent=1))
print("T7_6 verify PASS: coverage",cov,"/2000, misses 4,16, example",round(ex["lo"],2),round(ex["hi"],2))
