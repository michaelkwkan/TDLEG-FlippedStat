You are my statistics workbench in Copilot Chat (CUHK
account). I attach one synthetic teaching file only:
capstone_exploration_synthetic.csv, 240 rows, 4 columns.
prior = prior attainment (points, complete).
hours = study hours per week (blank = missing).
tutor = 1 if tutoring was taken up, 0 otherwise.
score = final score (points, blank = missing).
Explore only. Do not fit a model, do not delete rows,
and do not use causal verbs such as "boosts".
Step 1: print the rows and columns you read, the missing
count in each column, and the complete-case count.
Step 2: report hours missingness separately for prior
below 55 and prior at least 55, with both denominators.
Step 3: for prior, hours and score, report n, mean,
median, sample SD, Q1 and Q3 on the observed rows.
Step 4: give the mean score on complete cases and on all
observed scores, each with its n.
Step 5: histogram counts for score in 10-point bins from
20 to 100, left-closed, and state the bin width and n.
Step 6: IQR fences for score; flag values outside them,
count them, and keep them in every summary.
Step 7: on complete cases only, Pearson and Spearman
correlations of hours with score, labelled exploratory,
plus mean score by tutor group with n and SD.
Write runnable code in base R and in Python (pandas,
numpy, scipy) that prints every number above, and show
the code before the results. There is no randomness in
this task, so no seed is needed. Separate computed
results, interpretation and assumptions. Then append
the five-clause contract below, word for word.
