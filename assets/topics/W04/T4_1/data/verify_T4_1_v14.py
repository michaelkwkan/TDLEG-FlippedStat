# Verify every number/figure in Topic 4.1 v1.4. Run from topic dir.
import itertools
import numpy as np, pandas as pd
d = pd.read_csv("data/tutorial_groups_synthetic.csv")
assert len(d) == 45 and d.score.isna().sum() == 0
exp = {"A": (61,63,68,7,53,72,63.67,5.83,[0,3,9,3,0]),
       "B": (62.5,67,71.5,9,52,85,66.67,10.59,[1,1,9,2,2]),
       "C": (55,61,63,8,51,67,59.8,5.12,[0,6,9,0,0])}
for g,(q1,med,q3,iqr,wlo,whi,mean,sd,counts) in exp.items():
    x = d.loc[d.group==g,"score"].to_numpy(float)
    assert len(x)==15
    assert tuple(np.percentile(x,[25,50,75],method="linear"))==(q1,med,q3)
    assert q3-q1==iqr and round(x.mean(),2)==mean
    assert round(x.std(ddof=1),2)==sd
    lo,hi=q1-1.5*iqr,q3+1.5*iqr
    inside=x[(x>=lo)&(x<=hi)]
    assert (inside.min(),inside.max())==(wlo,whi)
    c,_=np.histogram(x,bins=np.arange(40,91,10))
    assert list(c)==counts and c.sum()==15  # bars sum to n
    # Figure CSVs match recomputation (points/annotations).
    rect=pd.read_csv(f"data/fig_box_{g}.csv",sep=r"\s+")
    assert rect.y.min()==q1 and rect.y.max()==q3
    medf=pd.read_csv(f"data/fig_median_{g}.csv",sep=r"\s+")
    assert set(medf.y)=={med}
    hist=pd.read_csv(f"data/fig_hist_{g}.csv",sep=r"\s+")
    assert list(hist.y)==counts and hist.y.sum()==15
    print(g,"quartiles",q1,med,q3,"IQR",iqr,"fences",lo,hi,
          "whiskers",wlo,whi,"mean",mean,"sd",sd,"counts",counts)
out=pd.read_csv("data/fig_out_B.csv",sep=r"\s+")
assert list(out.y)==[43.0]
for a,b,w,t,p in [("B","A",132,2,.591),("B","C",165,11,.758),
                  ("A","C",154,11,.709)]:
    x=d.loc[d.group==a,"score"].to_numpy(); y=d.loc[d.group==b,"score"].to_numpy()
    assert (x[:,None]>y).sum()==w and (x[:,None]==y).sum()==t
    assert round((w+.5*t)/225,3)==p
    print(a,"beats",b,w,"ties",t,"P",p)
s=pd.read_csv("data/shape_counterexample_synthetic.csv")
for name,sd in [("near_centre",12.47),("pushed_out",15.35)]:
    v=s.loc[s.dataset==name,"value"]
    assert len(v)==9 and v.mean()==60 and round(v.std(ddof=1),2)==sd
    assert tuple(np.percentile(v,[25,50,75],method="linear"))==(50,60,70)
    pts=pd.read_csv(f"data/fig_dot_{name}.csv",sep=r"\s+")
    assert list(pts.x)==list(v)  # plotted points match shipped data
    print(name,"n 9 mean 60 sd",sd,"quartiles 50 60 70")
e=pd.read_csv("data/exercise_groups_synthetic.csv")
for g in "PQR":
    x=e.loc[e.group==g,"score"]
    print("exercise",g,"n",len(x),"mean",round(x.mean(),2),
          "sd",round(x.std(ddof=1),2),
          "quartiles",np.percentile(x,[25,50,75],method="linear"),
          "range",x.max()-x.min())
x=e.loc[e.group=="P","score"].to_numpy(); y=e.loc[e.group=="Q","score"].to_numpy()
w,t=int((x[:,None]>y).sum()),int((x[:,None]==y).sum())
print("exercise P beats Q wins",w,"ties",t,"P",round((w+.5*t)/144,3))
assert (w,t)==(68,3)
print("ALL CHECKS PASSED")
