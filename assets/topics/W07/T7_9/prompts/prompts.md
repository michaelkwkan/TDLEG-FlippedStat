# Topic 7.9 prompts (source only; copy-ready versions are on the slides and in the deck appendix)

## Welch difference of means

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/tutorial_scores_synthetic.csv (scoped: T7_9/tutorial_scores_synthetic.csv) has 54 rows.
Variables: student_id (ID), tutorial_group (A or B, independent
groups), score (marks). There are no missing-value codes.
Question: estimate mu_A - mu_B with a Welch 95 percent interval.
Write R code (base R) and Python code (pandas, scipy) that first
print rows, missing cells, and n, mean, SD for each group.
Use var.equal=FALSE in R and equal_var=False in Python, and also
show the pooled interval only to expose the Python default.
Print the difference, SE, t, df, p-value and interval, check
independence, normality and outliers in each group, and keep
results, interpretation and assumptions separate. Use no causal
language, because group membership was not randomised. The
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies. There is no
randomness, so no seed is needed. Use synthetic data only.
```

## Difference of proportions

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/completion_counts_synthetic.csv has 2 rows.
Variables: group (Group 1 or 2), completed and not_completed
(counts of students), total (200 and 180). No missing codes.
Question: estimate p1 - p2 in percentage points with a 95 percent
interval, naming the method. Write R code (base R) and Python
code (pandas, scipy, statsmodels) that first print rows, missing
cells and total n. Report the unpooled Wald interval and the
Newcombe interval; use the pooled SE only for the test of
p1 = p2, and show Yates correction on and off in prop.test and
chi2_contingency. Check success-failure counts in each group.
Keep results, interpretation and assumptions separate, with no
causal language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. No randomness, so no seed is needed. Synthetic data only.
```

## Paired differences

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/paired_scores_synthetic.csv (scoped: T7_9/paired_scores_synthetic.csv) has 18 rows,
one per student measured twice. Variables: student_id (ID),
before and after (marks). There are no missing-value codes.
Question: estimate the mean of after - before with a paired
95 percent interval. Write R code (base R) and Python code
(pandas, scipy) that first print rows, missing cells and the
number of pairs, then form the differences in that order.
Use paired=TRUE in R and ttest_rel in Python; also show the
unpaired analysis only to show why it is wrong here. Print mean
difference, SD of differences, SE, t, df, p-value, interval and
the before-after correlation. Check the differences for roughly
normal shape and outliers. Keep results, interpretation and
assumptions separate; claim no causal effect without a control
group. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
There is no randomness, so no seed is needed. Synthetic only.
```

## Method transfer: cycling

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/cycling_transfer_synthetic.csv (scoped: T7_9/cycling_transfer_synthetic.csv) has 42 rows.
Variables: rider_id (ID), route (riverside or road, independent
groups), minutes (journey time). No missing-value codes.
Question: estimate the riverside minus road mean journey time
with a Welch 95 percent interval. Write R code (base R) and
Python code (pandas, scipy) that first print rows, missing
cells, and n, mean, SD per route. Use var.equal=FALSE in R and
equal_var=False in Python, and state what each language would
do by default. Print difference, SE, t, df, p-value, interval,
and check independence, normality and outliers per group.
Separate results, interpretation and assumptions; no causal
language, because riders chose their route. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies. No randomness, so no
seed is needed. Use synthetic data only.
```

## Follow-up prompts

```text
Follow-up prompts - Topic 7.9 (use after any prompt above)
1. Debug: "Here is the exact error message: [paste it]. Explain
   what caused it, fix the code, and show what output changed."
2. Assumptions: "Check the conditions for this design in the
   data. If a condition fails, name a better method and rerun."
3. Defaults: "List every default argument you relied on. Rerun
   with the other variance or correction choice and compare."
4. Cross-check: "Repeat the same analysis in the other language
   with matching method choices. Explain any difference."
5. Plot: "Plot the data and interval so I can check the design,
   outliers and whether the interval contains zero."
```

## Prompt card

```text
Prompt card - Topic 7.9 Intervals for differences
I am a non-statistics major using Copilot on my CUHK account,
analysing synthetic or approved open data in [file] with [n] rows.
Variables are [names, types, units]; missing codes are [codes].
The design is [two independent groups / two proportions / paired
measurements], and my question is [estimand and subtraction order].
Write R code (base R) and Python code (pandas, scipy, and
statsmodels for proportions) that first print rows, missing cells
and n, then run [Welch interval / unpooled Wald and Newcombe
intervals with pooled test only under the null / paired interval],
stating var.equal, equal_var, Yates correction and every default.
Print estimates, SE, df or z, p-value and interval with the method
named, check the design conditions, and separate results,
interpretation and assumptions. No causal language unless the
design supports it. Five-clause contract (Topic 1.4; revisited in Topic 1.9) applies.
Seed only if randomness is used; otherwise say none is needed.
```
