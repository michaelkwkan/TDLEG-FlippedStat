# Topic 3.4 — Position and the boxplot — Prompts (Prompt → Code → Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Make a boxplot of my journey times and tell me the outliers.

## Improved prompt (use this; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major analysing synthetic teaching data. File 1, journeys_synthetic.csv, has 24 rows and 3 columns: journey_id (integer), mode (categorical: MTR, bus) and time_min (numeric, door-to-door minutes, no missing values). File 2, sleep_synthetic.csv (scoped: T3_4/sleep_synthetic.csv), has 60 rows: student_id (integer) and sleep_hours (numeric, hours, with blank and "unknown" meaning missing). My question is: which mode is typically faster and more predictable, and is any sleep value unusual? Please write R code (base R) and Python code (pandas, numpy, matplotlib) that: (1) prints the number of rows, the missing count and the valid n first, for each file and each mode; (2) computes the 25th, 50th, 75th and 90th percentiles, the five-number summary, the IQR and the 1.5 IQR fences, stating the quantile convention used (R type 7 / numpy linear, inclusive) and also reporting the exclusive convention (R type 6 / numpy weibull) for comparison; (3) reports each package's boxplot quartiles, whiskers and outliers, naming the function used. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default does - especially the type argument of R quantile(), the method argument of numpy percentile(), and which quartiles R boxplot.stats() and matplotlib boxplot use."
3. Check assumptions: "Is the 1.5 IQR rule a fair way to flag unusual journeys or sleep here? What else should I report?"
4. Cross-check: "Produce side-by-side boxplots of time_min by mode in both R and Python so I can cross-check, and explain any difference between the two plots."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [group var] is [categories]. My question is [typical value / spread / unusual values]. Please write R (base R) and Python (pandas, numpy, matplotlib) code that prints n and missing counts first, then computes the [25/50/75/90]th percentiles, five-number summary, IQR and 1.5 IQR fences, stating the quantile convention (R type [7] / numpy [linear]) and each package's boxplot defaults. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.
