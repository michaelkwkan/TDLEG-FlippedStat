# Topic 10.2 prompts (source only; copy-ready versions are on the slides and in the deck appendix)

## Least squares fit

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week, 1 to 12), quiz_marks (marks out of 100). There are
no missing-value codes.
Question: fit quiz_marks on study_hours by least squares and
interpret the slope and intercept with units. Write R code
(base R, lm) and Python code (pandas, scipy linregress) that
first print the number of rows, missing cells and both ranges,
then print intercept, slope, SSE, correlation and both sample
standard deviations. State which value each function returns
first. Check linearity and outliers from a scatterplot summary.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Rescaling units

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week), quiz_marks (marks out of 100). No missing codes.
Question: refit the least squares line with study time in
minutes, and again with the score as a proportion of 100.
Write R code (base R, lm) and Python code (pandas, scipy
linregress) that first print rows and missing cells, then both
new slopes and intercepts with units, and the correlation each
time. Explain percentage points versus percent. Check that the
fitted values are unchanged apart from the rescaling.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Centring

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week, 1 to 12, so 0 was not observed), quiz_marks (marks
out of 100). There are no missing-value codes.
Question: fit quiz_marks on study_hours, then on study_hours
centred at 5, then centred at its mean. Write R code (base R,
lm with I()) and Python code (pandas, scipy linregress) that
first print rows and missing cells, then each intercept and
slope with units. Say which intercepts may be interpreted and
why, and confirm the slope and SSE do not change.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Extrapolation

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week, observed range 1 to 12), quiz_marks (marks out of
100, so 100 is a ceiling). There are no missing-value codes.
Question: fit the least squares line and predict at 5, 12 and
20 hours per week, flagging any prediction outside the
observed range. Write R code (base R, lm and predict) and
Python code (pandas, scipy linregress) that first print rows,
missing cells and the observed range. Warn me if a prediction
breaks the mark ceiling, and refuse to interpret it.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Method transfer

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/cycling_transfer_synthetic.csv (scoped: T10_2/cycling_transfer_synthetic.csv) has 14
rows, one per rider. Variables: rider_id (ID), training_hours
(hours per week, 2 to 11), time_10km_min (minutes for 10 km).
There are no missing-value codes.
Question: fit time_10km_min on training_hours by least squares,
interpret the slope and intercept with units, and restate the
slope per minute of training. Write R code (base R, lm) and
Python code (pandas, scipy linregress) that first print rows,
missing cells and the observed range, then intercept, slope,
correlation and SSE. Flag any prediction outside 2 to 11 hours.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Follow-ups

```text
Follow-up 1 (debug): "Here is the exact error message and the
line that caused it. Explain the cause and fix only that line;
do not change any numbers or method."
Follow-up 2 (assumptions): "Check linearity, outliers and the
observed x range for this fit. If a check fails, name the
problem, say what you would change, and rerun."
Follow-up 3 (cross-check): "Repeat the fit in the other
language, matching every default (intercept included, standard
deviation divisor). Explain any difference that remains."
Follow-up 4 (units): "Restate the slope and intercept in the
new units I name, show the rescaling factor, and confirm the
fitted values and correlation are unchanged."
```

## Prompt card

```text
Prompt card: least squares (Topic 10.2)
1. Name the file, n, variables, types, units, missing codes.
2. Name the method: least squares, y on x, intercept included.
3. Ask for R (base R lm) and Python (pandas, scipy) code.
4. Print rows, missing cells and the x range first.
5. Print intercept, slope with units, SSE and correlation.
6. Check linearity, outliers and extrapolation; state range.
7. Keep results, interpretation, assumptions separate.
8. No causal verbs unless the design supports them.
9. Five-clause contract applies; synthetic or approved data
   only, on your CUHK Copilot account.
10. No randomness, so no seed is needed. Audit with C.R.O.S.S.
```
