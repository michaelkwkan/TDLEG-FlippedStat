# Topic 4.6 - Joining and reshaping tables - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Join my tables and tell me how many students are in each faculty, and reshape the quiz marks so I can average them.

It names no file, no key, no join type and no grain, so the tool must guess, and its counts cannot be checked.

## Improved prompt (use this; Parts 1, 2 and 3 on the slides, pasted together)

> I am a non-statistics major joining and reshaping synthetic teaching tables. Files: students_synthetic.csv (scoped: T4_6/students_synthetic.csv) (4 rows; sid integer id, surname text, faculty text, no missing values); enrolments_synthetic.csv (scoped: T4_6/enrolments_synthetic.csv) (4 rows; sid integer id, course text, no missing values); quiz_wide_synthetic.csv (2 rows; student text, q1/q2/q3 scores in marks out of 10, empty cell = missing); quiz_info_synthetic.csv (3 rows; quiz integer 1-3, max_mark in marks). My questions: which columns are keys, what row counts do the inner and left joins produce and which rows are lost on each side, what happens if a student row is duplicated, how does the Science share change when the grain changes, and does the wide-to-long reshape preserve rows and non-missing values? Please write R code (base R) and Python code (pandas) that: (1) prints rows and missing counts first; (2) checks uniqueness (distinct count vs rows, no missing key) before joining; (3) predicts inner/left row counts with the ledger sum of m_i and sum of max(1, m_i), then joins with the join type and key stated explicitly (pandas: validate= and indicator=), and lists unmatched rows on both sides; (4) repeats the join with student 101 duplicated and reports the row explosion; (5) reshapes wide to long keeping missing occasions as NA rows, checks the invariants (rows = units x occasions, non-missing count unchanged), joins on quiz, and shows what your tool does with a duplicated cell. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, state the grain of every table, and use no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the defaults: "Explain each line, and tell me what every default does - especially the join type, row sorting, what happens if the key argument is omitted, and how missing keys are matched."
3. Check the losses: "Which rows did each join drop, and what would you ask the data owner about enrolment 105 before reporting any count?"
4. Cross-check the other direction: "Redo the joins with enrolments on the left, and as a full join, in both R and Python, printing the ledger prediction first each time, so I can cross-check."
5. Draft the report: "Using only the counts you computed, draft a two-sentence report of the faculty shares that states the grain and the denominator - and flag anything you had to assume."

## Prompt card (fill in the blanks; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major joining and reshaping [context; synthetic or approved open data only]. Files: [left file] ([n] rows; [key] is [type], [other variables, types, units, missing codes]); [right file] ([n] rows; [key] is [type], [variables]). My questions are [which columns are keys / predicted and actual join row counts and rows lost on each side / duplicated-key explosion / grain change / reshape invariants]. Please write R (base R) and Python (pandas) code that prints rows and missing counts first, checks uniqueness before joining, predicts row counts with the ledger, states the join type and key explicitly (pandas validate=/indicator=), lists unmatched rows on both sides, and keeps missing occasions as NA rows when reshaping. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; state the grain of every table; no causal language. Follow the five-clause prompt contract.
