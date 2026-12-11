# Topic 1.7 prompts (Prompt -> Code -> Result)
Paste into Copilot (CUHK account) after the five-clause contract (Topic 1.4; revisited in Topic 1.9);
synthetic or approved open data only.

## Weak prompt
"Analyse my quiz data and give me the average."

## Improved prompt (full, as on slide)
I am a non-statistics major learning to run AI-written code. The synthetic
file `data/w01_quiz_synthetic.csv` has 20 rows and 3 columns: `id` (integer),
`quiz_score` (numeric, marks out of 100, blank = missing) and `study_hours`
(numeric, hours). My question is: what are the mean, median and sample SD of
`quiz_score`, and how many scores actually entered them? Please write R code
(base R) and Python code (pandas) that: (1) prints the column names, then the
rows read, blank count and n used, before any statistic; (2) states the blank
rule explicitly (`na.rm = TRUE` in R; note pandas' skipna default); (3) uses
the sample SD (denominator n-1) and says so; (4) as a seed check, prints five
pseudo-random draws with seed 42 (`set.seed(42)` / `random.Random(42)`) and
warns that the two sequences need not match. Present computed results,
interpretation and assumptions in separate sections, with no causal language.
Follow the five-clause prompt contract pasted above (Topic 1.4; revisited in Topic 1.9).

## Follow-ups
1. Debugging: "Here is the error/warning I got: [paste]. Explain it bottom-up
   and give corrected code, showing what changed."
2. Explain defaults: "Explain each line and every default: na.rm, skipna,
   ddof, and why seed 42 differs between R and Python."
3. Cross-check: "Recompute the mean by hand from the 18 scores and confirm
   n used; what would blanks-as-zero give, and why is that wrong?"

## Prompt card
I am a [role] analysing [context]. The file [file] has [n] rows; [var] is
[type, unit, blank/missing code]. My question is [question + method]. Please
write R (base R) and Python (pandas) code that prints column names, rows,
missing and n used first, states the blank rule and SD denominator, and sets
a seed only if anything is random. Separate results, interpretation and
assumptions; no causal language. Follow the five-clause prompt contract.
