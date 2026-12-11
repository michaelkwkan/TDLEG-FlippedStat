# Topic 4.1 (4.1.1) - Prompts: Side-by-Side Boxplots

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Make boxplots of the tutorial scores and tell me which group is best.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data in Copilot (CUHK account); use only this synthetic file. The file tutorial_groups_synthetic.csv has 45 rows and 3 columns: group (categorical: A, B, C, 15 students each), study_hours (numeric, hours, not used here) and score (numeric, test marks). There are no missing values; a blank or NA would mean missing. My question is: how do the three groups compare in centre, spread and outliers? Please write R code (base R) and Python code (pandas, numpy) that, for each group, computes Q1, the median and Q3 by the inclusive type 7 / linear convention, the IQR, the 1.5 IQR fences, the whisker ends and any outliers, and also reports what R boxplot.stats() (Tukey hinges) gives, naming each function and default. State the shared-axis and same-convention assumptions you are making. Print the row count, the missing count and the valid n for each group first. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, and follow the five-clause prompt contract pasted at the start of this lab.

## Follow-up prompts

1. Explain the defaults: "Explain each line, and what quantile's type and boxplot.stats()'s hinges each do." This exposes the convention choice the weak prompt hid.
2. Plot check: "Draw the three boxplots on one shared axis with n labelled, and state the quartile convention on the figure." A free-scale or unlabelled figure fails the fair-comparison rules.
3. Assumptions: "Is the 1.5 IQR rule a fair flag here, and what should accompany the boxes when n = 15?" A good answer investigates $43$ rather than deleting it, and adds points or panels.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context] in Copilot (CUHK account); synthetic or approved open data only. The file [file] has [n] rows; [group var] is [categories, n each] and [score var] is [type, unit, missing code]. My question is [centre / spread / shape / overlap]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n per group first, then [type 7 quartiles, IQR, 1.5 IQR fences and outliers / counts in identical bins [edges] with the boundary rule stated / mean and sd with divisor n-1, median and IQR, and pairwise-win proportions with ties as half a win], naming every function and default (hinges, bin boundaries, ddof). There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal or significance language unless the design supports it. Follow the five-clause prompt contract.
