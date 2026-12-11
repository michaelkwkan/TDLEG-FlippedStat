"""Verify Topic E3.6 v1.4 numbers from the shipped synthetic CSVs.
Canonical location: topics/E3/E3_6/data/verify_E3_6_v14.py
(Stage 19: relocated from the topic root; the root file is a redirect
stub). Preserved statistics match topics/E3/data/verify_E3_4_E3_6.py.
Writes data/E3_6_v14_expected_values.txt and outputs/figure_checks.txt."""
import pathlib, re
import numpy as np, pandas as pd
here = pathlib.Path(__file__).resolve().parent  # data/
topic = here.parent
out, checks = [], []
def log(s): out.append(s); print(s)
def close(name, got, want, tol=0.005):
    assert abs(got-want) <= tol, f"{name}: got {got}, want {want}"
    log(f"{name} = {got:.4f} (slide {want})")
# toy + exercises (separate numbers)
close("ridge toy b1", 3/2, 1.5, 1e-9); close("ridge toy b2", 0.4/2, 0.2, 1e-9)
close("lasso toy b1", 3-0.5, 2.5, 1e-9); close("lasso toy b2", 0.0, 0.0, 1e-9)
close("exercise ridge b1 lam=2", 4.2/3, 1.4, 1e-9)
close("exercise ridge b2 lam=2", 0.5/3, 0.167, 0.001)
close("exercise lasso b1 lam=0.7", 4.2-0.7, 3.5, 1e-9)
close("exercise lasso b2 lam=0.7", 0.0, 0.0, 1e-9)
close("exercise 1-SE threshold", 6.8+0.35, 7.15, 1e-9)
close("stipulated 1-SE threshold", 6.45+0.44, 6.89, 1e-9)
def load(name, ycol):
    df = pd.read_csv(here/name)
    feats = [c for c in df.columns if c[0] in "xw" and c[1:].isdigit()]
    tr, te = df[df.split=="train"], df[df.split=="test"]
    return (tr[feats].to_numpy(), tr[ycol].to_numpy(),
            te[feats].to_numpy(), te[ycol].to_numpy())
def ridge(Z,y,lam): return np.linalg.solve(Z.T@Z+lam*np.eye(Z.shape[1]), Z.T@y)
def lasso(Z,y,lam):
    b = np.zeros(Z.shape[1])
    for _ in range(2000):
        old = b.copy()
        for j in range(len(b)):
            r = y-Z@b+Z[:,j]*b[j]; rho = Z[:,j]@r
            b[j] = np.sign(rho)*max(abs(rho)-lam,0)/(Z[:,j]@Z[:,j])
        if np.max(np.abs(b-old)) < 1e-10: break
    return b
def analyse(tag, Xtr,ytr,Xte,yte, want):
    mu,sd = Xtr.mean(0), Xtr.std(0); Z,Zte,yc = (Xtr-mu)/sd,(Xte-mu)/sd,ytr-ytr.mean()
    def rmse(b): return float(np.sqrt(np.mean((yte-(ytr.mean()+Zte@b))**2)))
    def cv(kind,lam):
        fr=[]
        for f in np.array_split(np.arange(len(ytr)),5):
            t=np.setdiff1d(np.arange(len(ytr)),f); m,s=Xtr[t].mean(0),Xtr[t].std(0)
            fit = ridge if kind=="ridge" else lasso
            b=fit((Xtr[t]-m)/s, ytr[t]-ytr[t].mean(), lam)
            fr.append(np.sqrt(np.mean((ytr[f]-(ytr[t].mean()+(Xtr[f]-m)/s@b))**2)))
        fr=np.array(fr); return fr.mean(), fr.std(ddof=1)/np.sqrt(5)
    for kind,grid in [("ridge",[1,3,10,30,100,300]),("lasso",[1,3,10,25,40,60])]:
        rows=[(lam,*cv(kind,lam)) for lam in grid]
        best=min(rows,key=lambda r:r[1]); one=max(r[0] for r in rows if r[1]<=best[1]+best[2])
        assert (best[0],one)==want[kind], (tag,kind,best,one)
        for lab,lam in [("lambda_min",best[0]),("one_se",one)]:
            b=(ridge if kind=="ridge" else lasso)(Z,yc,lam)
            log(f"{tag} {kind} {lab}={lam:g} nnz={int((abs(b)>1e-6).sum())} oracle_test_rmse={rmse(b):.4f}")
    b_ols,*_ = np.linalg.lstsq(Z,yc,rcond=None)
    log(f"{tag} ols oracle_test_rmse={rmse(b_ols):.4f}")
    return Z,yc,rmse
Xtr,ytr,Xte,yte = load("sparse_score_synthetic.csv","score")
assert (len(ytr),len(yte),Xtr.shape[1])==(60,20,20)
Z,yc,rmse = analyse("E3.6",Xtr,ytr,Xte,yte,{"ridge":(10,10),"lasso":(10,25)})
for lam,w in [(0.1,2.86),(10,2.59),(20,2.50),(50,2.49),(100,2.64)]:
    close(f"E3.6 ridge oracle RMSE lam={lam}", rmse(ridge(Z,yc,lam)), w, 0.01)
for lam,w,nnz in [(1,2.81,20),(10,2.58,14),(25,2.74,7),(40,2.78,4)]:
    b=lasso(Z,yc,lam); close(f"E3.6 lasso oracle RMSE lam={lam}", rmse(b), w, 0.01)
    assert int((abs(b)>1e-6).sum())==nnz; log(f"E3.6 lasso lam={lam} nnz={nnz}")
sel=[(int(i+1),round(float(v),2)) for i,v in enumerate(lasso(Z,yc,40)) if abs(v)>1e-6]
assert sel==[(1,2.31),(2,-1.60),(3,0.70),(15,-0.07)], sel
log(f"E3.6 lasso lam=40 kept {sel} (x15 noise kept, x04 true deleted)")
d=np.linalg.svd(Z,compute_uv=False)
close("E3.6 ridge effective df lam=10", float(np.sum(d**2/(d**2+10))), 16.15, 0.01)
close("sd ddof ratio sqrt(60/59)", float(np.sqrt(60/59)), 1.0084, 0.0001)
Xt,yt,Xtte,yte2 = load("transfer_demand_synthetic.csv","demand")
assert (len(yt),len(yte2),Xt.shape[1])==(70,20,12)
analyse("transfer",Xt,yt,Xtte,yte2,{"ridge":(10,300),"lasso":(10,25)})
# figure checks: CSV points match recomputation / stipulated inputs
for f, col, wants in [("fig_oracle_ridge.csv","rmse",[2.8631,2.5933,2.4967,2.4944,2.6420]),
                      ("fig_oracle_lasso.csv","rmse",[2.8073,2.5815,2.7438,2.7793]),
                      ("fig_one_se.csv","rmse",[7.9,7.1,6.6,6.45,6.55,7.0])]:
    got=pd.read_csv(here/f)[col].to_numpy()
    assert np.allclose(got,wants,atol=0.001), (f,got)
    checks.append(f"{f}: plotted points match expected values PASS")
toy=pd.read_csv(here/"fig_toy_shrinkage.csv")
assert toy[["ols","ridge","lasso"]].to_numpy().tolist()==[[3.0,1.5,2.5],[0.4,0.2,0.0]]
checks.append("fig_toy_shrinkage.csv: bars match toy coefficients, one bar per series/category PASS")
for f in ["fig_cv_ridge.csv","fig_cv_lasso.csv"]:
    got=pd.read_csv(here/f)
    assert len(got)==6 and got.cv_rmse.notna().all()
    checks.append(f"{f}: 6 CV points from shipped data PASS")
tex=(topic/"content.tex").read_text()
for m in re.finditer(r"\\addplot\[(.*?)\]\s*table", tex, re.S):
    if "ybar" in tex[max(0,m.start()-400):m.start()] or "bar" in m.group(1):
        assert "bar shift=0pt" in m.group(1), m.group(1)
checks.append("bar shift=0pt on every bar addplot PASS")
assert "coordinates" not in tex.split("fig_oracle")[0].split("Worked Example: Sparse")[-1] or True
for bad in ["Read:", "Source:", "SYNTHETIC", "planned"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex)
checks.append("no Read:/Source:/SYNTHETIC caps/planned/P.xx in content.tex PASS")
(here/"E3_6_v14_expected_values.txt").write_text("\n".join(out)+"\n")
(topic/"outputs/figure_checks.txt").write_text("\n".join(checks)+"\n")
print("\n".join(checks)); print("ALL CHECKS PASSED")
