# Topic 4.4 - Visual encoding and chart choice - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Make me a nice chart of why students are late and show fees are rising faster.

It names no file, no variable, no denominator and no method, so the tool must guess the encoding, the base period and even the data.

## Improved prompt (use this; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major analysing synthetic teaching data. File delay_causes_synthetic.csv has 5 rows: cause (categorical, five mutually exclusive reasons) and count (count of late students, no missing values). File fee_enrolment_synthetic.csv has 5 rows: year (2022-2026), fee_hkd_thousand (HK$ thousand) and enrolment (headcount), with -99 meaning missing. File library_synthetic.csv (scoped: T4_4/library_synthetic.csv) has 5 rows: year (1-5), visits_thousand and downloads_thousand (thousands, no missing values). My questions are: how do the reasons rank as shares, what pie angles would they make, and how do the fee, enrolment, visits and downloads series compare as index numbers? Please write R code (base R) and Python code (pandas) that: (1) prints rows, missing counts and the total n first; (2) computes shares sorted ascending for a bar chart, checks they sum to 100%, and computes pie angles; (3) computes index numbers with 2022 = 100 (fee, enrolment) and year 1 = 100 (library), the 2026 index gap, and the fee index rebased to 2024; (4) checks the base values are positive before dividing. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default argument does - especially missing-value handling in sum() and the sort direction."
3. Check assumptions: "Are these five reasons mutually exclusive and exhaustive, is the base period typical, and what would change if I rebased to a peak year?"
4. Cross-check the chart: "Draw the sorted bar chart in both R and Python, with bars starting at zero, direct value labels, and a title that states the claim with its number, so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context; synthetic or approved open data only]. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [var2] is [type, unit]. My question is [rank categories / part-to-whole / relative change over time]. Please write R (base R) and Python (pandas) code that prints rows, missing counts and the total n first, then computes [shares sorted for a bar chart / pie angles / index numbers with base period stated], checks [shares sum to 100% / base value positive], and states the encoding and its reference points. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.
