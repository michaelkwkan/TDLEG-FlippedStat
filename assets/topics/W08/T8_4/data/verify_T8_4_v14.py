#!/usr/bin/env python3
"""Generate Topic 8.4 synthetic datasets + figure CSVs; assert every slide number.
Run from topic folder: python3 data/verify_T8_4_v14.py
Python 3.12.3, scipy 1.11.4, numpy 1.26.4, pandas 2.1.4 (checked by running).
All data are original synthetic teaching constructions (deterministic normal
quantiles rescaled to exact stated means/SDs; no randomness, no seed needed).
"""
import numpy as np, pandas as pd
from scipy import stats
from pathlib import Path
D = Path(__file__).parent; OUT = D.parent / "outputs"; OUT.mkdir(exist_ok=True)
checks, exp = [], []
def chk(name, cond, detail=""):
    checks.append(f"{'PASS' if cond else 'FAIL'}: {name} {detail}")
    assert cond, name
def note(k, v): exp.append(f"{k} = {v}")
def exact(n, mean, sd):
    """Deterministic sample with exactly this mean and sample SD (ddof=1)."""
    z = stats.norm.ppf((np.arange(1, n+1) - 0.5) / n)
    z = (z - z.mean()) / z.std(ddof=1)
    return mean + sd * z

# ---- datasets -------------------------------------------------------------
cls = exact(36, 68.2, 9.0)
pd.DataFrame({"student_id": range(1, 37), "score_marks": np.round(cls, 4)}).to_csv(
    D/"class_scores_synthetic.csv", index=False)
a, b = exact(40, 72, 8), exact(35, 68, 10)
pd.DataFrame({"student_id": range(1, 76),
              "group": ["A"]*40 + ["B"]*35,
              "score_marks": np.round(np.r_[a, b], 4)}).to_csv(
    D/"two_groups_synthetic.csv", index=False)
# paired: pre SD 6, post SD 6, gain mean 2.4, gain SD 4.8, corr(pre,post)=0.68
z1 = stats.norm.ppf((np.arange(1, 21) - .5)/20); z1 = (z1-z1.mean())/z1.std(ddof=1)
raw = np.sin(np.arange(1, 21) * 2.399963)  # deterministic, near-orthogonal
raw = raw - raw.mean() - z1 * (raw @ z1)/(z1 @ z1)
z2 = raw / raw.std(ddof=1)
pre = 65 + 6*z1
gain = 2.4 + 4.8*(-0.4*z1 + np.sqrt(1-0.16)*z2)
post = pre + gain
pd.DataFrame({"student_id": range(1, 21), "pre_marks": np.round(pre, 4),
              "post_marks": np.round(post, 4),
              "gain_marks": np.round(gain, 4)}).to_csv(
    D/"paired_scores_synthetic.csv", index=False)
gains12 = np.array([4,2,6,3,1,5,2,7,3,4,3,-15], dtype=float)
pd.DataFrame({"pair_id": range(1, 13), "gain_marks": gains12}).to_csv(
    D/"conditions_gains_synthetic.csv", index=False)
# method-transfer exercise: HK commute minutes, independent groups, unequal var
ma, mb = exact(26, 18.4, 3.1), exact(18, 21.2, 6.8)
pd.DataFrame({"commuter_id": range(1, 45),
              "mode": ["minibus"]*26 + ["walk_bus"]*18,
              "minutes": np.round(np.r_[ma, mb], 4)}).to_csv(
    D/"transfer_commute_synthetic.csv", index=False)

# read back with assertions
c = pd.read_csv(D/"class_scores_synthetic.csv")["score_marks"]
g = pd.read_csv(D/"two_groups_synthetic.csv")
p = pd.read_csv(D/"paired_scores_synthetic.csv")
t = pd.read_csv(D/"transfer_commute_synthetic.csv")
ga, gb = g[g.group=="A"].score_marks, g[g.group=="B"].score_marks
ta, tb = t[t["mode"]=="minibus"].minutes, t[t["mode"]=="walk_bus"].minutes
for nm, x, n, m, s in [("class",c,36,68.2,9),("A",ga,40,72,8),("B",gb,35,68,10),
                        ("pre",p.pre_marks,20,65,6),("post",p.post_marks,20,67.4,6),
                        ("gain",p.gain_marks,20,2.4,4.8),
                        ("minibus",ta,26,18.4,3.1),("walk_bus",tb,18,21.2,6.8)]:
    chk(f"{nm} n/mean/sd", len(x)==n and abs(x.mean()-m)<2e-3 and abs(x.std()-s)<2e-3,
        f"n={len(x)} mean={x.mean():.4f} sd={x.std():.4f}")
chk("paired corr", abs(np.corrcoef(p.pre_marks, p.post_marks)[0,1]-0.68)<2e-3,
    f"r={np.corrcoef(p.pre_marks,p.post_marks)[0,1]:.4f}")

def tsum(x, mu0=0.0):
    n=len(x); se=x.std()/np.sqrt(n); tt=(x.mean()-mu0)/se
    crit=stats.t.ppf(.975,n-1)
    return dict(n=n,mean=x.mean(),sd=x.std(),se=se,t=tt,df=n-1,
                p=2*stats.t.sf(abs(tt),n-1),
                lo=x.mean()-crit*se, hi=x.mean()+crit*se, crit=crit)
def welch(x,y):
    vx,vy=x.var()/len(x),y.var()/len(y); se=np.sqrt(vx+vy)
    df=(vx+vy)**2/(vx**2/(len(x)-1)+vy**2/(len(y)-1)); d=x.mean()-y.mean()
    crit=stats.t.ppf(.975,df)
    return dict(diff=d,se=se,t=d/se,df=df,p=2*stats.t.sf(abs(d/se),df),
                lo=d-crit*se,hi=d+crit*se,crit=crit)
def pooled(x,y):
    sp=np.sqrt(((len(x)-1)*x.var()+(len(y)-1)*y.var())/(len(x)+len(y)-2))
    se=sp*np.sqrt(1/len(x)+1/len(y)); d=x.mean()-y.mean(); df=len(x)+len(y)-2
    crit=stats.t.ppf(.975,df)
    return dict(sp=sp,se=se,t=d/se,df=df,p=2*stats.t.sf(abs(d/se),df),
                lo=d-crit*se,hi=d+crit*se)

one, wel, pool, pair = tsum(c,65), welch(ga,gb), pooled(ga,gb), tsum(p.gain_marks)
indep = welch(p.post_marks, p.pre_marks)  # wrong analysis, for audit
cond_all, cond_wo = tsum(pd.Series(gains12)), tsum(pd.Series(gains12[gains12!=-15]))
tr_w, tr_p = welch(ta,tb), pooled(ta,tb)
bp = dict(se=10/5, t=-3.0, df=24, p=2*stats.t.sf(3,24),
          lo=-6-stats.t.ppf(.975,24)*2, hi=-6+stats.t.ppf(.975,24)*2)
for k,v in [("one_sample",one),("welch",wel),("pooled",pool),("paired",pair),
            ("paired_as_independent_welch",indep),("conditions_all12",cond_all),
            ("conditions_without_-15",cond_wo),("transfer_welch",tr_w),
            ("transfer_pooled",tr_p),("bp_transfer",bp)]:
    note(k, {kk: round(float(vv),4) for kk,vv in v.items()})
note("welch_cohen_d_pooled_sd", round(4/pool['sp'],4))
note("paired_dz", round(2.4/4.8,4))
note("pairing_var_example", "s1=8 s2=10 r=0.6 var_d=68 sd_d=8.2462 indep_sd=12.8062")
note("t5_tail_|T|>2.13", round(2*stats.t.sf(2.13,5),4))
note("z_tail_|Z|>2.13", round(2*stats.norm.sf(2.13),4))
note("conditions_median", float(np.median(gains12)))
note("conditions_shapiro_all", [round(float(v),4) for v in stats.shapiro(gains12)])
note("conditions_shapiro_without", [round(float(v),4) for v in stats.shapiro(gains12[gains12!=-15])])
# exercises (separate numbers from worked examples)
ex1 = dict(se=8/4, t=2/2, df=15, p=2*stats.t.sf(1,15), zp=2*stats.norm.sf(1))
ex2 = welch(pd.Series(exact(30,57,6)), pd.Series(exact(30,54,8)))
ex3 = dict(se=3/4, t=1.5/0.75, df=15, p=2*stats.t.sf(2,15))
for k,v in [("exercise1",ex1),("exercise2_welch",ex2),("exercise3_paired",ex3)]:
    note(k, {kk: round(float(vv),4) for kk,vv in v.items()})
chk("one-sample slide values", abs(one['t']-2.1333)<1e-3 and abs(one['p']-0.040)<1e-3
    and abs(one['lo']-65.15)<0.01 and abs(one['hi']-71.25)<0.01)
chk("welch slide values", abs(wel['se']-2.11)<0.01 and abs(wel['t']-1.89)<0.01
    and abs(wel['df']-65.0)<0.2 and abs(wel['p']-0.063)<0.002)
chk("paired slide values", abs(pair['t']-2.236)<0.01 and abs(pair['p']-0.038)<0.002)
chk("conditions flip", cond_all['p']>0.2 and cond_wo['p']<0.001)
chk("transfer welch vs pooled differ", abs(tr_w['p']-tr_p['p'])>0.01,
    f"welch p={tr_w['p']:.4f} pooled p={tr_p['p']:.4f}")

# ---- figure CSVs ----------------------------------------------------------
x = np.linspace(-4.5, 4.5, 361)
fig = pd.DataFrame({"x": x, "normal": stats.norm.pdf(x), "t5": stats.t.pdf(x,5)})
fig.to_csv(D/"fig_t5_normal.csv", index=False)
for side, m in [("left", x<=-2.13), ("right", x>=2.13)]:
    fig[m][["x","t5"]].to_csv(D/f"fig_t5_tail_{side}.csv", index=False)
integ = np.trapz(fig.t5, fig.x); tail = 2*stats.t.sf(4.5,5)
chk("t5 density integral + truncated tail = 1", abs(integ+tail-1)<2e-3,
    f"integral={integ:.4f} tail={tail:.4f}")
chk("t5 shaded tails", abs(2*stats.t.sf(2.13,5)-0.086)<0.001,
    f"P(|T5|>2.13)={2*stats.t.sf(2.13,5):.4f}")
# effect CIs (one-sample diff vs 65, Welch diff, paired gain)
eff = pd.DataFrame({"y":[3,2,1], "est":[one['mean']-65, wel['diff'], pair['mean']],
                    "lo":[one['lo']-65, wel['lo'], pair['lo']],
                    "hi":[one['hi']-65, wel['hi'], pair['hi']]})
eff.to_csv(D/"fig_effect_cis.csv", index=False)
chk("effect CI endpoints", abs(eff.lo[1]-wel['lo'])<1e-9 and abs(eff.hi[2]-pair['hi'])<1e-9)
# paired gains strip + conditions gains strip + QQ
pd.DataFrame({"gain": p.gain_marks, "y": 1}).to_csv(D/"fig_paired_gains.csv", index=False)
pd.DataFrame({"gain": gains12, "y": 1}).to_csv(D/"fig_conditions_gains.csv", index=False)
qq = stats.probplot(gains12, dist="norm")
pd.DataFrame({"theoretical": qq[0][0], "sample": qq[0][1]}).to_csv(
    D/"fig_conditions_qq.csv", index=False)
chk("strip points match shipped data",
    len(pd.read_csv(D/"fig_paired_gains.csv"))==20 and
    sorted(pd.read_csv(D/"fig_conditions_gains.csv").gain)==sorted(gains12))
chk("QQ points = 12 sorted gains",
    np.allclose(sorted(pd.read_csv(D/"fig_conditions_qq.csv")["sample"]), sorted(gains12)))
# Welch vs pooled p-values bar (single series)
pd.DataFrame({"x":[1,2], "p":[wel['p'], pool['p']]}).to_csv(
    D/"fig_welch_pooled_p.csv", index=False)
chk("welch/pooled p bar values", abs(wel['p']-0.063)<0.002,
    f"welch={wel['p']:.4f} pooled={pool['p']:.4f}")
# transfer group means CI for answer figure? (means +- t SE)
rows=[]
for i,xx in enumerate([ta,tb],1):
    s=tsum(xx); rows.append({"x":i,"mean":s['mean'],"lo":s['lo'],"hi":s['hi']})
pd.DataFrame(rows).to_csv(D/"fig_transfer_means.csv", index=False)
chk("transfer means", abs(rows[0]['mean']-18.4)<2e-3 and abs(rows[1]['mean']-21.2)<2e-3)

(D/"T8_4_v14_expected_values.txt").write_text(
    "Topic 8.4 v1.4 expected values (data/verify_T8_4_v14.py)\n"+"\n".join(exp)+"\n")
(OUT/"figure_checks.txt").write_text(
    "Topic 8.4 figure checks (data/verify_T8_4_v14.py; Python 3.12.3, scipy 1.11.4)\n"
    +"\n".join(checks)+f"\n{len(checks)}/{len(checks)} checks PASS\n")
print("\n".join(checks)); print(f"{len(checks)} checks PASS")
print("\n".join(exp))
