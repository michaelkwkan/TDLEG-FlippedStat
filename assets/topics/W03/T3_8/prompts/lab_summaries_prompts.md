# Topic 3.8 -- Prompts (Prompt, Code, Result)

<!-- Source only: the student-facing copy-ready text is in the slide appendix. -->

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Independence protocol: run the improved prompt in a fresh chat, save
the full transcript and your own Excel and R/Python outputs, and only
then compare with the reveal/debrief reference code and outputs.

## Weak prompt (do not use)

```text
Summarise my survey data and draw some histograms. What do the results
say about CUHK students?
```

It names no file, no variables, no missing-value codes, no method and
no bins, so the tool must guess every convention -- and it invites a
claim about CUHK students that 60 synthetic rows cannot support.

## Improved prompt (in full)

```text
I am a non-statistics major in a CUHK lab auditing summaries across
tools. I am using my CUHK Copilot account with synthetic teaching data
only. The file w02_survey_synthetic.csv has 60 rows and 6 columns: id
(integer), faculty (nominal), year (integer), sleep_hours (numeric,
hours; missing = blank or the text unknown), commute_min (numeric,
minutes; missing = code -99) and satisfaction_1to5 (ordinal, 1-5). My
question is: what are the centre, spread, quartiles and shape of
sleep_hours and commute_min, and do the tools agree?

Please write R code (base R) and Python code (pandas and numpy) that:
(1) prints the rows read and the missing values by code first; (2) then
reports n used, mean, median, sample SD, Q1, Q3, minimum, maximum and
range for both variables, stating the quartile method and the SD
divisor; (3) draws histograms with exactly these bins -- sleep in 1-hour
bins [5,6), [6,7), [7,8), [8,9), [9,10); commute in 20-minute bins
[0,20), [20,40), [40,60), [60,80), [80,100) -- and prints the bin
counts; (4) checks the conventions: which quartile type and SD divisor
each function uses by default, and what the alternative conventions
give. There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate sections,
with no causal language and no claims beyond this file. Follow the
five-clause prompt contract pasted above, show the code or formula for
every number, and say whether you executed it.
```

## Follow-up prompts

### Debugging

```text
Here is the error message I got: [paste it]. The sleep_hours column
contains blanks and the text unknown. Explain the error and give me
corrected code, showing what changed.
```

The output changes from a crash, or silently dropped rows, to an explicit missing-by-code count before any summary.

### Explain the code

```text
Explain each line of this code, and tell me what every default argument
does -- especially the quartile type in R, the quantile method in numpy,
and ddof in the SD functions.
```

Hidden conventions become stated ones that you can log.

### Check conventions

```text
Recompute Q1 and Q3 with the exclusive quartile rule and the SD with the
other divisor, and tell me which numbers change and by how much.
```

A suspected error becomes a named convention difference with a size attached.

### Cross-check the plot

```text
Draw the commute histogram with the same bins in both R and Python and
print the bin counts from each. Do the counts sum to the n used?
```

The picture is tied to checkable counts -- 6, 16, 21, 13, 2, summing to 58 -- in both tools.

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context] with synthetic or
approved open data on my CUHK Copilot account. The file [file] has [n]
rows; [var1] is [type, unit, missing codes] and [var2] is [type, unit,
missing codes]. My question is [centre / spread / quartiles / shape, and
whether tools agree]. Please write R (base R) and Python (pandas, numpy)
code that prints rows read and missing values by code first, then
reports n used, mean, median, sample SD, Q1, Q3, minimum, maximum and
range, stating the quartile method and SD divisor, draws histograms with
exactly these bins [bins] and prints the bin counts, and checks what the
alternative conventions give. No randomness, so no seed is needed; say
so. Separate results, interpretation and assumptions; no causal
language; no claims beyond this file. Follow the five-clause prompt
contract.
```
