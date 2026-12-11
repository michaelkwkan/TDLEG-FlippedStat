# Topic 11.8 prompts (source only; students copy from slides)

## weak_prompt

```text
Analyse my exam practice data and tell me if studying more
improves scores, and whether the model is good.
```

## improved_prompt

```text
You are helping me check a hand-worked exam debrief. Use only
the attached synthetic file exam_practice_synthetic.csv.
Dictionary: id = row number; hours = reported study hours per
week (numeric); prior = prior attainment score in points
(numeric); score = exam score in points (numeric), where the
value -999 codes a missing score. The file has 60 rows.
First print the number of rows read, the missing count in each
column, and the number of complete rows you will analyse.
Then write runnable code in R (base R only) and in Python
(pandas, numpy, scipy; no statsmodels) that: fits the crude
model score on hours and the adjusted model score on hours
and prior, on the same complete rows; prints both hours
slopes with standard errors; prints the 95 percent t interval
for the adjusted hours slope, naming the degrees of freedom;
prints R-squared, adjusted R-squared and the residual
standard deviation with its denominator; prints the variance
inflation factor for hours; and prints the largest absolute
standardised residual and the largest leverage.
State every default you rely on, including how missing rows
are dropped. There is no randomness, so no seed is needed.
Separate computed results, interpretation and assumptions.
Do not use causal language: hours were observed, not assigned.
Append the five-clause contract after this prompt.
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

## followup_prompts

```text
Follow-up 1 (debug the denominator): "Your residual standard
deviation used which denominator? Recompute it as the square
root of SSE divided by n minus p, print n and p, and say how
the numpy std default would differ."
Follow-up 2 (explain the adjustment): "The adjusted hours
slope is larger than the crude slope here. Explain, using the
sign of the correlation between hours and prior in this file,
why adjustment moved the slope that way, without causal
language."
Follow-up 3 (cross-check the interval): "Recompute the 95
percent interval for the adjusted slope by hand from the
printed estimate, standard error and t critical value, and
confirm it matches the code output to four decimals."
```

## transfer_prompt

```text
You are helping me check a hand-worked exam debrief on a new
synthetic file, transfer_exam_synthetic.csv. Dictionary: id =
row number; hours = reported study hours per week (numeric);
prior = prior attainment score in points (numeric); score =
exam score in points (numeric), where -999 codes a missing
score. The file has 48 rows.
First print the rows read, the missing count in each column,
and the complete rows analysed. Then write runnable code in R
(base R only) and in Python (pandas, numpy, scipy) that fits
score on hours, and score on hours and prior, on the same
complete rows; prints both hours slopes with standard errors;
the 95 percent t interval for the adjusted slope with its
degrees of freedom; R-squared, adjusted R-squared, the
residual standard deviation with its denominator; the
variance inflation factor for hours; and the largest absolute
standardised residual and largest leverage. State every
default, including how missing rows are dropped. There is no
randomness, so no seed is needed. Separate results,
interpretation and assumptions, and do not use causal
language. Append the five-clause contract after this prompt.
```

## prompt_card

```text
PROMPT CARD: checking a regression debrief (post-submission)
Role: "You are helping me check a hand-worked exam debrief."
File: [name], synthetic or approved open data only, [n] rows.
Dictionary: [each variable, type, units, missing-value code].
Print first: rows read, missing per column, complete rows.
Models: [crude] and [adjusted], on the same complete rows.
Report: slopes with standard errors, 95 percent t interval
with degrees of freedom, R-squared, adjusted R-squared,
residual standard deviation with denominator, variance
inflation factor, largest standardised residual and leverage.
Code: R (base R) and Python (pandas, numpy, scipy), runnable.
Defaults: state how missing rows are dropped and every
denominator. No randomness, so no seed is needed (or set one).
Separate results, interpretation and assumptions. No causal
language unless the treatment was assigned.
Then append the five-clause contract, word for word.
```
