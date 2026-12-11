# Topic E3.11 Interpretation — prompts (source only)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) first, word for word:

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Tell me which features are most important in my student model and what causes students to need support.

## Improved prompt (copy all four parts, in order, as one prompt)

I am a non-statistics major learning interpretation at CUHK with synthetic data. Two files are attached. The first, 'early_alert_validation_synthetic.csv' (scoped: E3_11/early_alert_validation_synthetic.csv), has 400 held-out rows and 9 columns: 'attendance' (percent), 'prior' (score out of 100), 'lms' (logins), 'commute' (minutes), 'sleep' (hours), 'parttime' (work hours), 'tutorial_att' (percent), 'societies' (count) and 'need_support' (1 if support is needed, 0 otherwise); there are no missing-value codes, but report any blanks. The second, 'early_alert_model_trees.csv', stores the fitted ensemble as 200 depth-3 trees with columns 'tree', 'node', 'feature', 'threshold', 'left', 'right' and 'prob', where 'feature' is 'leaf' at a terminal node. My question is: which features does this model rely on, and how does its score move with attendance and sleep?

Please write R code (base R only, because pROC is not installed; compute AUC from ranks by hand, averaging ties) and Python code (pandas and numpy; scikit-learn is not used in this topic, so do not use it) that: (1) prints the row count, the missing-cell count, the number with need_support equal to 1 and that rate first, and prints the number of fitted trees loaded; (2) loads the fitted trees and predicts by traversing them, without refitting any model, and prints the base AUC and base Brier score on the 400 held-out rows; (3) computes permutation importance for each of the eight features in the column order above, shuffling one column at a time with 20 repeats and seed 7 because shuffling is random, and prints the mean drop in AUC, the repeat standard deviation with denominator 20, and the mean increase in Brier score, ranked from largest to smallest drop.

The code must also: (4) shuffle 'attendance' and 'tutorial_att' jointly, using the same row order for both columns, with 20 repeats, and print that drop beside the sum of the two single drops; (5) print the prior-score repeat standard deviation with denominator 19 as well as with denominator 20, print the importance of 'prior' and 'societies' using only the first 5 repeats, and print the drop when 'attendance' and 'tutorial_att' are shuffled independently with different row orders.

Finally, the code must: (6) compute the partial dependence of the score on attendance at 30, 45, 60, 75 and 90 percent, averaging over all 400 rows, with the individual curves for students 1, 2 and 6, and the partial dependence on sleep at 5, 6, 7, 8 and 9 hours. State every default you rely on, including the standard deviation denominator, tie handling in AUC, and the fact that the same seed number gives different shuffles in R and Python. Keep computed results, interpretation and assumptions in separate sections. Use 'the model relies on' and never 'causes' or 'leads to', because no feature was assigned to these students. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. 'Repeat the permutation importance with only 5 repeats instead of 20, keeping seed 7, and print both versions for prior score and society count. How much did the means move, and what does that tell me about reporting a single shuffle?'
2. 'Shuffle attendance and tutorial attendance independently, with a different row order for each, instead of jointly with the same row order. Print that drop beside the joint drop and the sum of the single drops, and explain which question each number answers.'
3. 'Here is a draft sentence: sleep causes students to need support, so tutorials can be cut because tutorial attendance barely matters. Rewrite it honestly using only the results above, name every claim the audit cannot support, and keep the numbers.'

## Method-transfer prompt (MTR severe delay; copy all three parts, in order)

I am a non-statistics major learning model interpretation at CUHK with synthetic teaching data. The file 'transfer_mtr_synthetic.csv' (scoped: E3_11/transfer_mtr_synthetic.csv) has 360 rows and 8 columns: 'rain_mm' (rainfall in millimetres), 'wet_platform' (a wet-platform index from 0 to 100, strongly related to rainfall), 'passenger_load' (percent of capacity), 'headway_min' (minutes between trains), 'signal_faults' (a count), 'adverts' (platform advertisement count), 'severe_delay' (1 if the journey was severely delayed, 0 otherwise) and 'split' (the word train for the first 240 rows and validation for the last 120 rows); there are no missing-value codes, but report any blanks you find. My question is: which features does a logistic model rely on when it predicts severe delay, and how does its score move with rainfall?

Please write R code (base R, fitting logistic regression with glm) and Python code (pandas and numpy, fitting logistic regression by hand with iteratively reweighted least squares because scikit-learn is not used in this topic) that: (1) prints the row count, the missing-cell count, the train and validation row counts and the number of severe delays in validation first; (2) fits the logistic model on the 240 train rows only, prints the coefficients, and prints the AUC on the 120 validation rows; (3) computes permutation importance on the validation rows for the six features in the column order above, with 20 repeats and seed 7 because shuffling is random, printing the mean drop in AUC and the repeat standard deviation with denominator 19, ranked from largest to smallest.

The code must also: (4) shuffle 'rain_mm' and 'wet_platform' jointly with the same row order and print that drop beside the sum of the two single drops; (5) compute the partial dependence of the score on rainfall at 0, 5, 10, 15 and 20 millimetres, averaging over the 120 validation rows. Name one default or assumption that differs between the two languages, including the standard deviation denominator and the fact that the same seed number gives different shuffles in R and Python. Keep computed results, interpretation and assumptions in separate sections, use no causal language because the weather was not assigned to these journeys, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy all three parts, in order)

I am a non-statistics major learning model interpretation at [setting] with synthetic or approved open data. The file '[file]' has [rows] held-out rows and [columns] columns: '[feature 1]' ([units]), '[feature 2]' ([units]), and so on, plus '[outcome]' (1 if [event], 0 otherwise); missing codes are [codes or none], but report any blanks. The model is already fitted and is supplied as [model file or fitted object]; do not refit it. My question is: which features does this fitted model rely on, and how does its score move with [feature]?

Please write R code ([packages, or base R with AUC from ranks]) and Python code ([packages, naming any that are not installed]) that: (1) prints rows, missing cells, event count and rate first; (2) prints the base [AUC and Brier score] on the held-out rows; (3) computes permutation importance for every feature with [20] repeats and seed [7] because shuffling is random, printing the mean score drop, the repeat standard deviation with denominator [20 or 19, stated], and a second score change; (4) shuffles the correlated pair [feature A] and [feature B] jointly with the same row order and prints that drop beside the sum of the single drops; (5) computes partial dependence for [feature] at [grid values], averaging over [which rows], with individual curves for [named rows].

State every default, including the standard deviation denominator, tie handling, and that the same seed number shuffles differently in R and Python. Keep results, interpretation and assumptions separate. Use 'the model relies on', never 'causes', unless the design assigned the feature. Follow the five-clause prompt contract pasted above.
