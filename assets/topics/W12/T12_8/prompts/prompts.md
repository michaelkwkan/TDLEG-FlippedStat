# Topic 12.8 prompts (source only; students copy from the slides)

## weak_prompt

```text
Did Block D work? Analyse the gains file and tell me if the
improvement is significant.
```

## improved_prompt

```text
I am a student checking my submitted Block D post-check in the
debrief, after submission. Use Copilot with my CUHK account and
only the attached synthetic teaching file. The file is
postcheck_gains_synthetic.csv (scoped: T12_8/postcheck_gains_synthetic.csv) with 45 rows, one row per starter.
Columns: learner_id (text ID) and gain_points (numeric paired
gain in percentage points). The value -999 means missing because
the learner did not complete the post-check; it is not a real
gain. Question: what is the mean gain among completers, with a
95 percent one-sample t confidence interval, and what is the
attrition rate among starters? Please write R code (base R only)
and Python code (pandas, numpy, scipy) that first prints the
number of starters, completers and missing values, then computes
the mean, the standard deviation with its denominator stated,
the quartiles with the quantile method stated, and the t
interval. There is no randomness, so no seed is needed. Check
the assumptions you can check from the file and say which you
cannot check, including the unequated forms and why learners
left. Report computed results, interpretation and assumptions
in separate sections. Do not claim Block D caused any gain:
there is no comparison group, and completers are not starters.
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
1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the starter,
completer and missing counts again.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator and the quantile
method in each language.
3. Plot a histogram of the completer gains with the bin width
stated, and mark the mean and the t interval on it. Do not plot
the -999 missing-value code as data.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every number,
and list any default that makes the two outputs differ.
5. Rewrite your interpretation so it describes completers only,
states the attrition and the unequated forms, and makes no
causal claim about Block D.
```

## transfer_prompt

```text
I am a student checking a new synthetic cohort in the debrief,
after submission. Use Copilot with my CUHK account and only the
attached synthetic teaching file. The file is
transfer_gains_synthetic.csv (scoped: T12_8/transfer_gains_synthetic.csv) with 52 rows, one row per starter.
Columns: learner_id (text ID) and gain_points (numeric paired
gain in percentage points). The value -999 means missing because
the learner did not complete the post-check; it is not a real
gain. Question: what is the mean gain among completers, with a
95 percent one-sample t confidence interval, and what is the
attrition rate among starters? Please write R code (base R only)
and Python code (pandas, numpy, scipy) that first prints the
number of starters, completers and missing values, then computes
the mean, the standard deviation with its denominator stated,
the quartiles with the quantile method stated, and the t
interval. There is no randomness, so no seed is needed. Check
the assumptions you can check from the file and say which you
cannot check. Report computed results, interpretation and
assumptions in separate sections. Do not claim any teaching
caused the gain: there is no comparison group.
```

## prompt_card

```text
PROMPT CARD: checking a post-check gain after submission (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account, after submission.
Data dictionary: [n] rows, one row per [unit]; columns [names,
types, units]; missing-value code [code] means [meaning], never data.
Question and method: [estimand], by [named method, e.g. one-sample
t interval for the mean paired gain]; report attrition separately.
Code: R ([packages]) and Python ([packages]); print starters,
completers and missing counts first; state every default (sd
denominator, quantile type).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked, e.g. unequated forms. Separate results, interpretation
and assumptions.
Scope: no causal language unless the design assigned treatment;
describe completers as completers, not as all starters.
Then append the five-clause contract, word for word.
```
