# Topic 4.1 (4.1.2) - Prompts: Small Multiples

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Make histograms of the scores for each group and describe the shapes.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data in Copilot (CUHK account); use only this synthetic file. The file tutorial_groups_synthetic.csv has 45 rows and 3 columns: group (categorical: A, B, C, 15 students each), study_hours (numeric, hours, not used here) and score (numeric, test marks). There are no missing values; a blank or NA would mean missing. My question is: how do the shapes of the three score distributions compare? Please write R code (base R) and Python code (pandas, numpy) that counts each group into the same bins [40,50), [50,60), [60,70), [70,80), [80,90) (identical bins, boundaries and axes for every panel); prints the counts and checks that each panel sums to its n, and states which side of each bin boundary is included. Also summarise the shape_counterexample_synthetic.csv file (18 rows: dataset, near_centre or pushed_out, 9 each; value, numeric, no missing) by mean, standard deviation with divisor n-1, and type 7 quartiles. State the common-scale assumption explicitly. Print the row count, the missing count and the valid n for each group first. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, and follow the five-clause prompt contract pasted at the start of this lab.

## Follow-up prompts

1. Debugging: "My R and Python counts for group B differ. Here is both outputs; find why." The answer should land on right = TRUE versus $[40,50)$, not on the data.
2. Plot check: "Draw the three panels with identical axes and bins, n in each title, and confirm no panel uses free scales."
3. Assumptions: "Are bins of width 10 fair with n = 15 per group, and what shape claims are too strong for panels this small?"

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context] in Copilot (CUHK account); synthetic or approved open data only. The file [file] has [n] rows; [group var] is [categories, n each] and [score var] is [type, unit, missing code]. My question is [centre / spread / shape / overlap]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n per group first, then [type 7 quartiles, IQR, 1.5 IQR fences and outliers / counts in identical bins [edges] with the boundary rule stated / mean and sd with divisor n-1, median and IQR, and pairwise-win proportions with ties as half a win], naming every function and default (hinges, bin boundaries, ddof). There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal or significance language unless the design supports it. Follow the five-clause prompt contract.
