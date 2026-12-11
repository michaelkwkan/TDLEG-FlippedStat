# Topic 5.8 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the lab first.
The prompts below are reproduced copy-ready on the slides and in the
deck's Copy-ready prompts appendix; this file is the source only.

## Weak prompt (do not use)

> Which transport mode caused the late student? Analyse my data.

It names no file, no partition, no priors or likelihoods and no conditioning
direction, and it invites causal language, so the tool must guess and its
guess cannot be checked. A typical failure normalises the late rates alone
and reports 0.111, 0.333, 0.556 — numbers that sum to one yet drop the priors.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data
> about morning trips to CUHK. The file hk_trips_synthetic.csv
> has 3 rows and 3 columns: mode (categorical: East Rail Line,
> Franchised bus, Minibus or other - one main mode per trip, so
> the rows form a partition), prior (probability, P(mode)) and
> p_late_given_mode (probability, P(late | mode)). There are no
> missing-value codes; an empty cell would be missing. My
> question is: given that a student arrived late, what is P(mode
> | late) for each mode? Note the conditioning direction. Please
> write R code (base R) and Python code (pandas) that: (1)
> prints the number of rows, the missing count, the modes in
> order and the prior sum first; (2) computes each joint P(mode
> and late), then P(late) by the law of total probability, then
> each posterior P(mode | late) by Bayes' theorem; (3) checks
> that the posteriors sum to one and repeats the calculation as
> natural frequencies per 1,000 trips. There is no randomness,
> so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections, use no
> causal language and no outside Hong Kong transport figures.
> Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
   Explain what it means and give me corrected code, showing
   what changed."
2. Explain the code: "Explain each line of this code. How do
   you know the priors and the late rates are aligned to the
   same mode order, and what would happen if one vector were
   sorted differently?"
3. Check assumptions: "Check the assumptions: is the partition
   exhaustive? What changes if a mode is missing, or if the
   East Rail late rate were 0.08 instead of 0.04?"
   (Checked sensitivity: joints 0.044, 0.036, 0.030; P(late) = 0.110;
   posteriors 0.400, 0.327, 0.273 — the ranking flips.)
4. Plot: "Produce a grouped bar chart of prior P(mode) against
   posterior P(mode | late), in both R and Python so I can
   cross-check."
   (The chart in this topic is that figure, redrawn in TikZ from the same
   numbers.)
5. Cross-check: "Repeat the calculation in Excel formulas and
   as counts per 1,000 trips, and confirm all three routes
   agree."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file
> [file] has [k] rows forming a partition by [group]; prior is
> P([group]) and likelihood is P([evidence] | [group])
> (probabilities; [missing code]). My question is P([group] |
> [evidence]) - note the direction. Please write R (base R) and
> Python (pandas) code that prints rows, missing counts, group
> order and the prior sum first, then computes the joints,
> P([evidence]) by total probability, the posteriors by Bayes'
> theorem, a posterior-sum check and natural frequencies per
> [N]. There is no randomness, so no seed is needed. Separate
> results, interpretation and assumptions; no causal language;
> no outside figures. Follow the five-clause prompt contract.
