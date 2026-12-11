# Topic E2.15 prompts (source only; students copy from the slides)

Post-submission use only: nothing here may be used before the
post-check has been submitted.

## Weak prompt (do not use)

```text
Fit a logistic model to completion.csv and tell me what works.
```

## Improved prompt

```text
I am a student writing the audit memo for Elective E2 after submitting
the post-check. Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is completion_synthetic.csv with 240
rows, one row per synthetic student. Columns: student_id (integer id),
prior (numeric prior mark, blank if missing), hours (numeric study
hours, blank if missing), reminder (1 if a reminder was recorded, 0 if
not; reminder was not assigned) and complete (1 if completed, 0 if
not). Missing values are blank cells; I expect 9 blanks in prior and 6
in hours, so please confirm the rows and missing values first.
Question: in a logistic regression of complete on prior, hours and
reminder, what are the odds ratios for hours and for reminder, each
with a 95 percent Wald confidence interval on the log-odds scale, and
what are the predicted completion risks at prior 65 and hours 5 with
reminder 0 and with reminder 1? Name reminder 0 as the reference level
and convert the reminder odds ratio at that named baseline risk into a
risk ratio and a risk difference. Please write R code (base R only,
glm with family binomial) and Python code (pandas, numpy and
statsmodels) that first prints the row count and the missing values in
each column, then fits the model on complete cases and prints the
numbers above. Also print the mean, standard deviation and median of
hours in the analysed rows, stating the standard-deviation denominator
and the quantile method each tool uses by default. There is no
randomness, so no seed is needed. Check the assumptions you can check
from the file, including that complete, reminder are coded 0 or 1 and
that no analysed row has a blank, and state what you cannot check,
including linearity of prior and hours on the log-odds scale and any
confounding. Report computed results, interpretation and assumptions
in separate sections. Do not use causal verbs such as "makes",
"raises" or "works": reminder was not assigned, so report association
only and do not recommend a rollout. Append the five-clause contract
from Topic 1.4 after this prompt and follow it.
```

## Five-clause contract (verbatim, Topic 1.4)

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

## Follow-up prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the cause
and fix only that line, then rerun and show the row count and missing
values again before any model output.
2. Explain each line of this code, naming every default argument,
especially the reference level, the Wald interval method, the
standard-deviation denominator and the quantile method for the median.
3. Refit the same model and also report a profile-likelihood 95
percent interval for the reminder odds ratio beside the Wald interval.
State which method each interval uses and whether the verdict changes.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every number, and
list any default that makes the two outputs differ.
5. Rewrite your interpretation as the five memo lines Measured,
Missing, Comparison, Supported and Not supported, using only the
numbers already computed, naming the baseline risk, and making no
causal claim and no rollout recommendation.
```

## Memo-drafting prompt

```text
Here are my recomputed values: [paste them]. Draft the five lines
Measured, Missing, Comparison, Supported and Not supported using only
these numbers. Flag any line you cannot support from them. Use no
causal verb the design cannot pay for, invent no citation, and show
the formula behind every converted number. Append the five-clause
contract from Topic 1.4 after this prompt and follow it.
```

## Transfer prompt

```text
I am a student transferring the Elective E2 memo method to a new
synthetic teaching file after submitting the post-check. Use Copilot
with my CUHK account and only the attached file. The file is
transfer_workshop_synthetic.csv (scoped: E2_15/transfer_workshop_synthetic.csv) with 180 rows, one row per synthetic
student. Columns: student_id (integer id), prior (numeric prior mark,
blank if missing), attended (1 if the student attended a workshop, 0
if not; attendance was not assigned) and submitted (1 if the student
submitted on time, 0 if not). I expect 5 blanks in prior; please
confirm the rows and missing values first. Question: in a logistic
regression of submitted on prior and attended, what is the odds ratio
for attended with a 95 percent Wald confidence interval on the
log-odds scale, with attended 0 as the reference level, and what are
the predicted risks at prior 62 with attended 0 and attended 1?
Convert the odds ratio at that named baseline into a risk ratio and a
risk difference. Please write R code (base R only, glm with family
binomial) and Python code (pandas, numpy and statsmodels) that first
prints the row count and missing values, then fits the model on
complete cases. Also print the standard deviation and median of prior
in the analysed rows, stating each tool default. There is no
randomness, so no seed is needed. State the assumptions you can and
cannot check. Report results, interpretation and assumptions
separately. Do not use causal verbs: attendance was not assigned.
Append the five-clause contract from Topic 1.4 and follow it.
```

## Prompt card

```text
Prompt card: auditing an odds-ratio claim (post-submission use only).
Role: I am a student writing an audit memo. Use Copilot with my CUHK
account and only the attached synthetic or approved open file.
Data: file [name], [n] rows, one row per [unit]. Columns: [name, type,
unit and missing-value code for each column]. Design: [assigned or
not assigned; reference level].
First print the row count and missing values in each column, then fit
[outcome] on [predictors] by logistic regression in R (base R, glm,
family binomial) and Python (pandas, numpy, statsmodels).
Report odds ratios with 95 percent Wald intervals on the log-odds
scale, predicted risks on this grid [grid], and the conversion of
each odds ratio at the named baseline risk [baseline] into a risk
ratio and a risk difference. State the standard-deviation denominator
and quantile method for any summary. No randomness, so no seed is
needed [or: seed is ...]. Check the assumptions you can check and
state those you cannot. Separate results, interpretation and
assumptions. No causal verb unless the design assigned the treatment.
Append the five-clause contract from Topic 1.4 and follow it. End by
drafting Measured, Missing, Comparison, Supported, Not supported
from the computed numbers only.
```
