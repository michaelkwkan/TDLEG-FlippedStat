# Topic E4.3 prompts (source copies; students copy from the slides)

Paste the five-clause prompt contract (Topic 1.4) first, then the prompt.
Copilot (CUHK account); synthetic or approved open data only.

## Weak prompt (do not use)

Run PCA on this neighbourhood data and tell me what the components mean and what causes high rent.

## Improved prompt (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset of neighbourhood profiles. The file 'neighbourhoods_synthetic.csv' has 60 rows and 4 numeric columns: 'rent' (thousand Hong Kong dollars per month), 'commute' (minutes), 'density' (thousand people per square kilometre) and 'green' (percent green space); there are no missing-value codes, and each row is one invented neighbourhood, so no claim about real places is allowed. My question is: can these four correlated variables be replaced by two new axes without losing much variance, and what contrasts do those axes represent?

Please write R code (base R, using prcomp) and Python code (pandas and numpy) that: (1) prints the number of rows, columns and missing cells first, then the mean and SD of each column; (2) runs principal component analysis on the correlation matrix, standardising each column with the sample SD (divisor n - 1), and states that scaling choice; (3) prints the eigenvalues, variance proportions and cumulative proportions; (4) prints the eigenvector loadings for PC1 and PC2 and, separately and labelled, the variable-component correlation loadings; (5) applies the sign convention that the density loading on PC1 and the commute loading on PC2 are positive, and prints the score SDs, the PC1 score range and the reconstruction RMSE in z-units when only PC1 and PC2 are kept. There is no randomness, so no seed is needed. Check the assumptions and limits: report any outliers or strongly skewed columns, and state that the elbow and Kaiser rules are heuristics. Present computed results, interpretation and assumptions in separate sections. Do not name the components and do not use causal language; I will interpret. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. 'Now rerun the same code without standardising, so PCA uses the covariance matrix. Print the eigenvalues, variance proportions and the PC1 eigenvector, and explain in one sentence why the answer changed.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R prcomp center and scale., the SD divisor ddof in Python, and why the sign of a component can flip between tools.'
3. 'Check stability: bootstrap the 60 rows 1000 times with seed 7, rerun the correlation PCA each time, and report how often the PC1 loadings keep their signs and order. State the seed and the sign convention you used.'

## Prompt card (fill in the blanks)

I am a non-statistics major analysing a synthetic teaching dataset of [profiles]. The file '[file]' has [rows] rows and [columns] numeric columns: '[variable 1]' ([units]), '[variable 2]' ([units]), '[variable 3]' ([units]) and '[variable 4]' ([units]); missing codes are [codes/none], and each row is one [unit], so no claim beyond these rows is allowed. My question is: can these correlated variables be replaced by [k] new axes without losing much variance, and what contrasts do those axes represent?

Please write R code (base R, using prcomp) and Python code (pandas and numpy) that: (1) prints the number of rows, columns and missing cells first, then the mean and SD of each column; (2) runs principal component analysis on the correlation matrix, standardising each column with the sample SD (divisor n - 1), and states that scaling choice; (3) prints the eigenvalues, variance proportions and cumulative proportions; (4) prints the eigenvector loadings and, separately and labelled, the variable-component correlation loadings; (5) states the sign convention and prints the score SDs and the reconstruction RMSE in z-units for the kept components. State whether randomness is used, and set a seed if it is. Check outliers and skewness, and state that the elbow and Kaiser rules are heuristics. Present computed results, interpretation and assumptions in separate sections. Do not name the components and do not use causal language; I will interpret. Follow the five-clause prompt contract pasted above.

## Method-transfer prompt (student profiles)

I am a non-statistics major analysing a synthetic teaching dataset of student profiles. The file 'transfer_student_profile_synthetic.csv' has 48 rows and 4 numeric columns: 'study_hours' (hours per day), 'sleep_hours' (hours per night), 'screen_hours' (hours per day) and 'commute_min' (minutes); there are no missing-value codes, and each row is one invented student, so no claim about real students is allowed. My question is: can these four correlated variables be replaced by two new axes without losing much variance, and what contrasts do those axes represent?

Please write R code (base R, using prcomp) and Python code (pandas and numpy) that: (1) prints the number of rows, columns and missing cells first, then the mean and SD of each column; (2) runs principal component analysis on the correlation matrix, standardising each column with the sample SD (divisor n - 1), and states that scaling choice; (3) prints the eigenvalues, variance proportions and cumulative proportions; (4) prints the eigenvector loadings for PC1 and PC2 and, separately and labelled, the variable-component correlation loadings; (5) applies the sign convention that the study_hours loading on PC1 and the commute_min loading on PC2 are positive, and prints the score SDs and the reconstruction RMSE in z-units when only PC1 and PC2 are kept. There is no randomness, so no seed is needed. Check the assumptions and limits: report any outliers or strongly skewed columns, and state that the elbow and Kaiser rules are heuristics. Present computed results, interpretation and assumptions in separate sections. Do not name the components and do not use causal language; I will interpret. Follow the five-clause prompt contract pasted above.
