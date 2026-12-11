# Local reduction + sample check. Full file stays on this machine.
import math, platform
import pandas as pd
df = pd.read_csv("data/shuttle_full_synthetic.csv")
print("rows:", len(df), "cols:", df.shape[1],
      "missing cells:", int(df.isna().sum().sum()))
agg = (df.groupby(["hour", "rain", "teaching_week"])
         .agg(n=("crowded", "size"), rate=("crowded", "mean"))
         .reset_index())
print("agg rows:", len(agg), "sum of n:", int(agg.n.sum()))
print("weighted rate:  %.4f" % ((agg.n * agg.rate).sum() / agg.n.sum()))
print("unweighted mean of 56 rates: %.4f" % agg.rate.mean())
samp = pd.concat([df[df.peak == 0].sample(n=1500, random_state=42),
                  df[df.peak == 1].sample(n=500, random_state=42)])
phat = samp.crowded.mean(); p = df.crowded.mean()
se = math.sqrt(p * (1 - p) / 2000)
print("sample rows:", len(samp), "peak rows:", int(samp.peak.sum()),
      "crowded:", int(samp.crowded.sum()))
print("sample rate: %.4f  full rate: %.4f" % (phat, p))
print("SE at full p: %.4f  z = %.2f" % (se, (phat - p) / se))
lo = phat - 1.96 * math.sqrt(phat * (1 - phat) / 2000)
hi = phat + 1.96 * math.sqrt(phat * (1 - phat) / 2000)
print("Wald 95%% CI for sample rate: (%.3f, %.3f)" % (lo, hi))
first = df.head(2000).crowded.mean()
print("first-2000 rate: %.4f  z = %.1f" % (first, (first - p) / se))
print("Python", platform.python_version(), "| pandas", pd.__version__)
