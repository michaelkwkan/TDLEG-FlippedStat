# Topic E3.7 Decision trees — prompts (source only)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) first, word for word:

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Fit a decision tree to my commute data and tell me how accurate it is and what causes delays.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a non-statistics major studying a synthetic Hong Kong commute example at CUHK. The file 'commute_synthetic.csv' (scoped: E3_7/commute_synthetic.csv) has 240 rows and 5 columns: 'rain' (rainfall in millimetres), 'peak' (1 for peak hour, 0 otherwise), 'walk' (walk to the station in minutes), 'late' (1 if the journey ran late, 0 otherwise) and 'split' (a train/test marker that you must ignore in this task); there are no missing-value codes, but report any blanks you find. My question is: how well can a decision tree predict 'late' from rain, peak and walk, and how does its complexity change its held-out accuracy?

Please write R code (rpart package) and Python code (pandas and numpy; if scikit-learn is not installed, say so and implement a small CART tree by hand instead of pretending to use it) that: (1) prints the number of rows, the missing-cell count, the number late and the late rate first; (2) prints the Gini impurity at the root and the best first split for each predictor separately, requiring at least 15 rows in each child, with child sizes and late rates; (3) fits a Gini tree of maximum depth 3 with minimum leaf size 15, prints every split with node size and late rate, and traces three journeys through it: rain 2, peak 0, walk 6; rain 12, peak 1, walk 10; and rain 20, peak 1, walk 18.

The code must also: (4) scan maximum depths 1, 2, 3, 4, 6 and 10 with minimum leaf size 5, reporting leaves, training Brier score, 5-fold cross-validated Brier score and cross-validated accuracy at a 0.5 cut-off, using seed 7 for the fold draw because cross-validation folds are random; (5) print, for depth-limited trees of depths 0 to 4 with minimum leaf size 15, the leaf count and the total leaf impurity R, so that cost-complexity pruning can be priced; (6) print the first split under entropy instead of Gini, and in R also print the leaf count when cp is 0 and when all rpart defaults are left on. Name every default you rely on or switch off, including cp, minsplit, minbucket, xval and surrogate splits. Separate results, interpretation and assumptions. Do not report training accuracy as predictive accuracy, and do not use causal language, because rain was not assigned to journeys. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my R output: [paste]. With cp equal to 0 my depth-3 tree has only 4 leaves, but the Python tree has 7. Explain which rpart default or criterion collapsed the other splits, give corrected code, and show what changed.'
2. 'Repeat the depth scan with minimum leaf size 15 instead of 5, keeping seed 7, and state which depths can no longer grow and why.'
3. 'Now introduce 12 missing rain values at random with seed 7. Show how rpart surrogate splits route those rows, state what the manual Python tree must do before fitting, and compare the first split and the cross-validated Brier score with the complete-data run.'

## Method-transfer prompt (library seats; copy both parts, in order)

I am a non-statistics major studying a synthetic CUHK library-seats example. The file 'transfer_library_synthetic.csv' (scoped: E3_7/transfer_library_synthetic.csv) has 200 rows and 4 columns: 'hour' (hour of day, 8 to 22), 'week' (week of term, 1 to 14), 'floor' (library floor, 1 to 5) and 'noseat' (1 if no seat was found, 0 otherwise); there are no missing-value codes, but report any blanks. My question is: how well can a decision tree predict 'noseat' from hour, week and floor, and is a deeper tree better on held-out rows?

Please write R code (rpart package) and Python code (pandas and numpy, with a hand-written CART tree if scikit-learn is not installed) that: (1) prints rows, missing cells, the number with no seat and the rate first; (2) fits a Gini tree of maximum depth 2 with minimum leaf size 20 and prints every split with node size and rate; (3) reports 5-fold cross-validated Brier score and accuracy for depths 1, 2 and 3 using seed 7 for the fold draw, plus the constant-rate Brier score. Name every default you rely on or switch off, including cp in R. Keep results, interpretation and assumptions separate, use no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major studying a synthetic [setting] example. The file '[file]' has [rows] rows and [columns] columns: '[predictor 1]' ([units or coding]), '[predictor 2]' ([units or coding]), '[predictor 3]' ([units or coding]) and '[outcome]' (1 if [event], 0 otherwise); missing codes are [codes or none], but report any blanks. My question is: how well can a decision tree predict '[outcome]', and how does complexity change held-out accuracy?

Please write R code (rpart package) and Python code (pandas and numpy, hand-written CART if scikit-learn is not installed) that: (1) prints rows, missing cells, event count and rate first; (2) prints root Gini impurity and the best first split per predictor with minimum child size [15]; (3) fits a Gini tree of maximum depth [3] and minimum leaf [15], prints every split with node size and rate, and traces [three named cases]; (4) scans depths [1, 2, 3, 4, 6, 10] with minimum leaf [5] and 5-fold cross-validation using seed [7], reporting training and cross-validated Brier scores; (5) prints leaf counts and total leaf impurity for depths 0 to 4 so pruning can be priced. Name every default, including cp, minsplit, minbucket, xval and surrogate splits. Separate results, interpretation and assumptions. No training accuracy as predictive accuracy and no causal language unless the design assigned the predictor. Follow the five-clause prompt contract pasted above.
