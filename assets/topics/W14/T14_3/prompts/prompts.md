# Topic 14.3 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Write my capstone report for me. Analyse the revision data and
prove that an extra revision hour raises scores, with a strong
headline for the memo.
```

## Improved prompt

```text
I am a student writing my capstone report. Use Copilot with my
CUHK account and only the attached synthetic teaching file. The
file is capstone_synthetic.csv (scoped: T14_3/capstone_synthetic.csv) with 240 rows, one row per
student, identical to the Topic 14.1 capstone file. Columns:
id (integer ID), hours (numeric, revision hours), prior
(numeric, prior attainment points), tutor (0/1, tutored or
not), score (numeric, exam points) and holdout (train/test,
empty where the model row is incomplete). Empty cells mean
missing; they are not zeros and there is no numeric
missing-value code. Question: among students with similar
prior attainment and the same tutoring status, how many points
higher is the score per extra revision hour, with a 95 percent
t confidence interval? Please write R code (base R only) and
Python code (pandas, numpy, scipy) that first prints the rows
in the file, the missing values in each model column and the
complete rows analysed, then fits the crude model score on
hours and the adjusted model score on hours, prior and tutor
by least squares on the complete rows. Print both slopes with
standard errors, and for the adjusted model also t, degrees of
freedom, the p-value, the 95 percent t interval, the
intercept, the prior and tutor coefficients with the tutor
interval, and R-squared. Name every default that matters,
especially how each tool handles missing rows and why holdout
is excluded from the complete-case rule. There is no
randomness, so no seed is needed. Check the assumptions you
can check from the file, such as residual spread, and say
which you cannot check. Report computed results,
interpretation and assumptions in separate sections. Revision
hours and tutoring were observed, not assigned, so do not use
causal language and do not draft a policy headline.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Follow-up prompts

```text
1. Show the crude and adjusted slopes side by side, fit prior
on hours and tutor on hours, and check the identity crude =
adjusted + prior coefficient times the first slope + tutor
coefficient times the second slope. Explain in one sentence
why the crude slope is larger, without causal language.
2. Check the adjusted model residuals: print the residual
standard deviation, the largest absolute residual and a
Shapiro-Wilk normality check in both R and Python. Say what
these checks can and cannot establish about the interval.
3. Rewrite the headline and the five memo lines (Measured,
Missing, Comparison, Supported, Not supported) so every number
matches the output above, the comparison is students with
similar prior attainment and the same tutoring status, and no
verb claims that requiring an extra hour would raise scores.
```

## Transfer prompt

```text
I am a student checking a new synthetic dataset. Use Copilot
with my CUHK account and only the attached synthetic teaching
file. The file is transfer_bridges_synthetic.csv with 48 rows,
one row per bridge. Columns: bridge_id (text ID), defects
(numeric, defect count), inspections (numeric, inspections per
year) and age (numeric, bridge age in years). Empty cells mean
missing; they are not zeros. Question: among bridges of similar
age, how many fewer defects are associated with one more
inspection per year, with a 95 percent t confidence interval?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that first prints the rows, the missing values in
each column and the complete rows, then fits defects on
inspections and defects on inspections and age by least squares
on the complete rows, printing both slopes with standard
errors and, for the adjusted slope, t, degrees of freedom, the
p-value, the interval, the age coefficient and R-squared. Name
the missing-row default in each tool. There is no randomness,
so no seed is needed. Check residual spread and say what you
cannot check. Separate results, interpretation and assumptions.
Inspections were observed, not assigned, so use no causal
language.
```

## Prompt card

```text
PROMPT CARD: reproducing capstone report numbers (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns [names,
types, units]; missing values are [empty cells / code], never
zeros or real values.
Question and method: [estimand], by [named method, e.g. least
squares adjusting for prior attainment and tutoring status,
95 percent t interval on the residual degrees of freedom].
Code: R ([packages]) and Python ([packages]); print rows,
missing per column and complete rows first; state the
missing-row default in each tool.
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [residuals, spread]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned treatment;
the memo Supported line must be no stronger than the report.
Then append the five-clause contract, word for word.
```
