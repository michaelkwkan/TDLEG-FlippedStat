# Topic E3.5 prompts (source file; students copy from the slides)

Paste the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) first, then the
improved prompt. Copilot (CUHK account); synthetic or approved open
data only.

## Weak prompt (do not use)

Predict passed from hours and commute with kNN and tell me the best k
and the accuracy.

## Improved prompt (copy-ready, parts 1-4 as one prompt)

I am a non-statistics major learning k-nearest neighbours at CUHK with
synthetic teaching data. Two files are attached. The first file,
'knn_six_synthetic.csv', has 6 rows and 4 columns: 'student' (A to F),
'hours' (study hours per day), 'commute_min' (commute in minutes) and
'passed' (1 for pass, 0 for fail); there are no missing-value codes.
The query student studied 6 hours with a 45 minute commute, and the
stipulated scales from a larger training file are 2 hours and 20
minutes.

The second file, 'knn_cv_synthetic.csv', has 600 rows and 3
columns: 'feature1' and 'feature2' (unitless synthetic measurements)
and 'label' (1 or 0); there are no missing-value codes. My questions
are: how do raw and scaled distances change the nearest neighbours of
the query student, and which values of k does cross-validation support
on the second file?

Please write R code (the class package) and Python code (numpy and
pandas, with k-nearest neighbours implemented manually and not with
scikit-learn, so that every tie rule is visible) that: (1) prints the
row counts, the missing-cell counts and the class counts first;
(2) computes the raw Euclidean distances and the scaled Euclidean
distances from the query student to all six students, and prints the
1-nearest and 3-nearest neighbours and their labels under both
distances; (3) on the 600-row file, runs 5-fold cross-validation with
the five contiguous blocks of 120 rows as folds, standardising each
feature with the mean and standard deviation fitted on the training
folds only, and prints the full cross-validation error curve for
k equal to 1, 3, 5, 9, 15, 25, 41, 71 and 121.

The code must use exactly k neighbours, and must state every default
it relies on, including how ties in distance and in the vote are
broken and which standard deviation denominator is used. There is no
randomness in this analysis because the folds are fixed and exactly k
neighbours are used, so no seed is needed; say so, and warn me if a
default would introduce random tie breaking. Do not scale the
whole file before splitting, do not choose k by training error, and do
not report only the best k: show the whole curve and describe any
plateau. Keep computed results, interpretation and assumptions in
separate sections, make no causal claim about study hours or
commuting, and finish with three checks that I can run by hand or in
the other language. Follow the five-clause prompt contract pasted
above.

## Follow-up prompts

1. 'Repeat the cross-validation with Manhattan distance instead of
Euclidean distance, keeping the scaling inside the folds, and print
both curves so I can see whether the choice of distance changes which
k values are supported.'
2. 'Show me the leaky version as a labelled trap: standardise the
whole 600-row file once before cross-validation, print its curve next
to the honest curve, and explain why the leaky numbers are not a valid
estimate even when they are close.'
3. 'Use k equal to 2 for the query student with the scaled distances.
The two nearest neighbours disagree, so explain exactly how your code
breaks the tie in R and in Python, and what changes if the tie rule
changes.'

## Method-transfer prompt (clinic exercise, parts 1-3)

I am a non-statistics major learning k-nearest neighbours at CUHK with
synthetic teaching data. The file 'transfer_clinic_synthetic.csv' has
240 rows and 3 columns: 'age_years' (age in years), 'systolic_bp'
(systolic blood pressure in mmHg) and 'recovered' (1 for recovered, 0
for not recovered); there are no missing-value codes. My question is:
which values of k does cross-validation support for predicting
recovery from age and blood pressure, and how much does the scaling of
years against mmHg matter?

Please write R code (the class package) and Python code (numpy and
pandas, with k-nearest neighbours implemented manually) that:
(1) prints the row count, the missing-cell count and the class counts
first; (2) runs 5-fold cross-validation with the five contiguous
blocks of 48 rows as folds, standardising each feature with the mean
and standard deviation fitted on the training folds only, and prints
the full error curve for k equal to 1, 3, 5, 9, 15, 25 and 41.

The code must also: (3) name one default that differs between R and Python. There is no
randomness because the folds are fixed, so no seed is needed; say so.
Keep computed results, interpretation and assumptions in separate
sections, make no causal claim about age or blood pressure, and finish
with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt
contract pasted above.

## Prompt card (fill in the blanks, parts 1-3)

I am a non-statistics major learning k-nearest neighbours at [setting]
with synthetic teaching data. The file '[file]' has [rows] rows and
[columns] columns: '[feature 1]' ([units]), '[feature 2]' ([units])
and '[label]' (1 for [positive class], 0 for [negative class]);
missing codes are [codes/none]. My question is: which values of k does
cross-validation support for predicting [label] from [features], and
how do the distance and scaling choices change the neighbours?

Please write R code (the class package) and Python code (numpy and
pandas, with k-nearest neighbours implemented manually) that:
(1) prints the row count, the missing-cell count and the class counts
first; (2) prints raw and scaled distances to the query case [query]
with scales [scales], and the nearest neighbours under both;
(3) runs [folds]-fold cross-validation with folds defined as [fold
rule], standardising each feature with the mean and standard
deviation fitted on the training folds only, and prints the full error
curve for k equal to [k grid].

State every default, including tie
breaking and the standard deviation denominator. If there is
randomness, fix seed [seed]; if the folds are fixed, say that no seed
is needed. Do not scale before splitting, do not choose k by training
error, and show the whole curve, not only the best k. Keep computed
results, interpretation and assumptions separate, make no causal claim
beyond the design, and finish with three checks I can run. Follow the
five-clause prompt contract pasted above.
