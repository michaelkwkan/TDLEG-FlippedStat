# Topic 5.2 - Prompts (Prompt -> Code -> Result)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/contract_prompt.txt, prompts/improved_prompt.txt,
prompts/followup_prompts.txt and prompts/prompt_card.txt, reproduced
verbatim below.

## Weak prompt (do not use)

How many students used the MTR or a bus? Analyse my data and
tell me.

It names no file, no variable, no coding and no region, so the tool must
guess - and the guess it reaches for first, adding the two margins, is
exactly the double count this topic warns against.

## Five-clause contract (paste first, Topic 1.4; revisited in Topic 1.9)

1. Use only the attached file. Before any analysis, report the
rows and columns you read and the missing values in each
column.
2. Show the code or formula for every number. If you did not
execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment. Do not introduce thresholds, sources or figures
that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.

## Improved prompt (use this)

I am a FlippedStat student studying sample spaces and events.
The file t5_2_commute_synthetic.csv (synthetic teaching data)
has 120 rows and 2 columns: mtr and bus, each an integer code
with 1 = used that mode in the past week and 0 = did not;
missing values would be blank or NA, and none are expected. My
question is: how many students fall in each of the four Venn
regions (both modes, MTR only, bus only, neither), how many
used at least one mode, and how many are "not both"? Please
write R code (base R) and Python code (pandas) that: (1)
prints the number of rows and the missing count first, and
checks that each column takes only the values 0 and 1; (2)
counts the four regions directly from the 0/1 codes and checks
that they sum to 120; (3) prints the two margins, the
at-least-one count formed from the regions, and the margin sum
for comparison, so the double counting is visible. Do not add
the two margins to count "at least one". There is no
randomness, so no seed is needed; say so. Present computed
results, interpretation and assumptions in separate sections,
and use no causal language: these counts describe one survey
group (synthetic data) only. Follow the five-clause prompt
contract pasted above.

## Follow-up prompts

1. Debugging: "My region counts sum to 130, not 120. Here is
my code and the output: [paste them]. Which students have been
counted twice, and what corrected code counts each student
once?"
2. Explain the code: "Explain each line of this code, and tell
me what every default does - especially how R table() and
pandas crosstab() treat missing values and values that never
occur."
3. Check assumptions: "Does mtr = 1 mean the student used only
the MTR? What would you need to know about the survey question
before calling the overlap "both modes", and what plot would
you draw to cross-check the four regions?"

The debugging follow-up changes the output from the margin sum to the
four-region partition that sums to n. The explain-the-code follow-up is
how the useNA = "no" versus dropna = True difference surfaces. A good
answer to the check-assumptions follow-up separates the coding from its
meaning and asks for the questionnaire wording.

## Method-transfer exercise

Modify the improved prompt for the new file
`t5_2_transfer_synthetic.csv` (90 rows; `ferry` and `tram`, each coded
1 = used, 0 = did not), run both languages, explain one
default/assumption difference between them, and write a one-sentence
C.R.O.S.S. audit. The worked answer is in the self-study build.

## Prompt card (fill in the blanks)

I am a [role] studying [events A and B in context]. The file
[file] (synthetic or approved open data) has [n] rows; [var_a]
and [var_b] are each coded [1 = event occurred, 0 = did not,
missing code]. My question is [the four region counts, at
least one, and not both]. Please write R (base R) and Python
(pandas) code that prints n and missing counts first, checks
the coding, counts the four regions directly, and checks that
they sum to n; do not add the margins to count "at least one".
There is no randomness, so no seed is needed. Separate
results, interpretation and assumptions; no causal language
unless the design supports it. Follow the five-clause prompt
contract.
