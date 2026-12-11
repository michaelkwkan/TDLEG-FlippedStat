# Topic E4.4 prompts (source file; students copy from the slides)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.4); synthetic or approved open data only.

## Weak prompt (do not use)

```text
Run PCA on my student data and tell me what the components mean and whether two components are enough.
```

## Improved prompt (copy both parts, in order, as one prompt)

```text
I am a non-statistics major analysing a synthetic teaching dataset from a survey of 180 CUHK students. The file 'data/pca_survey_synthetic.csv' has 180 rows and 4 columns: 'study' (study hours per week), 'sleep' (sleep hours per night), 'exercise' (exercise hours per week) and 'social' (social hours per week); all four are continuous and there are no missing-value codes. My question is: what do the first two principal components of these four variables look like, and how much variance would I discard if I kept only those two?
```

```text
Please write R code (base R, prcomp) and Python code (pandas, numpy) that: (1) prints rows, columns and missing values per column first; (2) standardises all four variables and runs PCA on the correlation matrix; (3) prints all four eigenvalues, variance and cumulative shares; (4) prints PC1 and PC2 loadings with study positive on PC1 and social positive on PC2, stating that sign convention; (5) prints communalities at k = 2. There is no randomness, so no seed is needed. State the assumptions: variables standardised, relationships summarised linearly, no outcome measured. Separate computed results, interpretation and assumptions. Do not name the components, use causal language, or claim they measure wellbeing or any unmeasured construct. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```text
1. 'Rerun the same PCA without standardising the variables and show me how the eigenvalues and variance shares change. Explain which variable dominates and why.'
2. 'Flip the sign convention so social loads negatively on PC2. Show the new PC2 loadings and state what happens to every student PC2 score and to the variance explained.'
3. 'Keep k = 3 components instead of k = 2. Print the cumulative share and the communalities, and state in one sentence what the extra component buys and what is still discarded.'
```

## Method-transfer prompt (copy both parts, in order, as one prompt)

```text
I am a non-statistics major analysing a synthetic teaching dataset of 120 Hong Kong districts. The file 'data/transfer_districts_synthetic.csv' (scoped: E4_4/transfer_districts_synthetic.csv) has 120 rows and 4 columns: 'rent' (median rent, HK$000 per month), 'mtr_density' (MTR stations per square kilometre), 'school_places' (school places, thousands) and 'elderly_share' (elderly share of residents, percent); all four are continuous and there are no missing-value codes. My question is: what do the first two principal components of these four variables look like, and how much variance would I discard if I kept only those two?
```

```text
Please write R code (base R, prcomp) and Python code (pandas, numpy) that: (1) prints rows, columns and missing values per column first; (2) standardises all four variables and runs PCA on the correlation matrix; (3) prints all four eigenvalues, variance and cumulative shares; (4) prints PC1 and PC2 loadings with study positive on PC1 and social positive on PC2, stating that sign convention; (5) prints communalities at k = 2. There is no randomness, so no seed is needed. State the assumptions: variables standardised, relationships summarised linearly, no outcome measured. Separate computed results, interpretation and assumptions. Do not name the components, use causal language, or claim they measure wellbeing or any unmeasured construct. Follow the five-clause prompt contract pasted above.
```

## Prompt card (fill in the blanks; copy both parts as one prompt)

```text
I am a non-statistics major analysing a synthetic teaching dataset from [context]. The file '[file]' has [rows] rows and [columns] columns: '[variable 1]' ([definition and units]), '[variable 2]' ([definition and units]), '[variable 3]' ([definition and units]) and '[variable 4]' ([definition and units]); all are continuous and missing codes are [codes/none]. My question is: what do the first two principal components of these variables look like, and how much variance would I discard if I kept only those two?
```

```text
Please write R code (base R, prcomp) and Python code (pandas, numpy) that: (1) prints rows, columns and missing values per column first; (2) standardises all four variables and runs PCA on the correlation matrix; (3) prints all four eigenvalues, variance and cumulative shares; (4) prints PC1 and PC2 loadings with study positive on PC1 and social positive on PC2, stating that sign convention; (5) prints communalities at k = 2. There is no randomness, so no seed is needed. State the assumptions: variables standardised, relationships summarised linearly, no outcome measured. Separate computed results, interpretation and assumptions. Do not name the components, use causal language, or claim they measure wellbeing or any unmeasured construct. Follow the five-clause prompt contract pasted above.
```
