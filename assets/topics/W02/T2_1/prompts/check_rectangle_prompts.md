# Topic 2.1 — Prompts (Prompt → Code → Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly.

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

```text
Check my survey data and tell me the average sleep.
```

It names no file, no grain, no variable types and no missing-value codes,
so the tool must guess — and it may average blanks, `unknown` or `-99`
codes as if they were real measurements.

## Improved prompt (use this)

```text
I am a non-statistics major checking synthetic teaching data before any
analysis. The file survey_synthetic.csv (scoped: T2_1/survey_synthetic.csv) (UTF-8) should be a tidy rectangle
with one row per student: 60 rows and 6 columns - id (integer identifier),
faculty (categorical text), year (integer 1-4), sleep_hours (numeric,
hours; blank or the word unknown means missing), commute_min (numeric,
minutes; -99 means missing) and satisfaction_1to5 (integer scale 1-5). My
question is: did the file import as the rectangle I expect - dimensions,
column names, guessed types, missing-value codes, duplicated id values
(the grain check) and faculty counts? Please write R code (base R,
read.csv with fileEncoding = "UTF-8") and Python code (pandas, read_csv
with encoding="utf-8") that prints the dimensions and the missing counts
first, then the type of every column, the number of unique and duplicated
id values, the valid (non-missing) count for sleep_hours and commute_min,
and a faculty count table. There is no randomness, so no seed is needed;
say so. Check the assumptions of a tidy rectangle explicitly (one row per
student, one variable per column, one value per cell). Present computed
results, interpretation and assumptions in separate sections, with no
causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the code:

```text
Explain each line of this code, and tell me what every default argument
does - especially stringsAsFactors and na.strings in R, and how pandas
decides a column is object.
```

3. Cross-check:

```text
Convert sleep_hours to numeric safely in both languages, show how many
values become missing, and cross-check that R and Python agree on every
count. What would go wrong if -99 were averaged in?
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major checking [context] data before analysis. The
file [file] (UTF-8) should be a tidy rectangle with one row per [unit]:
[n] rows and [c] columns - [var1] ([type, unit, missing code]), [var2]
([type, unit, missing code]). My question is: did it import as expected
- dimensions, names, guessed types, missing codes, duplicated [id variable]
(grain check) and [category] counts? Please write R (base R) and Python
(pandas) code that prints dimensions and missing counts first, then types,
unique/duplicated ids, valid counts and the count table. No randomness, so
no seed; say so. Separate results, interpretation and assumptions; no
causal language. Follow the five-clause prompt contract.
```
