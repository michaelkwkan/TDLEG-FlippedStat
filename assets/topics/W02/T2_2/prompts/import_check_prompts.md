# Topic 2.2 — Prompts (Prompt → Code → Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly.

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Never upload real student records.

## Weak prompt (do not use)

```text
What is the average commute? Analyse my data.
```

It names no file, no variable, no missing-value code and no method, so the
tool must guess — and its most likely guess keeps the -99 codes and reports
40.63 minutes with n = 60.

## Improved prompt (use this)

```text
I am a non-statistics major learning to check data after import. The
synthetic file w02_survey_synthetic.csv should have 60 rows and 6 columns:
id (integer identifier), faculty (nominal text), year (ordinal code 1-4),
sleep_hours (numeric, hours; missing coded as blank or the word unknown),
commute_min (numeric, minutes; missing coded as -99), and
satisfaction_1to5 (ordinal code 1-5). The text code NA may also appear as
a missing code. My question is: does the imported file match this
dictionary, and what are the usable n, mean, median, standard deviation
and range of sleep and commute before and after recoding? Please write R
code (base R) and Python code (pandas) that: (1) prints the dimensions,
stored types, unique-id count and missing counts first, before any
summary; (2) shows the naive import, then declares blank, NA and unknown
and recodes -99 to missing; (3) checks the faculty and year partitions
total 60 and that ranges are plausible. There is no randomness, so no seed
is needed; say so. Present computed results, interpretation and
assumptions in separate sections, with no causal language. Follow the
five-clause prompt contract pasted above.
```

Code: `code/import_check.R`, `code/import_check.py` (AI-generated code,
checked by running). Verbatim outputs: `outputs/import_check_r.txt`
(R 4.3.3), `outputs/import_check_python.txt` (Python 3.12.3, pandas 2.1.4).

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the defaults:

```text
Explain each line of this code, and tell me what every default argument
does - especially na.strings and na.rm in R, and keep_default_na and ddof
in pandas.
```

3. Check the checklist:

```text
Which first-look checks have we not yet run on this file? Add range and
label checks and print the usable n for every column.
```

4. Cross-check:

```text
Recompute the sleep and commute summaries in the other language, and list
every number that differs and why.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major checking [context] data after import. The
synthetic file [file] should have [n] rows and [c] columns: [var1] is
[intended type, unit, missing codes blank / NA / -99 / other], [var2] is
[type, unit, missing codes]. My question is whether the file matches this
dictionary, and what the usable n and summaries are before and after
recoding. Please write R (base R) and Python (pandas) code that prints
dimensions, stored types, unique-id and missing counts first, declares
every missing code, recodes sentinels, checks partitions and ranges, and
only then summarises. Set a seed only if randomness is involved; otherwise
state that no seed is needed. Separate results, interpretation and
assumptions; no causal language. Follow the five-clause prompt contract.
```
