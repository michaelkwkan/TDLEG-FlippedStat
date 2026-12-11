# Topic E2.9 prompts (source file)

Source only: students copy the prompts from the deck's copy-ready appendix slides.

## Weak prompt: model checking (for comparison only)

```text
Check my logistic regression model. Is it a good fit?
Tell me the goodness-of-fit p-value and whether I can
trust the tutorial effect.
```

## Improved prompt: model checking

```text
You are a statistics tutor helping me check a logistic
regression model. Use Copilot with my CUHK account and
only the attached synthetic file pass_synthetic.csv.
Do not use any real data.
The file has 240 rows, one per synthetic student, and
three columns: hours (weekly study hours, a number),
tutorial (1 = attended tutorials, 0 = did not) and
pass (1 = passed, 0 = did not; pass is the outcome).
There are no missing-value codes; report any missing
values you find instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, and the number of passes. Then
fit logit P(pass = 1) with predictors hours and
tutorial, and report each coefficient, standard error
and Wald p-value, naming the Wald method.
Report the ungrouped residual deviance and its degrees
of freedom, and state in one sentence why that number
is not a chi-square goodness-of-fit test here. Then
drop tutorial and report the likelihood-ratio statistic
on 1 degree of freedom, its p-value, and both AIC values.
Group the rows into 8 groups by hours band (under 4,
4 to under 7, 7 to under 10, 10 or more) crossed with
tutorial, using mean hours in each group. Fit the same
model to the grouped counts and report the grouped
deviance and Pearson chi-square, each on 5 degrees of
freedom with its p-value, plus the 8 Pearson residuals
named as Pearson residuals. Also report calibration
quintiles of 48 rows each (mean predicted probability
against observed pass rate), a likelihood-ratio test
adding hours squared, and the smallest and largest
fitted probabilities as a separation check.
Write runnable code in R (base R glm) and in Python
(pandas and statsmodels), and show the actual output
of each. State the default residual type and how
missing rows are handled in each language. There is
no randomness in this task, so no seed is needed.
Keep computed results, interpretation and assumptions
in separate sections. Do not use causal language for
tutorial attendance, and do not call the model
"correct" from any single p-value.
Append the five-clause contract from Topic 1.4 after
this prompt and follow it.
```

## Weak prompt: separation and sparse cells (for comparison only)

```text
My logistic regression gives a huge coefficient and a
p-value near 1, and my programme table has small
counts. Fix the warnings and tell me the effects.
```

## Improved prompt: separation and sparse cells

```text
You are a statistics tutor helping me diagnose
separation and sparse cells. Use Copilot with my CUHK
account and only the two attached synthetic files.
Do not use any real data.
File 1 is scholarship_synthetic.csv: 24 rows, one per
synthetic applicant, with columns score (mock score,
a number) and offer (1 = received an offer, 0 = did
not). File 2 is programme_synthetic.csv: 4 rows, one
per synthetic programme A to D, with columns
programme, pass and fail (counts of students). There
are no missing-value codes; report any missing values
you find instead of dropping rows silently.
First print the rows you read from each file and the
missing values. For file 1, tabulate offer against
score at least 70 before fitting anything, and state
whether the outcomes are separated. Then fit logit
P(offer = 1) on score, quote every warning word for
word, and report the coefficient, standard error and
Wald p-value labelled as untrustworthy under
separation. Report the log-likelihood at fixed slopes
1, 2, 4, 8 and 16 per 10 score points, centred at 70.
Check whether a Firth penalised fit is available in
the installed software and say so honestly; do not
invent a package or a Firth number.
For file 2, report the pass rate and expected counts
for each programme, the smallest expected count, the
Pearson chi-square statistic without Yates correction
on 3 degrees of freedom with its p-value, and a
Fisher exact test if the software supports a 4 by 2
table. For programmes C against D only, report the
odds ratio with a Wald 95 percent interval and Wald
p-value, and separately the Fisher exact p-value and
exact interval, naming each method. State what
collapsing C and D into one group would gain and lose.
Write runnable code in R (base R only) and in Python
(pandas, statsmodels and scipy), and show the actual
output of each. State the Yates-correction default in
each language. There is no randomness in this task,
so no seed is needed.
Keep computed results, interpretation and assumptions
in separate sections. Do not use causal language, and
never quote a runaway Wald p-value as evidence of no
association.
Append the five-clause contract from Topic 1.4 after
this prompt and follow it.
```

## Five-clause contract (Topic 1.4, verbatim)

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

## Follow-up prompts: model checking

```text
Follow-up 1: Repeat the grouped residuals as deviance
residuals instead of Pearson residuals. Which group is
now largest, and what do the two sums of squared
residuals equal?
Follow-up 2: Use calibration deciles of 24 rows instead
of quintiles of 48. Which decile looks worst, and how
much of that could be binomial noise in 24 rows?
Follow-up 3: Refit the model leaving out the 11
students with 10 or more hours who attended tutorials.
How far do the coefficients move, and should that group
be deleted? Explain.
```

## Follow-up prompts: separation and sparse cells

```text
Follow-up 1: For programmes C against D, switch the
Yates continuity correction on and off in the Pearson
chi-square test. How far does the p-value move, and
which value should be reported for these counts?
Follow-up 2: Collapse programmes C and D and repeat
the Pearson and Fisher exact tests. Why do the
p-values become large, and what question changed?
Follow-up 3: A classmate deletes score from the
scholarship model to remove the warning. Explain what
finding that deletion hides, and write the honest
two-sentence report instead.
```

## Method-transfer prompt (Exercise 7)

```text
You are a statistics tutor helping me check a logistic
regression model. Use Copilot with my CUHK account and
only the attached synthetic file
transfer_mooc_synthetic.csv. Do not use any real data.
The file has 160 rows, one per synthetic online-course
learner, and three columns: videos (videos watched, a
whole number), mentor (1 = had a mentor, 0 = did not)
and completed (1 = completed the course, 0 = did not;
completed is the outcome). There are no missing-value
codes; report any missing values you find instead of
dropping rows silently.
First print the rows and columns you read, the missing
values in each column, and the number of completions.
Then fit logit P(completed = 1) with predictors videos
and mentor, and report each coefficient, standard
error and Wald p-value, naming the Wald method.
Report the ungrouped residual deviance and its degrees
of freedom, and state why it is not a chi-square
goodness-of-fit test. Group the rows into 6 groups by
videos band (under 12, 12 to 21, 22 or more) crossed
with mentor, using mean videos in each group, and
report the grouped deviance and Pearson chi-square on
3 degrees of freedom with p-values, plus the 6 Pearson
residuals. Also report calibration quintiles, a
likelihood-ratio test adding videos squared, and the
smallest and largest fitted probabilities.
Write runnable code in R (base R glm) and in Python
(pandas and statsmodels), and show the actual output
of each. State one default or missing-value difference
between the two languages. There is no randomness in
this task, so no seed is needed.
Keep computed results, interpretation and assumptions
in separate sections. Do not use causal language for
having a mentor. Finish with a one-sentence C.R.O.S.S.
audit of your own output.
Append the five-clause contract from Topic 1.4 after
this prompt and follow it.
```

## Prompt card: checking a logistic model

```text
PROMPT CARD: CHECKING A LOGISTIC MODEL
Fill in every bracket before pasting into Copilot
(CUHK account), with a synthetic or approved open
file attached.
1. Role and file: "You are a statistics tutor. Use
only the attached file [name], [n] rows, one row per
[unit]. Columns: [name, meaning, type, unit, missing
codes]. The outcome is [event], coded [value]."
2. Counts first: "Print rows read, missing per column
and the number of events. Report events per predictor
before quoting any coefficient."
3. Deviance: "Report the ungrouped deviance and df
and state why it is not a chi-square goodness-of-fit
test. Then group into [groups] and report grouped
deviance and Pearson chi-square with df and p-values."
4. Residuals and calibration: "Report grouped
residuals named by type (Pearson or deviance), and
calibration buckets of [size] rows: mean predicted
probability against observed rate."
5. Shape and separation: "Test [predictor] squared by
likelihood ratio. Report the fitted-probability range
and quote every separation warning word for word;
label Wald p-values untrustworthy under separation."
6. Sparse cells: "Report expected counts and the
smallest one. Name every method: Pearson chi-square
with or without Yates correction, Fisher exact, Wald
interval. Check Firth availability honestly."
7. Code and scope: "Give runnable R (base R) and
Python (pandas, statsmodels) code with actual output.
State residual-type and missing-row defaults. No
randomness, so no seed is needed [or: set seed ...].
Separate results, interpretation and assumptions. No
causal language. End with a one-sentence C.R.O.S.S.
audit."
Then append the five-clause contract from Topic 1.4.
```
