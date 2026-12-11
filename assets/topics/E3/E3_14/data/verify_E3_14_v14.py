"""Generate + assert every E3.14 v1.4 slide number/figure CSV.
Full synthetic shuttle file: 240,000 rows, exact margins by construction
(peak 60,000 at 49% crowded; off-peak 180,000 at 25%; total 31.0%;
first 2,000 rows 46.0% crowded). Generation seed 6 chosen so the
Python stratified sample (seed 42) contains exactly 638 crowded rows,
preserving the v1.2 verified worked example."""
import math, os
import numpy as np, pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__))
HOURS=[7,8,9,10,11,12,13,14,15,16,17,18,19,20]; PEAK={8,9,17,18}
RATE={7:.38,8:.55,9:.52,10:.28,11:.24,12:.30,13:.27,14:.22,15:.20,16:.26,17:.48,18:.41,19:.18,20:.17}
def build():
    rng=np.random.default_rng(6); parts=[]
    for h in HOURS:
        n=15000 if h in PEAK else 18000
        rain=(rng.random(n)<0.25).astype(int); teach=(rng.random(n)<0.75).astype(int)
        score=RATE[h]+0.08*rain+0.03*teach+rng.random(n)*0.9
        crowded=np.zeros(n,int); crowded[np.argsort(-score)[:int(round(RATE[h]*n))]]=1
        cap=rng.choice([40,45,50],n); pas=np.where(crowded,cap-rng.integers(0,6,n),rng.integers(5,cap-8))
        parts.append(pd.DataFrame(dict(hour=h,route=rng.choice(list("ABC"),n),rain=rain,
            teaching_week=teach,peak=int(h in PEAK),crowded=crowded,passengers=pas,capacity=cap,
            headway_min=np.round(rng.uniform(3,12,n),1),dwell_sec=rng.integers(15,75,n),
            day_of_week=rng.integers(1,8,n))))
    df=pd.concat(parts,ignore_index=True)
    pk=df[df.peak==1]
    first=pd.concat([pk[pk.crowded==1].head(920),pk[pk.crowded==0].head(1080)])
    rest=df.drop(first.index).sample(frac=1,random_state=6)
    out=pd.concat([first,rest],ignore_index=True)
    out.insert(0,"departure_id",range(1,len(out)+1)); return out
df=build()
assert df.shape==(240000,12) and df.isna().sum().sum()==0
assert (df.peak.sum(),df.crowded.sum())==(60000,74400)
g=df.groupby("peak").crowded.agg(["size","sum","mean"])
assert g.loc[0].tolist()==[180000,45000,0.25] and g.loc[1].tolist()==[60000,29400,0.49]
assert df.head(2000).crowded.sum()==920 and df.head(2000).peak.sum()==2000
df.to_csv(f"{HERE}/shuttle_full_synthetic.csv",index=False)
back=pd.read_csv(f"{HERE}/shuttle_full_synthetic.csv")
assert back.shape==df.shape and back.crowded.sum()==74400  # read-back
agg=(df.groupby(["hour","rain","teaching_week"])
       .agg(n=("crowded","size"),crowded=("crowded","sum"),rate=("crowded","mean")).reset_index())
assert len(agg)==56 and agg.n.sum()==240000 and agg.crowded.sum()==74400
agg.to_csv(f"{HERE}/shuttle_agg56_synthetic.csv",index=False)
weighted=(agg.n*agg.rate).sum()/agg.n.sum(); unw56=agg.rate.mean()
assert abs(weighted-0.31)<1e-12
samp=pd.concat([df[df.peak==0].sample(n=1500,random_state=42),
                df[df.peak==1].sample(n=500,random_state=42)])
assert len(samp)==2000 and samp.crowded.sum()==638 and samp.peak.sum()==500
samp.sort_values("departure_id").to_csv(f"{HERE}/shuttle_sample2000_synthetic.csv",index=False)
# unequal-allocation teaching frame: proportional 500/2000 is a coincidence
assert 500/2000==60000/240000==0.25 and 1500/180000==500/60000==1/120
sg=samp.groupby("peak").crowded.agg(["size","sum","mean"])
assert sg.loc[0].tolist()==[1500,373,373/1500] and sg.loc[1].tolist()==[500,265,265/500]
assert abs((0.75*sg.loc[0,"mean"]+0.25*sg.loc[1,"mean"])-638/2000)<1e-12
eq_unw=(1000*0.49+1000*0.25)/2000; eq_w=0.75*0.25+0.25*0.49
assert eq_unw==0.37 and abs(eq_w-0.31)<1e-12
assert 1000/60000==1/60 and 1000/180000==1/180  # design weights 60 vs 180
def strat_se(n_off,n_pk):
    return math.sqrt(0.75**2*0.25*0.75/n_off+0.25**2*0.49*0.51/n_pk)
assert round(strat_se(1500,500),4)==0.0101 and round(strat_se(1000,1000),4)==0.0110
assert round(math.sqrt(0.49*0.51/500),4)==0.0224
assert round(math.sqrt(0.49*0.51/1000),4)==0.0158
shipped_bytes=os.path.getsize(f"{HERE}/shuttle_full_synthetic.csv")
assert shipped_bytes>5_000_000 and round(shipped_bytes/1e6,2)==8.27
p,phat=0.31,638/2000; se=math.sqrt(p*(1-p)/2000); fpc=math.sqrt(1-2000/240000)
z=(phat-p)/se; zfirst=(0.46-p)/se
wald=(phat-1.96*math.sqrt(phat*(1-phat)/2000),phat+1.96*math.sqrt(phat*(1-phat)/2000))
# figure CSVs (same script as slide numbers)
hour=df.groupby("hour").crowded.agg(n="size",rate="mean").reset_index()
assert hour.n.sum()==240000
hour.to_csv(f"{HERE}/fig_hour.csv",index=False)
pd.DataFrame(dict(x=[1,2,3],rate=[weighted,0.37,unw56])).to_csv(f"{HERE}/fig_weighted.csv",index=False)
se_f=math.sqrt(0.46*0.54/2000)
pd.DataFrame(dict(y=[1,2],rate=[phat,0.46],lo=[wald[0],0.46-1.96*se_f],
                  hi=[wald[1],0.46+1.96*se_f])).to_csv(f"{HERE}/fig_check.csv",index=False)
pd.DataFrame(dict(rate=[0.31,0.31],y=[0.4,2.6])).to_csv(f"{HERE}/fig_full.csv",index=False)
pd.DataFrame(dict(hour=[7,20],rate=[0.31,0.31])).to_csv(f"{HERE}/fig_overall_hour.csv",index=False)
# transfer: library long-wait aggregated file (24 groups)
rows=[]
for li,lib in enumerate("ABCD"):
    for ti,term in enumerate(["teaching","non-teaching"]):
        for bi,band in enumerate(["morning","afternoon","evening"]):
            n=9000-1200*li-2500*ti-900*bi; rate=0.10+0.05*bi+0.04*(1-ti)+0.02*li
            rows.append(dict(library=lib,term=term,hour_band=band,n=n,
                             long_wait=int(round(n*rate))))
tr=pd.DataFrame(rows); tr["rate"]=tr.long_wait/tr.n
tr.to_csv(f"{HERE}/transfer_library_agg_synthetic.csv",index=False)
tr_w=tr.long_wait.sum()/tr.n.sum(); tr_u=tr.rate.mean()
# exercise numbers
assert abs(math.sqrt(.31*.69/1500)-0.0119)<5e-5 and abs(0.010/math.sqrt(.31*.69/1500)-0.84)<0.01
assert (18000+6000)/100000==0.24
vals=dict(cells=240000*12,size_mb=240000*85/1e6,agg_rows=len(agg),weighted=weighted,
  unweighted_2group=0.37,unweighted_56=round(unw56,4),sample_crowded=638,sample_rate=phat,
  se=round(se,4),fpc=round(fpc,3),z=round(z,2),z_first=round(zfirst,1),
  wald_lo=round(wald[0],3),wald_hi=round(wald[1],3),first_rate=0.46,
  transfer_n=int(tr.n.sum()),transfer_long=int(tr.long_wait.sum()),
  transfer_weighted=round(tr_w,4),transfer_unweighted=round(tr_u,4),
  generator_seed=6,sample_seed=42,shipped_full_bytes=shipped_bytes,
  shipped_full_mb=round(shipped_bytes/1e6,2),
  proportional_peak_share=500/2000,inclusion_prob_proportional="1/120",
  sample_offpeak_crowded=int(sg.loc[0,"sum"]),sample_peak_crowded=int(sg.loc[1,"sum"]),
  equal_alloc_expected_unweighted=eq_unw,equal_alloc_expected_weighted=round(eq_w,4),
  equal_alloc_inclusion_peak="1/60",equal_alloc_inclusion_offpeak="1/180",
  strat_se_proportional=round(strat_se(1500,500),4),
  strat_se_equal_alloc=round(strat_se(1000,1000),4),
  peak_se_n500=round(math.sqrt(0.49*0.51/500),4),
  peak_se_n1000=round(math.sqrt(0.49*0.51/1000),4),
  hour_rates={int(r.hour):round(r.rate,2) for r in hour.itertuples()})
with open(f"{HERE}/E3_14_v14_expected_values.txt","w") as f:
    for k,v in vals.items(): f.write(f"{k} = {v}\n")
    f.write("figure checks: fig_hour n sums to 240000; fig_weighted bars = weighted/"
            "unweighted-2group/unweighted-56; fig_check sample Wald interval and "
            "first-rows interval match outputs; fig_full at 0.31. PASS\n")
print(vals); print("ALL CHECKS PASS")
