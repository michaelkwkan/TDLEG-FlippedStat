# Topic 7.4 prompts (synthetic data only, Copilot CUHK account)

Source file only; students copy the plain-text listings from the slides
and the copy-ready prompts appendix at the end of the deck.

## Five-clause contract

Use only the attached file. Before any analysis, report the rows and columns
you read and the missing values in each column.
Show the code or formula for every number. If you did not execute code, say
so.
Separate computed results, interpretation and assumptions.
Do not use causal language unless the design assigned the treatment. Do not
introduce thresholds, sources or figures that are not in the file or this
prompt.
End with three checks a human should perform before trusting this output.

## Weak prompt

Is the peak wait significantly longer than 4 minutes? Analyse my data.

## Improved prompt

I am a non-statistics major analysing synthetic teaching data about MTR
waiting times at University station. The file waits_synthetic.csv has 32
rows and 2 columns: period (categorical: peak, off_peak) and wait_min
(numeric, minutes, no missing-value codes; report any missing values you
find). My questions are: (a) is the peak mean wait compatible with a
reference of 4.0 minutes at the two-sided 5% level; (b) what is a 95%
interval for the peak standard deviation sigma; and (c) is the peak variance
larger than the off-peak variance, assessed two-sidedly because the
direction was not fixed in advance? Please write R code (base R) and Python
code (pandas, numpy, scipy) that: (1) prints the number of rows and the
missing count first; (2) uses 15 degrees of freedom for the t and chi-square
distributions and (15, 15) degrees of freedom for the F distribution, with
quantiles stated by the cumulative convention; (3) reports the t statistic,
the t critical value at cumulative probability 0.975, the two-sided p-value
and the 95% interval for the mean; the chi-square quantiles at cumulative
probabilities 0.025 and 0.975 and the 95% interval for sigma; and the F
statistic, the F critical value at cumulative probability 0.975 and the two-sided p-value; (4) checks the assumptions (normality, independence, skew of
waiting times). There is no randomness, so no seed is needed; say so. Do not
use the normal value 1.96, and do not report any one-sided p-value as the
answer. Present computed results, interpretation and assumptions in separate
sections, with no causal language. Follow the five-clause prompt contract
pasted above.

## Follow-ups

Debugging: "Here is the error message I got: [paste it]. Explain what it
means and give me corrected code, showing what changed."
Explain the code: "Explain each line of this code, and tell me what every
default argument does - especially lower.tail in R, sf versus cdf in scipy,
and ddof in numpy."
Check assumptions: "Waiting times are right-skewed. Which of the t, chi-
square and F results is most sensitive to that, and what should I report
instead or as well?"
Cross-check: "Redo the same calculation in the other language and compare
every number; explain any difference before changing anything."

## Method-transfer prompt

I am a non-statistics major analysing synthetic teaching data about canteen
queue times. The file transfer_queue_synthetic.csv has 20 rows and 1 column:
queue_min (numeric, minutes, no missing-value codes; report any missing
values you find). My question is: is the mean queue time compatible with a
reference of 5.5 minutes at the two-sided 5% level, and what is a 95%
interval for the mean? Please write R code (base R) and Python code (pandas,
numpy, scipy) that prints the number of rows and the missing count first,
uses 19 degrees of freedom with quantiles stated by the cumulative
convention, reports the t statistic, critical value, two-sided p-value and
interval, and checks normality, independence and skew. There is no
randomness, so no seed is needed; say so. Separate computed results,
interpretation and assumptions, with no causal language. Follow the five-
clause prompt contract pasted above.

## Prompt card

I am a non-statistics major analysing [synthetic/open] data in [file], with
[n] rows; [group] is [categorical levels] and [value] is [numeric, unit,
missing codes]. My question is [mean vs reference / interval for sigma /
variance ratio], assessed [two-sided / one-sided, fixed in advance because
...]. Please write R (base R) and Python (pandas, numpy, scipy) code that
prints n and missing counts first, states the degrees of freedom and the
cumulative quantile convention, reports the statistic, critical value,
p-value and interval for each of the t, chi-square and F distributions as
needed, and checks normality, independence and skew. There is no randomness,
so no seed is needed (or: set seed [..] because simulation is used).
Separate results, interpretation and assumptions; no causal language. [Paste
the five-clause contract.]
