You are helping with a FlippedStat capstone main analysis in
Microsoft Copilot Chat on my CUHK account. Use only the
synthetic file capstone_synthetic.csv (scoped: T14_1/capstone_synthetic.csv) that I attach; do not use any
real student data.
1. Use only the attached file. Before any analysis, report
the rows and columns you read and the missing values in
each column.
2. Show the code or formula for every number. If you did
not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design assigned
the treatment. Do not introduce thresholds, sources or
figures that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.
Data dictionary: 240 rows. id = row number. hours = study
hours per week (numeric, blank = missing). prior = prior
attainment score (numeric). tutor = 1 if tutored, 0 if
not (self-selected). score = final score (numeric, blank
= missing). holdout = "train" or "test" for complete
cases, blank otherwise.
Task: use complete cases only and print n and the missing
counts first. (a) Compare score by tutor with a Welch
two-sample t interval (unequal variances), not a pooled
test. (b) Fit score on hours alone, then fit the
pre-declared adjusted model score on hours, prior and
tutor on exactly the same rows; headline the adjusted
hours slope with its 95% confidence interval. No
covariate shopping. (c) Report standardised residuals,
leverage and Cook's D, and the holdout RMSE against a
mean-only baseline using the holdout column. There is no
randomness in these fits, so no seed is needed; do not
re-split the data.
Write runnable R code (base R only) and runnable Python
code (pandas, numpy, scipy) that read capstone_synthetic.csv (scoped: T14_1/capstone_synthetic.csv) and
print every number above. In Python state explicitly how
you force the Welch version, because the scipy default
differs from R. Keep interpretation in association
language only.
