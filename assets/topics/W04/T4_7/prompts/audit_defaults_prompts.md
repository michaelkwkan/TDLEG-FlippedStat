# Topic 4.7 - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Clean my survey data and tell me the average commute and sleep, and the
> five shortest commutes.

It names no file, no variable, no missing-value code and no method, so
the tool must guess every default - and its guesses cannot be checked.
This is exactly how the sentinel code -99 survives as data.

## Improved prompt (use this; Parts 1 to 3 on the slides, pasted together)

> I am a student in a Copilot lab learning to audit AI-written code, and I
> am analysing synthetic teaching data. The file w02_survey_synthetic.csv
> has 60 rows and 6 columns: id (integer), faculty (categorical), year
> (integer 1-4), sleep_hours (numeric, hours, with blank cells and the
> word unknown meaning missing), commute_min (numeric, minutes, with -99
> meaning missing) and satisfaction_1to5 (integer 1-5). My question is:
> what are the mean, sample standard deviation and first quartile of
> commute time, the mean sleep under subset deletion and under
> complete-case deletion, and the five smallest valid commutes? Please
> write R code (base R) and Python code (pandas and numpy) that: (1)
> prints the number of rows and the missing count in each analysed column
> first; (2) recodes unknown, blanks and -99 as missing explicitly before
> any summary; (3) makes every default explicit - na.rm in R, ddof=1 for
> the sample standard deviation and linear interpolation (type 7) for the
> quartile in Python; (4) sorts by commute time and then id so ties are
> broken deterministically. There is no randomness, so no seed is needed;
> say so. State the missingness assumption behind each deletion, present
> computed results, interpretation and assumptions in separate sections,
> and use no causal language. Follow the five-clause prompt contract
> pasted above.

## Follow-up prompts

1. Explain the defaults: "Explain each line of this code, and tell me what every default argument does - especially na.rm, ddof, skipna, how in dropna and the quartile interpolation type." The output changes from bare numbers to an auditable list of
   decisions.
2. Debugging: "On the raw file, d.dropna()['sleep_hours'].mean() raises a TypeError. Explain why, and show the corrected import." The fix declares na_values=['unknown'], after which the sleep
   mean exists at all (6.91 hours on n = 56) instead of an error.
3. Cross-check: "Recompute the same quantities in Excel formulas (COUNT, AVERAGE, STDEV.S, QUARTILE.INC) on the recoded ranges, and compare the sample sizes." Agreement across tools with
   different defaults is evidence; disagreement locates the default
   responsible. Note how restricting deletion to the sleep column
   changes the answer from n = 54, mean 6.93 to n = 56, mean 6.91.

## Prompt card (fill in the blanks)

> I am [role] analysing [context] with synthetic or approved open data.
> The file [file] has [n] rows; [var1] is [type, unit, missing codes] and
> [var2] is [type, unit, missing codes]. My question is [summary /
> comparison / sorted list]. Please write R (base R) and Python (pandas,
> numpy) code that prints n and missing counts first, recodes every
> missing code explicitly, states every default (na.rm, ddof, skipna,
> deletion subset, sort keys and tie-break), and checks [assumptions].
> There is no randomness, so no seed is needed [or: set seed ...].
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.
