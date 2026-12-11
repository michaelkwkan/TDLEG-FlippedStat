# Topic 11.3 prompts (source only; students copy from the slides)

## weak_prompt

```text
Does effort improve scores, and is treatment B better?
Adjust for everything in the files and tell me what to do.
```

## improved_prompt

```text
You are helping a non-statistics major in a CUHK statistics
course. Use only the synthetic teaching files described here;
do not invent rows, and do not use real student or patient
data. File 1 is "effort_prior_synthetic.csv" with 400 rows:
"id" (integer ID), "effort" (numeric study-effort index),
"prior" (numeric prior-attainment index, recorded before the
score) and "score" (numeric score). File 2 is
"hospital_recovery_synthetic.csv" with 450 rows: "id"
(integer ID), "treatment" (text, A or B), "severity" (text,
mild or severe, recorded before treatment) and "recovered"
(1 = recovered, 0 = not). Neither file has missing-value
codes; still print the row count and missing count for each
file first, and use identical rows for every model compared.
Question 1: fit score on effort, then score on effort and
prior, then prior on effort, all by least squares; report
both effort slopes, the prior slope, the delta slope, and
check numerically that short = long effort slope + prior
slope times delta. Question 2: tabulate recovery rates by
treatment within each severity stratum and pooled, standardise
both treatments to a 50/50 severity mix, and fit recovered on
treatment and severity, naming the reference level of each
factor. Classify every covariate as pre-treatment or not
before adjusting; do not adjust for any post-treatment
variable such as length of stay, and report the smallest
treatment-by-severity cell count as the overlap check.
Write runnable R code (base R, lm and tapply) and runnable
Python code (pandas and numpy) that print n and missing
counts first. There is no randomness in this task, so no
seed is needed; say so. Check linearity and functional form
(for example an added prior-squared term), overlap, and
state what the code cannot check: unmeasured confounding
and measurement error. Separate computed results,
interpretation and assumptions. Do not use causal language,
because neither design assigned the exposure. Follow the
five-clause prompt contract from Topic 1.9 pasted above
this prompt.
```

## followup_prompts

```text
Debug: "Here is the error message I got: [paste it]. Explain
what it means and give corrected code, showing what changed.
Did both models use exactly the same rows?"
Explain the defaults: "Explain each line. Which level does R
use as the reference for treatment and severity, how is the
same choice made in the Python design matrix, and where is
the intercept in each language?"
Standardise differently: "Now standardise both treatments to
the combined severity mix of the whole file instead of 50/50.
Show the new rates and say whether the gap changed."
Check assumptions: "Add a prior-squared term to the long
model and report its coefficient. What would a curved
confounding path do to the adjusted slope, and what can this
file not tell you about unmeasured confounding?"
Cross-check: "Recompute the short slope from the long slopes
and delta, and the pooled rates from the stratum rates and
weights. Do both identities hold to four decimals in R and
in Python?"
```

## transfer_prompt

```text
You are helping a non-statistics major in a CUHK statistics
course. Use only the synthetic teaching file
"coaching_transfer_synthetic.csv" with 180 rows: "id"
(integer ID), "coaching" (numeric coaching index),
"baseline" (numeric baseline index, recorded before
coaching) and "improvement" (numeric improvement score).
There are no missing-value codes; still print n and missing
counts first and use identical rows for every model. Fit
improvement on coaching, then improvement on coaching and
baseline, then baseline on coaching, by least squares in R
(base R, lm) and Python (pandas, numpy). Report both
coaching slopes, the baseline slope and delta, and check
that short = long coaching slope + baseline slope times
delta. There is no randomness, so no seed is needed; say
so. Check functional form and overlap, classify baseline
as pre-treatment or not, and state what adjustment cannot
fix here. Separate results, interpretation and assumptions;
no causal language. Follow the five-clause prompt contract
from Topic 1.9 pasted above this prompt.
```

## prompt_card

```text
You are helping a [course/context] student. Use only the
[synthetic or approved open] file "[file]" with [N] rows:
"[x]" ([type, unit, timing, missing code]), "[z]"
([type, unit, timing, missing code]) and "[y]" ([type,
unit, missing code]). Print n and missing counts first and
use identical rows for every model. Fit [y] on [x], then
[y] on [x] and [z], then [z] on [x] by least squares in R
(base R, lm) and Python (pandas, numpy); report both [x]
slopes, the [z] slope and delta, and check short = long
[x] slope + [z] slope times delta. If [x] or [z] is a
factor, also give stratum and pooled rates, standardised
rates with named weights, and the reference level of each
factor. Classify every covariate as pre-treatment or not;
never adjust for a mediator or a collider. State whether a
seed is needed (only if randomness is used). Check
functional form and overlap, and state what adjustment
cannot fix: unmeasured confounding and measurement error.
Separate results, interpretation and assumptions; no causal
language unless the design assigned the exposure. Follow
the five-clause prompt contract from Topic 1.9.
```

