# Topic E3.6 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.4; revisited in Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Run lasso on my data with lambda 0.167 and tell me which variables are the true drivers, with p-values.

## Improved prompt (copy all four parts, in order, as one prompt)

I am a non-statistics major analysing synthetic data with Copilot (CUHK account). File 'sparse_score_synthetic.csv' has 80 rows and 23 columns: 'row_id', 'split' (train for 60 rows, test for 20 rows), 'score' (numeric outcome in marks) and 'x01' to 'x20' (numeric study-behaviour features, unitless); there are no missing-value codes. Question: how do ridge and lasso, with the penalty tuned honestly, compare with least squares for predicting score?

Please write R code (base R only, no glmnet) and Python code (numpy, pandas, scipy; no scikit-learn) that first print rows, columns, missing cells and the train/test counts. Implement ridge by its closed-form solution and lasso by coordinate descent with soft thresholding, because the usual packages are not used in this topic, and say so. Use this penalty convention in both languages: ridge minimises one half of the sum of squared residuals plus lambda over 2 times the sum of squared coefficients; lasso minimises one half of the sum of squared residuals plus lambda times the sum of absolute coefficients.

Centre the outcome and standardise predictors inside each cross-validation fold, using the population standard deviation (ddof 0), so the intercept is unpenalised and no information leaks from held-out rows. Tune lambda by deterministic 5-fold cross-validation on the 60 training rows over the grid 1, 3, 10, 30, 100, 300 for ridge and 1, 3, 10, 25, 40, 60 for lasso; report mean fold RMSE, its standard error, the lambda-min and one-standard-error choices, non-zero counts, and the equivalent scikit-learn alpha for each choice. 

Also report test RMSE labelled as an oracle check only, the lasso coefficients kept at lambda 40, and least squares for comparison. Name every default, including the standard-deviation denominator in each language. Give results, interpretation and assumptions separately, with no causal language and no claim that selected variables are the true drivers, and do not refit least squares on selected variables for p-values. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

## Follow-up prompts

1. Debugging/convention: 'Here is my output: [paste]. I used lambda 0.167 for lasso in your convention and nothing was selected. Explain which convention I mixed up, give corrected code, and show what changed.'
2. 'Repeat the tuning with the one-standard-error rule only, and state the non-zero count and oracle test RMSE beside the lambda-min choice.'
3. 'Move the standardisation outside the folds, labelled as a leak, and show how the pooled cross-validation RMSE changes. Explain why the direction of the change is not guaranteed.'
4. 'Explain why a variable kept by lasso is not thereby a proven driver, using the lambda 40 kept set.'

## Method-transfer prompt (demand data; copy all three parts, in order)

I am a non-statistics major analysing synthetic data with Copilot (CUHK account). File 'transfer_demand_synthetic.csv' has 90 rows and 15 columns: 'row_id', 'split' (train for 70 rows, test for 20 rows), 'demand' (numeric outcome) and 'w01' to 'w12' (numeric correlated weather and calendar features, unitless); there are no missing-value codes. Question: how do ridge and lasso, tuned honestly, compare for predicting demand when the features are correlated?

Please write R code (base R only, no glmnet) and Python code (numpy, pandas, scipy; no scikit-learn) that first print rows, columns, missing cells and the train/test counts, then implement ridge by its closed-form solution and lasso by coordinate descent under the same penalty convention as the score example: ridge minimises one half of the sum of squared residuals plus lambda over 2 times the sum of squared coefficients, and lasso minimises one half of the sum of squared residuals plus lambda times the sum of absolute coefficients. Centre the outcome and standardise inside each fold with ddof 0, tune lambda by deterministic 5-fold cross-validation on the 70 training rows over the same two grids, and report lambda-min and one-standard-error choices, non-zero counts, equivalent scikit-learn alpha, oracle test RMSE and least squares. 

Name one default that differs between R and Python. Give results, interpretation and assumptions separately, with no causal language and no post-selection p-values. There is no randomness, so no seed is needed. Finish with a one-sentence C.R.O.S.S. audit. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing [synthetic/open] data with Copilot (CUHK account). File '[file]' has [rows] rows and [columns] columns: '[split column]' ([train/test counts]), '[outcome]' (numeric, in [units]) and '[features]' (numeric, in [units]); missing codes are [codes/none]. Question: how do ridge and lasso, with the penalty tuned honestly, compare with least squares for predicting [outcome]?

Please write R code ([packages]) and Python code ([packages]) that first print rows, columns, missing cells and split counts. State your penalty convention in words, including how lambda maps to the package parameter. Centre the outcome and standardise predictors inside each fold, naming the standard-deviation denominator, so the intercept is unpenalised. Tune lambda by [grouped/time-aware/random] [k]-fold cross-validation over [grid]; report the cross-validation curve, lambda-min and one-standard-error choices, non-zero counts and coefficients on the standardised scale. Name every default. Give results, interpretation and assumptions separately, with no causal language, no claim that selected variables are true drivers, and no post-selection p-values. There is no randomness, so no seed is needed [or: set seed ...]. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
