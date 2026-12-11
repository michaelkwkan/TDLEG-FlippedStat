# Topic E4.14 prompts (source only; students copy from the PDF)

## Weak prompt (do not use; never before the submission gate)

```
Scores went up. Analyse gain_summary_synthetic.csv (scoped: E4_14/gain_summary_synthetic.csv) and tell me if the elective works.
```

## Improved prompt (paste after the five-clause contract, Topic 1.4; post-gate only)

```
I am a student debriefing a synthetic teaching illustration after submitting a post-check. The file 'gain_summary_synthetic.csv' (scoped: E4_14/gain_summary_synthetic.csv) has 1 row and 5 columns: cohort, enrolled, completers, mean_gain_pp and sd_gain_pp. The values are enrolled 45 students, completers 38 students, mean gain 9.5 percentage points and standard deviation of individual gains 8.0 percentage points. There are no missing-value codes. My question is: what are the attrition rate, the standard error of the mean gain and the 95 percent t interval for the mean gain among completers, and what may that interval not be used to claim?
Please write R code (base R only) and Python code (pandas, numpy and scipy) that: (1) prints the number of rows and missing cells first; (2) prints enrolled, completers and the attrition percent; (3) computes the standard error as the standard deviation divided by the square root of completers; (4) uses the t critical value with completers minus 1 degrees of freedom and prints the interval; (5) checks item 1 as 18.0 divided by 4.0 times 6.0 and item 3 as 58 minus 42, all divided by 8. Name the interval method and its degrees of freedom. Do not claim that the gain proves the elective caused improvement, and do not generalise beyond completers. State the assumptions and the attrition, equating and practice-effect limits. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```
1. 'Also print how many students are missing from the comparison, and restate every result as completers only.'
2. 'Explain each line of this code, and tell me what every default does, especially the t quantile, the missing-value handling, and which n divides the standard deviation.'
3. 'This interval treats the 38 gains as independent and uses a t reference distribution. What can it not establish about attrition, equating and practice effects?'
4. 'Recompute the standard error and the interval by hand in the reply, showing the arithmetic.'
5. 'Draft the five-line memo with the headings Measured, Missing, Comparison, Supported and Not supported, and make the last line name a real over-claim.'
```

## Method-transfer prompt

```
I am a student debriefing a synthetic teaching illustration after submitting a post-check. The file 'transfer_gain_summary_synthetic.csv' has 1 row and 5 columns: cohort, enrolled, completers, mean_gain_pp and sd_gain_pp. The values are enrolled 52 students, completers 44 students, mean gain 7.2 percentage points and standard deviation of individual gains 9.6 percentage points. There are no missing-value codes. My question is: what are the attrition rate, the standard error of the mean gain and the 95 percent t interval for the mean gain among completers, and what may that interval not be used to claim?
Please write R code (base R only) and Python code (pandas, numpy and scipy) that: (1) prints the number of rows and missing cells first; (2) prints enrolled, completers and the attrition percent; (3) computes the standard error as the standard deviation divided by the square root of completers; (4) uses the t critical value with completers minus 1 degrees of freedom and prints the interval, and names one default that differs between R and Python; (5) drafts the five-line memo with the headings Measured, Missing, Comparison, Supported and Not supported. Do not claim that the gain proves the elective caused improvement, and do not generalise beyond completers. State the assumptions and the attrition, equating and practice-effect limits. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.
```

## Prompt card

```
I am a student debriefing a synthetic teaching illustration after submitting a post-check. The file '[file]' has [rows] row and [columns] columns: [column names and units]. The values are enrolled [enrolled] students, completers [completers] students, mean gain [mean] percentage points and standard deviation of individual gains [sd] percentage points. Missing codes are [codes/none]. My question is: what are the attrition rate, the standard error of the mean gain and the 95 percent t interval for the mean gain among completers, and what may that interval not be used to claim?
Please write R code (base R only) and Python code (pandas, numpy and scipy) that: (1) prints the number of rows and missing cells first; (2) prints enrolled, completers and the attrition percent; (3) computes the standard error as the standard deviation divided by the square root of completers; (4) uses the t critical value with completers minus 1 degrees of freedom and prints the interval; (5) drafts the five-line memo with the headings Measured, Missing, Comparison, Supported and Not supported. Name the interval method and its degrees of freedom. Do not claim that the gain proves the elective caused improvement, and do not generalise beyond completers. State the assumptions and the attrition, equating and practice-effect limits. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```
