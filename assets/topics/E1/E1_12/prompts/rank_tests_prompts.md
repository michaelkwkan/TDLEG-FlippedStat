# Topic E1.12 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompts (do not use)

1. Summarise these rents and tell me the typical rent.
2. Run rank tests on these data and tell me which are significant.
3. Is group A significantly better than group B?

## Robust summaries prompt (E1.12.1) (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset of subdivided-flat rents. The file 'rents_synthetic.csv' has 12 rows and 2 columns: 'flat_id' (1 to 12) and 'rent_hkd' (monthly rent in Hong Kong dollars); there are no missing-value codes. My question is: what is a typical rent, and how much does the single dearest flat move each summary?

Please write R code (base R) and Python code (pandas, numpy, scipy) that: (1) prints the number of rows and missing cells first; (2) prints n, mean, SD, median, first and third quartiles, IQR and the 10 percent trimmed mean, naming the quartile convention and the SD divisor each language uses by default; (3) repeats the mean, SD, median and IQR after replacing the maximum rent by 30000. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, and make no claim about real Hong Kong rents. Follow the five-clause prompt contract pasted above.

## Rank tests prompt (E1.12.2) (copy both parts, in order, as one prompt)

I am a non-statistics major analysing three synthetic teaching datasets. File 1, 'paired_gains_synthetic.csv', has 12 rows: 'student_id' and 'gain' (paired score gain in points, so positive means improvement). File 2, 'tutorial_scores_synthetic.csv' (scoped: E1_12/tutorial_scores_synthetic.csv), has 20 rows: 'student_id', 'group' (A or B, 10 students each) and 'score' (points). File 3, 'faculty_satisfaction_synthetic.csv', has 24 rows: 'student_id', 'faculty' (F1, F2 or F3, 8 students each) and 'satisfaction' (1 to 5). There are no missing-value codes, and the groups were not randomised. My questions are: did the paired gains centre above zero, do groups A and B differ, and do the three faculties differ?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the row counts and missing cells first, and reports ties in each dataset; (2) runs a Wilcoxon signed-rank test on the gains, stating whether the p-value is exact or a normal approximation and whether a continuity correction is used; (3) runs a Mann-Whitney test for A versus B and also computes an exact permutation p-value over the pooled midranks so ties are respected - if an 'exact' option assumes no ties, say so and do not quote it as exact; (4) runs a Kruskal-Wallis test across the faculties, naming the tie correction and the chi-square approximation. All tests are two-sided. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, state each null hypothesis, and use no causal language, because nothing was randomised. Follow the five-clause prompt contract pasted above.

## Effect sizes prompt (E1.12.3) (copy both parts, in order, as one prompt)

I am a non-statistics major analysing two synthetic teaching datasets. File 1, 'tutorial_scores_synthetic.csv' (scoped: E1_12/tutorial_scores_synthetic.csv), has 20 rows: 'student_id', 'group' (A or B, 10 students each) and 'score' (points); the scores 68 and 71 are tied across the groups. File 2, 'faculty_satisfaction_synthetic.csv', has 24 rows: 'student_id', 'faculty' (F1, F2 or F3, 8 students each) and 'satisfaction' (1 to 5). There are no missing-value codes, and nothing was randomised. My question is: how large are the group differences, in units a non-statistician can check?

Please write R code (base R) and Python code (pandas, numpy, scipy) that: (1) prints the row counts and missing cells first; (2) for A versus B, in that order, prints the Mann-Whitney U for group A, theta = U/(10 x 10) with ties counted as one half, the rank-biserial correlation 2 x theta - 1, and the Hodges-Lehmann shift defined as the median of all A minus B pairwise differences; (3) for the faculties, prints the Kruskal-Wallis H with its tie correction and epsilon-squared = H/(N-1); (4) also prints a Welch t-test p-value for A versus B, labelled as a contrast only. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, interpret theta in one plain sentence, and use no causal or median-difference language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts: robust summaries

1. 'Recompute the quartiles under a different convention and show me how Q1 and Q3 change.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the quartile type, the SD divisor ddof, and how much trimming removes.'
3. 'Replace the maximum by 30000, then by 60000, and tabulate which summaries move each time.'

## Follow-up prompts: rank tests

1. 'Your output says exact p = 0.0052. Exactly which distribution did you use, and does it allow the tied scores 68 and 71?'
2. 'Explain each line of this code, and tell me what every default argument does - especially R exact and correct, and SciPy method, alternative and use_continuity.'
3. 'The satisfaction scores take only five values with 8 students per faculty. How trustworthy is the chi-square p-value for Kruskal-Wallis, and what would a permutation version need? Set and state a seed if it uses random permutations.'

## Follow-up prompts: effect sizes

1. 'Now compute U, theta and the rank-biserial correlation for B versus A, and explain why the sign flipped.'
2. 'Explain theta in one sentence for a non-statistician, and state what extra assumption a median-difference sentence would need.'
3. 'List the distribution of the 100 pairwise A minus B differences and show where their median of 7 sits.'

## Method-transfer prompt (clinic waits; copy all three parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset of clinic waiting times. The file 'transfer_clinic_waits_synthetic.csv' has 24 rows and 3 columns: 'patient_id' (1 to 24), 'clinic' (X or Y, 12 patients each) and 'wait_min' (waiting time in minutes); there are no missing-value codes, the times are heavily skewed, and several values are tied across the clinics. Nothing was randomised. My question is: do the two clinics differ in waiting time, and how large is the difference?

Please write R code (base R) and Python code (pandas, numpy, scipy) that: (1) prints the number of rows, group sizes, missing cells and ties first; (2) prints n, median and mean wait by clinic; (3) runs a Mann-Whitney test for X versus Y, in that order, and computes an exact permutation p-value over the pooled midranks so ties are respected - if an 'exact' option assumes no ties, say so and do not quote it as exact, and also print the tie-corrected asymptotic p-value with its continuity correction stated; (4) prints U for clinic X, theta = U/(12 x 12) with ties counted as one half, the rank-biserial correlation 2 x theta - 1, and the Hodges-Lehmann shift defined as the median of all X minus Y pairwise differences; (5) names one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and use no causal or median-difference language. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy all three parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([group A] or [group B / faculties], [n] units each) and '[response]' ([definition and units], so positive means [direction]); missing codes are [codes/none]. The design is [paired / independent groups / several groups], and nothing was randomised unless I say otherwise. My question is: [typical value / do the groups differ / how large is the difference]?

Please write R code (base R) and Python code (pandas, numpy, scipy) that: (1) prints the number of rows, group sizes, missing cells and ties first; (2) prints robust summaries (median, quartiles with the convention named, IQR, trimmed mean) and/or the rank test that matches the design - Wilcoxon signed-rank for paired data, Mann-Whitney for two independent groups, Kruskal-Wallis for several groups - naming whether each p-value is exact, a permutation over midranks respecting ties, or an asymptotic approximation with tie and continuity corrections stated; if an 'exact' option assumes no ties, say so and do not quote it as exact; (3) prints an effect size (theta and rank-biserial correlation, Hodges-Lehmann shift, or epsilon-squared with its formula) with the group order stated. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, state each null hypothesis, and use no causal or median-difference language unless the design and assumptions support it. Follow the five-clause prompt contract pasted above.
