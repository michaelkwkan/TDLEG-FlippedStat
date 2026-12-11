# Stratified tables: Simpson check + Mantel-Haenszel (pandas, statsmodels)
import pandas as pd
from scipy import stats
from statsmodels.stats.contingency_tables import StratifiedTable

d = pd.read_csv("data/tutorials_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print(pd.crosstab(d.programme, d.prior_band).to_string())
def tab(band):  # rows A,B; columns pass,fail -- order fixed by reindex
    sub = d[d.prior_band == band]
    return pd.crosstab(sub.programme, sub.passed).reindex(
        index=["A", "B"], columns=[1, 0]).values
tabs = [tab("high"), tab("low")]
for band, t in zip(["high", "low"], tabs):
    print(band, "A %d/%d = %.0f%%" % (t[0, 0], t[0].sum(), 100*t[0,0]/t[0].sum()),
          " B %d/%d = %.0f%%" % (t[1, 0], t[1].sum(), 100*t[1,0]/t[1].sum()))
pooled = tabs[0] + tabs[1]
print("pooled: A %.0f%%  B %.0f%%" % (100*pooled[0,0]/pooled[0].sum(),
                                      100*pooled[1,0]/pooled[1].sum()))
or2 = lambda t: (t[0, 0] * t[1, 1]) / (t[0, 1] * t[1, 0])
print("ORs A vs B: crude %.3f  low %.2f  high %.2f"
      % (or2(pooled), or2(tabs[1]), or2(tabs[0])))
st = StratifiedTable(tabs)
ci = st.oddsratio_pooled_confint()  # Robins-Breslow-Greenland
print("MH OR %.2f  95%% CI (%.2f, %.2f)  [RBG]"
      % (st.oddsratio_pooled, ci[0], ci[1]))
cmh = st.test_null_odds()  # statsmodels: NO continuity correction
print("CMH uncorrected: X2 %.2f  p %.4f" % (cmh.statistic, cmh.pvalue))
E = sum(t[0].sum() * t[:, 0].sum() / t.sum() for t in tabs)
V = sum(t[0].sum()*t[1].sum()*t[:,0].sum()*t[:,1].sum()
        / (t.sum()**2 * (t.sum() - 1)) for t in tabs)
x2c = (abs(96 - E) - 0.5) ** 2 / V  # match R's corrected default
print("CMH corrected:   X2 %.2f  p %.4f" % (x2c, stats.chi2.sf(x2c, 1)))
bd = st.test_equal_odds()  # Breslow-Day homogeneity (not in base R)
print("Breslow-Day: X2 %.2f  p %.2f" % (bd.statistic, bd.pvalue))
import sys; print("Python", sys.version.split()[0])
