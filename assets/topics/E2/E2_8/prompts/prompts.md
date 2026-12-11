# Topic E2.8 prompts (source file; students copy from the slides)

## Weak grid prompt (do not use)

```text
Predict the pass probability for a student who attends tutorials and
tell me how much tutorials raise the pass probability.
```

## Improved grid prompt

```text
You are a statistics tutor helping me compute predicted
probabilities from a logistic regression. Use Copilot with
my CUHK account and only the attached synthetic file
pass_synthetic.csv. Do not use any real data.
The file has 240 rows, one per synthetic student, and three
columns: hours (study hours per week, numeric), tutorial
(1 = attends tutorials, 0 = does not; 0 is the reference
level) and pass (1 = passed, 0 = did not pass; this is the
positive class). There are no missing-value codes; report
any missing values you find instead of dropping rows.
First print the rows and columns you read, the missing
values in each column, the number who passed and the
number who attended tutorials.
Then fit a logistic regression of pass on hours and
tutorial. Report the three coefficients with standard
errors, and the odds ratio for tutorial with a Wald 95
percent confidence interval, naming the Wald method.
Then predict on a grid: hours equal to 2, 6 and 10, each
with tutorial equal to 0 and to 1. For every grid row
report hours, tutorial, the linear predictor eta on the
log-odds scale, and the predicted probability p. State
explicitly which scale each column is on, and check that
every p lies between 0 and 1 and that p equals
1 / (1 + exp(-eta)).
Write runnable code in R (base R only, glm with family
binomial) and in Python (pandas, numpy and statsmodels
Logit), and show the actual output of each. In R state
whether predict uses type "link" or type "response"; in
Python state that the default prediction is a probability
and show how you obtained eta. There is no randomness in
this task, so no seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, because
tutorial attendance was not assigned. Do not describe the
odds ratio as a percentage increase in probability.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.
```

## Weak baseline prompt (do not use)

```text
The odds ratio is 2.44, so how much will the pass rate go up if
everyone attends tutorials? Give me one number.
```

## Improved baseline prompt

```text
You are a statistics tutor helping me turn an odds ratio
into probability differences. Use Copilot with my CUHK
account and only the attached synthetic file
pass_synthetic.csv. Do not use any real data.
The file has 240 rows, one per synthetic student, and three
columns: hours (study hours per week, numeric), tutorial
(1 = attends tutorials, 0 = does not; 0 is the reference
level) and pass (1 = passed, 0 = did not pass). There are
no missing-value codes; report any missing values you
find instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, and the numbers who passed and who
attended tutorials. Then fit a logistic regression of
pass on hours and tutorial and report the coefficients.
Using the fitted tutorial odds ratio, take baseline
probabilities 0.02, 0.10, 0.20, 0.50, 0.80 and 0.95. For
each baseline convert to odds, multiply the odds by the
odds ratio, convert back to a probability, and report the
new probability, the gain in percentage points and the
risk ratio. Never multiply a probability by the odds
ratio.
Then compute the average predicted difference: predict
every one of the 240 rows twice, once with tutorial set
to 0 for all rows and once with tutorial set to 1 for all
rows, holding hours at each row's observed value. Report
the two mean predicted probabilities and their difference
in percentage points. Label it a model-implied average
difference, not a causal effect.
Write runnable code in R (base R only, glm with family
binomial) and in Python (pandas, numpy and statsmodels
Logit), and show the actual output of each. State the
prediction scale in each language. There is no randomness
in this task, so no seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, because
attendance was not assigned.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.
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

## Follow-up prompts: grid

```text
Follow-up 1: Add hours equal to 4 and 8 to the grid, with
both tutorial values, and report eta and p for the new
rows. At which hours value is the tutorial gap widest?
Follow-up 2: Add a Wald 95 percent confidence interval
for p at hours equal to 6, for both tutorial values,
computed on the eta scale and back-transformed. Name the
method and show the standard error of eta.
Follow-up 3: Refit with tutorial equal to 1 as the
reference level. Which coefficients change sign or value,
and do any of the six predicted probabilities change?
```

## Follow-up prompts: baseline

```text
Follow-up 1: Apply the same odds ratio to a baseline
probability of 0.35. What is the new probability and the
gain in percentage points, and how does it compare with
the gain at a baseline of 0.50?
Follow-up 2: Report the tutorial risk ratio at hours
equal to 2, 6 and 10 from the prediction grid. Why does
it change when the odds ratio does not?
Follow-up 3: Compute 1 divided by the average predicted
difference. Explain in one sentence why calling it a
number needed to treat would need a causal design.
```

## Method-transfer prompt

```text
You are a statistics tutor helping me compute predicted
probabilities from a logistic regression. Use Copilot with
my CUHK account and only the attached synthetic file
transfer_workshop_synthetic.csv (scoped: E2_8/transfer_workshop_synthetic.csv). Do not use any real data.
The file has 320 rows, one per synthetic workshop student,
and three columns: practice_hours (practice hours per
week, numeric), mentor (1 = has a mentor, 0 = does not;
0 is the reference level) and completed (1 = completed
the workshop, 0 = did not; this is the positive class).
There are no missing-value codes; report any missing
values you find instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, the number who completed and the
number with a mentor. Then fit a logistic regression of
completed on practice_hours and mentor. Report the
coefficients with standard errors and the odds ratio for
mentor with a Wald 95 percent confidence interval.
Then predict on a grid: practice_hours equal to 1, 5 and
9, each with mentor equal to 0 and to 1, reporting the
linear predictor eta and the predicted probability p for
every row, with the scale of each column stated. Also
compute the average predicted difference from toggling
mentor over all 320 rows, holding practice_hours at each
row's observed value, and label it model-implied.
Write runnable code in R (base R only, glm with family
binomial) and in Python (pandas, numpy and statsmodels
Logit), and show the actual output of each. State the
prediction scale and reference level in each language.
There is no randomness in this task, so no seed is
needed. Keep results, interpretation and assumptions
separate, and do not use causal language.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.
```

## Prompt card

```text
PROMPT CARD: PREDICTED PROBABILITIES
Fill in every bracket before pasting into Copilot (CUHK
account), with a synthetic or approved open file attached.
1. Role and file: "You are a statistics tutor. Use only
the attached file [name], [n] rows, one row per [unit].
Columns: [name, meaning, type, unit, missing codes]. The
positive class is [event], coded [value], and the
reference level of [indicator] is [value]."
2. Counts first: "Print rows read, missing per column,
and the counts of the outcome and the indicator before
fitting anything."
3. Model: "Fit logistic regression of [outcome] on
[predictors]. Report coefficients with standard errors
and odds ratios with Wald 95 percent intervals, naming
the Wald method."
4. Grid, both scales: "Predict at [predictor values] for
both levels of [indicator]. Report eta (log-odds) and p
(probability) for every row, state each scale, and check
p = 1 / (1 + exp(-eta)) and 0 < p < 1."
5. Baseline: "Apply the odds ratio to baselines [list]:
convert to odds, multiply, convert back. Report the new
probability, the gain in percentage points and the risk
ratio. Never multiply a probability by an odds ratio."
6. Average difference: "Toggle [indicator] for every row,
holding other predictors at observed values. Report both
mean predicted probabilities and the difference, labelled
model-implied, not causal."
7. Code and defaults: "Give runnable R (base R, glm
binomial; state predict type link or response) and
Python (pandas, statsmodels Logit; default prediction is
a probability) code with actual output. No randomness, so
no seed is needed [or: set seed ...]."
8. Scope: "Separate results, interpretation and
assumptions. No causal language unless treatment was
assigned. End with a one-sentence C.R.O.S.S. audit."
Then append the five-clause contract from Topic 1.4.
```
