# Topic 3.7 Missing data as a decision -- prompts

<!-- Source only: the student-facing copy-ready text is in the slide appendix. -->

Use with Copilot on your CUHK account, synthetic or approved open data only.
Paste the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) before the improved prompt.

## Weak prompt (do not use)

```text
What is the average sleep? Analyse my data and fill in any blanks.
```

It names no file, no variables, no missing-value codes and no method, and it
invites the tool to invent observations by filling blanks.

## Improved prompt (in full)

```text
I am a non-statistics major analysing synthetic teaching data about
student sleep and commutes. The file survey_sleep_commute_synthetic.csv
has 60 rows and 6 columns: id (integer), faculty (categorical), year
(integer), sleep_hours (numeric, hours, missing shown as a blank or the
word unknown), commute_min (numeric, minutes, with -99 meaning missing)
and satisfaction_1to5 (integer 1-5). My question is: how many rows
actually enter each summary, and how far could the missing rows move the
mean sleep?

Please write R code (base R) and Python code (pandas and numpy) that:
(1) prints the number of rows, the missing count for each variable and
the number of complete cases first, before any statistic; (2) reports
the analysed n for every statistic, the available-case mean, median and
SD of sleep and of commute, and the complete-case (both variables valid)
means; (3) computes sensitivity bounds for the full-file mean sleep
assuming the 4 missing values lie between 4 and 10 hours, stating that
assumption; (4) shows a mean-filling comparison (SD and naive standard
error before and after filling) only to audit what filling does, not as
a recommendation. There is no randomness, so no seed is needed; say so.
Check the assumptions: state that the missingness mechanism
(MCAR/MAR/MNAR) cannot be verified from the observed data, and that
available-case and complete-case means describe different sets of rows.
Present computed results, interpretation and assumptions in separate
sections, with no causal language. Follow the five-clause prompt
contract pasted above.
```

## Follow-up prompts

### Debugging

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

The output changes from a guess to an explained fix that you can re-run; a common first error is averaging the -99 commute codes because they were never declared missing, which drags the mean commute far below 45.45 min.

### Explain the code

```text
Explain each line of this code, and tell me what every default argument
does -- especially na.rm in R and skipna and ddof in Python.
```

This is how the silent analysed-n change in pandas would surface.

### Check assumptions

```text
What are we assuming about the 4 missing sleep values when we report
6.91 h? Recompute the sensitivity bounds if they could lie between 3 and
11 hours instead.
```

The bounds widen beyond [6.71, 7.11] h, which shows that the assumed range is part of the answer.

### Cross-check

```text
Plot the analysed n for sleep, commute and complete cases as bars, in
both R and Python so I can cross-check, and label each bar with its n.
```

The bar chart in this section is that figure, redrawn in TikZ from the same output.

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context]. The file [file] has [n]
rows; [var1] is [type, unit, missing codes] and [var2] is [type, unit,
missing code]. My question is [how many rows enter each summary / how
far could missing rows move it]. Please write R (base R) and Python
(pandas, numpy) code that prints rows, missing counts and complete cases
first, then reports the analysed n beside every statistic,
available-case and complete-case means, and sensitivity bounds under a
stated range for the missing values; show any mean-filling only as an
audit, never as a fix. State that the missingness mechanism cannot be
verified from the observed data. Separate results, interpretation and
assumptions; no causal language. Follow the five-clause prompt contract.
```
