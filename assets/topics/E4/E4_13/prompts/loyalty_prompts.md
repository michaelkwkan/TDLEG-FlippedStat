# Topic E4.13 prompts (v1.4) — source only; students copy from the slides

Paste the five-clause contract (Topic 1.4, shown once in the deck) first,
in Copilot on a CUHK account, synthetic or approved open data only.
The improved, transfer and card prompts are split over three slides in
the deck; copy all three parts, in order, as one prompt.

## Weak prompt (do not use)

```
Find the three customer types in loyalty_synthetic.csv and name them for our campaign.
```

## Improved prompt (loyalty audit)

```
I am a student auditing a vendor claim about a synthetic teaching dataset of Hong Kong mall loyalty members. The file 'loyalty_synthetic.csv' has 150 rows and 2 columns, spend_hkd (monthly spend in Hong Kong dollars) and visits_per_month (visits per month), one row per member, both in raw units. There are no missing-value codes. The vendor claims that k-means found 3 natural customer types, but does not state the value of k that was requested, the scaling, or the random seed. My question is: does this file contain evidence of natural types, or only a partition that k-means was ordered to produce?

Please write R code (base R plus the cluster package) and Python code (pandas, numpy and scikit-learn) that: (1) prints the number of rows, missing cells, column means, standard deviations and the spend-visits correlation first; (2) standardises both columns using the standard deviation with divisor n minus 1, then runs k-means with k equal to 3 from many starts with seed 413 and reports cluster sizes, within-cluster sum of squares and mean silhouette; (3) re-runs k equal to 3 from 10 single starts at random initial rows with seed 413 and reports the minimum, median and maximum pairwise adjusted Rand index and the range of within-cluster sums of squares.

(4) re-runs on the raw units and reports the adjusted Rand index against the standardised run; (5) reports within-cluster sum of squares and mean silhouette for k from 1 to 5; and (6) plots spend against visits coloured by the standardised partition. Do not name any cluster. State what would have to be true for 'types' to be the right word. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```
1. 'Explain each line of this code, and tell me what every default does, especially the number of starts, the algorithm, the iteration cap, the seeding and the standard-deviation divisor.'
2. 'Re-run the best-of-many protocol from five different seeds and report the adjusted Rand index of each run against the first.'
3. 'Repeat the audit with spend log-transformed before standardising, and report how the partition and the silhouette change.'
4. 'State the strongest evidence against the three-types claim in this output, and what additional result would change your verdict.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating k, the scaling, the seed protocol and that the data are synthetic.'
```

## Method-transfer prompt (study-app audit)

```
I am a student auditing a vendor claim about a synthetic teaching dataset of study-app users. The file 'transfer_studyapp_synthetic.csv' has 90 rows and 2 columns, minutes_per_day (minutes per day on the app) and quizzes_per_week (quizzes per week), one row per student, both in raw units. There are no missing-value codes. The vendor claims that k-means found 3 natural user types, but does not state the value of k that was requested, the scaling, or the random seed. My question is: does this file contain evidence of natural types, or only a partition that k-means was ordered to produce?

Please write R code (base R plus the cluster package) and Python code (pandas, numpy and scikit-learn) that: (1) prints the number of rows, missing cells, column means, standard deviations and the correlation first; (2) standardises both columns using the standard deviation with divisor n minus 1, then runs k-means with k equal to 3 from many starts with seed 714 and reports cluster sizes, within-cluster sum of squares and mean silhouette; (3) re-runs k equal to 3 from 10 single starts at random initial rows with seed 714 and reports the minimum, median and maximum pairwise adjusted Rand index and the range of within-cluster sums of squares.

(4) re-runs on the raw units and reports the adjusted Rand index against the standardised run; (5) reports within-cluster sum of squares and mean silhouette for k from 1 to 5; and (6) plots the data coloured by the standardised partition. Do not name any cluster. State what would have to be true for 'types' to be the right word, name one default that differs between R and Python, and finish with a one-sentence C.R.O.S.S. audit. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

## Prompt card

```
I am a student auditing a claim about a synthetic teaching dataset of [who or what]. The file '[file]' has [rows] rows and [columns] columns, [variable names with units], one row per [unit], in raw units. Missing codes are [codes/none]. The claim is that k-means found [number] natural types, but the value of k that was requested, the scaling and the random seed are [stated as follows / not stated]. My question is: does this file contain evidence of natural types, or only a partition that k-means was ordered to produce?

Please write R code (base R plus the cluster package) and Python code (pandas, numpy and scikit-learn) that: (1) prints the number of rows, missing cells, column means, standard deviations and correlations first; (2) standardises every column using the standard deviation with divisor n minus 1, then runs k-means with the claimed k from many starts with seed [seed] and reports cluster sizes, within-cluster sum of squares and mean silhouette; (3) re-runs from 10 single starts at random initial rows with the same seed and reports the minimum, median and maximum pairwise adjusted Rand index and the range of within-cluster sums of squares.

(4) re-runs on the raw units and reports the adjusted Rand index against the standardised run; (5) reports within-cluster sum of squares and mean silhouette for a sweep of k values around the claim; and (6) plots the data coloured by the standardised partition. Do not name any cluster. State what would have to be true for 'types' to be the right word. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```
