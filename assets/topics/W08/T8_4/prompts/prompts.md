# Topic 8.4 prompts (source only; copy-ready versions are on the slides and in the deck appendix)

## Three t-tests (8.4.1)

```text
I am a non-statistics major using Copilot on my CUHK account.
Use only the synthetic data files named here. There are three
designs. (1) data/class_scores_synthetic.csv has 36 rows;
variables student_id (ID) and score_marks (marks); no missing
codes. Question: is the mean different from 65 marks? Use a
one-sample t-test. (2) data/two_groups_synthetic.csv has 75
rows; variables student_id, group (A or B, independent groups)
and score_marks (marks); no missing codes. Question: compare
the group means with Welch's two-sample t-test, and also show
the pooled (Student) test only as a labelled comparison.
(3) data/paired_scores_synthetic.csv (scoped: T8_4/paired_scores_synthetic.csv) has 20 rows,
one per student; variables student_id, pre_marks, post_marks
and gain_marks (marks); no missing codes. Question: is the
mean gain different from zero? Use a paired t-test on the
gains. Please write R code (base R) and Python code (pandas,
scipy) that first print rows, missing cells and n, mean and SD
for each sample or group. State every default you rely on:
var.equal and paired in R, equal_var and the test function in
Python, alternative and conf.level. Report the estimate, SE,
t, degrees of freedom with the df method named, exact p-value
and 95 percent t interval for each test. Check independence,
approximate normality and outliers, plotting the differences
for the paired design. Give results, interpretation and
assumptions in separate sections, with no causal language.
There is no randomness, so no seed is needed. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Conditions check (8.4.2)

```text
I am a non-statistics major using Copilot on my CUHK account.
Use only the synthetic file data/conditions_gains_synthetic.csv,
which has 12 rows, one per pair; variables pair_id (ID) and
gain_marks (marks); no missing codes. Question: check the
conditions for a paired t-test of mean gain zero, and show how
sensitive the conclusion is to any influential point. Please
write R code (base R) and Python code (pandas, scipy) that
first print rows, missing cells, n, mean, SD and median, list
the gains, run a Shapiro-Wilk test on the differences, and
describe the strip plot and normal Q-Q plot I should draw.
Then run the paired t-test on all 12 gains and a sensitivity
analysis without the most influential value, clearly labelled
as an audit rather than a deletion. Report t, df, exact
p-value and the median both ways. Give results, interpretation
and assumptions separately, with no causal language. There is
no randomness, so no seed is needed. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Prompt card

```text
I am a non-statistics major using Copilot on my CUHK account.
Use only [synthetic/approved open] data in [file], with [n]
rows; [var1] is [type/unit], [var2] is [type/unit], and missing
codes are [codes/none]. My design is [one sample against a
fixed value / two independent groups / paired measurements],
so my question is [question]. Please write R code (base R) and
Python code (pandas, scipy) that first print rows, missing
cells and n, mean and SD per sample or group, then run the
[one-sample / Welch two-sample / paired] t-test, stating
var.equal, paired, equal_var, alternative and conf.level
explicitly. Report the estimate, SE, t, df with the df method
named, exact p-value and 95 percent t interval. Check
independence, normality and outliers, plotting differences
for paired data. Give results, interpretation and assumptions
separately, with no causal language unless the design supports
it. Set a seed only if randomness is used; otherwise state
that no seed is needed. The five-clause prompt contract
(Topic 1.9) applies.
```
