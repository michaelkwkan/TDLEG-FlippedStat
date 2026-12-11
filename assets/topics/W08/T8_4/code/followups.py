# Follow-ups: AI-generated code, checked by running (pandas, scipy).
import pandas as pd
from scipy import stats
grp = pd.read_csv("data/two_groups_synthetic.csv")
a = grp.loc[grp.group == "A", "score_marks"]
b = grp.loc[grp.group == "B", "score_marks"]
print("Follow-up 1 pooled (equal_var=True, scipy default) p =",
      round(stats.ttest_ind(a, b, equal_var=True).pvalue, 4),
      "vs Welch p =", round(stats.ttest_ind(a, b, equal_var=False).pvalue, 4))
print("Follow-up 2 one-sided Welch (alternative='greater') p =",
      round(stats.ttest_ind(a, b, equal_var=False,
            alternative="greater").pvalue, 4),
      "(half the two-sided p; only if pre-specified)")
cls = pd.read_csv("data/class_scores_synthetic.csv")["score_marks"]
for level in (0.99, 0.95):
    ci = stats.t.interval(level, len(cls)-1, loc=cls.mean(),
                          scale=cls.std(ddof=1)/len(cls)**0.5)
    print(f"Follow-up 3 {int(level*100)}% CI one-sample:",
          tuple(round(v, 4) for v in ci))
