# Topic 4.1 (4.1.3) - Prompts: Comparing Centre and Spread

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Compare the groups' averages and tell me if the difference is significant.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data in Copilot (CUHK account); use only this synthetic file. The file tutorial_groups_synthetic.csv has 45 rows and 3 columns: group (categorical: A, B, C, 15 students each), study_hours (numeric, hours, not used here) and score (numeric, test marks). There are no missing values; a blank or NA would mean missing. My question is: how do the groups compare in centre and spread together, and how much do they overlap? Please write R code (base R) and Python code (pandas, numpy) that, for each group, reports n, mean, standard deviation with divisor n-1, median, IQR by the inclusive type 7 / linear convention, range and min-max, and then the pairwise-win proportions P(B beats A), P(B beats C) and P(A beats C) with ties counting as half a win. Do not run a significance test and do not use causal language: no random assignment is stated. State which centre-spread pair suits each group's shape, and why. Print the row count, the missing count and the valid n for each group first. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, and follow the five-clause prompt contract pasted at the start of this lab.

## Follow-up prompts

1. Explain the defaults: "Why do R and numpy report different standard deviations for group B, and which divisor should a sample summary use?"
2. Cross-check: "Recompute P(B beats A) a second way, and show the win and tie counts, not just the proportion." The counts $132$ and $2$ out of $225$ are the checkable part.
3. Assumptions: "Which centre-spread pair suits each group given its shape, and what would change if 43 were removed?" A good answer reports the sensitivity instead of silently deleting.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context] in Copilot (CUHK account); synthetic or approved open data only. The file [file] has [n] rows; [group var] is [categories, n each] and [score var] is [type, unit, missing code]. My question is [centre / spread / shape / overlap]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n per group first, then [type 7 quartiles, IQR, 1.5 IQR fences and outliers / counts in identical bins [edges] with the boundary rule stated / mean and sd with divisor n-1, median and IQR, and pairwise-win proportions with ties as half a win], naming every function and default (hinges, bin boundaries, ddof). There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal or significance language unless the design supports it. Follow the five-clause prompt contract.
