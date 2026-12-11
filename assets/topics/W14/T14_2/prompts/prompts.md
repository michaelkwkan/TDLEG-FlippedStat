# Topic 14.2 prompts (source only; students copy from slides)

## weak_verify_prompt

```text
Check my regression results are right and confirm the hours
effect is real. The slope was about 1.42. Just verify it
quickly and tell me it is robust.
```

## improved_verify_prompt

```text
I am a student verifying a capstone regression report.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is capstone_synthetic.csv (scoped: T14_2/capstone_synthetic.csv)
with 240 rows, one row per student. Columns: id (row
number), hours (numeric self-reported study hours per
week), prior (numeric prior attainment in points), tutor
(1 if tutored, 0 if not), score (numeric score in points)
and holdout (train or test for complete cases, blank
otherwise). A blank hours or score value means missing;
it is not zero. Nobody assigned hours or tutoring.
The report claims, on 205 complete cases, an adjusted
hours slope of 1.42 points per hour with a 95 percent
confidence interval of 0.93 to 1.91, a t statistic of 5.73
and a tutoring coefficient of 2.69, from regressing score
on hours, prior and tutor.
Question: are those reported numbers the numbers that the
stated method produces on the stated rows?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that work in this order. First print the
number of rows, the missing values in each column and the
complete-case count. Then refit the stated model on the
complete cases and print n, each coefficient, its standard
error, t statistic and an ordinary least squares t 95
percent confidence interval. Then verify the hours slope
by a second route that could disagree: residualise score
and hours on prior and tutor, regress the score residual
on the hours residual with no intercept, and print that
slope to four decimal places. Then check the printed t
statistic and interval endpoints from the estimate and
standard error alone. Apply this tolerance rule: a
recomputation verifies a rounded report if it differs by
at most half a unit of the last reported digit. State
explicitly which rows each fit used and what each tool
does by default with missing values. There is no
randomness, so no seed is needed. Report computed results,
interpretation and assumptions in separate sections, using
association language only.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_verify_prompts

```text
Follow-up 1: Refit the same model on all 227 rows with
mean-imputed hours instead of the 205 complete cases.
Print n and the hours slope, and explain why this is a
sensitivity check and not a verification of the report.
Follow-up 2: Explain in plain words why the
residual-on-residual slope must equal the adjusted hours
slope, and name one coding mistake that would break that
equality.
Follow-up 3: The second route prints 1.38 instead of
1.4191. Apply the tolerance rule, state pass or fail, and
list what you would check first about rows and variables.
```

## weak_sensitivity_prompt

```text
Run some sensitivity checks on my regression and confirm
the results are fully robust and tutoring works. Pick
whatever checks look best and summarise the conclusion.
```

## improved_sensitivity_prompt

```text
I am a student stress-testing a capstone regression report.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is capstone_synthetic.csv (scoped: T14_2/capstone_synthetic.csv)
with 240 rows, one row per student. Columns: id (row
number), hours (numeric self-reported study hours per
week), prior (numeric prior attainment in points), tutor
(1 if tutored, 0 if not), score (numeric score in points)
and holdout (train or test for complete cases, blank
otherwise). A blank hours or score value means missing;
it is not zero. Nobody assigned hours or tutoring.
The primary fit regresses score on hours, prior and tutor
on 205 complete cases and reports an hours slope of 1.42
points per hour (95 percent confidence interval 0.93 to
1.91) and a tutoring coefficient of 2.69.
Question: how far do those conclusions move when each of
five logged analytic decisions is changed one at a time?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that work in this order. First print the
number of rows, the missing values in each column and the
complete-case count, then refit and print the primary fit.
Then run exactly one check per logged decision, printing
the hours estimate, an ordinary least squares t 95 percent
confidence interval, the tutoring coefficient where the
model has one, and n for every check: (1) mean-impute the
missing hours values with the observed-hours mean and
refit; (2) drop the complete case with the largest
absolute standardised residual and refit; (3) replace
hours by log(1 + hours), and separately add hours squared,
converting each to a marginal effect at 6 hours per week
before comparing; (4) drop tutor from the covariate set;
(5) refit separately below and at or above prior 62.
Do not choose checks after seeing results and do not drop
any check from the report. State explicitly which rows
each fit used and what each tool does by default with
missing values. There is no randomness, so no seed is
needed. Report computed results, interpretation and
assumptions in separate sections, using association
language only, and give a separate verdict for hours and
for tutoring.
```

## followup_sensitivity_prompts

```text
Follow-up 1: Convert the log(1 + hours) coefficient to a
marginal effect at 3 and at 6 hours per week. Explain why
the two marginal effects differ and why neither is
directly the primary slope.
Follow-up 2: Print the tutoring coefficient and its 95
percent confidence interval in each prior subgroup, and
state whether a blanket robustness sentence is justified.
Follow-up 3: One check was omitted from a draft report and
it crosses zero. Rewrite the verdict so that every logged
check is reported with its estimate, interval and n.
```

## transfer_prompt

```text
I am a student verifying and stress-testing a regression
report on a new file. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file is
transfer_athletes_synthetic.csv with 150 rows, one row per
athlete. Columns: athlete_id (text ID), baseline (numeric
baseline fitness in points), hours (numeric self-reported
training hours per week), coach (1 if coached, 0 if not)
and performance (numeric performance in points). A blank
hours or performance value means missing; it is not zero.
Nobody assigned training hours or coaching.
Question: what is the adjusted association between hours
and performance, adjusting for baseline and coach, on the
complete cases, and how far does it move under one
sensitivity check per logged decision?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that work in this order. First print the
number of rows, the missing values in each column and the
complete-case count. Then fit performance on hours,
baseline and coach on the complete cases, printing n, the
hours slope, its standard error and an ordinary least
squares t 95 percent confidence interval. Then verify
that slope by residualising performance and hours on
baseline and coach. Then run one check per decision,
printing estimate, interval and n each time: mean-impute
missing hours; drop the largest absolute standardised
residual; drop coach; split at the complete-case median
of baseline. State which rows each fit used and what
each tool does by default with missing values. There is
no randomness, so no seed is needed. Report computed
results, interpretation and assumptions separately, using
association language only, with a separate verdict for
hours and for coaching.
```

## prompt_card

```text
Prompt card: verify first, then price fragility.
1. Attach only the named synthetic or approved file; use
   Copilot with your CUHK account; append the five-clause
   contract from Topic 1.4 (revisited in Topic 1.9) word for word.
2. Count first: rows, missing values per column, and the
   complete-case denominator before any fit.
3. Verify every headline number by a second route that
   could disagree; apply the half-unit tolerance rule.
4. One sensitivity check per logged decision; print the
   estimate, 95 percent interval and n for every check.
5. Convert transformed coefficients to a marginal effect
   at a stated value before comparing them.
6. Separate verdicts per claim; association language
   unless the design assigned the treatment.
```
