# Topic 2.6 Proportions and margin of error - prompts (v1.4)

Paste into Copilot (CUHK account) after the five-clause prompt contract
(Topic 1.9); synthetic or approved open data only. Prompt texts below are
identical to the copy-ready listings on the slides and in the slide appendix.

## Weak prompt (do not use)

```text
What percentage commute long and what is the margin of error? Analyse my data.
```

## Improved prompt (use this; slides split it into parts 1 and 2)

```text
I am a non-statistics major analysing synthetic teaching data about student commutes. The file "commute_synthetic.csv" (scoped: T2_6/commute_synthetic.csv) has 612 rows and 3 columns: "student_id" (integer), "commute_min" (numeric, minutes, -99 = missing) and "long_commute" (indicator: 1 if over 45 minutes, 0 otherwise, -99 missing). The scenario states a random sample of undergraduates. My question: what proportion commute over 45 minutes, and is "more than 40%" supported? Write R code (base R) and Python code (pandas, numpy, statsmodels) that: (1) prints rows, missing count and valid n first; (2) computes p-hat as the mean of the 0/1 indicator, the plug-in SE, and the approximate 95% Wald (normal-approximation) MOE and interval, naming the method; (3) checks both counts >= 10 and also reports Wilson score and Clopper-Pearson exact intervals, stating every default relied on. There is no randomness in this calculation, so no seed is needed; say so. Separate results, interpretation and assumptions; state that the MOE covers sampling error only, not bias or design flaws; no causal language.
Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts (paste one at a time after the first answer)

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed.
```

2. Explain the defaults:

```text
Explain each line, and tell me what every default does - especially correct=TRUE in R prop.test and method='normal' in statsmodels. Which interval did each default actually compute?
```

3. Check assumptions:

```text
Is the Wald interval trustworthy here, and what changes if the sample was self-selected, clustered or weighted?
```

4. Plot it:

```text
Draw the Wald, Wilson and exact intervals on one number line with the 0.40 threshold marked, in both R and Python so I can cross-check.
```

5. Cross-check by hand:

```text
Recompute p-hat from x and n, and recompute the MOE from the formula. Do they match the code output to four decimals?
```

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context]. The file [file] has [N] rows; [indicator] is 1/0 with [missing code] meaning missing, from [stated sampling design]. My question is: what proportion [event], and is the claim [threshold] supported? Please write R (base R) and Python (pandas, numpy, statsmodels) code that prints rows, missing count and valid n first, then p-hat (mean of 0/1), the plug-in SE, and the named approximate 95% Wald interval, checks both counts >= 10, and also reports Wilson and exact intervals with defaults stated. If the task involves randomness, set seed [seed]; otherwise state that no seed is needed. Separate results, interpretation and assumptions; the MOE covers sampling error only, not bias or design flaws; no causal language. Follow the five-clause prompt contract.
```
