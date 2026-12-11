# Topic 10.7 prompts (source only; students copy from the slides)

## Weak prompt (fit and interpret) - do not use

```text
Fit a line to my revision data and tell me how much
revision boosts quiz scores, in percent. Predict my
score if I revise for 12 hours.
```

## Improved prompt (fit and interpret)

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching file
"revision_quiz_synthetic.csv" described here; do not
invent rows. The file has 12 rows and 3 columns:
"student" (integer ID), "hours" (self-reported revision
hours in the week before a quiz, numeric, observed from
1 to 9) and "score" (quiz score in marks, numeric).
There are no missing values and no missing-value code.
The students chose their own hours; nothing was
assigned. Question: fit the simple linear regression
of score on hours by least squares, interpret the
slope and intercept with units, and judge the fit.
Write runnable R code (base R, lm and summary) and
runnable Python code (pandas and numpy) that:
(1) print rows read, missing count and valid n first;
(2) report the intercept and slope with units, their
standard errors and t statistics, the residual
standard deviation with its divisor and degrees of
freedom, and R-squared and adjusted R-squared named
separately; (3) predict at 6 and 9 hours, and flag
12 hours as outside the observed range before giving
any number for it; (4) print the residual range and
check |sum of residuals| < 1e-9. There is no randomness
in this task, so no seed is needed; say so. Check
linearity, equal variance, independence and far points
from a residual plot, and state what the code cannot
check. Separate results, interpretation and assumptions.
Use "associated" and "predicted" only: no causal verbs,
no percent language for the slope, and do not say that
R-squared explains students. Follow the five-clause
prompt contract pasted above this prompt.
```

## Follow-up prompts (fit and interpret)

```text
Follow-up 1 (debug): "Here is the error message I got:
[paste it]. Explain what it means and give corrected
code, showing what changed. Did the intercept get
dropped, and did score stay the outcome?"
Follow-up 2 (explain the defaults): "Explain each
line. Where does R add the intercept by default, in
what order does Python return the coefficients, which
divisor gives the residual standard deviation, and why
is adjusted R-squared smaller than R-squared here?"
Follow-up 3 (check assumptions): "Draw residuals
against hours in both languages. Is there a bend, a
fan shape or a far point, and what can this file not
tell you about independence or about cause?"
```

## Weak prompt (reproduce and audit) - do not use

```text
Check whether Copilot got the regression right and
fix its paragraph for me.
```

## Improved prompt (reproduce and audit)

```text
You are helping a non-statistics major in a CUHK
statistics course audit an AI answer. Use only the
synthetic teaching file "revision_quiz_synthetic.csv"
described here; do not invent rows. The file has
12 rows and 3 columns: "student" (integer ID), "hours"
(self-reported revision hours, numeric, observed from
1 to 9) and "score" (quiz score in marks, numeric).
There are no missing values. The students chose their
own hours; nothing was assigned. Copilot reported:
intercept 45.0 marks, slope 3.5, R-squared 0.949,
residual standard deviation 2.13 marks, predicted
score 66 at 6 hours, and the paragraph: "Each extra
revision hour boosts your score by 3.5 percent,
proving revision works. The model explains 94.9
percent of students, so at 12 hours you will score
87." Write runnable R code (base R, lm and summary)
and runnable Python code (pandas and numpy) that:
(1) print rows read, missing count and valid n first;
(2) reproduce the intercept, slope, R-squared,
residual standard deviation and prediction at 6
hours, and compare each with the Copilot value using
tolerances 0.05, 0.005, 0.001, 0.01 and 0.1, saying
"within tolerance" or "outside tolerance" for each;
(3) fit the reversed regression of hours on score and
print its slope, the product of the two slopes, and
the slope as a percent of the mean score; (4) check
|sum of residuals| < 1e-9 and |sum of hours times
residual| < 1e-9. There is no randomness, so no seed
is needed; say so. Then audit every verb, unit and
scope word in the paragraph and rewrite it correctly.
Separate results, interpretation and assumptions. No
causal verbs and no prediction beyond 9 hours stated
as a promise. Follow the five-clause prompt contract
pasted above this prompt.
```

## Follow-up prompts (reproduce and audit)

```text
Follow-up 1 (rounding or error): "For each quantity,
is the difference from the Copilot value rounding or
a real discrepancy? Show the difference, the tolerance
and your verdict, and say what you would check first
if a value fell outside its tolerance."
Follow-up 2 (reversed regression): "Explain why the
slope of hours on score is not 1 divided by 3.5. What
does the product of the two slopes equal, and which
question does each slope answer?"
Follow-up 3 (repair the verbs): "Rewrite the audited
paragraph so that every verb, unit and scope word is
earned by the design and the observed range. Keep the
numbers that survived reproduction and flag the
12-hour value as extrapolation."
```

## Method-transfer prompt

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching
file "transfer_seedlings_synthetic.csv" described
here; do not invent rows. The file has 12 rows and
3 columns: "seedling" (integer ID), "light_hours"
(hours of light per day, numeric, observed from 2 to
8) and "height_cm" (seedling height in centimetres,
numeric). There are no missing values. Question: fit
the simple linear regression of height_cm on
light_hours by least squares and judge the fit. Write
runnable R code (base R, lm and summary) and runnable
Python code (pandas and numpy) that print rows read,
missing count and valid n first; report intercept and
slope with units, residual standard deviation with
divisor and degrees of freedom, R-squared and adjusted
R-squared separately, and the largest absolute
residual with its light_hours value. There is no
randomness, so no seed is needed; say so. Separate
results, interpretation and assumptions; no causal
verbs and no percent language for the slope. Follow
the five-clause prompt contract pasted above.
```

## Prompt card

```text
You are helping a [course/context] student audit an AI
regression. Use only the [synthetic or approved open]
file "[file]" with [N] rows: "[x]" ([type, unit,
observed range, missing code]) and "[y]" ([type,
unit, missing code]). State the design: was [x]
assigned or self-chosen? Fit the simple linear
regression of [y] on [x] by least squares. Write
runnable R code (base R, lm, summary) and Python code
(pandas, numpy) that print rows read, missing count
and valid n first; report intercept and slope with
units, standard errors, residual standard deviation
with divisor and degrees of freedom, R-squared and
adjusted R-squared separately, predictions inside the
observed range with outside values flagged, residual
range, |sum of residuals| < 1e-9, and the reversed
slope with the product of the two slopes. Compare
reproduced values with the AI values using tolerances
decided in advance. State whether a seed is needed.
Check linearity, equal variance, independence and far
points from a residual plot, and say what the code
cannot check. Audit every verb, unit and scope word;
separate results, interpretation and assumptions; no
causal verbs unless the design assigned [x]. Follow
the five-clause prompt contract pasted above.
```
