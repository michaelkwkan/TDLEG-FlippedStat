#!/usr/bin/env python3
"""Topic 9.5 v1.4: regenerate shipped synthetic data + figure CSVs; assert every slide number.
Python 3.12.3. Deterministic construction (symmetric pairs), no RNG in analysis."""
import csv, math, os
from statistics import NormalDist
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE)
nd = NormalDist()
def wcsv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
def approx(a, b, tol=5e-4): assert abs(a-b) < tol, (a, b)

# --- synthetic paired gains: symmetric pairs give exact mean/SD by construction ---
d_main = [0.0,2.0,2.0,2.0,2.0,6.0,8.0,8.5,9.0,9.5,10.5,10.5,11.5,12.5,14.0,16.5,17.0,21.5,24.0]
gains = [8.0-d for d in d_main] + [8.0+d for d in d_main]          # 38 completers
order = [5,22,0,31,14,37,9,18,27,3,34,12,24,7,29,16,1,36,20,10,33,6,25,15,30,2,19,35,11,28,4,23,17,32,8,26,13,21]
gains = [gains[i] for i in order]
rows, gi = [], 0
for i in range(1, 45):                                            # 44 starters, 6 missing (-999)
    if i in (4, 11, 19, 27, 35, 42): rows.append([f"L{i:02d}", -999])
    else: rows.append([f"L{i:02d}", f"{gains[gi]:.1f}"]); gi += 1
assert gi == 38
wcsv(f"{HERE}/postcheck_gains_synthetic.csv", ["learner_id","gain_points"], rows)
d_tr = [0.0,0.0,1.5,2.5,4.5,4.5,5.5,5.5,6.0,6.5,7.0,7.0,8.5,11.5,12.5,13.0,15.0,15.5,17.0,19.5]
tg = [5.0-d for d in d_tr] + [5.0+d for d in d_tr]                # 40 completers
torder = [(7*i) % 40 for i in range(40)]; assert len(set(torder)) == 40
tg = [tg[i] for i in torder]; rows, gi = [], 0
for i in range(1, 47):                                            # 46 starters, 6 missing
    if i in (6, 14, 22, 30, 38, 45): rows.append([f"T{i:02d}", -999])
    else: rows.append([f"T{i:02d}", f"{tg[gi]:.1f}"]); gi += 1
assert gi == 40
wcsv(f"{HERE}/transfer_gains_synthetic.csv", ["learner_id","gain_points"], rows)

def summ(vals):
    n=len(vals); m=sum(vals)/n; sd=math.sqrt(sum((v-m)**2 for v in vals)/(n-1))
    return n,m,sd
n,m,sd = summ(gains); assert (n,round(m,10),round(sd,10))==(38,8.0,12.0)
tn,tm,tsd = summ(tg); assert (tn,round(tm,10),round(tsd,10))==(40,5.0,10.0)
# t critical values by bisection on Student-t CDF (via incomplete beta identity-free numeric integration)
def t_pdf(x,df): return math.gamma((df+1)/2)/(math.sqrt(df*math.pi)*math.gamma(df/2))*(1+x*x/df)**(-(df+1)/2)
def t_cdf(x,df):
    N=4000; a,b=0.0,x; h=(b-a)/N
    s=t_pdf(a,df)+t_pdf(b,df)+sum((4 if i%2 else 2)*t_pdf(a+i*h,df) for i in range(1,N))
    return 0.5+s*h/3
def t_crit(df):
    lo,hi=0.0,5.0
    for _ in range(40):
        mid=(lo+hi)/2
        if t_cdf(mid,df)<0.975: lo=mid
        else: hi=mid
    return (lo+hi)/2
t37,t39,t15,t48 = t_crit(37),t_crit(39),t_crit(15),t_crit(48)
approx(t37,2.0262,2e-3); approx(t39,2.0227,2e-3); approx(t15,2.1314,2e-3); approx(t48,2.0106,2e-3)
se_gain=12/math.sqrt(38); ci_gain=(8-t37*se_gain, 8+t37*se_gain)
approx(ci_gain[0],4.055,5e-3); approx(ci_gain[1],11.945,5e-3)   # slides: 4.1 to 11.9
se_tr=10/math.sqrt(40); ci_tr=(5-t39*se_tr, 5+t39*se_tr)
approx(ci_tr[0],1.802,5e-3); approx(ci_tr[1],8.198,5e-3)
approx(6/44,0.13636,1e-4); approx(6/46,0.13043,1e-4)             # attrition 13.6%, 13.0%

# --- exam item numbers (Items 1-8) ---
assert 12/math.sqrt(36)==2 and (53-50)/2==1.5
approx(1-nd.cdf(1.5),0.0668,1e-4); approx(nd.cdf(1.5),0.9332,1e-4); assert (53-50)/12==0.25
assert 8/math.sqrt(16)==2; approx(2.131*2,4.262,1e-9)
approx(82-4.262,77.738,1e-9); approx(82+4.262,86.262,1e-9)      # (77.74, 86.26)
phat=7/50; se_p=math.sqrt(phat*(1-phat)/50); approx(se_p,0.0491,1e-4)
wald=(phat-1.96*se_p, phat+1.96*se_p); approx(wald[0],0.0438,1e-4); approx(wald[1],0.2362,1e-4)
z=1.96; den=1+z*z/50; cen=(phat+z*z/100)/den
half=z*math.sqrt(phat*(1-phat)/50+z*z/(4*50*50))/den
wilson=(cen-half,cen+half); approx(wilson[0],0.0695,1e-4); approx(wilson[1],0.2619,1e-4)
se_w=math.sqrt(25/25+25/25); approx(se_w,1.4142,1e-4); approx(3/se_w,2.1213,1e-4)
approx(3-2.011*se_w,0.156,2e-3); approx(3+2.011*se_w,5.844,2e-3) # (0.16, 5.84) Welch, df=48 here
assert 1-0.80==0.20000000000000007 or abs(1-0.8-0.2)<1e-12
chi2=4*(25/25); assert chi2==4.0
# chi-square df1 p = 2(1-Phi(sqrt(chi2)))
approx(2*(1-nd.cdf(2.0)),0.0455,1e-4)
# Yates-corrected (R/Python default for 2x2): (|O-E|-0.5)^2/E per cell
chi2_y=4*(4.5**2/25); approx(chi2_y,3.24,1e-9); approx(2*(1-nd.cdf(math.sqrt(chi2_y))),0.0719,1e-4)
assert 120/2==60 and 270/27==10 and 60/10==6.0
approx(0.05/3,0.0167,1e-4); approx(1-0.95**3,0.1426,1e-4)
approx((1.96*0.5/0.04)**2,600.25,1e-9); assert math.ceil(600.25)==601
approx(1.96**2*0.2*0.8/0.04**2,384.16,1e-9); assert math.ceil(384.16)==385
marks=[10,30,25,15,20]; assert sum(marks)==100; assert 5+60+5==70
approx(1-0.95**10,0.4013,1e-4); assert 0.05/10==0.005                # Exercise 2

# --- figure CSVs (same script as numbers) ---
wcsv(f"{HERE}/fig_blueprint_marks.csv",["strand","marks"],
     [["Sampling/CLT",10],["Intervals",30],["Differences/size",25],["Tests/power",15],["Chi-square/ANOVA",20]])
rows=[]
for i in range(241):
    x=44+12*i/240
    pop=math.exp(-((x-50)**2)/(2*144))/(12*math.sqrt(2*math.pi))
    mean_d=math.exp(-((x-50)**2)/(2*4))/(2*math.sqrt(2*math.pi))
    rows.append([f"{x:.3f}",f"{pop:.6f}",f"{mean_d:.6f}",f"{mean_d if x>=53 else 0:.6f}"])
wcsv(f"{HERE}/fig_sampling_density.csv",["x","pop_density","mean_density","tail_density"],rows)
int_mean=sum(float(r[2]) for r in rows)*(12/240); assert 0.99<int_mean<1.001, int_mean
int_tail=sum(float(r[3]) for r in rows)*(12/240); approx(int_tail,0.0668,2e-3)
wcsv(f"{HERE}/fig_intervals_prop.csv",["method","y","estimate","lo","hi","err_lo","err_hi"],
     [["Wald",1,phat,wald[0],wald[1],phat-wald[0],wald[1]-phat],
      ["Wilson",2,(wilson[0]+wilson[1])/2,wilson[0],wilson[1],
       (wilson[0]+wilson[1])/2-wilson[0],wilson[1]-(wilson[0]+wilson[1])/2]])
wcsv(f"{HERE}/fig_chisq_bars.csv",["cell","observed","expected"],
     [["R1C1",30,25],["R1C2",20,25],["R2C1",20,25],["R2C2",30,25]])
assert 30+20+20+30==100 and 4*25==100
def f_pdf(x,d1,d2):
    return math.exp(math.lgamma((d1+d2)/2)-math.lgamma(d1/2)-math.lgamma(d2/2)
      +(d1/2)*math.log(d1/d2)+(d1/2-1)*math.log(x)-((d1+d2)/2)*math.log(1+d1*x/d2))
rows=[[f"{0.02+9.98*i/300:.4f}",f"{f_pdf(0.02+9.98*i/300,2,27):.6f}"] for i in range(301)]
wcsv(f"{HERE}/fig_f_density.csv",["x","density"],rows)
int_f=sum(float(r[1]) for r in rows)*(9.98/300); assert 0.97<int_f<1.0, int_f  # truncated tail
wcsv(f"{HERE}/fig_f_crit.csv",["x","density"],[[3.35,0],[3.35,round(f_pdf(3.35,2,27),6)]])
rows=[[f"{0.05+0.45*i/90:.3f}",f"{1.96**2*(0.05+0.45*i/90)*(0.95-0.45*i/90)/0.04**2:.2f}"] for i in range(91)]
wcsv(f"{HERE}/fig_sample_size.csv",["p","n_required"],rows)
wcsv(f"{HERE}/fig_sample_size_points.csv",["p","n_required"],[[0.2,384.16],[0.5,600.25]])
bins=[-16+8*i for i in range(6)]; counts=[0]*6
for g in gains:
    for j in range(6):
        if bins[j]<=g<bins[j]+8 or (j==5 and g==bins[j]+8): counts[j]+=1; break
assert sum(counts)==38, counts
wcsv(f"{HERE}/fig_gain_hist.csv",["bin_left","count"],[[bins[j]+4,counts[j]] for j in range(6)])
rows=[]
for i in range(161):
    x=-16+48*i/160
    rows.append([f"{x:.2f}",f"{38*8*math.exp(-((x-8)**2)/(2*144))/(12*math.sqrt(2*math.pi)):.4f}"])
wcsv(f"{HERE}/fig_gain_overlay.csv",["x","expected_count"],rows)

# annotations vs verbatim outputs (if code already run)
checks=[]
for fn,needles in [("outputs/gain_check_R.txt",["starters: 44","completers: 38","mean gain: 8.0000","sd gain (n-1): 12.0000"]),
                   ("outputs/gain_check_python.txt",["starters: 44","completers: 38","mean gain: 8.0000","sd gain (ddof=1): 12.0000"]),
                   ("outputs/transfer_check_R.txt",["completers: 40","mean gain: 5.0000"]),
                   ("outputs/transfer_check_python.txt",["completers: 40","mean gain: 5.0000"])]:
    p=os.path.join(TOP,fn)
    if os.path.exists(p):
        txt=open(p).read()
        for s in needles: assert s in txt,(fn,s)
        checks.append(f"{fn}: annotations match PASS")
    else: checks.append(f"{fn}: not yet run (skipped)")

exp=f"""Topic 9.5 v1.4 expected values (verify_T9_5_v14.py, Python 3.12.3)
blueprint marks {marks} sum 100; timing 5+60+5=70
Item1 SE=2 z=1.5 P={1-nd.cdf(1.5):.4f} student z=0.25
Item2 SE=2 margin=4.262 CI=(77.738,86.262) df=15 tcrit={t15:.4f}
Item3 phat=0.14 SE={se_p:.4f} Wald=({wald[0]:.4f},{wald[1]:.4f}) Wilson=({wilson[0]:.4f},{wilson[1]:.4f})
Item4 diff=3 Welch SE={se_w:.4f} t={3/se_w:.4f} df=48 CI=({3-2.011*se_w:.3f},{3+2.011*se_w:.3f})
Item5 p=0.03<0.05 reject; beta=0.20 at stated alternative
Item6 E=25 chi2=4.00 df=1 p={2*(1-nd.cdf(2)):.4f}; Yates chi2={chi2_y:.2f} p={2*(1-nd.cdf(math.sqrt(chi2_y))):.4f}; props 60% vs 40%
Item7 MSb=60 MSw=10 F=6.00 crit 3.35; pairs=3 Bonferroni={0.05/3:.4f}; indep FWER={1-0.95**3:.4f}
Item8 n(p=.5)=600.25->601; n(p=.2)=384.16->385
Post-check illustration: starters 44 completers 38 attrition {6/44*100:.1f}% mean 8.0 sd 12.0 SE={se_gain:.4f} t37={t37:.4f} CI=({ci_gain[0]:.3f},{ci_gain[1]:.3f})
Transfer: starters 46 completers 40 attrition {6/46*100:.1f}% mean 5.0 sd 10.0 SE={se_tr:.4f} t39={t39:.4f} CI=({ci_tr[0]:.3f},{ci_tr[1]:.3f})
Exercise2 FWER10={1-0.95**10:.4f} Bonferroni=0.005; Exercise1 factor 4
Figure checks: blueprint bars sum 100; sampling mean-density integral {int_mean:.4f}, tail {int_tail:.4f};
F(2,27) density integral over [0.02,10] {int_f:.4f} (truncated tail); chisq obs/exp sums 100/100;
gain histogram counts {counts} sum 38; interval CSV endpoints match Wald/Wilson above.
""" + "\n".join(checks) + "\nALL ASSERTIONS PASS\n"
open(f"{HERE}/T9_5_v14_expected_values.txt","w").write(exp)
os.makedirs(f"{TOP}/outputs",exist_ok=True)
open(f"{TOP}/outputs/figure_checks.txt","w").write(exp.split("Figure checks:")[1])
print(exp)
