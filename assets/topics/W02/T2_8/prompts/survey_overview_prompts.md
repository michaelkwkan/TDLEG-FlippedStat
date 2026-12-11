# Topic 2.8 — Prompts (Prompt → Code → Result)

Synthetic teaching data only (`data/w02_survey_synthetic.csv`, n = 60).
Use your CUHK Copilot account. Paste the five-clause prompt contract
(Topic 1.9) at the start of the lab first; the improved prompt below
points back to it.

Every prompt below is plain text in a fenced block, identical to the
copy-ready listings in the slides (including the appendix). The improved
prompt is split into three parts in the slides; copy parts 1-3 in
order — together they form the single prompt below.

## Lab prompt 1 — counts before summaries

```text
Describe this file, and first report the rows and columns that you read. Then, for each column, report its type, its unit if it has one, and the number of missing values, naming how missingness is coded. Then summarise sleep and commute by reporting the n that you used, the mean, the median, and the sample standard deviation. Show the code or the formula for every number, and state whether you executed it.
```

## Lab prompt 2 — improve the data dictionary

```text
Here is a short data dictionary and the first ten rows of the file. Improve the dictionary by giving a definition, a type, a unit, and the allowed values for each variable.
```

## Lab prompt 3 — critique the sampling plan

```text
Critique this sampling plan. Name each likely bias, and say which direction it might push the sleep and commute results. Propose a better design.
```

## Weak prompt (do not use)

```text
Describe this survey and tell me how much CUHK students sleep and how long they commute.
```

It names no file, no variables, no missing-value codes and no method,
and it invites a population claim the design cannot support. The tool
must guess — and its guess cannot be checked.

## Improved prompt (use this)

```text
I am a non-statistics major running a Copilot lab on synthetic teaching data. The file w02_survey_synthetic.csv has 60 rows and 6 columns: id (identifier), faculty (nominal: Arts, Business, Engineering, Medicine, Science, Social Science), year (ordinal, 1-4), sleep_hours (numeric, hours; missing coded as a blank or the text unknown), commute_min (numeric, minutes; missing coded as -99) and satisfaction_1to5 (ordinal, 1 = lowest to 5 = highest). My question is: what does this file contain, how much is missing and by which code, and what are the scoped summaries for these 60 respondents? Please write R code (base R) and Python code (pandas, numpy) that: (1) reads the file as raw text and prints the rows, columns and missing count by code for every column first; (2) converts the missing codes explicitly and prints the valid n for sleep, for commute and for both together; (3) reports mean, median, sample standard deviation, minimum and maximum for sleep and commute, and counts for faculty, year and satisfaction; (4) checks the minimum of each numeric column and states what sampling design would be needed before any claim about CUHK students. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language and no population claim. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

1. Debugging / explain:

```text
Here is the error or warning I got: [paste it]. Explain what it means, show what changed in the corrected code, and tell me what read.csv in R and read_csv in pandas each do by default with blanks, the text unknown and the number -99.
```

   Change shown in the lab: the commute mean moves from the wrong
   40.63 minutes (n = 60, -99 codes averaged in) to the correct
   45.45 minutes (n = 58) once the code is excluded explicitly.

2. Check assumptions / bias:

```text
Which of these summaries could be biased by who chose to reply, and in which direction might each bias push sleep and commute? Say where the direction is unknown, and do not invent population shares.
```

   Change shown in the lab: the claim is re-scoped from "CUHK students"
   to "these 60 synthetic respondents", and no margin of error or
   confidence interval (Wald, exact or otherwise) is reported for a
   non-random sample.

3. Cross-check:

```text
Recompute the same overview in the other language and list every number that differs, with the default responsible (standard-deviation denominator, quantile definition, missing-value handling).
```

   Change shown in the lab: R and Python agree on every headline number
   once the same codes are excluded; the remaining differences are
   formatting and defaults, not results.

## Prompt card (fill in the blanks)

```text
I am a non-statistics major analysing [context; synthetic or approved open data]. The file [file] has [n] rows and [k] columns: [var1] ([type, unit, missing codes]), [var2] ([type, unit, missing codes]). My question is [overview / missing counts / scoped summaries]. Please write R (base R) and Python (pandas, numpy) code that reads the file as raw text, prints rows, columns and missing counts by code first, converts missing codes explicitly, prints the valid n for every summary, and checks minima, maxima and variable types before summarising. State the seed if anything is random. Separate results, interpretation and assumptions; no causal or population claim unless the design supports it. Follow the five-clause prompt contract.
```
