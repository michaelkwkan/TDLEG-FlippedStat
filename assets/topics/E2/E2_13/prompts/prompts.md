# Topic E2.13 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Analyse completion.csv and tell me if reminders work and
how much they help students complete.
```

## Improved prompt (copy all three parts, in order, as one prompt, then append the contract)

```text
I am a CUHK student in a Copilot lab on logistic
regression. Use Copilot with my CUHK account and only
the attached synthetic teaching file. The file is
completion_synthetic.csv with 240 rows, one row per
student. Columns: student_id (integer identifier),
prior (prior score in points, numeric), hours (study
hours per week, numeric), reminder (integer: 1 means a
reminder was sent, 0 means none; use 0 as the reference)
and complete (integer: 1 means completed, 0 means not).
Blank cells mean missing; report how many blanks occur
in each column before fitting anything.
Question: how is completion associated with prior score,
study hours and reminder in a logistic regression, in
odds ratios and in predicted probabilities? Please write
R code (base R, glm with family binomial) and Python
code (pandas, numpy, statsmodels Logit) that first
prints the row count, the missing count in each column,
the analysed row count after complete cases are kept,
and the crude completion rate in each reminder group
with its denominator. Then fit complete on prior, hours
and reminder, keeping reminder as 0 or 1 with 0 as the
reference. Report coefficients, standard errors, Wald z
statistics, odds ratios, and 95 percent Wald confidence
intervals for the odds ratios, naming the Wald method.
Also report predicted probabilities at prior score 65
and hours 2, 5 and 8, for reminder 0 and reminder 1,
with the risk difference in percentage points and the
risk ratio at each grid point. Fitting has no
randomness, so no seed is needed. Check and comment on
independence, linearity on the log-odds scale,
separation and influential rows, and state what you
cannot check, including why values are missing and how
reminders were chosen. Report computed results,
interpretation and assumptions in separate sections.
Never read an odds ratio as "times as likely" or as a
probability ratio. The reminder was not randomly
assigned, so use no causal language about reminders.
```

## Five-clause contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is my output [paste it]. It says the
model was fitted on 240 rows. Explain which missing-data
default caused this, fix only that step, then rerun and
show the missing counts and the analysed row count.
2. Explain each line of this code, naming every default:
how missing rows are dropped, what the reference level
is, whether the odds-ratio interval is Wald or profile
likelihood, and whether predictions are log-odds or
probabilities.
3. Plot predicted probability against study hours at
prior score 65, one curve for each reminder value, and
mark the grid points at hours 2, 5 and 8. Do not plot
odds ratios on a probability axis.
4. Write the same analysis in the other language (R if
you used Python, Python if you used R) so I can
cross-check every number, and list any default that
differs between the two versions.
5. Rewrite your interpretation with the odds ratio, the
predicted probabilities, the risk difference and the
risk ratio side by side, and remove every causal verb,
because the reminder was not randomly assigned.
```

## Method-transfer prompt (copy all three parts, in order, then append the contract)

```text
I am a CUHK student transferring a logistic-regression
lab to a new dataset. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file
is transfer_workshop_synthetic.csv (scoped: E2_13/transfer_workshop_synthetic.csv) with 200 rows, one
row per student. Columns: student_id (integer
identifier), baseline (baseline score in points,
numeric), practice (practice hours per week, numeric),
sms (integer: 1 means an SMS was sent, 0 means none; use
0 as the reference) and attend (integer: 1 means the
student attended the workshop, 0 means not). Blank cells
mean missing; report how many blanks occur in each
column before fitting anything.
Question: how is attendance associated with baseline
score, practice hours and SMS in a logistic regression,
in odds ratios and in predicted probabilities? Please
write R code (base R, glm with family binomial) and
Python code (pandas, numpy, statsmodels Logit) that
first prints the row count, the missing count in each
column, the analysed row count after complete cases are
kept, and the crude attendance rate in each SMS group
with its denominator. Then fit attend on baseline,
practice and sms, keeping sms as 0 or 1 with 0 as the
reference. Report coefficients, standard errors, Wald z
statistics, odds ratios, and 95 percent Wald confidence
intervals for the odds ratios, naming the Wald method.
Also report predicted probabilities at baseline score 60
and practice hours 2 and 5, for sms 0 and sms 1, with
the risk difference in percentage points. Fitting has no
randomness, so no seed is needed. Name one default or
assumption difference between the R and Python versions.
Report computed results, interpretation and assumptions
in separate sections, and finish with a one-sentence
C.R.O.S.S. audit. Never read an odds ratio as "times as
likely". The SMS was not randomly assigned, so use no
causal language about the SMS.
```

## Prompt card (fill in brackets; copy all three parts, in order, then append the contract)

```text
PROMPT CARD: logistic model with AI (fill in brackets)
Role and file: I am [role]. Use Copilot with my CUHK
account and only [file], synthetic or approved open
data. The file has [n] rows, one row per [unit].
Data dictionary: outcome [name, 1 means event, 0 means
no event]; predictors [names, types, units]; binary
predictor [name] with [value] as the reference; blank
cells or code [code] mean missing, never data.
Question and method: fit a logistic regression of
[outcome] on [predictors]; report coefficients,
standard errors, Wald z statistics, odds ratios, and
95 percent Wald confidence intervals for the odds
ratios, naming the Wald method. Also report predicted
probabilities on this grid: [grid values], with risk
differences in percentage points and risk ratios.
Code: R (base R, glm with family binomial) and Python
(pandas, numpy, statsmodels Logit). Print the row
count, missing count in each column, analysed row
count and crude group rates with denominators first.
Name every default: missing-row handling, reference
level, interval method, prediction scale.
Seed: fitting has no randomness, so no seed is needed
[or state the seed if simulation is requested].
Assumptions: comment on independence, linearity on the
log-odds scale, separation and influential rows; state
what cannot be checked, including missingness and how
groups were chosen. Separate computed results,
interpretation and assumptions. Never read an odds ratio
as "times as likely". No causal language unless the
design assigned the treatment.
Then append the five-clause contract, word for word.
```
