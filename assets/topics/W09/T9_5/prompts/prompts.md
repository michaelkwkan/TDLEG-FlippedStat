# Topic 9.5 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Did the labs work? Analyse the gains file and tell me if the
improvement is significant.
```

## Improved prompt

```text
I am a student checking my submitted Block C practice in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is postcheck_gains_synthetic.csv (scoped: T9_5/postcheck_gains_synthetic.csv) with 44 rows,
one row per starter. Columns: learner_id (text ID) and gain_points
(numeric paired gain in points on a 0 to 100 scale). The value -999
means missing because the learner did not complete the post-check;
it is not a real gain. Question: what is the mean gain among
completers, with a 95 percent t confidence interval, and what is the
attrition rate among starters? Also recheck this 2 by 2 table from
the practice: row 1 counts 30 and 20, row 2 counts 20 and 30.
Please write R code (base R only) and Python code (pandas, numpy,
scipy) that first prints the number of starters, completers and
missing values, then computes the mean, the standard deviation with
its denominator stated, the quartiles with the quantile method
stated, and the t interval. For the table, report the chi-square
statistic and p-value both with and without the Yates continuity
correction, and name which one each tool uses by default. There is
no randomness, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections. Do not
claim the labs caused any gain: there is no comparison group.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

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
and fix only that line, then rerun and show the starter, completer
and missing counts again.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator, the quantile method
and the Yates correction.
3. Plot a histogram of the completer gains with the bin width stated,
and mark the mean and the t interval on it. Do not plot the -999
missing-value code as data.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every number,
and list any default that makes the two outputs differ.
5. Rewrite your interpretation so it describes completers only,
states the attrition, and makes no causal claim about the labs.
```

## Transfer prompt

```text
I am a student checking a new synthetic cohort in the debrief. Use
Copilot with my CUHK account and only the attached synthetic
teaching file. The file is transfer_gains_synthetic.csv (scoped: T9_5/transfer_gains_synthetic.csv) with 46
rows, one row per starter. Columns: learner_id (text ID) and
gain_points (numeric paired gain in points on a 0 to 100 scale).
The value -999 means missing because the learner did not complete
the post-check; it is not a real gain. Question: what is the mean
gain among completers, with a 95 percent t confidence interval, and
what is the attrition rate among starters? Please write R code
(base R only) and Python code (pandas, numpy, scipy) that first
prints the number of starters, completers and missing values, then
computes the mean, the standard deviation with its denominator
stated, the quartiles with the quantile method stated, and the t
interval. There is no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in separate
sections. Do not claim any teaching caused the gain: there is no
comparison group.
```

## Prompt card

```text
PROMPT CARD: checking a paired gain after submission (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns [names, types,
units]; missing-value code [code] means [meaning], never data.
Question and method: [estimand], by [named method, e.g. one-sample
t interval for the mean paired gain]; report attrition separately.
Code: R ([packages]) and Python ([packages]); print starters,
completers and missing counts first; state every default (sd
denominator, quantile type, Yates correction on or off).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned treatment;
describe completers as completers, not as all starters.
Then append the five-clause contract, word for word.
```
