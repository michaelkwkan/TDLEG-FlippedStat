# Topic 3.3 — Measures of centre — Prompts (Prompt → Code → Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the average commute? Analyse my data.

## Improved prompt (use this; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major analysing synthetic teaching data about student commutes. The file commute_synthetic.csv (scoped: T3_3/commute_synthetic.csv) has 13 rows and 3 columns: student_id (integer), commute_min (numeric, minutes, with -99 meaning missing) and transport_mode (categorical: MTR, bus, minibus). A second file halls_synthetic.csv has 2 rows: hall, residents (count) and mean_sleep_h (hours). My question is: what is a typical commute, what is the total travel burden, and what is the combined mean sleep across halls? Please write R code (base R) and Python code (pandas, numpy, scipy, statistics) that: (1) prints the number of rows and the missing count first; (2) computes the mean, median, mode of transport_mode, 10% trimmed mean of commute_min, and the residents-weighted mean of mean_sleep_h; (3) checks skewness by comparing mean and median. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default argument does - especially trim in R mean() and proportiontocut in scipy trim_mean."
3. Check assumptions: "Is the mean a fair summary here? Suggest what else I should report if the distribution is skewed."
4. Cross-check: "Produce a publication-quality dot plot of commute_min with the mean and median marked, in both R and Python so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [var2] is [type]. My question is [typical value / total burden / combined group mean]. Please write R (base R) and Python (pandas, numpy, scipy, statistics) code that prints n and missing counts first, then computes the mean, median, mode, [x]% trimmed mean and [weight]-weighted mean, and checks skewness by comparing mean and median. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.
