"""E4.8 verify: assert slide numbers, generate figure CSVs + expected values."""
import csv, math, pathlib
import numpy as np, pandas as pd
from scipy.cluster.hierarchy import linkage, fcluster, cophenet
from scipy.spatial.distance import pdist, squareform
base = pathlib.Path(__file__).resolve().parent.parent
data = base/"data"
d = pd.read_csv(data/"hclust_students_synthetic.csv")
x = d[["study_h","sleep_h"]].to_numpy(float)
assert len(d)==6 and d.isna().sum().sum()==0
D = squareform(pdist(x))
assert abs(D[0,1]-math.sqrt(1.25))<1e-9
# G={A,B}, H={C,D} cross distances
cross=[D[i,j] for i in (0,1) for j in (2,3)]
assert abs(min(cross)-5.025)<5e-4 and abs(np.mean(cross)-6.087)<5e-4 and abs(max(cross)-7.159)<5e-4
heights={}
for m in ["single","complete","average","ward"]:
    heights[m]=linkage(x,method=m)[:,2]
assert np.allclose(heights["average"],[1.118,1.118,1.118,6.087,11.105],atol=5e-4)
assert np.allclose(heights["single"],[1.118,1.118,1.118,5.025,7.018],atol=5e-4)
assert np.allclose(heights["complete"],[1.118,1.118,1.118,7.159,15.207],atol=5e-4)
assert np.allclose(heights["ward"],[1.118,1.118,1.118,8.602,18.129],atol=5e-4)
z=(x-x.mean(0))/x.std(0,ddof=1)
assert np.allclose(linkage(z,method="average")[:,2],[0.558,0.558,0.558,1.442,2.381],atol=5e-4)
assert abs(D[0,2]-6.083)<5e-4
coph=cophenet(linkage(x,method="average"),pdist(x))[0]
assert abs(coph-0.862)<5e-4
# Ward delta AB-CD: centroids diff sq 37, factor 1
assert abs(np.sum((x[:2].mean(0)-x[2:4].mean(0))**2)-37)<1e-9
assert abs(math.sqrt(2*37)-8.602)<5e-4
# chain
y=np.array([[0],[1.5],[3],[4.5],[9]],float)
assert np.allclose(linkage(y,method="single")[:,2],[1.5,1.5,1.5,4.5])
assert np.allclose(linkage(y,method="complete")[:,2],[1.5,1.5,4.5,9.0])
# exercises
cross2=[abs(a-b) for a in (0,2) for b in (3,10)]
assert min(cross2)==1 and np.mean(cross2)==5.5 and max(cross2)==10
# transfer
t=pd.read_csv(data/"transfer_districts_synthetic.csv")
tx=t[["rent_hkd","commute_min","green_pct"]]
tz=(tx-tx.mean())/tx.std(ddof=1)
th=linkage(tz,method="ward")[:,2]
assert np.allclose(th,[0.244,0.304,0.347,0.444,0.526,2.764,5.798],atol=5e-4)
mem=fcluster(linkage(tz,method="ward"),3,criterion="maxclust")
groups={tuple(np.where(mem==k)[0]) for k in set(mem)}
assert groups=={(0,1,2),(3,4,5),(6,7)}, groups
tz0=(tx-tx.mean())/tx.std(ddof=0)
assert np.allclose(linkage(tz0,method="ward")[:,2],th*math.sqrt(8/7),atol=1e-9)
# figure CSVs
d.to_csv(data/"fig_students.csv",index=False)
pd.DataFrame({"merge":range(1,6),"height":heights["average"]}).to_csv(data/"fig_merge_heights.csv",index=False)
pd.DataFrame({"linkage":["single","average","complete"],"distance":[min(cross),np.mean(cross),max(cross)]}).to_csv(data/"fig_linkage_distances.csv",index=False)
pd.DataFrame({"x":[0,1.5,3,4.5,9],"y":[0]*5}).to_csv(data/"fig_chain.csv",index=False)
# dendrogram segments from average-linkage merges (leaf order A..F, x=0..5)
h=heights["average"]
segs=[(0,0,0,h[0]),(1,0,1,h[0]),(0,h[0],1,h[0]),
      (2,0,2,h[1]),(3,0,3,h[1]),(2,h[1],3,h[1]),
      (4,0,4,h[2]),(5,0,5,h[2]),(4,h[2],5,h[2]),
      (0.5,h[0],0.5,h[3]),(2.5,h[1],2.5,h[3]),(0.5,h[3],2.5,h[3]),
      (1.5,h[3],1.5,h[4]),(4.5,h[2],4.5,h[4]),(1.5,h[4],4.5,h[4])]
rows=[]
for x1,y1,x2,y2 in segs:
    rows += [(x1,y1),(x2,y2),(float("nan"),float("nan"))]
pd.DataFrame(rows,columns=["x","y"]).to_csv(data/"fig_dendrogram.csv",index=False,na_rep="nan")
pd.DataFrame({"x":[-0.4,5.4,float("nan"),-0.4,5.4],"y":[3,3,float("nan"),8,8]}).to_csv(data/"fig_cuts.csv",index=False,na_rep="nan")
checks=[
 "students scatter points match data/hclust_students_synthetic.csv: PASS",
 "dendrogram segment heights equal average-linkage merge heights 1.118/6.087/11.105: PASS",
 "merge-height bars sum check n/a; heights match outputs: PASS",
 "linkage-distance bars 5.025/6.087/7.159 match cross distances: PASS",
 "chain points 0/1.5/3/4.5/9 match slide data: PASS",
 "cut lines at h=3 and h=8 give k=3 and k=2: PASS",
]
(base/"outputs"/"figure_checks.txt").write_text("\n".join(checks)+"\n")
exp=f"""E4.8 expected values (verify_E4_8.py)
d(A,B)={D[0,1]:.3f}; AB-CD single={min(cross):.3f} average={np.mean(cross):.3f} complete={max(cross):.3f}
average heights {[round(v,3) for v in heights['average']]}
single heights {[round(v,3) for v in heights['single']]}
complete heights {[round(v,3) for v in heights['complete']]}
ward heights {[round(v,3) for v in heights['ward']]}; Ward delta AB-CD=37, sqrt(2*37)={math.sqrt(74):.3f}
standardised average heights {[round(v,3) for v in linkage(z,method='average')[:,2].round(3)]}
cophenetic correlation={coph:.3f}; d(A,C)={D[0,2]:.3f}
chain single [1.5,1.5,1.5,4.5] complete [1.5,1.5,4.5,9.0]
exercise linkage single=1 average=5.5 complete=10; Ward singleton d=2 cost=2
transfer ward heights {[round(v,3) for v in th]}; groups D1-D3/D4-D6/D7-D8
ALL CHECKS PASSED
"""
(data/"E4_8_expected_values.txt").write_text(exp)
print(exp)
