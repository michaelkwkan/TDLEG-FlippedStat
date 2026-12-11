# Topic 1.1 prompts: checking a course-hours claim and drafting a study plan

Use Copilot with your CUHK account. Course data and synthetic teaching data only.

## Weak prompt (do not use)

> How many hours is this course? Make me a study plan.

It names no file, no variables, no missing-value check and no method, so the
tool must guess which hours you mean and its answer cannot be checked.

## Improved prompt (paste after the five-clause prompt contract, Topic 1.9)

> I am a new FlippedStat student checking a claim about course hours and
> drafting a study plan. The file `course_hours.csv` has 9 rows and 3 columns:
> `component` (text: Block A–E, E1–E4), `group` (text: core or elective) and
> `hours` (numeric, expected learning hours, no missing-value code; report any
> blanks). A second file `week1_topics.csv` has 9 rows: `topic` (text, 1.1–1.9)
> and `hours` (numeric). My questions are: do the five core blocks sum to the
> claimed 115.82 hours, do the Week 1 topics sum to 10.87 hours, and what total
> does the core plus two electives give, compared with the stated endorsement
> range of 134.99–137.82 hours? Please write R code (base R) and Python code
> (pandas) that: (1) prints the number of rows and the missing count for each
> file first; (2) recomputes the core, Week 1, electives, endorsement-range
> and distinction totals by addition; (3) drafts a study plan by dividing the
> core total by 8 hours per week. There is no randomness, so no seed is
> needed; say so. Present computed results, interpretation and assumptions in
> separate sections, with no causal language. Follow the five-clause prompt
> contract pasted above.

Shipped code: `code/check_course_hours.R`, `code/check_course_hours.py`.
Verbatim outputs: `outputs/check_course_hours_r.txt`,
`outputs/check_course_hours_python.txt` (versions printed in the outputs).

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line, and tell me how the code selects the
   two smallest and two largest electives. What would go wrong if a row were
   missing its hours value?"
3. Check the claim / cross-check: "The recomputed endorsement range starts at
   130 hours but the stated range starts at 131. List possible explanations
   without inventing a correction, and draft the one-sentence question I
   should ask the instructor. Then repeat the totals in the other language so
   I can cross-check."

## Prompt card (fill in the blanks and reuse)

> I am a [role] checking [claim] about [context]. The file [file] has [n]
> rows; [var1] is [type, unit, missing code] and [var2] is [type]. My
> question is [total / range / plan]. Please write R (base R) and Python
> (pandas) code that prints n and missing counts first, then recomputes
> [totals] by [method]. There is no randomness, so no seed is needed; say so.
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.
