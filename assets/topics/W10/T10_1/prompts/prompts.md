# Topic 10.1 prompts (source only)

## model_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_hours_synthetic.csv (scoped: T10_1/study_hours_synthetic.csv) has 12 rows.
Variables: student_id (ID), study_hours (hours per week,
numeric), quiz_score (marks out of 100, numeric). There are
no missing-value codes. Hours were self-selected, not assigned.
Question: describe the fitted straight line for mean quiz
score against study hours, and state what the file alone
cannot establish about the model assumptions.
Write R code (base R, lm) and Python code (pandas, numpy,
scipy) that first print rows, missing cells, and the range
and mean of each variable. Then fit the line and print the
intercept a and slope b with units, the fitted value at the
mean of x, the residual for student 6, the residual signs in
x order, the mean absolute residual in each half of x, and
the residual SD with denominator n - 2. Also print the numpy
std of the residuals with ddof=1, labelled as the wrong
denominator, for comparison. Check linearity and equal
spread from the residual signs and halves, and list which of
linearity, independence, equal variance and normality this
file alone cannot establish. Keep results, interpretation
and assumptions separate. Use no causal language, because
hours were self-selected. The five-clause prompt contract
(Topic 1.9) applies. There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## followups

```text
Follow-up 1 (scope): Predict the mean score at 20 study
hours from the same fitted line. Before reporting the number,
check it against the observed x range and the 100-mark
ceiling, and say whether the prediction should be reported.
Follow-up 2 (sensitivity): Refit the line without student 12
(x = 12, y = 80) in both languages. Report how a and b move,
and explain in one sentence why one point can move the slope.
Follow-up 3 (assumptions): List the residuals in x order with
their signs, and give the mean absolute residual in the lower
and upper halves of x. Say what pattern would suggest a bent
mean or a fan, and whether these data show that pattern.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/delivery_transfer_synthetic.csv has
14 rows. Variables: trip_id (ID), distance_km (kilometres,
numeric), minutes (delivery time in minutes, numeric).
There are no missing-value codes. Trips were observed, not
assigned to distances.
Question: describe the fitted straight line for mean delivery
time against distance, and state what the file alone cannot
establish about the model assumptions.
Write R code (base R, lm) and Python code (pandas, numpy,
scipy) that first print rows, missing cells, and the range
and mean of each variable. Then fit the line and print the
intercept a and slope b with units, the fitted value at the
mean of x, the residual signs in x order, and the residual
SD with denominator n - 2, plus the numpy std with ddof=1
labelled as the wrong denominator. State the order in which
numpy polyfit returns its coefficients. Keep results,
interpretation and assumptions separate. Use no causal
language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed. Use
synthetic or approved open data only.
```

## prompt_card

```text
Prompt card - Topic 10.1 The simple linear model
I am a non-statistics major using Copilot on my CUHK account,
analysing synthetic or approved open data in [file] with
[n] rows. Variables are [x name, unit] and [y name, unit];
missing codes are [codes]; x was [assigned / self-selected].
My question is the fitted line for the mean of y at each x,
and what the file alone cannot establish about assumptions.
Write R code (base R, lm) and Python code (pandas, numpy,
scipy) that first print rows, missing cells, ranges and
means, then print a and b with units, the fitted value at
the mean of x, residual signs in x order, mean absolute
residual by halves of x, and the residual SD with
denominator n - 2 (never ddof=1). State the coefficient
order of polyfit. Check linearity and equal spread from
residuals; independence and normality cannot be proved from
the file. Separate results, interpretation and assumptions.
No causal language unless x was assigned. Five-clause
contract (Topic 1.4; revisited in Topic 1.9) applies. Seed only if randomness is
used; otherwise say no seed is needed.
```
