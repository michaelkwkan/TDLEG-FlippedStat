# Topic E3.9 prompts (source only; students copy from the PDF appendix)

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Fit an SVM and a neural network to my commute data and tell me which one is best and what causes delays.

## Improved prompt

I am a non-statistics major studying a synthetic Hong Kong commute example at CUHK. Use only synthetic or approved open data, in my Copilot CUHK account. The file 'commute_synthetic.csv' (scoped: E3_9/commute_synthetic.csv) has 240 rows and 5 columns: 'rain' (rainfall in millimetres), 'peak' (1 for peak hour, 0 otherwise), 'walk' (walk to the station in minutes), 'late' (1 if the journey ran late, 0 otherwise) and 'split' (the word 'train' for 160 rows and 'test' for 80 rows). There are no missing-value codes, but report any blanks you find. A second file, 'commute_folds.csv', lists the 160 training rows with a fold number from 1 to 5 for cross-validation. My question is: how well do a linear support vector machine and a one-hidden-layer neural network predict 'late' from rain, peak and walk on held-out journeys?

Write runnable code in both R and Python, naming every package you use; if a package such as e1071, kernlab or scikit-learn is not available, say so and implement the fit by hand instead of inventing output. First print the row count, the missing cells, the training and test counts and the majority-baseline test accuracy. Standardise rain, peak and walk using the training rows only, and apply those same training means and standard deviations to the test rows; state which standard-deviation denominator you use.

Fit a linear soft-margin support vector machine for cost values 0.01, 0.1 and 1, choose the cost by 5-fold cross-validation inside the training rows using the shipped folds, refitting the scaler inside each fold, and report the one-sided margin, the number of training rows with violation above 0.01, the training accuracy and the cross-validated accuracy for each cost. Score the chosen model on the test rows exactly once. As an illustration only, also report the test accuracy of the same three costs fitted on the raw, unstandardised units, and label that clearly as not a selection procedure.

Then fit one-hidden-layer tanh neural networks on the standardised inputs: hidden sizes 2, 8 and 32 with the weight-decay values I specify in class, and in particular 8 hidden units with weight decay 0.01 refitted with seeds 0, 1, 2, 3 and 4. Report the training accuracy, test accuracy and test Brier score for each size, and the test accuracy for every seed, not just the best seed. State the activation, the loss, how the starting weights are drawn, the number of training steps and whether early stopping is used, because these defaults differ between packages. Separate computed results, interpretation and assumptions. Do not use causal language: nothing here was randomised. Do not call any model 'the best' from one test set of 80 rows. End with three checks a human should perform before trusting this output.

## Follow-up prompts

1. Debugging: 'Here is my output: [paste]. My R cross-validated accuracy at cost 0.01 differs from my Python one. Check whether both used the shipped folds, refitted the scaler inside each fold, and used the same intercept convention, then show corrected code and what changed.'
2. 'Repeat the support vector machine fit on the raw units and with training-only standardisation, keeping cost 0.1, and explain in one paragraph why the margin and the test accuracy changed even though the data did not.'
3. 'Refit the 8-unit network with seeds 0 to 4 in both languages. Report the full range of test accuracies in each language, and explain which package defaults (scaling, starting weights, weight-decay meaning, stopping rule) could make the two ranges differ.'

## Method-transfer prompt

I am a non-statistics major studying a synthetic Hong Kong crowding example at CUHK. Use only synthetic or approved open data, in my Copilot CUHK account. The file 'transfer_crowding_synthetic.csv' has 200 rows and 6 columns: 'rain' (rainfall in millimetres), 'peak' (1 for peak hour, 0 otherwise), 'queue' (queue at the gate in minutes), 'crowded' (1 if the carriage was crowded, 0 otherwise), 'split' (the word 'train' for 140 rows and 'test' for 60 rows) and 'fold' (a fold number from 1 to 5 for training rows, blank for test rows by design). Report the rows, columns and missing cells you read, and explain the blank fold cells before fitting anything. My question is: how well do a linear support vector machine and a one-hidden-layer neural network predict 'crowded' from rain, peak and queue on held-out journeys?

Write runnable code in both R and Python, naming every package; if e1071, kernlab or scikit-learn is not available, say so and implement the fit by hand. Print the row count, missing cells, training and test counts and the majority-baseline test accuracy first. Standardise rain, peak and queue using the training rows only. Fit a linear soft-margin support vector machine for cost values 0.01, 0.1 and 1, choose the cost by 5-fold cross-validation inside the training rows using the shipped fold column, refitting the scaler inside each fold, and score the chosen model on the test rows exactly once. Then fit an 8-hidden-unit tanh network with weight decay 0.01 with seeds 0, 1, 2, 3 and 4 and report every seed. Separate results, interpretation and assumptions, use no causal language, and end with three checks a human should perform, including one sentence auditing your own output for count, recomputation, other tools, statistical principles and scope.

## Prompt card

PROMPT CARD: SVM AND NEURAL NETWORK (part 1 of 2)
Paste the five-clause contract from Topic 1.4 (revisited in Topic 1.9) first, word for word. Then name: the file, its rows and columns with units and codes, the split and fold columns, and the prediction question. Demand the row count, missing cells, training and test counts and the majority baseline before any fitting. Pin the preprocessing: standardise with training rows only, refit the scaler inside each cross-validation fold, and state the standard-deviation denominator.

PROMPT CARD: SVM AND NEURAL NETWORK (part 2 of 2)
Pin the controls: the cost grid and the cross-validation that chooses it, the kernel and its extra dial if any, the hidden size, activation, weight decay, seeds and stopping rule. Demand the margin and violation count, training and cross-validated accuracy, the test set scored once, and every seed reported, never only the best. Forbid causal language and 'best model' claims from one small test set. Ask for results, interpretation and assumptions separately, and for three human checks at the end.
