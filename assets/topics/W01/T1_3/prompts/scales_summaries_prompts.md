# Topic 1.3 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the average faculty and the average satisfaction? Analyse my data.

It names no file, no variable, no scale and no method, so the tool must
guess — and averaging the codes is exactly the trap this topic warns about.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching survey data.
> The file `faculty_survey_synthetic.csv` has 100 rows: `student_id`
> (identifier), `faculty` (nominal: Arts, Science, Medicine) and
> `faculty_code` (integer storage codes 1, 2, 3 in that order). The file
> `satisfaction_synthetic.csv (scoped: T1_3/satisfaction_synthetic.csv)` has 40 rows: `respondent_id` (identifier),
> `satisfaction_code` (ordinal codes 1–5) and `satisfaction_label`
> (Very dissatisfied, Dissatisfied, Neutral, Satisfied, Very satisfied).
> There are no missing values; a blank would mean missing. My question
> is: which summaries are meaningful for each scale, and what happens to
> a mean of the codes under an allowed relabelling or recoding? Please
> write R code (base R, using an ordered factor for satisfaction) and
> Python code (pandas, using an ordered Categorical) that: (1) prints
> the number of rows and the missing count for each file first;
> (2) tabulates counts and proportions and finds the mode of `faculty`;
> (3) finds the median category of satisfaction from cumulative
> proportions; (4) also computes the mean of each set of codes, then
> recomputes it after relabelling Arts = 3, Science = 1, Medicine = 2
> and after recoding satisfaction as 1, 2, 3, 4, 10, so I can see the
> trap. There is no randomness, so no seed is needed; say so. Present
> computed results, interpretation and assumptions in separate sections,
> with no causal language. Follow the five-clause prompt contract pasted
> above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed." (For
   example, R's `median()` on an ordered factor errors with "need
   numeric data" — the median category must come from cumulative
   proportions instead.)
2. "Explain each line of this code, and tell me what every default
   argument does — especially how `factor()` in R and `value_counts()`
   in pandas order the categories if I do not state the order myself."
3. "Check the assumptions: is a mean of the satisfaction codes defensible
   here? What would I have to assume, and what else should I report?"
4. "Cross-check: tabulate both variables in the other language and
   confirm the counts, proportions, mode and median category agree;
   explain any difference in ordering or formatting."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has
> [n] rows; [var1] is [nominal / ordinal / interval / ratio, categories
> or unit, missing code] and [var2] is [scale, categories or unit]. My
> question is which summaries are meaningful for each scale. Please
> write R (base R, ordered factor for ordinal variables) and Python
> (pandas, ordered Categorical) code that prints n and missing counts
> first, then tabulates counts and proportions, finds the mode and the
> median category from cumulative proportions, and shows what an
> allowed relabelling or recoding does to any mean of codes. Separate
> results, interpretation and assumptions; no causal language. Follow
> the five-clause prompt contract.
