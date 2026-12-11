# Topic 10.8 prompts (Copilot, CUHK account; synthetic data only)

## Five-clause contract (paste first, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform
before trusting this output.
```

## Weak prompt (do not use)

```text
Fit a line to my clinic data and tell me whether
referrals cause waiting time. Remove any outliers so
R-squared looks good, then invert the slope to
predict referrals from waiting time.
```

## Improved prompt

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching
file "audit_synthetic.csv" described here; do not
invent rows. The file has 11 rows and 3 columns:
"session" (integer ID), "referrals" (referrals
booked, numeric, no missing-value code) and
"wait_10min" (mean waiting time in units of
10 minutes, numeric, no missing-value code).
Question: audit the simple linear regression of
waiting time on referrals. Write runnable R code
(base R, lm, hatvalues, cooks.distance) and runnable
Python code (pandas and numpy; build influence
measures from formulas and say so) that: (1) print
rows read, missing count, valid n and the referrals
range first; (2) report intercept, slope with units,
R-squared and adjusted R-squared named separately;
(3) report the slope again with waiting time in
minutes and state what happens to R-squared;
(4) give leverage, residual and Cook's distance for
the most influential row, then refit without that
row and report both fits side by side; do not
delete any row from the headline fit; (5) fit
referrals on waiting time as a separate regression,
report both slopes and their product, and never
invert a slope to reverse direction. There is no
randomness in this task, so no seed is needed; say
so. Check linearity, equal variance, independence
and far points, and state what the code cannot
check. Separate results, interpretation and
assumptions. Do not use causal verbs. Follow the
five-clause prompt contract pasted above this prompt.
```

## Follow-up prompts

```text
Debugging: Here is the error message I got: [paste
it]. Explain what it means, give corrected code
showing what changed, and print rows, missing count
and valid n again before any fit.

Defaults: Which defaults did your code use for the
intercept, adjusted R-squared, leverage and Cook's
distance in R and in Python? Where did Python have
to build a measure by hand, and what formula and
divisor did it use?

Assumptions: Plot residuals against referrals and
against fitted values in both languages. Is there a
bend, a fan shape or a far point, and what can this
file not tell you about independence or about why
the far session differs?

Cross-check: Recompute the product of the two
slopes and compare it with R-squared. Then refit
without the most influential row in the other
language and compare every number line by line.
```

## Method-transfer prompt

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching
file "transfer_library_synthetic.csv" (scoped: T10_8/transfer_library_synthetic.csv): 13 rows,
"member" (integer ID), "visits" (library visits in a
term, numeric, no missing-value code) and "books"
(books borrowed, numeric, no missing-value code).
Audit the regression of books on visits exactly as
in the clinic audit: print rows, missing count,
valid n and range first; report slope with units,
R-squared and adjusted R-squared; give leverage,
residual and Cook's distance for the most
influential row and both fits with and without it;
fit visits on books separately and check the slope
product against R-squared; never invert a slope.
Write runnable R code (base R) and Python code
(pandas, numpy). No randomness, so no seed is
needed; say so. Separate results, interpretation
and assumptions; no causal verbs. Follow the
five-clause prompt contract pasted above.
```

## Prompt card

```text
You are helping a [course/context] student. Use only
the [synthetic or approved open] file "[file]" with
[N] rows: "[x]" ([type, unit, missing code]) and
"[y]" ([type, unit, missing code]). Audit the
regression of [y] on [x]: slope with units is one
claim, R-squared with n and the x-range is another.
Write runnable R code (base R, lm, hatvalues,
cooks.distance) and Python code (pandas, numpy)
that print rows, missing count, valid n and range
first; report intercept, slope with units,
R-squared and adjusted R-squared separately; rescale
[y] to [new unit] and state the new slope and
R-squared; give leverage, residual and Cook's
distance for the most influential row and report
fits with and without it, deleting nothing from the
headline fit; fit [x] on [y] separately, report
both slopes and their product, never invert. State
whether a seed is needed. Check linearity, equal
variance, independence and far points, and say what
the code cannot check. Separate results,
interpretation and assumptions; no causal verbs.
Follow the five-clause contract pasted above.
```

