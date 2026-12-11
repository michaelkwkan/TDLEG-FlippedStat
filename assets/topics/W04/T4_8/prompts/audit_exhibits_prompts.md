# Topic 4.8 - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the lab first. The two exhibits
are separate files and must never be merged.

## Weak prompt (do not use)

> Is the clinic slow? Analyse my data.

It names no file, no variable, no treatment of blanks and no standard for
"slow", so the tool must guess all four - and a guess cannot be audited.

## Improved prompt (use this; Parts 1 to 3 on the slides, pasted together)

> I am a non-statistics major auditing two separate synthetic teaching
> files; do not merge them. File 1,
> exhibit_a_monthly_visits_synthetic.csv, has 12 rows: month (2026-01 to
> 2026-12) and visits (count of visits; a blank cell means missing, not
> zero). File 2, exhibit_b_waits_reconstruction_synthetic.csv, has 220
> rows: row_id, wait_minutes (numeric, minutes; blank means missing) and
> provenance (text). My question is: what do the recorded values support,
> and how do the summaries change if blanks are wrongly treated as zero?
> Please write R code (base R) and Python code (pandas, numpy) that: (1)
> prints the row count and missing count of each file first; (2) computes,
> for Exhibit A, the recorded-only mean and median, the zero-filled mean
> and median, and December's share of the recorded total; (3) computes,
> for Exhibit B, the recorded n, median, count and share above 20.4
> minutes, and the same summaries zero-filled, labelling
> reconstruction-only quantities as such. There is no randomness, so no
> seed is needed; say so. Check and report how each language treats blanks
> by default. Present computed results, interpretation and assumptions in
> separate sections, introduce no threshold or standard that is not in the
> files, and use no causal language. Follow the five-clause prompt
> contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the defaults: "Explain each line of this code, and tell me what every default argument does - especially na.rm in R and skipna in pandas."
3. Check assumptions: "What have we assumed about the blank months and blank waits? Rewrite the summaries as sensitivity bounds under a stated assumption instead of zero-filling."
4. Cross-check: "Recompute the same summaries in the other language and in a spreadsheet, and list any disagreement."

## Prompt card (fill in the blanks)

> I am a non-statistics major auditing [context]. The file [file] has [n]
> rows; [var1] is [type, unit, blank/missing code] and [var2] is [type].
> My question is: what do the recorded values support, and how do the
> summaries change if blanks are wrongly treated as zero? Please write R
> (base R) and Python (pandas, numpy) code that prints the row count and
> missing count first, then computes the recorded-only [mean/median/share]
> and the zero-filled versions side by side, and reports how each language
> treats blanks by default. There is no randomness, so no seed is needed;
> say so. Separate results, interpretation and assumptions; introduce no
> threshold that is not in the file; no causal language. Follow the
> five-clause prompt contract.
