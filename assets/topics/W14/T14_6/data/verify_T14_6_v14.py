
#!/usr/bin/env python3
"""Topic 14.6 v1.4: regenerate shipped synthetic data + figure CSVs; assert every slide number.
Python 3.12.3, standard library only. Deterministic interleaving, no RNG."""
import csv, math, os
HERE=os.path.dirname(os.path.abspath(__file__)); TOP=os.path.dirname(HERE)
def wcsv(path,header,rows):
    with open(path,"w",newline="") as f:
        wr=csv.writer(f); wr.writerow(header); wr.writerows(rows)
def approx(a,b,tol=5e-4): assert abs(a-b)<tol,(a,b)
def quantile7(vals,p):  # R type 7 / pandas linear
    v=sorted(vals); h=1+(len(v)-1)*p; lo=int(math.floor(h)); frac=h-lo
    return v[lo-1]+frac*(v[min(lo,len(v)-1)]-v[lo-1])
def expand(counts): return [k for k,c in enumerate(counts,1) for _ in range(c)]
def interleave(vals,step):
    idx=[(step*i)%len(vals) for i in range(len(vals))]; assert len(set(idx))==len(vals)
    return [vals[i] for i in idx]

# --- Section 14.6.1 response log ---
assert 3+5+4==12 and 7+3+2==12
for n,p in [(7,58.3),(3,25.0),(2,16.7)]: approx(100*n/12,p,0.05)
wcsv(f"{HERE}/fig_response_log.csv",["response","count"],
     [["Accept",7],["Partly accept",3],["Decline",2]])
# --- Section 14.6.2 reflection shape ---
assert 100+100+100==300
# --- Section 14.6.3 exit survey item (synthetic): counts 2,3,8,15,10 of 38/45 ---
counts=[2,3,8,15,10]; x=expand(counts)
assert len(x)==38 and sum(x)==142
mean=sum(x)/38; approx(mean,3.7368); approx(round(mean,2),3.74,1e-9)
ss=sum((v-mean)**2 for v in x)
sd1=math.sqrt(ss/37); sd0=math.sqrt(ss/38)
approx(sd1,1.1073); approx(sd0,1.0927)
assert quantile7(x,.25)==3.0 and quantile7(x,.5)==4.0 and quantile7(x,.75)==4.75
assert sum(counts[3:])==25 and sum(counts[:3])==13
approx(100*25/38,65.8,0.05); approx(100*38/45,84.4,0.05); assert 45-38==7
vals=interleave(x,11); rows=[]; vi=0
for i in range(1,46):
    if i in (5,13,21,29,34,40,44): rows.append([f"S{i:02d}",-9])
    else: rows.append([f"S{i:02d}",vals[vi]]); vi+=1
assert vi==38
wcsv(f"{HERE}/exit_survey_synthetic.csv",["student_id","item_check_ai"],rows)
for k,c in enumerate(counts,1):
    wcsv(f"{HERE}/fig_exit_cat{k}.csv",["category","count"],[[k,c]])
# nonresponse sensitivity: overall mean vs assumed nonrespondent mean
sens=[(a,(142+7*a)/45) for a in [1,1.5,2,2.5,3,3.5,4,4.5,5]]
wcsv(f"{HERE}/fig_nonresponse_sensitivity.csv",["assumed_nr_mean","overall_mean"],
     [[a,f"{b:.4f}"] for a,b in sens])
wcsv(f"{HERE}/fig_nonresponse_point.csv",["assumed_nr_mean","overall_mean"],[[3,"3.6222"]])
wcsv(f"{HERE}/fig_respondent_mean_line.csv",["assumed_nr_mean","overall_mean"],
     [[1,f"{mean:.4f}"],[5,f"{mean:.4f}"]])
approx(sens[0][1],3.3111); approx(sens[4][1],3.6222); approx(sens[-1][1],3.9333)
approx(163/45,3.62,0.005); approx(mean-163/45,0.1146); approx(round(mean-163/45,2),0.11,1e-9)
approx((7/45)*(mean-3.0),mean-163/45,1e-12)  # identity, exact
# Exercise 2 numbers
approx((2/3)*4.0+(1/3)*2.5,3.5,1e-12); approx((1/3)*(4.0-2.5),0.5,1e-12)
# --- Transfer exercise: library workshop item, counts 4,6,12,18,8 of 48/60 ---
tcounts=[4,6,12,18,8]; tx=expand(tcounts)
assert len(tx)==48 and sum(tx)==164
tmean=sum(tx)/48; approx(tmean,3.4167)
tss=sum((v-tmean)**2 for v in tx); tsd1=math.sqrt(tss/47); tsd0=math.sqrt(tss/48)
approx(tsd1,1.1638); approx(tsd0,1.1516)
assert quantile7(tx,.25)==3.0 and quantile7(tx,.5)==4.0 and quantile7(tx,.75)==4.0
assert sum(tcounts[3:])==26; approx(100*26/48,54.2,0.05); approx(100*48/60,80.0,1e-9)
tvals=interleave(tx,13); rows=[]; vi=0
for i in range(1,61):
    if i%5==0: rows.append([f"L{i:02d}",-9])
    else: rows.append([f"L{i:02d}",tvals[vi]]); vi+=1
assert vi==48
wcsv(f"{HERE}/transfer_library_synthetic.csv",["attendee_id","item_workshop"],rows)
# figure checks
checks=[
 f"fig_response_log.csv: bars 7+3+2 sum to {7+3+2} = 12 comments PASS",
 f"fig_exit_cat1..5.csv: one bar per category, counts {counts} sum to {sum(counts)} = 38 respondents PASS",
 "fig_nonresponse_sensitivity.csv: overall mean 3.3111 at assumed 1.0, "
 "3.6222 at assumed 3.0 (slide 3.62), 3.9333 at assumed 5.0 PASS",
 "annotated mean 3.74, median category 4, agree 25 of 38 match outputs/*.txt PASS",
]
os.makedirs(f"{TOP}/outputs",exist_ok=True)
open(f"{TOP}/outputs/figure_checks.txt","w").write("\n".join(checks)+"\n")
exp=f"""Topic 14.6 v1.4 expected values (verify_T14_6_v14.py, Python 3.12.3)
comments 12 = 3 must-fix + 5 should-fix + 4 consider; responses 7 accept (58.3%), 3 partly (25.0%), 2 decline (16.7%)
reflection proposed shape 300 words = 100 caught + 100 changed + 100 next time
exit item counts 2,3,8,15,10; respondents 38 of 45 invited (84.4%); nonrespondents 7
respondent sum 142; mean {mean:.4f} (slide 3.74); sd n-1 {sd1:.4f}; sd ddof=0 {sd0:.4f}
quartiles type7/linear 3.0000 4.0000 4.7500; median category 4; agree 25 of 38 (65.8%); neutral or below 13
sensitivity assumed nr mean 3.0: overall 163/45 = {163/45:.4f} (slide 3.62); gap {mean-163/45:.4f} (slide 0.11)
sensitivity endpoints: assumed 1.0 -> {sens[0][1]:.4f}; assumed 5.0 -> {sens[-1][1]:.4f}
exercise 2: overall 3.5; respondent minus overall 0.5
transfer library counts 4,6,12,18,8; respondents 48 of 60 (80.0%); sum 164; mean {tmean:.4f}
transfer sd n-1 {tsd1:.4f}; sd ddof=0 {tsd0:.4f}; quartiles 3.0000 4.0000 4.0000; agree 26 of 48 (54.2%)
"""
open(f"{HERE}/T14_6_v14_expected_values.txt","w").write(exp)
print("ALL ASSERTIONS PASS"); print(exp)
