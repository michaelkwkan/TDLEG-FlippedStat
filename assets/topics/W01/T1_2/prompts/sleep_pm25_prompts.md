# Topic 1.2 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the average sleep and PM2.5? Analyse my data.

It names no file, no variable, no unit, no missing-value code and no
method, so the tool must guess — and its guess cannot be checked. It also
does not say whether "average" means the mean or the median, nor whether
the answer should describe the sample or claim something about a
population.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file
> `sleep_synthetic.csv (scoped: T1_2/sleep_synthetic.csv)` has 13 rows and 2 columns: `student_id` (integer)
> and `sleep_h` (numeric, weeknight sleep in hours, with -99 meaning
> missing). The file `pm25_synthetic.csv` has 11 rows and 2 columns:
> `morning` (integer, recorded order) and `pm25_ug_m3` (numeric, roadside
> PM2.5 in micrograms per cubic metre, with -99 meaning missing). My
> questions are: (1) for weeknight sleep of CUHK first-year students, and
> for weekday-morning PM2.5 at one Sha Tin site this term, identify the
> population, the sample, the parameter and the statistic in each case;
> (2) summarise each variable with its mean, median, range and sample
> standard deviation, and count how many PM2.5 readings are above 35.
> Please write R code (base R) and Python code (pandas and numpy) that
> prints the number of rows and the missing count for each file first,
> before any summary, and removes the -99 missing code explicitly. There
> is no randomness, so no seed is needed; say so. Present the
> identification, the computed results, the interpretation and the
> assumptions in separate sections, state which numbers are statistics
> (sample) and which parameter each one estimates, and use no causal
> language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. "Explain each line of this code, and tell me what every default argument
   does — especially the denominator in R `sd()`, in pandas `.std()` and
   in numpy `std()`. Why do the three not all agree by default?"
3. "Check the scope: which of these numbers describe only the recorded
   rows, and what extra assumptions would I need before claiming anything
   about all first-year students or all weekday mornings this term?"
4. "Produce a dot plot of `sleep_h` with the mean and median marked, in
   both R and Python so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; [var] is [type, unit, missing code]. My question is [question]:
> identify the population, sample, parameter and statistic, then summarise
> [var] with mean, median, range and sample standard deviation. Please
> write R (base R) and Python (pandas, numpy) code that prints n and the
> missing count first and removes the missing code explicitly. No
> randomness, so no seed is needed; say so. Separate identification,
> results, interpretation and assumptions; no causal language. Follow the
> five-clause prompt contract.
