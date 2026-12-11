# Topic 9.3 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompts and prompt card shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync
with content.tex; students copy from the slides. No citation in this
topic is real: every example citation is invented and labelled as such.

## Weak prompt (do not use)

Find references showing that revision apps raise scores by 18 percent
and that sleep loss halves memory consolidation, and give me citations
I can paste into my essay.

## Improved prompt, part 1 of 2 (five-clause contract, word for word)

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Improved prompt, part 2 of 2 (the task)

I am a student auditing citations in an AI draft, using synthetic teaching data only. The attached file is citation_check_log_synthetic.csv with n=40 rows and 5 columns: citation_id (text label), source_type (journal, guideline, dataset or webpage), exists (yes or no), supports_claim (yes, no, or blank when the source was not found) and pinpoint_recorded (yes or no). Question: what proportion of the 40 citations exist and support their claim, overall and by source type? Please write R code (base R) and Python code (pandas, scipy) that first prints n and missing counts, derives a three-level verdict (exists and supports, exists but no support, not found), tabulates verdict by source type, and reports the usable proportion with a named 95 percent interval method. Do not invent any citation, source or number that is not in the file, and do not treat a blank supports_claim as 'no'. There is no randomness, so no seed is needed. Separate computed results, interpretation and assumptions, with no causal language.

## Conceptual prompting example (verification, not citation supply)

Here is a claim from my draft: [paste claim]. Do not supply any citation. List what a source would have to show to support this claim (population, method, outcome, direction, magnitude), list search terms I can use in the library catalogue, and mark every part you cannot verify from a source I have opened as UNVERIFIED.

## Follow-up prompts

1. Recompute support as a proportion of existing sources only, and explain why the answer changes from 24/40 to 24/35. Which denominator answers my question?
2. Show Wald, Wilson and exact Clopper-Pearson 95 percent intervals side by side, name the default in each function you used, and explain why they differ.
3. Split the log by pinpoint_recorded and report usable proportions in each group. Do not claim that recording a pinpoint causes support; state what else could explain the difference.

## Prompt card

[Paste the five-clause contract word for word.] I am auditing citations using [synthetic or approved open] data in [file] with [n] rows; [variables, types, missing codes]. Do not invent any citation, source or number. Write R code ([packages]) and Python code ([packages]) that prints n and missing counts first, derives the verdict (exists and supports, exists but no support, not found), tabulates it by [group], and reports proportions with a named interval method (Wald, Wilson or exact). State whether a seed is needed (only if randomness is used). Separate results, interpretation and assumptions; no causal language. A citation is usable only if I have opened the source and checked the pinpoint myself.
