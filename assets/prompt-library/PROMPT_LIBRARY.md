# FlippedStat Prompt Library (v1.4, 2026-12-11)

All topic prompts and prompt cards. Students copy prompts from the slides (Copy-ready prompts appendix in each deck); this library is the compiled source reference.


---

## topics/C2/C2_1/prompts/prompts.md

# C2.1 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C2.1 (Logic, Induction and the Assumptions Behind Statistical Inference). The file 'data/synthetic.csv' (scoped: C2_1/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, simulate repeated random samples of sizes 20, 120 and 480 from a synthetic population with true proportion 0.70, plot the sampling distribution of the sample proportion for each size, and verify that the simulated standard deviations match sqrt(0.70 x 0.30 / n).. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C2/C2_2/prompts/prompts.md

# C2.2 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C2.2 (Bayes' Rule and Belief Updating). The file 'data/synthetic.csv' (scoped: C2_2/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, plot the Beta(2, 2) prior and the Beta(9, 5) posterior for the synthetic tutorial example on one axes, mark both means, and repeat the update with 70 successes in 100 trials to show the prior's influence fading.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C2/C2_3/prompts/prompts.md

# C2.3 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C2.3 (Bayes Factors and Bayesian t-Tests). The file 'data/synthetic.csv' (scoped: C2_3/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, implement the normal-model Bayes factor formula for an observed difference of 4 with standard error 2, evaluate it at prior scales tau = 1, 2, 5, 10 and 20, and plot the Bayes factor against tau to display prior sensitivity.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C2/C2_4/prompts/prompts.md

# C2.4 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C2.4 (Why Be a Bayesian, and the Limits of the Approach). The file 'data/synthetic.csv' (scoped: C2_4/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, compute the expected utility of adopting the synthetic programme across posterior probabilities from 0 to 1, plot it against the zero utility of doing nothing, and verify that the lines cross at a posterior probability of 0.375.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C3/C3_1/prompts/prompts.md

# C3.1 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.1 (ANOVA as a Linear Model, with Contrasts). The file 'data/synthetic.csv' (scoped: C3_1/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, generate the synthetic three-group dataset with means 68, 74 and 80, n = 10 per group and within-group sum of squares 540, fit both the ANOVA and the indicator-variable regression, and verify that the F statistic, R^2 and fitted means agree.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C3/C3_2/prompts/prompts.md

# C3.2 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.2 (ANCOVA: Comparing Groups While Adjusting for a Covariate). The file 'data/synthetic.csv' (scoped: C3_2/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, simulate the synthetic two-class ANCOVA data with pre-test means 60 and 65, common slope 0.8 and adjusted means 74 and 76, fit the centred-covariate model, and verify the recovered adjusted means and the residual-variance reduction against the unadjusted comparison.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C3/C3_3/prompts/prompts.md

# C3.3 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.3 (Post Hoc Tests and Planned Comparisons). The file 'data/synthetic.csv' (scoped: C3_3/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, simulate 10,000 synthetic Hong Kong studies with five truly equal group means, run all ten pairwise t-tests at the 5 percent level in each, and verify that the proportion with at least one false positive is close to the value predicted when dependence between tests is taken into account.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C3/C3_4/prompts/prompts.md

# C3.4 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.4 (Unbalanced Factorial Designs and Type I, II and III Sums of Squares). The file 'data/synthetic.csv' (scoped: C3_4/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, construct the synthetic unbalanced two-by-two dataset with the stated cell means and sizes, fit the factorial model in both entry orders, and verify the Type I sums of squares of 2000 and 1500 versus 3125 and 375 and the Type II and Type III values of 375 and 1500.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C3/C3_5/prompts/prompts.md

# C3.5 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.5 (Confirmatory Factor Analysis and the Multitrait-Multimethod Matrix). The file 'data/synthetic.csv' (scoped: C3_5/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, build the model-implied correlation matrix from the synthetic loadings 0.80, 0.70 and 0.60, verify the implied correlations of 0.56, 0.48 and 0.42 and the omega value of 0.745, and simulate data from the model to compare observed and implied correlations.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C3/C3_6/prompts/prompts.md

# C3.6 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.6 (Undiscovered Statistics: Beyond the Boundaries of This Course). The file 'data/synthetic.csv' (scoped: C3_6/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, simulate the synthetic clustered Hong Kong data with between-class variance 25 and within-class variance 75, estimate the ICC, and verify the design effect of 5.75 and the effective sample size of about 70 for 400 students in classes of 20.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_1/prompts/prompts.md

# C4.1 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.1 (Do Stents Prevent Strokes? Reading a Randomised Trial Critically). The file 'data/synthetic.csv' (scoped: C4_1/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, enter the synthetic two-by-two table, compute the risk difference, relative risk, odds ratio, and a 95% confidence interval for the risk difference, and check that the printed values match the hand calculations before interpreting them in one full sentence.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_10/prompts/prompts.md

# C4.10 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.10 (Simpson's Paradox, Confounding, and Adjustment). The file 'data/synthetic.csv' (scoped: C4_10/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, reproduce the synthetic tutoring table, compute aggregate and within-subgroup rates, and fit a logistic regression with programme and difficulty to show how adjustment reverses the aggregate conclusion.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_11/prompts/prompts.md

# C4.11 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.11 (Disciplinary Cases: Statistics in Psychology Under Scrutiny). The file 'data/synthetic.csv' (scoped: C4_11/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, simulate 10,000 synthetic studies under a true null with 20 outcomes each, estimate the family-wise error rate, and compare it with the theoretical value before repeating the simulation with the per-test level divided by the number of tests.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_2/prompts/prompts.md

# C4.2 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.2 (Simulating a Malaria Vaccine Trial Before It Runs). The file 'data/synthetic.csv' (scoped: C4_2/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python with a fixed seed, simulate 10,000 synthetic trials with 100 children per arm and risks 0.30 and 0.18, plot the distribution of the risk difference, and report the simulated mean, standard deviation, and proportion of trials significant at the 5% level.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_3/prompts/prompts.md

# C4.3 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.3 (Waiting for Success: Geometric and Negative Binomial Models). The file 'data/synthetic.csv' (scoped: C4_3/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, simulate 20,000 geometric waiting times with $p=0.20$ and 20,000 negative binomial waiting times with $r=3$ and $p=0.20$, then compare the simulated means and standard deviations with the theoretical values.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_4/prompts/prompts.md

# C4.4 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.4 (Sampling Without Replacement and the Hypergeometric Model). The file 'data/synthetic.csv' (scoped: C4_4/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, compute the full hypergeometric probability distribution for the synthetic batch example, verify that the probabilities sum to one, and compare the exact variance with the binomial approximation.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_5/prompts/prompts.md

# C4.5 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.5 (Two Proportions: Special Topics and Traps). The file 'data/synthetic.csv' (scoped: C4_5/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, analyse the synthetic tutoring data with both pooled and unpooled standard errors, run an exact test on the synthetic pilot table, and apply the paired-proportions chi-square test to the synthetic paired counts, reporting each result with its method named.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_6/prompts/prompts.md

# C4.6 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.6 (Pooled Standard Deviation, ANOVA, and Diagnostics). The file 'data/synthetic.csv' (scoped: C4_6/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, fit the one-way ANOVA to a synthetic dataset matching the stated group sizes, means, and standard deviations, produce residual diagnostic plots, and compare the classical $F$ test with an unequal-variance alternative.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_7/prompts/prompts.md

# C4.7 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.7 (Regression in the Marketplace: Pricing a Kart Game). The file 'data/synthetic.csv' (scoped: C4_7/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, fit both the price and log-price regressions to a synthetic listing dataset, compare residual plots and $R^2$ values, and identify the listing with the largest influence on the coefficients.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_8/prompts/prompts.md

# C4.8 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.8 (Logistic Regression and Rsum Callback Audits). The file 'data/synthetic.csv' (scoped: C4_8/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, fit the logistic regression to the synthetic audit counts, verify the coefficient, standard error, and odds ratio against the hand calculations, and produce predicted probabilities for both groups.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/C4/C4_9/prompts/prompts.md

# C4.9 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C4.9 (Regression Cases: Possums, College Aid, and Elections). The file 'data/synthetic.csv' (scoped: C4_9/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Using R or Python, fit one synthetic regression for each case type, report slopes with confidence intervals and $R^2$ values, and write one sentence per case naming the strongest confounder that limits a causal reading.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E1/E1_1/prompts/prompts.md

# Topic E1.1 prompts (source only; students copy from the slides)

## weak_prompt

Did the new method work? Analyse the class gains file and tell me if
the improvement is significant.

## improved_prompt

I am a student checking my submitted E1.1 pre-check in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is class_gains_synthetic.csv with 200 rows,
one row per student. Columns: student_id (text ID), class_id (text,
C1 to C8), method (text: standard or new; the method was assigned to
whole classes, C1 to C4 standard and C5 to C8 new), and gain_marks
(numeric gain in marks). The value -999 in gain_marks means missing;
it is not a real gain. Question: how large is the difference in mean
gain between the new and standard methods, and how precise is it?
Please write R code (base R only) and Python code (pandas, numpy,
scipy) that first prints the number of rows, the number of classes
and the missing count, then computes the mean gain in each method
and the standard deviation of all analysed gains with its denominator
stated. Then compute the difference two ways and label them clearly:
(1) a Welch two-sample t test treating students as independent, and
(2) a Welch two-sample t test on the 8 class means, which respects
the class as the unit of assignment. State every default you rely
on, especially whether the t test pools the variances. There is no
randomness, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections. The
method was assigned to classes, so a scoped causal comparison for
classes like these is allowed, but do not generalise to all Hong
Kong classrooms: the classes were not randomly sampled.

## five_clause_contract

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## followup_prompts

1. Debugging: Here is the error message [paste it]. Explain the cause
and fix only that line, then rerun and show the row, class and
missing counts again before any test.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator and whether each
t test pools the variances or uses the Welch form.
3. Plot the 8 class means by method, one point per class, and mark
each method mean. Do not plot the 194 students as if they were
independent, and do not plot the -999 missing-value code as data.
Then rewrite your interpretation so it names the class as the unit,
states the missing count, and claims nothing about classrooms that
were not in the study.

## transfer_prompt

I am a student checking a new synthetic study in the debrief. Use
Copilot with my CUHK account and only the attached synthetic
teaching file. The file is ferry_delays_synthetic.csv with 240 rows,
one row per passenger. Columns: passenger_id (text ID), sailing_id
(text, F1 to F12), routine (text: current or new; the routine was
assigned to whole sailings, F1 to F6 current and F7 to F12 new), and
delay_min (numeric delay in minutes). The value -999 in delay_min
means missing; it is not a real delay. Question: how large is the
difference in mean delay between the new and current routines, and
how precise is it? Please write R code (base R only) and Python
code (pandas, numpy, scipy) that first prints the number of rows,
the number of sailings and the missing count, then computes the
mean delay under each routine and the standard deviation of all
analysed delays with its denominator stated. Then compute the
difference two ways and label them clearly: (1) a Welch two-sample
t test treating passengers as independent, and (2) a Welch
two-sample t test on the 12 sailing means, which respects the
sailing as the unit of assignment. State every default you rely on,
especially whether the t test pools the variances. There is no
randomness, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections. The
routine was assigned to sailings, so a scoped causal comparison for
sailings like these is allowed, but do not generalise to all ferry
services: the sailings were not randomly sampled.

## prompt_card

PROMPT CARD: checking a cluster-assigned comparison (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means [meaning],
never data. The treatment was assigned to [unit], [k] units in all.
Question and method: [difference in means], computed at the level
of the assigned unit by [named method, e.g. Welch t test on unit
means]; also show the naive observation-level version, labelled as
using the wrong unit.
Code: R ([packages]) and Python ([packages]); print rows, units and
missing counts first; state every default (sd denominator, pooled
or Welch t test).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: causal language only as far as the assignment licences it;
no generalisation beyond the units studied without random sampling.
Then append the five-clause contract, word for word.


---

## topics/E1/E1_10/prompts/commute_design_prompts.md

# Topic E1.10 prompts (source only; students copy from the PDF slides)

## Weak prompt (do not use)

```text
How many students should we survey for a commute study?
```

## Improved prompt

```text
I am a non-statistics major planning a synthetic teaching survey of student commute times. The file 'commute_strata_synthetic.csv' has 3 rows and 4 columns: 'stratum' (On campus, Nearby (Sha Tin), Far (other districts)), 'share' (population share, 0.25, 0.35, 0.40, summing to 1), 'mean_min' (stratum mean commute in minutes) and 'sd_min' (stratum SD in minutes); there are no missing-value codes. The total sample size is n = 400. Planning inputs: tutorial clusters of m = 20 with intracluster correlation rho = 0.05; margin 3 percentage points at 95 percent confidence for a proportion; population 12000; expected response rate 70 percent. My questions are: what is the share-weighted mean, what standard error does each design give, what is the design effect, and how many invitations must we send?
Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows, missing cells and the sum of the shares first; (2) prints the share-weighted mean, the within and between variance components, and the standard error under simple random sampling, proportional allocation and Neyman allocation, naming each method and checking that each allocation sums to 400; (3) also prints the unweighted mean under the rounded Neyman allocation and explains any gap; (4) prints the design effect and effective sample size; (5) prints the sample-size chain in order - ideal n, finite-population correction, design-effect inflation, non-response inflation - rounding UP at each step and ending with invitations needed. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not invent strata, costs or response rates, and make no causal claim. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```text
1. 'The intracluster correlation rho=0.05 is only a planning guess. Re-run the chain with rho=0.10 and show me how the invitations change.'
2. 'Explain each line, and tell me what ceiling, math.ceil and the allocation rounding do, and what would break if the shares did not sum to 1.'
3. 'Here is the error message I got: [paste it]. Explain it and give corrected code, showing what changed - and check whether my stratum shares or SDs were read in the wrong order.'
4. 'Produce a bar chart of the three standard errors and of the sample-size chain, in both R and Python so I can cross-check, and label every bar.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating that the strata are synthetic planning values and naming the assumed rho and response rate.'
```

## Method-transfer prompt

```text
I am a non-statistics major planning a synthetic teaching survey of library waiting times. The file 'transfer_library_strata_synthetic.csv' has 3 rows and 4 columns: 'stratum' (Undergraduate, Postgraduate, Staff), 'share' (population share, 0.50, 0.30, 0.20, summing to 1), 'mean_min' (stratum mean wait in minutes) and 'sd_min' (stratum SD in minutes); there are no missing-value codes. The total sample size is n = 300. Planning inputs: clusters of m = 15 with intracluster correlation rho = 0.04; margin 4 percentage points at 95 percent confidence for a proportion; population 8000; expected response rate 65 percent. My questions are: what is the share-weighted mean, what standard error does each design give, what is the design effect, and how many invitations must we send?
Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows, missing cells and the sum of the shares first; (2) prints the share-weighted mean, the within and between variance components, and the standard error under simple random sampling, proportional allocation and Neyman allocation, naming each method and checking that each allocation sums to 300; (3) also prints the unweighted mean under the rounded Neyman allocation and explains any gap; (4) prints the design effect and effective sample size; (5) prints the sample-size chain in order - ideal n, finite-population correction, design-effect inflation, non-response inflation - rounding UP at each step and ending with invitations needed. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not invent strata, costs or response rates. Follow the five-clause prompt contract pasted above.
```

## Prompt card

```text
I am a non-statistics major planning a synthetic teaching survey of [quantity and units]. The file '[file]' has [rows] rows and 4 columns: 'stratum' ([stratum names]), 'share' (population share, [shares], summing to 1), 'mean_min' (stratum mean in [units]) and 'sd_min' (stratum SD in [units]); missing codes are [codes/none]. The total sample size is n = [n]. Planning inputs: clusters of m = [m] with intracluster correlation rho = [rho]; margin [margin] percentage points at 95 percent confidence for a proportion; population [N]; expected response rate [rate] percent. My questions are: what is the share-weighted mean, what standard error does each design give, what is the design effect, and how many invitations must we send?
Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows, missing cells and the sum of the shares first; (2) prints the share-weighted mean, the within and between variance components, and the standard error under simple random sampling, proportional allocation and Neyman allocation, naming each method and checking that each allocation sums to [n]; (3) also prints the unweighted mean under the rounded Neyman allocation and explains any gap; (4) prints the design effect and effective sample size; (5) prints the sample-size chain in order - ideal n, finite-population correction, design-effect inflation, non-response inflation - rounding UP at each step and ending with invitations needed. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Do not invent strata, costs or response rates, and make no causal claim. Follow the five-clause prompt contract pasted above.
```


---

## topics/E1/E1_11/prompts/survey_weighting_prompts.md

# Topic E1.11 prompts (source only; students copy from slides)

## copy_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## copy_weak

```text
What percentage of students support the policy? Weight the survey and tell me if a majority support it.
```

## copy_improved

```text
I am a non-statistics major analysing a synthetic teaching dataset
from a campus survey about a study-space policy. The file
'survey_by_year_synthetic.csv' has 4 rows (one per year of study)
and 5 columns: 'year' (1 to 4), 'pop_share' (known population
share, proportions summing to 1), 'invited' (students invited),
'respondents' (students who replied) and 'support_respondents'
(proportion of respondents who support the policy); there are no
missing-value codes. Nobody was assigned anything: students chose
whether to reply. My question is: what percentage of all students
support the policy, after correcting for non-response by year?
Please write R code (base R) and Python code (standard library)
that: (1) prints the number of rows, total invited, total
respondents and missing cells first; (2) prints the response rate
and post-stratification weight for each year; (3) prints the
unweighted and post-stratified support; (4) prints the Kish design
effect, effective sample size and a Wald normal-approximation 95
percent margin in percentage points, naming the method; (5) prints
a sensitivity analysis in which non-respondents within each year
support the policy 5, 10 and 15 percentage points less than
respondents in that year. Do not invent invited counts or response
rates. There is no randomness, so no seed is needed. Present
computed results, interpretation and assumptions in separate
sections, use no causal language, and state the within-year
representativeness assumption explicitly. Follow the five-clause
prompt contract pasted above.
```

## copy_followups

```text
1. 'Trim the weights at 1.20 and recompute the weighted support,
   stating how you renormalise. How much does the answer move, and
   what bias-variance trade does the cap make?'
2. 'Explain each line of this code, and tell me what every default
   does - especially R weighted.mean, which renormalises the
   weights for me, versus a hand-written weighted sum in Python,
   which does not.'
3. 'Rewrite your interpretation in one sentence that a sceptical
   reader would accept, keeping the response rates, the effective
   sample size and the sensitivity range, and refusing any claim
   that a majority is established.'
```

## copy_transfer

```text
I am a non-statistics major analysing a synthetic teaching dataset
from a library-opening-hours survey. The file
'transfer_library_survey_synthetic.csv' has 3 rows (one per
faculty) and 5 columns: 'faculty' (Arts, Science, Business),
'pop_share' (known population share), 'invited', 'respondents'
and 'support_respondents' (proportion of respondents in favour);
there are no missing-value codes. Nobody was assigned anything.
My question is: what percentage of all students are in favour,
after correcting for non-response by faculty?
Please write R code (base R) and Python code (standard library)
that: (1) prints rows, total invited, total respondents and
missing cells first; (2) prints each faculty response rate and
post-stratification weight; (3) prints unweighted and
post-stratified support, the Kish design effect, effective sample
size and a Wald normal-approximation 95 percent margin, naming
the method; (4) prints the sensitivity value if non-respondents
within each faculty are 10 percentage points less supportive.
Name one default or assumption difference between R and Python.
There is no randomness, so no seed is needed. Keep results,
interpretation and assumptions separate, use no causal language,
and finish with a one-sentence C.R.O.S.S. audit. Follow the
five-clause prompt contract pasted above.
```

## copy_card

```text
I am a non-statistics major analysing a synthetic teaching dataset
from a survey on [context]. The file '[file]' has [rows] rows (one
per [grouping variable]) and columns '[group]', 'pop_share' (known
population share), 'invited', 'respondents' and
'support_respondents' (proportion of respondents in favour);
missing codes are [codes/none]. Nobody was assigned anything:
people chose whether to reply. My question is: what percentage
of the whole population is in favour, after correcting for
non-response by [grouping variable]?
Please write R code (base R) and Python code (standard library)
that: (1) prints rows, total invited, total respondents and
missing cells first; (2) prints each group response rate and
post-stratification weight; (3) prints unweighted and
post-stratified support, the Kish design effect, effective sample
size and a Wald normal-approximation 95 percent margin, naming
the method; (4) prints a sensitivity analysis for stated gaps
between respondents and non-respondents within each group. Do not
invent invited counts or response rates. State whether randomness
is used, and set a seed if it is; otherwise say none is needed.
Keep results, interpretation and assumptions separate, use no
causal language, and state the within-group representativeness
assumption. Follow the five-clause prompt contract pasted above.
```


---

## topics/E1/E1_12/prompts/rank_tests_prompts.md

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


---

## topics/E1/E1_13/prompts/protocol_prompts.md

# Topic E1.13 prompts (source only; students copy from the PDF appendix)

Paste the five-clause prompt contract (Topic 1.4) before the improved prompt, transfer prompt and prompt card. Synthetic or approved open data only.

## Prompt block 1

```text
I am a non-statistics major planning a synthetic teaching study: a randomised study-app trial with quiz score as the primary outcome and nine secondary outcomes (ten outcomes tested in total). No data have been collected and there are no results yet. The planning inputs, in 'protocol_inputs_synthetic.csv', are: a difference of 5 marks worth detecting, a standard deviation of 10 marks in each arm, equal group sizes, and a two-sided level of 0.05. Please critique and draft a pre-registration protocol for this study. Do not invent any results, data, thresholds, institutional rules or journal requirements; label anything you propose as PROPOSED.
```

## Prompt block 2

```text
Your draft must: (1) name the primary outcome and list the secondary outcomes as exploratory unless a multiplicity adjustment is pre-specified; (2) name the primary analysis and the intention-to-treat rule, with any per-protocol analysis labelled as a sensitivity analysis; (3) show the sample-size formula and code for every number; (4) include a deviations log with columns for when the deviation was found, what changed, the action taken and how it will be reported; (5) write R code (base R) and Python code (numpy, scipy) simulating selective reporting among 10 independent null outcomes and power at the planned sample size, with seed 20261210 stated, printing the primary-only, any-of-10 and Bonferroni rejection rates and the simulated power with its Monte Carlo standard error. Present the protocol, interpretation and assumptions in separate sections, use no causal language beyond random assignment, and follow the five-clause prompt contract pasted above.
```

## Prompt block 3

```text
I am a non-statistics major planning a synthetic teaching study: a randomised [context] trial with [primary outcome] as the primary outcome and [number] secondary outcomes ([total] outcomes tested in total). No data have been collected and there are no results yet. The planning inputs, in '[file]', are: a difference of [difference] [units] worth detecting, a standard deviation of [sd] [units] in each arm, equal group sizes, and a two-sided level of 0.05. Please critique and draft a pre-registration protocol for this study. Do not invent any results, data, thresholds, institutional rules or journal requirements; label anything you propose as PROPOSED.
```

## Prompt block 4

```text
Your draft must: (1) name the primary outcome and list the secondary outcomes as exploratory unless a multiplicity adjustment is pre-specified; (2) name the primary analysis and the intention-to-treat rule, with any per-protocol analysis labelled as a sensitivity analysis; (3) show the sample-size formula and code for every number; (4) include a deviations log with columns for when the deviation was found, what changed, the action taken and how it will be reported; (5) write R code (base R) and Python code (numpy, scipy) simulating selective reporting among the stated number of independent null outcomes and power at the planned sample size, with a stated seed, printing the primary-only, any-of-k and Bonferroni rejection rates and the simulated power with its Monte Carlo standard error. Present the protocol, interpretation and assumptions in separate sections, use no causal language beyond random assignment, and follow the five-clause prompt contract pasted above.
```

## Prompt block 5

```text
Write me a pre-registration for my study-app trial and tell me the sample size. The app opens result looks great, so make that the headline outcome.
```

## Prompt block 6

```text
1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my outcome count or my seed changed.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the random number generator and the critical value.'
3. 'Check the assumptions: the simulation assumes independent outcomes. What happens to the any-of-10 rate if the outcomes are positively correlated, and what sensitivity simulation should I also report? Keep the seed stated.'
4. 'Recompute the family-wise error rate, the Bonferroni adjusted p-value and the sample size from the formulas alone, and place them beside the simulated values.'
5. 'Read my draft protocol and list every decision that is still unspecified, every number without code or a formula, and every place where a secondary outcome could be promoted after the results. Label each suggested fix PROPOSED.'
6. 'Rewrite the protocol summary in one sentence that a sceptical reader would accept, naming the primary outcome, the analysis rule and the deviations log.'
```

## Prompt block 7

```text
I am a non-statistics major planning a synthetic teaching study with 6 outcomes tested in total, a best secondary outcome p-value of 0.02, and planning inputs in 'transfer_protocol_inputs_synthetic.csv': a difference of 4 marks worth detecting, a standard deviation of 10 marks in each arm, equal group sizes, and a two-sided level of 0.05. No data have been collected and there are no results yet. Please critique and draft a pre-registration protocol. Do not invent any results, data, thresholds, institutional rules or journal requirements; label anything you propose as PROPOSED.
```

## Prompt block 8

```text
Your draft must name the primary outcome, list secondary outcomes as exploratory unless a multiplicity adjustment is pre-specified, name the primary analysis and intention-to-treat rule, show the sample-size formula and code for every number, and include a deviations log. Also write R code (base R) and Python code (numpy, scipy), with seed 20261210 stated, that prints the family-wise error rate for 6 outcomes, the Bonferroni adjusted p-value, the sample size per group, and simulated any-of-6 and power rates over 20000 trials with Monte Carlo standard errors, naming one default that differs between R and Python. Present the protocol, interpretation and assumptions separately, finish with a one-sentence C.R.O.S.S. audit, use no causal language beyond random assignment, and follow the five-clause prompt contract pasted above.
```


---

## topics/E1/E1_14/prompts/design_lab_prompts.md

# Topic E1.14 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract (Topic 1.4); synthetic or approved open data only.

## Weak prompt (do not use)

Design a survey about study habits and well-being for CUHK students. Make a questionnaire, tell me who to ask, and split them into two groups for a reminder message. Make it representative and reliable.

## Improved prompt part 1

I am a student designing a synthetic teaching study of CUHK students' study habits and well-being; no real students will be surveyed. The file 'strata_frame_synthetic.csv' has 4 rows and 4 columns: 'faculty' (Arts, Business, Engineering or Science), 'population_Nh' (300, 360, 240, 300; total 1200), 'sampled_nh' (the sample I will draw from each faculty) and 'respondents' (how many later reply); there are no missing-value codes. The file 'pilot_items_synthetic.csv' has 40 rows and 6 columns: 'respondent_id' (1 to 40) and 'q1' to 'q5', five questionnaire items each scored 1 to 5, where 5 means strongly agree; there are no missing-value codes.

## Improved prompt part 2

Please draft three components and show your working for each. (1) Questionnaire: propose 5 neutral items, one idea per item, no leading words, and state what construct each item measures and one validity threat. (2) Sampling plan: use stratified random sampling with proportional allocation for a total sample of 240, show the formula and the allocation for each faculty, and state the population the sample can speak for. (3) Randomisation: assign sampled students to arm A (reminder message) or arm B (no reminder) in blocks of 4 within each faculty, with 2 of each arm per block in random order, and explain allocation concealment.

## Improved prompt part 3

Then write R code (base R) and Python code (numpy, pandas) that: (1) prints row counts and missing cells for both files first; (2) recomputes the allocation, response rates and non-response weights by faculty; (3) computes Cronbach's alpha for q1 to q5, both raw and standardised, naming the formula and its assumptions; (4) generates the block randomisation with seed 20261210 and prints balance checks (assignments per arm, every block 2 and 2) plus the first 12 assignments. Present computed results, interpretation and assumptions in separate sections. Do not use causal language for survey associations, and do not generalise beyond this synthetic frame. Follow the five-clause prompt contract pasted above.

## Audit prompt

Here is a draft study design: [paste the draft]. Audit it against this brief: population 1200 students in faculties of 300, 360, 240 and 300; stratified sample of 240; 5 neutral questionnaire items; block randomisation in blocks of 4 within faculty. For each of the questionnaire, the sampling plan and the randomisation, name any fault, quote the exact words that cause it, and give a corrected version. Recompute every number with code or a formula, and say if you did not execute code. Separate faults, corrections and assumptions, and end with three checks I should run myself. Follow the five-clause prompt contract pasted above.

## Prompt card part 1

I am designing a synthetic teaching study of [population and topic]; no real people will be surveyed. The file '[frame file]' has [rows] rows and [columns] columns: '[stratum]' ([strata]), '[population column]' ([stratum sizes; total]) and '[respondents column]' (how many later reply); missing codes are [codes/none]. The file '[pilot file]' has [rows] rows: '[id]' ([range]) and '[items]', [k] questionnaire items each scored [scale]; missing codes are [codes/none].

## Prompt card part 2

Please draft three components, showing your working. (1) Questionnaire: [k] neutral items, one idea each, no leading words, with the construct and one validity threat per item. (2) Sampling plan: stratified random sampling, proportional allocation, total sample [n], with formula, allocation per stratum, and the population it can speak for. (3) Randomisation: blocks of [block size] within each stratum, half to each arm in random order, allocation concealment explained. Then write R code (base R) and Python code (numpy, pandas) that prints row counts and missing cells first, recomputes allocation, response rates and weights, computes Cronbach's alpha raw and standardised with formulas and assumptions named, and generates the randomisation with seed [seed] plus balance checks. Separate results, interpretation and assumptions. No causal language for survey associations; do not generalise beyond the frame. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. 'Recompute alpha with each item deleted in turn, and tell me which item the scale can least afford to lose.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the variance divisor ddof and how the seed is set in each language.'
3. 'Regenerate the randomisation with seed 714 instead, and print the same balance checks.'
4. 'What if Science had responded at only 40 percent? Recompute its weight and say what happens to the precision of weighted estimates.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating the frame, the response rate and what the weights can and cannot correct.'

## Method-transfer prompt part 1

I am designing a synthetic teaching survey of hostel residents' sleep; no real residents will be surveyed. The population is 800 residents in three blocks of 200, 300 and 300. The file 'transfer_hostel_pilot_synthetic.csv' has 30 rows and 5 columns: 'respondent_id' (1 to 30) and 's1' to 's4', four questionnaire items each scored 1 to 5, where 5 means strongly agree; there are no missing-value codes. My question is: what proportional allocation, reliability and randomisation should this design use?

## Method-transfer prompt part 2

Please write R code (base R) and Python code (numpy, pandas) that: (1) prints row counts and missing cells first; (2) computes the proportional allocation for a total sample of 160 across blocks of 200, 300 and 300, showing the formula; (3) computes Cronbach's alpha for s1 to s4, raw and standardised, with the mean inter-item correlation; (4) generates block randomisation in blocks of 4 within each block of residents, half to each arm, with a seed you state, and prints balance checks. Name one default that differs between R and Python. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not generalise beyond this synthetic frame. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_15/prompts/classes_prompts.md

# Topic E1.15 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account); synthetic or approved open data only.
Paste the five-clause contract first, then the improved prompt.

## Weak prompt (do not use)

Analyse this data and tell me if the new teaching method works. Give me the p-value and say whether schools should adopt it.

## Five-clause contract (Topic 1.4, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a student auditing an AI claim about a synthetic teaching dataset. The file 'students_synthetic.csv' (scoped: E1_15/students_synthetic.csv) has 40 rows and 4 columns: 'student_id' (1 to 40), 'class_id' (T1, T2, C1 or C2), 'arm' (new or control) and 'score' (test score in marks, no missing-value codes). Whole classes were randomly assigned: 2 classes to the new method and 2 classes to control, with 10 students tested in each class. My question is: how large is the difference in mean score (new minus control), analysed at the level of the randomised unit?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells and number of classes first; (2) aggregates to the 4 class means and prints them; (3) compares the 2 treated class means with the 2 control class means using a pooled-variance two-sample t test and 95 percent confidence interval, and also prints the Welch version, naming which one each language uses by default; (4) enumerates all 6 assignments of 2 of the 4 classes and prints the two-sided randomisation p-value; (5) prints the design effect and effective sample size for hypothesised intraclass correlations 0, 0.10, 0.25 and 0.50 with class size 10. Also show, clearly labelled as the wrong unit, the pooled t test on the 40 student rows. There is no randomness, so no seed is needed; say so. State the assumptions of each method and check what can be checked. Present computed results, interpretation and assumptions in separate sections. The data are synthetic and only 4 classes were randomised, so make no adoption recommendation and no claim about real schools. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my arm labels or the subtraction order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R var.equal, scipy equal_var, and the standard deviation divisor ddof.'
3. 'Check the assumptions: there are only 2 class means in each arm. What must be true for the pooled t test on class means to be trustworthy, and what does the randomisation test assume instead?'
4. 'Produce a bar chart of the 4 class means with the arm means marked, and a plot of effective sample size against hypothesised intraclass correlation, in both R and Python so I can cross-check.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating how many classes were randomised, the difference in marks, and the uncertainty rather than only the point estimate.'

## Method-transfer prompt (reading centres; copy both parts, in order)

I am a student auditing a synthetic teaching dataset from a randomised trial of a reading programme. The file 'transfer_centres_synthetic.csv' has 6 rows and 4 columns: 'centre_id' (R1 to R6), 'arm' (new or control), 'n_students' (12 in every centre) and 'mean_gain' (mean reading gain in points). Whole centres were randomly assigned: 3 centres to the new programme and 3 centres to control. My question is: how large is the difference in mean gain (new minus control), analysed at the level of the randomised unit?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells and centres per arm first; (2) prints the centre means by arm; (3) compares the 3 treated centre means with the 3 control centre means using a pooled-variance two-sample t test and 95 percent confidence interval, and also prints the Welch version, naming one default that differs between the two languages; (4) enumerates all 20 assignments of 3 of the 6 centres and prints the two-sided randomisation p-value and the smallest p-value this design could produce. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and make no claim about real centres because the data are synthetic. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a student auditing a synthetic teaching dataset from a cluster-randomised study of [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]', '[cluster_id]' ([cluster labels]), '[arm]' ([treatment] or [control]) and '[response]' ([definition and units]); missing codes are [codes/none]. Whole clusters were randomly assigned: [k] clusters to [treatment] and [k] clusters to [control], with [m] individuals measured in each cluster. My question is: how large is the difference in mean [response] ([treatment] minus [control]), analysed at the level of the randomised unit?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells and number of clusters first; (2) aggregates to the cluster means and prints them; (3) compares the cluster means with a pooled-variance two-sample t test and 95 percent confidence interval, and also prints the Welch version, naming which one each language uses by default; (4) enumerates all assignments of clusters to arms and prints the two-sided randomisation p-value and the smallest p-value this design could produce. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, and do not generalise beyond the clusters randomised. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_16/prompts/prompts.md

# E1.16 prompts (source only; students copy from the slides)

## weak_prompt

```text
Here are some classroom scores. Write my memo and
tell me if the programme works.
```

## improved_prompt

```text
You are my statistics checking assistant in Copilot
(CUHK account). Use only the two attached synthetic
files; do not add any other data or sources.
File 1: classrooms_synthetic.csv, 4 rows, one row
per classroom. Columns: classroom (text label),
arm (programme or control), class_mean (marks),
n_students (count). No missing-value codes.
File 2: gain_summary_synthetic.csv (scoped: E1_16/gain_summary_synthetic.csv), 1 row. Columns:
starters, completers, mean_gain and sd_gain in
marks out of 10, and max_marks. No missing codes.
Question: audit the claim "the programme clearly
works, roll it out" and check the post-check gain.
Method: analyse class means, because classrooms
were assigned. Report a pooled two-sample t test
and a Welch two-sample t test on the 2 versus 2
class means, an exact randomisation test over all
assignments, and a one-sample t interval for the
mean gain from the summary row. Also recompute
the five item checks I list after this prompt.
Write runnable code in R (base R only) and in
Python (pandas, numpy, scipy), naming every
package. Print row counts and missing counts
first. There is no randomness, so no seed is
needed; say so. State each default you rely on,
including the t test variance option and the
standard deviation denominator. Check the unit
of assignment before interpreting anything.
Report computed results, interpretation and
assumptions in separate sections. Use no causal
verb beyond what classroom assignment supports,
and make no rollout recommendation. Draft the
five memo lines (Measured, Missing, Comparison,
Supported, Not supported) from the file only.
Then append and follow the five-clause contract
from Topic 1.9, pasted after this prompt.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts

```text
Follow-up 1 (debug the unit): Your output used 40
pupils as independent. Redo every test using the
4 class means only, and show what changed and why.
Follow-up 2 (explain a default): State whether
your t test pooled the variances or used Welch,
what your software does by default, and rerun it
the other way so I can compare the two answers.
Follow-up 3 (assumptions and scope): List what
the pooled t test assumes with only 2 class means
per arm, what the exact randomisation test does
not assume, and rewrite the Supported line so it
stays inside these synthetic classrooms.
```

## transfer_prompt

```text
You are my statistics checking assistant in Copilot
(CUHK account). Use only the attached synthetic
file transfer_classrooms_synthetic.csv; do not add
any other data or sources. The file has 6 rows,
one row per classroom. Columns: classroom (text
label), arm (programme or control), class_mean
(marks), n_students (count). No missing codes.
Question: audit a claim that this programme works.
Method: analyse class means, because classrooms
were assigned. Report a pooled two-sample t test
and a Welch two-sample t test on the 3 versus 3
class means, and an exact randomisation test over
all assignments of 3 classrooms to programme.
Write runnable code in R (base R only) and in
Python (pandas, numpy, scipy), naming every
package. Print row counts and missing counts
first. There is no randomness, so no seed is
needed; say so. State each default you rely on,
including the t test variance option and the
standard deviation denominator, and explain any
place where the R and Python defaults differ.
Report computed results, interpretation and
assumptions in separate sections. Use no causal
verb beyond what classroom assignment supports,
and make no rollout recommendation.
Then append and follow the five-clause contract
from Topic 1.9, pasted after this prompt.
```

## prompt_card

```text
Prompt card: audit a clustered claim, check a gain
1. Name the file, rows, columns, units and any
missing-value codes; synthetic or approved data
only, in Copilot with your CUHK account.
2. State the assignment unit and analyse at that
unit; ask for pooled and Welch t tests plus an
exact randomisation test when assignments are few.
3. Ask for runnable R and Python code with named
packages, counts and missing values printed
first, and every default declared.
4. No randomness means no seed is needed; if
anything is simulated, demand a stated seed.
5. Separate results, interpretation, assumptions.
No causal verb beyond the design; no rollout.
6. Append the five-clause contract from Topic 1.4
and finish with a one-sentence C.R.O.S.S. audit.
```


---

## topics/E1/E1_2/prompts/drink_trial_prompts.md

# Topic E1.2 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Does the drink work? Analyse this data and tell me if it is significant.

## Improved prompt (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised drink trial. The file 'drink_trial_synthetic.csv' has 40 rows and 3 columns: 'runner_id' (1 to 40), 'group' (drink or placebo, 20 runners each) and 'improvement' (baseline time minus retest time, in seconds, so positive means faster); there are no missing-value codes. Runners were randomly assigned, training was identical, and the retest was double-blind. My question is: how much more did the drink group improve than the placebo group on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, group sizes and missing cells first; (2) prints n, mean, SD and median of improvement by group; (3) estimates the difference in means (drink minus placebo) with a Welch two-sample t 95 percent confidence interval and test, naming the method and stating its assumptions; (4) also prints the pooled-variance version so I can see the default difference. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to the drink among volunteers like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my group labels or the subtraction order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R var.equal, scipy equal_var, and the SD divisor ddof.'
3. 'Check the assumptions: the group sizes are only 20 and there are extreme values such as 105 and 95 seconds. Is the Welch interval trustworthy, and what sensitivity check should I also report? Set and state a seed if the check uses randomness.'
4. 'Produce a strip plot and histograms of improvement by group, in both R and Python so I can cross-check, and mark the group means.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating who was studied, what was randomised, and the interval rather than only the point estimate.'

## Method-transfer prompt (nap trial; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised nap trial. The file 'transfer_nap_trial_synthetic.csv' has 36 rows and 3 columns: 'student_id' (1 to 36), 'group' (nap or control, 18 students each) and 'improvement_ms' (reaction-time improvement in milliseconds, so positive means faster); there are no missing-value codes. Students were randomly assigned to a 20-minute nap or to quiet rest before the test. My question is: how much more did the nap group improve than the control group on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, group sizes and missing cells first; (2) prints n, mean, SD and median of improvement_ms by group; (3) estimates the difference in means (nap minus control) with a Welch two-sample t 95 percent confidence interval and test, naming the method and stating its assumptions, and names one default that differs between R and Python; (4) also prints the pooled-variance version. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment to the nap among students like these. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised experiment on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([treatment] or [control], [n] units each) and '[response]' ([definition and units], so positive means [direction]); missing codes are [codes/none]. Units were randomly assigned, [controlling steps], and [blinding steps]. My question is: how much more did the [treatment] group change than the [control] group on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, group sizes and missing cells first; (2) prints n, mean, SD and median of the response by group; (3) estimates the difference in means ([treatment] minus [control]) with a Welch two-sample t 95 percent confidence interval and test, naming the method and stating its assumptions; (4) also prints the pooled-variance version so I can see the default difference. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to the treatment among units like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_3/prompts/randomisation_prompts.md

# Topic E1.3 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Randomly assign my 40 runners to drink or placebo, and tell me if the new teaching method works significantly with 200 students.

## Improved prompt A: allocation (copy both parts, in order, as one prompt)

I am a non-statistics major planning a synthetic teaching trial. The file 'runners_baseline_synthetic.csv' has 40 rows and 2 columns: 'runner_id' (1 to 40) and 'baseline_s' (baseline time-trial time in seconds, so lower means faster); there are no missing-value codes. My question is: how do I allocate exactly 20 runners to the drink and 20 to the placebo, first by complete randomisation and then blocked on baseline speed?

Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows and missing cells first, then the baseline mean and SD; (2) sets and states the seed 2026, because allocation uses randomness, and assigns exactly 20 runners to the drink by complete randomisation, printing the sorted drink IDs, the count, and the baseline mean difference (drink minus placebo, in seconds); (3) repeats the allocation blocked on baseline speed, with the fastest 20 and slowest 20 runners as blocks and exactly 10 drink assignments in each block, printing the sorted IDs and the counts per block. Present computed results, interpretation and assumptions in separate sections. Make no causal claim from the allocation alone. Follow the five-clause prompt contract pasted above.

## Improved prompt B: clustered analysis (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a classroom trial. The file 'classroom_gain_synthetic.csv' has 200 rows and 4 columns: 'class_id' (C1 to C8), 'method' (new_method or usual, assigned by class, 4 classes and 100 students each), 'student_id' (1 to 25 within each class) and 'gain_points' (score gain in points, so higher means more improvement); there are no missing-value codes. My question is: how much more did the new-method classes gain than the usual classes, respecting the class as the unit of assignment?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, students and classes per method first; (2) prints the naive student-level Welch two-sample t 95 percent confidence interval and test, labelled as naive because it treats 200 students as independent; (3) prints the 8 class means and the class-level Welch two-sample t 95 percent confidence interval and test on the 4 versus 4 class means (new_method minus usual), naming the method and stating its assumptions; (4) in R also fits lm on the class means and states which method level is the reference. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment of classes like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'The R and Python drink lists differ even though both use seed 2026. Explain why, and show me the checks that prove both allocations are still valid complete randomisations of exactly 20 runners.'
2. 'Explain each line of this code, and tell me what every default does - especially R sample and t.test var.equal, Python random shuffle and scipy equal_var, the lm reference level, and the SD divisor ddof.'
3. 'Estimate the intraclass correlation and design effect from the classroom data, state the formula and its assumptions, and compare the effective sample size with 200. There is no randomness, so state that no seed is needed.'
4. 'Produce a plot of every student gain by class with the class means marked, in both R and Python so I can cross-check, and keep the classes in assignment order.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating how many classes were assigned, what was randomised, and the class-level interval rather than the naive p-value.'

## Method-transfer prompt (wetland plots; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a wetland trial. The file 'transfer_wetland_synthetic.csv' has 240 rows and 4 columns: 'plot_id' (P1 to P12), 'treatment' (treated or control, assigned by plot, 6 plots and 120 plants each), 'plant_id' (1 to 20 within each plot) and 'growth_mm' (plant growth in millimetres, so higher means more growth); there are no missing-value codes. My question is: how much more did the treated plots grow than the control plots, respecting the plot as the unit of assignment?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, plants and plots per treatment first; (2) prints the naive plant-level Welch two-sample t 95 percent confidence interval and test, labelled as naive; (3) prints the 12 plot means and the plot-level Welch two-sample t 95 percent confidence interval and test on the 6 versus 6 plot means (treated minus control), naming the method, stating its assumptions, and naming one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment of plots like these. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major working with a synthetic teaching dataset on [context]. The file '[file]' has [rows] rows and [columns] columns: '[unit id]' ([range]), '[group]' ([treatment] or [control], assigned by [unit], [units] units and [measurements] measurements each) and '[response]' ([definition and units], so higher means [direction]); missing codes are [codes/none]. My question is: [allocation question, or effect question respecting the unit of assignment]?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, units and measurements per group first; (2) for an allocation, sets and states a seed because randomness is used, assigns exactly [n] units to each arm (within each block, if blocked), and prints the sorted IDs and counts; (3) for an analysis, prints any naive measurement-level Welch interval labelled as naive, then the unit means and the unit-level Welch two-sample t 95 percent confidence interval and test ([treatment] minus [control]), naming the method and stating its assumptions, and states that no seed is needed if there is no randomness. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment of units like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_4/prompts/revision_trial_prompts.md

# Topic E1.4 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Five-clause contract (Topic 1.4, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Does revision format matter? Analyse this data and tell me which format is best.

## Improved prompt 1: block ANOVA (copy all three parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised block revision trial. The file 'revision_trial_synthetic.csv' has 24 rows and 4 columns: 'student_id' (1 to 24), 'block' (baseline band 1 to 4, weakest to strongest pre-test), 'format' (worked, peer or ai_prompt) and 'score' (final score in marks out of 100); there are no missing-value codes. Two students in each block were randomised to each format, so the design is a randomised block design with 4 blocks, 3 formats and 2 students per cell. My question is: does revision format matter once the baseline bands are accounted for?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and the block-by-format cell counts first; (2) prints n, mean and SD of score by format, stating the SD divisor; (3) fits the additive model score explained by block plus format and prints the ANOVA table with df, sums of squares, mean squares, F statistics and p-values, naming the sums-of-squares type and term order, plus the MSE and the error df and how that df is computed; (4) refits with the term order swapped and with blocks dropped, labelling the dropped-block fit as the wrong analysis for this design, so I can see the fingerprint; (5) checks residuals with a Shapiro-Wilk test and reports the cell SDs. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for the randomised format comparison within baseline bands; do not generalise beyond students like these. Follow the five-clause prompt contract pasted above.

## Improved prompt 2: planned contrasts (copy all three parts, in order, as one prompt)

I am continuing the same synthetic randomised block revision trial (24 students, 4 baseline blocks, formats worked, peer and ai_prompt, score in marks out of 100, no missing values, file 'revision_trial_synthetic.csv'). Before seeing the data we planned two contrasts, with coefficients matched to formats by name, never by position: contrast 1 is ai_prompt minus the average of worked and peer, and contrast 2 is peer minus worked. My question is: what are these two planned comparisons, and how precise is each one?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and cell counts first; (2) refits the additive block plus format model and prints the MSE and error df; (3) estimates both planned contrasts with standard errors from the pooled MSE, t statistics on the error df, two-sided p-values and 95 percent confidence intervals, naming that method; (4) checks that the contrast coefficients sum to zero and that the two contrasts are orthogonal at equal group sizes; (5) also prints the model coefficients under treatment coding and under sum coding, naming the reference level each time, so I can see the coding default. There is no randomness, so no seed is needed. State the per-comparison error rate, and also give the Bonferroni-adjusted interval if I claim both effects jointly; do not claim planning removes multiplicity. Present computed results, interpretation and assumptions in separate sections, with causal language only for the randomised format comparison within baseline bands. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my format labels are matched to the contrast coefficients by name rather than by alphabetical position.'
2. 'Explain each line of this code, and tell me what every default does: R aov term order and treatment contrasts, statsmodels anova_lm typ, patsy reference level, and the SD divisor ddof.'
3. 'Check the assumptions: each cell has only 2 students. What can residual checks and cell SDs actually tell us here, and what would an interaction between block and format do to the additive model? Set and state a seed if any check uses randomness.'
4. 'My output shows error df 21, not 18. Explain exactly which model was fitted, what happened to the block variation, and why the format conclusion changed.'
5. 'Rewrite your interpretation in two sentences a sceptical reader would accept, one per planned contrast, stating the error-rate choice and the interval rather than only the p-value.'

## Method-transfer prompt (field trial; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised block field trial. The file 'transfer_field_trial_synthetic.csv' has 30 rows and 4 columns: 'plot_id' (1 to 30), 'block' (soil-moisture band 1 to 5), 'regime' (control, standard or enhanced fertiliser) and 'yield_kg' (yield in kilograms); there are no missing-value codes. Two plots in each block were randomised to each regime. My planned contrasts, matched by name, are enhanced minus the average of control and standard, and standard minus control. My question is: does fertiliser regime matter once soil-moisture bands are accounted for, and what are the two planned comparisons?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and block-by-regime cell counts first; (2) fits the additive block plus regime model and prints the ANOVA table with df, sums of squares, mean squares, F statistics and p-values, naming the sums-of-squares type, plus the MSE and error df; (3) estimates both planned contrasts with pooled-MSE standard errors, t statistics, p-values and 95 percent confidence intervals, naming that method and one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for the randomised regime comparison within moisture bands. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised block experiment on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[block]' ([block definition and levels]), '[treatment]' ([levels]) and '[response]' ([units]); missing codes are [codes/none]. Units were randomised to treatments within each block, with [replicates] units per cell. My planned contrasts, matched to treatments by name, are [contrast 1] and [contrast 2]. My question is: does [treatment] matter once [block] is accounted for, and what are the planned comparisons?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and cell counts first; (2) fits the additive block plus treatment model and prints the ANOVA table with df, sums of squares, mean squares, F statistics and p-values, naming the sums-of-squares type and term order, plus the MSE and error df and how that df is computed; (3) estimates my planned contrasts with pooled-MSE standard errors, t statistics, p-values and 95 percent confidence intervals, naming that method; (4) checks residuals and states the assumptions. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, state the error-rate choice that matches my claim, and allow causal language only for the randomised treatment comparison within blocks. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_5/prompts/factorial_prompts.md

# Topic E1.5 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Which revision format is better? Analyse this data and tell me if it is significant.

## Improved prompt (copy all parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised factorial study. The file 'factorial_revision_synthetic.csv' has 40 rows and 4 columns: 'student_id' (1 to 40), 'format' (worked or practice), 'feedback' (delayed or immediate) and 'score' (test score in marks out of 100); there are 10 students in each of the four cells and no missing-value codes. Students were randomly assigned to one cell. My question is: does the effect of feedback timing depend on the revision format, and which combination should we recommend?

Please write R code (base R only) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, the four cell sizes and missing cells first; (2) prints the cell means and cell SDs as a fingerprint; (3) fits score ~ format * feedback with worked and delayed as the reference levels, keeping the interaction term, and reports the ANOVA table naming the sums-of-squares type, plus F tests on 1 and 36 degrees of freedom; (4) reports the marginal means, the simple effects of feedback within each format and the interaction contrast, each with a pooled-MSE t 95 percent confidence interval; (5) also prints the coefficients under the default alphabetical reference levels so I can see the coding difference, and checks whether reversing the term order changes the Type I sums of squares. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to a format-feedback combination among students like these; do not recommend one format for all students if the interaction is present. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my reference levels or factor order changed the coefficients or the sums of squares.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the reference levels, the treatment coding, and the sums-of-squares type in anova and anova_lm.'
3. 'Check the assumptions: there are only 10 students per cell. Are independence, near-normal residuals and equal cell variances plausible, what plots or checks should I report, and would dropping the interaction term ever be justified here?'
4. 'Produce an interaction plot of the cell means and a plot of the simple effects with their intervals, in both R and Python so I can cross-check, and label every cell mean.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating who was studied, what was randomised, and the simple effects rather than only a main effect.'

## Method-transfer prompt (tutorial study; copy all parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised factorial study. The file 'transfer_tutorial_synthetic.csv' has 32 rows and 4 columns: 'student_id' (1 to 32), 'mode' (inperson or online), 'reminder' (none or sms) and 'quiz' (quiz score in marks out of 100); there are 8 students in each of the four cells and no missing-value codes. Students were randomly assigned to one cell. My question is: does the effect of an SMS reminder depend on the tutorial mode, and which combination should we recommend?

Please write R code (base R only) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, the four cell sizes and missing cells first; (2) prints the cell means and cell SDs; (3) fits quiz ~ mode * reminder with inperson and none as the reference levels, keeping the interaction term, and reports the ANOVA table naming the sums-of-squares type, plus F tests on 1 and 28 degrees of freedom; (4) reports the marginal means, the simple effects of the reminder within each mode and the interaction contrast, each with a pooled-MSE t 95 percent confidence interval, and names one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment to a mode-reminder combination among students like these; do not recommend one mode for all students if the interaction is present. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy all parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised factorial study on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[factor A]' ([level] or [level]), '[factor B]' ([level] or [level]) and '[response]' ([definition and units]); there are [n] units in each cell and missing codes are [codes/none]. Units were randomly assigned to one cell. My question is: does the effect of [factor B] depend on [factor A], and which combination should we recommend?

Please write R code (base R only) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, the cell sizes and missing cells first; (2) prints the cell means and cell SDs as a fingerprint; (3) fits [response] ~ [factor A] * [factor B] with [reference A] and [reference B] as the reference levels, keeping the interaction term, and reports the ANOVA table naming the sums-of-squares type, plus the F tests with their degrees of freedom; (4) reports the marginal means, the simple effects of [factor B] within each level of [factor A] and the interaction contrast, each with a pooled-MSE t 95 percent confidence interval; (5) also prints the coefficients under the default alphabetical reference levels. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to a combination of levels among units like these; do not recommend one level for all units if the interaction is present. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_6/prompts/crossover_ab_prompts.md

# Topic E1.6 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt, crossover (do not use)

Does AI feedback work? Analyse this data and tell me if it is significant.

## Improved prompt, crossover (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised crossover trial. The file 'crossover_synthetic.csv' has 16 rows and 4 columns: 'student_id' (1 to 16), 'sequence' (AB or BA, 8 students each), 'score_a' (marks under worked-example notes) and 'score_b' (marks under AI-feedback practice); there are no missing-value codes. Every student received both treatments in randomised order, so the design is paired within student. My question is: how much higher is the score under B than under A for the same student, on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, sequence sizes and missing cells first; (2) forms diff = score_b - score_a and prints its mean, SD and standard error, the correlation between score_a and score_b, and the mean diff by sequence; (3) estimates the mean difference with a paired t 95 percent confidence interval and test, naming the method, its degrees of freedom and its assumptions; (4) also prints the unpaired Welch version and a Welch comparison of the two-period totals by sequence, labelled as checks. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to treatment order among students like these, and only if differential carry-over is absent; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, crossover

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my subtraction order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R paired and var.equal, scipy ttest_rel versus ttest_ind and equal_var, and the SD divisor ddof.'
3. 'Check the assumptions: there are only 16 differences and one is exactly zero. Is the paired t interval trustworthy, and what sensitivity check should I also report? Set and state a seed if the check uses randomness.'
4. 'Produce a paired-lines plot and a histogram of the differences, in both R and Python so I can cross-check, and mark the mean difference.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating who was studied, what was randomised, the interval, and the carry-over assumption.'

## Conceptual prompt, carry-over (copy-ready)

I am designing a two-period crossover study comparing [treatment A] with [treatment B] in [units], with the response measured in [units]. Before I collect any data, list the ways the first treatment could carry over into the second period, say for each one whether counterbalancing the order would remove it or not, and suggest a design defence such as a washout period, non-transferable tasks, or a parallel design instead. Do not invent any data or results; separate design assumptions from statistical tests, and tell me what a test on the two-period totals can and cannot prove.

## Weak prompt, A/B/k (do not use)

Which variant won? Analyse this data and tell me if it is significant.

## Improved prompt, A/B/k (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised online experiment. The file 'ab_test_synthetic.csv' has 3 rows and 3 columns: 'variant' (A, B or C), 'users' (4000 users randomised to each variant) and 'conversions' (480, 560 and 520 sign-ups); there are no missing-value codes. The pre-registered primary comparison is B against A, and the stopping rule was fixed before launch. My question is: how much higher is the conversion rate under B than under A?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the rows, users, conversions and missing cells first, then the conversion rate of each variant; (2) runs an omnibus chi-square test of equal rates, naming the method and degrees of freedom; (3) tests the planned pair B against A with a pooled two-proportion z test and reports the risk difference in percentage points with an unpooled Wald 95 percent confidence interval, naming both methods; (4) also prints the Yates continuity-corrected version so I can see the default difference. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, report both percentage points and relative lift, and allow causal language only for assignment to a variant among users like these. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, A/B/k

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my variant order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R correct in prop.test and correction in scipy chi2_contingency, and when the Yates correction applies.'
3. 'Suppose all three pairs form the family of comparisons. Recompute the three pairwise tests with Bonferroni-adjusted p-values and tell me which claims survive.'
4. 'How many users per arm would I need to detect a rise from 12 percent to 14 percent with a two-sided 5 percent test and 80 percent power, first for one pre-specified primary comparison and then for the all-pairs family? Show the formula and state the assumptions.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating the rates, the difference in percentage points with its interval, and the stopping rule.'

## Method-transfer prompt (shoe trial; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised crossover shoe trial. The file 'transfer_shoe_trial_synthetic.csv' has 14 rows and 4 columns: 'runner_id' (1 to 14), 'sequence' (AB or BA, 7 runners each), 'time_a_min' (5 km time in minutes in shoe A) and 'time_b_min' (5 km time in minutes in shoe B, so a negative difference means shoe B was faster); there are no missing-value codes. Every runner wore both shoes in randomised order, so the design is paired within runner. My question is: how much faster or slower is shoe B than shoe A for the same runner, on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, sequence sizes and missing cells first; (2) forms diff = time_b_min - time_a_min and prints its mean, SD and standard error, the correlation between the two times, and the mean diff by sequence; (3) estimates the mean difference with a paired t 95 percent confidence interval and test, naming the method, its degrees of freedom and one default that differs between R and Python; (4) also prints the unpaired Welch version, labelled as a check. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment to shoe order among runners like these. Follow the five-clause prompt contract pasted above.

## Prompt card, paired/crossover (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised crossover study on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[sequence]' ([AB] or [BA], [n] units each), '[response_a]' ([definition and units] under [treatment A]) and '[response_b]' ([definition and units] under [treatment B]); missing codes are [codes/none]. Every unit received both treatments in randomised order, so the design is paired within unit. My question is: how much higher is the response under [treatment B] than under [treatment A] for the same unit, on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, sequence sizes and missing cells first; (2) forms diff = [response_b] - [response_a] and prints its mean, SD and standard error, the correlation between the two responses, and the mean diff by sequence; (3) estimates the mean difference with a paired t 95 percent confidence interval and test, naming the method, its degrees of freedom and its assumptions; (4) also prints the unpaired Welch version and a Welch comparison of the two-period totals by sequence, labelled as checks. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to treatment order among units like these, and only if differential carry-over is absent. Follow the five-clause prompt contract pasted above.

## Prompt card, A/B/k (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised online experiment on [context]. The file '[file]' has [rows] rows and [columns] columns: '[variant]' ([A], [B] or [C]), '[users]' ([n] users randomised to each variant) and '[conversions]' (conversions in each variant); missing codes are [codes/none]. The pre-registered primary comparison is [B] against [A], and the stopping rule was fixed before launch. My question is: how much higher is the conversion rate under [B] than under [A]?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the rows, users, conversions and missing cells first, then the conversion rate of each variant; (2) runs an omnibus chi-square test of equal rates, naming the method and degrees of freedom; (3) tests the planned pair [B] against [A] with a pooled two-proportion z test and reports the risk difference in percentage points with an unpooled Wald 95 percent confidence interval, naming both methods; (4) also prints the Yates continuity-corrected version so I can see the default difference. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, report both percentage points and relative lift, and allow causal language only for assignment to a variant among users like these. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_7/prompts/power_sample_size_prompts.md

# Topic E1.7 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

How many students do I need for my study? Give me the sample size.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a non-statistics major planning a synthetic teaching example of a two-arm study-skills trial at CUHK. The file 'planning_inputs_synthetic.csv' (scoped: E1_7/planning_inputs_synthetic.csv) has 3 rows and 6 columns: 'scenario' (base_two_sample, paired_prepost or mtr_signage), 'delta' (smallest mean difference worth detecting, in marks for the first two rows and seconds for the third), 'sd' (within-group standard deviation, or standard deviation of the differences for the paired row), 'alpha' (0.05), 'power' (target power, 0.80) and 'design' (two.sample or paired); there are no missing-value codes. For the base row, delta is 4 marks and sd is 12 marks. My question is: how many students per group do I need for a two-sided two-sample t test at alpha 0.05 with 80 percent power?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows and missing cells first, then the whole table; (2) computes the normal-approximation sample size per group from the formula, showing the unrounded value and the rounded-up value; (3) computes the exact two-sample t sample size per group (R power.t.test with delta and sd entered separately; Python statsmodels TTestIndPower with effect_size equal to delta divided by sd), and the exact power at 142 and at 143 per group.

The code must also: (4) repeat the exact calculation for the paired row (delta 3, sd of differences 9) and report pairs, not students; (5) print the one-sided version, labelled as a trap, so I can see what a silent one-sided switch would do; (6) simulate the planned pooled two-sample t test at 142 per group with 10000 replicates and seed 20261210 in both languages, and print the simulated power with its Monte Carlo standard error. Name every default you rely on, state the assumptions, and keep computed results, interpretation and assumptions in separate sections. Do not use post-hoc power, and do not report a total sample size where a per-group size is meant. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my R code and output: [paste]. It says I need only a handful of students per group. Explain which default caused this, give corrected code, and show what changed.'
2. 'Repeat the exact calculation with target power 0.90, keeping everything else fixed, and state the extra students per group.'
3. 'Now allow for 15 percent attrition on the exact answer, and separately show delta equal to 3 marks. Report recruited per group and analysed per group separately.'
4. 'Repeat the simulation with 100000 replicates, same seed, and report the Monte Carlo standard error. Explain why the R and Python values at 10000 replicates need not match digit for digit.'
5. 'Rewrite the conclusion as a protocol paragraph: primary outcome, delta and its justification, alpha and sidedness, target power, sd and its source, planned test, attrition allowance, and what will be reported if recruitment falls short. No post-hoc power.'

## Method-transfer prompt (peer-tutoring video; copy both parts, in order)

I am a non-statistics major planning a synthetic teaching example of a randomised peer-tutoring video trial at CUHK. The file 'transfer_tutoring_planning_synthetic.csv' has 1 row and 7 columns: 'scenario' (peer_tutoring_video), 'delta' (smallest mean gain worth detecting, 6 marks), 'sd' (within-group standard deviation, 15 marks), 'alpha' (0.05), 'power' (target power, 0.80), 'design' (two.sample) and 'attrition' (expected attrition, 0.10); there are no missing-value codes. My question is: how many students per group do I need for a two-sided two-sample t test at alpha 0.05 with 80 percent power, and how many should I recruit allowing for attrition?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows and missing cells first, then the whole table; (2) computes the normal-approximation sample size per group, showing the unrounded and rounded-up values; (3) computes the exact two-sample t sample size per group (R power.t.test with delta and sd entered separately; Python statsmodels TTestIndPower with effect_size equal to delta divided by sd), the exact power at both rounded answers, and the recruited number per group after the attrition allowance; (4) names one default that differs between R and Python. There is no simulation in this exercise, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not use post-hoc power. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major planning a synthetic teaching example of a two-arm trial of [intervention] at [setting]. The file '[file]' has [rows] rows and [columns] columns: '[scenario]', 'delta' (smallest mean difference worth detecting, in [units]), 'sd' (within-group standard deviation, or standard deviation of the differences for a paired row), 'alpha' ([alpha]), 'power' (target power, [power]) and 'design' (two.sample or paired); missing codes are [codes/none]. For the base row, delta is [delta] [units] and sd is [sd] [units]. My question is: how many units per group do I need for a [one-sided/two-sided] [two-sample/paired] t test at alpha [alpha] with [power] percent power?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows and missing cells first, then the whole table; (2) computes the normal-approximation sample size per group from the formula, showing the unrounded and rounded-up values; (3) computes the exact t sample size per group (R power.t.test with delta and sd entered separately; Python statsmodels with effect_size equal to delta divided by sd) and the exact power at the rounded answers; (4) prints the one-sided version, labelled as a trap; (5) simulates the planned test at the chosen n with [replicates] replicates and seed [seed] in both languages, printing the simulated power with its Monte Carlo standard error. Name every default, state the assumptions, and keep results, interpretation and assumptions separate. No post-hoc power, and no total where a per-group size is meant. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_8/prompts/likert_prompts.md

# Topic E1.8 prompts (source only; students copy from the PDF appendix)

Paste after the five-clause prompt contract (Topic 1.4); synthetic or approved open data only.

## Weak Prompts (Do Not Use)

Write me a questionnaire about student satisfaction.

Analyse this survey and tell me how satisfied students are.

## Critique-and-Rewrite Prompt (Copy-Ready, Part 1 of 2)

I am drafting a short student survey and I want you to critique and rewrite questionnaire items, not to invent results. The respondents are undergraduate students in Hong Kong, the survey is in English and Traditional Chinese, and each item uses a 5-point scale from 1 = strongly disagree to 5 = strongly agree, plus a separate 'not applicable' option. Here are my draft items: (1) 'Don't you agree the canteen queues are unbearable?' (2) 'The lectures are clear and the tutorials are useful.' (3) 'Do you often use the excellent new library hours?'

## Critique-and-Rewrite Prompt (Copy-Ready, Part 2 of 2)

For each item, please: (a) name every fault you find, using these checks - one idea only, neutral framing with no loaded words, no presumed answer, concrete recall period, balanced labelled options; (b) rewrite the item so it passes every check, splitting double-barrelled items into two; (c) give the Traditional Chinese version and flag any label whose strength does not match the English; (d) end with three pilot questions I can ask five students thinking aloud. Do not claim any university policy, approval or official wording, and do not invent response data. Separate your critique, your rewrites and your assumptions. Follow the five-clause prompt contract pasted above.

## Improved Prompt (Copy-Ready, Part 1 of 2)

I am a non-statistics major analysing a synthetic teaching dataset from a student survey. The file 'library_survey_synthetic.csv' has 252 rows and 2 columns: 'respondent_id' (1 to 252) and 'library_hours' (the answer to 'The library hours suit my schedule', coded 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree). A blank cell means the student did not answer, and the code 99 means 'not applicable'; neither is a score. My question is: how are the answers distributed, and what share of students agree?

## Improved Prompt (Copy-Ready, Part 2 of 2)

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the blank count, the 99 count and the valid n first; (2) prints the count and percentage at each point 1 to 5, in scale order, plus the agree, neutral and disagree shares with their denominator stated; (3) prints the median and quartiles; (4) only then prints the coded mean and SD, labelled as assuming equal spacing, and never as a percentage of 5. Treat 99 and blanks as missing, never as the midpoint. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, and make no causal claim from this survey. Follow the five-clause prompt contract pasted above.

## Follow-Up Prompts (Copy-Ready)

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether the 99 codes or the blanks leaked into the mean or the denominator.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the ordering and missing-value defaults of table and value_counts, and the SD divisor ddof.'
3. 'Check the assumptions: the scale is ordinal and 12 of 252 students did not give a score. What does the coded mean assume, and how should the missing and not-applicable answers change my headline?'
4. 'Produce a bar chart of the counts at points 1 to 5, in both R and Python so I can cross-check, with the valid n in the title.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating the exact item wording, who was asked, the valid n, and the agree share with its denominator.'

## Method-Transfer Prompt (Copy-Ready, Part 1 of 2)

I am a non-statistics major analysing a synthetic teaching dataset from a student survey. The file 'transfer_canteen_synthetic.csv' (scoped: E1_8/transfer_canteen_synthetic.csv) has 190 rows and 2 columns: 'respondent_id' (1 to 190) and 'canteen_queues' (the answer to 'The canteen queues are acceptable at lunch', coded 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree). A blank cell means the student did not answer, and the code 99 means 'not applicable'; neither is a score. My question is: how are the answers distributed, and what share of students agree?

## Method-Transfer Prompt (Copy-Ready, Part 2 of 2)

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the blank count, the 99 count and the valid n first; (2) prints the count and percentage at each point 1 to 5, in scale order, plus the agree, neutral and disagree shares with their denominator stated, and names one default that differs between R and Python; (3) prints the median and quartiles, naming the quantile method; (4) only then prints the coded mean and SD, labelled as assuming equal spacing, and never as a percentage of 5. Treat 99 and blanks as missing, never as the midpoint. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and make no causal claim from this survey. Follow the five-clause prompt contract pasted above.

## Prompt Card, Likert Distribution (Copy-Ready, Part 1 of 2)

I am a non-statistics major analysing a synthetic teaching dataset from a survey on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]) and '[item]' (the answer to '[exact item wording]', coded 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree). A blank cell means the respondent did not answer, and the code 99 means 'not applicable'; neither is a score. My question is: how are the answers distributed, and what share of respondents agree?

## Prompt Card, Likert Distribution (Copy-Ready, Part 2 of 2)

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the blank count, the 99 count and the valid n first; (2) prints the count and percentage at each point 1 to 5, in scale order, plus the agree, neutral and disagree shares with their denominator stated; (3) prints the median and quartiles, naming the quantile method; (4) only then prints the coded mean and SD, labelled as assuming equal spacing, and never as a percentage of 5. Treat 99 and blanks as missing, never as the midpoint, and recode any reverse-worded items in the script. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, and make no causal claim the design does not support. Follow the five-clause prompt contract pasted above.

## Prompt Card, Item Critique (Copy-Ready, Part 1 of 2)

I am drafting a short survey and I want you to critique and rewrite questionnaire items, not to invent results. The respondents are [respondents], the survey is in [languages], and each item uses a 5-point scale from 1 = strongly disagree to 5 = strongly agree, plus a separate 'not applicable' option. Here are my draft items: [paste numbered draft items]

## Prompt Card, Item Critique (Copy-Ready, Part 2 of 2)

For each item, please: (a) name every fault you find, using these checks - one idea only, neutral framing with no loaded words, no presumed answer, concrete recall period, balanced labelled options; (b) rewrite the item so it passes every check, splitting double-barrelled items into two; (c) give the [second language] version and flag any label whose strength does not match; (d) end with three pilot questions I can ask five respondents thinking aloud. Do not claim any university policy, approval or official wording, and do not invent response data. Separate your critique, your rewrites and your assumptions. Follow the five-clause prompt contract pasted above.


---

## topics/E1/E1_9/prompts/reliability_prompts.md

# Topic E1.9 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompts (do not use)

Is this confidence scale reliable? Analyse the two scores and tell me yes or no.

Is alpha good for this scale? Tell me if the questionnaire is valid.

## Improved test-retest prompt (copy both parts, in order, as one prompt)

I am a non-statistics major checking the test-retest reliability of a synthetic teaching dataset. The file 'confidence_test_retest_synthetic.csv' has 60 rows and 3 columns: 'student_id' (1 to 60), 'first_score' and 'retest_score' (total confidence score in points, measured two weeks apart with no intervention in between); there are no missing-value codes. My question is: do students keep their relative order, and does each student get nearly the same score again?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows and missing cells first; (2) prints the mean and SD of each score; (3) computes the Pearson correlation with a Fisher z 95 percent confidence interval, naming the method; (4) computes the mean and SD of retest minus first and the 95 percent Bland-Altman limits of agreement; (5) repeats the correlation and mean difference after adding 5 points to every retest score, as a shift check. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not declare the scale reliable from the correlation alone, and make no causal claim. Follow the five-clause prompt contract pasted above.

## Improved alpha prompt (copy both parts, in order, as one prompt)

I am a non-statistics major checking the internal consistency of a synthetic teaching dataset. The file 'confidence_items_synthetic.csv' has 60 rows and 7 columns: 'student_id' (1 to 60), 'item1' to 'item5' (Likert items scored 1 to 5, higher means more confident) and 'item6_reverse_raw' (a reverse-worded item scored 1 to 5 as answered, so it must be recoded as 6 minus the raw value before analysis); there are no missing-value codes. My question is: do the six items hang together, and which alpha am I being quoted?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows and missing cells first; (2) recodes the reverse item explicitly and prints each item mean and SD; (3) prints k, the mean inter-item correlation, the raw Cronbach alpha and the standardised Cronbach alpha, naming which is which; (4) repeats the calculation without recoding, so I can see the damage; (5) prints the odd-even split-half correlation and its Spearman-Brown correction. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, state the tau-equivalence and one-dimension assumptions, and do not claim validity from alpha. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Test-retest debugging: 'Here is the error message I got: [paste it]. Explain what it means, give corrected code showing what changed, and check whether I subtracted in the order retest minus first.'
2. Test-retest assumptions: 'Plot retest against first and the Bland-Altman plot from the same file, and tell me whether the spread of differences changes with the mean score.'
3. Test-retest scope: 'Rewrite your interpretation in two sentences, one about relative order and one about agreement against a stated tolerance, without the word reliable standing alone.'
4. Alpha debugging: 'My alpha came out near 0.51 instead of 0.83. List the coding checks you would run before blaming the construct, starting with the reverse item.'
5. Alpha defaults: 'Explain each line of this code and every default, especially the covariance divisor, pairwise versus complete-case correlations, and raw versus standardised alpha.'
6. Alpha sensitivity: 'Print the corrected item-total correlations and alpha if each item is deleted, and explain why deleting an item only to raise alpha can harm content coverage.'

## Validity prompt (copy both parts, in order, as one prompt)

I am a non-statistics major drafting a validity argument for a synthetic six-item confidence scale for CUHK students, to be used only to compare groups in a teaching study. The items ask about speaking in tutorials, asking questions, presenting, group work, office hours and one reverse-worded item about avoiding discussion. Reliability evidence already computed: test-retest r = 0.82 over two weeks and standardised alpha = 0.83 for six items.

Please help me structure the argument, not replace it: (1) map each item to the part of the construct it is meant to cover and name any uncovered part; (2) list what convergent, discriminant and predictive evidence would support or undermine the intended interpretation; (3) name threats from translation, response labels and differential item functioning if an English and a Traditional Chinese version are compared; (4) draft one scoped claim sentence and one sentence refusing an unsupported claim. Do not treat alpha or the test-retest correlation as evidence of validity, do not invent data or citations, and keep evidence, interpretation and assumptions in separate sections. Follow the five-clause prompt contract pasted above.

## Method-transfer prompt (belonging scale; copy both parts, in order)

I am a non-statistics major checking the internal consistency of a synthetic teaching dataset. The file 'transfer_belonging_items_synthetic.csv' has 48 rows and 6 columns: 'student_id' (1 to 48), 'item1' to 'item4' (belonging items scored 1 to 5, higher means stronger belonging) and 'item5_reverse_raw' (a reverse-worded item scored 1 to 5 as answered, to be recoded as 6 minus the raw value); there are no missing-value codes. My question is: do the five items hang together, and which alpha am I being quoted?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows and missing cells first; (2) recodes the reverse item explicitly; (3) prints k, the mean inter-item correlation, the raw Cronbach alpha and the standardised Cronbach alpha, naming which is which and naming one default that differs between the two languages; (4) repeats the calculation without recoding. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not claim validity from alpha. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major checking the reliability of a synthetic teaching dataset about [construct] in [population]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), [score or item columns with units and direction], and [reverse-worded columns and their recoding rule]; missing codes are [codes/none]. The design is [retest gap / single administration], with [intervention or none] in between. My question is: [relative order and agreement / do the items hang together]?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints rows and missing cells first; (2) recodes reverse items explicitly; (3) prints n, k where relevant, means and SDs; (4) computes [Pearson r with Fisher interval and Bland-Altman limits / mean inter-item correlation, raw alpha and standardised alpha, named separately]; (5) runs one damage check, such as a constant shift or a forgotten recoding. State whether randomness is used, and set a seed if it is. Present results, interpretation and assumptions separately, name every default, and do not claim validity or causation beyond the design. Follow the five-clause prompt contract pasted above.


---

## topics/E2/E2_1/prompts/prompts.md

# Topic E2.1 prompts (source only; students copy from the slides)

## weak_prompt

```text
Do reminders work? Analyse the appointments file and tell me
how much they cut missed appointments.
```

## improved_prompt

```text
I am a student checking my submitted E2 pre-check in the
debrief, after submission. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file is
reminder_trial_synthetic.csv (scoped: E2_1/reminder_trial_synthetic.csv) with 400 rows, one row per
appointment. Columns: group (text: reminder or control) and
missed (integer: 1 means missed, 0 means attended). The
value -999 would mean missing; report how many occur.
Question: what is the missed-appointment risk in each group,
the risk difference in percentage points, the risk ratio,
the odds ratio labelled as odds, and the number needed to
treat with its rounding explained? Please write R code (base
R only) and Python code (pandas, numpy, scipy) that first
prints the row count, the missing count and the two-by-two
table. Name every method: Wald unpooled interval for the
risk difference, Wald log intervals for the risk ratio and
odds ratio, Pearson chi-square test with and without the
Yates correction, and Fisher exact test. There is no
randomness, so no seed is needed. Check the expected counts
and say what you cannot check, including how treatment was
assigned. Report computed results, interpretation and
assumptions in separate sections. Never read an odds ratio
as "times as likely", and use no causal language unless
random assignment is confirmed.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts

```text
1. Debugging: Here is the error message [paste it]. Explain
the cause and fix only that line, then rerun and show the
row count, missing count and two-by-two table again.
2. Explain each line of this code, naming every default,
especially the Yates correction in the chi-square test and
which odds ratio each Fisher exact function reports.
3. Plot the two group risks as bars with the denominators
in the labels, and mark the risk difference. Do not plot
an odds ratio on a risk axis.
4. Write the same analysis in the other language (R if you
used Python, Python if you used R) so I can cross-check
every number, and list any default that differs.
5. Rewrite your interpretation with the absolute and
relative statements side by side, the odds ratio labelled
as odds, and no causal claim beyond the stated design.
```

## transfer_prompt

```text
I am a student checking a new synthetic dataset in the
debrief, after submission. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file is
transfer_mtr_synthetic.csv (scoped: E2_1/transfer_mtr_synthetic.csv) with 400 rows, one row per rider.
Columns: period (text: peak or offpeak) and could_not_board
(integer: 1 means could not board the first train, 0 means
boarded). The value -999 would mean missing; report how
many occur. Question: what is the could-not-board risk in
each period, the risk difference in percentage points, the
risk ratio, and the odds ratio labelled as odds? Please
write R code (base R only) and Python code (pandas, numpy,
scipy) that first prints the row count, the missing count
and the two-by-two table. Name every method: Wald unpooled
interval for the risk difference, Wald log intervals for
the risk ratio and odds ratio, Pearson chi-square test
with and without the Yates correction, and Fisher exact
test. There is no randomness, so no seed is needed. Check
the expected counts and say what you cannot check. Report
computed results, interpretation and assumptions in
separate sections. Never read an odds ratio as "times as
likely", and make no causal claim about the time of day.
```

## prompt_card

```text
PROMPT CARD: checking a two-group risk table (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns
[names, types, units, group labels]; missing-value code
[code] means [meaning], never data.
Question and method: each group risk with its denominator,
risk difference in percentage points, risk ratio, odds
ratio labelled as odds, and NNT with rounding if relevant.
Name every method: Wald unpooled, Wald log, Pearson
chi-square with or without Yates, Fisher exact, as used.
Code: R ([packages]) and Python ([packages]); print row
count, missing count and the table first; state defaults.
Seed: [seed value if random; otherwise: no randomness].
Assumptions: check expected counts; state what cannot be
checked, e.g. assignment. Separate results, interpretation
and assumptions. No causal language unless the design
assigned treatment; never read odds as "times as likely".
Then append the five-clause contract, word for word.
```


---

## topics/E2/E2_10/prompts/prompts.md

# Topic E2.10 prompts (source only; students copy from the slides)

## weak_prompt_inbox

My spam filter has AUC 0.864. Is it good? Tell me the best
threshold and whether I can quote its probabilities to users.

## improved_prompt_inbox

You are a statistics tutor helping me check a scored spam
filter. Use Copilot with my CUHK account and only the
attached synthetic file inbox_synthetic.csv. Do not use
any real data.
The file has 1000 rows, one per synthetic message, and two
columns: phat (the predicted spam probability, a number
between 0 and 1, taking only the six values 0.92, 0.78,
0.58, 0.38, 0.18 and 0.04) and spam (1 = truly spam,
0 = truly good; spam is the positive class). There are no
missing-value codes; report any missing values you find
instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, the number of spam messages, the
prevalence, and the count of rows at each of the six
scores.
Then, at thresholds 0.9, 0.7, 0.5, 0.3 and 0.1, using
"quarantine when phat is at least the threshold", report
TP, FP, FN, TN, sensitivity, specificity, precision and
accuracy, each rate with its denominator in words. Also
report the majority-class baseline that delivers
everything, and its accuracy.
Compute the ROC AUC as a pairwise ranking probability,
stating that tied scores count one half and that a higher
score must mean more likely spam. Do not call the AUC an
accuracy.
For calibration, use the six score values as the bins:
report each bin size, mean phat and observed spam rate,
plus the Brier score and the Brier score of always
predicting the prevalence.
Report total cost at each threshold under two regimes:
a false alarm costs 2 and a miss costs 1; then a false
alarm costs 1 and a miss costs 20. Do not recommend a
threshold without naming the cost regime.
Write runnable code in R (base R only) and in Python
(pandas and numpy), and show the actual output of each.
State what changes if "at least" becomes "strictly above"
at a threshold equal to a score value. There is no
randomness in this task, so no seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, and do not
recommend deploying this filter from synthetic rows alone.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.

## five_clause_contract

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## followup_prompts_inbox

Follow-up 1: Repeat the threshold 0.5 calculation with
good mail as the positive class. Which rate from the
first run does the new precision equal, and why?
Follow-up 2: Recompute the AUC using 1 minus phat as the
score. What value do you get, and what does that tell
you about checking the direction of a score before
trusting an AUC?
Follow-up 3: A miss now costs 5 false alarms. Recompute
the total cost at each listed threshold, state which
listed threshold is cheapest, and explain why the
formula value 1/6 still cannot be applied to the raw
scores without a calibration check.

## transfer_prompt

You are a statistics tutor helping me check a scored
at-risk student flagging model. Use Copilot with my CUHK
account and only the attached synthetic file
transfer_atrisk_synthetic.csv. Do not use any real data.
The file has 600 rows, one per synthetic student, and two
columns: phat (the predicted probability of being at
risk, a number between 0 and 1, taking only the five
values 0.85, 0.65, 0.45, 0.25 and 0.10) and atrisk
(1 = truly at risk, 0 = not at risk; at risk is the
positive class). There are no missing-value codes;
report any missing values you find instead of dropping
rows silently.
First print the rows and columns you read, the missing
values in each column, the number of at-risk students,
the prevalence, and the count of rows at each score.
Then, at thresholds 0.7, 0.5, 0.3 and 0.15, using "flag
when phat is at least the threshold", report TP, FP, FN,
TN, sensitivity, specificity, precision and accuracy,
each rate with its denominator in words, plus the
majority-class baseline that flags nobody.
Compute the ROC AUC as a pairwise ranking probability
with ties counting one half, and check calibration using
the five score values as bins: bin size, mean phat and
observed at-risk rate, plus the Brier score against the
prevalence baseline.
Assume a missed at-risk student costs 5 false alarms,
and report the total cost at each listed threshold and
which listed threshold is cheapest.
Write runnable code in R (base R only) and in Python
(pandas and numpy), and show the actual output of each.
State one default or coding difference between the two
languages. There is no randomness in this task, so no
seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language. Finish
with a one-sentence C.R.O.S.S. audit of your own output.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.

## prompt_card

PROMPT CARD: CLASSIFICATION (THRESHOLD, ROC, CALIBRATION)
Fill in every bracket before pasting into Copilot (CUHK
account), with a synthetic or approved open file attached.
1. Role and file: "You are a statistics tutor. Use only
the attached file [name], [n] rows, one row per [unit].
Columns: [score, meaning, range] and [outcome, coding].
The positive class is [event], coded [value], and a
higher score means [more likely event]."
2. Counts first: "Print rows read, missing per column,
the number of actual positives, the prevalence, and the
count at each distinct score before quoting any rate."
3. Thresholds: "At thresholds [list], using at-least
[or strictly-above, state which], report TP, FP, FN, TN,
sensitivity, specificity, precision and accuracy, each
with its denominator in words, plus the majority-class
baseline on the same rows."
4. Ranking: "Compute the ROC AUC as a pairwise ranking
probability with ties counting one half. Never call the
AUC an accuracy or a precision."
5. Calibration: "Group by [score values or stated bins];
report bin size, mean score and observed rate, plus the
Brier score against the prevalence baseline."
6. Costs: "Assume [false-alarm cost] and [miss cost];
report total cost at each threshold. Do not recommend a
threshold without naming the cost regime and the
calibration status of the scores."
7. Code and scope: "Give runnable R (base R) and Python
(pandas, numpy) code with actual output. State the
at-least versus strictly-above rule and the positive
class coding. No randomness, so no seed is needed [or:
set seed ...]. Separate results, interpretation and
assumptions. No causal language. End with a one-sentence
C.R.O.S.S. audit."
Then append the five-clause contract from Topic 1.4.


---

## topics/E2/E2_11/prompts/prompts.md

# Topic E2.11 prompts (source only)

## five_clause_contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## poisson_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/shuttle_synthetic.csv (scoped: E2_11/shuttle_synthetic.csv) has 16 rows:
8 aggregated dry-period blocks and 8 aggregated rainy-period
blocks. Variables: block (ID 1 to 16), count (delay
incidents, a count), trips_k (exposure in thousands of
trips, numeric), rainy (1 for rainy, 0 for dry). There are
no missing-value codes. The periods were observed, not
assigned. The block totals are 48 incidents in 120 thousand
dry trips and 90 incidents in 150 thousand rainy trips.
Question: compare the delay rate per 1000 trips in rainy and
dry periods, with exposure handled correctly, and check
whether the block counts are overdispersed.
Write R code (base R, glm) and Python code (pandas, numpy,
statsmodels) that first print the number of rows, the missing
cells and the count and exposure totals by group. Then fit
Poisson regression of count on rainy with an offset equal to
the log of trips_k: in R put the offset inside the formula,
in Python pass it as the offset argument. Print both
coefficients and standard errors, the rate ratio for rainy
versus dry, and its 95 percent Wald confidence interval.
Also print the residual degrees of freedom, the deviance,
the Pearson chi-square statistic and phi, then refit as
quasi-Poisson and print its standard error and Wald interval
for the rate ratio. Never compare the raw counts without
exposure. Keep results, interpretation and assumptions
separate. Use no causal language, because the periods were
observed. The five-clause prompt contract (Topic 1.4)
applies, and it is quoted in the appendix of this deck.
There is no randomness, so no seed is needed. Use synthetic
or approved open data only.
```

## followups_offset

```text
Follow-up 1 (the trap): Refit the shuttle model in R and
Python without the offset. Report the exponentiated rainy
coefficient and explain in one sentence why it is not a
rate ratio.
Follow-up 2 (units): Refit with exposure measured in trips
instead of thousands of trips. Report which coefficient
changes, by how much, and confirm that the rate ratio is
unchanged.
Follow-up 3 (prediction): Using the offset model, predict
the expected number of incidents in 200 thousand dry trips
and in 200 thousand rainy trips, and state the assumption
that the rates stay the same.
```

## dispersion_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/stations_synthetic.csv (scoped: E2_11/stations_synthetic.csv) has 10 rows,
one per station. Variables: station (ID 1 to 10), count
(incident count), exposure (the same exposure unit for every
station, so every value is 1). There are no missing-value
codes. The stations were observed, not assigned to anything.
Question: do these counts vary more than a Poisson model
allows, and what should replace the Poisson standard errors?
Write R code (base R glm, plus MASS for glm.nb) and Python
code (pandas, numpy, statsmodels) that first print the
number of rows, the missing cells and the counts. Then fit
an intercept-only Poisson model with an offset equal to the
log of exposure. Print the mean, the sample variance, the
Pearson chi-square statistic, its degrees of freedom, the
dispersion estimate phi, the deviance and deviance divided
by degrees of freedom. Refit as quasi-Poisson and print the
intercept, its standard error and the dispersion. Refit as
negative binomial and print the intercept, its standard
error and the dispersion parameter, naming whether it is
theta or alpha. Do not delete any station. Keep results,
interpretation and assumptions separate, and use no causal
language. The five-clause prompt contract (Topic 1.4)
applies. There is no randomness, so no seed is needed. Use
synthetic or approved open data only.
```

## followups_dispersion

```text
Follow-up 1 (sensitivity): Refit the station model without
the station whose count is 18. Report the new mean, Pearson
chi-square and phi, and say whether deleting that station
would be justified.
Follow-up 2 (tail check): Under a Poisson distribution with
mean 7, how many of 10 stations are expected to have a
count of exactly 12, and exactly 18? Also give the
probability of a count of 12 or more.
Follow-up 3 (remedy choice): Compare the quasi-Poisson and
negative binomial standard errors for the intercept, and
state one thing each model gives that the other does not.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/transfer_printers_synthetic.csv has
12 rows, one per building. Variables: building (ID 1 to 12),
count (printer jams, a count), pages_k (exposure in
thousands of pages printed, numeric), new_printer (1 for a
new printer, 0 for an old printer). There are no
missing-value codes. Buildings were observed with the
printers they already had, not assigned new printers.
Question: compare the jam rate per 1000 pages for new and
old printers, and check whether the counts are overdispersed.
Write R code (base R, glm) and Python code (pandas, numpy,
statsmodels) that first print the number of rows and the
missing cells. Then fit Poisson regression of count on
new_printer with an offset equal to the log of pages_k.
Print both coefficients and standard errors, the rate ratio
for new versus old, the Pearson chi-square statistic, its
degrees of freedom and phi. Refit as quasi-Poisson and
print the standard errors and the 95 percent Wald interval
for the rate ratio. Keep results, interpretation and
assumptions separate. Use no causal language, because
printers were not assigned. The five-clause prompt contract
(Topic 1.4) applies. There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## prompt_card

```text
Prompt card - Topic E2.11 Counts and rates
I am a non-statistics major using Copilot on my CUHK account,
analysing synthetic or approved open data in [file] with
[n] rows. Variables are [count name], [exposure name and
unit] and [group or predictor name]; missing codes are
[codes]; groups were [assigned / observed].
My question is the rate per [exposure unit] in each group,
the rate ratio, and whether the counts are overdispersed.
Write R code (base R glm, MASS for glm.nb) and Python code
(pandas, numpy, statsmodels) that first print rows and
missing cells, then fit Poisson regression of the count on
the predictor with an offset equal to the log of exposure
(inside the R formula, as the Python offset argument).
Print coefficients, standard errors, the exponentiated
coefficient as a rate ratio with a 95 percent Wald interval,
the residual degrees of freedom, the Pearson chi-square
statistic and phi. If phi is well above 1, refit as
quasi-Poisson and as negative binomial, naming theta in R
and alpha in Python. Never compare raw counts when exposure
differs, and never delete awkward rows silently. Separate
results, interpretation and assumptions. No causal language
unless groups were assigned. Five-clause contract
(Topic 1.4) applies. Seed only if randomness is used;
otherwise say no seed is needed.
```


---

## topics/E2/E2_12/prompts/prompts.md

# Topic E2.12 prompts (source only)

## contract

```text
Five-clause prompt contract (Topic 1.4), paste verbatim
before the task prompt:
1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform
before trusting this output.
```

## ordinal_prompt

```text
I am a non-statistics major using Copilot on my CUHK
account. The synthetic file
data/satisfaction_synthetic.csv (scoped: E2_12/satisfaction_synthetic.csv) has 400 rows, one row
per respondent. Variables: y (ordered reply, text
labels SD, D, A, SA in that order from strongly
disagree to strongly agree) and group (text, A is the
current format, B is the redesigned format, 200 rows
each). There are no missing-value codes. The format
was not randomly assigned in this file.
Question: does group B shift satisfaction upward, in
a model that uses the full ordering of the replies?
Write R code (MASS, polr) and Python code (pandas,
statsmodels OrderedModel with logit link) that first
print the row count, the missing cells and the count
table by group and reply. Then fit a
proportional-odds model, group B versus group A.
State in words whether your software models the
probability of a reply at or below each cut or
above each cut, and what a positive coefficient
means. Print the coefficient, its standard
error, the common odds ratio with a Wald 95
percent confidence interval, the three
thresholds, and the predicted category
shares for groups A and B. Also print the three
hand-checkable cut-specific odds ratios, above SD,
above D and above A, and compare them with the common
odds ratio as a proportional-odds check. Keep results,
interpretation and assumptions separate. Use no causal
language, because assignment is not in the file. The
five-clause prompt contract (Topic 1.4) applies, and
it is quoted in full in the appendix of this deck.
There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## ordinal_followups

```text
Follow-up 1 (cross-check the sign): refit the same
proportional-odds model with group A compared with
group B instead. Print the coefficient and the common
odds ratio, and state in one sentence why the sign
changed while the fitted shares did not.
Follow-up 2 (assumption check): fit a separate binary
logistic regression at each of the three cuts, above
SD, above D and above A. Print the three slopes beside
the shared slope from the proportional-odds fit, and
say whether one common odds ratio looks defensible.
Follow-up 3 (interpretation): print the predicted
category shares for group A beside those for group B
and beside the observed shares. Explain why the
common odds ratio is not a ratio of probabilities of
being satisfied.
```

## multinomial_prompt

```text
I am a non-statistics major using Copilot on my CUHK
account. The synthetic file
data/commute_synthetic.csv (scoped: E2_12/commute_synthetic.csv) has 2000 rows, one row per
commuter. Variables: mode (nominal text label, MTR,
bus, walk or taxi, with no order among them) and
rainy (binary number, 1 means a rainy day, 0 means a
dry day, 1000 rows each). There are no missing-value
codes. The weather was observed, not assigned.
Question: how does the choice of mode differ between
rainy and dry days, relative to a named baseline?
Write R code (nnet, multinom) and Python code
(pandas, statsmodels MNLogit) that first print the
row count, the missing cells and the count table by
weather and mode. Then fit a multinomial logit model
with MTR as the baseline category and rainy as the
predictor. Print, for bus, walk and taxi, the rainy
coefficient and its exponential, labelled as a
relative risk ratio against MTR, and print the
predicted mode shares for dry days and for rainy
days. State how each package chooses its baseline
category and in what order it prints the other
categories. Flag the independence of irrelevant
alternatives assumption in one sentence. Keep
results, interpretation and assumptions separate.
Use no causal language about individual commuters
switching modes, because the file does not track the
same people across weather. The five-clause prompt
contract (Topic 1.4) applies, and it is quoted in
full in the appendix of this deck. There is no
randomness, so no seed is needed. Use synthetic or
approved open data only.
```

## multinomial_followups

```text
Follow-up 1 (change the baseline): refit the same
multinomial logit model with walk as the baseline
category instead of MTR. Print the rainy relative
risk ratios against walk and the predicted rainy-day
shares, and state what changed and what did not.
Follow-up 2 (read a ratio of one): the bus relative
risk ratio against MTR is one, yet the bus share
rises on rainy days. Print the dry and rainy shares
for bus and MTR and explain the apparent
contradiction in two sentences.
Follow-up 3 (assumption check): state the independence
of irrelevant alternatives assumption for these four
modes, name a pair of modes that might be close
substitutes, and say what extra data or model you
would want before forecasting a new mode.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK
account. The synthetic file
data/transfer_sleep_synthetic.csv has 300 rows, one
row per student. Variables: y (ordered sleep quality,
text labels poor, fair, good, excellent in that
order) and residence (text, hall or home, 150 rows
each). There are no missing-value codes. Residence
was observed, not assigned.
Question: do students living at home report higher
sleep quality than students in a hall, in a model
that uses the full ordering?
Write R code (MASS, polr) and Python code (pandas,
statsmodels OrderedModel with logit link) that first
print the row count, the missing cells and the count
table by residence and sleep quality. Then fit a
proportional-odds model with home compared with
hall. State in words what a positive coefficient
means in each package. Print the coefficient, its
standard error, the common odds ratio with a Wald 95
percent confidence interval, the three cut-specific
odds ratios, and the predicted category shares for
hall and for home. Explain one default or sign
convention difference between the two languages.
Keep results, interpretation and assumptions
separate, and use no causal language, because
residence was not assigned. The five-clause prompt
contract (Topic 1.4) applies. There is no randomness,
so no seed is needed. Use synthetic or approved open
data only.
```

## prompt_card

```text
Prompt card - Topic E2.12 Ordinal and multinomial
outcomes. I am a non-statistics major using Copilot
on my CUHK account, analysing synthetic or approved
open data in [file] with [n] rows. Variables are
[outcome name, ordered labels in order, or nominal
labels with no order] and [predictor name, type and
coding]; missing codes are [codes or none]; the
predictor was [assigned or observed].
My question is [question]. If the outcome is ordered,
fit a proportional-odds model and state whether the
software models the probability at or below each cut
or above each cut, and what a positive coefficient
means. If the outcome is nominal, fit multinomial
logit with [baseline category] named as the baseline.
Write R code ([MASS polr or nnet multinom]) and
Python code ([statsmodels OrderedModel or MNLogit])
that first print rows, missing cells and the count
table, then print coefficients, odds ratios or
relative risk ratios against the named comparison,
predicted category shares, and the assumption check
that fits the model: cut-specific odds ratios for
proportional odds, or the independence of irrelevant
alternatives caveat for multinomial logit. Name every
default: factor order, baseline choice, threshold
parameterisation and print order. Separate results,
interpretation and assumptions. No causal language
unless the design assigned the predictor. The
five-clause contract (Topic 1.4) applies. Seed only
if randomness is used; otherwise say no seed is
needed.
```


---

## topics/E2/E2_13/prompts/prompts.md

# Topic E2.13 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Analyse completion.csv and tell me if reminders work and
how much they help students complete.
```

## Improved prompt (copy all three parts, in order, as one prompt, then append the contract)

```text
I am a CUHK student in a Copilot lab on logistic
regression. Use Copilot with my CUHK account and only
the attached synthetic teaching file. The file is
completion_synthetic.csv with 240 rows, one row per
student. Columns: student_id (integer identifier),
prior (prior score in points, numeric), hours (study
hours per week, numeric), reminder (integer: 1 means a
reminder was sent, 0 means none; use 0 as the reference)
and complete (integer: 1 means completed, 0 means not).
Blank cells mean missing; report how many blanks occur
in each column before fitting anything.
Question: how is completion associated with prior score,
study hours and reminder in a logistic regression, in
odds ratios and in predicted probabilities? Please write
R code (base R, glm with family binomial) and Python
code (pandas, numpy, statsmodels Logit) that first
prints the row count, the missing count in each column,
the analysed row count after complete cases are kept,
and the crude completion rate in each reminder group
with its denominator. Then fit complete on prior, hours
and reminder, keeping reminder as 0 or 1 with 0 as the
reference. Report coefficients, standard errors, Wald z
statistics, odds ratios, and 95 percent Wald confidence
intervals for the odds ratios, naming the Wald method.
Also report predicted probabilities at prior score 65
and hours 2, 5 and 8, for reminder 0 and reminder 1,
with the risk difference in percentage points and the
risk ratio at each grid point. Fitting has no
randomness, so no seed is needed. Check and comment on
independence, linearity on the log-odds scale,
separation and influential rows, and state what you
cannot check, including why values are missing and how
reminders were chosen. Report computed results,
interpretation and assumptions in separate sections.
Never read an odds ratio as "times as likely" or as a
probability ratio. The reminder was not randomly
assigned, so use no causal language about reminders.
```

## Five-clause contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is my output [paste it]. It says the
model was fitted on 240 rows. Explain which missing-data
default caused this, fix only that step, then rerun and
show the missing counts and the analysed row count.
2. Explain each line of this code, naming every default:
how missing rows are dropped, what the reference level
is, whether the odds-ratio interval is Wald or profile
likelihood, and whether predictions are log-odds or
probabilities.
3. Plot predicted probability against study hours at
prior score 65, one curve for each reminder value, and
mark the grid points at hours 2, 5 and 8. Do not plot
odds ratios on a probability axis.
4. Write the same analysis in the other language (R if
you used Python, Python if you used R) so I can
cross-check every number, and list any default that
differs between the two versions.
5. Rewrite your interpretation with the odds ratio, the
predicted probabilities, the risk difference and the
risk ratio side by side, and remove every causal verb,
because the reminder was not randomly assigned.
```

## Method-transfer prompt (copy all three parts, in order, then append the contract)

```text
I am a CUHK student transferring a logistic-regression
lab to a new dataset. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file
is transfer_workshop_synthetic.csv (scoped: E2_13/transfer_workshop_synthetic.csv) with 200 rows, one
row per student. Columns: student_id (integer
identifier), baseline (baseline score in points,
numeric), practice (practice hours per week, numeric),
sms (integer: 1 means an SMS was sent, 0 means none; use
0 as the reference) and attend (integer: 1 means the
student attended the workshop, 0 means not). Blank cells
mean missing; report how many blanks occur in each
column before fitting anything.
Question: how is attendance associated with baseline
score, practice hours and SMS in a logistic regression,
in odds ratios and in predicted probabilities? Please
write R code (base R, glm with family binomial) and
Python code (pandas, numpy, statsmodels Logit) that
first prints the row count, the missing count in each
column, the analysed row count after complete cases are
kept, and the crude attendance rate in each SMS group
with its denominator. Then fit attend on baseline,
practice and sms, keeping sms as 0 or 1 with 0 as the
reference. Report coefficients, standard errors, Wald z
statistics, odds ratios, and 95 percent Wald confidence
intervals for the odds ratios, naming the Wald method.
Also report predicted probabilities at baseline score 60
and practice hours 2 and 5, for sms 0 and sms 1, with
the risk difference in percentage points. Fitting has no
randomness, so no seed is needed. Name one default or
assumption difference between the R and Python versions.
Report computed results, interpretation and assumptions
in separate sections, and finish with a one-sentence
C.R.O.S.S. audit. Never read an odds ratio as "times as
likely". The SMS was not randomly assigned, so use no
causal language about the SMS.
```

## Prompt card (fill in brackets; copy all three parts, in order, then append the contract)

```text
PROMPT CARD: logistic model with AI (fill in brackets)
Role and file: I am [role]. Use Copilot with my CUHK
account and only [file], synthetic or approved open
data. The file has [n] rows, one row per [unit].
Data dictionary: outcome [name, 1 means event, 0 means
no event]; predictors [names, types, units]; binary
predictor [name] with [value] as the reference; blank
cells or code [code] mean missing, never data.
Question and method: fit a logistic regression of
[outcome] on [predictors]; report coefficients,
standard errors, Wald z statistics, odds ratios, and
95 percent Wald confidence intervals for the odds
ratios, naming the Wald method. Also report predicted
probabilities on this grid: [grid values], with risk
differences in percentage points and risk ratios.
Code: R (base R, glm with family binomial) and Python
(pandas, numpy, statsmodels Logit). Print the row
count, missing count in each column, analysed row
count and crude group rates with denominators first.
Name every default: missing-row handling, reference
level, interval method, prediction scale.
Seed: fitting has no randomness, so no seed is needed
[or state the seed if simulation is requested].
Assumptions: comment on independence, linearity on the
log-odds scale, separation and influential rows; state
what cannot be checked, including missingness and how
groups were chosen. Separate computed results,
interpretation and assumptions. Never read an odds ratio
as "times as likely". No causal language unless the
design assigned the treatment.
Then append the five-clause contract, word for word.
```


---

## topics/E2/E2_14/prompts/prompts.md

# Topic E2.14 prompts (source copies; students copy from the slides)

- `weak_prompt.txt` — weak prompt shown for contrast (do not use).
- `improved_prompt.txt` — improved prompt, printed copy-ready on slides.
- `five_clause_contract.txt` — Topic 1.4 five-clause contract, verbatim.
- `followup_prompts.txt` — follow-up prompts.
- `prompt_card.txt` — prompt card.
- `transfer_prompt.txt` — method-transfer exercise prompt.


---

## topics/E2/E2_15/prompts/prompts.md

# Topic E2.15 prompts (source only; students copy from the slides)

Post-submission use only: nothing here may be used before the
post-check has been submitted.

## Weak prompt (do not use)

```text
Fit a logistic model to completion.csv and tell me what works.
```

## Improved prompt

```text
I am a student writing the audit memo for Elective E2 after submitting
the post-check. Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is completion_synthetic.csv with 240
rows, one row per synthetic student. Columns: student_id (integer id),
prior (numeric prior mark, blank if missing), hours (numeric study
hours, blank if missing), reminder (1 if a reminder was recorded, 0 if
not; reminder was not assigned) and complete (1 if completed, 0 if
not). Missing values are blank cells; I expect 9 blanks in prior and 6
in hours, so please confirm the rows and missing values first.
Question: in a logistic regression of complete on prior, hours and
reminder, what are the odds ratios for hours and for reminder, each
with a 95 percent Wald confidence interval on the log-odds scale, and
what are the predicted completion risks at prior 65 and hours 5 with
reminder 0 and with reminder 1? Name reminder 0 as the reference level
and convert the reminder odds ratio at that named baseline risk into a
risk ratio and a risk difference. Please write R code (base R only,
glm with family binomial) and Python code (pandas, numpy and
statsmodels) that first prints the row count and the missing values in
each column, then fits the model on complete cases and prints the
numbers above. Also print the mean, standard deviation and median of
hours in the analysed rows, stating the standard-deviation denominator
and the quantile method each tool uses by default. There is no
randomness, so no seed is needed. Check the assumptions you can check
from the file, including that complete, reminder are coded 0 or 1 and
that no analysed row has a blank, and state what you cannot check,
including linearity of prior and hours on the log-odds scale and any
confounding. Report computed results, interpretation and assumptions
in separate sections. Do not use causal verbs such as "makes",
"raises" or "works": reminder was not assigned, so report association
only and do not recommend a rollout. Append the five-clause contract
from Topic 1.4 after this prompt and follow it.
```

## Five-clause contract (verbatim, Topic 1.4)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the cause
and fix only that line, then rerun and show the row count and missing
values again before any model output.
2. Explain each line of this code, naming every default argument,
especially the reference level, the Wald interval method, the
standard-deviation denominator and the quantile method for the median.
3. Refit the same model and also report a profile-likelihood 95
percent interval for the reminder odds ratio beside the Wald interval.
State which method each interval uses and whether the verdict changes.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every number, and
list any default that makes the two outputs differ.
5. Rewrite your interpretation as the five memo lines Measured,
Missing, Comparison, Supported and Not supported, using only the
numbers already computed, naming the baseline risk, and making no
causal claim and no rollout recommendation.
```

## Memo-drafting prompt

```text
Here are my recomputed values: [paste them]. Draft the five lines
Measured, Missing, Comparison, Supported and Not supported using only
these numbers. Flag any line you cannot support from them. Use no
causal verb the design cannot pay for, invent no citation, and show
the formula behind every converted number. Append the five-clause
contract from Topic 1.4 after this prompt and follow it.
```

## Transfer prompt

```text
I am a student transferring the Elective E2 memo method to a new
synthetic teaching file after submitting the post-check. Use Copilot
with my CUHK account and only the attached file. The file is
transfer_workshop_synthetic.csv (scoped: E2_15/transfer_workshop_synthetic.csv) with 180 rows, one row per synthetic
student. Columns: student_id (integer id), prior (numeric prior mark,
blank if missing), attended (1 if the student attended a workshop, 0
if not; attendance was not assigned) and submitted (1 if the student
submitted on time, 0 if not). I expect 5 blanks in prior; please
confirm the rows and missing values first. Question: in a logistic
regression of submitted on prior and attended, what is the odds ratio
for attended with a 95 percent Wald confidence interval on the
log-odds scale, with attended 0 as the reference level, and what are
the predicted risks at prior 62 with attended 0 and attended 1?
Convert the odds ratio at that named baseline into a risk ratio and a
risk difference. Please write R code (base R only, glm with family
binomial) and Python code (pandas, numpy and statsmodels) that first
prints the row count and missing values, then fits the model on
complete cases. Also print the standard deviation and median of prior
in the analysed rows, stating each tool default. There is no
randomness, so no seed is needed. State the assumptions you can and
cannot check. Report results, interpretation and assumptions
separately. Do not use causal verbs: attendance was not assigned.
Append the five-clause contract from Topic 1.4 and follow it.
```

## Prompt card

```text
Prompt card: auditing an odds-ratio claim (post-submission use only).
Role: I am a student writing an audit memo. Use Copilot with my CUHK
account and only the attached synthetic or approved open file.
Data: file [name], [n] rows, one row per [unit]. Columns: [name, type,
unit and missing-value code for each column]. Design: [assigned or
not assigned; reference level].
First print the row count and missing values in each column, then fit
[outcome] on [predictors] by logistic regression in R (base R, glm,
family binomial) and Python (pandas, numpy, statsmodels).
Report odds ratios with 95 percent Wald intervals on the log-odds
scale, predicted risks on this grid [grid], and the conversion of
each odds ratio at the named baseline risk [baseline] into a risk
ratio and a risk difference. State the standard-deviation denominator
and quantile method for any summary. No randomness, so no seed is
needed [or: seed is ...]. Check the assumptions you can check and
state those you cannot. Separate results, interpretation and
assumptions. No causal verb unless the design assigned the treatment.
Append the five-clause contract from Topic 1.4 and follow it. End by
drafting Measured, Missing, Comparison, Supported, Not supported
from the computed numbers only.
```


---

## topics/E2/E2_2/prompts/prompts.md

# E2.2 prompts (source only; students copy from slides)

## Prompt 1

```text
I am a non-statistics major analysing a synthetic cross-sectional survey. The file e2_commute_synthetic.csv has 240 rows and variables residence (hall/home, nominal), mode (MTR/bus/walk, nominal), satisfaction (ordinal 1-5) and late (binary 0/1, 1 = late); there are no missing-value codes. Question: how should each response type be summarised? Please write R code (base R) and Python code (pandas) that first print the number of rows and missing cells, then give the proportion late with its denominator, the full satisfaction distribution with cumulative counts, median category and share scoring 4-5, any mean of satisfaction codes labelled as a mean of codes, and counts for mode with no mean of mode codes. Give computed results, interpretation and assumptions in separate sections, with no causal language. Name every default you use. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.
```

## Prompt 2

```text
I am a non-statistics major analysing a synthetic cross-sectional survey. The file e2_commute_synthetic.csv has 240 rows and variables residence (hall/home, nominal), mode (MTR/bus/walk, nominal), satisfaction (ordinal 1-5) and late (binary 0/1); there are no missing-value codes, and neither margin was fixed by the design. Question: how does commute mode differ by residence? Please write R code (base R) and Python code (pandas) that first print the number of rows and missing cells, then give the residence-by-mode counts, the ROW percentages within residence, and separately the COLUMN percentages within mode, each labelled with its conditioning direction. Then show, for cells 30/170 versus 50/150, how doubling the event column changes the two risks and risk ratio but not the odds ratio. Give computed results, interpretation and assumptions in separate sections, with no causal language. Name every default you use. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.
```

## Prompt 3

```text
I am a non-statistics major analysing [synthetic/open] data in [file], with [n] rows; [var1] is [binary/nominal/ordinal/count, unit], [var2] is [type/unit], missing codes are [codes/none], and the sampling scheme fixed [group sizes / outcome counts / only n]. My question is [question]. Please write R code (base R) and Python code (pandas) that first print rows and missing cells, then give counts and percentages conditioned on [rows/columns, named explicitly], summaries that respect each response type (no mean of nominal codes; ordinal distribution and median category before any mean of codes; counts divided by exposure), and only the summaries my sampling scheme can estimate (odds ratio only if outcome-sampled). Give results, interpretation and assumptions separately, with no causal language unless the design supports it. Name every default. There is no randomness, so no seed is needed [or: set seed ...]. The five-clause prompt contract (Topic 1.4) applies.
```


---

## topics/E2/E2_3/prompts/prompts.md

# Topic E2.3 prompts (source file; students copy from the slides)

Synthetic or approved open data only, on your CUHK Copilot account. Paste the five-clause prompt contract (Topic 1.4) first; each prompt below also restates it.

## Weak prompt (do not use)

> Is there a relationship? Give me the p-value and how many times as likely.

It names no file, no counts, no measure and no method, and it invites an odds ratio to be read as a risk ratio.

## Improved prompt: risk difference and risk ratio

```text
I am a non-statistics major analysing a synthetic randomised trial.
The file reminder_trial_synthetic.csv (scoped: E2_3/reminder_trial_synthetic.csv) has 2 rows (Reminder, Control)
and variables group (category), missed and attended (counts of
patients, 200 per row, total n=400, no missing-value codes).
Question: how much do reminders change the risk of missing an
appointment? Please write R code (base R) and Python code (pandas,
scipy) that first print the number of rows, missing cells and total
n, then report both risks with denominators, the risk difference in
percentage points with an unpooled Wald 95 percent confidence
interval and a Newcombe interval, the risk ratio with a Wald
interval on the log scale, and a two-proportion test stating
whether Yates correction is on or off and whether the standard
error is pooled. Name every method and default. Give computed
results, interpretation and assumptions in separate sections. Do
not describe any odds ratio as "times as likely". There is no
randomness, so no seed is needed. The five-clause prompt contract
(Topic 1.4) applies: use only the attached file and report rows,
columns and missing values first; show the code for every number;
separate results, interpretation and assumptions; no causal
language beyond the randomised design and no introduced sources;
end with three checks a human should perform.
```

## Improved prompt: odds and odds ratio

```text
I am a non-statistics major analysing a synthetic randomised trial.
The file reminder_trial_synthetic.csv (scoped: E2_3/reminder_trial_synthetic.csv) has 2 rows (Reminder, Control)
and variables group (category), missed and attended (counts 30/170
versus 50/150, total n=400, no missing-value codes). Question: what
are the odds of missing in each group, and what is the odds ratio?
Please write R code (base R) and Python code (pandas, scipy) that
first print the number of rows, missing cells and total n, then
report both odds, the sample odds ratio with a Wald 95 percent
confidence interval on the log scale, and Fisher exact test with
its two-sided definition. In R also report the exact conditional
odds-ratio estimate and interval from fisher.test, labelled as
such, and explain how it differs from the sample odds ratio. Give
computed results, interpretation and assumptions in separate
sections, and never call the odds ratio a risk ratio or "times as
likely". There is no randomness, so no seed is needed. The
five-clause prompt contract (Topic 1.4) applies: use only the
attached file and report rows, columns and missing values first;
show the code for every number; separate results, interpretation
and assumptions; no causal language beyond the randomised design
and no introduced sources; end with three checks a human should
perform.
```

## Improved prompt: NNT and OR approximates RR

```text
I am a non-statistics major analysing two 2 by 2 tables. The file
reminder_trial_synthetic.csv (scoped: E2_3/reminder_trial_synthetic.csv) has 2 rows (Reminder, Control) with
missed/attended counts 30/170 versus 50/150 (n=400, no missing
codes), and stent_trial_counts.csv has 2 rows (Stent, Control) with
stroke/no-stroke counts 45/179 versus 28/199 (n=451, no missing
codes). Questions: what are the number needed to treat and number
needed to harm, with baseline risks stated, and how far does the
odds ratio drift from a fixed risk ratio of 2 as baseline risk
grows? Please write R code (base R) and Python code (pandas, scipy)
that first print rows, missing cells and total n for each file,
then compute the risk difference, invert its unpooled Wald 95
percent interval for the NNT interval, tabulate the odds ratio at
risk ratio 2 for baseline risks 0.01, 0.05, 0.10, 0.25 and 0.40,
and run Fisher exact test on the stent table. Name every method.
Give results, interpretation and assumptions separately. There is
no randomness, so no seed is needed. The five-clause prompt
contract (Topic 1.4) applies: use only the attached files and
report rows, columns and missing values first; show the code for
every number; separate results, interpretation and assumptions; no
causal language beyond the randomised designs and no introduced
sources; end with three checks a human should perform.
```

## Follow-up prompts

1. Debug: "Here is the exact error message: [paste it]. Explain what it means and give corrected code, showing what changed."
2. Assumptions/defaults: Follow-up prompt: "Now switch Yates correction off, add a
Newcombe interval for the risk difference, and show me exactly
which numbers changed and why."
3. Cross-check: "Repeat the same analysis in the other language with Yates off in both, and list any number that differs."

## Prompt card

```text
I am a non-statistics major analysing [synthetic/open] data in
[file], with [n] rows; [group] is [category], [event] and
[non-event] are counts [a/b versus c/d], and missing codes are
[codes/none]. My question is [question]. Please write R code (base
R) and Python code (pandas, scipy) that first print rows, missing
cells and total n, then report both risks with denominators, the
risk difference in percentage points, the risk ratio, the odds in
each group, the odds ratio labelled as an odds ratio, and the
number needed to treat or harm with its baseline risk. Name the
method for every interval and test (unpooled Wald, Newcombe, Wald
on the log scale, exact conditional, pooled or unpooled, Yates on
or off). State that no seed is needed unless simulation is used.
Give results, interpretation and assumptions separately, with no
causal language unless the design supports it, and never call an
odds ratio "times as likely". The five-clause prompt contract
(Topic 1.4) applies.
```


---

## topics/E2/E2_4/prompts/prompts.md

# Topic E2.4 prompts (Copilot, CUHK account; synthetic data only)

Source copy of the copy-ready plain-text prompts shown on the slides
(including the "Copy-ready prompts" appendix). Keep in sync with
content.tex; students copy from the slides.

## Contract
Five-clause prompt contract (Topic 1.4), paste verbatim before the task prompt:
1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## 1. Cohort and case-control estimands (E2.4.1)
I am a non-statistics major analysing synthetic data with Copilot (CUHK account). File drinks_cohort_synthetic.csv: 2000 rows, cohort design, 5-year follow-up; daily_sugary_drinks (binary 0/1, 1 = daily) and new_diabetes (binary 0/1, 1 = new diagnosis); no missing-value codes. File drinks_casecontrol_synthetic.csv: 584 rows sampled on outcome from the same cohort (all cases, one quarter of non-cases); daily_sugary_drinks (0/1) and case (0/1); no missing codes. Question: which effect measures does each design estimate? Please write R code (base R) and Python code (pandas, scipy) that first print rows and missing cells for each file, then for the cohort give risks, risk difference with unpooled Wald 95 percent CI, risk ratio and odds ratio with log-scale Wald 95 percent CIs, number needed to harm from the risk difference, Pearson chi-square with Yates correction off and on, and Fisher exact test; for the case-control file give only the odds ratio and show the naive risks labelled as sampling artefacts. Name every method and default. Give results, interpretation and assumptions separately, with no causal language, because exposure was not assigned. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.

Weak version: "Analyse drinks_casecontrol_synthetic.csv and tell me
the risk in each group."
Follow-ups: (a) "Which margin did each design fix, and which measures
does that licence?" (b) "Rewrite in the other language with Yates off
in both." (c) "Explain why the odds ratio is identical in the two
files."

## 2. Prevalence, incidence and person-time (E2.4.2)
I am a non-statistics major analysing synthetic data with Copilot (CUHK account). File person_time_synthetic.csv: 2 rows (daily, not_daily); group (category), new_cases (count) and person_years (person-years at risk); no missing-value codes. File prevalence_survey_synthetic.csv: 1 row; existing_cases (count, 46) and population (count, 1000); no missing codes. File prevalence_scenarios_synthetic.csv: 3 rows; scenario (category), incidence_per_1000_year (rate per 1000 person-years) and mean_duration_years (years); no missing codes. Question: how do incidence rates, prevalence and duration relate? Please write R code (base R) and Python code (pandas, scipy) that first print rows and missing cells, then give incidence rates per 1000 person-years, the rate ratio with log-scale Wald 95 percent CI based on the case counts, prevalence with Wilson score 95 percent CI, and for each scenario the exact prevalence from prevalence odds equals incidence times duration, beside the rare-disease approximation. Name every method and default, and keep prevalence (a proportion) separate from incidence (new cases per person-time). Give results, interpretation and assumptions separately, with no causal language. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.

Weak version: "Diabetes is up to 4.76%; how many new cases is that?"
Follow-ups: (a) "What steady-state assumption does prevalence odds =
ID need?" (b) "Plot the three scenario prevalences." (c) "Rewrite in
the other language."

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file], with [n] rows; [exposure] is [type/unit], [outcome] is [type/unit], missing codes are [codes/none], and my design is [cohort sampled on exposure / case-control sampled on outcome / cross-sectional snapshot], with follow-up [period/person-time/none]. My question is [question]. Please write R code (base R) and Python code (pandas, scipy) that first print rows and missing cells, then report only the measures my design estimates: [risks, risk difference, risk ratio, odds ratio, number needed to harm / odds ratio only / prevalence contrasts / incidence rates], each with a named 95 percent CI method, and any test with Yates correction and exact-test definition stated. Give results, interpretation and assumptions separately, with no causal language unless exposure was assigned. Name every default. There is no randomness, so no seed is needed [or: set seed ...]. The five-clause prompt contract (Topic 1.4) applies.


---

## topics/E2/E2_5/prompts/table_tests_prompts.md

# E2.5 copy-ready prompts (source file; students copy from the slides)

Paste the five-clause prompt contract (Topic 1.4) first, then the improved
prompt. Copilot (CUHK account); synthetic or approved open data only.

## Weak prompt, independent tables (do not use)
Did the review session work? Analyse these tables and tell me if it is significant.

## Improved prompt, independent tables (E2.5.1)
I am a non-statistics major analysing synthetic teaching data about a review session and a canteen tasting. The file 'review_session_synthetic.csv' has 200 rows and 3 columns: 'student_id' (1 to 200), 'attended' (yes for 120 students, no for 80) and 'passed' (1 or 0); attendance was self-selected, not assigned. The file 'tasting_synthetic.csv' has 16 rows and 3 columns: 'student_id' (1 to 16), 'group' (sample or control, 8 students each) and 'prefer_new' (1 or 0). There are no missing-value codes in either file. My questions are: is passing associated with attendance, and is preferring the new recipe associated with receiving a sample?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, both 2 by 2 tables and the expected counts first; (2) for the review table runs Pearson's chi-square test with no Yates continuity correction and also with the Yates correction, labelling which is each program's default; (3) runs Fisher's exact test, two-sided, on both tables; (4) reports the sample odds ratio with a Wald log-scale 95 percent interval and the conditional odds ratio with its exact 95 percent interval, naming each method; (5) reports the risk difference with an unpooled Wald 95 percent interval and Cramer's V from the uncorrected Pearson statistic. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not use causal language, because attendance was self-selected. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, independent tables
1. Debugging: 'My R and Python p-values for the review table differ: 0.003441 against 0.002028. Explain which default caused this and show me the code that makes both programs compute the same named test.'
2. 'Explain every default in this code, especially correct in R chisq.test, correction in scipy chi2_contingency, and why R fisher.test and scipy fisher_exact report different odds ratios for the tasting table.'
3. 'Check the assumptions: the tasting table has expected counts of 4.5 and 3.5. Which test should be primary there, and what changes if I ask for a one-sided Fisher test instead of two-sided?'

## Weak prompt, matched pairs (do not use)
Did the pass rate improve significantly after the workshop? Compare the before and after percentages.

## Improved prompt, matched pairs (E2.5.2)
I am a non-statistics major analysing synthetic teaching data from a workshop study. The file 'workshop_synthetic.csv' (scoped: E2_5/workshop_synthetic.csv) has 100 rows and 3 columns: 'student_id' (1 to 100), 'before_pass' (1 or 0) and 'after_pass' (1 or 0); each student was measured twice, so the data are paired, and there was no control group. There are no missing-value codes. My question is: did the pass rate change from before the workshop to after it?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows, missing cells, the paired 2 by 2 table and the discordant counts first; (2) runs McNemar's test in its exact binomial form, two-sided, as the primary analysis; (3) also prints the asymptotic McNemar statistic with no Yates correction and with the Yates correction, labelling each program's default; (4) reports the matched odds ratio with an exact 95 percent interval and a Wald log-scale interval, naming each method; (5) does not pool before and after as independent samples. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not claim the workshop caused any change, because there was no control group. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, matched pairs
1. Debugging: 'My matched odds ratio came out as 0.3333 instead of 3. Explain how the table orientation or the order of the discordant counts could flip it, and show me the check that catches this.'
2. 'Explain every default in this code, especially correct in R mcnemar.test and exact and correction in statsmodels mcnemar, and why the exact and asymptotic p-values differ here.'
3. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating that the same 100 students were measured twice, giving the discordant counts, and not claiming the workshop caused the change.'

## Method-transfer prompt (campaign exercise)
I am a non-statistics major analysing synthetic teaching data from a residents' campaign survey. The file 'transfer_campaign_synthetic.csv' has 90 rows and 3 columns: 'resident_id' (1 to 90), 'before_support' (1 or 0) and 'after_support' (1 or 0); each resident was surveyed twice, so the data are paired, and there was no control group. There are no missing-value codes. My question is: did support change from before the campaign to after it?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows, missing cells, the paired 2 by 2 table and the discordant counts first; (2) runs McNemar's test in its exact binomial form, two-sided, as the primary analysis, and also prints the asymptotic version with no Yates correction and with the Yates correction, labelling each default; (3) reports the matched odds ratio with an exact 95 percent interval, naming the method, and names one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not claim the campaign caused any change. Follow the five-clause prompt contract pasted above.

## Prompt card: independent 2 by 2 table
I am a non-statistics major analysing [synthetic or approved open] data on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([group A] or [group B], [n] each) and '[outcome]' (1 or 0); missing codes are [codes/none]. The groups are independent and [assigned or self-selected]. My question is: is [outcome] associated with [group]?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints rows, missing cells, the 2 by 2 table and expected counts first; (2) runs Pearson's chi-square test stating whether the Yates correction is applied, and Fisher's exact test, two-sided, if any expected count is small; (3) reports the sample odds ratio with a Wald log-scale 95 percent interval, the conditional odds ratio with its exact interval, the risk difference with an unpooled Wald interval, and Cramer's V, naming every method. State whether randomness is used, and set a seed if it is. Present results, interpretation and assumptions separately, and use causal language only if the design assigned the groups. Follow the five-clause prompt contract pasted above.

## Prompt card: matched pairs
I am a non-statistics major analysing [synthetic or approved open] paired data on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[before]' (1 or 0) and '[after]' (1 or 0); each unit was measured twice and there was [a control group or no control group]. Missing codes are [codes/none]. My question is: did [outcome] change from before to after?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints rows, missing cells, the paired 2 by 2 table and the discordant counts first; (2) runs McNemar's test in its exact binomial form, two-sided, and also the asymptotic version with and without the Yates correction, labelling each default; (3) reports the matched odds ratio with an exact 95 percent interval and a Wald log-scale interval, naming every method, and never pools before and after as independent samples. State whether randomness is used, and set a seed if it is. Present results, interpretation and assumptions separately, and claim causation only if the design supports it. Follow the five-clause prompt contract pasted above.


---

## topics/E2/E2_6/prompts/tutorials_prompts.md

# Topic E2.6 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.4); synthetic or approved open data only.

## Weak prompt (do not use)

Which tutorial programme is better? Analyse this data and tell me which one to expand.

## Improved prompt (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset comparing two tutorial programmes. The file 'tutorials_synthetic.csv' (scoped: E2_6/tutorials_synthetic.csv) has 480 rows and 4 columns: 'student_id' (1 to 480), 'programme' (A or B, 240 students each), 'prior_band' (high or low, measured before the programme started) and 'passed' (1 for pass, 0 for fail); there are no missing-value codes. Students chose their programme, so it was not randomised. My question is: which programme is associated with higher pass rates once prior band is taken into account, and does the pooled answer agree?

Please write R code (base R) and Python code (pandas, statsmodels) that: (1) prints rows, programme-by-band counts and missing cells first; (2) prints pass counts and rates pooled and within each band; (3) prints the crude odds ratio (A versus B), stratum odds ratios, and Mantel-Haenszel common odds ratio with 95 percent Robins-Breslow-Greenland interval; (4) prints the Cochran-Mantel-Haenszel test with and without continuity correction, naming each program's default, plus a Breslow-Day homogeneity check; (5) fixes row and column order explicitly (A versus B, pass before fail). There is no randomness, so no seed is needed. Present results, interpretation and assumptions separately. State whether crude and adjusted conclusions agree; if not, explain using group composition. No causal language: programme was not randomised. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my error message: [paste it]. Explain it, give corrected code showing what changed, and check whether row or column order flipped the odds ratio to its reciprocal.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R correct in mantelhaen.test and the ordering that xtabs and crosstab choose.'
3. 'Check assumptions: stratum odds ratios are 2.25 and 1.71 and one cell has only 4 students. Is one common odds ratio defensible, and what else should I report?'
4. 'Produce a bar chart of pass rates by programme within each band and pooled, in both R and Python so I can cross-check, and mark the group sizes.'
5. 'Rewrite the interpretation in one sceptical-reader sentence: programme not randomised, prior band measured first, interval not just point estimate.'

## Method-transfer prompt (bus routes; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset comparing two bus routes. The file 'transfer_bus_synthetic.csv' has 400 rows and 4 columns: 'trip_id' (1 to 400), 'route' (X or Y, 200 trips each), 'period' (peak or offpeak) and 'on_time' (1 for on time, 0 for late); there are no missing-value codes. Trips were observed, not randomised. My question is: which route is associated with higher on-time rates once period is taken into account, and does the pooled answer agree?

Please write R code (base R) and Python code (pandas, statsmodels) that: (1) prints the number of rows, the route-by-period counts and missing cells first; (2) prints on-time counts and rates pooled and within each period; (3) prints the crude odds ratio (X versus Y), the two stratum odds ratios, and the Mantel-Haenszel common odds ratio with a 95 percent Robins-Breslow-Greenland confidence interval, naming one default that differs between R and Python; (4) prints the Cochran-Mantel-Haenszel test with and without the continuity correction. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not use causal language. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset comparing [group 1] with [group 2]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([level 1] or [level 2], [n] each), '[stratum]' ([levels], measured before [group] could act) and '[outcome]' (1 for [event], 0 otherwise); missing codes are [codes/none]. [How groups were formed; randomised or not.] My question is: which group is associated with higher [outcome] rates once [stratum] is taken into account, and does the pooled answer agree?

Please write R code (base R) and Python code (pandas, statsmodels) that: (1) prints the number of rows, the group-by-stratum counts and missing cells first; (2) prints event counts and rates pooled and within each stratum; (3) prints the crude odds ratio ([group 1] versus [group 2]), the stratum odds ratios, and the Mantel-Haenszel common odds ratio with a 95 percent Robins-Breslow-Greenland confidence interval; (4) prints the Cochran-Mantel-Haenszel test with and without the continuity correction, naming which is each program's default, and a homogeneity check; (5) fixes the row and column order explicitly. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. State whether the crude and adjusted conclusions agree, and if not, explain using group composition. Use causal language only if the design licenses it. Follow the five-clause prompt contract pasted above.


---

## topics/E2/E2_7/prompts/pass_logistic_prompts.md

# Topic E2.7 prompts (source only; students copy from the PDF appendix)

Paste the five-clause prompt contract (Topic 1.4) first, then the improved
prompt. Synthetic or approved open data only; Copilot CUHK account.

## Weak prompt (do not use)

Does attending tutorials help students pass? Analyse this data and tell me
how much more likely they are to pass.

## Improved prompt (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset about
passing a university module. The file 'pass_synthetic.csv' has 240 rows and
3 columns: 'hours' (study hours per week, numeric), 'tutorial' (1 if the
student attends tutorials, 0 if not, so 0 is the reference level) and
'pass' (1 if the student passes, 0 if not); there are no missing-value
codes. Tutorial attendance was chosen by the students, not assigned, so
this is observational. My question is: how is the probability of passing
associated with study hours and tutorial attendance?

Please write R code (base R, MASS for profile intervals) and Python code
(pandas, statsmodels) that fits a logistic regression of pass on hours and
tutorial and: (1) prints the number of rows, missing cells and the
tutorial-by-pass counts first; (2) prints coefficients, standard errors, z
statistics, p-values and AIC; (3) prints odds ratios with 95 percent
confidence intervals, naming the method each time - Wald intervals in both
languages and profile-likelihood intervals in R; (4) prints predicted
probabilities at hours 2, 6 and 10 for both tutorial values, and a 95
percent interval for the predicted probability at hours 6 built on the
log-odds scale and then transformed. State the reference level, state
whether the intercept is added automatically or explicitly, and state what
type of prediction each function returns. There is no randomness, so no
seed is needed. Present computed results, interpretation and assumptions in
separate sections. Never convert an odds ratio into a probability or
'likelihood' statement, and use no causal language, because attendance was
not assigned. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it
means and give me corrected code, showing what changed - and check whether
the intercept was included and whether the tutorial reference level is 0.'
2. 'Explain each line of this code, and tell me what every default argument
does - especially R confint versus confint.default, the statsmodels
intercept, and predict type link versus response.'
3. 'Check the assumptions: is there any sign of separation, are the Wald and
profile-likelihood intervals close, and what would a large gap between them
warn about? Set and state a seed if any check uses randomness.'
4. 'Plot the fitted probability against hours for both tutorial values, in
both R and Python so I can cross-check, and mark the predicted
probabilities at hours 2, 6 and 10.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader
would accept, reporting odds ratios as odds, giving predicted
probabilities, and using no causal verb.'

## Method-transfer prompt (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset about
submitting coursework on time. The file 'transfer_ontime_synthetic.csv' has
200 rows and 3 columns: 'planning' (planning hours per week, numeric),
'reminder' (1 if the student uses deadline reminders, 0 if not, so 0 is the
reference level) and 'ontime' (1 if the coursework is submitted on time, 0
if not); there are no missing-value codes. Reminder use was chosen by the
students, not assigned, so this is observational. My question is: how is
the probability of submitting on time associated with planning hours and
reminder use?

Please write R code (base R, MASS for profile intervals) and Python code
(pandas, statsmodels) that fits a logistic regression of ontime on planning
and reminder and: (1) prints the number of rows, missing cells and the
reminder-by-ontime counts first; (2) prints coefficients, standard errors,
z statistics, p-values and AIC; (3) prints odds ratios with 95 percent
confidence intervals, naming the method each time - Wald intervals in both
languages and profile-likelihood intervals in R - and names one default
that differs between R and Python; (4) prints predicted probabilities at
planning 1, 3 and 5 for both reminder values. State the reference level and
whether the intercept is added automatically or explicitly. There is no
randomness, so no seed is needed. Present computed results, interpretation
and assumptions in separate sections, finish with a one-sentence C.R.O.S.S.
audit, never convert an odds ratio into a probability statement, and use no
causal language. Follow the five-clause prompt contract pasted above.

## Prompt card (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset about
[outcome context]. The file '[file]' has [rows] rows and [columns] columns:
'[continuous]' ([definition and units], numeric), '[binary]' (1 if
[condition], 0 if not, so 0 is the reference level) and '[outcome]' (1 if
[event], 0 if not); missing codes are [codes/none]. [State whether the
binary variable was assigned or chosen, so the design is experimental or
observational.] My question is: how is the probability of [event]
associated with [continuous] and [binary]?

Please write R code (base R, MASS for profile intervals) and Python code
(pandas, statsmodels) that fits a logistic regression of [outcome] on
[continuous] and [binary] and: (1) prints the number of rows, missing cells
and the [binary]-by-[outcome] counts first; (2) prints coefficients,
standard errors, z statistics, p-values and AIC; (3) prints odds ratios
with 95 percent confidence intervals, naming the method each time - Wald
intervals in both languages and profile-likelihood intervals in R; (4)
prints predicted probabilities at [grid values] for both [binary] values,
and a 95 percent interval for one predicted probability built on the
log-odds scale and then transformed. State the reference level, state
whether the intercept is added automatically or explicitly, and state what
type of prediction each function returns. State whether randomness is used,
and set a seed if it is. Present computed results, interpretation and
assumptions in separate sections. Never convert an odds ratio into a
probability or 'likelihood' statement, and use causal language only if the
design assigned the treatment. Follow the five-clause prompt contract
pasted above.


---

## topics/E2/E2_8/prompts/prompts.md

# Topic E2.8 prompts (source file; students copy from the slides)

## Weak grid prompt (do not use)

```text
Predict the pass probability for a student who attends tutorials and
tell me how much tutorials raise the pass probability.
```

## Improved grid prompt

```text
You are a statistics tutor helping me compute predicted
probabilities from a logistic regression. Use Copilot with
my CUHK account and only the attached synthetic file
pass_synthetic.csv. Do not use any real data.
The file has 240 rows, one per synthetic student, and three
columns: hours (study hours per week, numeric), tutorial
(1 = attends tutorials, 0 = does not; 0 is the reference
level) and pass (1 = passed, 0 = did not pass; this is the
positive class). There are no missing-value codes; report
any missing values you find instead of dropping rows.
First print the rows and columns you read, the missing
values in each column, the number who passed and the
number who attended tutorials.
Then fit a logistic regression of pass on hours and
tutorial. Report the three coefficients with standard
errors, and the odds ratio for tutorial with a Wald 95
percent confidence interval, naming the Wald method.
Then predict on a grid: hours equal to 2, 6 and 10, each
with tutorial equal to 0 and to 1. For every grid row
report hours, tutorial, the linear predictor eta on the
log-odds scale, and the predicted probability p. State
explicitly which scale each column is on, and check that
every p lies between 0 and 1 and that p equals
1 / (1 + exp(-eta)).
Write runnable code in R (base R only, glm with family
binomial) and in Python (pandas, numpy and statsmodels
Logit), and show the actual output of each. In R state
whether predict uses type "link" or type "response"; in
Python state that the default prediction is a probability
and show how you obtained eta. There is no randomness in
this task, so no seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, because
tutorial attendance was not assigned. Do not describe the
odds ratio as a percentage increase in probability.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.
```

## Weak baseline prompt (do not use)

```text
The odds ratio is 2.44, so how much will the pass rate go up if
everyone attends tutorials? Give me one number.
```

## Improved baseline prompt

```text
You are a statistics tutor helping me turn an odds ratio
into probability differences. Use Copilot with my CUHK
account and only the attached synthetic file
pass_synthetic.csv. Do not use any real data.
The file has 240 rows, one per synthetic student, and three
columns: hours (study hours per week, numeric), tutorial
(1 = attends tutorials, 0 = does not; 0 is the reference
level) and pass (1 = passed, 0 = did not pass). There are
no missing-value codes; report any missing values you
find instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, and the numbers who passed and who
attended tutorials. Then fit a logistic regression of
pass on hours and tutorial and report the coefficients.
Using the fitted tutorial odds ratio, take baseline
probabilities 0.02, 0.10, 0.20, 0.50, 0.80 and 0.95. For
each baseline convert to odds, multiply the odds by the
odds ratio, convert back to a probability, and report the
new probability, the gain in percentage points and the
risk ratio. Never multiply a probability by the odds
ratio.
Then compute the average predicted difference: predict
every one of the 240 rows twice, once with tutorial set
to 0 for all rows and once with tutorial set to 1 for all
rows, holding hours at each row's observed value. Report
the two mean predicted probabilities and their difference
in percentage points. Label it a model-implied average
difference, not a causal effect.
Write runnable code in R (base R only, glm with family
binomial) and in Python (pandas, numpy and statsmodels
Logit), and show the actual output of each. State the
prediction scale in each language. There is no randomness
in this task, so no seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, because
attendance was not assigned.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.
```

## Five-clause contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts: grid

```text
Follow-up 1: Add hours equal to 4 and 8 to the grid, with
both tutorial values, and report eta and p for the new
rows. At which hours value is the tutorial gap widest?
Follow-up 2: Add a Wald 95 percent confidence interval
for p at hours equal to 6, for both tutorial values,
computed on the eta scale and back-transformed. Name the
method and show the standard error of eta.
Follow-up 3: Refit with tutorial equal to 1 as the
reference level. Which coefficients change sign or value,
and do any of the six predicted probabilities change?
```

## Follow-up prompts: baseline

```text
Follow-up 1: Apply the same odds ratio to a baseline
probability of 0.35. What is the new probability and the
gain in percentage points, and how does it compare with
the gain at a baseline of 0.50?
Follow-up 2: Report the tutorial risk ratio at hours
equal to 2, 6 and 10 from the prediction grid. Why does
it change when the odds ratio does not?
Follow-up 3: Compute 1 divided by the average predicted
difference. Explain in one sentence why calling it a
number needed to treat would need a causal design.
```

## Method-transfer prompt

```text
You are a statistics tutor helping me compute predicted
probabilities from a logistic regression. Use Copilot with
my CUHK account and only the attached synthetic file
transfer_workshop_synthetic.csv (scoped: E2_8/transfer_workshop_synthetic.csv). Do not use any real data.
The file has 320 rows, one per synthetic workshop student,
and three columns: practice_hours (practice hours per
week, numeric), mentor (1 = has a mentor, 0 = does not;
0 is the reference level) and completed (1 = completed
the workshop, 0 = did not; this is the positive class).
There are no missing-value codes; report any missing
values you find instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, the number who completed and the
number with a mentor. Then fit a logistic regression of
completed on practice_hours and mentor. Report the
coefficients with standard errors and the odds ratio for
mentor with a Wald 95 percent confidence interval.
Then predict on a grid: practice_hours equal to 1, 5 and
9, each with mentor equal to 0 and to 1, reporting the
linear predictor eta and the predicted probability p for
every row, with the scale of each column stated. Also
compute the average predicted difference from toggling
mentor over all 320 rows, holding practice_hours at each
row's observed value, and label it model-implied.
Write runnable code in R (base R only, glm with family
binomial) and in Python (pandas, numpy and statsmodels
Logit), and show the actual output of each. State the
prediction scale and reference level in each language.
There is no randomness in this task, so no seed is
needed. Keep results, interpretation and assumptions
separate, and do not use causal language.
Append the five-clause contract from Topic 1.4 after this
prompt and follow it.
```

## Prompt card

```text
PROMPT CARD: PREDICTED PROBABILITIES
Fill in every bracket before pasting into Copilot (CUHK
account), with a synthetic or approved open file attached.
1. Role and file: "You are a statistics tutor. Use only
the attached file [name], [n] rows, one row per [unit].
Columns: [name, meaning, type, unit, missing codes]. The
positive class is [event], coded [value], and the
reference level of [indicator] is [value]."
2. Counts first: "Print rows read, missing per column,
and the counts of the outcome and the indicator before
fitting anything."
3. Model: "Fit logistic regression of [outcome] on
[predictors]. Report coefficients with standard errors
and odds ratios with Wald 95 percent intervals, naming
the Wald method."
4. Grid, both scales: "Predict at [predictor values] for
both levels of [indicator]. Report eta (log-odds) and p
(probability) for every row, state each scale, and check
p = 1 / (1 + exp(-eta)) and 0 < p < 1."
5. Baseline: "Apply the odds ratio to baselines [list]:
convert to odds, multiply, convert back. Report the new
probability, the gain in percentage points and the risk
ratio. Never multiply a probability by an odds ratio."
6. Average difference: "Toggle [indicator] for every row,
holding other predictors at observed values. Report both
mean predicted probabilities and the difference, labelled
model-implied, not causal."
7. Code and defaults: "Give runnable R (base R, glm
binomial; state predict type link or response) and
Python (pandas, statsmodels Logit; default prediction is
a probability) code with actual output. No randomness, so
no seed is needed [or: set seed ...]."
8. Scope: "Separate results, interpretation and
assumptions. No causal language unless treatment was
assigned. End with a one-sentence C.R.O.S.S. audit."
Then append the five-clause contract from Topic 1.4.
```


---

## topics/E2/E2_9/prompts/prompts.md

# Topic E2.9 prompts (source file)

Source only: students copy the prompts from the deck's copy-ready appendix slides.

## Weak prompt: model checking (for comparison only)

```text
Check my logistic regression model. Is it a good fit?
Tell me the goodness-of-fit p-value and whether I can
trust the tutorial effect.
```

## Improved prompt: model checking

```text
You are a statistics tutor helping me check a logistic
regression model. Use Copilot with my CUHK account and
only the attached synthetic file pass_synthetic.csv.
Do not use any real data.
The file has 240 rows, one per synthetic student, and
three columns: hours (weekly study hours, a number),
tutorial (1 = attended tutorials, 0 = did not) and
pass (1 = passed, 0 = did not; pass is the outcome).
There are no missing-value codes; report any missing
values you find instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, and the number of passes. Then
fit logit P(pass = 1) with predictors hours and
tutorial, and report each coefficient, standard error
and Wald p-value, naming the Wald method.
Report the ungrouped residual deviance and its degrees
of freedom, and state in one sentence why that number
is not a chi-square goodness-of-fit test here. Then
drop tutorial and report the likelihood-ratio statistic
on 1 degree of freedom, its p-value, and both AIC values.
Group the rows into 8 groups by hours band (under 4,
4 to under 7, 7 to under 10, 10 or more) crossed with
tutorial, using mean hours in each group. Fit the same
model to the grouped counts and report the grouped
deviance and Pearson chi-square, each on 5 degrees of
freedom with its p-value, plus the 8 Pearson residuals
named as Pearson residuals. Also report calibration
quintiles of 48 rows each (mean predicted probability
against observed pass rate), a likelihood-ratio test
adding hours squared, and the smallest and largest
fitted probabilities as a separation check.
Write runnable code in R (base R glm) and in Python
(pandas and statsmodels), and show the actual output
of each. State the default residual type and how
missing rows are handled in each language. There is
no randomness in this task, so no seed is needed.
Keep computed results, interpretation and assumptions
in separate sections. Do not use causal language for
tutorial attendance, and do not call the model
"correct" from any single p-value.
Append the five-clause contract from Topic 1.4 after
this prompt and follow it.
```

## Weak prompt: separation and sparse cells (for comparison only)

```text
My logistic regression gives a huge coefficient and a
p-value near 1, and my programme table has small
counts. Fix the warnings and tell me the effects.
```

## Improved prompt: separation and sparse cells

```text
You are a statistics tutor helping me diagnose
separation and sparse cells. Use Copilot with my CUHK
account and only the two attached synthetic files.
Do not use any real data.
File 1 is scholarship_synthetic.csv: 24 rows, one per
synthetic applicant, with columns score (mock score,
a number) and offer (1 = received an offer, 0 = did
not). File 2 is programme_synthetic.csv: 4 rows, one
per synthetic programme A to D, with columns
programme, pass and fail (counts of students). There
are no missing-value codes; report any missing values
you find instead of dropping rows silently.
First print the rows you read from each file and the
missing values. For file 1, tabulate offer against
score at least 70 before fitting anything, and state
whether the outcomes are separated. Then fit logit
P(offer = 1) on score, quote every warning word for
word, and report the coefficient, standard error and
Wald p-value labelled as untrustworthy under
separation. Report the log-likelihood at fixed slopes
1, 2, 4, 8 and 16 per 10 score points, centred at 70.
Check whether a Firth penalised fit is available in
the installed software and say so honestly; do not
invent a package or a Firth number.
For file 2, report the pass rate and expected counts
for each programme, the smallest expected count, the
Pearson chi-square statistic without Yates correction
on 3 degrees of freedom with its p-value, and a
Fisher exact test if the software supports a 4 by 2
table. For programmes C against D only, report the
odds ratio with a Wald 95 percent interval and Wald
p-value, and separately the Fisher exact p-value and
exact interval, naming each method. State what
collapsing C and D into one group would gain and lose.
Write runnable code in R (base R only) and in Python
(pandas, statsmodels and scipy), and show the actual
output of each. State the Yates-correction default in
each language. There is no randomness in this task,
so no seed is needed.
Keep computed results, interpretation and assumptions
in separate sections. Do not use causal language, and
never quote a runaway Wald p-value as evidence of no
association.
Append the five-clause contract from Topic 1.4 after
this prompt and follow it.
```

## Five-clause contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts: model checking

```text
Follow-up 1: Repeat the grouped residuals as deviance
residuals instead of Pearson residuals. Which group is
now largest, and what do the two sums of squared
residuals equal?
Follow-up 2: Use calibration deciles of 24 rows instead
of quintiles of 48. Which decile looks worst, and how
much of that could be binomial noise in 24 rows?
Follow-up 3: Refit the model leaving out the 11
students with 10 or more hours who attended tutorials.
How far do the coefficients move, and should that group
be deleted? Explain.
```

## Follow-up prompts: separation and sparse cells

```text
Follow-up 1: For programmes C against D, switch the
Yates continuity correction on and off in the Pearson
chi-square test. How far does the p-value move, and
which value should be reported for these counts?
Follow-up 2: Collapse programmes C and D and repeat
the Pearson and Fisher exact tests. Why do the
p-values become large, and what question changed?
Follow-up 3: A classmate deletes score from the
scholarship model to remove the warning. Explain what
finding that deletion hides, and write the honest
two-sentence report instead.
```

## Method-transfer prompt (Exercise 7)

```text
You are a statistics tutor helping me check a logistic
regression model. Use Copilot with my CUHK account and
only the attached synthetic file
transfer_mooc_synthetic.csv. Do not use any real data.
The file has 160 rows, one per synthetic online-course
learner, and three columns: videos (videos watched, a
whole number), mentor (1 = had a mentor, 0 = did not)
and completed (1 = completed the course, 0 = did not;
completed is the outcome). There are no missing-value
codes; report any missing values you find instead of
dropping rows silently.
First print the rows and columns you read, the missing
values in each column, and the number of completions.
Then fit logit P(completed = 1) with predictors videos
and mentor, and report each coefficient, standard
error and Wald p-value, naming the Wald method.
Report the ungrouped residual deviance and its degrees
of freedom, and state why it is not a chi-square
goodness-of-fit test. Group the rows into 6 groups by
videos band (under 12, 12 to 21, 22 or more) crossed
with mentor, using mean videos in each group, and
report the grouped deviance and Pearson chi-square on
3 degrees of freedom with p-values, plus the 6 Pearson
residuals. Also report calibration quintiles, a
likelihood-ratio test adding videos squared, and the
smallest and largest fitted probabilities.
Write runnable code in R (base R glm) and in Python
(pandas and statsmodels), and show the actual output
of each. State one default or missing-value difference
between the two languages. There is no randomness in
this task, so no seed is needed.
Keep computed results, interpretation and assumptions
in separate sections. Do not use causal language for
having a mentor. Finish with a one-sentence C.R.O.S.S.
audit of your own output.
Append the five-clause contract from Topic 1.4 after
this prompt and follow it.
```

## Prompt card: checking a logistic model

```text
PROMPT CARD: CHECKING A LOGISTIC MODEL
Fill in every bracket before pasting into Copilot
(CUHK account), with a synthetic or approved open
file attached.
1. Role and file: "You are a statistics tutor. Use
only the attached file [name], [n] rows, one row per
[unit]. Columns: [name, meaning, type, unit, missing
codes]. The outcome is [event], coded [value]."
2. Counts first: "Print rows read, missing per column
and the number of events. Report events per predictor
before quoting any coefficient."
3. Deviance: "Report the ungrouped deviance and df
and state why it is not a chi-square goodness-of-fit
test. Then group into [groups] and report grouped
deviance and Pearson chi-square with df and p-values."
4. Residuals and calibration: "Report grouped
residuals named by type (Pearson or deviance), and
calibration buckets of [size] rows: mean predicted
probability against observed rate."
5. Shape and separation: "Test [predictor] squared by
likelihood ratio. Report the fitted-probability range
and quote every separation warning word for word;
label Wald p-values untrustworthy under separation."
6. Sparse cells: "Report expected counts and the
smallest one. Name every method: Pearson chi-square
with or without Yates correction, Fisher exact, Wald
interval. Check Firth availability honestly."
7. Code and scope: "Give runnable R (base R) and
Python (pandas, statsmodels) code with actual output.
State residual-type and missing-row defaults. No
randomness, so no seed is needed [or: set seed ...].
Separate results, interpretation and assumptions. No
causal language. End with a one-sentence C.R.O.S.S.
audit."
Then append the five-clause contract from Topic 1.4.
```


---

## topics/E3/E3_1/prompts/prompts.md

# Topic E3.1 prompts (source only; students copy from the slides)

## weak_prompt

Is k=1 or k=25 better? Analyse the journey file and tell me the
accuracy.

## improved_prompt

I am a student checking my submitted E3.1 pre-check in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is journey_late_synthetic.csv with 200
rows, one row per journey. Columns: trip_id (text ID), split (text:
train or test, given in the file), distance_km (numeric, in
kilometres), wait_min (numeric waiting time, in minutes), and late
(0 or 1; 1 means the journey was late). The value -999 in wait_min
means missing; it is not a real wait. Question: does a
k-nearest-neighbour classifier with k=25 predict late journeys on
held-out data better than k=1, and better than always predicting
the majority class? Please write R code (base R only) and Python
code (pandas and numpy) that first prints the number of rows, the
missing count, and the analysed train and test counts, then prints
the test prevalence of late and the majority-class baseline test
accuracy. Standardise distance_km and wait_min using the training
rows only, then apply that centre and scale to the test rows; do
not use test rows to set the centre or scale. For k=1 and k=25,
report training accuracy and test accuracy, where accuracy is the
proportion of rows classified correctly. State every default you
rely on, especially the standard-deviation denominator, how
distance ties are broken, and the majority-vote rule. The split is
given and there is no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in
separate sections. These are observational journeys and nothing
was assigned, so do not use causal language and do not claim the
result holds for journeys outside this file.

## five_clause_contract

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## followup_prompts

1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the row,
missing, train and test counts again before any accuracy.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator and the tie rule.
Then rerun a clearly labelled leaky version that standardises
using all analysed rows, and report whether the test accuracies
change; explain why the leaky estimate is not honest even if the
numbers happen not to move.
3. For k=25 on the test rows, print the confusion counts (true
positives, false negatives, false positives, true negatives for
late=1), sensitivity and specificity with their definitions, and
rewrite your interpretation so it compares test accuracy with the
majority baseline, names the missing count, and makes no causal
claim.

## transfer_prompt

I am a student checking my new synthetic study in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is shuttle_late_synthetic.csv with 180
rows, one row per campus shuttle trip. Columns: trip_id
(text ID), split (text:
train or test, given in the file), distance_km (numeric, in
kilometres), wait_min (numeric waiting time, in minutes), and late
(0 or 1; 1 means the shuttle trip was late). The value -999 in wait_min
means missing; it is not a real wait. Question: does a
k-nearest-neighbour classifier with k=25 predict late shuttle trips on
held-out data better than k=1, and better than always predicting
the majority class? Please write R code (base R only) and Python
code (pandas and numpy) that first prints the number of rows, the
missing count, and the analysed train and test counts, then prints
the test prevalence of late and the majority-class baseline test
accuracy. Standardise distance_km and wait_min using the training
rows only, then apply that centre and scale to the test rows; do
not use test rows to set the centre or scale. For k=1 and k=25,
report training accuracy and test accuracy, where accuracy is the
proportion of rows classified correctly. State every default you
rely on, especially the standard-deviation denominator, how
distance ties are broken, and the majority-vote rule. The split is
given and there is no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in
separate sections. These are observational shuttle trips and nothing
was assigned, so do not use causal language and do not claim the
result holds for shuttle trips outside this file.

## prompt_card

PROMPT CARD: honest held-out evaluation (fill in every bracket)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means [meaning],
never data; split column [name] gives [train/test counts].
Question and method: [prediction question], answered by [named
method and tuning values] fitted on training rows only, with all
preprocessing (centre, scale, imputation) fitted on training rows
only and then applied to test rows.
Baseline: report the outcome prevalence and the majority-class or
training-mean baseline on the test rows beside every accuracy or
error measure.
Code: R ([packages]) and Python ([packages]); print rows, missing
and analysed train/test counts first; state every default
(standard-deviation denominator, tie rules, vote or threshold).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned the
treatment; no claim beyond rows like those in the file.
Then append the five-clause contract, word for word.


---

## topics/E3/E3_10/prompts/prompts.md

# Topic E3.10 prompts (source only; students copy from the slides)

## weak_prompt

Find the best threshold for this early-alert model and tell me
whether the probabilities are accurate.

## improved_prompt

I am a student analysing a synthetic early-alert validation file.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is early_alert_validation_synthetic.csv (scoped: E3_10/early_alert_validation_synthetic.csv)
with 400 rows, one row per held-out student. Columns: student_id
(text ID), score (numeric ensemble score between 0 and 1, no
unit), need_support (0 or 1; 1 means the student later needed
support), and half (text: fit for rows 1 to 200, eval for rows
201 to 400). There are no missing-value codes; report any missing
values you find instead of dropping rows silently.
Decision structure, fixed before analysis: a false positive
costs 1 unit, a false negative costs 5 units, correct decisions
cost 0, and the support team can flag at most 120 students.
Question: at which threshold should students be flagged under
these costs and this capacity, and are the raw scores calibrated
enough to read as probabilities?
Please write R code (base R only) and Python code (pandas, numpy
and statsmodels) that first prints the number of rows, the
missing count and the number with need_support equal to 1.
Then, flagging a student when score is greater than or equal to
the threshold, report flagged, true positives, false positives,
false negatives, true negatives and total cost at thresholds
0.2, 0.3, 0.4 and 0.5, plus the capacity threshold given by the
120th largest score. Report counts, not only rates, and do not
choose a threshold by accuracy.
Then check calibration in the fixed bins [0, 0.2), [0.2, 0.3),
[0.3, 0.45), [0.45, 0.6) and [0.6, 1.01), printing the count,
mean score and observed rate in each bin. Fit Platt scaling
(logistic regression of need_support on the logit of score) and
isotonic regression on the fit rows only, and report the Brier
score of the raw, Platt and isotonic scores on the eval rows
only. State every default you rely on: greater-than-or-equal
versus greater-than at the threshold, which bin edge is closed,
how tied scores are handled, how scores of exactly 0 or 1 are
clipped before the logit, and how isotonic predictions outside
the fit range are extrapolated. The analysis has no randomness,
so no seed is needed. Check the assumptions you can check from
the file and say which you cannot, including that the cost ratio
and capacity are decisions, not quantities estimated from data.
Report computed results, interpretation and assumptions in
separate sections. Nothing was assigned or randomised, so do not
use causal language and do not claim the threshold or the
calibration holds for real students or future cohorts.

## five_clause_contract

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## followup_prompts

1. Threshold convention: rerun the sweep flagging only when score
is strictly greater than the threshold, and at the capacity
threshold report how many are flagged under each convention.
Explain why the four tabled thresholds do not move but the
capacity count does, naming how many scores equal each threshold.
2. Binning default: redo the reliability table with five
equal-count (quantile) bins instead of the fixed bins, printing
the bin edges, counts, mean scores and observed rates. Explain
what the equal counts hide about where scores are sparse, and
state which bin-edge convention your code uses.
3. Repair comparison: explain, line by line, how your isotonic
code predicts for an eval score below the smallest fit score and
above the largest, and how tied fit scores are pooled. Then
compare its eval Brier score with Platt scaling and say why the
isotonic AUC can differ slightly from the raw AUC while the
Platt AUC cannot.

## transfer_prompt

I am a student analysing a synthetic rainstorm warning file.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is flood_warning_synthetic.csv with 300
rows, one row per district-day. Columns: district_day (text ID),
score (numeric warning score between 0 and 1, no unit), flooded
(0 or 1; 1 means street flooding occurred), and half (text: fit
for rows 1 to 150, eval for rows 151 to 300). There are no
missing-value codes; report any missing values you find instead
of dropping rows silently.
Decision structure, fixed before analysis: a false alarm costs
1 unit, a missed flood costs 4 units, correct decisions cost 0,
and at most 60 warnings can be issued. Question: at which
threshold should warnings be issued under these costs and this
capacity, and are the raw scores calibrated enough to read as
probabilities?
Please write R code (base R only) and Python code (pandas, numpy
and statsmodels) that first prints the number of rows, the
missing count and the number with flooded equal to 1. Then,
warning when score is greater than or equal to the threshold,
report warned, true positives, false positives, false
negatives, true negatives and total cost at thresholds 0.2,
0.25, 0.3 and 0.5, plus the capacity threshold given by the
60th largest score. Report counts, not only rates, and do not
choose a threshold by accuracy.
Then check calibration in the fixed bins [0, 0.2), [0.2, 0.3),
[0.3, 0.45), [0.45, 0.6) and [0.6, 1.01), printing the count,
mean score and observed rate in each bin. Fit Platt scaling
(logistic regression of flooded on the logit of score) on the
fit rows only, and report the Brier score of the raw and Platt
scores on the eval rows only. State every default you rely on:
greater-than-or-equal versus greater-than at the threshold,
which bin edge is closed, how tied scores are handled, and how
scores of exactly 0 or 1 are clipped before the logit. The
analysis has no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you
cannot, including that the cost ratio and capacity are
decisions, not quantities estimated from data.
Report computed results, interpretation and assumptions in
separate sections. Nothing was assigned or randomised, so do
not use causal language and do not claim the threshold or the
calibration holds for real districts or future storms.

## prompt_card

PROMPT CARD: threshold from costs, calibration checked first
(fill in every bracket)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means
[meaning], never data; [fit/eval split and row ranges].
Decision structure: false positive costs [C_FP], false
negative costs [C_FN], correct decisions cost [0 or stated];
capacity at most [K] flagged; costs set by [decision owner]
before seeing results.
Question and method: threshold sweep at [thresholds] flagging
when score >= threshold, counts and total cost reported, never
chosen by accuracy; calibration bins [fixed edges, closed side
stated]; Platt scaling and/or isotonic regression fitted on
[fit rows] only, Brier score judged on [eval rows] only.
Code: R ([packages]) and Python ([packages]); print rows,
missing and positives first; state every default (threshold
convention, bin edges, tie handling, logit clipping, isotonic
extrapolation outside the fit range).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked, including that costs and capacity are decisions.
Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned the
treatment; no claim beyond rows like those in the file.
Then append the five-clause contract, word for word.


---

## topics/E3/E3_11/prompts/interpretation_prompts.md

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


---

## topics/E3/E3_12/prompts/multiple_testing_prompts.md

# Topic E3.12 Multiple testing and FDR — prompts (source only)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) first, word for word:

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Correct my p-values for multiple testing and tell me which features are real.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a non-statistics major studying a synthetic feature-screening example at CUHK. The file 'screen_synthetic.csv' has 20 rows and 2 columns: 'feature' (the feature name, feature1 to feature20) and 'p_value' (a two-sided p-value between 0 and 1 from a test declared before screening); there are no missing-value codes, but report any blanks you find. These 20 rows are the full family of tests, with nothing selected out. My question is: which features survive family-wise error control, and which survive false discovery rate control?

Please write R code (base R, p.adjust) and Python code (pandas and statsmodels.stats.multitest.multipletests) that: (1) prints the number of rows, the missing-cell count and the number of p-values below 0.05 first; (2) applies the Bonferroni and Holm procedures at alpha 0.05 and the Benjamini-Hochberg procedure at q 0.10 to all 20 p-values, printing every adjusted value and the rejection count for each named method; (3) prints what each language does by default when no method is named, and the Benjamini-Yekutieli count at q 0.10 as a dependence sensitivity check.

The code must also: (4) show, as a warning only, what Benjamini-Hochberg at q 0.10 returns if it is wrongly applied to only the 7 p-values below 0.05, and label that result invalid because the family was selected after looking. Name every method and default you rely on. State the dependence assumption the Benjamini-Hochberg guarantee needs, and state that its guarantee is an unconditional expectation over repetitions of the procedure, not a statement about the realised list. There is no randomness in these corrections, so no seed is needed. Separate results, interpretation and assumptions. Do not drop non-significant rows, do not call any feature confirmed real, and do not use causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my output: [paste]. In R I called p.adjust(p) with no method and got 2 rejections, but I wanted Benjamini-Hochberg at q 0.10. Explain which default method ran, give corrected code, and show what changed.'
2. 'Repeat the Benjamini-Hochberg analysis with the Benjamini-Yekutieli procedure at q 0.10, and explain in one sentence what dependence worry that change answers and what it costs.'
3. 'My colleague kept only the 7 p-values below 0.05 and then applied Benjamini-Hochberg, which rejected all 7. Explain why that guarantee is void, and rerun the correction on the full family of 20.'

## Method-transfer prompt (air-quality sensors; copy both parts, in order)

I am a non-statistics major studying a synthetic Hong Kong air-quality sensor example. The file 'transfer_sensors_synthetic.csv' has 30 rows and 2 columns: 'sensor' (the sensor location name, sensor1 to sensor30) and 'p_value' (a two-sided p-value between 0 and 1 for unusual readings on one declared night); there are no missing-value codes, but report any blanks you find. These 30 rows are the full family for that night, with nothing selected out. My question is: which sensors survive family-wise error control, and which survive false discovery rate control?

Please write R code (base R, p.adjust) and Python code (pandas and statsmodels.stats.multitest.multipletests) that: (1) prints the number of rows, the missing-cell count and the number of p-values below 0.05 first; (2) applies the Bonferroni and Holm procedures at alpha 0.05 and the Benjamini-Hochberg procedure at q 0.10 to all 30 p-values, printing the rejection count for each named method and the first eight adjusted Benjamini-Hochberg values; (3) prints what each language does by default when no method is named. Name every method and default. State the dependence assumption and that the Benjamini-Hochberg guarantee is an unconditional expectation over repetitions, not a statement about this realised list. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions, use no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major studying a synthetic [setting] example. The file '[file]' has [rows] rows and 2 columns: '[test name]' (the name of each test in the family) and 'p_value' (a two-sided p-value between 0 and 1 from tests declared before looking); missing codes are [codes or none], but report any blanks. These rows are the full family of tests, with nothing selected out. My question is: which tests survive family-wise error control, and which survive false discovery rate control?

Please write R code (base R, p.adjust) and Python code (pandas and statsmodels multipletests) that: (1) prints rows, missing cells and the number of p-values below 0.05 first; (2) applies Bonferroni and Holm at alpha [0.05] and Benjamini-Hochberg at q [0.10] to the whole family, printing every adjusted value and rejection count for each named method; (3) prints each language default when no method is named, plus a Benjamini-Yekutieli sensitivity count. Name every method and default. State the dependence assumption and that the Benjamini-Hochberg guarantee is an unconditional expectation over repetitions, not a statement about the realised list. No randomness, so no seed is needed. Separate results, interpretation and assumptions. Never correct within a selected subset, never call a rejection confirmed real, and use no causal language unless the design assigned the treatment. Follow the five-clause prompt contract pasted above.


---

## topics/E3/E3_13/prompts/model_card_prompts.md

# Topic E3.13 prompts (source only; students copy from the slides)

Paste the five-clause contract from Topic 1.4 (revisited in Topic 1.9) first, word for word, in Copilot (CUHK account); synthetic or approved open data only.

## weak_prompt.txt

Write a model card for my shuttle crowding model. It is 73 percent accurate, so explain why it is ready to deploy and how it will reduce crowding.

## doc_prompt_1.txt

I am preparing a model card for a synthetic CUHK campus-shuttle crowding model, for transport staff who may consider adding an extra shuttle. Use only the attached file 'metrics_synthetic.csv'. It has 8 rows and 15 columns: 'scope' (overall, peak, off-peak, rain or dry), 'model' (logistic, knn or tree), 'threshold' (the flagging threshold), 'n' (test departures), 'positives' (crowded departures), 'tp', 'fp', 'fn' and 'tn' (confusion counts), 'accuracy', 'auc', 'brier', 'sensitivity' and 'precision' (metrics), and 'cost_fp_plus_2fn' (false positives plus twice false negatives). There are no missing-value codes, but report any blanks you find.

## doc_prompt_2.txt

First report the rows, columns and missing values you read, and recompute sensitivity, precision, accuracy and cost from the counts before drafting anything. Then draft a model card with these fields: intended use and intended users, data, features, metrics with their denominators overall and by subgroup, threshold and the costs behind it, known limits, who should not use the model and for what, and a review trigger. Use no number that is not in the file or in this prompt; write MISSING where a field has no source, and list every MISSING field again at the end.

## doc_prompt_3.txt

Keep computed results, interpretation and assumptions in separate sections. Do not use causal language: this model flags departures, it does not show that rain causes crowding or that adding a shuttle cuts crowding by any amount. State plainly that the data are synthetic teaching data from one campus, so the card must not claim readiness for other routes, overnight services or individual passengers. End with three checks a human should perform before publishing this card.

## improved_prompt_1.txt

I am a non-statistics major studying a synthetic CUHK campus-shuttle example. The file 'metrics_synthetic.csv' has 8 rows and 15 columns: 'scope' (overall, peak, off-peak, rain or dry), 'model' (logistic, knn or tree), 'threshold' (0.35 or 0.50), 'n' (test departures, 301 overall), 'positives' (crowded departures), 'tp', 'fp', 'fn' and 'tn' (confusion counts at that threshold), 'accuracy', 'auc', 'brier', 'sensitivity' and 'precision', and 'cost_fp_plus_2fn' (false positives plus twice false negatives, because a missed crowded departure is stated to cost twice a needless extra shuttle). There are no missing-value codes, but report any blanks you find.

## improved_prompt_2.txt

My question is: what should the model card report for the logistic model at thresholds 0.35 and 0.50, overall and in the peak, off-peak, rain and dry subgroups, and which threshold do the stated costs favour? Write runnable code in R (base R only, read.csv) and in Python (standard library csv module only) that prints the row count, column count and missing count first, then recomputes prevalence, sensitivity, precision, accuracy and cost from the counts for every row, and asserts that the recomputed accuracy and cost match the file. Print the flag rate at threshold 0.35 and the majority baseline accuracy from never flagging.

## improved_prompt_3.txt

There is no randomness in this task, so no seed is needed; say so in the code. Check the assumptions out loud: the counts are already thresholded, so state that AUC and Brier score cannot be recomputed from counts and must be quoted as file values only, and state whether flagging means a predicted probability at or above the threshold. Keep computed results, interpretation and assumptions in separate sections, with no causal language and no claim about other campuses or overnight services. End with three checks a human should perform before trusting this output.

## followup_prompts.txt

Follow-up 1: "Recompute the cost with a missed crowded departure costing four needless shuttles instead of two, at both thresholds, and say whether the favoured threshold changes. Show the code and the new costs."
Follow-up 2: "Explain, using the peak and off-peak rows only, why one accuracy number cannot travel without its subgroup denominators, and draft the two model-card lines that say so. Use no number that is not in the file."
Follow-up 3: "List every field of a complete model card that this file cannot fill, write MISSING for each one, and say what extra data or decision each field needs. Do not fill any gap with a plausible-sounding invention."

## prompt_card_1.txt

I am preparing a model card for [model] used by [intended users] to decide [decision]. Use only the attached file '[file name]'. It has [number] rows and [number] columns: [name each column, its type and unit, and any missing-value codes]. The positive class is [definition], the unit of one row is [unit], and the stated costs are [cost of a false negative] against [cost of a false positive], set by [who set them].

## prompt_card_2.txt

First report rows, columns and missing values, then recompute every metric from its counts with denominators, overall and by subgroup, at each threshold I name. Draft the card fields: intended use, data, features, metrics, threshold and costs, subgroups, limits, who should not use it, and review trigger. Use no number that is not in the file or this prompt; write MISSING where a field has no source. Keep results, interpretation and assumptions separate, use no causal language unless the design assigned the treatment, and end with three human checks.

## transfer_prompt_1.txt

I am preparing a model card for a synthetic canteen queue model that flags lunch and afternoon periods likely to have a long queue, for canteen staff who may open an extra counter. Use only the attached file 'transfer_canteen_synthetic.csv' (scoped: E3_13/transfer_canteen_synthetic.csv). It has 4 rows and 8 columns: 'scope' (overall, lunch or afternoon), 'threshold' (0.40 or 0.50), 'n' (test periods, 240 overall), 'positives' (long-queue periods), and 'tp', 'fp', 'fn' and 'tn' (confusion counts). A missed long queue is stated to cost three needless extra counters. There are no missing-value codes, but report any blanks you find.

## transfer_prompt_2.txt

First report rows, columns and missing values. Write runnable code in R (base R only) and Python (standard library only) that recomputes prevalence, sensitivity, precision, accuracy and cost (false positives plus three times false negatives) from the counts for every row. There is no randomness, so no seed is needed. The file has no AUC or Brier column, so write MISSING for those card fields and do not invent them. Keep results, interpretation and assumptions separate, with no causal language, and end with a one-sentence audit of your own output.


---

## topics/E3/E3_14/prompts/shuttle_prompts.md

# Topic E3.14 prompts (source only; copy-ready versions are on the slides)

## Weak prompt (do not use)
Analyse my shuttle data and tell me whether rain causes crowding. The file is too big to upload so here are the first 2000 rows.

## Improved prompt (paste after the five-clause contract, Topic 1.4; revisited in Topic 1.9)
I am a student analysing a synthetic campus-shuttle dataset locally. The full file 'shuttle_full_synthetic.csv' stays local and I will not upload it: it has 240000 rows and 12 columns, including 'hour' (7 to 20), 'rain' (0 or 1), 'teaching_week' (0 or 1), 'peak' (0 or 1) and 'crowded' (0 or 1, the outcome); there are no missing-value codes. I aggregated it locally by hour, rain and teaching_week into 'shuttle_agg56_synthetic.csv' (56 rows with n, crowded, rate), which is the only file attached. My question is: what is the overall crowded rate, and is a stratified sample of 2000 rows (1500 off-peak, 500 peak) consistent with the full data?

Please write R code (base R) and Python code (pandas) to run locally that: (1) prints the number of rows, columns and missing cells first; (2) rebuilds the 56-row aggregate and prints the sum of the n column, which must be 240000; (3) recomputes the overall crowded rate using count weights and also prints the unweighted mean of the 56 rates; (4) draws the stratified sample with seed 42 in each language and prints the sample crowded count, sample rate, standard error at the full-data rate, the z gap, and a Wald 95 percent confidence interval for the sample rate, naming the method; (5) prints the rate in the first 2000 rows for comparison. State assumptions separately from results and interpretation. Do not use causal language: these are observational records. Do not estimate anything about individual departures from the aggregate. Follow the five-clause prompt contract from Topic 1.4 (revisited in Topic 1.9) pasted above, and end with three checks for the full local file.

## Follow-up prompts
Follow-up 1: The sum of the n column came back as 238500, not 240000. What are the most likely causes, and what code checks each one?
Follow-up 2: My R sample has 623 crowded rows and my Python sample 638, both seed 42. Why, and what must I record to reproduce each?
Follow-up 3: Add code that prints the peak share and the rain share in the sample and in the full file, side by side.

## Method-transfer prompt (library aggregate)
I am a student with a synthetic library entry dataset that stays on my computer. I aggregated 121200 entries locally into 'transfer_library_agg_synthetic.csv' (24 rows: library A to D, term teaching or non-teaching, hour_band morning, afternoon or evening, n entries, long_wait count, rate), which is the only file attached; there are no missing-value codes. My question is: what is the overall long-wait rate?

Please write R code (base R) and Python code (pandas) that: (1) prints rows, columns, missing cells and the sum of n first, which must be 121200; (2) recomputes the overall rate using count weights and prints the unweighted mean of the 24 rates; (3) prints the rate by library using count weights. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions. Do not use causal language. Follow the five-clause prompt contract from Topic 1.4 (revisited in Topic 1.9) pasted above, and end with three checks for the full local file.

## Prompt card
Prompt card: working beyond chat limits. 1. Count locally first: rows, columns, missing cells, and the counts your reduction must reproduce. 2. Reduce locally: aggregate with a count in every row, or draw a stratified sample with the seed and strata recorded. 3. Send only the reduction, and state how it was made from the full file. 4. Ask for R and Python code to run locally, counts printed first, method named for every interval or test. 5. Check the tripwire sum, the subgroup shares and the sample against the full data with a standard-error yardstick. 6. Separate results, interpretation and assumptions; no causal language unless the design supports it; synthetic or approved open data only.


---

## topics/E3/E3_15/prompts/shuttle_prompts.md

# Topic E3.15 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.4; revisited in Topic 1.9); synthetic or approved open data only. The improved
prompt, code, outputs and debrief are post-submission-gate material.

## Weak prompt (do not use)

Build the best model to predict crowding and tell me how good it is.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a student in a modelling lab analysing a synthetic teaching dataset of campus shuttle departures. The file 'shuttle_synthetic.csv' (scoped: E3_15/shuttle_synthetic.csv) has 1200 rows and 8 columns: 'peak' (0 or 1), 'rain' (millimetres, 0 means dry), 'headway' (scheduled minutes between departures), 'teaching' (0 or 1), 'event' (0 or 1), 'load_factor' (measured after departure), 'crowded' (0 or 1, the outcome; 438 of 1200 departures are crowded) and 'split' (train, validation or test). There are no missing-value codes. The first five features are known before departure; 'load_factor' is not. My question is: how well can we predict crowded departures before they leave, and at what threshold should we flag a departure when a missed crowded departure costs twice a needless flag?

Please write R code (base R only) and Python code (numpy and pandas only; do not use scikit-learn or tidymodels in this topic) that: (1) prints the number of rows, columns, missing cells, split counts and crowded count first, and checks for duplicate rows; (2) uses the 'split' column as given (seed 42 stratified split: 719 train, 180 validation, 301 test) and never tunes anything on the test set; (3) fits ridge-penalised logistic regression with penalty lambda equal to 1 on standardised slopes, with the scaler fitted on training rows only, and any imputation or feature selection also fitted inside the training data or inside each fold, never on all rows; (4) never uses 'load_factor' as a feature in the honest pipeline; (5) chooses the flagging threshold on the validation set from 0.25, 0.30, 0.35, 0.40, 0.45 and 0.50 by minimising false positives plus twice false negatives, then scores the test set once, reporting the Brier score as the primary metric, plus AUC, accuracy at 0.50, and the confusion counts at the chosen threshold; (6) reruns the same pipeline with new stratified split seeds 1 to 8 and reports the range of test accuracy and AUC; (7) runs one leakage ablation that adds only 'load_factor', so I can see how much leakage flatters the metrics. Set and state every seed. Present computed results, interpretation and assumptions in separate sections, use no causal language, and end with three checks I should perform before trusting this pipeline. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. New-seed rerun: 'Rerun exactly the same pipeline with stratified split seeds 1 to 8, changing nothing else. Print the test accuracy and AUC for every seed and their ranges, and explain in two sentences why a single-seed score quoted to three decimals is false precision. State which random number generator each language used.'
2. Leakage check: 'Audit this pipeline for leakage. For every feature, state when it is measured. Check that the scaler, any imputation and any feature selection are fitted inside the training data or inside each fold, check for duplicate rows across the split, and run the ablation that adds only the post-departure load factor. Report how much each metric moves.'
3. Debugging: 'Here is the error message I got: [paste it]. Explain what it means, give me corrected code showing what changed, and check whether my split column, feature list or threshold was silently altered.'
4. Explain defaults: 'Explain each line of this code and every default that differs between R and Python here, especially the standard deviation divisor, the random number streams behind the same seed number, missing-value handling, and what an unpenalised glm or a default-penalty library model would change.'
5. Scope: 'Rewrite your interpretation in one sentence a sceptical reader would accept, stating that the data are synthetic, the test size, the primary metric, the seed range, and that no causal or real-operations claim follows.'

## Method-transfer prompt (library data; copy all three parts, in order)

I am a student in a modelling lab analysing a synthetic teaching dataset of library study-space occupancy. The file 'transfer_library_synthetic.csv' (scoped: E3_15/transfer_library_synthetic.csv) has 900 rows and 7 columns: 'peak' (0 or 1), 'rain' (millimetres, 0 means dry), 'exam_week' (0 or 1), 'event' (0 or 1), 'seats_after' (seats taken, measured after the hour starts), 'full' (0 or 1, the outcome; 278 of 900 hours are full) and 'split' (train, validation or test). There are no missing-value codes. The first four features are known before the hour; 'seats_after' is not. My question is: how well can we predict full hours in advance, and at what threshold should we flag an hour when a missed full hour costs twice a needless flag?

Please write R code (base R only) and Python code (numpy and pandas only) that: (1) prints rows, columns, missing cells, split counts and full count first, and checks for duplicate rows; (2) uses the 'split' column as given (seed 7 stratified split: 539 train, 135 validation, 226 test) and never tunes on the test set; (3) fits ridge-penalised logistic regression with penalty lambda equal to 1 on standardised slopes, scaler fitted on training rows only, and any imputation or feature selection inside the training data or each fold; (4) never uses 'seats_after' in the honest pipeline; (5) chooses the threshold on validation from 0.25 to 0.50 in steps of 0.05 by minimising false positives plus twice false negatives, then scores test once with Brier score primary, plus AUC, accuracy at 0.50 and confusion counts; (6) runs one leakage ablation adding only 'seats_after'. Set and state every seed, name one default that differs between R and Python, present results, interpretation and assumptions separately, use no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a student analysing a synthetic teaching dataset about [context]. The file '[file]' has [rows] rows and [columns] columns: [each variable with type and units, the outcome, and any variable measured after the outcome]. Missing-value codes are [codes or none]. Features known before the outcome are [list]; forbidden post-outcome features are [list]. My question is: how well can we predict [outcome] in advance, and at what threshold should we flag a case when a missed case costs [ratio] times a needless flag?

Please write R code ([packages]) and Python code ([packages]) that: (1) prints rows, columns, missing cells, split counts and outcome count first, and checks duplicates; (2) uses the stated split [seed and sizes] and never tunes on the test set; (3) fits [model and penalty], with scaler, imputation and feature selection fitted inside training data or each fold only; (4) chooses the threshold on validation by the stated cost, then scores test once with [primary metric] primary plus [secondary metrics and counts]; (5) reruns with new split seeds [seeds] and reports ranges; (6) runs a leakage ablation adding only [forbidden feature]. Set and state every seed. Present results, interpretation and assumptions separately, use no causal language unless the design supports it, and end with three checks I should perform. Follow the five-clause prompt contract pasted above.


---

## topics/E3/E3_16/prompts/shuttle_prompts.md

# Topic E3.16 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

Compare logistic regression, kNN and a decision tree on the shuttle data, tell me which model is best, and tell me what threshold I should use.

## Improved prompt

I am a student running a held-out model comparison project on a synthetic teaching dataset about campus shuttle departures. The file 'shuttle_synthetic.csv' (scoped: E3_16/shuttle_synthetic.csv) has 1200 rows and 8 columns: 'peak' (0/1 peak hour), 'rain' (millimetres), 'headway' (scheduled minutes between departures), 'teaching' (0/1 teaching week), 'event' (0/1 campus event), 'load_factor' (measured after departure, so it must never be used as a feature), 'crowded' (0/1 outcome, positive class is 1) and 'split' (train, validation or test). There are no missing-value codes. The split column is a stratified split with seed 42: train 719 rows, validation 180 rows, test 301 rows. The test set is sealed: score it exactly once, at the end, and tune nothing on it.

My question is: which of three models predicts crowded departures best on held-out data? I declare the Brier score as the primary metric now, before seeing any test result. Please write R code (base R only) and Python code (pandas and numpy only; scikit-learn is not used in this topic, so write the models explicitly) that: (1) prints the number of rows, columns, missing cells and the size and crowded count of each split first; (2) fits ridge logistic regression with penalty 1.0 on the slopes, k-nearest neighbours with k = 15, and a decision tree of depth at most 3 with at least 20 rows per leaf, using only peak, rain, headway, teaching and event, fitted on train rows only, with standardisation using train means and train standard deviations with divisor n, stated explicitly; (3) checks for leakage by asserting load_factor is not a feature, and pins seed 42; (4) chooses the operating threshold for the winning model on validation rows only, minimising cost = false positives + 2 x false negatives over thresholds 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, because a missed crowded departure costs twice a false alarm.

Then score the sealed test set exactly once: for each model report accuracy, AUC, Brier score, sensitivity with denominator equal to the number of crowded test rows, precision with denominator equal to the number flagged, and cost, flagging a departure when its predicted probability is at least 0.50; also report a prevalence baseline that predicts the train crowded rate for every test row, the discordant counts between logistic regression and the tree, and the chosen model at the validation-chosen threshold. Name every method and denominator. Present computed results, interpretation and assumptions in separate sections, state the limits and intended use for a model card, and use no causal language, because these are observational synthetic data. Follow the five-clause prompt contract pasted above, and end with three checks a human can run.

## Follow-up prompts

1. 'For the chosen model only, report sensitivity at a threshold of 0.50 separately for peak and off-peak test departures, with denominators, and a calibration table in five probability bins. Do not refit or retune anything.'
2. 'Explain each line of this code, and tell me what every default does - especially the standard-deviation divisor, the positive-class convention, and how tied ranks enter the AUC.'
3. 'Here is an error message and my code: [paste both]. Explain the error, show what changed in your fix, and confirm that your fix does not use test rows for fitting, scaling or threshold choice.'
4. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, naming the declared primary metric, the test size, and the synthetic scope.'

## Method-transfer prompt

I am a student running a held-out model comparison project on a synthetic teaching dataset about a second campus shuttle route in a different term. The file 'transfer_shuttle_synthetic.csv' (scoped: E3_16/transfer_shuttle_synthetic.csv) has 900 rows and 8 columns: 'peak' (0/1 peak hour), 'rain' (millimetres), 'headway' (scheduled minutes between departures), 'teaching' (0/1 teaching week), 'event' (0/1 campus event), 'load_factor' (measured after departure, so it must never be used as a feature), 'crowded' (0/1 outcome, positive class is 1) and 'split' (train, validation or test). There are no missing-value codes. The split column is a stratified split with seed 7: train 539 rows, validation 135 rows, test 226 rows. The test set is sealed: score it exactly once, at the end, and tune nothing on it. I declare the Brier score as the primary metric now, before seeing any test result, and if two validation thresholds tie on cost I will choose the smaller threshold.

Please write R code (base R only) and Python code (pandas and numpy only; scikit-learn is not used in this topic, so write the models explicitly) that prints rows, columns, missing cells and split sizes first; fits ridge logistic regression with penalty 1.0 on the slopes, k-nearest neighbours with k = 15, and a decision tree of depth at most 3 with at least 20 rows per leaf, using only peak, rain, headway, teaching and event on train rows only, standardising with train means and train standard deviations with divisor n; asserts load_factor is not a feature; pins seed 7; and chooses the threshold on validation rows only, minimising false positives + 2 x false negatives over thresholds 0.25, 0.30, 0.35, 0.40, 0.45, 0.50 with the smaller threshold winning ties. Then score the sealed test set exactly once with accuracy, AUC, Brier score, sensitivity, precision and cost at 0.50, a prevalence baseline, discordant counts, and the chosen model at the validation-chosen threshold, naming every denominator and one default that differs between R and Python. Present results, interpretation and assumptions separately, finish with a one-sentence C.R.O.S.S. audit and the model card fields that must change for the new route, use no causal language, and follow the five-clause prompt contract pasted above.

## Prompt card

I am a student running a held-out model comparison on a synthetic teaching dataset about [context]. The file '[file]' has [rows] rows and [columns] columns: [name each column with its type and units, name any leakage column that must never be a feature, and name the outcome with its positive class]; missing codes are [codes/none]. The split column is a stratified split with seed [seed]: train [n] rows, validation [n] rows, test [n] rows. The test set is sealed: score it exactly once, at the end, and tune nothing on it. I declare [primary metric] as the primary metric now, before seeing any test result.

Please write R code (base R only) and Python code (pandas and numpy only, models written explicitly) that: (1) prints rows, columns, missing cells and split sizes first; (2) fits [three named models with all settings stated] on train rows only, using only [pre-outcome features], with standardisation from train rows only and the standard-deviation divisor stated; (3) asserts no leakage feature is used and pins seed [seed]; (4) chooses the threshold on validation rows only from stated costs [cost ratio] over a stated grid. Then score the sealed test set exactly once, reporting [metrics with denominators], a prevalence baseline, discordant counts between the leading models, and the chosen model at the validation-chosen threshold. Present results, interpretation and assumptions separately, state limits and intended use for a model card, use no causal language unless the design supports it, and follow the five-clause prompt contract pasted above.


---

## topics/E3/E3_17/prompts/prompts.md

# Topic E3.17 prompts (source file; students copy from the slides)

## Weak prompt

```text
Check my post-check answers and tell me whether the shuttle
model is good. Give me the right answers and explain the
concepts I got wrong.
```

## Improved prompt

```text
You are a statistics tutor helping me recheck a post-check
after I have submitted my own answers. Use Copilot on my
CUHK account with the attached synthetic files only:
postcheck_counts_synthetic.csv (3 rows: scenario, tp, fp, fn,
tn; blank cells mean the item did not state that count),
postcheck_inputs_synthetic.csv (10 rows: quantity, value) and
seed_accuracies_synthetic.csv (8 rows: seed, accuracy).
There are no missing-value codes; blanks are the only missing
values. First print the rows, columns and missing count in
each column of the counts file. Then write base R code and
Python 3 standard-library code (csv, math, statistics) that
recompute, showing each denominator: the always-no baseline
accuracy at prevalence 0.08 against the model accuracy 0.90;
sensitivity and precision for tp 85, fp 58, fn 25, tn 133;
the theory threshold when a false negative costs 4 times a
false positive, assuming calibrated probabilities; the
standard error of a proportion near 0.5 with n 400; the
weighted and unweighted overall rates for 180000 rows at
rate 0.25 and 60000 rows at rate 0.49; the total costs of
threshold A (fp 30, fn 10) and threshold B (fp 55, fn 4)
when a false negative costs twice a false positive; and the
mean, range, median, third quartile and standard deviation
of the 8 seed accuracies. Name the standard-deviation
denominator and the quartile method in each language. There
is no randomness in this task, so no seed is needed. Separate
computed results, interpretation and assumptions. Do not use
causal language and do not claim the model works beyond the
departures in these files. Paste the five-clause contract
from Topic 1.4 (revisited in Topic 1.9) before this prompt, word for word.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Tutor prompt

```text
Here is a post-check item and my answer with reasoning.
Identify the first step where my reasoning departs from a
correct solution, using only the numbers in the item.
Do not give the final answer until I ask. Separate the
concept I missed from any arithmetic slip. End with one
similar practice item, without its solution.
```

## Follow-up prompts

```text
Follow-up 1 (scope): Using subgroup_synthetic.csv (2 rows:
subgroup, n, prevalence, sensitivity; peak n 123,
sensitivity 0.740; off-peak n 178, sensitivity 0.182), print
the table, compute the sensitivity gap, and rewrite the
claim "the model works well all day" so that it states the
subgroup, the n and the threshold scope. Do not extend the
claim to other campuses.
Follow-up 2 (denominators): Explain in two sentences why
sensitivity 85/110 and precision 85/143 answer different
questions, naming the group in each denominator. Then give
one spreadsheet formula that recomputes each value.
Follow-up 3 (cross-check): Recompute the seed mean, range
and standard deviation in the other language. State whether
the standard deviation divides by n or by n minus 1, and
whether the two languages now agree to four decimal places.
```

## Method-transfer prompt

```text
You are a statistics tutor. Use Copilot on my CUHK account
with the attached synthetic files only:
transfer_library_synthetic.csv (scoped: E3_17/transfer_library_synthetic.csv) (1 row: scenario, tp, fp, fn,
tn; library_evening tp 42, fp 18, fn 8, tn 132) and
transfer_seed_accuracies_synthetic.csv (5 rows: seed,
accuracy). There are no missing values and no missing-value
codes. First print the rows, columns and missing count.
Then write base R code and Python 3 standard-library code
that compute n, the prevalence, the never-flagging baseline
accuracy, sensitivity, precision, accuracy, the total cost
when a false negative costs twice a false positive, and the
mean and standard deviation of the 5 seed accuracies, naming
the standard-deviation denominator in each language. There
is no randomness in this task, so no seed is needed.
Separate computed results, interpretation and assumptions,
and do not claim the library model works at other times or
in other libraries. Paste the five-clause contract from
Topic 1.4 (revisited in Topic 1.9) before this prompt, word for word.
```

## Prompt card

```text
Prompt card: rechecking a post-check after submission.
1. Submit your own answers first; AI help starts after the
   gate, never during the items.
2. Paste the five-clause contract from Topic 1.4 (revisited in Topic 1.9) word for
   word, then attach the synthetic counts, inputs and seed
   files and state rows, columns, blanks and units.
3. Ask for rows, columns and missing counts first, then base
   R and Python code that shows every denominator.
4. Name the method each time: baseline, sensitivity,
   precision, theory threshold under calibrated
   probabilities, weighted rate, cost ratio, seed spread.
5. State the standard-deviation denominator and the
   quartile method; there is no randomness, so no seed is
   needed.
6. Separate results, interpretation and assumptions; no
   causal language; no claim beyond the rows in the files.
7. Run the code yourself, compare with your hand answers,
   then audit with C.R.O.S.S. before trusting any sentence.
```


---

## topics/E3/E3_2/prompts/prompts.md

# E3.2 prompts (source only; students copy from the slides)

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## weak_prompt

```text
Here is a commute file. Clean it and tell me the average
journey time for each mode of travel.
```

## improved_prompt

```text
Role and context: you are helping a CUHK statistics student
build an auditable data pipeline. Paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) above this request, word for word.
Data: use only the attached synthetic file
mtr_commute_synthetic.csv. It has 24 rows and 5 columns:
id (integer), mode (text: MTR, mtr, bus or walk),
journey_min (journey time in minutes, blank means missing),
fare_hkd (fare in Hong Kong dollars, blank means missing)
and transfers (count of interchanges).
Question and method: report the mean journey_min for each
mode. First print the rows and columns read and the missing
count in each column. Then show a row-count ledger: rows
after removing exact duplicate rows, after recoding mode to
lower case, and after excluding rows whose journey_min is
blank or not positive. List every exclusion with its reason
and count; do not delete any row silently.
Code: give runnable code in base R (no extra packages) and
in Python with pandas, and show the output of each. Print
the group size n and the group sum beside every mean, and
check that the size-weighted average of the group means
equals the overall mean. There is no randomness in this
task, so no seed is needed; say so.
Reporting: separate computed results, interpretation and
assumptions. Do not use causal language: these are observed
journeys, and nobody was assigned a mode of travel. State
the scope: one small synthetic file, not real commuters.
```

## followup_prompts

```text
Follow-up 1 (defaults): In your R and Python code, which
denominator does each standard deviation use, n or n - 1?
Print the sd of journey_min by mode both ways and explain
any difference.
Follow-up 2 (recoding and reshaping): Using the same cleaned
rows, count direct journeys against journeys with an
interchange, count the journey-time bands below 30 minutes,
30 to 45 minutes and above 45 minutes, and show how 18
students observed on 2 days reshape from wide to long form.
State the row count before and after reshaping.
Follow-up 3 (missing-value defaults): What does each
language return for the mean of 30, 40 and one missing
value, with no extra arguments? Explain which default
produced that answer and which behaviour you would rather
have in a pipeline.
```

## function_prompt

```text
Write a function mean_journey that returns the mean of the
observed values in a numeric vector, ignoring missing
values. Before writing the function, list test inputs
covering an ordinary input, an input with a missing value,
an all-missing input and an empty input, with the expected
output for each. State what the function should return when
no value is observed, and flag that as a design decision
for me to approve. Then write the function in R and in
Python, run the tests in both languages, and show the
output. Separate the code, the test results and any
assumptions.
```

## notebook_prompt

```text
Audit this notebook as a record of the analysis, not as
prose. Check: does it state the file name, the rows read,
the package versions and whether a seed is needed? Does
every number come from a cell that prints its row-count
ledger? Are raw and cleaned data kept in differently named
objects? Would restarting and running every cell from top
to bottom reproduce every quoted number? List each check
as pass or fail with the cell that shows it, and do not
quote any number whose ledger you cannot see.
```

## transfer_prompt

```text
Role and context: you are helping a CUHK statistics student
build an auditable data pipeline. Paste the five-clause
prompt contract from Topic 1.4 (revisited in Topic 1.9) above this request, word
for word.
Data: use only the attached synthetic file
canteen_queue_synthetic.csv (scoped: E3_2/canteen_queue_synthetic.csv). It has 14 rows and 3 columns:
id (integer), outlet (text: A, a, B, b, C or c) and
wait_min (queueing time in minutes, blank means missing).
Question and method: report the mean and sd of wait_min
for each outlet. First print the rows read and the missing
count. Then show a row-count ledger: rows after removing
exact duplicate rows, after recoding outlet to lower case,
and after excluding rows whose wait_min is blank or not
positive. List every exclusion with its reason and count.
Code: give runnable code in base R and in Python with
pandas, show both outputs, and state which denominator
each sd uses. Print n beside every mean and check that
the size-weighted average of the group means equals the
overall mean. No randomness is involved, so no seed is
needed; say so.
Reporting: separate results, interpretation and
assumptions, use no causal language, and state the scope:
one small synthetic file.
```

## prompt_card

```text
Prompt card: an auditable data pipeline
1. Paste the five-clause contract (Topic 1.4; revisited in Topic 1.9) first, word
   for word, and use synthetic or approved open data only.
2. Name the file, its rows, columns, types, units and
   missing-value codes before asking the question.
3. Demand the ledger before the answer: rows read, then
   rows after every filter, recode and reshape, with every
   exclusion listed by reason and count.
4. Ask for runnable R and Python code with the packages
   named, the output shown, and n beside every mean.
5. Require the reassembling check: the size-weighted
   average of the group means must equal the overall mean.
6. Ask which defaults the code relied on: missing-value
   handling, sd denominator, duplicate rule, label case.
7. Separate results, interpretation and assumptions; no
   causal language unless the design assigned treatment.
8. Audit with C.R.O.S.S. before quoting any number.
```


---

## topics/E3/E3_3/prompts/prompts.md

# Topic E3.3 copy-ready prompts (source files; students copy from slides)

## weak_prompt
```text
Fit a polynomial to this temperature and demand data and
tell me the best degree for forecasting.
```

## improved_prompt
```text
You are helping a statistics student choose a polynomial
degree honestly. Use Copilot with my CUHK account and
only the attached file, which is synthetic teaching data.
File: temp_demand_synthetic.csv, 2036 rows, one row per
day. Columns: split (text, "train" for 36 rows or "test"
for 2000 rows), temp_c (number, daily mean temperature
in degrees Celsius), demand_index (number, electricity
demand index, no unit). Missing values are coded as
empty cells; report rows and missing values first.
Question: for polynomial degrees 1 to 10 fitted on the
training rows only, what are the training RMSE, the test
RMSE on the fresh test rows, and the training R squared?
Which degree would you ship for future days, and on what
evidence? Do not choose the degree by training R squared.
Write runnable code in R (base R only) and in Python
(numpy and pandas). Each program must first print the
number of rows, the missing values and the train and
test counts, then print one row per degree. State
whether your polynomial basis is orthogonal or raw
powers, and state the denominator used for any standard
deviation you print. There is no randomness in fitting,
so no seed is needed. Check and state the assumption
that days are independent. Report computed results,
interpretation and assumptions in separate sections.
Do not use causal language.
```

## five_clause_contract
```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## followup_prompts
```text
Follow-up 1 (defaults): In R, poly() uses orthogonal
polynomials by default. Refit degree 2 with raw = TRUE,
print both sets of coefficients, the prediction at
30 degrees Celsius from each fit, and the test RMSE
from each fit. Explain what changed and what did not.
Follow-up 2 (scaler default): Print the standard
deviation of the training temperatures using numpy
with ddof = 0, pandas, and R sd(). State the
denominator each one uses and why two of them agree.
Follow-up 3 (explain): Explain in two sentences why the
training RMSE falls at every degree while the test
RMSE rises after degree 2. Use the words bias and
variance and our numbers.
```

## transfer_prompt
```text
Adapt the previous prompt to a new file,
humidity_occupancy_synthetic.csv, 1040 rows, one row
per day. Columns: split (text, "train" for 40 rows or
"test" for 1000 rows), humidity_pct (number, relative
humidity in percent), occupancy_pct (number, library
seat occupancy in percent). Missing values are empty
cells; report rows and missing values first. For
polynomial degrees 1 to 10 fitted on the training rows
only, report training RMSE and test RMSE in R (base R)
and Python (numpy and pandas), state whether the basis
is orthogonal or raw, and say which degree you would
ship and on what evidence. No randomness, so no seed
is needed. Keep results, interpretation and
assumptions separate, and use no causal language.
```

## prompt_card
```text
PROMPT CARD: choosing complexity honestly
1. Fix the evaluation design in the prompt: fit on
   training rows only, price on fresh rows.
2. Give the file, rows, columns, types, units and
   missing codes; demand rows and missing first.
3. Demand the whole curve: every degree, training
   and test error side by side, never one setting.
4. Ask for R and Python code, packages named, and
   state the polynomial basis and sd denominator.
5. Forbid choosing by training error or R squared,
   and forbid causal language.
6. Ship the simplest degree near the test minimum;
   then audit the output with C.R.O.S.S.
```


---

## topics/E3/E3_4/prompts/prompts.md

# Topic E3.4 prompts (source only; students copy from the slides)

## Weak prompt (shown so students can recognise and avoid it)

Cross-validate a model on the attached student data and tell me
the RMSE. Tune it so the score is as good as possible.

## Improved prompt

I am a student learning cross-validation. Use Copilot with my CUHK
account and only the attached synthetic file
"schools_synthetic.csv" (scoped: E3_4/schools_synthetic.csv). It has 200 rows, one per student in 20
schools, and 11 columns: "school" (group id, text), "outer_fold"
(recorded fold 1 to 5, integer, constant within a school),
"study_hours" (numeric, hours per week), "prior_score" (numeric,
marks, some values missing and shown as empty), "q1" to "q6"
(numeric questionnaire subscales), and "score" (numeric, marks,
the outcome). Deployment is to students in NEW schools, so no
school may appear on both sides of any split.
My question: what RMSE should we expect in new schools from a
ridge regression of "score" on the other eight predictors, when
the ridge penalty alpha is tuned honestly?
Please write R code (base R only) and Python code (pandas and
numpy only) that do exactly this:
1. Print the number of rows, the number of schools, and the
missing count in every column before any modelling.
2. Use the recorded "outer_fold" column for 5 outer folds. Do
not shuffle rows and do not invent a new fold assignment.
3. Inside each outer training set, tune alpha over 0.1, 1, 10,
100, 1000 using 4 inner folds grouped by "school": sort the
training schools and deal them to inner folds 1, 2, 3, 4, 1, ...
4. In every fit, median-impute and standardise using training
rows only (standard deviation with denominator n - 1), then fit
ridge on centred "score" with penalty alpha times the identity.
Never fit imputation or scaling on all rows.
5. For each outer fold print the number of test schools, the
chosen alpha, the inner-best RMSE and the outer RMSE. Then
print the outer mean RMSE, the fold range, the inner-best mean
labelled "do not report this", and the total number of fits.
Keep results, interpretation and assumptions separate. Make no
causal claim: these are observational records. State every
default you rely on. Then follow the five-clause contract that
I paste immediately after this prompt, word for word.

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## Follow-up prompts

Follow-up 1 (deployment unit): Repeat the check with a
school-mean predictor: predict each student by the training
mean of their own school under row-wise folds, and by the
overall training mean under the grouped outer folds. Print
both pooled RMSE values and explain in two sentences why they
answer different deployment questions.
Follow-up 2 (preprocessing leak): With grouped folds and
alpha fixed at 10, print the pooled RMSE when median imputation
and scaling are fitted inside each fold, and again when they
are fitted once on all 200 rows. Explain why the second number
is not an honest deployment estimate even if it is barely
different, or even slightly worse, in this sample.
Follow-up 3 (time-aware design): Suppose a "cohort_year" column
is added and deployment is to next year's cohort in the same
schools. Explain which folds you would use instead, what an
embargo would mean here, and why grouped folds by school
would then answer the wrong question. Do not invent results.

## Prompt card

Prompt card: honest cross-validation
1. Name the deployment unit first: new rows, new groups, or
future rows. The folds must imitate that unit.
2. Give the file, rows, variables, types, units, missing codes
and the grouping or time column. Attach synthetic or approved
open data only (Copilot, CUHK account).
3. Record the fold assignment in the data, or state the seed
and the exact shuffling rule; R and Python shuffles differ.
4. Put every fitted step (imputation, scaling, encoding,
feature selection) inside the fold loop, fitted on training
rows only and applied frozen to test rows.
5. Tune inside inner folds; report the outer score, per fold
and mean, with the fold range. Never report the inner-best
score as expected performance.
6. Ask for R and Python code with packages named, counts and
missing values printed first, defaults stated, and results,
interpretation and assumptions kept separate.
7. Append the five-clause contract (Topic 1.4; revisited in Topic 1.9) word for word,
then audit the output with C.R.O.S.S. before believing it.

## Method-transfer prompt

I am a student learning cross-validation. Use Copilot with my
CUHK account and only the attached synthetic file
"clinics_transfer_synthetic.csv". It has 192 rows, one per
patient in 16 clinics, and 9 columns: "clinic" (group id,
text), "outer_fold" (recorded fold 1 to 4, integer, constant
within a clinic), "age" (numeric, years), "bmi" (numeric,
kg/m2, some values missing and shown as empty), "q1" to "q4"
(numeric questionnaire subscales), and "risk_score" (numeric,
the outcome). Deployment is to patients in NEW clinics, so no
clinic may appear on both sides of any split.
My question: what RMSE should we expect in new clinics from a
ridge regression of "risk_score" on the other six predictors,
when the ridge penalty alpha is tuned honestly?
Please write R code (base R only) and Python code (pandas and
numpy only) that: print rows, clinics and missing counts
first; use the recorded "outer_fold" column for 4 outer folds
with no shuffling; tune alpha over 0.1, 1, 10, 100, 1000 with
3 inner folds grouped by "clinic" (sort the training clinics
and deal them to inner folds 1, 2, 3, 1, ...); median-impute
and standardise inside every fit using training rows only
(standard deviation with denominator n - 1); print per outer
fold the test clinics, chosen alpha and outer RMSE, then the
outer mean, fold range, inner-best mean labelled "do not
report this", and the total number of fits. Keep results,
interpretation and assumptions separate, make no causal
claim, and state every default. Then follow the five-clause
contract that I paste immediately after this prompt.


---

## topics/E3/E3_5/prompts/knn_prompts.md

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


---

## topics/E3/E3_6/prompts/regularised_regression_prompts.md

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


---

## topics/E3/E3_7/prompts/decision_trees_prompts.md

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


---

## topics/E3/E3_8/prompts/ensembles_prompts.md

# Topic E3.8 Ensembles — prompts (source files)

Source only: students copy the prompts from the slides / appendix,
not from this folder. Weak prompt: weak_prompt.txt. Improved prompt:
improved_prompt_1.txt to improved_prompt_4.txt, pasted in order after
the five-clause contract from Topic 1.4 (revisited in Topic 1.9). Follow-ups:
followup_prompts.txt. Prompt card: prompt_card_1.txt to
prompt_card_3.txt. Method-transfer prompt: transfer_prompt_1.txt to
transfer_prompt_3.txt. Code checked by running: R 4.3.3 (base R;
randomForest/ranger not installed) and Python 3.12.3 (numpy/pandas;
scikit-learn not used in this topic), hand-written CART in both.


---

## topics/E3/E3_9/prompts/svm_nn_prompts.md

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


---

## topics/E4/E4_1/prompts/prompts.md

# Topic E4.1 prompts (source only; students copy from the slides)

## weak_prompt

Do PCA on the neighbourhood file and tell me what PC1 means.
Does rent cause neighbourhood quality?

## improved_prompt

I am a student checking my submitted E4.1 pre-check in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is neighbourhoods_synthetic.csv with 60
rows, one row per neighbourhood. Columns, all numeric: rent (HKD
thousand per month), commute (minutes), density (thousand people
per square kilometre), and green (percent green space). There is
no missing-value code; report any empty or non-numeric cells as
missing and print the missing count before analysing. Question:
reproduce Items 1, 3, 7 and 8 from the file. Print the means and
standard deviations, the covariance and correlation of rent with
density with their units, and the z-score of a rent of 20 HKD
thousand. Then run principal component analysis on the
correlation matrix, that is, on the standardised variables, not
on the raw covariance matrix. Print all four eigenvalues, the
share of total variance for each component, and the PC1 loadings
with the sign chosen so the rent loading is positive. Please
write R code (base R only) and Python code (pandas and numpy).
State every default you rely on, especially the standard
deviation denominator, whether your PCA function standardises by
default, and how the sign of a component is chosen. There is no
randomness in this analysis, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in
separate sections. Nothing was assigned in these data, so do not
use causal language, do not rename PC1 as neighbourhood quality,
and do not claim the result holds beyond rows like these.

## five_clause_contract

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## followup_prompts

1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the row and
missing counts again before any correlation or component.
2. Explain each line of this code, naming every default argument,
especially the standard deviation denominator and whether PCA
standardises by default. Then rerun a clearly labelled
covariance-matrix PCA with no standardisation, and report the
PC1 share and loadings; explain which variable dominates and why
that is a units artefact, not importance.
3. Flip the sign of every PC1 loading and rewrite your
interpretation. Confirm that the eigenvalues and variance shares
do not change, state your sign convention in one sentence, and
rewrite any sentence that says rent or density causes quality
so that it describes association in this file only.

## transfer_prompt

I am a student checking my new synthetic study in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is course_profiles_synthetic.csv with 48
rows, one row per course. Columns, all numeric: contact_hours
(hours per term), class_size (students), assessments (count),
and mean_grade (grade points). The value -999 in mean_grade
means missing; it is not a real grade, so exclude those rows and
print the row, missing and analysed counts before analysing.
Question: how are class size and mean grade associated, and what
does the first principal component of the four standardised
variables describe? Print the means and standard deviations of
the analysed rows and the correlation of class_size with
mean_grade. Then run principal component analysis on the
correlation matrix, not on the raw covariance matrix. Print all
four eigenvalues, the share of total variance for each
component, and the PC1 loadings with the sign chosen so the
class_size loading is positive. Please write R code (base R
only) and Python code (pandas and numpy). State every default
you rely on, especially the standard deviation denominator,
whether your PCA function standardises by default, and how the
sign of a component is chosen. There is no randomness in this
analysis, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections.
Nothing was assigned in these data, so do not use causal
language and do not claim the result holds beyond rows like
these.

## prompt_card

PROMPT CARD: correlation, scaling and PCA (fill in every bracket)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means [meaning],
never data; print rows and missing counts before analysing.
Question and method: [association or dimension question], answered
by [correlation / distance / PCA on the correlation matrix, with
standardisation stated, never left to a default].
Report: means and standard deviations with units, covariance and
correlation together, eigenvalues with the total variance as the
denominator, loadings with a stated sign convention.
Code: R ([packages]) and Python ([packages]); state every default
(standard deviation denominator, PCA scaling default, sign rule).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned the
treatment; a component name is interpretation, not output.
Then append the five-clause contract, word for word.


---

## topics/E4/E4_10/prompts/E4_10_prompts.md

# Topic E4.10 prompts (source files; students copy from the slides)

## Five-clause prompt contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Weak prompt (do not use)

```text
Find the best product bundles in this basket data and tell me
which promotion will raise sales the most.
```

## Improved prompt

```text
You are helping with a FlippedStat lab on association rules.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: baskets_synthetic.csv, 200 rows, 5 columns, in
transaction (time) order. One row is one basket.
Variables, all 0/1 indicators with no missing-value codes:
milk_tea, pineapple_bun, egg_tart, instant_noodles, xo_sauce.
Missing values are empty cells. Print the number of rows and
the missing count in each column before any mining, and print
the item count of every column.
Question: which directed single-item rules pass my thresholds?
Method: count every directed rule A -> B by hand from the 0/1
columns. Support is the count of both items divided by 200.
Confidence is the count of both divided by the count of A.
Lift is support divided by the product of the two item rates.
My thresholds, chosen before seeing output: support at least
0.05 and confidence at least 0.5, both inclusive. Flag any
rule whose both-count is under 20. Sort kept rules by lift,
then support, then rule name, and report the raw both-count
beside every proportion so I can recompute it.
Write runnable code in R (base R only) and in Python (pandas
only). Do not assume arules or mlxtend is installed; if you
use a package, name it and state its default thresholds.
There is no randomness, so no seed is needed. Keep results,
interpretation and assumptions in separate sections. Do not
call any rule causal and do not price a promotion: these are
observational baskets. End with three checks I should do.
```

## Follow-up 1

```text
Follow-up: rerun the same counting with the support
threshold lowered to 0.04, confidence still at least 0.5.
Which extra rule appears, what is its both-count, and why
did my original threshold exclude it? Do not recommend it
for a promotion without discussing its support count.
```

## Follow-up 2

```text
Follow-up: one kept rule is pineapple_bun -> instant_noodles
with confidence 0.50. Compare that confidence with the
overall instant_noodles base rate and with its lift. Explain
why a rule can pass a confidence threshold and still show
no association, and state both directions of tea and bun.
```

## Follow-up 3 (holdout)

```text
Follow-up: the file is in transaction order. Split it into
the first 100 rows and the second 100 rows, and recompute
milk_tea -> pineapple_bun in each half: item counts,
both-count, support, confidence and lift. Does the rule
survive the split, and what range should I quote instead
of the pooled confidence? Use no causal language.
```

## Method-transfer prompt

```text
You are helping with a FlippedStat lab on association rules.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: library_synthetic.csv (scoped: E4_10/library_synthetic.csv), 120 rows, 3 columns. One row is
one library loan basket.
Variables, all 0/1 indicators with no missing-value codes:
statistics_textbook, highlighter, notebook. Missing values
are empty cells. Print the number of rows and the missing
count in each column before any mining, and print the item
count of every column.
Question: which directed single-item rules pass my thresholds
in this new setting, and which of them show no association?
Method: count every directed rule A -> B by hand from the 0/1
columns, with support, confidence and lift defined as in the
basket lab. My thresholds, chosen before seeing output:
support at least 0.10 and confidence at least 0.5, both
inclusive. Sort kept rules by lift, then support, then rule
name, and report the raw both-count beside every proportion.
Write runnable code in R (base R only) and in Python (pandas
only). Do not assume arules or mlxtend is installed; if you
use a package, name it and state its default thresholds.
There is no randomness, so no seed is needed. Explain any
difference between the R and Python outputs, including the
inclusive threshold boundary. Keep results, interpretation
and assumptions separate, use no causal language, and end
with a one-sentence C.R.O.S.S. audit of your own output.
```

## Prompt card

```text
Prompt card: association rules
1. Paste the five-clause contract (Topic 1.4) word for word.
2. Name the file, n, basket definition, items, 0/1 coding,
   missing codes; print rows, missing counts, item counts.
3. State support and confidence thresholds before mining,
   inclusive or not: they are your decisions, not defaults.
4. Demand raw both-counts beside support, confidence, lift,
   and both directions of every rule you quote.
5. Flag small both-counts; report lift with support, always.
6. Name packages and their default thresholds, or count by
   hand in base R and pandas. No randomness, no seed needed.
7. Validate on holdout baskets; quote a range, not a point.
8. Forbid causal and promotion-effect language; separate
   results, interpretation and assumptions (C.R.O.S.S.).
```


---

## topics/E4/E4_11/prompts/E4_11_prompts.md

# Topic E4.11 prompts (v1.4) - source only

Copy-ready plain text lives in the deck appendix and in the
copy_*.txt files beside this file: five-clause contract
(Topic 1.4, verbatim), weak prompt (do not use), improved
prompt (survey_synthetic.csv (scoped: E4_11/survey_synthetic.csv), PCA baseline, t-SNE perplexity
5/15/30, 5-NN preservation, package-absence rule), three
follow-ups (random init and seeds; standardising; defaults
and the UMAP n_neighbors dial), method-transfer prompt
(stations_synthetic.csv (scoped: E4_11/stations_synthetic.csv)), and the prompt card. Students copy
from the slides, not from this file.


---

## topics/E4/E4_12/prompts/segmentation_prompts.md

# Topic E4.12 prompts (source only)

## Appendix: Weak Prompt, Main (Do Not Use)

```text
Segment customers_synthetic.csv into customer types and tell me what each type is like.
```

## Appendix: Improved Prompt, Main (Part 1 of 2)

```text
I am a student segmenting a synthetic teaching dataset of Hong Kong retail customers. The file 'customers_synthetic.csv' has 120 rows and 3 columns, spend_hkd (monthly spend in Hong Kong dollars), visits (visits per month) and items (items per basket), one row per customer, with rows shuffled and no labels. There are no missing-value codes. My question is: what segments does k-means with k = 3 find when the three variables are weighted equally, and how separated are they?
```

## Appendix: Improved Prompt, Main (Part 2 of 2)

```text
Please write R code (base R + cluster) and Python code (pandas, numpy, scikit-learn) that: (1) prints the number of rows and missing cells first; (2) standardises all three columns using the mean and SD (n minus 1 divisor); (3) runs k-means, k = 3, 20 random starts, Lloyd algorithm, seed 412, keeping the lowest within-cluster sum of squares (WCSS); (4) orders segments by mean spend and reports sizes, centres in Hong Kong dollars, visits and items with within-segment SDs, WCSS and mean silhouette. Do not name the segments, do not claim natural customer types, and use no causal language. State assumptions (equal weighting, Euclidean distance, roughly spherical clusters) and limits. Separate results, interpretation and assumptions. Follow the five-clause prompt contract pasted above.
```

## Appendix: Weak Prompt, Varying (Do Not Use)

```text
Check whether my three customer segments are right and tell me if k = 3 is the best choice.
```

## Appendix: Improved Prompt, Varying (Part 1 of 2)

```text
I am a student stress-testing a k-means segmentation of a synthetic teaching dataset of Hong Kong retail customers. The file 'customers_synthetic.csv' has 120 rows and 3 columns, spend_hkd (monthly spend in Hong Kong dollars), visits (visits per month) and items (items per basket), one row per customer, with rows shuffled and no labels. There are no missing-value codes. My main run standardised all three columns, used k = 3, 20 random starts, the Lloyd algorithm and seed 412. My question is: which parts of that segmentation survive changes of seed, scaling and k?
```

## Appendix: Improved Prompt, Varying (Part 2 of 2)

```text
Please write R code (base R + cluster) and Python code (pandas, numpy, scikit-learn) that: (1) prints the number of rows and missing cells first; (2) refits the main run exactly as described, standardising with the n minus 1 divisor; (3) repeats best-of-20 starts under seeds 412, 1, 2, 3, 4, reporting the adjusted Rand index (ARI) vs the main run; (4) refits in raw units, best of 20 starts, seed 412, reporting sizes and ARI vs the main run; (5) fits k = 2, 3, 4 standardised, best of 20 starts, seed 412, reporting WCSS and mean silhouette for each k. Do not choose k from WCSS alone, do not name the segments, and use no causal language. State what each comparison can and cannot prove. Separate results, interpretation and assumptions. Follow the five-clause prompt contract pasted above.
```

## Appendix: Follow-Up Prompts (Copy-Ready, Part 1 of 2)

```text
1. 'Also print the WCSS of all 20 starts, not only the best, and say how many starts reached the best value.'
2. 'Explain each line of this code, and tell me what every default does, especially the algorithm, the number of starts, the initialisation and the scaling divisor.'
3. 'K-means with Euclidean distance after standardisation weights the three variables equally and favours roughly spherical clusters. What can this output not establish, and what would stability and external behavioural evidence each add?'
```

## Appendix: Follow-Up Prompts (Copy-Ready, Part 2 of 2)

```text
4. 'Also run 10 single random starts and report the median pairwise ARI between them.'
5. 'Explain the adjusted Rand index code line by line, and verify it returns 1 for a partition compared with itself and about 0 for random labels.'
6. 'Rewrite your stability claim in one sentence, naming which variations were tried, the ARI for each, and that no truth column exists in real work.'
```

## Appendix: Method-Transfer Prompt (Copy-Ready, Part 1 of 2)

```text
I am a student segmenting a synthetic teaching dataset of CUHK library users. The file 'transfer_library_synthetic.csv' (scoped: E4_12/transfer_library_synthetic.csv) has 90 rows and 3 columns, loans (loans per term), visits (visits per term) and e_sessions (e-resource sessions per term), one row per user, rows shuffled, no labels, no missing-value codes. Question: what segments does k-means (k = 3, equal weighting) find, and how stable are they to seed, scaling and k?
```

## Appendix: Method-Transfer Prompt (Copy-Ready, Part 2 of 2)

```text
Please write R code (base R + cluster) and Python code (pandas, numpy, scikit-learn) that: (1) prints the number of rows and missing cells first; (2) standardises all three columns using the mean and SD (n minus 1 divisor); (3) runs k-means, k = 3, 20 random starts, Lloyd algorithm, seed 4127, keeping the lowest WCSS, and reports sizes, centres in loans, visits and e-sessions with within-segment SDs, WCSS and mean silhouette; (4) repeats best-of-20 under five seeds and (5) refits raw-units (seed 4127), each reporting ARI vs the main run; (6) sweeps k = 2, 3, 4, WCSS and silhouette together, and names one R/Python default difference. Do not name segments, choose k from WCSS alone, or use causal language. State assumptions and limits. Separate results, interpretation and assumptions; finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.
```

## Appendix: Prompt Card (Copy-Ready, Part 1 of 2)

```text
I am a student segmenting synthetic teaching data about [who/what]. File '[file]': [rows] rows, [columns] columns, [variables with units], one row per [unit], rows shuffled, no labels. Missing codes: [codes/none]. Question: what segments does k-means (k = [k], weighting [equal/stated]) find, and how stable are they?
```

## Appendix: Prompt Card (Copy-Ready, Part 2 of 2)

```text
Please write R code (base R + cluster) and Python code (pandas, numpy, scikit-learn) that: (1) prints the number of rows and missing cells first; (2) standardises the stated columns using the mean and SD (n minus 1 divisor); (3) runs k-means (20 random starts, Lloyd, seed [seed], lowest WCSS kept), reporting sizes, raw-unit centres with SDs, WCSS and silhouette; (4) repeats best-of-20 under five seeds and (5) refits raw-units, each reporting ARI vs the main run; (6) sweeps k over [values], WCSS and silhouette together. Do not name the segments, do not choose k from the within-cluster sum of squares alone, and use no causal language. State assumptions and limits. Separate results, interpretation and assumptions; finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.
```


---

## topics/E4/E4_13/prompts/loyalty_prompts.md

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


---

## topics/E4/E4_14/prompts/gain_prompts.md

# Topic E4.14 prompts (source only; students copy from the PDF)

## Weak prompt (do not use; never before the submission gate)

```
Scores went up. Analyse gain_summary_synthetic.csv (scoped: E4_14/gain_summary_synthetic.csv) and tell me if the elective works.
```

## Improved prompt (paste after the five-clause contract, Topic 1.4; post-gate only)

```
I am a student debriefing a synthetic teaching illustration after submitting a post-check. The file 'gain_summary_synthetic.csv' (scoped: E4_14/gain_summary_synthetic.csv) has 1 row and 5 columns: cohort, enrolled, completers, mean_gain_pp and sd_gain_pp. The values are enrolled 45 students, completers 38 students, mean gain 9.5 percentage points and standard deviation of individual gains 8.0 percentage points. There are no missing-value codes. My question is: what are the attrition rate, the standard error of the mean gain and the 95 percent t interval for the mean gain among completers, and what may that interval not be used to claim?
Please write R code (base R only) and Python code (pandas, numpy and scipy) that: (1) prints the number of rows and missing cells first; (2) prints enrolled, completers and the attrition percent; (3) computes the standard error as the standard deviation divided by the square root of completers; (4) uses the t critical value with completers minus 1 degrees of freedom and prints the interval; (5) checks item 1 as 18.0 divided by 4.0 times 6.0 and item 3 as 58 minus 42, all divided by 8. Name the interval method and its degrees of freedom. Do not claim that the gain proves the elective caused improvement, and do not generalise beyond completers. State the assumptions and the attrition, equating and practice-effect limits. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```
1. 'Also print how many students are missing from the comparison, and restate every result as completers only.'
2. 'Explain each line of this code, and tell me what every default does, especially the t quantile, the missing-value handling, and which n divides the standard deviation.'
3. 'This interval treats the 38 gains as independent and uses a t reference distribution. What can it not establish about attrition, equating and practice effects?'
4. 'Recompute the standard error and the interval by hand in the reply, showing the arithmetic.'
5. 'Draft the five-line memo with the headings Measured, Missing, Comparison, Supported and Not supported, and make the last line name a real over-claim.'
```

## Method-transfer prompt

```
I am a student debriefing a synthetic teaching illustration after submitting a post-check. The file 'transfer_gain_summary_synthetic.csv' has 1 row and 5 columns: cohort, enrolled, completers, mean_gain_pp and sd_gain_pp. The values are enrolled 52 students, completers 44 students, mean gain 7.2 percentage points and standard deviation of individual gains 9.6 percentage points. There are no missing-value codes. My question is: what are the attrition rate, the standard error of the mean gain and the 95 percent t interval for the mean gain among completers, and what may that interval not be used to claim?
Please write R code (base R only) and Python code (pandas, numpy and scipy) that: (1) prints the number of rows and missing cells first; (2) prints enrolled, completers and the attrition percent; (3) computes the standard error as the standard deviation divided by the square root of completers; (4) uses the t critical value with completers minus 1 degrees of freedom and prints the interval, and names one default that differs between R and Python; (5) drafts the five-line memo with the headings Measured, Missing, Comparison, Supported and Not supported. Do not claim that the gain proves the elective caused improvement, and do not generalise beyond completers. State the assumptions and the attrition, equating and practice-effect limits. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.
```

## Prompt card

```
I am a student debriefing a synthetic teaching illustration after submitting a post-check. The file '[file]' has [rows] row and [columns] columns: [column names and units]. The values are enrolled [enrolled] students, completers [completers] students, mean gain [mean] percentage points and standard deviation of individual gains [sd] percentage points. Missing codes are [codes/none]. My question is: what are the attrition rate, the standard error of the mean gain and the 95 percent t interval for the mean gain among completers, and what may that interval not be used to claim?
Please write R code (base R only) and Python code (pandas, numpy and scipy) that: (1) prints the number of rows and missing cells first; (2) prints enrolled, completers and the attrition percent; (3) computes the standard error as the standard deviation divided by the square root of completers; (4) uses the t critical value with completers minus 1 degrees of freedom and prints the interval; (5) drafts the five-line memo with the headings Measured, Missing, Comparison, Supported and Not supported. Name the interval method and its degrees of freedom. Do not claim that the gain proves the elective caused improvement, and do not generalise beyond completers. State the assumptions and the attrition, equating and practice-effect limits. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```


---

## topics/E4/E4_2/prompts/prompts.md

# Topic E4.2 prompts (source only; students copy from the PDF appendix)

- Weak prompt: `copy_weak.txt`
- Five-clause contract (Topic 1.4, verbatim): `copy_contract.txt`
- Improved prompt (integrated, covers E4.2.1-E4.2.3): `copy_improved.txt`
- Follow-ups: `copy_followups.txt`
- Prompt card: `copy_card.txt`
- Method-transfer prompt: `copy_transfer.txt`


---

## topics/E4/E4_3/prompts/pca_prompts.md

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


---

## topics/E4/E4_4/prompts/pca_prompts.md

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


---

## topics/E4/E4_5/prompts/belonging_prompts.md

# Topic E4.5 prompts (v1.4) — source only; students copy from the slides

Paste the five-clause contract (Topic 1.4, shown once in the deck) first,
in Copilot on a CUHK account, synthetic or approved open data only.

## Weak prompt (do not use)

```
Is my belonging scale reliable? Analyse belonging_synthetic.csv and tell me if alpha is good enough.
```

## Improved prompt (belonging scale)

```
I am a student analysing a synthetic teaching dataset about sense of belonging at CUHK. The file 'belonging_synthetic.csv' has 240 rows and 5 columns, item1 to item5, one row per student. The values are continuous synthetic scores constructed to reproduce stated item means and covariances; they are not literal questionnaire answers, but treat them as scores on a 1 to 5 scale where higher means stronger belonging. Item5 ('I often feel like an outsider') is reverse-worded and is stored as recorded, so it must be recoded as 6 minus item5 before any total is formed. There are no missing-value codes. My question is: how internally consistent is the five-item total score, and how does each item relate to the rest of the scale?

Please write R code (base R only) and Python code (pandas and numpy) that: (1) prints the number of rows and missing cells first; (2) prints alpha with item5 as recorded, then recodes item5 and shows the recoding in code; (3) prints item means and SDs after recoding; (4) reports raw Cronbach alpha, standardised alpha, k and mean inter-item correlation, naming which alpha is which; (5) reports corrected item-total correlations and alpha if item deleted. Do not delete any item and do not judge validity or dimensionality. State the assumptions (essentially tau-equivalent items, uncorrelated errors, equal gaps between response categories) and what alpha cannot prove. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```
1. 'Also print the uncorrected item-total correlation for each item beside the corrected one, and explain why they differ.'
2. 'Explain each line of this code, and tell me what every default does, especially the SD divisor, the missing-value handling in correlations, and whether any step reverses an item automatically.'
3. 'Alpha assumes essentially tau-equivalent items and uncorrelated errors, and these responses are ordered categories. What can this output not establish, and what evidence would dimensionality and validity each require?'
4. 'Recompute alpha from the item variances and the total variance by hand in the reply, showing the arithmetic.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating k, the mean inter-item correlation, which alpha you report, and that the data are synthetic.'
```

## Method-transfer prompt (study-space scale)

```
I am a student analysing a synthetic teaching dataset about study-space satisfaction. The file 'transfer_studyspace_synthetic.csv' has 180 rows and 6 columns, item1 to item6, one row per student. The values are continuous synthetic scores on a 1 to 5 scale where higher means greater satisfaction. Item6 ('I avoid studying here') is reverse-worded and is stored as recorded, so it must be recoded as 6 minus item6 before any total is formed. There are no missing-value codes. My question is: how internally consistent is the six-item total score, and how does each item relate to the rest of the scale?

Please write R code (base R only) and Python code (pandas and numpy) that: (1) prints the number of rows and missing cells first; (2) prints alpha with item6 as recorded, then recodes item6 and shows the recoding in code; (3) prints item means and SDs after recoding; (4) reports raw Cronbach alpha, standardised alpha, k and mean inter-item correlation, naming which alpha is which; (5) reports corrected item-total correlations and alpha if item deleted, and names one default that differs between R and Python. Do not delete any item and do not judge validity or dimensionality. State the assumptions and what alpha cannot prove. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.
```

## Prompt card

```
I am a student analysing a synthetic teaching dataset about [construct]. The file '[file]' has [rows] rows and [k] columns, [item names], one row per respondent. The values are [continuous synthetic scores / responses] on a [low] to [high] scale where higher means more of [construct]. Item [j] ('[wording]') is reverse-worded and is stored as recorded, so it must be recoded as [low plus high] minus item [j] before any total is formed. Missing codes are [codes/none]. My question is: how internally consistent is the total score, and how does each item relate to the rest of the scale?

Please write R code (base R only) and Python code (pandas and numpy) that: (1) prints the number of rows and missing cells first; (2) prints alpha with the reverse-worded item as recorded, then recodes it and shows the recoding in code; (3) prints item means and SDs after recoding; (4) reports raw Cronbach alpha, standardised alpha, k and mean inter-item correlation, naming which alpha is which; (5) reports corrected item-total correlations and alpha if item deleted. Do not delete any item and do not judge validity or dimensionality. State the assumptions and what alpha cannot prove. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```


---

## topics/E4/E4_6/prompts/prompts.md

# Topic E4.6 prompts (source files; students copy from the slides)

- `weak_prompt.txt` — weak prompt shown as a warning.
- `improved_prompt.txt` — improved EFA prompt for
  `items_synthetic.csv` (240 x 6), minimum residual extraction,
  oblimin rotation, parallel analysis with seed 20261210.
- `five_clause_contract.txt` — Topic 1.4 contract, quoted verbatim.
- `followup_prompts.txt` — one factor, varimax vs oblimin, PCA
  comparison.
- `transfer_prompt.txt` — method-transfer prompt for
  `transport_synthetic.csv (scoped: E4_6/transport_synthetic.csv)` (300 x 6).
- `prompt_card.txt` — fill-in EFA prompt card.

Code checked by running: R 4.3.3 with GPArotation 2026.8.2;
Python 3.12.3 with pandas 2.1.4, numpy 1.26.4, scikit-learn 1.5.2.


---

## topics/E4/E4_7/prompts/E4_7_prompts.md

# Topic E4.7 prompts (source files; students copy from the slides)

## Five-clause prompt contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Weak prompt (do not use)

```text
Cluster these students into types and tell me what each type
is like and why they behave that way.
```

## Improved prompt

```text
You are helping with a FlippedStat lab on k-means clustering.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: students_synthetic.csv (scoped: E4_7/students_synthetic.csv), 12 rows, 3 columns.
Variables: student_id (integer label, do not cluster on it),
study_h (numeric, study hours per week), sleep_h (numeric,
sleep hours per night). Missing values are empty cells; there
are no missing-value codes. Print the number of rows and the
missing count in each column before any clustering.
Question: how does the within-cluster sum of squares (WCSS)
change for k = 1 to 6, and what partition does k = 3 give?
Method: k-means with Euclidean distance on the raw hours.
Do not standardise: both variables are hours, and keeping the
raw scales is my stated choice. Say so in your assumptions.
Write runnable code in R (base R kmeans) and in Python
(pandas and scikit-learn KMeans). Use 50 random starts and
seed 20261210 in both, because k-means has random starts and
local optima. Report WCSS for k = 1 to 6, and for k = 3 the
cluster sizes and centres in hours, sorted by study centre.
Also rerun k = 3 after standardising both variables, naming
which standard deviation you divided by, as a sensitivity
check only. Keep results, interpretation and assumptions in
separate sections. Do not name the clusters, do not call them
natural types, and use no causal language: this is a
partition of 12 synthetic rows, not a discovery about real
students. End with three checks I should perform by hand.
```

## Follow-up 1

```text
Follow-up: rerun k = 3 with only 1 random start for 20
different seeds in R and in Python (try both k-means++ and
random initialisation in Python). Report the smallest and
largest WCSS and how many seeds reach the 50-start value.
Explain what this says about trusting a single run.
```

## Follow-up 2

```text
Follow-up: explain why the standardised WCSS from R scale()
and from scikit-learn StandardScaler differ even when the
partition is identical. Name the standard-deviation
convention each one uses, give the exact ratio of the two
WCSS values for n = 12, and say which value I may compare
with the raw-hours WCSS of 13.500. (Trick: neither.)
```

## Follow-up 3

```text
Follow-up: rerun with k = 4, still 50 starts and seed
20261210, and report WCSS, cluster sizes and centres in
hours. Which k = 3 cluster splits, and does the extra
cluster earn its keep? Answer as a judgement with reasons,
not as a discovery, and do not name the clusters.
```

## Method-transfer prompt

```text
You are helping with a FlippedStat lab on k-means clustering.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: flats_synthetic.csv, 15 rows, 3 columns.
Variables: flat_id (integer label, do not cluster on it),
rent_hkd (numeric, rent in HKD per month), area_sqft
(numeric, floor area in square feet). Missing values are
empty cells; there are no missing-value codes. Print the
number of rows and the missing count in each column first.
Question: what partition does k = 3 give for these flats?
Method: k-means with Euclidean distance after standardising
both variables, because HKD and square feet are
incommensurable units. Name which standard deviation you
divide by in each language.
Write runnable code in R (base R kmeans, scale) and in
Python (pandas, scikit-learn KMeans and StandardScaler).
Use 50 random starts and seed 20261210 in both. Report the
standardised WCSS, the cluster sizes, and the centres back
in HKD and square feet, sorted by rent centre. Explain any
difference between the R and Python WCSS values. Keep
results, interpretation and assumptions separate, do not
name the clusters, and use no causal language. End with
three checks I should perform by hand.
```

## Prompt card

```text
Prompt card: k-means clustering
1. Paste the five-clause contract (Topic 1.4) word for word.
2. Name the file, n, variables, types, units, missing codes.
3. State k (or the k range) and who chose it: you, not the
   algorithm. An elbow is a judgement, not a test.
4. State the scaling decision and defend it: raw units or
   standardised, and which standard deviation you divide by.
5. Demand many random starts (for example 50) and a seed;
   report the WCSS spread if you can.
6. Ask for sizes and centres in the original units, sorted
   so R and Python outputs can be compared (labels switch).
7. Forbid cluster names, "natural types" and causal language.
8. Separate results, interpretation and assumptions; end
   with three checks to perform by hand (C.R.O.S.S.).
```


---

## topics/E4/E4_8/prompts/prompts.md

# E4.8 prompts (source only)

See copy_weak.txt, copy_improved.txt, copy_followups.txt, copy_transfer.txt, copy_card.txt and copy_contract.txt in this folder. Students copy from the slides/appendix.


---

## topics/E4/E4_9/prompts/E4_9_prompts.md

# Topic E4.9 prompts (source files; students copy from the slides)

## Five-clause prompt contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Weak prompt (do not use)

```text
Validate these clusters and tell me how accurate the three
student types are and what each type is like.
```

## Improved prompt

```text
You are helping with a FlippedStat lab on cluster validity.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: students_synthetic.csv (scoped: E4_9/students_synthetic.csv), 12 rows, 3 columns.
Variables: student_id (integer label, do not cluster on it),
study_h (numeric, study hours per week), sleep_h (numeric,
sleep hours per night). Missing values are empty cells; there
are no missing-value codes. Print the number of rows and the
missing count in each column before any clustering.
Question: how good is the k-means partition, for k = 2, 3, 4,
and how stable is the k = 3 partition under noise?
Method: k-means with Euclidean distance on the raw hours.
Do not standardise: both variables are hours, and keeping the
raw scales is my stated choice. Say so in your assumptions.
Write runnable code in R (base R kmeans, cluster silhouette)
and in Python (pandas, scikit-learn KMeans and silhouette
functions). For the silhouette part use 50 random starts and
seed 20261210 in both languages, because k-means has random
starts and local optima. Report the mean silhouette for
k = 2, 3, 4. At k = 3 also report the cluster sizes sorted by
study centre, the per-cluster mean silhouettes in that order,
the smallest and largest individual silhouette widths, and
a, b and s for student_id 7 from the distance matrix.
Then run this stability protocol exactly: 200 repetitions;
in each repetition add normal noise with standard deviation
1.5 to study_h and 0.4 to sleep_h, student by student in file
order, study draw then sleep draw; refit k = 3 by Lloyd's
algorithm from the four fixed starts (rows 1, 5, 9),
(2, 6, 10), (3, 7, 11) and (4, 8, 12) of the perturbed data,
keeping the fit with the smallest within-cluster sum of
squares; compare each refit with the original k = 3 partition
by co-membership agreement over all 66 pairs. In Python use
random.Random(7) and its gauss draws. In R use set.seed(7)
and rnorm draws in the same order, and state that the two
random streams differ, so the two stability summaries need
not agree exactly. Report the mean agreement, the 10th
percentile defined as the 20th smallest of the 200 values,
and the exact-recovery rate in each language.
Keep results, interpretation and assumptions in separate
sections. Do not name the clusters, do not call them natural
types, do not report any accuracy, and use no causal
language: there are no true labels in this file. End with
three checks I should perform by hand.
```

## Follow-up 1

```text
Follow-up: rerun the stability protocol with the noise
standard deviations halved, to 0.75 for study_h and 0.2 for
sleep_h, keeping 200 repetitions, seed 7, the same four fixed
starts and the same draw order in R and in Python. Report
the mean co-membership agreement, the 20th smallest value
and the exact-recovery rate in each language, and explain
why a better-looking stability number at smaller noise does
not by itself prove that three clusters are real.
```

## Follow-up 2

```text
Follow-up: standardise study_h and sleep_h first, then report
the mean silhouette at k = 3 for the same partition in R and
in Python. Name which standard deviation each language
divides by. Explain why the two standardised mean
silhouettes agree even though the standard-deviation
conventions differ, and say whether either value may be
compared with the raw-hours mean silhouette. (Trick: no.)
```

## Follow-up 3

```text
Follow-up: at k = 3 in raw hours, list the individual
silhouette width of every student in file order, in R and in
Python. Which student has the smallest width, which cluster
is that student in when clusters are sorted by study centre,
and what does a small width say about that student's
membership? Do not rename or relabel the student as a type.
```

## Method-transfer prompt

```text
You are helping with a FlippedStat lab on cluster validity.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: shops_synthetic.csv, 15 rows, 3 columns.
Variables: shop_id (integer label, do not cluster on it),
footfall_day (numeric, customers per day), rent_hkd (numeric,
rent in HKD per month). Missing values are empty cells; there
are no missing-value codes. Print the number of rows and the
missing count in each column before any clustering.
Question: how good is the k-means partition for k = 2, 3, 4,
and how stable is the k = 3 partition under noise?
Method: k-means with Euclidean distance after standardising
both variables, because customers per day and HKD per month
are incommensurable units. Name which standard deviation you
divide by in each language, and say so in your assumptions.
Write runnable code in R (base R kmeans and scale, cluster
silhouette) and in Python (pandas, scikit-learn KMeans,
StandardScaler and silhouette functions). For the silhouette
part use 50 random starts and seed 20261210 in both
languages. Report the mean silhouette for k = 2, 3, 4. At
k = 3 also report the cluster sizes and the centres back in
customers per day and HKD, sorted by footfall centre, the
per-cluster mean silhouettes in that order, and the smallest
and largest individual silhouette widths.
Then run this stability protocol exactly: 200 repetitions;
in each repetition add normal noise with standard deviation
140 to footfall_day and 5000 to rent_hkd, shop by shop in
file order, footfall draw then rent draw; re-standardise the
perturbed data inside the repetition, because the whole
pipeline is refitted; refit k = 3 by Lloyd's algorithm from
the five fixed starts (rows 1, 6, 11), (2, 7, 12), (3, 8, 13),
(4, 9, 14) and (5, 10, 15) of the perturbed standardised
data, keeping the fit with the smallest within-cluster sum
of squares; compare each refit with the original k = 3
partition by co-membership agreement over all 105 pairs.
In Python use random.Random(11) and its gauss draws. In R
use set.seed(11) and rnorm draws in the same order, and state
that the two random streams differ. Report the mean
agreement, the 10th percentile defined as the 20th smallest
of the 200 values, and the exact-recovery rate in each
language. Explain any difference between the R and Python
silhouette values.
Keep results, interpretation and assumptions in separate
sections. Do not name the clusters, do not call them natural
types, do not report any accuracy, and use no causal
language: there are no true labels in this file. End with
three checks I should perform by hand, and finish with a
one-sentence C.R.O.S.S. audit of your own output.
```

## Prompt card

```text
Prompt card: cluster validity
1. Paste the five-clause contract (Topic 1.4) word for word.
2. Name the file, n, variables, types, units, missing codes.
3. State the scaling decision and defend it; silhouettes from
   different scalings are never compared with each other.
4. State the k range you chose and demand the mean silhouette
   at every k, plus per-cluster means and the range of the
   individual widths at your chosen k. No threshold folklore.
5. For stability, pin the whole protocol: perturbation size,
   repetitions, seed, draw order, starts, algorithm, and the
   label-free agreement measure. Refit everything each time.
6. Report the distribution of agreement (mean, a low
   percentile, exact-recovery rate), never one resample.
7. Forbid cluster names, "natural types", accuracy claims and
   causal language: clustering has no true labels.
8. Separate results, interpretation and assumptions; end
   with three checks to perform by hand (C.R.O.S.S.).
```


---

## topics/E5/E5_1/prompts/prompts.md

# E5.1 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.1 (Pre-check: Are You Ready for Time Series?). The file 'data/synthetic.csv' (scoped: E5_1/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Load a synthetic monthly series in R and Python, plot it against time, and compute mean, first differences and percentage changes; verify both languages agree.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_10/prompts/prompts.md

# E5.10 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.10 (Forecasts in Practice). The file 'data/synthetic.csv' (scoped: E5_10/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Run rolling-origin evaluation (at least three origins) for seasonal naive versus a decomposition or SARIMA forecast on synthetic data in R and Python; tabulate MAE by horizon.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_11/prompts/prompts.md

# E5.11 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.11 (Copilot Lab: Build a Seasonal Forecast). The file 'data/synthetic.csv' (scoped: E5_11/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Prompt an AI assistant to build the seasonal forecast pipeline on synthetic data; run the returned R and Python code, verify holdout metrics against seasonal naive, and log every correction made.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_12/prompts/prompts.md

# E5.12 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.12 (Audit Lab: The Forecast That Peeked). The file 'data/synthetic.csv' (scoped: E5_12/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Reproduce the peeked pipeline on synthetic data in R and Python, then rebuild it leak-free; tabulate claimed versus corrected MAE/RMSE/MAPE and interval coverage.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_13/prompts/prompts.md

# E5.13 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.13 (Post-check and Forecast Memo). The file 'data/synthetic.csv' (scoped: E5_13/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Produce the full pipeline on a fresh synthetic 72-month series in R and Python (plot, decomposition or SARIMA, baselines, holdout metrics, intervals) and export the numbers used in the memo.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_2/prompts/prompts.md

# E5.2 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.2 (What Makes a Time Series Different). The file 'data/synthetic.csv' (scoped: E5_2/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Create a synthetic 36-month series with trend plus seasonality plus noise in R and Python, plot it, and report period, mean and lag-1 correlation.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_3/prompts/prompts.md

# E5.3 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.3 (Moving Averages and Smoothing). The file 'data/synthetic.csv' (scoped: E5_3/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Compute 3-month trailing, 3-month centred and 12-month moving averages for a synthetic 36-month series in R and Python; plot raw versus smoothed and report end-point losses.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_4/prompts/prompts.md

# E5.4 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.4 (Seasonal Decomposition: The Additive Model). The file 'data/synthetic.csv' (scoped: E5_4/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Run additive decomposition on a synthetic 48-month series in R and Python; extract seasonal profile, verify it sums to zero, plot residuals and compute R-squared.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_5/prompts/prompts.md

# E5.5 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.5 (Multiplicative Models and Transformations). The file 'data/synthetic.csv' (scoped: E5_5/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Compare additive decomposition of a synthetic series with decomposition of its log in R and Python; plot both residual spreads and back-transform a log forecast.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_6/prompts/prompts.md

# E5.6 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.6 (Forecasting and Honest Evaluation). The file 'data/synthetic.csv' (scoped: E5_6/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Split a synthetic 60-month series at month 48 in R and Python; forecast the holdout by seasonal naive and by decomposition; report MAE, RMSE and MAPE for both.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_7/prompts/prompts.md

# E5.7 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.7 (Autocorrelation). The file 'data/synthetic.csv' (scoped: E5_7/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Compute ACF to lag 24 for a synthetic trending seasonal series and for its decomposition residuals in R and Python; compare shapes and bands.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_8/prompts/prompts.md

# E5.8 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.8 (Autoregression and Differencing). The file 'data/synthetic.csv' (scoped: E5_8/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Difference a synthetic monthly series (lag 1 and lag 12), fit AR(1) and AR(2) by regression in R and Python, compare residual ACF, and re-integrate a 6-step forecast to levels.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/E5/E5_9/prompts/prompts.md

# E5.9 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic E5.9 (ARIMA and SARIMA). The file 'data/synthetic.csv' (scoped: E5_9/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: Fit SARIMA(1,1,1)(1,1,1)12 and a simpler rival to a synthetic 96-month series in R and Python; compare residual ACF and 12-step forecasts with 80% and 95% intervals.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).


---

## topics/W01/T1_1/prompts/check_course_hours_prompts.md

# Topic 1.1 prompts: checking a course-hours claim and drafting a study plan

Use Copilot with your CUHK account. Course data and synthetic teaching data only.

## Weak prompt (do not use)

> How many hours is this course? Make me a study plan.

It names no file, no variables, no missing-value check and no method, so the
tool must guess which hours you mean and its answer cannot be checked.

## Improved prompt (paste after the five-clause prompt contract, Topic 1.4; revisited in Topic 1.9)

> I am a new FlippedStat student checking a claim about course hours and
> drafting a study plan. The file course_hours.csv has 9 rows and 3 columns:
> component (text: Block A-E, E1-E4), group (text: core or elective) and hours
> (numeric, expected learning hours, no missing-value code; report any
> blanks). These are content-derived hours. A second file week1_topics.csv
> has 9 rows: topic (text, 1.1-1.9) and hours (numeric). A third file
> spec_hours.csv has 5 rows (Core, E1-E4) with the same columns; these are
> the separate spec-planned hours, so do not mix the two bases. My questions
> are: do the five core blocks sum to the claimed 115.82 hours, do the Week 1
> topics sum to 10.87 hours, and what total does the core plus two electives
> give on each basis, compared with the content-derived endorsement range of
> 134.99-137.82 hours and the corrected spec-basis range of 130-133.75 hours
> (originally stated as 131-133.75)? Please write R code (base R) and Python
> code (pandas) that: (1) prints the number of rows and the missing count
> for each file first; (2) recomputes the core, Week 1, electives,
> endorsement-range and distinction totals by addition, separately for each
> basis; (3) drafts a study plan by dividing the content-derived core total
> by 8 hours per week. There is no randomness, so no seed is needed; say so.
> Present computed results, interpretation and assumptions in separate
> sections, with no causal language. Follow the five-clause prompt contract
> pasted above.

Shipped code: `code/check_course_hours.R`, `code/check_course_hours.py`.
Verbatim outputs: `outputs/check_course_hours_r.txt`,
`outputs/check_course_hours_python.txt` (versions printed in the outputs).

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line, and tell me how the code selects the
   two smallest and two largest electives. What would go wrong if a row were
   missing its hours value?"
3. Check the claim / cross-check: "On the spec-planned basis, the endorsement range was originally stated as 131-133.75 hours, but recomputing from core 107 plus the two smallest electives (E4 11.25 and E2 11.75) gives 130 hours. Show which pair of electives gives each end, explain why the corrected spec-basis range is 130-133.75 hours, and distinguish it from the content-derived range of 134.99-137.82 hours without mixing the two bases. Then repeat the totals in the other language so I can cross-check."

## Prompt card (fill in the blanks and reuse)

> I am a [role] checking [claim] about [context]. The file [file] has [n]
> rows; [var1] is [type, unit, missing code] and [var2] is [type]. My
> question is [total / range / plan]. Please write R (base R) and Python
> (pandas) code that prints n and missing counts first, then recomputes
> [totals] by [method]. There is no randomness, so no seed is needed; say so.
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.


---

## topics/W01/T1_2/prompts/sleep_pm25_prompts.md

# Topic 1.2 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the average sleep and PM2.5? Analyse my data.

It names no file, no variable, no unit, no missing-value code and no
method, so the tool must guess — and its guess cannot be checked. It also
does not say whether "average" means the mean or the median, nor whether
the answer should describe the sample or claim something about a
population.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file
> `sleep_synthetic.csv (scoped: T1_2/sleep_synthetic.csv)` has 13 rows and 2 columns: `student_id` (integer)
> and `sleep_h` (numeric, weeknight sleep in hours, with -99 meaning
> missing). The file `pm25_synthetic.csv` has 11 rows and 2 columns:
> `morning` (integer, recorded order) and `pm25_ug_m3` (numeric, roadside
> PM2.5 in micrograms per cubic metre, with -99 meaning missing). My
> questions are: (1) for weeknight sleep of CUHK first-year students, and
> for weekday-morning PM2.5 at one Sha Tin site this term, identify the
> population, the sample, the parameter and the statistic in each case;
> (2) summarise each variable with its mean, median, range and sample
> standard deviation, and count how many PM2.5 readings are above 35.
> Please write R code (base R) and Python code (pandas and numpy) that
> prints the number of rows and the missing count for each file first,
> before any summary, and removes the -99 missing code explicitly. There
> is no randomness, so no seed is needed; say so. Present the
> identification, the computed results, the interpretation and the
> assumptions in separate sections, state which numbers are statistics
> (sample) and which parameter each one estimates, and use no causal
> language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. "Explain each line of this code, and tell me what every default argument
   does — especially the denominator in R `sd()`, in pandas `.std()` and
   in numpy `std()`. Why do the three not all agree by default?"
3. "Check the scope: which of these numbers describe only the recorded
   rows, and what extra assumptions would I need before claiming anything
   about all first-year students or all weekday mornings this term?"
4. "Produce a dot plot of `sleep_h` with the mean and median marked, in
   both R and Python so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; [var] is [type, unit, missing code]. My question is [question]:
> identify the population, sample, parameter and statistic, then summarise
> [var] with mean, median, range and sample standard deviation. Please
> write R (base R) and Python (pandas, numpy) code that prints n and the
> missing count first and removes the missing code explicitly. No
> randomness, so no seed is needed; say so. Separate identification,
> results, interpretation and assumptions; no causal language. Follow the
> five-clause prompt contract.


---

## topics/W01/T1_3/prompts/scales_summaries_prompts.md

# Topic 1.3 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the average faculty and the average satisfaction? Analyse my data.

It names no file, no variable, no scale and no method, so the tool must
guess — and averaging the codes is exactly the trap this topic warns about.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching survey data.
> The file `faculty_survey_synthetic.csv` has 100 rows: `student_id`
> (identifier), `faculty` (nominal: Arts, Science, Medicine) and
> `faculty_code` (integer storage codes 1, 2, 3 in that order). The file
> `satisfaction_synthetic.csv (scoped: T1_3/satisfaction_synthetic.csv)` has 40 rows: `respondent_id` (identifier),
> `satisfaction_code` (ordinal codes 1–5) and `satisfaction_label`
> (Very dissatisfied, Dissatisfied, Neutral, Satisfied, Very satisfied).
> There are no missing values; a blank would mean missing. My question
> is: which summaries are meaningful for each scale, and what happens to
> a mean of the codes under an allowed relabelling or recoding? Please
> write R code (base R, using an ordered factor for satisfaction) and
> Python code (pandas, using an ordered Categorical) that: (1) prints
> the number of rows and the missing count for each file first;
> (2) tabulates counts and proportions and finds the mode of `faculty`;
> (3) finds the median category of satisfaction from cumulative
> proportions; (4) also computes the mean of each set of codes, then
> recomputes it after relabelling Arts = 3, Science = 1, Medicine = 2
> and after recoding satisfaction as 1, 2, 3, 4, 10, so I can see the
> trap. There is no randomness, so no seed is needed; say so. Present
> computed results, interpretation and assumptions in separate sections,
> with no causal language. Follow the five-clause prompt contract pasted
> above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed." (For
   example, R's `median()` on an ordered factor errors with "need
   numeric data" — the median category must come from cumulative
   proportions instead.)
2. "Explain each line of this code, and tell me what every default
   argument does — especially how `factor()` in R and `value_counts()`
   in pandas order the categories if I do not state the order myself."
3. "Check the assumptions: is a mean of the satisfaction codes defensible
   here? What would I have to assume, and what else should I report?"
4. "Cross-check: tabulate both variables in the other language and
   confirm the counts, proportions, mode and median category agree;
   explain any difference in ordering or formatting."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has
> [n] rows; [var1] is [nominal / ordinal / interval / ratio, categories
> or unit, missing code] and [var2] is [scale, categories or unit]. My
> question is which summaries are meaningful for each scale. Please
> write R (base R, ordered factor for ordinal variables) and Python
> (pandas, ordered Categorical) code that prints n and missing counts
> first, then tabulates counts and proportions, finds the mode and the
> median category from cumulative proportions, and shows what an
> allowed relabelling or recoding does to any mean of codes. Separate
> results, interpretation and assumptions; no causal language. Follow
> the five-clause prompt contract.


---

## topics/W01/T1_4/prompts/audit_clinic_prompts.md

# Topic 1.4 — Prompts (Prompt → Code → Result: upload-safety audit)

Synthetic teaching data only. Use Copilot Chat with your CUHK account.
Paste the five-clause prompt contract (slide "The Prompt Contract, Quoted
Exactly" in this topic) at the start of the lab first. The R and Python code
inspects the CSV locally on your own machine and uploads nothing; the
upload decision itself remains a human decision under the course rule —
neither the tool nor the code grants permission.

Files: `data/clinic_survey_synthetic.csv` (synthetic, 12 rows, 6 columns),
`code/audit_clinic_synthetic.R`, `code/audit_clinic_synthetic.py`,
`outputs/audit_clinic_r.txt`, `outputs/audit_clinic_python.txt`.
Run from the topic folder: `Rscript code/audit_clinic_synthetic.R` and
`python3 code/audit_clinic_synthetic.py`.

## Weak prompt (do not use)

> Is this clinic file safe to upload? Analyse my data and tell me the
> average wait.

It names no file, no variables, no missing-value codes and no method, and
it asks the tool to make a permission decision that only a human applying
the course rule may make. Its answer cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major. I am auditing a synthetic teaching file
> before any upload decision, and the decision itself stays with me and
> the course rule — do not decide permission for me. The file
> `clinic_survey_synthetic.csv` has 12 rows and 6 columns: `record_id`
> (text, one value per row), `age_years` (integer, years), `wait_min`
> (numeric, minutes, with -99 meaning missing), `visit_type` (categorical:
> GP, nurse, physio), `satisfaction` (integer 1–5, blank meaning missing)
> and `has_free_text` (yes/no). My question is: draft a data dictionary
> for these columns, and audit the file for upload-safety risks —
> identifier-like columns, missing-value codes, and free-text rows — and
> propose, with reasons, what a human must check before any upload. Please
> write R code (base R) and Python code (pandas) that I run locally,
> uploading nothing, which: (1) prints the number of rows and columns and
> the missing count in each column first; (2) reports each column's type,
> blank/NA count, -99 count and number of unique values; (3) flags
> identifier-like column names; (4) computes the valid n, mean, standard
> deviation and median of `wait_min` after removing -99. Check your
> assumptions about types and missing codes, and state them. There is no
> randomness, so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections, with no causal
> language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed." The output
   changes from a guess to an explained fix that you can re-run locally.
2. Explain the code: "Explain each line of this code, and tell me what
   every default does — especially how blanks and -99 are treated when
   the file is read, and which denominator the standard deviation uses."
   This is how the R/Python type and missing-value differences surface.
3. Check assumptions / alternative: "What could this audit miss? Suggest
   what else a human should inspect — for example free-text content or
   combinations of columns that could identify someone — before any
   upload decision." A good answer widens the human checklist; it must
   not convert the audit into permission.
4. Same analysis in the other language / publication plot: "Give me the
   same audit in the other language so I can cross-check, and a
   publication-quality bar chart of missing counts by column." Agreement
   between the two runs is a check, not proof, and the chart must show
   the -99 code separately from blanks.

## Prompt card (fill in the blanks)

> I am a non-statistics major auditing [synthetic / approved open] file
> [file] ([n] rows) before any upload decision, which stays with me and
> the course rule. Columns: [var1] ([type, unit, missing code]), [var2]
> ([type, categories]), [var3] ([type, missing code]). Draft a data
> dictionary and audit identifier-like columns, missing codes and
> free-text rows; propose with reasons what a human must check. Write R
> (base R) and Python (pandas) code to run locally, uploading nothing,
> printing rows, columns and missing counts first, then types, unique
> counts, identifier-like flags and [summary] after removing [missing
> code]. State assumptions; no randomness, so no seed; separate results,
> interpretation and assumptions; no causal language. Follow the
> five-clause prompt contract.


---

## topics/W01/T1_5/prompts/quiz_recompute_prompts.md

# Topic 1.5 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the lab first, then the
improved prompt below it.

## Five-clause prompt contract (paste verbatim, Spec. v3.5 §3.3)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

## Weak prompt (do not use)

> What is the mean quiz score? Analyse my data and tell me if studying
> helps.

It names no file, no variable, no missing-value code and no method, and
"helps" invites a causal claim. The tool must guess — and its guess
cannot be checked. A fluent answer to this prompt is generated text,
not evidence that anything was calculated.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The
> file `data/quiz_synthetic.csv (scoped: T1_5/quiz_synthetic.csv)` has 20 rows and 3 columns: `id`
> (integer), `quiz_score` (numeric, marks out of 100, blank means
> missing) and `study_hours` (numeric, hours). My questions are: how
> many scores are missing, what are the mean, median and standard
> deviation of `quiz_score`, and is `quiz_score` associated with
> `study_hours` (association only, no causal claim)? I also want to see
> how a sample mean varies from run to run. Please write R code (base
> R) and Python code (pandas, numpy, scipy) that: (1) prints the number
> of rows and the missing count first; (2) computes the valid n, sum,
> mean, median, standard deviation (state the denominator), 10%
> trimmed mean, first and third quartiles (state the quantile method)
> and the correlation; (3) bootstrap-resamples the recorded scores
> with replacement, resample size equal to the valid n, 1000
> repetitions, with seed 2026 set in each language, and prints the
> mean and standard deviation of the resample means, their 2.5% and
> 97.5% percentiles, and the first 8 resample means; (4) checks and
> states its assumptions and defaults: how missing values are handled,
> which standard-deviation denominator is used, and which quantile
> definition is used. Present computed results, interpretation and
> assumptions in separate sections, with no causal language. Follow the
> five-clause prompt contract pasted above.

The deterministic summaries need no seed, because nothing in them is
random; the seed belongs only to the bootstrap resampling.

Shipped code checked by running: `code/quiz_recompute.R` and
`code/quiz_recompute.py`. Verbatim outputs:
`outputs/quiz_recompute_r.txt` and `outputs/quiz_recompute_python.txt`.
Run both from the topic folder so the relative `data/` path resolves.

## Follow-up prompts

- **Debug an error:** "Here is the error message I got: [paste it].
  Explain what it means and give me corrected code, showing exactly
  what changed." What changes: a guess becomes an explained fix that
  you can re-run and compare line by line.
- **Explain the code and its defaults:** "Explain each line of this
  code, and tell me what every default argument does — especially
  `na.rm` and `trim` in R, and `ddof` in numpy versus pandas." What
  changes: hidden defaults (for example `numpy.std` dividing by n
  unless `ddof=1`) become explicit choices you can defend.
- **Check assumptions / suggest an alternative:** "Is the mean a fair
  summary of these scores? What else should I report, and what would
  change if the two blanks were not missing at random?" What changes:
  the reply must discuss the median, the spread and the missing-data
  assumption instead of defending one number.
- **Publication-quality plot:** "Produce a dot plot of `quiz_score`
  with the mean and median marked, in both R and Python so I can
  cross-check, and save the plotting code." What changes: the figure
  becomes reproducible code, not a pasted image of unknown origin.
- **Cross-language check:** "Run the same calculation in the other
  language and list any numbers that differ, with the reason for each
  difference." What changes: deterministic summaries should agree
  exactly; bootstrap values will differ because the R and Python
  random streams differ even at the same seed value — that difference
  is expected, and agreement on the deterministic numbers is a check,
  not a proof.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context, synthetic or approved
> open data only]. The file [file] has [n] rows; [var1] is [type, unit,
> missing code] and [var2] is [type, unit]. My question is [summary /
> association / run-to-run variation]. Please write R (base R) and
> Python (pandas, numpy, scipy) code that prints the row count and
> missing counts first, then computes [statistics, stating
> denominators and quantile method], sets seed [seed] before any
> resampling with [repetitions] repetitions, and states its
> assumptions and defaults. Separate computed results, interpretation
> and assumptions; no causal language. Follow the five-clause prompt
> contract pasted above.

Ship the prompt, the code files, the verbatim outputs and the data
together: that bundle is what makes the analysis reproducible.


---

## topics/W01/T1_6/prompts/excel_verification_prompts.md

# Topic 1.6 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the session first, then the
improved prompt below. Never paste real student records into the prompt.

## Weak prompt (do not use)

> Analyse my quiz data and tell me the average and standard deviation.

It names no file, no variables, no missing-value rule, no divisor for the
standard deviation and no checks, so the tool must guess — and its guess
cannot be checked. It may silently treat blanks as zeros or report a
population standard deviation when you wanted a sample one.

## Improved prompt (use this)

> I am a non-statistics major learning to verify spreadsheet summaries, and
> I am analysing synthetic teaching data only. The file
> `data/w01_quiz_synthetic.csv` has 20 rows and 3 columns: `id` (integer,
> 1–20), `quiz_score` (numeric, marks, with a blank cell meaning missing —
> there are exactly 2 blanks, there is no −99 or other missing-value code,
> and a blank must never be turned into 0) and `study_hours` (numeric,
> hours, complete for all 20 rows). My question is: do the Excel checks
> COUNT, COUNTA, COUNTBLANK, AVERAGE, MEDIAN, MIN, MAX, STDEV.S, STDEV.P
> and the pivot-table band means reproduce when the same file is analysed
> in R and Python? Please write runnable base R code and Python code
> (pandas and numpy) using the relative path above that: (1) prints the
> number of rows and the COUNT / COUNTA / COUNTBLANK equivalents first,
> distinguishing blank cells from text and from numbers; (2) computes SUM,
> AVERAGE, MEDIAN, MIN and MAX; (3) computes STDEV.S (divisor n−1) and
> STDEV.P (divisor n), stating the divisor and every default you rely on;
> (4) forms 10-mark bands [30,40), …, [80,90), prints the count and mean
> in each band as a pivot table would, and compares the count-weighted
> grand mean with the unweighted average of the band means; and (5)
> repeats the mean, median and STDEV.S for the first five rows as a
> hand-check. Check the assumptions explicitly: how blanks and text are
> handled, the even-n median, sample versus population standard deviation,
> and the quantile convention if you report quartiles. There is
> no randomness, so no seed is needed; say so. Present computed
> results, interpretation and assumptions in separate sections, with no
> causal language. Follow the five-clause prompt contract pasted above.

Shipped code and verbatim outputs: `code/excel_checks.R`,
`code/excel_checks.py`, `outputs/excel_checks_r.txt`,
`outputs/excel_checks_python.txt`. Excel cross-check formulas (scores in
`B2:B21`): `=COUNT(B2:B21)`, `=COUNTA(B2:B21)`, `=COUNTBLANK(B2:B21)`,
`=SUM(B2:B21)`, `=AVERAGE(B2:B21)`, `=MEDIAN(B2:B21)`, `=MIN(B2:B21)`,
`=MAX(B2:B21)`, `=STDEV.S(B2:B21)`, `=STDEV.P(B2:B21)`, and the helper
`=IF(B2="","",FLOOR(B2,10))` for pivot bands.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing exactly what changed." The
   output changes from a guess to an explained fix that you can re-run.
2. Explain the defaults: "Explain each line of this code and every default
   argument — especially `sd()` in R, `std()` in pandas and `ddof` in
   numpy — and say which Excel function each one matches." This is how the
   STDEV.S versus STDEV.P difference surfaces before it bites.
3. Check assumptions: "What could make these summaries misleading — blanks,
   text in numeric cells, the low score of 33, or the choice of divisor?
   What else should I report?" A good answer names the two blanks and the
   divisor rather than defending a single number.
4. Publication plot, cross-language: "Produce a publication-quality dot
   plot of `quiz_score` with the mean and median marked, in both R and
   Python, so I can cross-check the two figures." The dot plot in this
   topic is that figure, redrawn in TikZ from the same numbers.
5. Cross-check in Excel: "Give me the Excel formulas that reproduce each
   number in your output, cell range by cell range, so I can verify them
   in my workbook." Agreement across Excel, R and Python is the check.

## Prompt card (fill in the blanks and reuse)

> I am a [role] analysing [synthetic / approved open] data. The file
> [path] has [n] rows and [k] columns: [var1] is [type, unit, missing
> rule — blank or code, stated exactly] and [var2] is [type, unit]. My
> question is [question], and the method is [method]. Please write base R
> and Python (pandas, numpy) code that prints the row count and the
> missing count first, distinguishes blank from text from numbers, states
> every divisor and default (especially for standard deviations), and
> repeats one small hand-checkable subset. Check the assumptions
> explicitly. [There is no randomness, so no seed is needed / set seed
> …]. Separate results, interpretation and assumptions; no causal
> language. Follow the five-clause prompt contract.


---

## topics/W01/T1_7/prompts/run_code_prompts.md

# Topic 1.7 prompts (Prompt -> Code -> Result)
Paste into Copilot (CUHK account) after the five-clause contract (Topic 1.4; revisited in Topic 1.9);
synthetic or approved open data only.

## Weak prompt
"Analyse my quiz data and give me the average."

## Improved prompt (full, as on slide)
I am a non-statistics major learning to run AI-written code. The synthetic
file `data/w01_quiz_synthetic.csv` has 20 rows and 3 columns: `id` (integer),
`quiz_score` (numeric, marks out of 100, blank = missing) and `study_hours`
(numeric, hours). My question is: what are the mean, median and sample SD of
`quiz_score`, and how many scores actually entered them? Please write R code
(base R) and Python code (pandas) that: (1) prints the column names, then the
rows read, blank count and n used, before any statistic; (2) states the blank
rule explicitly (`na.rm = TRUE` in R; note pandas' skipna default); (3) uses
the sample SD (denominator n-1) and says so; (4) as a seed check, prints five
pseudo-random draws with seed 42 (`set.seed(42)` / `random.Random(42)`) and
warns that the two sequences need not match. Present computed results,
interpretation and assumptions in separate sections, with no causal language.
Follow the five-clause prompt contract pasted above (Topic 1.4; revisited in Topic 1.9).

## Follow-ups
1. Debugging: "Here is the error/warning I got: [paste]. Explain it bottom-up
   and give corrected code, showing what changed."
2. Explain defaults: "Explain each line and every default: na.rm, skipna,
   ddof, and why seed 42 differs between R and Python."
3. Cross-check: "Recompute the mean by hand from the 18 scores and confirm
   n used; what would blanks-as-zero give, and why is that wrong?"

## Prompt card
I am a [role] analysing [context]. The file [file] has [n] rows; [var] is
[type, unit, blank/missing code]. My question is [question + method]. Please
write R (base R) and Python (pandas) code that prints column names, rows,
missing and n used first, states the blank rule and SD denominator, and sets
a seed only if anything is random. Separate results, interpretation and
assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W01/T1_8/prompts/capability_probe_prompts.md

# Topic 1.8 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Ground truth (Excel, known in advance): 20 rows, 2 missing, 18 used,
sum 1083, mean 60.17, median 61.0, sample SD 10.46, histogram counts
1, 1, 6, 7, 2, 1. The blanks-as-zero fingerprints are mean 54.15, median 59.0 and sample
SD 21.0 (denominator n-1; population SD would be 20.47). The five-clause
contract is copy-ready in the deck appendix; no separate handout is needed.

## Weak prompt (do not use)

> Analyse the quiz scores and tell me the average.

It names no file structure, no missing-value rule and no method, so the
tool must guess — and its guess cannot be checked. An illustrative reply
of that kind reports "mean 54.15", counting the two blanks as zeros.

## Improved prompt (use this)

> I am a non-statistics major running a capability probe on synthetic
> teaching data. The file `w01_quiz_synthetic.csv` has 20 rows and
> 3 columns: `id` (integer), `quiz_score` (numeric, marks, blank meaning
> not recorded — a blank is not zero) and `study_hours` (numeric, hours,
> no blanks). My question is: what are the rows read, missing scores,
> scores used, mean, median and sample SD of `quiz_score`, and its
> histogram with left-closed bins [30,40), [40,50), [50,60), [60,70),
> [70,80), [80,90)? Please write R code (base R) and Python code
> (pandas, numpy) that: (1) prints rows, columns and the missing count
> first; (2) computes those summaries, excluding blanks; (3) checks that
> the histogram total equals the scores used and compares mean with
> median. There is no randomness, so no seed is needed; say so. Present
> results, interpretation and assumptions in separate sections, make no
> causal claim about `study_hours`, state whether you executed the code,
> and follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed." (An R mean
   of `NA` usually means `na.rm = TRUE` was forgotten.)
2. "Explain each line of this code, and tell me what every default does —
   especially `na.rm` in R, `ddof` in Python, and which side of each
   histogram bin is closed."
3. "The two blanks mean 'not recorded'. Confirm your code excludes them
   rather than counting them as zero, and tell me what would change if
   it did not."
4. "Now produce the same summaries in the other language, printing rows
   and missing counts first, so I can compare."

## Prompt card (fill in the blanks)

> I am a non-statistics major running a capability probe on synthetic
> teaching data. The file [file] has [n] rows and [k] columns: [var1] is
> [type, unit, blank/missing rule] and [var2] is [type, unit]. My question
> is: what are the rows read, missing values, values used, mean, median
> and sample SD of [var1], and its histogram with left-closed bins
> [bins]? Please write R code (base R) and Python code (pandas, numpy)
> that prints rows, columns and the missing count first, excludes blanks
> (never as zero), checks that the histogram total equals the values
> used, and compares mean with median. State the seed if anything is
> random. Separate results, interpretation and assumptions; no causal
> language; state whether you executed the code. Follow the five-clause
> prompt contract.


---

## topics/W01/T1_9/prompts/prompt_contract_prompts.md

# Topic 1.9 prompts — Prompt contract, C.R.O.S.S. and the log

Use in Copilot Chat with your CUHK account. Synthetic or approved open
data only; never upload personal or confidential data.

## Weak prompt (do not use)

> What is the average score? Analyse my data and tell me if the class is
> doing well.

It names no file, no variable, no missing-value rule and no method, and
"doing well" invites an invented threshold and a causal story.

## Improved prompt, in full

Paste the five-clause contract first, word for word:

> 1. Use only the attached file. Before any analysis, report the rows and
>    columns you read and the missing values in each column.
> 2. Show the code or formula for every number. If you did not execute
>    code, say so.
> 3. Separate computed results, interpretation and assumptions.
> 4. Do not use causal language unless the design assigned the treatment.
>    Do not introduce thresholds, sources or figures that are not in the
>    file or this prompt.
> 5. End with three checks a human should perform before trusting this
>    output.

Then the specific request:

> I am a first-year student learning to audit AI output. The attached file
> `w01_quiz_synthetic.csv` is synthetic teaching data with 20 rows and
> 3 columns: `id` (integer), `quiz_score` (numeric, marks, blank means
> missing) and `study_hours` (numeric, hours, no missing values expected).
> My question is: what is a typical recorded score, how spread out are the
> recorded scores, and how many recorded scores are below 60 (a threshold
> I am supplying)? Please write R code (base R) and Python code (pandas
> and numpy) that: (1) prints the number of rows, columns and missing
> values in each column first; (2) computes the valid n, sum, mean, median
> and standard deviation of the recorded scores, stating the standard
> deviation denominator; (3) counts recorded scores below 60; (4) also
> shows, clearly labelled as wrong, the mean obtained by treating blanks
> as zero; and (5) checks skewness by comparing mean and median and states
> how missing values were handled. There is no randomness, so no seed is
> needed; say so. Present computed results, interpretation and assumptions
> in separate sections, with no causal language.

## Follow-up prompts

1. Debugging: "Here is the error / unexpected `NA` (or `nan`) I got:
   [paste it]. Explain which default caused it, and give corrected code
   showing exactly what changed."
2. Explain the code: "Explain each line, and tell me what every default
   argument does — especially `na.rm` in R and `skipna` / `ddof` in
   Python. Which numbers would change if I changed each default?"
3. Check assumptions and cross-check: "What are you assuming about the
   two blank scores? Suggest a dot plot of the recorded scores with mean
   and median marked, in both R and Python, so I can cross-check, and say
   what the plot would show if blanks had been treated as zero."

## Prompt card (final slide)

> [Five-clause contract, pasted word for word.] I am [role/context]. The
> attached file [file] is synthetic / approved open data with [n] rows and
> [k] columns: [variable] ([type, unit, missing code]), …. My question is
> [question]; the threshold [value, if any] is supplied by me. Please write
> R code ([packages]) and Python code ([packages]) that prints rows,
> columns and missing counts first, then computes [statistics, method],
> states every denominator and default, sets seed [value] if anything is
> random (or says no seed is needed), and checks [assumptions]. Separate
> computed results, interpretation and assumptions; no causal language
> unless the design assigned the treatment.

Ship the prompt, the code files, the verbatim outputs and the data
together: that bundle, with the log entry, is what makes the number
quotable.

## Consolidation note (v1.4.1)

The contract above is quoted exactly and is unchanged. In Topic 1.9 the
contract and C.R.O.S.S. are consolidated from Topic 1.4, "AI tools at CUHK",
and the H1-H6 codes are consolidated from Topic 1.5, "How a language model
produces a number". Code an output by the six-question decision rule in the
deck, allowing multiple codes only for distinct errors: blanks as zeros is
H1, an invented threshold, benchmark or reference is H5, and a claim larger
than its evidence is H4.


---

## topics/W02/T2_1/prompts/check_rectangle_prompts.md

# Topic 2.1 — Prompts (Prompt → Code → Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly.

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

```text
Check my survey data and tell me the average sleep.
```

It names no file, no grain, no variable types and no missing-value codes,
so the tool must guess — and it may average blanks, `unknown` or `-99`
codes as if they were real measurements.

## Improved prompt (use this)

```text
I am a non-statistics major checking synthetic teaching data before any
analysis. The file survey_synthetic.csv (scoped: T2_1/survey_synthetic.csv) (UTF-8) should be a tidy rectangle
with one row per student: 60 rows and 6 columns - id (integer identifier),
faculty (categorical text), year (integer 1-4), sleep_hours (numeric,
hours; blank or the word unknown means missing), commute_min (numeric,
minutes; -99 means missing) and satisfaction_1to5 (integer scale 1-5). My
question is: did the file import as the rectangle I expect - dimensions,
column names, guessed types, missing-value codes, duplicated id values
(the grain check) and faculty counts? Please write R code (base R,
read.csv with fileEncoding = "UTF-8") and Python code (pandas, read_csv
with encoding="utf-8") that prints the dimensions and the missing counts
first, then the type of every column, the number of unique and duplicated
id values, the valid (non-missing) count for sleep_hours and commute_min,
and a faculty count table. There is no randomness, so no seed is needed;
say so. Check the assumptions of a tidy rectangle explicitly (one row per
student, one variable per column, one value per cell). Present computed
results, interpretation and assumptions in separate sections, with no
causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the code:

```text
Explain each line of this code, and tell me what every default argument
does - especially stringsAsFactors and na.strings in R, and how pandas
decides a column is object.
```

3. Cross-check:

```text
Convert sleep_hours to numeric safely in both languages, show how many
values become missing, and cross-check that R and Python agree on every
count. What would go wrong if -99 were averaged in?
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major checking [context] data before analysis. The
file [file] (UTF-8) should be a tidy rectangle with one row per [unit]:
[n] rows and [c] columns - [var1] ([type, unit, missing code]), [var2]
([type, unit, missing code]). My question is: did it import as expected
- dimensions, names, guessed types, missing codes, duplicated [id variable]
(grain check) and [category] counts? Please write R (base R) and Python
(pandas) code that prints dimensions and missing counts first, then types,
unique/duplicated ids, valid counts and the count table. No randomness, so
no seed; say so. Separate results, interpretation and assumptions; no
causal language. Follow the five-clause prompt contract.
```


---

## topics/W02/T2_2/prompts/import_check_prompts.md

# Topic 2.2 — Prompts (Prompt → Code → Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly.

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Never upload real student records.

## Weak prompt (do not use)

```text
What is the average commute? Analyse my data.
```

It names no file, no variable, no missing-value code and no method, so the
tool must guess — and its most likely guess keeps the -99 codes and reports
40.63 minutes with n = 60.

## Improved prompt (use this)

```text
I am a non-statistics major learning to check data after import. The
synthetic file w02_survey_synthetic.csv should have 60 rows and 6 columns:
id (integer identifier), faculty (nominal text), year (ordinal code 1-4),
sleep_hours (numeric, hours; missing coded as blank or the word unknown),
commute_min (numeric, minutes; missing coded as -99), and
satisfaction_1to5 (ordinal code 1-5). The text code NA may also appear as
a missing code. My question is: does the imported file match this
dictionary, and what are the usable n, mean, median, standard deviation
and range of sleep and commute before and after recoding? Please write R
code (base R) and Python code (pandas) that: (1) prints the dimensions,
stored types, unique-id count and missing counts first, before any
summary; (2) shows the naive import, then declares blank, NA and unknown
and recodes -99 to missing; (3) checks the faculty and year partitions
total 60 and that ranges are plausible. There is no randomness, so no seed
is needed; say so. Present computed results, interpretation and
assumptions in separate sections, with no causal language. Follow the
five-clause prompt contract pasted above.
```

Code: `code/import_check.R`, `code/import_check.py` (AI-generated code,
checked by running). Verbatim outputs: `outputs/import_check_r.txt`
(R 4.3.3), `outputs/import_check_python.txt` (Python 3.12.3, pandas 2.1.4).

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the defaults:

```text
Explain each line of this code, and tell me what every default argument
does - especially na.strings and na.rm in R, and keep_default_na and ddof
in pandas.
```

3. Check the checklist:

```text
Which first-look checks have we not yet run on this file? Add range and
label checks and print the usable n for every column.
```

4. Cross-check:

```text
Recompute the sleep and commute summaries in the other language, and list
every number that differs and why.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major checking [context] data after import. The
synthetic file [file] should have [n] rows and [c] columns: [var1] is
[intended type, unit, missing codes blank / NA / -99 / other], [var2] is
[type, unit, missing codes]. My question is whether the file matches this
dictionary, and what the usable n and summaries are before and after
recoding. Please write R (base R) and Python (pandas) code that prints
dimensions, stored types, unique-id and missing counts first, declares
every missing code, recodes sentinels, checks partitions and ranges, and
only then summarises. Set a seed only if randomness is involved; otherwise
state that no seed is needed. Separate results, interpretation and
assumptions; no causal language. Follow the five-clause prompt contract.
```


---

## topics/W02/T2_3/prompts/design_claims_prompts.md

# Topic 2.3 Types of study — prompts (v1.4)

Paste into Copilot (CUHK account) after the five-clause prompt contract
(Topic 1.9); synthetic or approved open data only. The prompt text below is
identical to the copy-ready prompt text on the slides.

## Weak prompt (shown for contrast — do not use)

Does the app work? Analyse my data and tell me the effect.

## Improved prompt (in full, as on the slides)

I am a non-statistics major studying study designs with synthetic teaching data. The file design_population_synthetic.csv has 400 rows (one per student) and 7 columns: student_id (integer), preparation (categorical: strong/weak), app_selfchosen, pass_if_app, pass_if_no_app, observed_pass (all 0/1 indicators, unitless) and prior_score (numeric, points 0-100, with -99 meaning missing). My question is what each design can claim: the census pass rate, a random-sample estimate, the observational app comparison overall and within preparation groups, and a randomised experiment assigning half the students to the app. Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the row count and missing count first; (2) uses seed 20261210 for the sample of 50 and the random assignment; (3) checks balance by reporting the strong-preparation share among self-chosen and among assigned app users; (4) reports differences in percentage points, with no confidence interval or test. Present computed results, interpretation and assumptions in separate sections. Use causal language only for the randomised comparison, never for the observational one. Follow the five-clause prompt contract pasted above.

Code shipped: `code/design_claims.R`, `code/design_claims.py` (AI-generated
code, checked by running). Verbatim outputs: `outputs/design_claims_r.txt`
(R 4.3.3), `outputs/design_claims_python.txt` (Python 3.12.3, pandas 2.1.4,
numpy 1.26.4). Data: `data/design_population_synthetic.csv`.

## Follow-up prompts

### Critique the sampling plan

Here is my plan: email the questionnaire to students in one hall and generalise to all CUHK students. Critique the frame, the selection and the likely non-response, and say what claim the design can actually support.

The output changes from a number to a design audit.

### Classify before concluding

Classify each of these four study descriptions as census, sample survey, experiment or observational study, name the deciding design feature, and state which of description, generalisation and cause each can claim: [paste descriptions].

Check its classifications against the two classifying questions before trusting any of them.

### Debug and explain

Here is the error message I got: [paste it]. Explain what it means, show the corrected code, and explain what every default argument in the corrected code does.

This is how the seed-stream and missing-code differences above would surface.

### Check the assumptions

In the randomised comparison, check balance on preparation and prior_score between the assigned groups, and repeat the assignment within preparation blocks. What changes, and why?

A good answer reports the blocked comparison and connects it to the blocking principle.

### Cross-check

Redraw the four comparisons as a bar chart in both R and Python, with the true simulated effect marked, so I can cross-check the figure.

The chart in this section is that figure, redrawn in TikZ from the same output.

## Prompt card (final slide and appendix)

I am a non-statistics major studying study designs with [synthetic / approved open] data. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [var2] is [type]. My question is what each design can claim: [census rate / random-sample estimate / observational comparison overall and within groups / randomised comparison]. Please write R (base R) and Python (pandas, numpy) code that prints n and missing counts first, uses seed [seed] for any sampling or assignment, checks balance on [confounder], and reports differences in percentage points with any interval or test method named. Separate results, interpretation and assumptions; causal language only if the treatment was randomly assigned. Follow the five-clause prompt contract.


---

## topics/W02/T2_4/prompts/srs_frame_prompts.md

# Topic 2.4 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first. The
prompt text below is identical to the copy-ready prompt text on the slides.

## Weak prompt (do not use)

Sample 36 people from my data and tell me if they support the park.

It names no file, no variables, no eligibility or duplicate rules, no seed
and no method, so the tool must guess — and its guess cannot be checked.

## Improved prompt (use this)

I am a non-statistics major analysing synthetic teaching data about a proposed Hong Kong district park. The file park_frame_synthetic.csv has 248 rows and 6 columns: resident_id (integer), district (categorical: Sha Tin, Kwun Tong, Yuen Long, Wan Chai), age_group (categorical), eligible (yes/no), supports_park (1 = supports, 0 = does not) and exercise_min (numeric, minutes per week, with -99 meaning missing). My question is: if I draw a simple random sample of 36 eligible residents from this frame, what proportion supports the park, and how does the sample composition compare with the frame? Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the missing count, the duplicate-resident_id count and the ineligible count first; (2) cleans the frame by dropping ineligible rows and keeping the first copy of each resident_id, and prints the clean frame size N; (3) sets seed 2026 and draws a simple random sample of 36 without replacement; (4) prints the inclusion probability 36/N, the frame and sample support proportions, the district counts in frame and sample, and the sample mean of exercise_min after removing the -99 code. Check the design assumptions (duplicates, ineligible entries, missing codes) before sampling. Present computed results, interpretation and assumptions in separate sections, with no causal language: this sample estimates support among eligible residents in the frame, nothing more. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

### Explain the defaults

Explain each line of this code, and tell me what every default argument does, especially "replace" in R's sample() and in numpy's Generator.choice, and why the same seed number gives different samples in R and Python.

The output changes from code you must trust to code whose defaults you can defend.

### Check the design

Before sampling, check my frame for duplicates, ineligible entries and missing codes, and tell me what each defect would do to the inclusion probabilities if I ignored it.

A good answer names the roughly doubled chance for a duplicated resident and probability 0 for anyone missing from the frame.

### Cross-check

Draw the sample a second way, for example with dplyr::slice_sample in R or pandas.DataFrame.sample in Python, and compare the support proportions. Should they match exactly?

They should not: different draws vary around the frame proportion, and that spread is sampling variability rather than an error.

## Prompt card (fill in the blanks and reuse)

I am a non-statistics major analysing [context]. The file [file] has [n] rows; [id] is the unit identifier, [group] is categorical, [eligible] marks who belongs to the target population, [outcome] is [type, unit, missing code]. My question is: draw a simple random sample of [n_sample] from this frame and estimate [quantity], comparing sample and frame composition. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing, duplicate and ineligible counts first, cleans the frame by [rules], sets seed [seed], samples without replacement, and prints the inclusion probability, frame and sample summaries and group counts. Check design assumptions before sampling. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.

Ship this card with your work: the prompt, the code files, the verbatim
outputs and the data together make the sampling reproducible.


---

## topics/W02/T2_5/prompts/bias_survey_prompts.md

# Topic 2.5 Bias - prompts (v1.4)

Paste into Copilot (CUHK account) after the five-clause prompt contract
(Topic 1.9); synthetic or approved open data only. Prompt texts below are
identical to the copy-ready listings on the slides and in the slide appendix.

## Weak prompt (do not use)

```text
Analyse my survey and tell me the support level.
```

## Improved prompt (use this; slides split it into parts 1 and 2)

```text
I am a non-statistics major analysing synthetic teaching data about bias in a student survey. The file "survey_frame_synthetic.csv" has 1,000 rows (one per invited student) and 5 columns: "student_id" (integer), "residence" (categorical: hall, commuter), "wording" (categorical: A = no cost named, B = HK$200 fee named, randomly assigned at invitation), "responded" (0/1) and "support" (0/1 for respondents, -99 = missing for non-respondents). My questions are: (1) do respondents differ from the frame, and how large is the resulting non-response bias in the support estimate? (2) how large is the wording effect among respondents? Please write R code (base R) and Python code (pandas, numpy) that: prints the row count and missing count first; computes response rates by residence and by wording, the hall share of the frame and of respondents, respondent-only support overall and by residence, the frame-weighted (post-stratified by residence) support computed separately for each wording arm (support is wording-specific, so do not pool the arms into one weighted figure), and support by wording with the difference, its unpooled Wald standard error and 95% unpooled Wald interval; and checks assumptions (cell counts for the normal approximation, response by wording). There is no randomness in the analysis, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections. Do not use causal language except for the wording comparison, and even there state that it is among respondents. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts (paste one at a time after the first answer)

1. Critique the sampling plan:

```text
Here is my plan: email all hall residents and post the link in a commuter chat group. Name every bias in this plan, say which stage of the pipeline each enters at, and suggest a repair for each.
```

2. Rewrite the leading question:

```text
Rewrite "Don't you agree the library is underfunded and should stay open longer?" as two neutral questions with balanced options and a "don't know" option, and explain what you changed.
```

3. Check assumptions:

```text
What must be true for the frame-weighted estimates (68.0% under wording A and 48.0% under wording B) to be unbiased for all 1,000 invited students under each wording? What could still be wrong even after weighting?
```

4. Cross-check:

```text
Recompute the wording difference and its unpooled Wald interval in the other language, printing every count you use.
```

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context]. The file [file] has [n] rows (one per invited unit); [group] is [categorical levels], [wording/arm] is [levels, how assigned], [responded] is 0/1 and [outcome] is [type, unit, missing code]. My questions are: do respondents differ from the frame, and how large is the wording/arm effect? Please write R (base R) and Python (pandas, numpy) code that prints n and missing counts first, then response rates by group and arm, frame versus respondent composition, respondent-only estimates and frame-weighted estimates computed separately for each arm (never pooled across arms when the outcome depends on the arm), and the arm difference with its [named method] standard error and interval, and checks assumptions (cell counts, response by arm). State whether a seed is needed. Separate results, interpretation and assumptions; no causal language unless the design supports it, and say among whom. Follow the five-clause prompt contract.
```

Generated code (AI-generated, checked by running): `code/bias_survey.R`
(R 4.3.3), `code/bias_survey.py` (Python 3.12.3).
Verbatim outputs: `outputs/bias_survey_r.txt`, `outputs/bias_survey_python.txt`.
Data: `data/survey_frame_synthetic.csv` (synthetic; expected values in
`data/T2_5_v14_expected_values.txt`, asserted by `data/verify_T2_5_v14.py`).


---

## topics/W02/T2_6/prompts/proportion_moe_prompts.md

# Topic 2.6 Proportions and margin of error - prompts (v1.4)

Paste into Copilot (CUHK account) after the five-clause prompt contract
(Topic 1.9); synthetic or approved open data only. Prompt texts below are
identical to the copy-ready listings on the slides and in the slide appendix.

## Weak prompt (do not use)

```text
What percentage commute long and what is the margin of error? Analyse my data.
```

## Improved prompt (use this; slides split it into parts 1 and 2)

```text
I am a non-statistics major analysing synthetic teaching data about student commutes. The file "commute_synthetic.csv" (scoped: T2_6/commute_synthetic.csv) has 612 rows and 3 columns: "student_id" (integer), "commute_min" (numeric, minutes, -99 = missing) and "long_commute" (indicator: 1 if over 45 minutes, 0 otherwise, -99 missing). The scenario states a random sample of undergraduates. My question: what proportion commute over 45 minutes, and is "more than 40%" supported? Write R code (base R) and Python code (pandas, numpy, statsmodels) that: (1) prints rows, missing count and valid n first; (2) computes p-hat as the mean of the 0/1 indicator, the plug-in SE, and the approximate 95% Wald (normal-approximation) MOE and interval, naming the method; (3) checks both counts >= 10 and also reports Wilson score and Clopper-Pearson exact intervals, stating every default relied on. There is no randomness in this calculation, so no seed is needed; say so. Separate results, interpretation and assumptions; state that the MOE covers sampling error only, not bias or design flaws; no causal language.
Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts (paste one at a time after the first answer)

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed.
```

2. Explain the defaults:

```text
Explain each line, and tell me what every default does - especially correct=TRUE in R prop.test and method='normal' in statsmodels. Which interval did each default actually compute?
```

3. Check assumptions:

```text
Is the Wald interval trustworthy here, and what changes if the sample was self-selected, clustered or weighted?
```

4. Plot it:

```text
Draw the Wald, Wilson and exact intervals on one number line with the 0.40 threshold marked, in both R and Python so I can cross-check.
```

5. Cross-check by hand:

```text
Recompute p-hat from x and n, and recompute the MOE from the formula. Do they match the code output to four decimals?
```

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context]. The file [file] has [N] rows; [indicator] is 1/0 with [missing code] meaning missing, from [stated sampling design]. My question is: what proportion [event], and is the claim [threshold] supported? Please write R (base R) and Python (pandas, numpy, statsmodels) code that prints rows, missing count and valid n first, then p-hat (mean of 0/1), the plug-in SE, and the named approximate 95% Wald interval, checks both counts >= 10, and also reports Wilson and exact intervals with defaults stated. If the task involves randomness, set seed [seed]; otherwise state that no seed is needed. Separate results, interpretation and assumptions; the MOE covers sampling error only, not bias or design flaws; no causal language. Follow the five-clause prompt contract.
```


---

## topics/W02/T2_7/prompts/small_cells_prompts.md

# Topic 2.7 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Do not ask the tool to state what the Personal Data (Privacy)
Ordinance requires; check Cap. 486 Schedule 1 and official PCPD guidance
yourself. This topic summarises the six principles at awareness level
only, is not legal advice, and the Ordinance prevails.

Every prompt below is plain text in a fenced block, identical to the
copy-ready listings in the slides (including the appendix). The improved
prompt is split into three parts in the slides; copy parts 1-3 in
order — together they form the single prompt below.

## Weak prompt (do not use)

```text
Is this table safe to publish? Check my data.
```

It names no file, no quasi-identifiers, no threshold and no method, so
the tool must guess — and it may even invent a legal rule to fill the gap.

## Improved prompt (use this)

```text
I am a non-statistics major checking disclosure risk in synthetic teaching data before sharing a table. The file survey_synthetic.csv (scoped: T2_7/survey_synthetic.csv) has 60 rows and 6 columns: id (integer row number), faculty (categorical, 6 levels), year (integer 1-4), sleep_hours (numeric, hours; blank or "unknown" means missing), commute_min (numeric, minutes; -99 means missing) and satisfaction_1to5 (ordinal 1-5). My question is: which faculty x year cells are too small to publish, using a threshold of 5 as a policy choice, not a legal rule? Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows and the missing counts for faculty and year first; (2) cross-tabulates faculty x year, keeping empty cells; (3) counts occupied, empty, below-5 and singleton cells; (4) prints the suppressed table (occupied cells below 5 shown as <5) and the counts after merging Years 3 and 4; (5) checks the assumptions: an empty cell is not a small cell, the threshold is a policy choice, and faculty and year are quasi-identifiers. There is no randomness, so no seed is needed; say so. Also draft data-dictionary entries for faculty and year, and critique this synthetic consent sentence for purpose limitation: "Your answers will be used to improve teaching." Do not give legal advice and do not state what the Personal Data (Privacy) Ordinance requires. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

Code shipped: `code/small_cells.R`, `code/small_cells.py`.
Verbatim outputs: `outputs/small_cells_r.txt` (R 4.3.3),
`outputs/small_cells_python.txt` (Python 3.12.3, pandas 2.1.4).
Result: 24 cells, 21 occupied, 3 empty, 16 occupied below 5,
7 singletons; after merging Years 3–4, 12 of 17 occupied cells below 5.

## Follow-up prompts

1. Change the threshold:

```text
Repeat the count with a threshold of 3 instead of 5, and show what changes.
```

   (Output changes: 12 occupied cells below 3; the 7 singletons remain
   singletons.)

2. Explain the defaults:

```text
Explain what levels= does in the R code and what reindex and dropna do in the Python code, and what would go wrong without them.
```

3. Critique the consent wording:

```text
Rewrite the synthetic consent sentence so that purpose, audience, storage and sharing are explicit, and list what you changed and why; do not state what the law requires.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major checking disclosure risk in [context]. The file [file] has [n] rows; [quasi-identifier 1] is [type, levels] and [quasi-identifier 2] is [type, levels]; [other variables, types, units, missing codes]. My question is: which [variable 1] x [variable 2] cells are too small to publish, using a threshold of [k] as a policy choice, not a legal rule? Please write R (base R) and Python (pandas) code that prints n and missing counts first, cross-tabulates keeping empty cells, counts occupied, empty, below-[k] and singleton cells, and prints the suppressed table and a merged-category check. Also draft data-dictionary entries and critique my consent wording for purpose limitation; do not give legal advice. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.
```


---

## topics/W02/T2_8/prompts/survey_overview_prompts.md

# Topic 2.8 — Prompts (Prompt → Code → Result)

Synthetic teaching data only (`data/w02_survey_synthetic.csv`, n = 60).
Use your CUHK Copilot account. Paste the five-clause prompt contract
(Topic 1.9) at the start of the lab first; the improved prompt below
points back to it.

Every prompt below is plain text in a fenced block, identical to the
copy-ready listings in the slides (including the appendix). The improved
prompt is split into three parts in the slides; copy parts 1-3 in
order — together they form the single prompt below.

## Lab prompt 1 — counts before summaries

```text
Describe this file, and first report the rows and columns that you read. Then, for each column, report its type, its unit if it has one, and the number of missing values, naming how missingness is coded. Then summarise sleep and commute by reporting the n that you used, the mean, the median, and the sample standard deviation. Show the code or the formula for every number, and state whether you executed it.
```

## Lab prompt 2 — improve the data dictionary

```text
Here is a short data dictionary and the first ten rows of the file. Improve the dictionary by giving a definition, a type, a unit, and the allowed values for each variable.
```

## Lab prompt 3 — critique the sampling plan

```text
Critique this sampling plan. Name each likely bias, and say which direction it might push the sleep and commute results. Propose a better design.
```

## Weak prompt (do not use)

```text
Describe this survey and tell me how much CUHK students sleep and how long they commute.
```

It names no file, no variables, no missing-value codes and no method,
and it invites a population claim the design cannot support. The tool
must guess — and its guess cannot be checked.

## Improved prompt (use this)

```text
I am a non-statistics major running a Copilot lab on synthetic teaching data. The file w02_survey_synthetic.csv has 60 rows and 6 columns: id (identifier), faculty (nominal: Arts, Business, Engineering, Medicine, Science, Social Science), year (ordinal, 1-4), sleep_hours (numeric, hours; missing coded as a blank or the text unknown), commute_min (numeric, minutes; missing coded as -99) and satisfaction_1to5 (ordinal, 1 = lowest to 5 = highest). My question is: what does this file contain, how much is missing and by which code, and what are the scoped summaries for these 60 respondents? Please write R code (base R) and Python code (pandas, numpy) that: (1) reads the file as raw text and prints the rows, columns and missing count by code for every column first; (2) converts the missing codes explicitly and prints the valid n for sleep, for commute and for both together; (3) reports mean, median, sample standard deviation, minimum and maximum for sleep and commute, and counts for faculty, year and satisfaction; (4) checks the minimum of each numeric column and states what sampling design would be needed before any claim about CUHK students. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language and no population claim. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

1. Debugging / explain:

```text
Here is the error or warning I got: [paste it]. Explain what it means, show what changed in the corrected code, and tell me what read.csv in R and read_csv in pandas each do by default with blanks, the text unknown and the number -99.
```

   Change shown in the lab: the commute mean moves from the wrong
   40.63 minutes (n = 60, -99 codes averaged in) to the correct
   45.45 minutes (n = 58) once the code is excluded explicitly.

2. Check assumptions / bias:

```text
Which of these summaries could be biased by who chose to reply, and in which direction might each bias push sleep and commute? Say where the direction is unknown, and do not invent population shares.
```

   Change shown in the lab: the claim is re-scoped from "CUHK students"
   to "these 60 synthetic respondents", and no margin of error or
   confidence interval (Wald, exact or otherwise) is reported for a
   non-random sample.

3. Cross-check:

```text
Recompute the same overview in the other language and list every number that differs, with the default responsible (standard-deviation denominator, quantile definition, missing-value handling).
```

   Change shown in the lab: R and Python agree on every headline number
   once the same codes are excluded; the remaining differences are
   formatting and defaults, not results.

## Prompt card (fill in the blanks)

```text
I am a non-statistics major analysing [context; synthetic or approved open data]. The file [file] has [n] rows and [k] columns: [var1] ([type, unit, missing codes]), [var2] ([type, unit, missing codes]). My question is [overview / missing counts / scoped summaries]. Please write R (base R) and Python (pandas, numpy) code that reads the file as raw text, prints rows, columns and missing counts by code first, converts missing codes explicitly, prints the valid n for every summary, and checks minima, maxima and variable types before summarising. State the seed if anything is random. Separate results, interpretation and assumptions; no causal or population claim unless the design supports it. Follow the five-clause prompt contract.
```


---

## topics/W03/T3_1/prompts/tables_rates_percentages_prompts.md

# Topic 3.1 — Prompts (Prompt → Code → Result)

Synthetic teaching data (plus reconstructed aggregate IMS loans counts) only.
Use your CUHK Copilot account. Paste the five-clause prompt contract
(Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What percentage applied individually? Analyse my data.

It names no file, no variable and no denominator, so the tool must guess
whether the share is of all loans, of renters or of individual applicants —
and its guess cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major analysing teaching data about categorical
> summaries. Files: `survey_synthetic.csv (scoped: T3_1/survey_synthetic.csv)` (60 rows; `student_id` integer,
> `faculty` categorical, `year_group` categorical, `satisfaction_high`
> yes/no; missing coded as blank or "missing");
> `loans_reconstructed_counts.csv` (6 rows of counts; `application_type`,
> `homeownership` categorical, `count` integer); `rates_synthetic.csv`
> (`district`, `cases` count, `residents` count); `changes_synthetic.csv`
> (`group`, `before_pct`, `after_pct` in percent). Questions: (1) frequency
> and relative-frequency table for `faculty`, denominator all 60 students;
> (2) cross-tabulation of application type by homeownership with margins;
> (3) row percentages (denominator: each row total) *and* column percentages
> (denominator: each column total), each labelled, plus
> P(rent | individual) and P(individual | rent) with denominators named in
> words; (4) rates per 1,000 residents for districts A and B and the pooled
> rate; (5) percentage-point versus relative change for each group. Write R
> code (base R) and Python code (pandas) that print row counts and missing
> counts first, check that row and column percentages sum to 100, and state
> every default that chooses a denominator. No randomness, so no seed is
> needed; say so. Separate results, interpretation and assumptions; no
> causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Name the denominator: "For the rent-individual cell, print both
   conditional percentages with the denominator in words." Output gains the
   labelled lines "3496 / 8505 = 41.1 % of individual applicants" and
   "3496 / 3858 = 90.6 % of renters".
2. Add checks: "Print the row and column sums of each percentage panel."
   Output gains "check row % sums: 100 99.9" (99.9 is rounding) and
   "check column % sums: 100 100 100".
3. Explain the defaults: "Explain what `margin` in R and `normalize` in
   pandas each do, and what happens if I omit them." Surfaces the
   joint-proportion (R) and raw-count (pandas) defaults.

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; [var1] is [type, categories, missing code] and [var2] is [type]. My
> questions are [frequency / relative frequency with denominator ... /
> cross-tabulation / row percentages (denominator: each row total) / column
> percentages (denominator: each column total) / rate per 1,000 at risk /
> percentage-point versus relative change]. Please write R (base R) and
> Python (pandas) code that prints n and missing counts first, labels every
> denominator in words, checks that percentage panels sum to 100, and states
> what `margin` / `normalize` defaults would do if omitted. No randomness,
> so no seed is needed. Separate results, interpretation and assumptions; no
> causal language. Follow the five-clause prompt contract.


---

## topics/W03/T3_2/prompts/distribution_shapes_prompts.md

# Topic 3.2 Distribution shapes — prompts and prompt card

Use in Copilot (CUHK account), after pasting the five-clause prompt contract
(Topic 1.9). Synthetic or approved open data only.

## Weak prompt (do not use)

> Plot my sleep data and describe the shape.

It names no file, no variable, no missing-value code, no bin width and no
edge rule, so the tool must guess every choice that determines the picture,
and its guess cannot be checked.

## Improved prompt (as shown on the slides)

> I am a non-statistics major analysing synthetic teaching data. The file
> `sleep_synthetic.csv (scoped: T3_2/sleep_synthetic.csv)` has 60 rows: `id` (integer) and `sleep_hours`
> (numeric, hours, recorded to 0.1 h; blank or `unknown` means missing). The
> file `quiz_synthetic.csv (scoped: T3_2/quiz_synthetic.csv)` has 20 rows: `id` and `quiz_score` (numeric,
> points; blank means missing). The file `counterexample_synthetic.csv` has
> 10 rows: `id` and `value` (numeric, unitless). My question is: what are the
> modality, skew and unusual values of sleep and quiz scores? Please write R
> code (base R) and Python code (pandas, matplotlib) that: (1) prints rows,
> missing counts and valid n first; (2) draws histograms of sleep at bin
> widths 1.0 h and 0.5 h on the density scale with the edge rule stated, and
> also reports the default histogram of each package; (3) reports the tallest
> dotplot stack for sleep and a stem-and-leaf plot of quiz scores with its
> key; (4) computes the mean, median and moment skewness. There is no
> randomness, so no seed is needed; say so. Check shape assumptions: rounding
> pile-ups, gaps, lone values, and whether features survive both bin widths.
> Present computed results, interpretation and assumptions in separate
> sections, with no causal language. Follow the five-clause prompt contract.

Code produced and checked by running: `code/distribution_shapes.R`,
`code/distribution_shapes.py`. Verbatim outputs:
`outputs/distribution_shapes_r.txt`, `outputs/distribution_shapes_python.txt`.

## Follow-up prompts

1. **Debugging:** "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed."
2. **Explain the defaults:** "Explain each line of this code, and tell me what
   every default argument does — especially `right` in R `hist()` and `bins`
   in `plt.hist()`."
3. **Check assumptions:** "Is one peak a fair description here? Redraw at two
   other bin widths and as a dotplot, and report which features survive."
4. **Cross-check:** "Produce the same histogram and dotplot in both R and
   Python with identical stated breaks, and print the bin counts from each so
   I can cross-check."

## Prompt card (final slide)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; [var] is [type, unit, missing codes]. My question is [modality / skew
> / unusual values]. Please write R (base R) and Python (pandas, matplotlib)
> code that prints rows, missing counts and valid n first, then draws
> histograms at bin widths [w1] and [w2] on the density scale with the edge
> rule stated, reports the default histogram of each package, the tallest dotplot
> stack and a stem-and-leaf plot with its key, and computes the mean, median
> and moment skewness. Check rounding pile-ups, gaps and lone values, and
> whether features survive both bin widths. Separate results, interpretation
> and assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W03/T3_3/prompts/centre_measures_prompts.md

# Topic 3.3 — Measures of centre — Prompts (Prompt → Code → Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the average commute? Analyse my data.

## Improved prompt (use this; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major analysing synthetic teaching data about student commutes. The file commute_synthetic.csv (scoped: T3_3/commute_synthetic.csv) has 13 rows and 3 columns: student_id (integer), commute_min (numeric, minutes, with -99 meaning missing) and transport_mode (categorical: MTR, bus, minibus). A second file halls_synthetic.csv has 2 rows: hall, residents (count) and mean_sleep_h (hours). My question is: what is a typical commute, what is the total travel burden, and what is the combined mean sleep across halls? Please write R code (base R) and Python code (pandas, numpy, scipy, statistics) that: (1) prints the number of rows and the missing count first; (2) computes the mean, median, mode of transport_mode, 10% trimmed mean of commute_min, and the residents-weighted mean of mean_sleep_h; (3) checks skewness by comparing mean and median. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default argument does - especially trim in R mean() and proportiontocut in scipy trim_mean."
3. Check assumptions: "Is the mean a fair summary here? Suggest what else I should report if the distribution is skewed."
4. Cross-check: "Produce a publication-quality dot plot of commute_min with the mean and median marked, in both R and Python so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [var2] is [type]. My question is [typical value / total burden / combined group mean]. Please write R (base R) and Python (pandas, numpy, scipy, statistics) code that prints n and missing counts first, then computes the mean, median, mode, [x]% trimmed mean and [weight]-weighted mean, and checks skewness by comparing mean and median. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W03/T3_4/prompts/position_boxplot_prompts.md

# Topic 3.4 — Position and the boxplot — Prompts (Prompt → Code → Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Make a boxplot of my journey times and tell me the outliers.

## Improved prompt (use this; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major analysing synthetic teaching data. File 1, journeys_synthetic.csv, has 24 rows and 3 columns: journey_id (integer), mode (categorical: MTR, bus) and time_min (numeric, door-to-door minutes, no missing values). File 2, sleep_synthetic.csv (scoped: T3_4/sleep_synthetic.csv), has 60 rows: student_id (integer) and sleep_hours (numeric, hours, with blank and "unknown" meaning missing). My question is: which mode is typically faster and more predictable, and is any sleep value unusual? Please write R code (base R) and Python code (pandas, numpy, matplotlib) that: (1) prints the number of rows, the missing count and the valid n first, for each file and each mode; (2) computes the 25th, 50th, 75th and 90th percentiles, the five-number summary, the IQR and the 1.5 IQR fences, stating the quantile convention used (R type 7 / numpy linear, inclusive) and also reporting the exclusive convention (R type 6 / numpy weibull) for comparison; (3) reports each package's boxplot quartiles, whiskers and outliers, naming the function used. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default does - especially the type argument of R quantile(), the method argument of numpy percentile(), and which quartiles R boxplot.stats() and matplotlib boxplot use."
3. Check assumptions: "Is the 1.5 IQR rule a fair way to flag unusual journeys or sleep here? What else should I report?"
4. Cross-check: "Produce side-by-side boxplots of time_min by mode in both R and Python so I can cross-check, and explain any difference between the two plots."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [group var] is [categories]. My question is [typical value / spread / unusual values]. Please write R (base R) and Python (pandas, numpy, matplotlib) code that prints n and missing counts first, then computes the [25/50/75/90]th percentiles, five-number summary, IQR and 1.5 IQR fences, stating the quantile convention (R type [7] / numpy [linear]) and each package's boxplot defaults. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W03/T3_5/prompts/spread_measures_prompts.md

# Topic 3.5 - Prompts (Prompt -> Code -> Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly (plain ASCII text; the matching
prompts/prompt_*.txt files are the listing sources).

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

```text
Which bus route is more reliable? Work out the spread of my data.
```

## Improved prompt (use this)

```text
I am a non-statistics major analysing synthetic teaching data about
spread. The file bus_routes_synthetic.csv has 22 rows and 2 columns:
route (categorical: A, B) and trip_min (numeric, minutes, ratio scale,
with -99 meaning missing). The file eight_values.csv has 8 rows: id
(integer) and value (numeric, unitless). The file scores_synthetic.csv
has 10 rows: group (categorical: group1, group2) and score_marks
(numeric, marks). My questions are: (1) for the eight values, what are
the range, IQR, sample variance and sample standard deviation, and how
do they differ from the divide-by-n versions? (2) Which bus route is
more variable in absolute terms, and which in relative terms? (3) Do the
two score groups, which share a mean, differ in spread? Please write R
code (base R) and Python code (pandas, numpy, statistics) that: (1)
prints the number of rows, the missing count and the valid n first,
before any statistic; (2) computes, for each dataset or group, the mean,
median, range, IQR with the quartile definition stated explicitly,
sample variance and standard deviation dividing by n-1, the divide-by-n
standard deviation for comparison, and the coefficient of variation; (3)
for each bus route also computes mean + 2s as a planning buffer; (4)
checks shape by comparing mean and median, and states whether the
coefficient of variation is legitimate (ratio scale, mean well away from
zero). There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate sections,
with no causal language: these are synthetic, non-randomised trips, so
nothing here shows that a route causes delay. Follow the five-clause
prompt contract pasted above.
```

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the code / defaults:

```text
Explain each line of this code, and tell me what every default argument
does - especially the divisor in R var()/sd(), ddof in numpy std()
versus pandas .std(), and the quartile type in R quantile() versus
method = "exclusive" in Python statistics.quantiles().
```

3. Check assumptions:

```text
Check the assumptions: is the 68%/95% rule of thumb fair for these
distributions, and is the coefficient of variation legitimate for each
variable? What else should I report if the data are skewed?
```

4. Cross-check:

```text
Produce a dot plot of trip_min by route with the mean and mean +/- s
marked, in both R and Python so I can cross-check.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major analysing [context]. The file [file] has [n]
rows; [var1] is [type, unit, missing code] and [group var] is
[categories]. My question is [absolute spread / relative spread / which
group is more variable]. Please write R (base R) and Python (pandas,
numpy, statistics) code that prints rows, missing counts and valid n
first, then computes mean, median, range, IQR (quartile definition
stated), sample variance and SD dividing by n-1, the divide-by-n SD for
comparison, and CV, and checks shape (mean vs median) and whether CV is
legitimate (ratio scale, mean away from zero). No randomness, so no seed
is needed; say so. Separate results, interpretation and assumptions; no
causal language. Follow the five-clause prompt contract.
```


---

## topics/W03/T3_6/prompts/T3_6_shape_prompts.md

# Topic 3.6 - Prompts (Prompt -> Code -> Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly (plain ASCII text; the matching
prompts/prompt_*.txt files are the listing sources).

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

```text
Is the rainfall skewed? Analyse my data and tell me if it is normal.
```

## Improved prompt (use this)

```text
I am a non-statistics major analysing synthetic teaching data on daily
rainfall in Hong Kong; use only this synthetic data in Copilot (CUHK
account). The file data/rainfall_synthetic.csv has 13 rows and 2
columns: day (integer, 1-13) and rainfall_mm (numeric, millimetres, with
-99 meaning missing). My question is: how unusual is the wettest day,
and what is the shape of the distribution? Use these definitions: z = (x
- xbar)/s, where xbar is the sample mean and s is the sample standard
deviation (divisor n-1); central moments m_k = mean of (x - xbar)^k,
with divisor n; moment skewness g1 = m3 / m2^(3/2); kurtosis b2 = m4 /
m2^2 and excess kurtosis g2 = b2 - 3; also report the adjusted skewness
G1 and adjusted excess kurtosis G2 and state their formulas. Please
write R code (base R only, hand formulas - do not assume extra packages)
and Python code (pandas, numpy, scipy) that: (1) prints the number of
rows, the missing count and the valid n first, and prints the software
versions; (2) computes the mean, median, sample sd, all z-scores, g1,
G1, b2, g2 and G2; (3) checks shape and outliers (mean vs median,
largest z) and warns that a z-score does not imply normality. There is
no randomness, so no seed is needed; say so. Present computed results,
interpretation and assumptions in separate sections, with no causal
language. Follow the five-clause prompt contract pasted above (Topic
1.9).
```

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the code / defaults:

```text
Explain each line of this code, and tell me what every default does
- especially scale() and sd() in R, and ddof, bias and fisher in
Python. Which of my numbers would change if a default changed?
```

3. Check assumptions:

```text
Check the assumptions: one day has 68 mm. How much do g1 and g2 move if
that day is removed, and what should I report alongside them?
```

4. Cross-check:

```text
Produce a dot plot of the z-scores with 0 marked, in both R and Python
so I can cross-check.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major analysing [context] (synthetic/approved open
data only, Copilot CUHK account). The file [file] has [n] rows; [var] is
[type, unit, missing code]. My question is [how unusual is ... / what
shape ...]. Use z = (x - xbar)/s, where xbar is the sample mean and s is
the sample sd (divisor n-1); central moments m_k = mean of (x - xbar)^k,
with divisor n; g1 = m3 / m2^(3/2); excess kurtosis g2 = m4 / m2^2 - 3;
and also report adjusted G1 and G2 with their formulas. Write R (base R,
hand formulas) and Python (pandas, numpy, scipy) code that prints rows,
missing count, valid n and versions first, then the statistics, and
checks shape/outliers (z does not imply normal). No randomness, so no
seed. Separate results, interpretation and assumptions; no causal
language. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).
```


---

## topics/W03/T3_7/prompts/missing_data_prompts.md

# Topic 3.7 Missing data as a decision -- prompts

<!-- Source only: the student-facing copy-ready text is in the slide appendix. -->

Use with Copilot on your CUHK account, synthetic or approved open data only.
Paste the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) before the improved prompt.

## Weak prompt (do not use)

```text
What is the average sleep? Analyse my data and fill in any blanks.
```

It names no file, no variables, no missing-value codes and no method, and it
invites the tool to invent observations by filling blanks.

## Improved prompt (in full)

```text
I am a non-statistics major analysing synthetic teaching data about
student sleep and commutes. The file survey_sleep_commute_synthetic.csv
has 60 rows and 6 columns: id (integer), faculty (categorical), year
(integer), sleep_hours (numeric, hours, missing shown as a blank or the
word unknown), commute_min (numeric, minutes, with -99 meaning missing)
and satisfaction_1to5 (integer 1-5). My question is: how many rows
actually enter each summary, and how far could the missing rows move the
mean sleep?

Please write R code (base R) and Python code (pandas and numpy) that:
(1) prints the number of rows, the missing count for each variable and
the number of complete cases first, before any statistic; (2) reports
the analysed n for every statistic, the available-case mean, median and
SD of sleep and of commute, and the complete-case (both variables valid)
means; (3) computes sensitivity bounds for the full-file mean sleep
assuming the 4 missing values lie between 4 and 10 hours, stating that
assumption; (4) shows a mean-filling comparison (SD and naive standard
error before and after filling) only to audit what filling does, not as
a recommendation. There is no randomness, so no seed is needed; say so.
Check the assumptions: state that the missingness mechanism
(MCAR/MAR/MNAR) cannot be verified from the observed data, and that
available-case and complete-case means describe different sets of rows.
Present computed results, interpretation and assumptions in separate
sections, with no causal language. Follow the five-clause prompt
contract pasted above.
```

## Follow-up prompts

### Debugging

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

The output changes from a guess to an explained fix that you can re-run; a common first error is averaging the -99 commute codes because they were never declared missing, which drags the mean commute far below 45.45 min.

### Explain the code

```text
Explain each line of this code, and tell me what every default argument
does -- especially na.rm in R and skipna and ddof in Python.
```

This is how the silent analysed-n change in pandas would surface.

### Check assumptions

```text
What are we assuming about the 4 missing sleep values when we report
6.91 h? Recompute the sensitivity bounds if they could lie between 3 and
11 hours instead.
```

The bounds widen beyond [6.71, 7.11] h, which shows that the assumed range is part of the answer.

### Cross-check

```text
Plot the analysed n for sleep, commute and complete cases as bars, in
both R and Python so I can cross-check, and label each bar with its n.
```

The bar chart in this section is that figure, redrawn in TikZ from the same output.

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context]. The file [file] has [n]
rows; [var1] is [type, unit, missing codes] and [var2] is [type, unit,
missing code]. My question is [how many rows enter each summary / how
far could missing rows move it]. Please write R (base R) and Python
(pandas, numpy) code that prints rows, missing counts and complete cases
first, then reports the analysed n beside every statistic,
available-case and complete-case means, and sensitivity bounds under a
stated range for the missing values; show any mean-filling only as an
audit, never as a fix. State that the missingness mechanism cannot be
verified from the observed data. Separate results, interpretation and
assumptions; no causal language. Follow the five-clause prompt contract.
```


---

## topics/W03/T3_8/prompts/lab_summaries_prompts.md

# Topic 3.8 -- Prompts (Prompt, Code, Result)

<!-- Source only: the student-facing copy-ready text is in the slide appendix. -->

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Independence protocol: run the improved prompt in a fresh chat, save
the full transcript and your own Excel and R/Python outputs, and only
then compare with the reveal/debrief reference code and outputs.

## Weak prompt (do not use)

```text
Summarise my survey data and draw some histograms. What do the results
say about CUHK students?
```

It names no file, no variables, no missing-value codes, no method and
no bins, so the tool must guess every convention -- and it invites a
claim about CUHK students that 60 synthetic rows cannot support.

## Improved prompt (in full)

```text
I am a non-statistics major in a CUHK lab auditing summaries across
tools. I am using my CUHK Copilot account with synthetic teaching data
only. The file w02_survey_synthetic.csv has 60 rows and 6 columns: id
(integer), faculty (nominal), year (integer), sleep_hours (numeric,
hours; missing = blank or the text unknown), commute_min (numeric,
minutes; missing = code -99) and satisfaction_1to5 (ordinal, 1-5). My
question is: what are the centre, spread, quartiles and shape of
sleep_hours and commute_min, and do the tools agree?

Please write R code (base R) and Python code (pandas and numpy) that:
(1) prints the rows read and the missing values by code first; (2) then
reports n used, mean, median, sample SD, Q1, Q3, minimum, maximum and
range for both variables, stating the quartile method and the SD
divisor; (3) draws histograms with exactly these bins -- sleep in 1-hour
bins [5,6), [6,7), [7,8), [8,9), [9,10); commute in 20-minute bins
[0,20), [20,40), [40,60), [60,80), [80,100) -- and prints the bin
counts; (4) checks the conventions: which quartile type and SD divisor
each function uses by default, and what the alternative conventions
give. There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate sections,
with no causal language and no claims beyond this file. Follow the
five-clause prompt contract pasted above, show the code or formula for
every number, and say whether you executed it.
```

## Follow-up prompts

### Debugging

```text
Here is the error message I got: [paste it]. The sleep_hours column
contains blanks and the text unknown. Explain the error and give me
corrected code, showing what changed.
```

The output changes from a crash, or silently dropped rows, to an explicit missing-by-code count before any summary.

### Explain the code

```text
Explain each line of this code, and tell me what every default argument
does -- especially the quartile type in R, the quantile method in numpy,
and ddof in the SD functions.
```

Hidden conventions become stated ones that you can log.

### Check conventions

```text
Recompute Q1 and Q3 with the exclusive quartile rule and the SD with the
other divisor, and tell me which numbers change and by how much.
```

A suspected error becomes a named convention difference with a size attached.

### Cross-check the plot

```text
Draw the commute histogram with the same bins in both R and Python and
print the bin counts from each. Do the counts sum to the n used?
```

The picture is tied to checkable counts -- 6, 16, 21, 13, 2, summing to 58 -- in both tools.

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context] with synthetic or
approved open data on my CUHK Copilot account. The file [file] has [n]
rows; [var1] is [type, unit, missing codes] and [var2] is [type, unit,
missing codes]. My question is [centre / spread / quartiles / shape, and
whether tools agree]. Please write R (base R) and Python (pandas, numpy)
code that prints rows read and missing values by code first, then
reports n used, mean, median, sample SD, Q1, Q3, minimum, maximum and
range, stating the quartile method and SD divisor, draws histograms with
exactly these bins [bins] and prints the bin counts, and checks what the
alternative conventions give. No randomness, so no seed is needed; say
so. Separate results, interpretation and assumptions; no causal
language; no claims beyond this file. Follow the five-clause prompt
contract.
```


---

## topics/W04/T4_1/prompts/boxplots_prompts.md

# Topic 4.1 (4.1.1) - Prompts: Side-by-Side Boxplots

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Make boxplots of the tutorial scores and tell me which group is best.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data in Copilot (CUHK account); use only this synthetic file. The file tutorial_groups_synthetic.csv has 45 rows and 3 columns: group (categorical: A, B, C, 15 students each), study_hours (numeric, hours, not used here) and score (numeric, test marks). There are no missing values; a blank or NA would mean missing. My question is: how do the three groups compare in centre, spread and outliers? Please write R code (base R) and Python code (pandas, numpy) that, for each group, computes Q1, the median and Q3 by the inclusive type 7 / linear convention, the IQR, the 1.5 IQR fences, the whisker ends and any outliers, and also reports what R boxplot.stats() (Tukey hinges) gives, naming each function and default. State the shared-axis and same-convention assumptions you are making. Print the row count, the missing count and the valid n for each group first. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, and follow the five-clause prompt contract pasted at the start of this lab.

## Follow-up prompts

1. Explain the defaults: "Explain each line, and what quantile's type and boxplot.stats()'s hinges each do." This exposes the convention choice the weak prompt hid.
2. Plot check: "Draw the three boxplots on one shared axis with n labelled, and state the quartile convention on the figure." A free-scale or unlabelled figure fails the fair-comparison rules.
3. Assumptions: "Is the 1.5 IQR rule a fair flag here, and what should accompany the boxes when n = 15?" A good answer investigates $43$ rather than deleting it, and adds points or panels.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context] in Copilot (CUHK account); synthetic or approved open data only. The file [file] has [n] rows; [group var] is [categories, n each] and [score var] is [type, unit, missing code]. My question is [centre / spread / shape / overlap]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n per group first, then [type 7 quartiles, IQR, 1.5 IQR fences and outliers / counts in identical bins [edges] with the boundary rule stated / mean and sd with divisor n-1, median and IQR, and pairwise-win proportions with ties as half a win], naming every function and default (hinges, bin boundaries, ddof). There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal or significance language unless the design supports it. Follow the five-clause prompt contract.


---

## topics/W04/T4_1/prompts/centre_spread_prompts.md

# Topic 4.1 (4.1.3) - Prompts: Comparing Centre and Spread

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Compare the groups' averages and tell me if the difference is significant.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data in Copilot (CUHK account); use only this synthetic file. The file tutorial_groups_synthetic.csv has 45 rows and 3 columns: group (categorical: A, B, C, 15 students each), study_hours (numeric, hours, not used here) and score (numeric, test marks). There are no missing values; a blank or NA would mean missing. My question is: how do the groups compare in centre and spread together, and how much do they overlap? Please write R code (base R) and Python code (pandas, numpy) that, for each group, reports n, mean, standard deviation with divisor n-1, median, IQR by the inclusive type 7 / linear convention, range and min-max, and then the pairwise-win proportions P(B beats A), P(B beats C) and P(A beats C) with ties counting as half a win. Do not run a significance test and do not use causal language: no random assignment is stated. State which centre-spread pair suits each group's shape, and why. Print the row count, the missing count and the valid n for each group first. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, and follow the five-clause prompt contract pasted at the start of this lab.

## Follow-up prompts

1. Explain the defaults: "Why do R and numpy report different standard deviations for group B, and which divisor should a sample summary use?"
2. Cross-check: "Recompute P(B beats A) a second way, and show the win and tie counts, not just the proportion." The counts $132$ and $2$ out of $225$ are the checkable part.
3. Assumptions: "Which centre-spread pair suits each group given its shape, and what would change if 43 were removed?" A good answer reports the sensitivity instead of silently deleting.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context] in Copilot (CUHK account); synthetic or approved open data only. The file [file] has [n] rows; [group var] is [categories, n each] and [score var] is [type, unit, missing code]. My question is [centre / spread / shape / overlap]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n per group first, then [type 7 quartiles, IQR, 1.5 IQR fences and outliers / counts in identical bins [edges] with the boundary rule stated / mean and sd with divisor n-1, median and IQR, and pairwise-win proportions with ties as half a win], naming every function and default (hinges, bin boundaries, ddof). There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal or significance language unless the design supports it. Follow the five-clause prompt contract.


---

## topics/W04/T4_1/prompts/small_multiples_prompts.md

# Topic 4.1 (4.1.2) - Prompts: Small Multiples

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Make histograms of the scores for each group and describe the shapes.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data in Copilot (CUHK account); use only this synthetic file. The file tutorial_groups_synthetic.csv has 45 rows and 3 columns: group (categorical: A, B, C, 15 students each), study_hours (numeric, hours, not used here) and score (numeric, test marks). There are no missing values; a blank or NA would mean missing. My question is: how do the shapes of the three score distributions compare? Please write R code (base R) and Python code (pandas, numpy) that counts each group into the same bins [40,50), [50,60), [60,70), [70,80), [80,90) (identical bins, boundaries and axes for every panel); prints the counts and checks that each panel sums to its n, and states which side of each bin boundary is included. Also summarise the shape_counterexample_synthetic.csv file (18 rows: dataset, near_centre or pushed_out, 9 each; value, numeric, no missing) by mean, standard deviation with divisor n-1, and type 7 quartiles. State the common-scale assumption explicitly. Print the row count, the missing count and the valid n for each group first. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, and follow the five-clause prompt contract pasted at the start of this lab.

## Follow-up prompts

1. Debugging: "My R and Python counts for group B differ. Here is both outputs; find why." The answer should land on right = TRUE versus $[40,50)$, not on the data.
2. Plot check: "Draw the three panels with identical axes and bins, n in each title, and confirm no panel uses free scales."
3. Assumptions: "Are bins of width 10 fair with n = 15 per group, and what shape claims are too strong for panels this small?"

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context] in Copilot (CUHK account); synthetic or approved open data only. The file [file] has [n] rows; [group var] is [categories, n each] and [score var] is [type, unit, missing code]. My question is [centre / spread / shape / overlap]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n per group first, then [type 7 quartiles, IQR, 1.5 IQR fences and outliers / counts in identical bins [edges] with the boundary rule stated / mean and sd with divisor n-1, median and IQR, and pairwise-win proportions with ties as half a win], naming every function and default (hinges, bin boundaries, ddof). There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal or significance language unless the design supports it. Follow the five-clause prompt contract.


---

## topics/W04/T4_2/prompts/scatter_correlation_prompts.md

# Topic 4.2 - Prompts: Scatter and Correlation (4.2.1-4.2.4)

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Plot study hours against score and tell me the correlation and whether studying works.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. File study_hours_synthetic.csv (scoped: T4_2/study_hours_synthetic.csv) has 45 rows and 3 columns: group (categorical: A, B, C tutorial group), study_hours (numeric, self-reported hours per week) and score (numeric, test score in marks); there are no missing values and no missing-value codes. My question is: do students who report more study hours tend to score higher, how strong and what shape is the association, and does it differ by tutorial group? Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the missing count for each variable and the group sizes first; (2) reports the means, standard deviations (stating the denominator) and quartiles (stating the quantile convention) of both variables; (3) computes the Pearson correlation pooled and within each group and the Spearman correlation pooled, naming the function and method used; (4) counts the points in the four quadrants split at the two means; (5) recomputes the pooled correlation without the two extreme points (1.2 hours, 43 marks) and (7.2 hours, 85 marks), reporting both values; and (6) checks two constructed cases, the parabola y = 25 - (x-5)^2 at x = 0, 0.5, ..., 10 and y = x^2 at x = 1, ..., 10, reporting Pearson and Spearman for each. Also describe the scatterplot by direction, form, strength and unusual points before quoting any correlation. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, because the hours were self-reported and not assigned. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed." A subtler bug needs no error message: correlating a sorted score column against unsorted hours silently pairs the wrong students and changes every within-group correlation, so we check that each row stays intact.
2. Explain the code: "Explain each line of this code, and tell me what every default does - especially which correlation method cor() and .corr() use by default, which denominator the standard deviation uses, and which quantile convention the quartiles use."
3. Check assumptions: "Is Pearson's r a fair summary here? What would Spearman's rho, the subgroup correlations and the scatterplot add, and what may I still not claim?" A good answer reports direction, form, strength and unusual points, and refuses causal language.
4. Cross-check: "Produce the scatterplot coloured by tutorial group in both R and Python so I can cross-check, and explain any difference between the two plots." The subgroup figure earlier in this topic is that plot, redrawn in TikZ from the same data.

## Prompt card (fill in the blanks and reuse)

> I am analysing [synthetic / approved open] data. File [name] has [n] rows: [x variable] (numeric, [units]) and [y variable] (numeric, [units]), plus [group variable, if any]; missing values are coded [code / none]. My question is: [association question, no causal verb unless the design supports it]. Write R code ([packages]) and Python code ([packages]) that: (1) prints n, missing counts and group sizes first; (2) describes the scatterplot by direction, form, strength and unusual points before any number; (3) reports means, standard deviations (denominator stated) and quartiles (convention stated); (4) computes Pearson r pooled and within groups and Spearman rho, naming function and method; (5) recomputes r without [named unusual points], reporting both values. State the seed, or say there is no randomness so no seed is needed. Separate results, interpretation and assumptions; no causal language unless the design supports it. Follow the five-clause prompt contract pasted above.


---

## topics/W04/T4_3/prompts/back_transform_prompts.md

# Topic 4.3 (4.3.3) - Prompts: Back-Transforming

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Average the logs and convert back to get the average income.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file income_synthetic.csv has 40 rows: household (integer id) and monthly_income_hkd_thousand (numeric, HK$ thousand per month, ratio scale, no missing-value code). Question: what exactly do I get when I average on the log10 scale and back-transform, how does it compare with the arithmetic mean and the median, and how is a 0.1 log10 difference reported on the original scale? Method: geometric mean, back-transformed medians, AM/GM ratio, and the standard deviation of ln x with its divisor stated. Please write R code (base R) and Python code (pandas, numpy) that prints rows, missing counts and valid n first; states the log base explicitly everywhere; checks the domain and the shape before and after transforming; and separates computed results, interpretation and assumptions. There is no randomness, so no seed is needed; say so. No causal language: these are synthetic teaching data. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Explain: "Why is the back-transformed mean a geometric mean? Answer in one paragraph, with the formula." If the tool cannot derive it, do not trust its label for the number.
2. Explain the defaults: "Where do R sd() and numpy std() differ, and which divisor did the exp(sigma^2/2) check use?" This surfaces the $0.6340$ versus $0.6260$ trap.
3. Reporting: "Rewrite my results paragraph naming every centre and keeping the units attached to every number." Compare the rewrite against the rules in ``Rules for Reporting a Transformed Analysis''.

## Prompt card

See prompt_card.md in this folder (source copy); on the slides the card is complete in the body and the appendix.


---

## topics/W04/T4_3/prompts/choose_transform_prompts.md

# Topic 4.3 (4.3.2) - Prompts: Choosing a Transformation

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> My counts have zeros. Just add 1 and log them, OK?

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file returns_synthetic.csv has 24 rows: day (integer) and returns_per_day (count per day, ratio scale, zeros are real values, no missing-value code). Question: is a log transformation defensible with zeros present, and how sensitive is it to the added constant c in log10(x + c) for c = 0.1, 1, 10? Also check a doubling colony (3, 6, 12, 24, 48 thousand cells hourly) on a log2 scale. Method: count zeros first, compare sqrt(x) with log10(x + c), report the 0-vs-10 gap for each c. Please write R code (base R) and Python code (pandas, numpy) that prints rows, missing counts and valid n first; states the log base explicitly everywhere; checks the domain and the shape before and after transforming; and separates computed results, interpretation and assumptions. There is no randomness, so no seed is needed; say so. No causal language: these are synthetic teaching data. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Check assumptions: "What share of zeros would make you model the zeros separately instead of transforming?" A good answer names a threshold and a two-part analysis, rather than defending $\log_{10}(x+1)$ by habit.
2. Sensitivity: "Redo the analysis with c = 0.5 and c = 2. Which conclusions change, and which survive?" Conclusions that flip with $c$ must be reported as fragile.
3. Explain: "Why is log2 the natural base for a doubling colony, and what does a slope of 1 per hour mean in plain words?"

## Prompt card

See prompt_card.md in this folder (source copy); on the slides the card is complete in the body and the appendix.


---

## topics/W04/T4_3/prompts/prompt_card.md

# Prompt card: Transformations (4.3)

Source copy only: students copy the card complete from the slides (body and Copy-ready prompts appendix).

> I am a non-statistics major analysing [context; synthetic or approved open data only]. The file [file] has [n] rows; [variable] is [type, unit, scale, missing code, are zeros real?]. My question is [shape and summaries after transforming / is log defensible with zeros / what does back-transforming give]. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing counts and valid n first; states the log base explicitly (log10 / log2 / ln, never bare log); checks the domain and shape before and after; names every centre (arithmetic mean, median, geometric mean); and converts log differences to ratios. No randomness, so no seed is needed; say so. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).


---

## topics/W04/T4_3/prompts/transform_incomes_prompts.md

# Topic 4.3 (4.3.1) - Prompts: Transforming Incomes

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Log my income data and tell me the average.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file income_synthetic.csv has 40 rows: household (integer id) and monthly_income_hkd_thousand (numeric, HK$ thousand per month, ratio scale, no missing-value code; check for missing values anyway). Question: how do log10, square-root and reciprocal transformations change the shape and the summaries, and which order do they preserve? Method: summaries on each scale plus histogram counts (width 20 originally, width 0.2 on log10). Please write R code (base R) and Python code (pandas, numpy) that prints rows, missing counts and valid n first; states the log base explicitly everywhere; checks the domain and the shape before and after transforming; and separates computed results, interpretation and assumptions. There is no randomness, so no seed is needed; say so. No causal language: these are synthetic teaching data. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error or warning I got: [paste it]. Explain what it means and give corrected code, showing what changed." The output changes from a guess to an explained fix you can re-run.
2. Explain the defaults: "What base does log() use in R and np.log in Python, and where did the code override it?" This is how a base-$e$ answer labelled $\log_{10}$ surfaces.
3. Cross-check: "Draw both histograms in R and Python. Do the bin counts agree with the printed counts, and with each other?"

## Prompt card

See prompt_card.md in this folder (source copy); on the slides the card is complete in the body and the appendix.


---

## topics/W04/T4_4/prompts/chart_choice_prompts.md

# Topic 4.4 - Visual encoding and chart choice - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Make me a nice chart of why students are late and show fees are rising faster.

It names no file, no variable, no denominator and no method, so the tool must guess the encoding, the base period and even the data.

## Improved prompt (use this; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major analysing synthetic teaching data. File delay_causes_synthetic.csv has 5 rows: cause (categorical, five mutually exclusive reasons) and count (count of late students, no missing values). File fee_enrolment_synthetic.csv has 5 rows: year (2022-2026), fee_hkd_thousand (HK$ thousand) and enrolment (headcount), with -99 meaning missing. File library_synthetic.csv (scoped: T4_4/library_synthetic.csv) has 5 rows: year (1-5), visits_thousand and downloads_thousand (thousands, no missing values). My questions are: how do the reasons rank as shares, what pie angles would they make, and how do the fee, enrolment, visits and downloads series compare as index numbers? Please write R code (base R) and Python code (pandas) that: (1) prints rows, missing counts and the total n first; (2) computes shares sorted ascending for a bar chart, checks they sum to 100%, and computes pie angles; (3) computes index numbers with 2022 = 100 (fee, enrolment) and year 1 = 100 (library), the 2026 index gap, and the fee index rebased to 2024; (4) checks the base values are positive before dividing. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default argument does - especially missing-value handling in sum() and the sort direction."
3. Check assumptions: "Are these five reasons mutually exclusive and exhaustive, is the base period typical, and what would change if I rebased to a peak year?"
4. Cross-check the chart: "Draw the sorted bar chart in both R and Python, with bars starting at zero, direct value labels, and a title that states the claim with its number, so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context; synthetic or approved open data only]. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [var2] is [type, unit]. My question is [rank categories / part-to-whole / relative change over time]. Please write R (base R) and Python (pandas) code that prints rows, missing counts and the total n first, then computes [shares sorted for a bar chart / pie angles / index numbers with base period stated], checks [shares sum to 100% / base value positive], and states the encoding and its reference points. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W04/T4_5/prompts/chart_audit_prompts.md

# Topic 4.5 - Misleading and accessible charts - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Are these charts misleading? Tell me which group is best and whether the two series move together.

It names no file, no axis origin, no n and no method, so the tool must guess, and its verdict cannot be checked.

## Improved prompt (use this; Parts 1, 2 and 3 on the slides, pasted together)

> I am a non-statistics major auditing charts drawn from synthetic teaching data. Files: pass_rates_synthetic.csv (2 rows; section, pass_rate_pct in %, no missing values; the bar chart's axis starts at 81); group_scores_synthetic.csv (45 rows; group A/B/C, student, score in marks, plot_x); dual_series_synthetic.csv (5 rows; period, series_a, series_b); palette_synthetic.csv (2 rows; series, hex, marker, linestyle); missed_tutorial_synthetic.csv (5 rows; reason, count); faculty_failures_synthetic.csv (3 rows; faculty, failed, n). My questions: how distorted is the truncated bar ratio, what do the group spreads say, can the dual axis be manufactured, do the two colours differ in lightness, what shares must the alt text quote, and which faculty rate is too small to publish? Please write R code (base R) and Python code (pandas, NumPy) that: (1) prints rows and missing counts first; (2) computes the true and visible ratios, group n/mean/SD (state the denominator)/median/range, growth rates, the rescaling alpha,beta and index series, relative luminance, shares with total n, and rates with 100/n and the Wald plug-in SE named as such; (3) flags groups with n<5 as an illustrative course rule, not a standard. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the defaults: "Explain each line, and tell me what every default does - especially the SD denominator in sd(), .std() and np.std, and missing-value handling in sums."
3. Check assumptions: "Which of these charts could still mislead even if every number you computed is correct, and what would you redraw first?"
4. Cross-check the redesign: "Redraw the pass-rate bars from zero, the groups as points with mean lines, and the two series indexed on one axis, in both R and Python, with direct labels, so I can cross-check."
5. Draft the alt text: "Using only the shares and n you computed, draft alt text with chart type, quantity and units, takeaway, and key values - and flag anything you had to assume."

## Prompt card (fill in the blanks; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major auditing a chart drawn from [context; synthetic or approved open data only]. The file [file] has [n] rows; [var1] is [type, unit, missing code], [var2] is [type, unit], and the chart's axis starts at [origin] with group sizes [n per group]. My questions are [visible vs true ratio / spread behind the means / dual-axis rescaling / colour lightness / shares for alt text / small-group rates]. Please write R (base R) and Python (pandas, NumPy) code that prints rows, missing counts and every n first, then computes [quantities, with SD denominator and any standard-error method named], flags [small groups under a stated rule], and states each encoding and its reference points. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W04/T4_6/prompts/join_reshape_prompts.md

# Topic 4.6 - Joining and reshaping tables - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Join my tables and tell me how many students are in each faculty, and reshape the quiz marks so I can average them.

It names no file, no key, no join type and no grain, so the tool must guess, and its counts cannot be checked.

## Improved prompt (use this; Parts 1, 2 and 3 on the slides, pasted together)

> I am a non-statistics major joining and reshaping synthetic teaching tables. Files: students_synthetic.csv (scoped: T4_6/students_synthetic.csv) (4 rows; sid integer id, surname text, faculty text, no missing values); enrolments_synthetic.csv (scoped: T4_6/enrolments_synthetic.csv) (4 rows; sid integer id, course text, no missing values); quiz_wide_synthetic.csv (2 rows; student text, q1/q2/q3 scores in marks out of 10, empty cell = missing); quiz_info_synthetic.csv (3 rows; quiz integer 1-3, max_mark in marks). My questions: which columns are keys, what row counts do the inner and left joins produce and which rows are lost on each side, what happens if a student row is duplicated, how does the Science share change when the grain changes, and does the wide-to-long reshape preserve rows and non-missing values? Please write R code (base R) and Python code (pandas) that: (1) prints rows and missing counts first; (2) checks uniqueness (distinct count vs rows, no missing key) before joining; (3) predicts inner/left row counts with the ledger sum of m_i and sum of max(1, m_i), then joins with the join type and key stated explicitly (pandas: validate= and indicator=), and lists unmatched rows on both sides; (4) repeats the join with student 101 duplicated and reports the row explosion; (5) reshapes wide to long keeping missing occasions as NA rows, checks the invariants (rows = units x occasions, non-missing count unchanged), joins on quiz, and shows what your tool does with a duplicated cell. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, state the grain of every table, and use no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the defaults: "Explain each line, and tell me what every default does - especially the join type, row sorting, what happens if the key argument is omitted, and how missing keys are matched."
3. Check the losses: "Which rows did each join drop, and what would you ask the data owner about enrolment 105 before reporting any count?"
4. Cross-check the other direction: "Redo the joins with enrolments on the left, and as a full join, in both R and Python, printing the ledger prediction first each time, so I can cross-check."
5. Draft the report: "Using only the counts you computed, draft a two-sentence report of the faculty shares that states the grain and the denominator - and flag anything you had to assume."

## Prompt card (fill in the blanks; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major joining and reshaping [context; synthetic or approved open data only]. Files: [left file] ([n] rows; [key] is [type], [other variables, types, units, missing codes]); [right file] ([n] rows; [key] is [type], [variables]). My questions are [which columns are keys / predicted and actual join row counts and rows lost on each side / duplicated-key explosion / grain change / reshape invariants]. Please write R (base R) and Python (pandas) code that prints rows and missing counts first, checks uniqueness before joining, predicts row counts with the ledger, states the join type and key explicitly (pandas validate=/indicator=), lists unmatched rows on both sides, and keeps missing occasions as NA rows when reshaping. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; state the grain of every table; no causal language. Follow the five-clause prompt contract.


---

## topics/W04/T4_7/prompts/audit_defaults_prompts.md

# Topic 4.7 - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Clean my survey data and tell me the average commute and sleep, and the
> five shortest commutes.

It names no file, no variable, no missing-value code and no method, so
the tool must guess every default - and its guesses cannot be checked.
This is exactly how the sentinel code -99 survives as data.

## Improved prompt (use this; Parts 1 to 3 on the slides, pasted together)

> I am a student in a Copilot lab learning to audit AI-written code, and I
> am analysing synthetic teaching data. The file w02_survey_synthetic.csv
> has 60 rows and 6 columns: id (integer), faculty (categorical), year
> (integer 1-4), sleep_hours (numeric, hours, with blank cells and the
> word unknown meaning missing), commute_min (numeric, minutes, with -99
> meaning missing) and satisfaction_1to5 (integer 1-5). My question is:
> what are the mean, sample standard deviation and first quartile of
> commute time, the mean sleep under subset deletion and under
> complete-case deletion, and the five smallest valid commutes? Please
> write R code (base R) and Python code (pandas and numpy) that: (1)
> prints the number of rows and the missing count in each analysed column
> first; (2) recodes unknown, blanks and -99 as missing explicitly before
> any summary; (3) makes every default explicit - na.rm in R, ddof=1 for
> the sample standard deviation and linear interpolation (type 7) for the
> quartile in Python; (4) sorts by commute time and then id so ties are
> broken deterministically. There is no randomness, so no seed is needed;
> say so. State the missingness assumption behind each deletion, present
> computed results, interpretation and assumptions in separate sections,
> and use no causal language. Follow the five-clause prompt contract
> pasted above.

## Follow-up prompts

1. Explain the defaults: "Explain each line of this code, and tell me what every default argument does - especially na.rm, ddof, skipna, how in dropna and the quartile interpolation type." The output changes from bare numbers to an auditable list of
   decisions.
2. Debugging: "On the raw file, d.dropna()['sleep_hours'].mean() raises a TypeError. Explain why, and show the corrected import." The fix declares na_values=['unknown'], after which the sleep
   mean exists at all (6.91 hours on n = 56) instead of an error.
3. Cross-check: "Recompute the same quantities in Excel formulas (COUNT, AVERAGE, STDEV.S, QUARTILE.INC) on the recoded ranges, and compare the sample sizes." Agreement across tools with
   different defaults is evidence; disagreement locates the default
   responsible. Note how restricting deletion to the sleep column
   changes the answer from n = 54, mean 6.93 to n = 56, mean 6.91.

## Prompt card (fill in the blanks)

> I am [role] analysing [context] with synthetic or approved open data.
> The file [file] has [n] rows; [var1] is [type, unit, missing codes] and
> [var2] is [type, unit, missing codes]. My question is [summary /
> comparison / sorted list]. Please write R (base R) and Python (pandas,
> numpy) code that prints n and missing counts first, recodes every
> missing code explicitly, states every default (na.rm, ddof, skipna,
> deletion subset, sort keys and tie-break), and checks [assumptions].
> There is no randomness, so no seed is needed [or: set seed ...].
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.


---

## topics/W04/T4_8/prompts/audit_exhibits_prompts.md

# Topic 4.8 - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the lab first. The two exhibits
are separate files and must never be merged.

## Weak prompt (do not use)

> Is the clinic slow? Analyse my data.

It names no file, no variable, no treatment of blanks and no standard for
"slow", so the tool must guess all four - and a guess cannot be audited.

## Improved prompt (use this; Parts 1 to 3 on the slides, pasted together)

> I am a non-statistics major auditing two separate synthetic teaching
> files; do not merge them. File 1,
> exhibit_a_monthly_visits_synthetic.csv, has 12 rows: month (2026-01 to
> 2026-12) and visits (count of visits; a blank cell means missing, not
> zero). File 2, exhibit_b_waits_reconstruction_synthetic.csv, has 220
> rows: row_id, wait_minutes (numeric, minutes; blank means missing) and
> provenance (text). My question is: what do the recorded values support,
> and how do the summaries change if blanks are wrongly treated as zero?
> Please write R code (base R) and Python code (pandas, numpy) that: (1)
> prints the row count and missing count of each file first; (2) computes,
> for Exhibit A, the recorded-only mean and median, the zero-filled mean
> and median, and December's share of the recorded total; (3) computes,
> for Exhibit B, the recorded n, median, count and share above 20.4
> minutes, and the same summaries zero-filled, labelling
> reconstruction-only quantities as such. There is no randomness, so no
> seed is needed; say so. Check and report how each language treats blanks
> by default. Present computed results, interpretation and assumptions in
> separate sections, introduce no threshold or standard that is not in the
> files, and use no causal language. Follow the five-clause prompt
> contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the defaults: "Explain each line of this code, and tell me what every default argument does - especially na.rm in R and skipna in pandas."
3. Check assumptions: "What have we assumed about the blank months and blank waits? Rewrite the summaries as sensitivity bounds under a stated assumption instead of zero-filling."
4. Cross-check: "Recompute the same summaries in the other language and in a spreadsheet, and list any disagreement."

## Prompt card (fill in the blanks)

> I am a non-statistics major auditing [context]. The file [file] has [n]
> rows; [var1] is [type, unit, blank/missing code] and [var2] is [type].
> My question is: what do the recorded values support, and how do the
> summaries change if blanks are wrongly treated as zero? Please write R
> (base R) and Python (pandas, numpy) code that prints the row count and
> missing count first, then computes the recorded-only [mean/median/share]
> and the zero-filled versions side by side, and reports how each language
> treats blanks by default. There is no randomness, so no seed is needed;
> say so. Separate results, interpretation and assumptions; introduce no
> threshold that is not in the file; no causal language. Follow the
> five-clause prompt contract.


---

## topics/W04/T4_9/prompts/check_exam_answers_prompts.md

# Topic 4.9 - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
AI is used only after the hand-worked attempt, to check the arithmetic.

## Weak prompt (do not use)

> Check my exam answers and tell me the mean gain.

It names no file, no variable, no missing-value code and no method, so
the tool must guess the denominator in Item 3, the quartile convention
in Item 4 and the treatment of the three blank gains. Its guesses
cannot be checked, and a matching answer would prove nothing.

## Improved prompt (use this; Parts 1 to 3 on the slides, pasted together)

> I am a student who has finished a hand-worked practice examination and
> now wants AI only to check the arithmetic, using synthetic teaching
> data. The files are: item3_counts.csv (2 rows: group categorical, joint
> and total integer counts, no missing values); item4_values.csv (5 rows:
> x numeric, no missing values); groups_synthetic.csv (45 rows: group
> categorical A/B/C, study_hours numeric hours, score numeric points, no
> missing values); income_synthetic.csv (40 rows: household integer,
> monthly_income_hkd_thousand numeric, HK$ thousand, no missing values);
> postcheck_gains_synthetic.csv (scoped: T4_9/postcheck_gains_synthetic.csv) (43 rows: id integer, gain_points numeric
> points out of 100, blank for 3 non-completers). My question is:
> recompute the Item 3 within-group proportions and their difference in
> percentage points, the Item 4 mean, sample standard deviation and type-7
> quartiles, the Item 5 approximate 95% margin of error for 30% in n =
> 400, the Item 8 correlation and income mean, median and geometric mean,
> and the mean gain with its normal-approximation interval. Please write R
> code (base R) and Python code (pandas and numpy) that: (1) prints the
> row count of every file and the missing count in the gains column first;
> (2) conditions Item 3 within each group; (3) makes every default
> explicit - sample standard deviation with divisor n - 1 (ddof=1 in
> Python) and type-7 linear-interpolation quartiles; (4) excludes the
> blank gains explicitly and states that the gain describes completers
> only. There is no randomness, so no seed is needed; say so. State the
> assumptions behind each quantity, present computed results,
> interpretation and assumptions in separate sections, and use no causal
> language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Explain the defaults: "Explain each line of this code, and tell me what every default argument does - especially ddof, the quartile interpolation type, skipna and how each tool reads a blank cell." The output changes from bare numbers to an auditable list of
   decisions.
2. Debugging the scope: "What happens to the mean gain if the three blank gains are filled with zeros instead of excluded?" The output changes from 11.00 points on n = 40 completers to 10.23 points on
   n = 43 rows - a different quantity answering a different question.
3. Cross-check: "Recompute Item 4 and the gain interval in Excel formulas (AVERAGE, STDEV.S, QUARTILE.INC) on the same ranges, and compare the sample sizes." Agreement at s = 3.5355 and n = 40
   locates any disagreement in a default, not in the arithmetic.

## Prompt card (fill in the blanks)

> I am [role] who has finished [hand-worked task] and now wants AI only to
> check the arithmetic, using synthetic or approved open data. The files
> are [file: n rows; variables with types, units and missing codes]. My
> question is [quantities and methods, item by item]. Please write R (base
> R) and Python (pandas, numpy) code that prints row counts and missing
> counts first, conditions on the stated denominator, states every default
> (n - 1 divisor / ddof=1, quartile type, missing-value handling and
> scope), and checks [assumptions]. There is no randomness, so no seed is
> needed [or: set seed ...]. Separate results, interpretation and
> assumptions; no causal language. Follow the five-clause prompt contract.


---

## topics/W05/T5_1/prompts/check_denominators_prompts.md

# Topic 5.1 prompts: checking Item 7 denominators by code

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Use Copilot with your CUHK account. Synthetic or approved open data only.
Attempt the pre-check without AI first; use this only after submission.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

The test is 90% accurate, so what is the chance a positive
person has the condition?

It repeats the advertisement's mistake in Item 9: it names no denominator, so
the tool can only swap the conditionals back at you.

## Improved prompt (paste after the five-clause prompt contract, Topic 1.4; revisited in Topic 1.9)

I am a FlippedStat student who has just submitted the Block B
pre-check and wants to check Item 7 by code. The file
screening_counts_synthetic.csv (synthetic data) has 4 rows and
3 columns: condition (text: yes/no), result (text:
positive/negative) and count (integer number of people; no
missing-value code, report any blanks). The four counts are
18, 2, 98 and 882, so n = 1,000 people. My question is: what
are the prevalence, P(positive | condition), the
false-positive rate and P(condition | positive), each shown as
a count over its denominator? Please write R code (base R) and
Python code (pandas) that: (1) prints the number of rows, the
missing count and the total n first; (2) extracts the four
cells by their labels, not by row position; (3) prints each
probability as numerator/denominator = value. Check the
assumption that the four cells are exhaustive and sum to n.
There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate
sections, and use no causal language, because these counts
describe one screened group. Follow the five-clause prompt
contract pasted above.

Shipped code: `code/check_denominators.R`, `code/check_denominators.py`.
Verbatim outputs: `outputs/check_denominators_r.txt`,
`outputs/check_denominators_python.txt` (versions printed in the outputs).

## Follow-up prompts

1. Explain the code: "Explain each line, and state in words
which group forms the denominator of each of the four
probabilities."
2. Check the assumption: "Verify that the four cells are
exhaustive, that they sum to n = 1,000, and that no cell was
selected by row position. What would change if one count were
blank?"
3. Cross-check and refuse: "An advertisement claims that a 90%
detection rate means a positive person has a 90% chance of
having the condition. Using only these counts, list what is
wrong with that sentence and what extra evidence a real claim
would need, without inventing numbers."

## Prompt card (fill in the blanks and reuse)

I am a [role] checking [item/claim] in [context]. The file
[file] (synthetic data) has [n rows]; [var1] is [type,
values], [var2] is [type, values] and [count] is [integer
people, missing code]. My question is [both conditionals, each
as count over denominator]. Please write R (base R) and Python
(pandas) code that prints rows, missing counts and total n
first, extracts cells by label, and checks that the cells sum
to n. There is no randomness, so no seed is needed; say so.
Separate results, interpretation and assumptions; no causal
language unless the design supports it. Follow the five-clause
prompt contract.


---

## topics/W05/T5_10/prompts/audit_conditionals_prompts.md

# Topic 5.10 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Timing: the audit prompt below may be used during the lab; the model code
and verbatim outputs in this deck are debrief material, shown after
submission, so they cannot substitute for your own audit.

## Weak prompt (do not use)

> Is this test accurate? What is the chance a positive person has the
> condition?

It names no file, no prevalence and no conditioning event, so the tool must
guess the very denominator this lab is auditing.

## Lab audit prompt (verbatim, for use during the lab)

> No file is attached. Audit this claim: "95% accurate, so a positive person
> has a 95% chance of the condition, in any population. Screening everyone
> is worthwhile." Use ONLY these synthetic inputs: sensitivity 0.95,
> specificity 0.90, prevalence 0.01 and 0.20, N=10000 each.
> 1) Build the 2x2 count table for each prevalence.
> 2) Report PPV, NPV and overall accuracy, naming the conditioning event
>    for every probability.
> 3) State which parts of the claim are supported, swapped or unsupported.
>    Do not recommend policy.

## Improved file-based prompt (debrief counterpart)

> I am a non-statistics major auditing a synthetic test claim. The file
> `audit_counts_synthetic.csv` has 4 rows (scenarios A, B, a plagiarism
> flag and a Hong Kong fare flag) and 9 columns: `scenario` (text),
> `population_n` (count), `prevalence`, `sensitivity`, `specificity`
> (proportions), and `tp`, `fn`, `fp`, `tn` (counts; no missing values and
> no missing-value code). My question is: what are PPV = P(D|+),
> NPV = P(D^c|-) and overall accuracy in each scenario, as exact count
> ratios? Please write R code (base R) and Python code (pandas) that:
> (1) prints the number of rows and missing cells first; (2) computes PPV,
> NPV and accuracy from the counts, naming the conditioning event;
> (3) checks that scenario A recovers sensitivity 0.95 and specificity
> 0.90; (4) reports LR+ for the main test and the prevalence at which
> PPV = 0.50. There is no randomness, so no seed is needed; say so. Present
> computed results, interpretation and assumptions in separate sections,
> with no causal language and no policy recommendation. Follow the
> five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line, and state the conditioning event for every division."
3. Check assumptions: "What would have to be true for these row-wise rates to transport to a
   real population, and what evidence would you request?"
4. Cross-check: "Recompute the PPV for Population A by the theorem of
   Bayes and by the odds form, and show all three routes agree."

## Prompt card (fill in the blanks)

> I am a non-statistics major auditing [claim]. The file [file] has [n]
> rows; [scenario] is text, [population_n] is a count, [prevalence,
> sensitivity, specificity] are proportions, and [tp, fn, fp, tn] are counts
> with [missing-value code / no missing values]. My question is: what are
> PPV = P(D|+), NPV = P(D^c|-) and overall accuracy in each scenario, as
> exact count ratios? Please write R (base R) and Python (pandas) code that
> prints rows and missing cells first, computes the predictive values from
> the counts naming each conditioning event, checks that the counts recover
> the stated sensitivity and specificity, and reports LR+ and the
> prevalence at which PPV = 0.50. There is no randomness, so no seed is
> needed; say so. Separate results, interpretation and assumptions; no
> causal language and no policy recommendation. Follow the five-clause
> prompt contract.


---

## topics/W05/T5_2/prompts/region_counts_prompts.md

# Topic 5.2 - Prompts (Prompt -> Code -> Result)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/contract_prompt.txt, prompts/improved_prompt.txt,
prompts/followup_prompts.txt and prompts/prompt_card.txt, reproduced
verbatim below.

## Weak prompt (do not use)

How many students used the MTR or a bus? Analyse my data and
tell me.

It names no file, no variable, no coding and no region, so the tool must
guess - and the guess it reaches for first, adding the two margins, is
exactly the double count this topic warns against.

## Five-clause contract (paste first, Topic 1.4; revisited in Topic 1.9)

1. Use only the attached file. Before any analysis, report the
rows and columns you read and the missing values in each
column.
2. Show the code or formula for every number. If you did not
execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment. Do not introduce thresholds, sources or figures
that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.

## Improved prompt (use this)

I am a FlippedStat student studying sample spaces and events.
The file t5_2_commute_synthetic.csv (synthetic teaching data)
has 120 rows and 2 columns: mtr and bus, each an integer code
with 1 = used that mode in the past week and 0 = did not;
missing values would be blank or NA, and none are expected. My
question is: how many students fall in each of the four Venn
regions (both modes, MTR only, bus only, neither), how many
used at least one mode, and how many are "not both"? Please
write R code (base R) and Python code (pandas) that: (1)
prints the number of rows and the missing count first, and
checks that each column takes only the values 0 and 1; (2)
counts the four regions directly from the 0/1 codes and checks
that they sum to 120; (3) prints the two margins, the
at-least-one count formed from the regions, and the margin sum
for comparison, so the double counting is visible. Do not add
the two margins to count "at least one". There is no
randomness, so no seed is needed; say so. Present computed
results, interpretation and assumptions in separate sections,
and use no causal language: these counts describe one survey
group (synthetic data) only. Follow the five-clause prompt
contract pasted above.

## Follow-up prompts

1. Debugging: "My region counts sum to 130, not 120. Here is
my code and the output: [paste them]. Which students have been
counted twice, and what corrected code counts each student
once?"
2. Explain the code: "Explain each line of this code, and tell
me what every default does - especially how R table() and
pandas crosstab() treat missing values and values that never
occur."
3. Check assumptions: "Does mtr = 1 mean the student used only
the MTR? What would you need to know about the survey question
before calling the overlap "both modes", and what plot would
you draw to cross-check the four regions?"

The debugging follow-up changes the output from the margin sum to the
four-region partition that sums to n. The explain-the-code follow-up is
how the useNA = "no" versus dropna = True difference surfaces. A good
answer to the check-assumptions follow-up separates the coding from its
meaning and asks for the questionnaire wording.

## Method-transfer exercise

Modify the improved prompt for the new file
`t5_2_transfer_synthetic.csv` (90 rows; `ferry` and `tram`, each coded
1 = used, 0 = did not), run both languages, explain one
default/assumption difference between them, and write a one-sentence
C.R.O.S.S. audit. The worked answer is in the self-study build.

## Prompt card (fill in the blanks)

I am a [role] studying [events A and B in context]. The file
[file] (synthetic or approved open data) has [n] rows; [var_a]
and [var_b] are each coded [1 = event occurred, 0 = did not,
missing code]. My question is [the four region counts, at
least one, and not both]. Please write R (base R) and Python
(pandas) code that prints n and missing counts first, checks
the coding, counts the four regions directly, and checks that
they sum to n; do not add the margins to count "at least one".
There is no randomness, so no seed is needed. Separate
results, interpretation and assumptions; no causal language
unless the design supports it. Follow the five-clause prompt
contract.


---

## topics/W05/T5_3/prompts/calibration_axioms_prompts.md

# Topic 5.3 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Every prompt
below is reproduced copy-ready on the slides and in the appendix at the end
of the deck; students copy from the slides, not from this file.

## Weak prompt (do not use)

Is the 30% rain forecast right? Analyse my data and prove it.

It names no file, no variable, no coding and no method, and it asks for a
proof that no finite record can give — so the tool must guess, and its
guess cannot be checked.

## Five-clause contract (paste first, from Topic 1.4 (revisited in Topic 1.9))

1. Use only the attached file. Before any analysis, report the
rows and columns you read and the missing values in each
column.
2. Show the code or formula for every number. If you did not
execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment. Do not introduce thresholds, sources or figures
that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.

## Improved prompt (use this, after the contract)

I am a non-statistics major analysing a synthetic teaching
record of Hong Kong rain forecasts. The file
t5_3_forecast_synthetic.csv has 200 rows and 2 columns:
forecast_pct (numeric, percent, 30 on every row) and rained
(integer code, 1 = rain fell, 0 = no rain; missing values
would be blank or NA, and none are expected). My question is:
how often did it rain on these 30%-forecast days, what is the
complementary proportion, and do the numbers obey the
probability axioms? Please write R code (base R) and Python
code (pandas) that: (1) prints the number of rows and the
missing count first; (2) checks that the forecast is constant
and that rained takes only the values 0 and 1; (3) computes
the rainy and dry counts and proportions (the proportion is
the mean of the 0/1 indicator), checks that they sum to 1, and
computes the complement of 0.30 and the reciprocal 1/0.30 for
comparison; (4) checks three quoted assignments against the
axioms: a die with probabilities 0.1, 0.1, 0.1, 0.1, 0.1, 0.5,
four exhaustive outcomes quoted at 0.3 each, and two-sided
quotes of 0.6 for rain and 0.6 for no rain. There is no
randomness, so no seed is needed; say so. Present computed
results, interpretation and assumptions in separate sections.
Do not claim that the forecast is proved or refuted, and use
no causal language: calibration is a claim about many similar
days under stable conditions. Follow the five-clause prompt
contract pasted above.

## Follow-up prompts

1. Debugging: "The mean came back as NA in R. Here is my code
and the output: [paste them]. Explain what NA means here and
give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially how R mean()
and pandas .mean() treat missing values, and why the rained ==
0 average works in R."
3. Check assumptions: "Does an observed frequency of 0.27 show
that the 30% forecasts were well calibrated? What else would
you need to know, and what plot would you draw to
cross-check?"

The debugging follow-up changes the output from a silent failure to an
explained missing-value check you can re-run. The explain-the-code
follow-up is how the na.rm versus skipna difference surfaces. A good
answer to the check-assumptions follow-up asks for many more forecast
days at several forecast values and refuses the word "proved".

## Prompt card (fill in the blanks)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; [event_var] is coded [1 = event, 0 = no
event, missing code] and [forecast_var] is [type, unit]. My
question is [how often did the event occur, and what is the
complementary proportion?]. Please write R (base R) and Python
(pandas) code that prints n and missing counts first, checks
the coding, then computes the event and complement counts and
proportions, checks that they sum to 1, and tests any quoted
probabilities against the axioms (non-negative, summing to 1).
There is no randomness, so no seed is needed. Separate
results, interpretation and assumptions; no causal or proof
language. Follow the five-clause prompt contract.


---

## topics/W05/T5_4/prompts/counting_prompts.md

# Topic 5.4 Counting — prompts and prompt card (v1.4)

Use Copilot with your CUHK account. Upload only synthetic or approved open
data; the society file here is synthetic teaching data. Every prompt below
is reproduced copy-ready on the slides and in the appendix at the end of
the deck; students copy from the slides, not from this file.

## Weak prompt (do not use)

How many 3-person teams with a senior can we make from 12
people? Give me the probability.

Why it is weak: it never says how many seniors there are, whether order
within a team matters, or what file to use, so the assistant must guess the
object being counted — exactly where ordered/unordered errors enter.

## Improved prompt (full, as shown on slides)

You are helping a statistics student check a counting
calculation. Use only the attached file
t5_4_society_synthetic.csv (12 rows; columns: member = ID
1-12, senior = 1 if senior, 0 otherwise; exactly two 1s; no
missing values, missing would be blank). This is synthetic
teaching data. Question: a 3-person team is chosen uniformly
at random, and order within a team does not matter. Count (a)
all unordered teams, (b) teams with no senior, (c) teams with
at least one senior, and (d) P(at least one senior). Method:
use combinations and the complement rule; also enumerate all
teams in code as a cross-check. Give runnable R code (base R:
choose, combn) and Python code (standard library math.comb,
itertools.combinations; pandas only to read the CSV). First
print the number of rows and the number of missing values in
senior. There is no randomness, so no seed is needed. State
the assumption check explicitly: every 3-person subset is
equally likely only under uniform selection. Separate computed
results, interpretation and assumptions. Do not use causal
language; nothing was assigned. Show the code or formula for
every number, and say so if you did not execute code. End with
three checks a human should perform before trusting this
output.

## Follow-up prompts

1. Debug: "Your count used ordered triples. Recompute with
unordered teams and explain what changed and by what factor."
2. Explain: "Explain in two sentences why the complement count
is easier here, and when that trick would not help."
3. Cross-check: "Enumerate every team in code and confirm the
formula counts; report any disagreement instead of averaging
the answers."
4. Assumptions: "What selection mechanism would make 100/220
not a probability? Name one realistic mechanism."

## Prompt card (final slide)

- Name the object first: ordered arrangement or unordered
  selection?
- Give the file, n, variables, types, units and missing-value
  codes.
- State the method (or ask the assistant to propose one and
  justify it).
- Ask for runnable R and Python, named packages, n/missing
  printed first.
- No randomness here, so no seed; seed whenever simulation is
  used.
- Separate results, interpretation and assumptions; no causal
  language unless the design assigned the treatment.
- Demand an independent cross-check (enumeration or symmetry)
  and three human checks before trusting the output.


---

## topics/W05/T5_5/prompts/clubs_union_prompts.md

# Topic 5.5 Addition law - prompts (style v1.4)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

What percentage of students joined a club? Analyse my data.

It names no file, no variables, no missing-value code and no method, so the
tool must guess - and adding 40% + 35% + 30% is exactly the guess that
produces the impossible 105%.

## Improved prompt (use this)

I am a non-statistics major analysing synthetic teaching data
about student club membership. The file clubs_synthetic.csv
has 100 rows and 4 columns: student_id (integer), and club_a,
club_b, club_c (each 0/1, where 1 means the student joined
that club; missing values would be coded -99). My question is:
what proportion of students joined at least one club, and what
proportion joined none? Please write R code (base R) and
Python code (pandas) that: (1) prints the number of rows and
the missing count first; (2) computes the three single counts,
the three pairwise overlap counts and the triple count; (3)
applies inclusion-exclusion for three events and cross-checks
it with a direct row count; (4) reports the naive sum of the
single proportions and the union bounds. There is no
randomness, so no seed is needed; say so. Present computed
results, interpretation and assumptions in separate sections,
with no causal language. Follow the five-clause prompt
contract pasted above.

Shipped code: `code/clubs_union.R`, `code/clubs_union.py` (AI-generated code,
checked by running: R 4.3.3, Python 3.12.3). Verbatim outputs:
`outputs/clubs_union_r.txt`, `outputs/clubs_union_python.txt`.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing what
changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially na.strings in
R and na_values in pandas, and how each language sums a 0/1
column."
3. Check assumptions: "Are these three events mutually
exclusive? What would go wrong if I simply added the three
proportions?"
4. Cross-check: "Draw a bar chart of the eight Venn-region
counts in both R and Python so I can cross-check that they sum
to 100."

## Prompt card (fill in the blanks and reuse)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; [event A], [event B] and [event C] are
0/1 columns (1 = event occurred; missing coded [code]). My
question is: what proportion had at least one of these events,
and what proportion had none? Please write R (base R) and
Python (pandas) code that prints n and the missing count
first, then computes the single, pairwise and triple counts,
applies inclusion-exclusion, cross-checks with a direct row
count, and reports the naive sum and the union bounds.
Separate results, interpretation and assumptions; no causal
language. Follow the five-clause prompt contract.


---

## topics/W05/T5_6/prompts/conditional_rates_prompts.md

# Topic 5.6 - Prompts (Prompt -> Code -> Result)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

What is the probability of being late? Analyse my commute
data.

It names no file, no variables and no conditioning group, so the tool must
guess the denominator - and may report P(late | MTR) when you needed
P(MTR | late), or add a causal claim about travel mode.

## Improved prompt (use this)

I am a non-statistics major studying conditional probability
with synthetic teaching data about a rainy-morning commute.
The file cuhk_commute_synthetic.csv has 2 rows and 3 columns:
mode (categorical: MTR, Bus/minibus), late (count of students
arriving late) and on_time (count arriving on time); there are
no missing values and no missing-value code. My question is:
what are P(late | MTR), P(late | Bus/minibus), P(late) and
P(MTR | late), each as a count divided by its named
denominator? Please write R code (base R) and Python code
(pandas) that: (1) prints the number of rows and the missing
count first; (2) prints the table, row totals, column totals
and grand total; (3) computes the two row-conditional late
rates, the overall late rate, a total-probability check
(share-weighted average of the row rates), and the reversed
conditional P(MTR | late). There is no randomness, so no seed
is needed; say so. Present computed results, interpretation
and assumptions in separate sections, with no causal language:
do not claim that travel mode causes lateness, and do not
describe these synthetic counts as real CUHK or MTR figures.
Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing what
changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially row/column
orientation in R matrices and axis in pandas. Which line
divides by the row total, and which by the column total?"
3. Check assumptions: "What would I need before claiming that
one mode makes students late, rather than describing this
table? What else should I report?"
4. Cross-check: "Produce a bar chart of the late rate in each
row, with the overall rate marked, in both R and Python so I
can cross-check the denominators."

## Prompt card (fill in the blanks)

I am a non-statistics major studying conditional probability
in [context]. The file [file] has [n] rows; [row variable] is
[type, levels] and [column counts] are [type, unit, missing
code]. My question is: what are P([event] | [group 1]),
P([event] | [group 2]), P([event]) and the reversed
conditional P([group 1] | [event]), each as a count divided by
its named denominator? Please write R (base R) and Python
(pandas) code that prints n and missing counts first, then the
table, row, column and grand totals, the row-conditional
rates, the overall rate, a total-probability check, and the
reversed conditional. No randomness, so no seed is needed (say
so if true). Separate results, interpretation and assumptions;
no causal language. Follow the five-clause prompt contract.


---

## topics/W05/T5_7/prompts/independence_check_prompts.md

# Topic 5.7 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The prompts below are reproduced copy-ready on the slides and in the
deck's Copy-ready prompts appendix; this file is the source only.

## Weak prompt (do not use)

> Are route and early arrival independent? Analyse my data.

It names no file, no variables, no denominators and no method, so the tool
must guess which rates to compare — and may compare raw counts, swap the
conditioning event, or add a causal claim.

## Improved prompt (use this)

> I am a non-statistics major checking independence in synthetic
> teaching data about a morning commute. The file
> hk_commute_synthetic.csv has 2 rows and 3 columns: route
> (categorical: MTR, other), early (count arriving before 9
> a.m.) and late (count not arriving before 9 a.m.); there are
> no missing values and no missing-value code. Let A be
> travelling by MTR and B be arriving early. My question is: do
> the proportions in this table satisfy the product rule for
> independence? Please write R code (base R) and Python code
> (pandas, numpy) that: (1) prints the number of rows and the
> missing count first; (2) prints the table, row totals, column
> totals and grand total; (3) computes the early-arrival rate in
> each row with its denominator, the joint proportion P(A and
> B), the product P(A)P(B), and the expected count in every cell
> under independence (row total x column total / grand total).
> Do not run a chi-squared test; this is a descriptive check of
> the table. There is no randomness, so no seed is needed; say
> so. Present computed results, interpretation and assumptions
> in separate sections, with no causal language: do not claim
> that the MTR causes, or does not affect, early arrival. Follow
> the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
   Explain what it means and give me corrected code, showing
   what changed."
2. Explain the code: "Explain each line of this code, and tell
   me what every default argument does - especially row/column
   orientation in R matrices and axis in pandas. What would
   chisq.test in R and chi2_contingency in scipy do by default
   about Yates' correction if I later asked for a test?"
3. Check assumptions: "Check the assumptions: what would I
   need before claiming independence in a population, rather
   than in this table? What else should I report?"
4. Cross-check: "Produce a bar chart of the early-arrival rate
   in each row, with the overall rate marked, in both R and
   Python so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major checking independence in
> [context]. The file [file] has [n] rows; [row variable] is
> [type, levels] and [column variable / counts] are [type, unit,
> missing code]. Let A be [event] and B be [event]. My question
> is: do the proportions in this table satisfy the product rule?
> Please write R (base R) and Python (pandas, numpy) code that
> prints n and missing counts first, then the table,
> row/column/grand totals, the rate of B in each row with
> denominators, the joint proportion, the product of the
> separate proportions, and expected counts under independence.
> No test unless I ask for one by name. Separate results,
> interpretation and assumptions; no causal language. Follow the
> five-clause prompt contract.


---

## topics/W05/T5_8/prompts/bayes_hk_prompts.md

# Topic 5.8 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the lab first.
The prompts below are reproduced copy-ready on the slides and in the
deck's Copy-ready prompts appendix; this file is the source only.

## Weak prompt (do not use)

> Which transport mode caused the late student? Analyse my data.

It names no file, no partition, no priors or likelihoods and no conditioning
direction, and it invites causal language, so the tool must guess and its
guess cannot be checked. A typical failure normalises the late rates alone
and reports 0.111, 0.333, 0.556 — numbers that sum to one yet drop the priors.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data
> about morning trips to CUHK. The file hk_trips_synthetic.csv
> has 3 rows and 3 columns: mode (categorical: East Rail Line,
> Franchised bus, Minibus or other - one main mode per trip, so
> the rows form a partition), prior (probability, P(mode)) and
> p_late_given_mode (probability, P(late | mode)). There are no
> missing-value codes; an empty cell would be missing. My
> question is: given that a student arrived late, what is P(mode
> | late) for each mode? Note the conditioning direction. Please
> write R code (base R) and Python code (pandas) that: (1)
> prints the number of rows, the missing count, the modes in
> order and the prior sum first; (2) computes each joint P(mode
> and late), then P(late) by the law of total probability, then
> each posterior P(mode | late) by Bayes' theorem; (3) checks
> that the posteriors sum to one and repeats the calculation as
> natural frequencies per 1,000 trips. There is no randomness,
> so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections, use no
> causal language and no outside Hong Kong transport figures.
> Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
   Explain what it means and give me corrected code, showing
   what changed."
2. Explain the code: "Explain each line of this code. How do
   you know the priors and the late rates are aligned to the
   same mode order, and what would happen if one vector were
   sorted differently?"
3. Check assumptions: "Check the assumptions: is the partition
   exhaustive? What changes if a mode is missing, or if the
   East Rail late rate were 0.08 instead of 0.04?"
   (Checked sensitivity: joints 0.044, 0.036, 0.030; P(late) = 0.110;
   posteriors 0.400, 0.327, 0.273 — the ranking flips.)
4. Plot: "Produce a grouped bar chart of prior P(mode) against
   posterior P(mode | late), in both R and Python so I can
   cross-check."
   (The chart in this topic is that figure, redrawn in TikZ from the same
   numbers.)
5. Cross-check: "Repeat the calculation in Excel formulas and
   as counts per 1,000 trips, and confirm all three routes
   agree."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file
> [file] has [k] rows forming a partition by [group]; prior is
> P([group]) and likelihood is P([evidence] | [group])
> (probabilities; [missing code]). My question is P([group] |
> [evidence]) - note the direction. Please write R (base R) and
> Python (pandas) code that prints rows, missing counts, group
> order and the prior sum first, then computes the joints,
> P([evidence]) by total probability, the posteriors by Bayes'
> theorem, a posterior-sum check and natural frequencies per
> [N]. There is no randomness, so no seed is needed. Separate
> results, interpretation and assumptions; no causal language;
> no outside figures. Follow the five-clause prompt contract.


---

## topics/W05/T5_9/prompts/screening_predictive_values_prompts.md

# Topic 5.9 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> The test is 90% sensitive, so what is the chance a positive is real?
> Analyse my data.

It names no file, no specificity, no prevalence and no population size, so
the tool must guess — and the guess it reaches for is usually the
sensitivity itself, which swaps the conditional.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching scenarios about
> screening and flagging. The file `screening_scenarios_synthetic.csv` has
> 4 rows and 5 columns: `scenario` (text label), `sensitivity` (proportion,
> 0-1), `specificity` (proportion, 0-1), `prevalence` (proportion, 0-1,
> not a percentage) and `n_total` (count of people or transactions). There
> are no missing values and no missing-value code; check and report that.
> My question is: for each scenario, how many true positives, false
> negatives, false positives and true negatives are there, and what
> fraction of positive results are genuine? Please write R code (base R)
> and Python code (pandas, numpy) that: (1) prints the number of rows and
> the missing-cell count first; (2) builds the four natural-frequency
> counts TP, FN, FP, TN before any predictive value; (3) computes
> PPV = TP/(TP+FP), NPV = TN/(TN+FN) and false positives per true
> positive; (4) checks that the four counts sum to `n_total` and that, for
> the same test, PPV is higher at 10% prevalence than at 1%. There is no
> randomness, so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections. Do not report a
> single "accuracy" number, do not quote sensitivity as the probability
> that a positive is genuine, and use no causal language. Follow the
> five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default does —
   especially how missing values are read in R `read.csv` versus pandas
   `read_csv`, and why prevalence must be a proportion, not a percentage."
3. Check assumptions: "What must be true for the same sensitivity and
   specificity to apply in a new population? What else should I report
   besides PPV?"
4. Cross-check: "Plot PPV against prevalence from 0.001 to 0.20 for the screening test,
   marking the 1% and 10% scenarios, in both R and Python so I can
   cross-check." (The curve in this topic is that figure, redrawn in TikZ
   from the CSV the Python code writes.)

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; `sensitivity`, `specificity` and `prevalence` are proportions
> (0-1, not percentages) and `n_total` is a count; missing values are
> [none / coded as ...]. My question is: what fraction of positive results
> are genuine? Please write R (base R) and Python (pandas, numpy) code
> that prints rows and missing counts first, builds TP, FN, FP, TN as
> natural frequencies, then computes PPV = TP/(TP+FP), NPV = TN/(TN+FN)
> and false positives per true positive, and checks that the counts sum
> to `n_total`. Separate results, interpretation and assumptions; no
> single "accuracy" number; never quote sensitivity as PPV; no causal
> language. Follow the five-clause prompt contract.


---

## topics/W06/T6_1/prompts/discrete_rv_prompts.md

# Topic 6.1 - Prompts (Prompt -> Code -> Result)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

What is the expected value? Analyse my distribution.

It names no file, no variable, no missing-value code and no method, so
the tool must guess, and its guess cannot be checked. Worse, it invites
the unweighted average of the possible values.

## Improved prompt (use this)

I am a non-statistics major analysing synthetic teaching data
about discrete random variables. The file
discrete_distributions_synthetic.csv has 14 rows and 4 columns:
distribution (categorical name), value (numeric possible value
x, with -99 meaning missing), probability (numeric p(x), with
-99 meaning missing) and unit (requests, minutes or HKD). Its
four distributions are requests_per_hour (0 to 4),
journey_extra_minutes (0, 2, 5, 10), insurance_payout_hkd
(0, 1000, 10000) and all_or_nothing_requests (0, 4).
My question is: for each distribution, is the pmf valid, and
what are E(X), Var(X) and SD(X) with units? Also compute
P(requests >= 3), P(1 < requests <= 3),
P(extra minutes >= 5), and E, Var and SD of the profit
50 + 20X for requests.
Please write R code (base R) and Python code (pandas, numpy)
that: (1) prints the number of rows and the missing-code count
first; (2) checks p(x) >= 0 and sum p(x) = 1 for every
distribution before computing anything; (3) computes
E(X) = sum x p(x) and Var(X) = sum x^2 p(x) - E(X)^2 by
weighting with p(x), never by averaging the values unweighted
and never with a sample variance function.
There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate
sections, with no causal language. Follow the five-clause
prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing
what changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially why a sample
variance must not be used on the possible values here, and why
a weighted-mean helper would silently rescale an invalid pmf."
3. Check assumptions and cross-check: "Does each pmf sum to 1,
are the endpoints of P(1 < X <= 3) handled correctly, and is
the standard deviation the number reported in the original
units? Suggest a pmf bar chart with E(X) marked, in both R
and Python so I can cross-check."

## Prompt card (fill in the blanks)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; distribution is [name], value is
[possible value x, unit, missing code], probability is
[p(x), missing code] and unit is [unit]. My question is
[valid pmf? E(X), Var(X), SD(X), tail and interval
probabilities, transformed variable aX + b]. Please write R
(base R) and Python (pandas, numpy) code that prints rows and
missing-code counts first, checks p(x) >= 0 and sum p(x) = 1,
then computes E(X) = sum x p(x) and
Var(X) = sum x^2 p(x) - E(X)^2 by weighting with p(x), never
an unweighted average and never a sample variance. There is
no randomness, so no seed is needed. Separate results,
interpretation and assumptions; no causal language. Follow
the five-clause prompt contract.


---

## topics/W06/T6_2/prompts/binomial_tutorial_prompts.md

# Topic 6.2 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the chance 5 students attend? Analyse my data.

It states neither n nor p, does not say whether "5" means exactly, at most
or at least five, and names no file or missing-value code, so the tool must
guess — and its guess cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data about
> attendance at an optional tutorial. The file
> `tutorial_attendance_synthetic.csv` has 12 rows and 2 columns:
> `student_id` (integer) and `attended` (integer indicator: 1 = attended,
> 0 = did not attend, -9 = missing; unit: students). Assume the model
> X ~ Bin(12, 0.4), where p = 0.4 is an assumed value, not estimated from
> the file. My questions are: what are P(X=5), P(X<=3), P(X>=5), the 90th
> percentile, and the mean, variance and standard deviation? Please write
> R code (base R: dbinom, pbinom, qbinom) and Python code
> (scipy.stats.binom) that: (1) prints the number of rows and the missing
> count first; (2) computes each quantity, naming which function gives a
> single probability and which gives a cumulative probability; (3) checks
> the binomial assumptions — fixed n, two outcomes, independence, constant
> p — and states which of these cannot be verified from the file. There is
> no randomness, so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections, with no causal
> language, and do not report the variance as the standard deviation.
> Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. "Explain each line, and tell me what every default argument does —
   especially whether the cumulative probability includes its endpoint, and
   why the survival function takes 4 rather than 5."
3. "The students are friends who may decide together whether to attend.
   Which binomial condition does that threaten, and what would happen to
   the spread?"
4. "Recompute P(X=5) by hand from the probability mass function and compare
   it with the function output."

## Method-transfer exercise (answer in self-study build)

Modify the improved prompt for 15 library study-room bookings, each used
independently with assumed probability 0.6 (X ~ Bin(15, 0.6)): ask for
P(X>=12), the mean and the standard deviation in R and Python, explain one
default/assumption difference, and finish with a one-sentence C.R.O.S.S.
audit. Expected: P(X>=12) ≈ 0.0905 via `1 - pbinom(11, 15, 0.6)` /
`binom.sf(11, 15, 0.6)`; mean 9; SD ≈ 1.897.

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context] data [synthetic]. The
> file [file] has [n] rows; [indicator] is [1 = success, 0 = failure,
> missing code, unit]. Assume X ~ Bin([n], [p]) with p [assumed / estimated
> — say which]. My questions are P(X=[k]), P(X<=[k]), P(X>=[k]), the [q]th
> percentile, and the mean, variance and standard deviation. Please write R
> (base R: dbinom, pbinom, qbinom) and Python (scipy.stats.binom) code that
> prints rows and missing counts first, names single versus cumulative
> functions, and checks fixed n, two outcomes, independence and constant p,
> stating what the file cannot verify. No randomness, so no seed is needed.
> Separate results, interpretation and assumptions; no causal language;
> never report the variance as the standard deviation. Follow the
> five-clause prompt contract.


---

## topics/W06/T6_3/prompts/poisson_clinic_prompts.md

# Topic 6.3 prompts: Poisson counts and rare events

Use Copilot with your CUHK account. Synthetic or approved open data only.
Paste the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) before the improved prompt.

## Weak prompt (do not use)

> Are the clinic calls Poisson? What is the chance of 6 or more? Analyse my data.

It names no file, no variable, no missing-value code, no window and no tail
definition, so the tool must guess — and the commonest guess to get wrong is
whether P(X >= 6) subtracts P(X <= 5) or P(X <= 6).

## Improved prompt

> I am a non-statistics major analysing synthetic teaching data about clinic
> switchboard calls. The file `clinic_hourly_synthetic.csv` has 63 rows and 2
> columns: `hour_id` (integer) and `calls` (count of calls in one hour,
> integer, -99 = missing). My questions: is a Poisson model defensible for
> these hourly counts, what is lambda-hat, and under Poisson(lambda-hat) what
> are P(X=0), P(X<=2), P(X>=6), the half-hour P(X=0) with lambda rescaled for
> the shorter window, and the 95% quantile? Write R code (base R:
> dpois/ppois/qpois) and Python code (pandas, numpy, scipy.stats.poisson)
> that: (1) prints rows, missing count and valid n first; (2) reports mean,
> variance and variance/mean, and the Fisher dispersion statistic
> (n-1)s^2/mean with its chi-square-approximation upper-tail p-value, naming
> the method; (3) computes the probabilities above, stating exactly which
> endpoint each cumulative function includes. There is no randomness in this
> calculation, so no seed is needed; say so. Check the constant-rate,
> independence and overdispersion assumptions and say what the code cannot
> check. Separate results, interpretation and assumptions; no causal
> language. Follow the five-clause prompt contract pasted above.

Shipped code: `code/poisson_clinic.R`, `code/poisson_clinic.py`
(AI-generated code, checked by running; R 4.3.3, Python 3.12.3).
Verbatim outputs: `outputs/poisson_clinic_r.txt`,
`outputs/poisson_clinic_python.txt`.

## Follow-up prompts

- Debugging: "Here is the error message I got: [paste it]. Explain what it
  means and give me corrected code, showing what changed." Watch for a mean
  dragged down by -99 codes, or a variance that differs between R and Python
  because of `ddof`.
- Explain the endpoints: "Explain each line, and for every cumulative or
  survival function state exactly which counts are included. Which line
  computes P(X>=6), and what would change if the argument were 6 instead of
  5?"
- Check assumptions: "What would constant rate and independence look like in
  these data, and what can this file not tell you about them? What changes if
  the hours include both rush hours and quiet hours?"
- Plot it: "Draw observed hours against Poisson(lambda-hat) expected hours,
  in both R and Python so I can cross-check."
- Cross-check by hand: "Recompute lambda-hat from the counts, and recompute
  P(X>=6) from the probability mass function by summing P(X=0) to P(X=5) and
  subtracting from 1. Do they match the code output to four decimals?"

## Method-transfer exercise

Modify the improved prompt for `data/transfer_printer_synthetic.csv`
(printer jams per day, 40 days, no missing-value code), run the generated
code in both R and Python, report n, mean, variance, variance/mean,
P(X=0) and P(X>=3) under Poisson(lambda-hat), name one default or endpoint
difference between the languages, and finish with a one-sentence C.R.O.S.S.
audit. (Answer in the self-study build.)

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [N]
> rows; [count variable] is a count per [window: hour/day/area] with
> [missing code] meaning missing. My questions are: is a Poisson model
> defensible, what is lambda-hat per [window], and what are P(X=[k]),
> P(X<=[k]) and P(X>=[k]), with lambda rescaled if the window changes?
> Please write R (base R: dpois/ppois/qpois) and Python (pandas, numpy,
> scipy.stats.poisson) code that prints rows, missing count and valid n
> first, then mean, variance, variance/mean and the named Fisher dispersion
> test (chi-square approximation), and states exactly which endpoint each
> cumulative/survival function includes. If the task involves randomness,
> set seed [seed]; otherwise state that no seed is needed. Check constant
> rate, independence and overdispersion, and say what the code cannot check.
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.


---

## topics/W06/T6_4/prompts/continuous_models_prompts.md

# Topic 6.4 — Prompts (Prompt → Code → Result)

Synthetic teaching inputs only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the probability of waiting 2 minutes? Analyse my data.

It names no model, no rate or scale, no file and no event (exactly 2, at
most 2, or more than 2?), so the tool must guess — and its guess cannot be
checked. Worse, it invites the density trap: reading f(2) as a probability.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching inputs about
> waiting times. The file `wait_models_synthetic.csv` has 2 rows and
> 6 columns: `model` (label: W, T), `distribution` (uniform or
> exponential), `lower_min`, `upper_min`, `rate_per_min` and `mean_min`
> (all numeric, minutes or per minute, with -99 meaning not applicable).
> Model W is Uniform(0, 6) minutes; model T is exponential with rate
> 0.30 per minute, so its mean is 10/3, about 3.33 minutes. My question is: what are
> P(1<W<2.5), P(W<=5), P(T<=2), P(T>6), the two medians, the densities
> f_W(3) and f_T(2) labelled per minute, and the memoryless check
> P(T>8|T>5) versus P(T>3)? Please write R code (base R: dunif, punif,
> qunif, dexp, pexp, qexp) and Python code (numpy, pandas, scipy.stats
> uniform and expon) that: (1) prints the number of rows and the missing
> (-99) count in each column first; (2) computes those exact values,
> stating rate and scale separately; (3) checks the exponential
> fingerprint (mean = SD) and the memoryless equality; (4) simulates
> both models with seed 6404 and B = 200000 replications because
> randomness is used, and reports the Monte Carlo standard error.
> Present computed results, interpretation and assumptions in separate
> sections, with no causal language and no claim about any real service.
> Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed."
2. "Explain each line of this code, and tell me what every default
   argument does — especially `rate` in R `pexp`, `scale` in scipy
   `expon`, and `loc`/`scale` in scipy `uniform`."
3. "Check the assumptions: what would the remaining-wait data have to
   look like for the memoryless exponential model to be wrong, and what
   else should I report if it is?"
4. "Redraw both densities with the shaded areas P(1<W<2.5) and P(T>6)
   marked, in both R and Python so I can cross-check the areas."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has
> [n] rows; [model] is [distribution, parameters with units, missing
> code]. My question is [event probabilities / medians / density values
> with units / memoryless check]. Please write R (base R d/p/q functions)
> and Python (numpy, pandas, scipy.stats) code that prints n and missing
> counts first, states rate and scale separately, computes the exact
> values, checks [fingerprint / memoryless / area = 1], and simulates
> with seed [seed] and B = [replications] if randomness is used.
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.


---

## topics/W06/T6_5/prompts/normal_calculations_prompts.md

# Topic 6.5 The normal distribution - prompts and prompt card (source)

Source file only; students copy the prompts from the slides (Part B and
the Copy-Ready Prompts appendix). Paste the five-clause prompt contract
(Spec. v3.5 section 3.3, shown on the "Prompting Skill: Contract First"
slides) into Copilot (CUHK account) first, word for word, then append the
improved prompt. Synthetic or approved open data only.

Code: code/normal_calculations.R, code/normal_calculations.py
(AI-generated code, checked by running; R 4.3.3, Python 3.12.3 /
scipy 1.11.4 / numpy 1.26.4). Verbatim outputs:
outputs/normal_calculations_r.txt, outputs/normal_calculations_python.txt.
Data: data/exam_scores_synthetic.csv (13 rows, -99 = missing).

## Weak prompt (prompts/weak_prompt.txt)

What is the probability of scoring over 78? Analyse my data.

## Improved prompt (prompts/improved_prompt.txt)

I am a non-statistics major analysing synthetic teaching data
about exam scores. The file exam_scores_synthetic.csv has 13
rows and 2 columns: student_id (integer) and score_marks
(numeric, marks, with -99 meaning missing).
My questions are: (1) under the model X ~ N(65, 8^2) marks,
what are P(X > 78) (upper tail), P(57 < X < 73), and the
top-10% cutoff (the 90th percentile, in marks)? (2) For
Binomial(100, 0.5), what are the exact P(X >= 60) and the
normal approximations with the continuity correction at 59.5
and without it? (3) Do the valid scores look normal on a QQ
plot of standardised scores against Phi^-1((i - 0.5)/n)?
Please write R code (base R: pnorm, qnorm, pbinom) and Python
code (pandas, numpy, scipy.stats norm and binom) that prints
the rows read and the missing count first, then the mean, the
standard deviation and every quantity above, stating the tail
direction beside every probability.
There is no randomness, so no seed is needed; say so. Check
the assumptions: state that the normal probabilities are
statements about the model, and report any bend in the QQ
plot. Present computed results, interpretation and
assumptions in separate sections, with no causal language.
Follow the five-clause prompt contract pasted above.

## Follow-up prompts (prompts/followup_prompts.txt)

Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing
what changed."
Explain the code: "Explain each line, and tell me what every
default argument does - especially lower.tail in R, sf versus
cdf in scipy, and ddof in numpy."
Check assumptions: "The QQ plot bends upwards at the right.
Which of these normal probabilities should I distrust, and
what should I report instead?"
Cross-check: "Plot the shaded upper tail above 78 and the QQ
plot in both R and Python so I can cross-check."

## Prompt card (prompts/prompt_card.txt)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; [var] is [type, unit, missing code].
Under the model N([mu], [sigma]^2) [unit], what are
P(X > [boundary]) (state the tail), P([a] < X < [b]) and the
[q]th percentile in [unit]? [If discrete: for
Binomial([n], [p]), give the exact probability and the normal
approximation with the continuity correction at
[boundary +/- 0.5].]
Please write R (base R: pnorm, qnorm, pbinom) and Python
(pandas, numpy, scipy.stats norm/binom) code that prints n
and missing counts first, states the tail direction beside
every probability, and checks the shape with a QQ plot.
There is no randomness, so no seed is needed; say so.
Separate results, interpretation and assumptions; no causal
language. Follow the five-clause prompt contract.


---

## topics/W06/T6_6/prompts/shuffle_simulation_prompts.md

# Topic 6.6 prompts (synthetic data only, Copilot CUHK account)

## Five-clause contract (paste first, Topic 1.4; revisited in Topic 1.9)

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt

Shuffle the labels and tell me the probability. Use a seed so it is exact.

## Improved prompt

I am a non-statistics major analysing synthetic teaching data only, with no claim about any real employer. The file `T6_6_hk_shuffle_synthetic.csv` has 48 rows and 3 columns: `file_id` (text ID), `sex_label` (categorical: male/female, 24 each) and `shortlisted` (0/1, 35 ones); there are no missing-value codes. My question: if the shortlisted labels were shuffled at random and 24 dealt to the male-labelled stack, how often would at least 21 of them be shortlisted? Please write R code (base R) and Python code (numpy) that: (1) prints rows, columns, missing count and the number shortlisted first; (2) uses seed 6606 and B = 10000 replications, both fixed in advance — do not change either after seeing results; (3) defines a hit as X >= 21 where X is the number shortlisted in the male-labelled stack, and reports hits, phat = hits/B, the Monte Carlo SE = sqrt(phat(1-phat)/B), and phat +/- 1.96 SE; (4) checks that each shuffle is a permutation without replacement and that the labels are exchangeable under the null model. Present computed results, interpretation and assumptions in separate sections, with no causal language and no claim about real employers. Follow the five-clause prompt contract pasted above.

## Follow-ups

- Debugging: Here is the error message I got: [paste it]. Explain what it means and give corrected code, showing what changed; rerun and show n and missing counts again.
- Explain each line, naming every default: what does `sample(y)` do by default in R, and what would `rng.choice(y, 24)` do by default in numpy?
- Check assumptions: is the permutation without replacement, are the labels exchangeable, and is B large enough for a tail near 0.025? Suggest a larger B from a target Monte Carlo SE if not.
- Cross-check: run the same specification in the other language with the same seed and B, and explain why the two phat values should agree only within a few Monte Carlo SEs, not digit for digit.

## Prompt card

I am a non-statistics major analysing [synthetic/approved open] data in [file] with [n] rows; [variables, types, missing codes]. My question is [tail event under shuffling]. Please write R (base R) and Python (numpy) code that prints n and missing counts first, then runs a simulation with seed [seed] and B = [B] replications, both fixed in advance and never changed after seeing results, defines the estimator [hit definition, phat = hits/B] and reports hits, phat, Monte Carlo SE = sqrt(phat(1-phat)/B) and phat +/- 1.96 SE, and checks [permutation without replacement / exchangeability / B against a target SE]. Separate results, interpretation and assumptions; no causal language. [Paste the five-clause contract.]


---

## topics/W06/T6_7/prompts/prompts.md

# Topic 6.7 prompts (Copilot, CUHK account; synthetic parameters only)

Five-clause prompt contract (Topic 1.4; revisited in Topic 1.9): include it, or point to Topic 1.9,
in every prompt below. Data files: `data/lab_parameters_synthetic.csv`
(1 row: scenario, n_items=1000, p_event=0.001, threshold=4,
replications_B=100000, seed=6707; no missing codes) and
`data/simulated_summary_synthetic.csv` (1 row: seed, replications_B,
hits=1851, phat, mc_se, mean_events; no missing codes).

## 1. Writing the seeded simulation (6.7.1)
I am a non-statistics major running a simulation lab on synthetic
parameters. The file `lab_parameters_synthetic.csv` has 1 row and
variables `scenario` (label), `n_items` (=1000 items per batch),
`p_event` (=0.001 per item), `threshold` (=4 events),
`replications_B` (=100000 batches) and `seed` (=6707); there are no
missing-value codes. Question: estimate P(X>=4) for
X ~ Binomial(1000, 0.001) by simulation. Please write R code (base R) and
Python code (numpy, pandas) that first print the rows, missing cells and
parameters, set the seed before simulating, draw one replication per
batch, and print the hits, phat, the Monte Carlo standard error
sqrt(phat(1-phat)/B), the mean events per batch and an approximate 95%
interval. Check and state the assumptions (independence, constant p).
Give results, interpretation and assumptions separately, with no causal
language and no invented threshold. State whether you executed the code.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Simulate the rare-event risk and tell me if it is safe."
Improved: the prompt above (files, variables, units, seed, B, checks,
separate interpretation, no invented threshold).

Follow-ups: (a) paste the exact error message and ask for a fix with an
explanation; (b) "What changes if items within a batch are positively
dependent? Which line encodes independence?"; (c) "Write the same
simulation in the other language with the same seed and B, and explain
why the hits differ."

## 2. Comparing with the exact answer (6.7.2)
I am a non-statistics major checking a synthetic simulation. The file
`lab_parameters_synthetic.csv` has 1 row (n=1000 items, p=0.001 per item,
threshold 4, B=100000, seed 6707, no missing codes) and
`simulated_summary_synthetic.csv` has 1 row (seed, replications_B,
hits=1851, phat, mc_se, mean_events; no missing codes). Question: how
well does phat agree with the exact P(X>=4)? Please write R code (base R)
and Python code (pandas, scipy) that first print rows and missing cells
for both files, then compute the exact binomial tail, the
Poisson(lambda=np) approximation and its error, the discrepancy in Monte
Carlo standard error units, and the B needed for 5% and 2% relative
standard error. There is no randomness in this comparison, so no seed is
needed. Give results, interpretation and assumptions separately, keep
approximation error and Monte Carlo error distinct, and use no causal
language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Is my simulation close enough to theory?"
Follow-ups: (a) "Explain why sf(k-1) / pbinom(k-1, lower.tail=FALSE)
encodes >=k"; (b) "How large must B be for 1% relative SE?"; (c) "Repeat
the comparison for the R run's 1906 hits and judge it in SE units."

## Prompt card (Topic 6.7)
I am a non-statistics major analysing [synthetic/open] parameters in
[file], with [1] row; [n_items] is [items per batch], [p_event] is
[probability per item], [threshold] is [event count], missing codes are
[codes/none]. My question is [estimate P(X>=k) by simulation / compare
with the exact value]. Please write R code (base R) and Python code
(numpy, pandas[, scipy]) that first prints rows, missing cells and
parameters, sets seed [seed] and B [replications] before simulating (or,
for an exact comparison with no randomness, states that no seed is
needed), prints hits, phat, Monte Carlo SE and the exact tail, and
states the tail convention (>=k through k-1). Give results,
interpretation and assumptions separately, keep approximation and Monte
Carlo error distinct, with no causal language and no invented threshold
unless the design supports it. The five-clause prompt contract (Topic
1.9) applies.


---

## topics/W06/T6_8/prompts/prompts_6_8.md

# Topic 6.8 prompts (debrief only — practice and post-check are AI-free)

## Weak prompt
"Check my Block B answers and tell me the right values."
(No inputs, no code, no event definitions: any returned number is
uncheckable, and a reversed conditional or wrong tail looks identical
to a correct answer.)

## Improved prompt (paste after the five-clause contract from Topic 1.4 (revisited in Topic 1.9))
I am a non-statistics major checking my own hand-worked answers after
the timer has stopped, using synthetic teaching inputs only. The file
`data/helpdesk_format_synthetic.csv` has 2 rows (one per format,
2000 messages in total); `format` is text (plain_text/html), `spam`,
`not_spam` and `total` are counts of messages, and there are no
missing-value codes. The remaining inputs are stated here and nowhere
else: prevalence 0.01, sensitivity 0.90, specificity 0.95;
Binomial(20, 0.3); Poisson rate 3 per hour; Normal(70, 10^2);
exponential mean 6 hours; Monte Carlo phat = 0.04 with B = 2500.
Please write R code (base R) and Python code (standard library only)
that first prints the row count, the message total and the missing
counts, then recomputes P(condition|positive), P(X=6), P(X>=6),
P(X>85) and the 90th percentile, P(T>10), the Monte Carlo standard
error, and P(spam|format) for each row, printing four decimals (five
for the standard error). There is no randomness in this recomputation,
so no seed is needed; do not rerun any simulation. State the model
assumptions behind each quantity, report computed results,
interpretation and assumptions in separate sections, use no causal
language, and do not change any input. I paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) with this prompt.

## Follow-up prompts
1. "Recompute Item 1 as natural frequencies per 10,000 people and show
   the counts." (Output change: 90/(90+495) = 0.1538 appears.)
2. "What changes if the event is P(X>6) instead of P(X>=6) for
   Poisson(3)? Show both lines of code." (Output change: 0.0335
   replaces 0.0839; the k=6 term is the difference.)
3. "Repeat Item 1 with prevalence 0.10, changing nothing else, and
   explain in one sentence why the answer moves." (Output change:
   0.6667; the base rate, not the test, moved.)

## Prompt card
After the timer only: I am checking hand-worked answers with synthetic
inputs in [file] ([rows] rows, [total] messages; [variables, types,
units]; missing codes [none/codes]) plus the printed inputs [list].
Paste the five-clause contract, then ask for R (base R) and Python
(standard library) code that prints n and missing counts first,
recomputes each stated quantity to four decimals, names every default
(cumulative vs point probability, tail direction), states assumptions
separately from results and interpretation, uses no causal language,
and reports no value it did not execute. No randomness, so no seed,
unless a simulation is rerun — then fix and report the seed and B.
Compare inputs, event, conditioning, then arithmetic; log each miss as
model, conditioning, arithmetic or scope.

## Method-transfer exercise prompt (new dataset)
Same prompt with the file replaced by the new synthetic counts
(plain text: 72 spam of 480; HTML: 88 spam of 1100), n and totals
updated, everything else unchanged; run in both languages and audit.


---

## topics/W07/T7_1/prompts/prompts.md

# Topic 7.1 prompts (Copilot, CUHK account; synthetic data only)

**Assessment integrity:** use these prompts only in the post-submission
debrief, never while attempting the ten pre-check items.

## Weak prompt (do not use)

"Summarise this file and tell me the standard error."

This does not say what one row represents, so the tool may treat 1,000
sample means as 1,000 students; it names no variables, units, missing-value
rule, packages or output checks, and it invites a causal or real-population
claim the synthetic file cannot support.

## Improved prompt (used in the debrief)

I am a non-statistics major checking a simulation after submitting a
pre-check. Use Copilot on my CUHK account and only the attached synthetic
file `T7_1_synthetic_sample_means.csv`. It has 1,000 rows and variables
`sample_id` (identifier), `n_per_sample` (students per sample, always 25)
and `sample_mean_min` (mean commute time in minutes); there are no
missing-value codes. Each row is the mean of 25 synthetic commute times,
not one student. Question: do the centre and spread of these 1,000 sample
means match the theoretical centre 45 minutes and standard error
4 minutes? Please write R code (base R only) and Python code (pandas and
numpy) that first print the number of rows, the missing count and the
unique values of `n_per_sample`, then print the mean, standard deviation
(stating the denominator / ddof), median and quartiles (stating the
quantile definition), and the differences from 45 and 4. State the
assumptions (rows are independent sample means from the stated synthetic
population) and check the row count and `n_per_sample` before interpreting.
There is no randomness in summarising this fixed file, so no seed is
needed. Give computed results, interpretation and assumptions in separate
sections, with no causal language and no claim about real CUHK students.
The five-clause prompt contract below applies.

## Five-clause prompt contract (Topic 1.4; revisited in Topic 1.9, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.

## Follow-up prompts

- Debug: "Here is the exact error message: [paste]. Explain what caused it,
  fix the code, and show what changed in the output."
- Explain a default: "Why do pandas `std()` and numpy `std()` differ on
  this file? Recompute both with the denominator stated explicitly."
- Assumptions / plot: "Plot a histogram of `sample_mean_min` with the
  theoretical centre 45 and standard error 4 marked, and say what shape
  would make you doubt that each row is a mean of 25."
- Cross-check: "Write the same summary in the other language so I can
  cross-check every number, and list any default that differs."

## Method-transfer prompt (exercise)

Adapt the improved prompt to `transfer_sample_means_synthetic.csv`
(800 rows; each row is the mean of 36 synthetic library-visit durations in
minutes; theoretical centre 30 minutes, standard error 2 minutes), run the
R and Python code, explain any default or assumption difference, and end
with a one-sentence C.R.O.S.S. audit.

## Prompt card

I am a non-statistics major checking [synthetic/open] data in [file], with
[rows] rows; [variable] is [type/unit], and one row represents [unit of
observation]; missing codes are [codes/none]. My question is [question,
with theoretical comparison values]. Please write R code ([packages]) and
Python code ([packages]) that first print rows, missing counts and group
sizes, then compute [summaries] stating every default (sd denominator /
ddof, quantile definition), check [assumptions], and set a seed only if
simulation is used (otherwise state that no seed is needed). Give computed
results, interpretation and assumptions separately, with no causal language
unless the design supports it and no claim beyond the rows. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies.


---

## topics/W07/T7_10/prompts/prompts.md

# Topic 7.10 prompts (synthetic data only, Copilot CUHK account)

## Weak prompt
How many people do I need for a survey?

## Improved prompt
I am a non-statistics major planning a survey (synthetic data) on my CUHK
Copilot account; synthetic or approved open data only. The file
`data/planning_inputs_synthetic.csv (scoped: T7_10/planning_inputs_synthetic.csv)` has 4 rows and variables `plan`,
`estimand`, `planning_value` (sigma in minutes for a mean, p for a
proportion), `E` (target margin, same units), `conf_level` and
`response_rate`; no missing-value codes. Question: plan n at 95% confidence
(z* = 1.96) for (1) mean commute, sigma = 12, E = 2; (2) proportion,
E = 0.03, conservative p = 0.5 and pilot p = 0.30; then invitations at 70%
response and dropout inflation at 85% retention. Please write R code (base R)
and Python code (pandas, scipy) that first print rows and missing cells,
show each raw value, round up with ceiling (never to nearest), check the
margin achieved at n - 1, iterate a t critical value for the small mean
(sigma = 4, E = 2), and name every method and default. There is no
randomness, so no seed is needed. Give results, interpretation and
assumptions separately, with no causal language. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.

## Follow-ups
- Debugging: Here is the error message [paste it]. Explain the cause and fix
  only that line, then rerun and show rows/missing again.
- Assumptions: Recompute with sigma = 15 and with p at the pilot-interval
  end nearer 1/2; show how n changes.
- Cross-check: Write the same plan in the other language and diff the raw
  values; explain any default difference (rounding, z vs t, power function).

## Method-transfer prompt (exercise)
Same improved prompt with the shuttle inputs in
`data/transfer_inputs_synthetic.csv`: proportion, E = 0.04, pilot p = 0.65
and conservative p = 0.50, 95% confidence, 75% response rate; run both
languages, explain ceiling vs rounding and pilot vs conservative p, and
finish with a one-sentence C.R.O.S.S. audit.

## Prompt card
I am a non-statistics major planning a [synthetic/open] study in [file],
with [rows] planning inputs; [sigma or p] is the planning value in [units],
E is the target margin, confidence is [level], response/retention rate is
[rate], missing codes are [codes/none]. Please write R code (base R) and
Python code (pandas, scipy) that first prints rows and missing cells, shows
each raw n, rounds up with ceiling, checks the margin at n - 1, iterates t
for a small mean, compares conservative p = 1/2 with any pilot p, and
inflates by dividing by the response/retention rate. State whether a seed
is needed (only if randomness is used), name every method and default, and
give results, interpretation and assumptions separately, with no causal
language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.


---

## topics/W07/T7_2/prompts/sampling_distribution_prompts.md

# Topic 7.2 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Simulate some sample means and tell me the standard error. Analyse my data.

It names no file, no variable, no population and no seed, so the tool must
guess and its guess cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data about student
> commutes. The file `commute_sample_synthetic.csv` has 60 rows and 3 columns:
> `student_id` (integer), `commute_min` (numeric, minutes, with -99 meaning
> missing) and `transport_mode` (categorical: MTR, bus, minibus, walk). My
> questions are: what are the sample mean and the estimated standard error of
> the mean in this file, and does a simulation agree with the theory
> SE(xbar) = sigma/sqrt(n)? Please write R code (base R) and Python code
> (pandas, numpy) that: (1) prints the number of rows and the missing count
> first; (2) computes xbar, s and estimated SE = s/sqrt(n) from the valid
> rows; (3) simulates B = 10,000 samples of size n = 25 from a gamma
> population with mu = 45 and sigma = 20 minutes, using seed 7202 because the
> simulation is random, and reports the mean and standard deviation of the
> 10,000 sample means beside the theory values 45 and 20/sqrt(25);
> (4) tabulates SE = 20/sqrt(n) at n = 25, 100, 400 and SE(phat) at
> p = 0.16, n = 800; and (5) states the assumptions it is making, especially
> random sampling and independence. Present computed results, interpretation
> and assumptions in separate sections, with no causal language. Follow the
> five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "The standard deviation of my sample means came out near 20,
   not 4. Here is my code: [paste it]. Explain what went wrong and give me
   corrected code, showing what changed."
2. "Explain each line of this code, and tell me what every default argument
   does — especially `ddof` in Python and the n-1 in R's `sd()`."
3. "What design assumptions does estimated SE = s/sqrt(n) need here, and what
   would clustering do to the true standard error?"
4. "Recompute the standard error in Excel as
   `=STDEV.S(range)/SQRT(COUNT(range))` and compare it with R and Python."

## Method-transfer exercise

Modify the improved prompt for `library_wait_synthetic.csv` (48 rows;
`seat_search_min` numeric, minutes, -99 = missing). Run both languages;
report rows, missing count, valid n, xbar, s and estimated SE; project the
standard error at four times the valid n; explain one default or assumption
difference; finish with a one-sentence C.R.O.S.S. audit. (Answer in the
self-study build.)

## Prompt card (fill in the blanks)

> I am a [role] analysing [context]. The file [file] (synthetic data) has [n]
> rows; [var] is [type, unit, missing code]. My questions are [xbar and
> estimated SE = s/sqrt(n) in this file / does simulation match
> sigma/sqrt(n)?]. Please write R (base R) and Python (pandas, numpy) code
> that prints rows and missing counts first, computes xbar, s (state the n-1
> convention) and the estimated standard error, simulates B = [repeats]
> samples of size n = [size] from [population, mu, sigma] with seed [seed]
> because the simulation is random, reports the mean and standard deviation
> of the sample means beside the theory values, and states its design
> assumptions. Separate results, interpretation and assumptions; no causal
> language unless the design supports it. Follow the five-clause prompt
> contract.


---

## topics/W07/T7_3/prompts/clt_simulation_prompts.md

# Topic 7.3 — Prompts (Prompt → Code → Result)

Synthetic teaching model only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> n is more than 30, so use the CLT and tell me the probability.

It names no file, no model, no threshold and no check, and it assumes
the very thing that needs auditing — that n alone makes the normal
approximation accurate enough for the probability requested.

## Improved prompt (use this)

> I am a non-statistics major analysing a synthetic teaching model of
> help-desk service times. The file `clt_scenarios_synthetic.csv` has
> 3 rows and 5 columns: `scenario_id` (label A/B/C), `n` (sample size:
> 5, 30, 100), `mu_min` and `sigma_min` (population mean and SD, minutes,
> both 10) and `replicates` (B = 20,000 simulated samples); there are no
> missing-value codes. Individual service times are exponential with
> mean mu, so the exact distribution of the sample mean is gamma. My
> question is: how do the centre, spread, skewness and tails of the
> sample mean compare with the central limit theorem approximation at
> each n? Please write R code (base R) and Python code (numpy, pandas,
> scipy) that: (1) prints the number of rows and missing cells first;
> (2) sets seed 7303, because the simulation uses randomness; (3)
> simulates B sample means at each n and prints the simulated mean, SD
> and moment skewness beside the theory values mu, sigma/sqrt(n) and
> 2/sqrt(n); (4) prints simulated, exact gamma and CLT normal values of
> P(xbar > 12), P(xbar > 15) and the 99th percentile; (5) checks the
> assumptions (independence, finite variance, skewness) before
> interpreting. Present computed results, interpretation and assumptions
> in separate sections, with no causal language. Follow the five-clause
> prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed — and check
   whether I confused R `rexp(rate = 1/mu)` with Python
   `rng.exponential(scale = mu)`."
2. "Explain each line of this code, and tell me what every default
   argument does — especially `sd` in R versus `numpy.std(ddof=...)`,
   the skewness definition, and the quantile definition."
3. "Check the assumptions: is the CLT approximation accurate enough for
   the far tail at n = 30? Suggest what else I should report, and
   quantify the Monte Carlo error of the simulated tail probability."
4. "Produce a publication-quality plot of the exact densities of xbar
   for n = 1, 5, 30 with the CLT curve at n = 30, in both R and Python
   so I can cross-check." (In the slides this figure is redrawn in TikZ
   from the same numbers.)
5. "Increase B and show how the simulated P(xbar > 15) at n = 30 moves
   towards the exact value; state the Monte Carlo standard error."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context/model]. The file [file]
> has [rows] rows; [n] is the sample size, [mu] and [sigma] are the
> population mean and SD in [units], and [B] is the number of simulated
> samples; missing codes are [codes/none]. My question is how the
> centre, spread, skewness and tails of the sample mean compare with
> the CLT approximation. Please write R (base R) and Python (numpy,
> pandas, scipy) code that prints rows and missing cells first, sets a
> seed because simulation uses randomness, simulates B sample means,
> compares simulated mean/SD/skewness with mu, sigma/sqrt(n) and
> gamma1/sqrt(n), and compares simulated, exact (if available) and CLT
> tail probabilities and quantiles. Check independence, finite variance
> and skewness first. Separate results, interpretation and assumptions;
> no causal language. Follow the five-clause prompt contract.

## Method-transfer prompt (ferry waiting times)

> I am a non-statistics major analysing a synthetic teaching model of
> ferry waiting times. The file `transfer_ferry_synthetic.csv (scoped: T7_3/transfer_ferry_synthetic.csv)` has 1 row
> and 6 columns: `scenario_id` (label T), `n` (sample size 40), `mu_min`
> and `sigma_min` (population mean and SD, minutes, both 6),
> `threshold_min` (9 minutes) and `replicates` (B = 20,000 simulated
> samples); there are no missing-value codes. Individual waiting times
> are exponential with mean mu, so the exact distribution of the sample
> mean xbar is gamma. My question is: how do the centre, spread,
> skewness and upper tail of xbar compare with the central limit theorem
> approximation? Please write R code (base R) and Python code (numpy,
> pandas, scipy) that: (1) prints the number of rows and missing cells
> first; (2) sets a seed, because the simulation uses randomness, and
> states the seed; (3) simulates B sample means and prints the simulated
> mean, SD and moment skewness beside the theory values mu, sigma/sqrt(n)
> and 2/sqrt(n); (4) prints simulated, exact gamma and CLT normal values
> of P(xbar > 9); (5) checks the assumptions (independence, finite
> variance, skewness) before interpreting, and names one default that
> differs between R and Python. Present computed results, interpretation
> and assumptions in separate sections, with no causal language, and
> finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause
> prompt contract pasted above.


---

## topics/W07/T7_4/prompts/critical_values_prompts.md

# Topic 7.4 prompts (synthetic data only, Copilot CUHK account)

Source file only; students copy the plain-text listings from the slides
and the copy-ready prompts appendix at the end of the deck.

## Five-clause contract

Use only the attached file. Before any analysis, report the rows and columns
you read and the missing values in each column.
Show the code or formula for every number. If you did not execute code, say
so.
Separate computed results, interpretation and assumptions.
Do not use causal language unless the design assigned the treatment. Do not
introduce thresholds, sources or figures that are not in the file or this
prompt.
End with three checks a human should perform before trusting this output.

## Weak prompt

Is the peak wait significantly longer than 4 minutes? Analyse my data.

## Improved prompt

I am a non-statistics major analysing synthetic teaching data about MTR
waiting times at University station. The file waits_synthetic.csv has 32
rows and 2 columns: period (categorical: peak, off_peak) and wait_min
(numeric, minutes, no missing-value codes; report any missing values you
find). My questions are: (a) is the peak mean wait compatible with a
reference of 4.0 minutes at the two-sided 5% level; (b) what is a 95%
interval for the peak standard deviation sigma; and (c) is the peak variance
larger than the off-peak variance, assessed two-sidedly because the
direction was not fixed in advance? Please write R code (base R) and Python
code (pandas, numpy, scipy) that: (1) prints the number of rows and the
missing count first; (2) uses 15 degrees of freedom for the t and chi-square
distributions and (15, 15) degrees of freedom for the F distribution, with
quantiles stated by the cumulative convention; (3) reports the t statistic,
the t critical value at cumulative probability 0.975, the two-sided p-value
and the 95% interval for the mean; the chi-square quantiles at cumulative
probabilities 0.025 and 0.975 and the 95% interval for sigma; and the F
statistic, the F critical value at cumulative probability 0.975 and the two-sided p-value; (4) checks the assumptions (normality, independence, skew of
waiting times). There is no randomness, so no seed is needed; say so. Do not
use the normal value 1.96, and do not report any one-sided p-value as the
answer. Present computed results, interpretation and assumptions in separate
sections, with no causal language. Follow the five-clause prompt contract
pasted above.

## Follow-ups

Debugging: "Here is the error message I got: [paste it]. Explain what it
means and give me corrected code, showing what changed."
Explain the code: "Explain each line of this code, and tell me what every
default argument does - especially lower.tail in R, sf versus cdf in scipy,
and ddof in numpy."
Check assumptions: "Waiting times are right-skewed. Which of the t, chi-
square and F results is most sensitive to that, and what should I report
instead or as well?"
Cross-check: "Redo the same calculation in the other language and compare
every number; explain any difference before changing anything."

## Method-transfer prompt

I am a non-statistics major analysing synthetic teaching data about canteen
queue times. The file transfer_queue_synthetic.csv has 20 rows and 1 column:
queue_min (numeric, minutes, no missing-value codes; report any missing
values you find). My question is: is the mean queue time compatible with a
reference of 5.5 minutes at the two-sided 5% level, and what is a 95%
interval for the mean? Please write R code (base R) and Python code (pandas,
numpy, scipy) that prints the number of rows and the missing count first,
uses 19 degrees of freedom with quantiles stated by the cumulative
convention, reports the t statistic, critical value, two-sided p-value and
interval, and checks normality, independence and skew. There is no
randomness, so no seed is needed; say so. Separate computed results,
interpretation and assumptions, with no causal language. Follow the five-
clause prompt contract pasted above.

## Prompt card

I am a non-statistics major analysing [synthetic/open] data in [file], with
[n] rows; [group] is [categorical levels] and [value] is [numeric, unit,
missing codes]. My question is [mean vs reference / interval for sigma /
variance ratio], assessed [two-sided / one-sided, fixed in advance because
...]. Please write R (base R) and Python (pandas, numpy, scipy) code that
prints n and missing counts first, states the degrees of freedom and the
cumulative quantile convention, reports the statistic, critical value,
p-value and interval for each of the t, chi-square and F distributions as
needed, and checks normality, independence and skew. There is no randomness,
so no seed is needed (or: set seed [..] because simulation is used).
Separate results, interpretation and assumptions; no causal language. [Paste
the five-clause contract.]


---

## topics/W07/T7_5/prompts/prompts.md

# Topic 7.5 prompts (Copilot, CUHK account; synthetic data only)

Five-clause prompt contract (Spec v3.5 §3.3): include it, or point to
Topic 1.9, in every prompt below.

## 1. Commute estimators and their simulation (commute_synthetic.csv (scoped: T7_5/commute_synthetic.csv))
I am a non-statistics major using Copilot on my CUHK account, with
synthetic data only. `commute_synthetic.csv (scoped: T7_5/commute_synthetic.csv)` has 25 rows; `student_id`
is an integer ID and `commute_min` is a numeric one-way commute time in
minutes; a blank cell is the only missing code, and there are none.
Question: estimate the population mean mu and compare the rules Xbar,
the median, shrinkage 0.8*Xbar+8, s2 with divisor n-1 and s2 with
divisor n (estimating sigma^2). Please write R code (base R) and Python
code (numpy, pandas) that first print rows, missing cells and n, state
every divisor argument explicitly, then simulate from
Normal(mu=42, sigma=12) with n=25, B=20000 repetitions and seed 7505
(randomness is used, so the seed matters), reporting simulated bias,
variance and MSE as averages over the B repetitions beside the exact
theory. Check the iid/normal assumptions of the simulation model. Give
results, interpretation and assumptions separately, with no causal
language, and do not call any estimator "best" without naming the
criterion and the mu range. [Five-clause contract applies.]

Weak version: "Simulate point estimators and tell me which is best."
Improved: the prompt above (data dictionary, formulas, model, seed,
named divisors, exact theory, separate interpretation).

Follow-ups: (a) paste the exact error message and ask for a fix with an
explanation; (b) "Repeat with a right-skewed population with the same
mu and sigma; which rankings survive?"; (c) "Write the same analysis in
the other language, with every divisor explicit, so I can cross-check."

Shipped code: code/commute_estimators.R/.py, code/simulate_estimators.R/.py
(actually run: R 4.3.3, Python 3.12.3, numpy 1.26.4, pandas 2.1.4).
Verbatim outputs: outputs/commute-R.txt, outputs/commute-python.txt,
outputs/simulate-R.txt, outputs/simulate-python.txt.

## 2. Method transfer (transfer_synthetic.csv (scoped: T7_5/transfer_synthetic.csv))
Modify prompt 1 for `transfer_synthetic.csv (scoped: T7_5/transfer_synthetic.csv)` (16 rows, `queue_min` in
minutes, no missing codes), shrinkage 0.75*Xbar+2.5 toward a prior guess
of 10 minutes, teaching model sigma=4; run both languages, explain the
R/NumPy divisor-default difference, price exact MSE at mu=11 and mu=16,
and finish with a one-sentence C.R.O.S.S. audit. Answer in the
self-study build (Exercises III).

## Prompt card (Topic 7.5)
I am a non-statistics major analysing [synthetic/open] data in [file],
with [n] rows; [variable] is [type/unit], missing codes are
[codes/none]. My question is to estimate [parameter] and compare the
rules [each estimator as a formula, divisors stated]. Please write R
code (base R) and Python code (numpy, pandas) that first print rows,
missing cells and n, state every divisor/default explicitly, set seed
[value] if anything is simulated (otherwise state that no seed is
needed), report simulated bias, variance and MSE beside exact theory,
and check [assumptions]. Give results, interpretation and assumptions
separately, with no causal language unless the design supports it, and
do not call any estimator "best" without the criterion and the
parameter range. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.


---

## topics/W07/T7_6/prompts/prompts.md

# Topic 7.6 prompts (synthetic data only, Copilot CUHK account)

## Weak prompt
Find the confidence interval for this sleep data and tell me what it means.

## Improved prompt
I am a non-statistics major analysing synthetic sleep data. The file
`data/sleep_synthetic.csv (scoped: T7_6/sleep_synthetic.csv)` has n=28 rows and one variable, `sleep_hours`
(numeric, hours, no missing-value codes). Question: what is a 95%
confidence interval for the mean, and does the procedure really cover at
95%? Please write R code (base R) and Python code (pandas, scipy, numpy)
that first print n, missing count, mean, SD, min and max, then compute a
two-sided one-sample t interval (sigma unknown, df=27; do not use a z
interval or 1.96), also print the wrong z interval for comparison, and run
a coverage simulation (B=10,000, n=28, mu=6.4, sigma=1.0, seed 7628 —
randomness is used, so a seed is needed). Name every method and default.
Give results, interpretation and assumptions separately, with no causal
language and no "95% probability the mean is in the interval" or "95% of
students" wording. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
Use only synthetic or approved open data in Copilot on the CUHK account.

## Follow-ups
- Debugging: Here is the error message [paste it]. Explain the cause and fix only that line, then rerun and show n again.
- Assumptions: Check independence and approximate normality; if they fail, suggest an alternative and rerun, showing n again.
- Cross-check: Write the same analysis in the other language, with df=27 and ddof=1 in both, so I can compare number by number.

## Method-transfer prompt (answer in self-study build)
Same structure with file `data/transfer_wait_synthetic.csv`, n=24,
`wait_minutes` in minutes, df=23, two-sided t interval, counts first,
separate results/interpretation/assumptions, forbidden probability
wording; no randomness in the interval itself, so no seed is needed
unless a coverage simulation is added.

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file],
with [n] rows; [variable] is [type/unit], missing codes are [codes/none].
My question is [interval for a mean / proportion / difference, and does
it cover?]. Please write R code (base R) and Python code (pandas, scipy)
that first print n, missing count and summaries, then compute a
[two-sided t / Wald / Wilson / exact] 95% interval with the method,
degrees of freedom and every default named (state df and ddof
explicitly), check the assumptions, and, if coverage is claimed, verify
it by exact calculation or a seeded simulation (seed only if randomness
is used). Give results, interpretation and assumptions separately, with
no causal language and no "95% probability the parameter is in the
interval" wording. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.


---

## topics/W07/T7_7/prompts/prompts.md

# Topic 7.7 prompts (Copilot, CUHK account; synthetic data only)

Five-clause prompt contract (Topic 1.4; revisited in Topic 1.9): include it, or point to it, in
every prompt below.

## 1. Mercury t interval (fish_mercury_synthetic.csv)
I am a non-statistics major analysing a laboratory sample (synthetic data).
The file `fish_mercury_synthetic.csv` has 20 rows and variables `fillet_id`
(identifier) and `mercury_ppm` (numeric, parts per million, no missing-value
codes). Question: what is a 95% one-sample t interval for the population
mean? Please write R code (base R) and Python code (pandas, scipy) that first
print rows and missing values, then n, mean, sample SD, standard error, the t
critical value and the interval, naming `conf.level` in R and the confidence
level, degrees of freedom, `loc` and `scale` in scipy. Also give the 90%
interval. Separate results, interpretation and assumptions, with no causal
language and no claim about real fish. The five-clause prompt contract
(Topic 1.9) applies. There is no randomness, so no seed is needed.

Weak version: "Give me the confidence interval."
Follow-ups: (a) paste the exact error message and ask for a fix with an
explanation; (b) "Check the skewness and the largest value; if conditions
look poor, say what you would report instead and rerun"; (c) "Write the same
analysis in Python so I can cross-check, stating ddof and the skewness
definition."

## 2. Conditions check (fish_mercury_synthetic.csv)
I am a non-statistics major analysing the same laboratory sample (synthetic
data) in `fish_mercury_synthetic.csv` (20 rows; `mercury_ppm` numeric in ppm,
no missing-value codes). Question: are the conditions for a one-sample t
interval plausible? Please write R code (base R) and Python code (pandas,
scipy) that first print rows and missing values, then the mean, median,
sample SD, range, quartiles, skewness with its exact definition, and the
largest value in SDs above the mean. State what the code cannot check
(independence). Separate results, interpretation and assumptions. The
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies. There is no randomness, so
no seed is needed.

## 3. Robustness simulation (seed 7707)
I am a non-statistics major studying when a nominal 95% one-sample t interval
keeps its coverage. Please write R code (base R) and Python code (numpy,
scipy) that simulate 20,000 samples of sizes n=10 and n=40 from N(0,1),
Exp(1) and LogNormal(0,1), using seed 7707 in each language, and print the
proportion of intervals containing the true mean in each case. State the true
means, the t critical values used, and the Monte Carlo standard error.
Separate results, interpretation and assumptions; make no claim about any
real population. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

## Method-transfer exercise (library_loan_synthetic.csv)
Modify prompt 1 for `library_loan_synthetic.csv` (18 rows, `loan_days` in
days), run both languages, explain one default/assumption difference, and
finish with a one-sentence C.R.O.S.S. audit. Answer in the self-study build.

## Prompt card (Topic 7.7)
I am a non-statistics major analysing [synthetic/open] data in [file], with
[n] rows; [variable] is numeric in [unit], missing codes are [codes/none].
My question is a [level]% one-sample t interval for the population mean.
Please write R code (base R) and Python code (pandas, scipy) that first print
rows and missing values, then n, mean, sample SD (state ddof), standard
error, critical value and interval (state conf.level in R and level, df, loc,
scale in scipy), and check conditions (median, quartiles, skewness with its
definition, largest value; state that independence cannot be checked from the
file). Set a seed only if simulation is used, otherwise state that no seed is
needed. Give results, interpretation and assumptions separately, with no
causal language unless the design supports it. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.


---

## topics/W07/T7_8/prompts/prompts.md

# Topic 7.8 prompts (source only; students copy from the slides)

## Wald prompt (7.8.1)
I am a non-statistics major using Copilot on my CUHK account.
The attached file survey_parttime_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 120 rows, one per student. Variables: student_id
(integer ID, no unit) and part_time (integer 0 or 1, where 1
means the student reports a part-time job; no unit). There are
no missing-value codes; report any blank cells you find.
Question: estimate the proportion p with a part-time job.
Method: compute the sample proportion and a 95% Wald interval,
and also a 95% Wilson interval and a 95% Clopper-Pearson
interval for comparison. Name every interval method explicitly.
Write R code (base R only) and Python code (pandas and
statsmodels). In both languages, first print the number of
rows, the number of missing values, x and n, before any
interval. There is no randomness, so no seed is needed.
Check the success-failure condition (at least 10 successes and
at least 10 failures) and state the assumptions: independent
trials, a common p, and a representative sample.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## Wilson prompt (7.8.2)
I am a non-statistics major using Copilot on my CUHK account.
The attached file events_synthetic.csv is synthetic teaching
data only; do not claim anything about real patients.
It has 200 rows, one per patient. Variables: patient_id
(integer ID, no unit) and event (integer 0 or 1, where 1 means
an adverse event was recorded; no unit). There are no
missing-value codes; report any blank cells you find.
Question: estimate the adverse-event proportion p, and say
which interval we should report to a safety committee.
Method: compute the sample proportion, a 95% Wald interval, a
95% Wilson interval (with and without the Yates continuity
correction) and a 95% Clopper-Pearson interval. Name every
interval method and every software default explicitly; in
particular state what R prop.test and Python
proportion_confint do by default.
Write R code (base R only) and Python code (pandas and
statsmodels). In both languages, first print the number of
rows, the number of missing values, x and n, before any
interval. There is no randomness, so no seed is needed.
Check the success-failure condition and state the assumptions:
independent trials, a common p, and a representative sample.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## Prompt card
I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows. Variables: [name] ([type], [unit], [coding])
and [name] ([type], [unit], [coding]). Missing values are
coded as [codes, or: there are no missing-value codes].
Question: estimate the proportion p for [event].
Method: compute the sample proportion and a 95% Wilson
interval; also give the Wald and Clopper-Pearson intervals
for comparison. Name every method and software default.
Write R code (base R) and Python code (pandas, statsmodels).
First print rows, missing values, x and n. There is no
randomness, so no seed is needed (state a seed only if you
simulate). Check success-failure counts and assumptions.
Separate results, interpretation and assumptions. No causal
language unless the design supports it. No invented numbers.
Five-clause contract: counts first; named method with code
for every number; separate interpretation; no claims beyond
the file; end with three checks I can run myself.


---

## topics/W07/T7_9/prompts/prompts.md

# Topic 7.9 prompts (source only; copy-ready versions are on the slides and in the deck appendix)

## Welch difference of means

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/tutorial_scores_synthetic.csv (scoped: T7_9/tutorial_scores_synthetic.csv) has 54 rows.
Variables: student_id (ID), tutorial_group (A or B, independent
groups), score (marks). There are no missing-value codes.
Question: estimate mu_A - mu_B with a Welch 95 percent interval.
Write R code (base R) and Python code (pandas, scipy) that first
print rows, missing cells, and n, mean, SD for each group.
Use var.equal=FALSE in R and equal_var=False in Python, and also
show the pooled interval only to expose the Python default.
Print the difference, SE, t, df, p-value and interval, check
independence, normality and outliers in each group, and keep
results, interpretation and assumptions separate. Use no causal
language, because group membership was not randomised. The
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies. There is no
randomness, so no seed is needed. Use synthetic data only.
```

## Difference of proportions

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/completion_counts_synthetic.csv has 2 rows.
Variables: group (Group 1 or 2), completed and not_completed
(counts of students), total (200 and 180). No missing codes.
Question: estimate p1 - p2 in percentage points with a 95 percent
interval, naming the method. Write R code (base R) and Python
code (pandas, scipy, statsmodels) that first print rows, missing
cells and total n. Report the unpooled Wald interval and the
Newcombe interval; use the pooled SE only for the test of
p1 = p2, and show Yates correction on and off in prop.test and
chi2_contingency. Check success-failure counts in each group.
Keep results, interpretation and assumptions separate, with no
causal language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. No randomness, so no seed is needed. Synthetic data only.
```

## Paired differences

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/paired_scores_synthetic.csv (scoped: T7_9/paired_scores_synthetic.csv) has 18 rows,
one per student measured twice. Variables: student_id (ID),
before and after (marks). There are no missing-value codes.
Question: estimate the mean of after - before with a paired
95 percent interval. Write R code (base R) and Python code
(pandas, scipy) that first print rows, missing cells and the
number of pairs, then form the differences in that order.
Use paired=TRUE in R and ttest_rel in Python; also show the
unpaired analysis only to show why it is wrong here. Print mean
difference, SD of differences, SE, t, df, p-value, interval and
the before-after correlation. Check the differences for roughly
normal shape and outliers. Keep results, interpretation and
assumptions separate; claim no causal effect without a control
group. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
There is no randomness, so no seed is needed. Synthetic only.
```

## Method transfer: cycling

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/cycling_transfer_synthetic.csv (scoped: T7_9/cycling_transfer_synthetic.csv) has 42 rows.
Variables: rider_id (ID), route (riverside or road, independent
groups), minutes (journey time). No missing-value codes.
Question: estimate the riverside minus road mean journey time
with a Welch 95 percent interval. Write R code (base R) and
Python code (pandas, scipy) that first print rows, missing
cells, and n, mean, SD per route. Use var.equal=FALSE in R and
equal_var=False in Python, and state what each language would
do by default. Print difference, SE, t, df, p-value, interval,
and check independence, normality and outliers per group.
Separate results, interpretation and assumptions; no causal
language, because riders chose their route. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies. No randomness, so no
seed is needed. Use synthetic data only.
```

## Follow-up prompts

```text
Follow-up prompts - Topic 7.9 (use after any prompt above)
1. Debug: "Here is the exact error message: [paste it]. Explain
   what caused it, fix the code, and show what output changed."
2. Assumptions: "Check the conditions for this design in the
   data. If a condition fails, name a better method and rerun."
3. Defaults: "List every default argument you relied on. Rerun
   with the other variance or correction choice and compare."
4. Cross-check: "Repeat the same analysis in the other language
   with matching method choices. Explain any difference."
5. Plot: "Plot the data and interval so I can check the design,
   outliers and whether the interval contains zero."
```

## Prompt card

```text
Prompt card - Topic 7.9 Intervals for differences
I am a non-statistics major using Copilot on my CUHK account,
analysing synthetic or approved open data in [file] with [n] rows.
Variables are [names, types, units]; missing codes are [codes].
The design is [two independent groups / two proportions / paired
measurements], and my question is [estimand and subtraction order].
Write R code (base R) and Python code (pandas, scipy, and
statsmodels for proportions) that first print rows, missing cells
and n, then run [Welch interval / unpooled Wald and Newcombe
intervals with pooled test only under the null / paired interval],
stating var.equal, equal_var, Yates correction and every default.
Print estimates, SE, df or z, p-value and interval with the method
named, check the design conditions, and separate results,
interpretation and assumptions. No causal language unless the
design supports it. Five-clause contract (Topic 1.4; revisited in Topic 1.9) applies.
Seed only if randomness is used; otherwise say none is needed.
```


---

## topics/W08/T8_1/prompts/prompts.md

# Topic 8.1 prompts (source only; students copy from the slides)

## 8.1.1 Stating hypotheses

Weak prompt: "Does the app work? The mean went up from 65 to 68.2, so test it."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
This is a conceptual question about a synthetic teaching
example; do not claim anything about real students or a real
app.
Context: a class using a new study app has 36 students with
mean quiz score 68.2 points and standard deviation 9 points.
The historical mean is 65 points. There was no random
assignment and no concurrent control group.
Question: help me state the null and alternative hypotheses
for testing whether the population mean differs from 65, and
separately for testing whether it exceeds 65. Explain in plain
words what each hypothesis claims, why hypotheses are about
the population mean and not the sample mean, and why the
direction must be chosen before seeing the data.
Do not compute a p-value yet, and do not use causal language:
explain what this design can and cannot show. There is no
randomness in your answer, so no seed is needed. Give the
hypotheses, the explanation, and the design limits in separate
sections. Introduce no numbers that are not in this prompt.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.2 Test statistic

Weak prompt: "Compute the test statistic for the app data."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached file app_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 36 rows, one per student. Variables: student_id
(integer ID, no unit) and score_points (number, quiz score in
points). There are no missing-value codes; report any blank
cells you find.
Question: how many standard errors is the sample mean from the
historical mean of 65 points? Method: compute the sample mean,
the sample standard deviation with denominator n minus 1, the
standard error, the gap from 65, and the test statistic z
equals gap divided by standard error. Name every quantity
explicitly.
Write R code (base R only) and Python code (pandas and numpy).
In both languages, first print the number of rows and the
number of missing values, before any statistic. There is no
randomness, so no seed is needed. State the assumptions:
independent students and a representative sample. Warn me
about the Python standard deviation default.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.3 Null simulation

Weak prompt: "Simulate the null distribution and give me the p-value."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached file app_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 36 rows, one per student. Variables: student_id
(integer ID, no unit) and score_points (number, quiz score in
points). There are no missing-value codes; report any blank
cells you find.
Question: if the app did nothing and scores had population
mean 65 points and population standard deviation 9 points, how
often would a sample of 36 students give a test statistic at
least as far from zero as 2.1333 in either direction? Method:
simulate 20000 sample means from the normal null distribution,
convert each to a z statistic, and report the tail proportion
and its Monte Carlo standard error.
Write R code (base R only) and Python code (pandas and numpy).
In both languages, first print the number of rows and missing
values in the attached file. This task uses randomness, so set
the seed to 20261210 in both languages and tell me why the two
languages may still give slightly different simulated values.
State the assumptions: independent students, normal scores or
a large enough sample, and the stated population standard
deviation.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file, in this prompt, or computed by the code
you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.4 p-value

Weak prompt: "Is the app significant? Give me the p-value."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached file app_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 36 rows, one per student. Variables: student_id
(integer ID, no unit) and score_points (number, quiz score in
points). There are no missing-value codes; report any blank
cells you find.
Question: test the null hypothesis that the population mean is
65 points against the two-sided alternative that it differs
from 65, at the pre-specified significance level 0.05. Method:
compute the test statistic, the two-sided p-value from the
normal approximation, and the two-sided one-sample t test
p-value with 35 degrees of freedom. Name both methods
explicitly and explain why they differ. Also give the 95
percent t confidence interval.
Write R code (base R only) and Python code (pandas, numpy and
scipy). In both languages, first print the number of rows and
the number of missing values. There is no randomness, so no
seed is needed. State the assumptions and name the software
defaults for the alternative hypothesis. Do not describe the
p-value as the probability that the null hypothesis is true.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.5 Sidedness and defect ceiling

Weak prompt: "The mean went up, so run a one-sided test and check the defect rate too."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached files app_scores_synthetic.csv (36 rows;
student_id integer ID, score_points quiz score in points) and
defect_items_synthetic.csv (400 rows; item_id integer ID,
defect coded 0 or 1 with no unit) are synthetic teaching data
only; do not claim anything about real students or real
products. There are no missing-value codes; report any blank
cells you find.
Question 1: for the app statistic z equals 2.1333, compute the
two-sided, upper one-sided and lower one-sided normal
p-values, and explain which alternative hypothesis each one
belongs to and why the side must be pre-specified.
Question 2: a contract requires the defect proportion to be at
most 0.02, and only exceeding it triggers action, so the pre-
specified alternative is that the proportion exceeds 0.02.
Method: use the exact binomial test as the main method, and
also show the normal approximation shortcut for comparison.
Name both methods and the software defaults for the
alternative.
Write R code (base R only) and Python code (pandas, numpy and
scipy). In both languages, first print rows, missing values
and counts for both files. There is no randomness, so no seed
is needed. State the assumptions for each test.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the files, in this prompt, or computed by the code
you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## Prompt card


I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people. It has [n]
rows. Variables: [name] ([type], [unit], [coding]) and [name]
([type], [unit], [coding]). Missing values are coded as
[codes, or: there are no missing-value codes].
Question: test the null hypothesis that [parameter] equals
[null value] against the [two-sided or one-sided, pre-
specified] alternative, at significance level [alpha]. Method:
[named test and reference distribution]; also show [comparison
method] and explain any difference.
Write R code (base R) and Python code (pandas, numpy, scipy).
First print rows, missing values and counts. There is no
randomness, so no seed is needed (state a seed only if you
simulate). Check the assumptions and name every software
default, especially the alternative hypothesis.
Separate results, interpretation and assumptions. No causal
language unless the design supports it. Never call the p-value
the probability that the null hypothesis is true. No invented
numbers.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.


---

## topics/W08/T8_2/prompts/prompts.md

# Topic 8.2 prompts (source only; students copy from slides)

## Effect versus sample size (8.2.1)
```text
I am a non-statistics major using Copilot on my CUHK account.
The attached files effect_vs_n_synthetic.csv and
prior_posterior_synthetic.csv are synthetic teaching data only;
do not claim anything about real students or real studies.
File 1 has 3 rows, one per hypothetical sample size. Variables:
n (integer sample size, unit: students), effect_points (number,
observed gain in points) and sigma_points (number, population
standard deviation in points). File 2 has 3 rows. Variables:
prior_ha (number between 0 and 1, prior probability that a real
effect exists), power (number) and alpha (number). There are
no missing-value codes; report any blank cells you find.
Question: how does the p-value change when only n changes, and
what posterior probability follows from each stated prior?
Method: for each row of file 1 compute SE = sigma / sqrt(n),
z = effect / SE, the two-sided normal p-value, the two-sided
t p-value with n - 1 degrees of freedom, and a 95% normal
confidence interval. For file 2 use Bayes' theorem for a
significant result. Name every method explicitly.
Write R code (base R only) and Python code (pandas and scipy).
In both languages, first print rows and missing values for
both files, before any p-value. There is no randomness, so
no seed is needed. State the assumptions: independent
observations, sigma known for the z calculation, and the
prior and power in file 2 are stated assumptions, not data.
Give results, interpretation and assumptions in separate
sections. Do not write that 1 minus p is the probability the
effect is real, and use no causal language. Introduce no
numbers that are not in the files or computed by your code.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond these synthetic files and no invented
figures; (5) end with three checks I can run myself.
```

## Practical significance (8.2.2)
```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file practical_significance_synthetic.csv is
synthetic teaching data only; do not claim anything about
real platforms, real pilots or real customers.
It has 3 rows, one per study. Variables: study (text label),
n (integer sample size), effect (number, estimated gain),
se (number, standard error of the estimate, same unit as
effect), worthwhile (number, smallest worthwhile effect,
same unit, stated before seeing results) and unit (text:
points or percentage_points). There are no missing-value
codes; report any blank cells you find.
Question: for each study, is the effect distinguishable
from zero, and is it large enough to be worthwhile?
Method: compute z = effect / se, the two-sided normal
p-value, the two-sided t p-value with n - 1 degrees of
freedom, and a 95% normal confidence interval. Compare the
whole interval with zero and with the worthwhile value.
Name every method explicitly; do not just say significant.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print the number of rows
and the number of missing values, before any p-value.
There is no randomness, so no seed is needed. State the
assumptions: independent observations, a valid standard
error, a pre-specified analysis, and a worthwhile value
chosen by stakeholders, not by the data.
Give results, interpretation and assumptions in separate
sections. Never write that 1 minus p is the probability
the effect is real. Use no causal language unless the
design supports it; this file alone does not. Introduce
no numbers that are not in the file or computed by code.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## Prompt card
```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows. Variables: [name] ([type], [unit]) and
[name] ([type], [unit]). Missing values are coded as
[codes, or: there are no missing-value codes].
Question: [effect question], judged against a smallest
worthwhile effect of [value and unit], stated in advance.
Method: report the effect, its standard error, z, the
two-sided p-value with its method named (normal or t with
degrees of freedom), and a 95% confidence interval.
Compare the whole interval with zero and with worthwhile.
Write R code (base R) and Python code (pandas, scipy).
First print rows and missing values. There is no
randomness, so no seed is needed (state a seed only if
you simulate). State assumptions and check them.
Separate results, interpretation and assumptions. Never
call 1 minus p the probability the effect is real. No
causal language unless the design supports it.
Five-clause contract: counts first; named method with
code for every number; separate interpretation; no
claims beyond the file; end with three checks for me.
```


---

## topics/W08/T8_3/prompts/prompts.md

# Topic 8.3 prompts (source only; students copy from the slides)

## errors_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
This is a conceptual question about a synthetic teaching
example only; do not claim anything about a real programme.
Setting: a two-sided z test of a mean, null value 65 marks,
sample size 36, known standard deviation 9 marks, level
alpha = 0.05, and a specific alternative mean of 68 marks.
Question: explain Type I error, Type II error and power as
conditional probabilities, and compute power at 68 marks.
Method: state what each probability conditions on, show the
cut-offs and the normal calculation, and name the method.
Also explain why alpha is not the probability that the null
hypothesis is true after a rejection, using two stated prior
probabilities for the alternative: 0.5 and then 0.1.
Write R code (base R only) and Python code (scipy) that
reproduce every number. First print the inputs you are using
and check them against this prompt before any calculation.
There is no randomness, so no seed is needed.
State the assumptions: known standard deviation, normal
sampling distribution, and the named alternative value.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in this prompt or computed by the code you show.
Five-clause contract: (1) inputs and counts first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic example and no invented
figures; (5) end with three checks I can run myself.
```

## power_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file design_power_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 6 rows, one per design scenario. Variables: scenario
(text label), delta_marks (number, marks, smallest effect
worth detecting), sigma_marks (number, marks), alpha (number,
test level), target_power (number) and design (text:
one_sample or two_sample_per_group). Missing values are coded
as -999; report any you find.
Question: for the main_one_sample scenario, find the sample
size for 80 percent power, and the power if n is only 36.
Method: use the normal-approximation formula, then check with
a t-based power calculation. Name every method explicitly
and state whether each n is a total or per group.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print the number of rows
and the number of missing values before any calculation.
There is no randomness, so no seed is needed.
Check the assumptions: two-sided test, the stated delta and
sigma, and independent observations. Say how the answer
changes if delta or sigma was guessed too optimistically.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## cohen_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file cohen_d_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 82 rows, one per student. Variables: student_id
(integer ID, no unit), group (text: A or B) and score_marks
(number, marks). Missing scores are coded as -999; count and
exclude them, and report how many you excluded per group.
Question: how large is the difference between groups A and B,
in marks and in standard-deviation units?
Method: report the raw mean difference first, then Cohen d
with the pooled standard deviation as standardiser, Hedges g,
and an approximate 95 percent confidence interval for d using
the normal approximation. Name every method explicitly.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print rows, missing values
and the analysed n per group before any effect size.
There is no randomness, so no seed is needed.
Check the assumptions: independent observations, roughly
similar within-group standard deviations, and state which
standardiser you used and why.
Give results, interpretation and assumptions in separate
sections. Use no causal language unless the design supports
it, and do not judge importance from a label such as medium.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## risk_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file risk_trial_synthetic.csv is synthetic
teaching data only; do not claim anything about real patients.
It has 800 rows, one per participant. Variables:
participant_id (integer ID, no unit), group (text: treatment
or control) and event (integer 0 or 1, where 1 means the
event occurred; no unit). There are no missing-value codes;
report any blank cells you find.
Question: how much does the event risk differ between the
treatment and control groups, in absolute terms?
Method: report both risks, the risk difference with a 95
percent Wald interval using the unpooled standard error, a
Newcombe-Wilson interval for comparison, the pooled z test,
the chi-square test with and without the Yates correction,
Fisher exact test, the risk ratio and the number needed to
treat. Name every interval and test method explicitly.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print rows, missing values
and the event counts per group before any test.
There is no randomness, so no seed is needed.
Check the assumptions: independent participants and enough
events for the normal approximation; state the baseline risk.
Give results, interpretation and assumptions in separate
sections. Use no causal language unless the design supports
it. Introduce no numbers not computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## eta_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file eta_groups_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 62 rows, one per student. Variables: student_id
(integer ID, no unit), group (text: A, B or C) and
score_marks (number, marks). Missing scores are coded as
-999; count and exclude them, and report how many per group.
Question: how much of the variation in scores is associated
with group membership in this sample?
Method: report each group mean and standard deviation, the
one-way ANOVA sums of squares, eta-squared, omega-squared
and the F test. Name every method explicitly, and state
whether eta-squared is ordinary or partial.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print rows, missing values
and the analysed n per group before any ANOVA.
There is no randomness, so no seed is needed.
Check the assumptions: independent observations, roughly
equal within-group variances, and no claim that a variance
share is a share of students or a causal share.
Give results, interpretation and assumptions in separate
sections. Use no causal language unless the design supports
it. Introduce no numbers not computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## prompt_card

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows. Variables: [name] ([type], [unit], [coding])
and [name] ([type], [unit], [coding]). Missing values are
coded as [codes, or: there are no missing-value codes].
Question: [power and sample size / Cohen d / risk difference
/ eta-squared] for [groups or design], stated with the
alternative, baseline or standardiser it depends on.
Method: [name every interval, test and standardiser, and say
which software defaults to switch on or off, for example
Yates correction, pooled or unpooled, total or per group].
Write R code (base R) and Python code (pandas, scipy).
First print rows, missing values and group counts. There is
no randomness, so no seed is needed (state a seed only if
you simulate). Check the assumptions for this design.
Separate results, interpretation and assumptions. No causal
language unless the design supports it. No invented numbers,
and no importance verdict from a label alone.
Five-clause contract: counts first; named method with code
for every number; separate interpretation; no claims beyond
the file; end with three checks I can run myself.
```


---

## topics/W08/T8_4/prompts/prompts.md

# Topic 8.4 prompts (source only; copy-ready versions are on the slides and in the deck appendix)

## Three t-tests (8.4.1)

```text
I am a non-statistics major using Copilot on my CUHK account.
Use only the synthetic data files named here. There are three
designs. (1) data/class_scores_synthetic.csv has 36 rows;
variables student_id (ID) and score_marks (marks); no missing
codes. Question: is the mean different from 65 marks? Use a
one-sample t-test. (2) data/two_groups_synthetic.csv has 75
rows; variables student_id, group (A or B, independent groups)
and score_marks (marks); no missing codes. Question: compare
the group means with Welch's two-sample t-test, and also show
the pooled (Student) test only as a labelled comparison.
(3) data/paired_scores_synthetic.csv (scoped: T8_4/paired_scores_synthetic.csv) has 20 rows,
one per student; variables student_id, pre_marks, post_marks
and gain_marks (marks); no missing codes. Question: is the
mean gain different from zero? Use a paired t-test on the
gains. Please write R code (base R) and Python code (pandas,
scipy) that first print rows, missing cells and n, mean and SD
for each sample or group. State every default you rely on:
var.equal and paired in R, equal_var and the test function in
Python, alternative and conf.level. Report the estimate, SE,
t, degrees of freedom with the df method named, exact p-value
and 95 percent t interval for each test. Check independence,
approximate normality and outliers, plotting the differences
for the paired design. Give results, interpretation and
assumptions in separate sections, with no causal language.
There is no randomness, so no seed is needed. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Conditions check (8.4.2)

```text
I am a non-statistics major using Copilot on my CUHK account.
Use only the synthetic file data/conditions_gains_synthetic.csv,
which has 12 rows, one per pair; variables pair_id (ID) and
gain_marks (marks); no missing codes. Question: check the
conditions for a paired t-test of mean gain zero, and show how
sensitive the conclusion is to any influential point. Please
write R code (base R) and Python code (pandas, scipy) that
first print rows, missing cells, n, mean, SD and median, list
the gains, run a Shapiro-Wilk test on the differences, and
describe the strip plot and normal Q-Q plot I should draw.
Then run the paired t-test on all 12 gains and a sensitivity
analysis without the most influential value, clearly labelled
as an audit rather than a deletion. Report t, df, exact
p-value and the median both ways. Give results, interpretation
and assumptions separately, with no causal language. There is
no randomness, so no seed is needed. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Prompt card

```text
I am a non-statistics major using Copilot on my CUHK account.
Use only [synthetic/approved open] data in [file], with [n]
rows; [var1] is [type/unit], [var2] is [type/unit], and missing
codes are [codes/none]. My design is [one sample against a
fixed value / two independent groups / paired measurements],
so my question is [question]. Please write R code (base R) and
Python code (pandas, scipy) that first print rows, missing
cells and n, mean and SD per sample or group, then run the
[one-sample / Welch two-sample / paired] t-test, stating
var.equal, paired, equal_var, alternative and conf.level
explicitly. Report the estimate, SE, t, df with the df method
named, exact p-value and 95 percent t interval. Check
independence, normality and outliers, plotting differences
for paired data. Give results, interpretation and assumptions
separately, with no causal language unless the design supports
it. Set a seed only if randomness is used; otherwise state
that no seed is needed. The five-clause prompt contract
(Topic 1.9) applies.
```


---

## topics/W08/T8_5/prompts/prompts.md

# Topic 8.5 prompts (Copilot, CUHK account; synthetic data only)

Source copy of the copy-ready plain-text prompts shown on the slides
(including the "Copy-ready prompts" appendix). Keep in sync with
content.tex; students copy from the slides.

## 1. Goodness of fit (formats_synthetic.csv)
I am a non-statistics major analysing a synthetic survey. The file
formats_synthetic.csv has 4 rows (one per revision format A-D) and
variables format (category) and count (number of students, total n=200, no
missing-value codes). Question: are the four formats equally popular?
Please write R code (base R) and Python code (pandas, scipy) that first
print the number of rows, missing cells and total n, then run a chi-square
goodness-of-fit test against equal probabilities, print expected counts
and Pearson and adjusted residuals, and check the expected-count
condition. Give computed results, interpretation and assumptions in
separate sections, with no causal language. Name every method and default
you use. There is no randomness, so no seed is needed. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Are the formats equally popular? Give me the p-value."
Improved: the prompt above (data dictionary, method, code, checks,
separate interpretation, named defaults).

Follow-ups: (a) "Explain each line of this code." (b) "The expected
counts are all 50; what would change if one format had expected count
3?" (c) "Write the same analysis in Python so I can cross-check."

## 2. Independence (study_mode_synthetic.csv, transport_synthetic.csv (scoped: T8_5/transport_synthetic.csv))
I am a non-statistics major analysing synthetic data. The file
study_mode_synthetic.csv has 3 rows (Online, In-person, Hybrid) and
variables mode (category), pass and fail (counts, 100 students per row,
n=300, no missing codes). Question: is pass/fail associated with study
mode? Please write R code (base R) and Python code (pandas, scipy) that
print rows, missing cells and total n first, run Pearson's chi-square test
of independence, print expected counts and adjusted residuals, report
Cramer's V from the uncorrected X-squared statistic, and check expected
counts. State whether Yates' correction was applied and why. Separate
results, interpretation and assumptions; no causal language, because
students chose their mode. There is no randomness, so no seed is needed.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies. Then repeat for the
2x2 file transport_synthetic.csv (scoped: T8_5/transport_synthetic.csv) (Rainy/Dry by MTR/Bus, n=200), showing
Yates' correction on and off.

Weak version: "Is there a relationship between mode and passing?"
Follow-ups: (a) paste an error message and ask for a fix with an
explanation; (b) "Check the assumptions and suggest an alternative test
if they fail."; (c) "Produce a publication-quality plot of row
percentages with expected rates marked."

## 3. Fisher exact (pilot_trial_synthetic.csv)
I am a non-statistics major analysing a synthetic pilot trial. The file
pilot_trial_synthetic.csv has 2 rows (Treatment, Control) and variables
group, success and failure (counts 8/2 versus 3/7, n=20, no missing
codes); two expected counts are below 5. Question: is success associated
with group? Please write R code (base R fisher.test) and Python code
(scipy fisher_exact, statsmodels Table2x2) that print rows, missing cells
and total n first, give the two-sided Fisher exact p-value with its
definition, the odds ratio with an exact conditional confidence interval
in R and a Wald confidence interval in Python (labelled as such), and
Pearson's chi-square test with Yates' correction on and off for
comparison. Separate results, interpretation and assumptions; no causal
claim beyond the pilot design. There is no randomness, so no seed is
needed. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Is the treatment significant?"
Follow-ups: (a) "Why do the Wald and exact intervals disagree about 1?"
(b) "Explain each line." (c) "What sample size would make the interval
half as wide on the log scale? Show the calculation, labelled as
planning arithmetic, not a result."

## Prompt card (Topic 8.5)
I am a non-statistics major analysing [synthetic/open] data in [file],
with [n] rows; [var1] is [type/unit], [var2] is [type/unit], and missing
codes are [codes/none]. My question is [question]. Please write R code
(base R) and Python code (pandas, scipy[, statsmodels]) to run
[goodness-of-fit / independence / Fisher exact] that first prints
rows, missing cells and total n, sets a seed only if simulation is
used (otherwise states that no seed is needed), prints expected
counts and residuals, states Yates' correction on or off and the
exact-test definition, and reports [risk difference / odds ratio /
Cramer's V] with a named interval method. Give results,
interpretation and assumptions separately, with no causal language
unless the design supports it. The five-clause prompt contract
(Topic 1.9) applies.


---

## topics/W08/T8_6/prompts/prompts.md

# Topic 8.6 prompts: one-way ANOVA, assumptions, Tukey follow-up

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
(This file is the prompt source; students copy prompts from the slides.)

## Five-clause prompt contract (verbatim, Topic 1.4; revisited in Topic 1.9)

> 1. Use only the attached file. Before any analysis, report the rows and
>    columns you read and the missing values in each column.
> 2. Show the code or formula for every number. If you did not execute code,
>    say so.
> 3. Separate computed results, interpretation and assumptions.
> 4. Do not use causal language unless the design assigned the treatment. Do
>    not introduce thresholds, sources or figures that are not in the file or
>    this prompt.
> 5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

> Do ANOVA on my data and tell me which groups are significantly different.

It names no file, variables, missing-value rule, method (classic or
Welch), assumption checks or multiplicity adjustment.

## Improved prompt 1: ANOVA and assumption checks

> I am a non-statistics major analysing synthetic teaching data in
> Copilot (CUHK account); use only this synthetic file. The file
> quiz_formats_synthetic.csv has 24 rows and 3 columns: student_id
> (integer), format (category A, B or C, 8 students each) and score
> (numeric, quiz marks out of 100, no missing-value codes; a blank
> would mean missing). My question is: do the three revision formats
> have equal population mean scores? Please write R code (base R) and
> Python code (pandas, scipy, statsmodels) that first prints the rows,
> missing cells and group sizes, then runs the classic pooled-variance
> one-way ANOVA F test and Welch's ANOVA (unequal variances), naming
> each method. Also check the assumptions: Shapiro-Wilk test on the
> residuals, Brown-Forsythe Levene test (median-centred) and Bartlett
> test for equal variances, and state that independence can only be
> checked from the design. There is no randomness, so no seed is
> needed; say so. Give computed results, interpretation and
> assumptions in separate sections, with no causal language unless
> random assignment is stated. Follow the five-clause prompt contract
> pasted above.

Shipped code: `code/anova.R`, `code/anova.py`. Verbatim outputs:
`outputs/anova-R.txt`, `outputs/anova-python.txt` (R 4.3.3; Python
3.12.3, scipy 1.11.4, statsmodels 0.15.0 in a scratch venv).

## Improved prompt 2: Tukey follow-up

> I am a non-statistics major analysing synthetic teaching data in
> Copilot (CUHK account); use only this synthetic file. The file
> quiz_formats_synthetic.csv has 24 rows: student_id (integer),
> format (category A, B or C, 8 students each) and score (numeric,
> quiz marks, no missing-value codes). The classic one-way ANOVA
> rejected equal means (F = 6.63 on 2 and 21 df, p = 0.0059). My
> question is: which pairs of formats differ, controlling the
> familywise error rate at 5 percent? Please write R code (base R)
> and Python code (pandas, scipy, statsmodels) that first prints the
> rows and missing cells, then computes Tukey HSD simultaneous 95
> percent intervals for all three pairs and, for comparison,
> Bonferroni-adjusted pooled t-tests and the unadjusted pooled
> t-tests, naming each method and stating the sign convention of
> each difference. There is no randomness, so no seed is needed; say
> so. Give computed results, interpretation and assumptions in
> separate sections, with no causal language. Follow the five-clause
> prompt contract pasted above.

Shipped code: `code/tukey.R`, `code/tukey.py`. Verbatim outputs:
`outputs/tukey-R.txt`, `outputs/tukey-python.txt`.

## Follow-up prompts

> Follow-up 1 (assumptions): "The Shapiro-Wilk p-value for the
> residuals is 0.042. Does that overturn the ANOVA conclusion?
> Rerun with Welch's ANOVA and tell me what changes and what does
> not."
> Follow-up 2 (method choice): "Now replace Tukey HSD with
> Bonferroni-adjusted pooled t-tests, then with unadjusted pooled
> t-tests. Show all three adjusted p-values side by side and explain
> why they differ."
> Follow-up 3 (debug): "Here is the error message I got: [paste it].
> Explain what it means, show the corrected code, and state whether
> any number changed. Also confirm the factor level order, so B-A
> really means B minus A."

## Method-transfer exercise prompt (canteen queues)

Modify improved prompt 1 for `canteen_queue_synthetic.csv (scoped: T8_6/canteen_queue_synthetic.csv)` (30 rows;
outlet North/Middle/South with n = 12/12/6; wait_min numeric minutes,
no missing codes): name Welch's ANOVA as primary because group sizes
and variances are unequal, keep the classic test as a sensitivity
check, and replace pooled Tukey intervals with Bonferroni-adjusted
Welch t-tests. Shipped code: `code/transfer.R`, `code/transfer.py`;
verbatim outputs: `outputs/transfer-R.txt`, `outputs/transfer-python.txt`.
Answer in the self-study build only.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [synthetic/approved open]
> data in Copilot (CUHK account); use only this file. The file
> [file] has [n] rows; [group] is a category with levels [levels,
> sizes] and [response] is numeric in [units], with missing codes
> [codes/none]. My question is: do the group population means
> differ, and if so which pairs differ? Please write R code (base R)
> and Python code (pandas, scipy, statsmodels) that first prints
> rows, missing cells and group sizes, then runs [classic pooled
> one-way ANOVA / Welch ANOVA] and [Tukey HSD / Bonferroni-adjusted
> Welch t-tests], naming every method and default. Check residuals
> (Shapiro-Wilk), equal variances (Brown-Forsythe Levene, Bartlett)
> and state that independence comes from the design. There is no
> randomness, so no seed is needed; say so. Separate results,
> interpretation and assumptions; no causal language unless the
> design supports it. Follow the five-clause prompt contract.


---

## topics/W08/T8_7/prompts/prompts.md

# Topic 8.7 prompts (source only; students copy from slides)

## Choosing a test: paired commute

I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/commute_paired_synthetic.csv has 26 rows,
one per Sha Tin commuter measured on two matched weekdays.
Variables: commuter_id (ID), usual_minutes and
new_route_minutes (journey times in minutes, numeric). There
are no missing-value codes. Design: the same 26 commuters used
their usual route once and a new route once, so rows are
paired by commuter; route order was not randomised. Question:
is the new route faster on average, and by how much? Before
coding, propose a test and justify it from the design, the
outcome type and the number of conditions, and say what
assumption checks you will run. Then write R code (base R)
and Python code (pandas, scipy) that first print the number
of rows, missing cells and complete pairs, then run your
chosen test two-sided, print the mean difference (new minus
usual), its standard error, test statistic, degrees of
freedom, p-value and 95 percent confidence interval, and
check the analysed quantity for outliers and rough normality.
Also run the unpaired two-sample test on the same columns,
clearly labelled as a deliberately wrong comparison, stating
Welch or pooled in each language. Name every method and
default you use. Give computed results, interpretation and
assumptions in separate sections, with no causal language,
because route order was not randomised. There is no
randomness, so no seed is needed. Use only this synthetic
file or approved open data. The five-clause prompt contract
(Topic 1.9) applies.

## Follow-ups

Follow-up 1 (wrong-design check): Rerun the commute analysis
treating usual_minutes and new_route_minutes as two
independent samples, Welch in R and pooled in Python, and
explain in one sentence why the standard error grew.
Follow-up 2 (assumptions): Plot and summarise the 26 paired
differences (new minus usual), flag outliers, and say whether
the paired t-test conclusion survives without the single most
extreme difference; do not delete it from the main analysis.
Follow-up 3 (dichotomising): Recode each commuter as faster or
slower on the new route. Explain why a chi-square test on the
resulting counts would be wrong for paired binary data, name
the paired method that would apply, and say what information
the recoding threw away.

## Method transfer: independent binary completion

I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/tutorial_completion_synthetic.csv has
120 rows, one per student in two independent tutorial groups.
Variables: format (Online or In-person, category) and
completed (1 = completed, 0 = not completed, binary). There
are no missing-value codes. Design: different students are in
the two formats and students chose their format, so the groups
are independent and not randomised. Question: does completion
differ between formats, and by how much? Before coding,
propose a test and justify it from the design, the outcome
type and the number of groups, and say what assumption checks
you will run. Then write R code (base R) and Python code
(pandas, scipy) that first print the number of rows, missing
cells and group sizes, then run your chosen test two-sided,
print the two completion proportions, the difference of
proportions (In-person minus Online) with a named 95 percent
confidence interval method, the test statistic, degrees of
freedom, p-value and expected counts, stating whether Yates
correction is on or off in each language and showing both.
Name every method and default you use. Give computed results,
interpretation and assumptions in separate sections, with no
causal language, because students chose their format. There
is no randomness, so no seed is needed. Use only this
synthetic file or approved open data. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.

## Prompt card

I am a non-statistics major using Copilot on my CUHK account.
The [synthetic/approved open] file [file] has [n] rows, one
per [unit]. Variables: [name] ([type, unit]), [name] ([type,
unit]); missing-value codes are [codes/none]. Design: [paired
by ... / independent groups / ...; randomised or not].
Question: [question]. Before coding, propose a test and
justify it from the design, the outcome type and the number
of groups or conditions, and say what assumption checks you
will run. Then write R code (base R) and Python code (pandas,
scipy) that first print rows, missing cells and group or pair
counts, then run the chosen test two-sided, print the effect
estimate with a named 95 percent confidence interval method,
the test statistic, degrees of freedom and p-value, and run
the assumption checks. Name every method and default (Welch
or pooled, Yates on or off, exact or asymptotic). Give
computed results, interpretation and assumptions in separate
sections, with no causal language unless the design supports
it. There is no randomness, so no seed is needed (set a seed
only if simulation is used). Use only synthetic or approved
open data. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies.


---

## topics/W08/T8_8/prompts/prompts.md

# Topic 8.8 prompts (source only; students copy from the slides)

## prompts/fwer_prompt.txt

I am a non-statistics major using Copilot on my CUHK account.
The attached file fwer_scenarios_synthetic.csv is synthetic
teaching data only; do not claim anything about a real study.
It has 4 rows, one per scenario. Variables: scenario_id
(text ID, no unit), n_tests (integer count of tests, no unit)
and alpha (number between 0 and 1, per-test level, no unit).
There are no missing-value codes; report any blank cells.
Question: if every null hypothesis is true and the tests are
independent, how likely is at least one false positive?
Method: compute the exact family-wise error rate
1 - (1 - alpha)^n_tests, the expected number of false
positives n_tests * alpha, and for n_tests = 20 also the
median of the smallest p-value. Then simulate 20000 families
of 20 independent uniform p-values and report the proportion
whose smallest p-value is at most 0.05, with its Monte Carlo
standard error. Name every method explicitly.
Write R code (base R only) and Python code (pandas and
numpy). In both languages, first print the number of rows
and the number of missing values before any calculation.
Use seed 20261210 in both languages and state the seed.
Check the assumptions: independence, exact per-test level,
and all null hypotheses true; say what dependence changes.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers
that are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## prompts/hk_outcomes_prompt.txt

I am a non-statistics major using Copilot on my CUHK account.
The attached file hk_tutorial_outcomes_synthetic.csv is
synthetic teaching data only; do not claim anything about
real Hong Kong students. It has 6 rows, one per outcome.
Variables: outcome_id (text ID, no unit), outcome (text
label, no unit), p_value (number between 0 and 1, no unit)
and prespecified (integer 0 or 1, where 1 means the outcome
was in the locked family; no unit). There are no
missing-value codes; report any blank cells you find.
Question: which of the 6 pre-specified outcomes may we
reject at family-wise level 0.05?
Method: apply the Bonferroni procedure and the Holm
procedure, both named explicitly. Report the sorted
p-values, both sets of adjusted p-values capped at 1, the
Holm thresholds in order, and the reject or do-not-reject
decision for every outcome, not only the rejections.
Write R code (base R only, using p.adjust with the method
named in every call) and Python code (pandas and numpy,
with the Bonferroni and Holm formulas written out).
In both languages, first print the number of rows, the
number of missing values and the family size m. There is
no randomness, so no seed is needed.
Check that every p-value lies between 0 and 1 and that all
6 outcomes were pre-specified; state that neither procedure
needs independence, but both cover only this locked family.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers
that are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## prompts/prespec_prompt.txt

I am a non-statistics major using Copilot on my CUHK account.
Help me draft a pre-specification plan before I see any
outcome data. The study is synthetic teaching material
only; do not invent results, sample sizes or p-values.
Context to use: a tutorial-support app pilot with 6
candidate outcomes (quiz score, assignment completion,
tutorial attendance, sleep quality, stress score and
library visits). Ask me for anything you still need
instead of assuming it.
Draft a one-page plan with these locked items: the primary
outcome and estimand; the full family of confirmatory
claims; the test and its exact variant for each outcome;
exclusion rules; covariates; subgroups; the family-wise
level and the named adjustment method (Holm at 0.05);
and how deviations from the plan will be reported.
Add a short section that labels everything outside the
locked family as exploratory, with honest wording I can
use for an exploratory finding.
Flag every place where a choice made after seeing data
would open a forking path, and say what I must write down
now to close it. Use no causal language unless the design
I describe supports it.
Five-clause contract: (1) list what is missing first;
(2) name every method you propose; (3) separate the plan,
the reasons and the assumptions; (4) no invented numbers
or results; (5) end with three checks I can run myself
before locking the plan.

## prompts/prompt_card.txt

I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows, one per [test or outcome]. Variables:
[name] ([type], [unit], [coding]) and p_value (number
between 0 and 1, no unit). Missing values are coded as
[codes, or: there are no missing-value codes].
Question: which of the [m] pre-specified tests may we
reject at family-wise level [alpha]?
Method: apply the Bonferroni procedure and the Holm
procedure, both named explicitly; report sorted p-values,
adjusted p-values capped at 1, Holm thresholds in order,
and every decision. If I ask about false-positive risk,
also give the exact family-wise error rate under
independence and the expected number of false positives.
Write R code (base R, p.adjust with method named in every
call; never rely on its default) and Python code (pandas,
numpy, formulas written out). First print rows, missing
values and m. State a seed only if you simulate.
Check p-values lie in [0, 1] and the family was locked
before data; neither procedure needs independence, but
both cover only the locked family.
Separate results, interpretation and assumptions. No
causal language unless the design supports it.
Five-clause contract: counts first; named method with code
for every number; separate interpretation; no claims beyond
the file; end with three checks I can run myself.


---

## topics/W08/T8_9/prompts/prompts.md

# Topic 8.9 prompts (source only)

Copy-ready prompts are printed in full on the slides and in the
Copy-Ready Prompts Appendix at the end of the deck. This folder holds
the plain-text sources used to typeset them:

- `phacking_prompt.txt` — 8.9.1, twenty outcomes, Bonferroni/Holm and simulation.
- `reporting_prompt.txt` — 8.9.3, twenty studies and the winner's curse.
- `integrity_prompt.txt` — 8.9.2/8.9.4, conceptual audit prompt (HARKing,
  selective reporting, AI disclosure); no code is run from it.
- `prompt_card.txt` — Topic 8.9 prompt card.


---

## topics/W09/T9_1/prompts/prompts.md

# Topic 9.1 prompts (source only; students copy from the slides)

## Five-clause contract

```text
1. Use only the attached file. Before any analysis, report the rows
   and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not
   execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
   treatment. Do not introduce thresholds, sources or figures
   that are not in the file or this prompt.
5. End with three checks a human should perform before trusting
   this output.
```

## Task prompt

```text
The attached file trial_synthetic.csv has one row per participant:
participant_id, arm (A/B/C, 40 per arm, independent groups),
improvement (numerical score) and responder (0/1); no missing-value
codes. Recommend a test for (i) mean improvement across the three
arms and (ii) responder proportion across the three arms. Justify
each choice from the design and outcome type, state assumptions,
handle the three pairwise comparisons, report effect sizes with
confidence intervals, and show runnable code. State whether you
executed it. Paste the five-clause contract before this prompt.
```

## Improved prompt: recommend and run (9.1.1)

```text
I am a non-statistics major analysing a synthetic three-arm trial. The
file trial_synthetic.csv has 120 rows, one per participant, and
variables participant_id, arm (A/B/C, 40 each, independent groups),
improvement (numerical score) and responder (0/1); no missing codes.
Questions: do mean improvement and responder proportion differ by arm?
Write R code (base R) and Python code (pandas, scipy) that print rows,
missing cells and n per arm first, run one-way ANOVA and a Welch ANOVA
sensitivity check, Welch pairwise t-tests with Holm adjustment, Pearson
chi-square on the 3x2 responder table and unpooled Wald risk differences
with 95% intervals, and check shape and variance assumptions. Name every
method and default. Separate results, interpretation and assumptions; no
causal claim beyond this synthetic randomised design. No randomness, so
no seed is needed. The five-clause prompt contract applies; paste it
first.
```

## Improved prompt: validate (9.1.2)

```text
I am validating an AI analysis of a synthetic three-arm trial. The
file trial_synthetic.csv has 120 rows: participant_id, arm (A/B/C,
40 each, independent groups), improvement (score), responder (0/1);
no missing codes. The AI claimed paired t-tests show B and C both
beat control. Write R code (base R) and Python code (pandas, scipy)
that independently check rows, unique ids, missing cells and n per
arm, recompute the ANOVA F and chi-square statistic from the group
summaries and counts, apply Holm adjustment within each family of
three pairwise tests and within one family of six, and state why a
paired test does or does not fit this design. Name every method
and default. Separate results, interpretation and assumptions; no
real-world efficacy claim. No randomness, so no seed is needed.
The five-clause prompt contract applies; paste it first.
```

## Weak prompt (do not use)

```text
Analyse my trial data and tell me which treatment works best.
Give me the p-values.
```

## Follow-up prompts

```text
Debugging: Here is the error message I got: [paste it]. Explain
what it means, give corrected code showing what changed, rerun
it, and show rows and missing counts again.

Defaults: Which defaults did your code use for the t-tests, the
chi-square test and the standard deviations in R and in Python?
Rerun with the other choice and show how each p-value changes.

Assumptions: Check independence, shape, variances, expected
counts and missing data. Which checks can the summaries alone
not perform, and what would you need to perform them?

Cross-check: Write the same analysis in the other language,
with Welch tests and Holm adjustment in both, and compare every
number line by line.
```

## Prompt card

```text
I am a non-statistics major analysing [synthetic/approved open]
data in [file] with [n] rows; [group] has [k] independent groups
of [sizes], [outcome 1] is [type/unit], [outcome 2] is [type],
and missing codes are [codes/none]. My question is [question].
Write R code (base R) and Python code (pandas, scipy) that print
rows, missing cells and group sizes first, choose tests from the
design and outcome types, state assumptions and check them,
adjust for [family] comparisons with [Holm], report effect sizes
with named interval methods, and name every default. Separate
results, interpretation and assumptions; no causal language
unless the design supports it. Set a seed only if randomness is
used. Paste the five-clause contract first.
```


---

## topics/W09/T9_2/prompts/prompts_9_2.md

# Topic 9.2 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompts and prompt cards shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync with
content.tex; students copy from the slides. Paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) with each prompt, as stated in the prompt text.

## 9.2.1 Weak prompt (do not use)
Is the new treatment better? Analyse the recovery data.

## 9.2.1 Improved prompt
I am a non-statistics major auditing synthetic teaching data only. The
file is recovery_counts_synthetic.csv with 4 rows: age_group is text
(young/old), treatment is text (new/standard), recovered and n are
patient counts; there are no missing-value codes, so report any blanks.
Question: within each age group, and after direct standardisation to
weights 0.5 young and 0.5 old, how do recovery rates compare, and how
does that differ from the crude comparison? Write R code (base R) and
Python code (pandas, scipy) that first prints rows, total patients and
missing counts, then stratum rates, crude rates and each arm's age mix.
There is no randomness, so no seed is needed; say so. Compute stratum
differences and the standardised difference with Wald (unpooled)
standard errors, a two-sided p-value and a 95 percent Wald interval,
plus a Cochran-Mantel-Haenszel test naming any continuity correction.
Check the smallest cell count. Separate results, interpretation and
assumptions, name every method and default, and use no causal language
because randomisation was not stated. I paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) with this prompt.

## 9.2.1 Follow-up prompts
Follow-up 1: Repeat the standardisation with weights 0.25 young and
0.75 old, and explain why the adjusted difference does or does not
change.
Follow-up 2: Your Cochran-Mantel-Haenszel p-value differs between the
two languages. Explain which default argument causes the difference,
rerun both with the same setting, and show both p-values.
Follow-up 3: Check the smallest cell count. If a Wald approximation is
fragile, rerun that stratum with a Fisher exact test and a pooled score
test and report all three p-values with their method names.

## 9.2.1 Prompt card
I am a [role] auditing a claim about [synthetic/open] data in [file]
with [n] rows; [group] and [stratum] are text with levels [levels],
[events] and [denominator] are counts; missing codes are [codes].
Question: within each [stratum], and after direct standardisation to
weights [weights], how do the rates compare with the crude comparison?
Write R code (base R) and Python code (pandas, scipy) that first prints
rows, total n and missing counts, then stratum rates, crude rates and
the [stratum] mix of each group. State whether a seed is needed (only
if randomness is used). Compute differences with named standard errors,
intervals and tests, naming every default such as continuity
corrections, and check the smallest cell count. Separate results,
interpretation and assumptions; no causal language unless the design
randomised the groups. [Paste the five-clause contract.]

## 9.2.2 Weak prompt (do not use)
Which subgroup result is significant? Quote the best p-value.

## 9.2.2 Improved prompt
I am a non-statistics major auditing synthetic teaching data only. The
file is recovery_counts_synthetic.csv with 4 rows: age_group is text
(young/old), treatment is text (new/standard), recovered and n are
patient counts; there are no missing-value codes, so report any blanks.
Question: three two-proportion tests were run (young stratum, old
stratum and crude) and only the smallest p-value was quoted; what are
all three p-values, and what do Bonferroni and Holm adjustment give?
Write R code (base R) and Python code (pandas, scipy) that first prints
rows, total patients and missing counts. There is no randomness, so no
seed is needed; say so. Compute each difference with a Wald (unpooled)
standard error, z value and two-sided p-value, adjust the family of
three (show the Holm step-down explicitly in Python, as a teaching
choice, so I can check the multipliers against R), and report the
Bonferroni bound and independence benchmark for
the smallest p-value. Check the smallest cell count and rerun the young
stratum with a Fisher exact test and a chi-square test with and without
the Yates correction, naming each method and default. Separate results,
interpretation and assumptions, and use no causal language because
randomisation was not stated. I paste the five-clause prompt contract
from Topic 1.9 with this prompt.

## 9.2.2 Follow-up prompts
Follow-up 1: Explain each line of this code, naming every default
argument, and say which line would change if I wanted a pooled rather
than an unpooled standard error.
Follow-up 2: The quoted p-value is 0.0499 but the Fisher exact p-value
is about 0.148. Explain why the Wald approximation is fragile here,
using the smallest cell count, and say which value I should quote.
Follow-up 3: Add the age-standardised comparison as a fourth test.
Explain how the family definition changes the Holm adjustment, and why
the family must be defined before looking at the p-values.

## 9.2.2 Prompt card
I am a [role] auditing [m] tests run on [synthetic/open] data in
[file] with [n] rows; [variables, types, units and missing codes].
Question: what are all [m] p-values, not only the smallest, and what do
Bonferroni and Holm adjustment give for this family? Write R code (base
R) and Python code (pandas, scipy) that first prints rows, total n and
missing counts. State whether a seed is needed (only if randomness is
used). Name the method behind every p-value (Wald unpooled, pooled
score, Yates-corrected chi-square or Fisher exact), check the smallest
cell count, and report the Bonferroni bound for the smallest p-value.
Separate results, interpretation and assumptions; no causal language
unless the design supports it. [Paste the five-clause contract.]

## Method-transfer prompt (exercise; modify the 9.2.1 prompt)
Modify the 9.2.1 improved prompt for transfer_tutoring_synthetic.csv
(4 rows: prior_band high/low, programme tutoring/usual, passed count, n
count; no missing-value codes), standardising to weights 0.5 high and
0.5 low, and run it in both R and Python.


---

## topics/W09/T9_3/prompts/prompts_9_3.md

# Topic 9.3 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompts and prompt card shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync
with content.tex; students copy from the slides. No citation in this
topic is real: every example citation is invented and labelled as such.

## Weak prompt (do not use)

Find references showing that revision apps raise scores by 18 percent
and that sleep loss halves memory consolidation, and give me citations
I can paste into my essay.

## Improved prompt, part 1 of 2 (five-clause contract, word for word)

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Improved prompt, part 2 of 2 (the task)

I am a student auditing citations in an AI draft, using synthetic teaching data only. The attached file is citation_check_log_synthetic.csv with n=40 rows and 5 columns: citation_id (text label), source_type (journal, guideline, dataset or webpage), exists (yes or no), supports_claim (yes, no, or blank when the source was not found) and pinpoint_recorded (yes or no). Question: what proportion of the 40 citations exist and support their claim, overall and by source type? Please write R code (base R) and Python code (pandas, scipy) that first prints n and missing counts, derives a three-level verdict (exists and supports, exists but no support, not found), tabulates verdict by source type, and reports the usable proportion with a named 95 percent interval method. Do not invent any citation, source or number that is not in the file, and do not treat a blank supports_claim as 'no'. There is no randomness, so no seed is needed. Separate computed results, interpretation and assumptions, with no causal language.

## Conceptual prompting example (verification, not citation supply)

Here is a claim from my draft: [paste claim]. Do not supply any citation. List what a source would have to show to support this claim (population, method, outcome, direction, magnitude), list search terms I can use in the library catalogue, and mark every part you cannot verify from a source I have opened as UNVERIFIED.

## Follow-up prompts

1. Recompute support as a proportion of existing sources only, and explain why the answer changes from 24/40 to 24/35. Which denominator answers my question?
2. Show Wald, Wilson and exact Clopper-Pearson 95 percent intervals side by side, name the default in each function you used, and explain why they differ.
3. Split the log by pinpoint_recorded and report usable proportions in each group. Do not claim that recording a pinpoint causes support; state what else could explain the difference.

## Prompt card

[Paste the five-clause contract word for word.] I am auditing citations using [synthetic or approved open] data in [file] with [n] rows; [variables, types, missing codes]. Do not invent any citation, source or number. Write R code ([packages]) and Python code ([packages]) that prints n and missing counts first, derives the verdict (exists and supports, exists but no support, not found), tabulates it by [group], and reports proportions with a named interval method (Wald, Wilson or exact). State whether a seed is needed (only if randomness is used). Separate results, interpretation and assumptions; no causal language. A citation is usable only if I have opened the source and checked the pinpoint myself.


---

## topics/W09/T9_4/prompts/prompts_9_4.md

# Topic 9.4 prompts — Capstone: question and source scan

Use in Copilot Chat with your CUHK account. Synthetic or approved open
data only; never upload personal or confidential data. AI-suggested
sources are unverified candidates until you retrieve and open them
yourself and log a pinpoint.

## Weak prompt (do not use)

> Give me a capstone topic and references.

It names no population, variable, comparison or estimand, and it invites
invented references that look real.

## Improved prompt, in full

Paste the five-clause contract first, word for word:

> 1. Use only the attached file. Before any analysis, report the rows and
>    columns you read and the missing values in each column.
> 2. Show the code or formula for every number. If you did not execute
>    code, say so.
> 3. Separate computed results, interpretation and assumptions.
> 4. Do not use causal language unless the design assigned the treatment.
>    Do not introduce thresholds, sources or figures that are not in the
>    file or this prompt.
> 5. End with three checks a human should perform before trusting this
>    output.

Then the specific request:

> I am a student drafting a capstone proposal. My broad topic is shuttle
> waiting time. First, help me refine it into one statistical question
> naming the population, variable, comparison and estimand, and list what
> is still missing. Second, design a source scan: give search terms,
> inclusion criteria fixed before screening, and the background, method
> and data/context roles I must cover. Do not invent references, authors,
> titles or findings. Any candidate you suggest is unverified until I
> retrieve and open it myself and log a pinpoint; label it UNVERIFIED
> CANDIDATE and tell me how to verify it.
>
> Analyse two synthetic teaching files only.
> pilot_waits_synthetic.csv has 36 rows: wait_id (integer), period (peak
> or off_peak), wait_min (numeric minutes, blank means missing).
> source_scan_synthetic.csv has 18 rows: candidate_id (text), role
> (background, method or data_context), verdict (kept or rejected),
> pinpoint_found (yes, no or blank), minutes_to_check (numeric minutes,
> blank means missing). Write R code (base R) and Python code
> (pandas, scipy) that prints rows and missing counts first, summarises
> wait_min and minutes_to_check, compares peak with off_peak using a
> Welch two-sample t interval (unpooled), and gives a Wilson score
> interval for the kept proportion. Name every default, including NA
> handling, the standard deviation denominator and the quantile type.
> There is no randomness, so no seed is needed. Check missingness and
> whether the period comparison is descriptive only. Separate computed
> results, interpretation and assumptions, with no causal language.

## Follow-up prompts

1. "Repeat the period comparison with a pooled two-sample t interval and
   show both intervals side by side. Which assumption changed, and does
   the conclusion change?" (Pooled 95% CI 2.42 to 5.58 minutes versus
   Welch 2.41 to 5.59: the conclusion does not change here.)
2. "Show, clearly labelled as wrong, the mean wait if blank wait_min
   values are treated as zero, and explain which clause that breaks."
   (6.33 minutes instead of 6.71; clause 1.)
3. "Turn my source log into a table with role, verdict, pinpoint and
   reason for rejection. Do not add any new source; flag every row I
   have not opened as UNVERIFIED."

## Prompt card

> [Five-clause contract, pasted word for word.] I am drafting a capstone
> proposal on [topic]. Help me refine it into one statistical question
> naming the population, variable, comparison and estimand. Design a
> source scan with search terms, inclusion criteria fixed before
> screening, and background, method and data/context roles. Do not invent
> references; label every suggestion UNVERIFIED CANDIDATE until I retrieve
> and open it and log a pinpoint. The attached file [file] is synthetic /
> approved open data with [n] rows: [variable] ([type, unit, missing
> code]), .... Please write R code ([packages]) and Python code
> ([packages]) that prints rows and missing counts first, then computes
> [statistics, named method], naming every default. State whether a seed
> is needed (only if randomness is used). Separate computed results,
> interpretation and assumptions; no causal language unless the design
> assigned the treatment.


---

## topics/W09/T9_5/prompts/prompts.md

# Topic 9.5 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Did the labs work? Analyse the gains file and tell me if the
improvement is significant.
```

## Improved prompt

```text
I am a student checking my submitted Block C practice in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is postcheck_gains_synthetic.csv (scoped: T9_5/postcheck_gains_synthetic.csv) with 44 rows,
one row per starter. Columns: learner_id (text ID) and gain_points
(numeric paired gain in points on a 0 to 100 scale). The value -999
means missing because the learner did not complete the post-check;
it is not a real gain. Question: what is the mean gain among
completers, with a 95 percent t confidence interval, and what is the
attrition rate among starters? Also recheck this 2 by 2 table from
the practice: row 1 counts 30 and 20, row 2 counts 20 and 30.
Please write R code (base R only) and Python code (pandas, numpy,
scipy) that first prints the number of starters, completers and
missing values, then computes the mean, the standard deviation with
its denominator stated, the quartiles with the quantile method
stated, and the t interval. For the table, report the chi-square
statistic and p-value both with and without the Yates continuity
correction, and name which one each tool uses by default. There is
no randomness, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections. Do not
claim the labs caused any gain: there is no comparison group.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the cause
and fix only that line, then rerun and show the starter, completer
and missing counts again.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator, the quantile method
and the Yates correction.
3. Plot a histogram of the completer gains with the bin width stated,
and mark the mean and the t interval on it. Do not plot the -999
missing-value code as data.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every number,
and list any default that makes the two outputs differ.
5. Rewrite your interpretation so it describes completers only,
states the attrition, and makes no causal claim about the labs.
```

## Transfer prompt

```text
I am a student checking a new synthetic cohort in the debrief. Use
Copilot with my CUHK account and only the attached synthetic
teaching file. The file is transfer_gains_synthetic.csv (scoped: T9_5/transfer_gains_synthetic.csv) with 46
rows, one row per starter. Columns: learner_id (text ID) and
gain_points (numeric paired gain in points on a 0 to 100 scale).
The value -999 means missing because the learner did not complete
the post-check; it is not a real gain. Question: what is the mean
gain among completers, with a 95 percent t confidence interval, and
what is the attrition rate among starters? Please write R code
(base R only) and Python code (pandas, numpy, scipy) that first
prints the number of starters, completers and missing values, then
computes the mean, the standard deviation with its denominator
stated, the quartiles with the quantile method stated, and the t
interval. There is no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in separate
sections. Do not claim any teaching caused the gain: there is no
comparison group.
```

## Prompt card

```text
PROMPT CARD: checking a paired gain after submission (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns [names, types,
units]; missing-value code [code] means [meaning], never data.
Question and method: [estimand], by [named method, e.g. one-sample
t interval for the mean paired gain]; report attrition separately.
Code: R ([packages]) and Python ([packages]); print starters,
completers and missing counts first; state every default (sd
denominator, quantile type, Yates correction on or off).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned treatment;
describe completers as completers, not as all starters.
Then append the five-clause contract, word for word.
```


---

## topics/W09/T9_6/prompts/prompts.md

# Topic 9.6 prompts (Copilot, CUHK account; synthetic data only)

**Assessment integrity:** use these prompts only in the post-submission
debrief, never while attempting the ten pre-check items. Source copy only;
students copy the plain-text listings printed on the slides and in the
copy-ready prompts appendix.

## Weak prompt (do not use)

See `weak_prompt.txt`. It names no file, variables, units, range, method
or checks, and it invites a causal claim and an individual prediction
that the synthetic file cannot support.

## Improved prompt (used in the debrief)

See `improved_prompt.txt` (revision_synthetic.csv, 30 rows), followed
verbatim by `five_clause_contract.txt`.

## Follow-up prompts

See `followup_prompts.txt` (debug, explain a default, assumptions and
plot, cross-check).

## Method-transfer prompt (exercise)

See `transfer_prompt.txt` (transfer_rainfall_synthetic.csv, 24 rows),
followed verbatim by the five-clause contract.

## Prompt card

See `prompt_card.txt`; fill in every bracket before pasting.


---

## topics/W09/T9_7/prompts/prompts_9_7.md

# Topic 9.7 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompt and prompt card shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync
with content.tex; students copy from the slides.

## Weak prompt
Is there a relationship?

## Improved prompt
I am a non-statistics major analysing synthetic teaching data only. The
file is heat_demand_synthetic.csv with n=10 rows; temp_c is numeric
temperature in degrees C and demand_index is a numeric index; there are no
missing-value codes. Question: how strong is the linear and the monotone
association? Please write R code (base R) and Python code (pandas, scipy,
matplotlib) that first prints n and missing counts and plots the data
(there is no randomness, so no seed is needed), checks linearity and
outliers, then computes Pearson's r and Spearman's rho with tests. Report
computed results, interpretation and assumptions in separate sections,
with no causal language. I paste the five-clause prompt contract from
Topic 1.9 with this prompt.

## Follow-ups
- Debugging: Here is the error message [paste it]. Explain the cause and fix only that line, then rerun and show n again.
- Explain each line of this code, naming every default argument.
- Check linearity, outliers and restricted range; suggest an alternative coefficient if the assumptions fail, with reasons.
- Write the same analysis in Python so I can cross-check the R output number by number.

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file] with
[n] rows; [var1] is [type, unit], [var2] is [type, unit], and missing
codes are [codes]. Please write R code (base R) and Python code (pandas,
scipy) that prints n and missing counts first, plots the data, states
whether a seed is needed (only if randomness is used), checks linearity,
outliers, ties and restricted range, then computes Pearson's r and
Spearman's rho with tests and intervals, naming every default. Separate
results, interpretation and assumptions; no causal language. [Paste the
five-clause contract.]


---

## topics/W10/T10_1/prompts/prompts.md

# Topic 10.1 prompts (source only)

## model_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_hours_synthetic.csv (scoped: T10_1/study_hours_synthetic.csv) has 12 rows.
Variables: student_id (ID), study_hours (hours per week,
numeric), quiz_score (marks out of 100, numeric). There are
no missing-value codes. Hours were self-selected, not assigned.
Question: describe the fitted straight line for mean quiz
score against study hours, and state what the file alone
cannot establish about the model assumptions.
Write R code (base R, lm) and Python code (pandas, numpy,
scipy) that first print rows, missing cells, and the range
and mean of each variable. Then fit the line and print the
intercept a and slope b with units, the fitted value at the
mean of x, the residual for student 6, the residual signs in
x order, the mean absolute residual in each half of x, and
the residual SD with denominator n - 2. Also print the numpy
std of the residuals with ddof=1, labelled as the wrong
denominator, for comparison. Check linearity and equal
spread from the residual signs and halves, and list which of
linearity, independence, equal variance and normality this
file alone cannot establish. Keep results, interpretation
and assumptions separate. Use no causal language, because
hours were self-selected. The five-clause prompt contract
(Topic 1.9) applies. There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## followups

```text
Follow-up 1 (scope): Predict the mean score at 20 study
hours from the same fitted line. Before reporting the number,
check it against the observed x range and the 100-mark
ceiling, and say whether the prediction should be reported.
Follow-up 2 (sensitivity): Refit the line without student 12
(x = 12, y = 80) in both languages. Report how a and b move,
and explain in one sentence why one point can move the slope.
Follow-up 3 (assumptions): List the residuals in x order with
their signs, and give the mean absolute residual in the lower
and upper halves of x. Say what pattern would suggest a bent
mean or a fan, and whether these data show that pattern.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/delivery_transfer_synthetic.csv has
14 rows. Variables: trip_id (ID), distance_km (kilometres,
numeric), minutes (delivery time in minutes, numeric).
There are no missing-value codes. Trips were observed, not
assigned to distances.
Question: describe the fitted straight line for mean delivery
time against distance, and state what the file alone cannot
establish about the model assumptions.
Write R code (base R, lm) and Python code (pandas, numpy,
scipy) that first print rows, missing cells, and the range
and mean of each variable. Then fit the line and print the
intercept a and slope b with units, the fitted value at the
mean of x, the residual signs in x order, and the residual
SD with denominator n - 2, plus the numpy std with ddof=1
labelled as the wrong denominator. State the order in which
numpy polyfit returns its coefficients. Keep results,
interpretation and assumptions separate. Use no causal
language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed. Use
synthetic or approved open data only.
```

## prompt_card

```text
Prompt card - Topic 10.1 The simple linear model
I am a non-statistics major using Copilot on my CUHK account,
analysing synthetic or approved open data in [file] with
[n] rows. Variables are [x name, unit] and [y name, unit];
missing codes are [codes]; x was [assigned / self-selected].
My question is the fitted line for the mean of y at each x,
and what the file alone cannot establish about assumptions.
Write R code (base R, lm) and Python code (pandas, numpy,
scipy) that first print rows, missing cells, ranges and
means, then print a and b with units, the fitted value at
the mean of x, residual signs in x order, mean absolute
residual by halves of x, and the residual SD with
denominator n - 2 (never ddof=1). State the coefficient
order of polyfit. Check linearity and equal spread from
residuals; independence and normality cannot be proved from
the file. Separate results, interpretation and assumptions.
No causal language unless x was assigned. Five-clause
contract (Topic 1.4; revisited in Topic 1.9) applies. Seed only if randomness is
used; otherwise say no seed is needed.
```


---

## topics/W10/T10_2/prompts/prompts.md

# Topic 10.2 prompts (source only; copy-ready versions are on the slides and in the deck appendix)

## Least squares fit

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week, 1 to 12), quiz_marks (marks out of 100). There are
no missing-value codes.
Question: fit quiz_marks on study_hours by least squares and
interpret the slope and intercept with units. Write R code
(base R, lm) and Python code (pandas, scipy linregress) that
first print the number of rows, missing cells and both ranges,
then print intercept, slope, SSE, correlation and both sample
standard deviations. State which value each function returns
first. Check linearity and outliers from a scatterplot summary.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Rescaling units

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week), quiz_marks (marks out of 100). No missing codes.
Question: refit the least squares line with study time in
minutes, and again with the score as a proportion of 100.
Write R code (base R, lm) and Python code (pandas, scipy
linregress) that first print rows and missing cells, then both
new slopes and intercepts with units, and the correlation each
time. Explain percentage points versus percent. Check that the
fitted values are unchanged apart from the rescaling.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Centring

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week, 1 to 12, so 0 was not observed), quiz_marks (marks
out of 100). There are no missing-value codes.
Question: fit quiz_marks on study_hours, then on study_hours
centred at 5, then centred at its mean. Write R code (base R,
lm with I()) and Python code (pandas, scipy linregress) that
first print rows and missing cells, then each intercept and
slope with units. Say which intercepts may be interpreted and
why, and confirm the slope and SSE do not change.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Extrapolation

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/study_synthetic.csv (scoped: T10_2/study_synthetic.csv) has 12 rows, one
per student. Variables: student_id (ID), study_hours (hours
per week, observed range 1 to 12), quiz_marks (marks out of
100, so 100 is a ceiling). There are no missing-value codes.
Question: fit the least squares line and predict at 5, 12 and
20 hours per week, flagging any prediction outside the
observed range. Write R code (base R, lm and predict) and
Python code (pandas, scipy linregress) that first print rows,
missing cells and the observed range. Warn me if a prediction
breaks the mark ceiling, and refuse to interpret it.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Method transfer

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/cycling_transfer_synthetic.csv (scoped: T10_2/cycling_transfer_synthetic.csv) has 14
rows, one per rider. Variables: rider_id (ID), training_hours
(hours per week, 2 to 11), time_10km_min (minutes for 10 km).
There are no missing-value codes.
Question: fit time_10km_min on training_hours by least squares,
interpret the slope and intercept with units, and restate the
slope per minute of training. Write R code (base R, lm) and
Python code (pandas, scipy linregress) that first print rows,
missing cells and the observed range, then intercept, slope,
correlation and SSE. Flag any prediction outside 2 to 11 hours.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because the design is
observational. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies. There is no randomness, so no seed is needed.
Use only this synthetic file; upload nothing personal.
```

## Follow-ups

```text
Follow-up 1 (debug): "Here is the exact error message and the
line that caused it. Explain the cause and fix only that line;
do not change any numbers or method."
Follow-up 2 (assumptions): "Check linearity, outliers and the
observed x range for this fit. If a check fails, name the
problem, say what you would change, and rerun."
Follow-up 3 (cross-check): "Repeat the fit in the other
language, matching every default (intercept included, standard
deviation divisor). Explain any difference that remains."
Follow-up 4 (units): "Restate the slope and intercept in the
new units I name, show the rescaling factor, and confirm the
fitted values and correlation are unchanged."
```

## Prompt card

```text
Prompt card: least squares (Topic 10.2)
1. Name the file, n, variables, types, units, missing codes.
2. Name the method: least squares, y on x, intercept included.
3. Ask for R (base R lm) and Python (pandas, scipy) code.
4. Print rows, missing cells and the x range first.
5. Print intercept, slope with units, SSE and correlation.
6. Check linearity, outliers and extrapolation; state range.
7. Keep results, interpretation, assumptions separate.
8. No causal verbs unless the design supports them.
9. Five-clause contract applies; synthetic or approved data
   only, on your CUHK Copilot account.
10. No randomness, so no seed is needed. Audit with C.R.O.S.S.
```


---

## topics/W10/T10_3/prompts/residuals_r2_prompts.md

# Topic 10.3 prompts (source only; students copy from slides)

Weak, improved, follow-up, transfer prompts and prompt card are in the
accompanying .txt files, reproduced verbatim on the slides and appendix.


---

## topics/W10/T10_4/prompts/slope_inference_prompts.md

# Topic 10.4 prompts (source only; students copy from the slides)

Weak, improved, follow-up, transfer prompts and the prompt card are
stored as plain text beside this file: `weak_prompt.txt`,
`improved_prompt.txt`, `followup_prompts.txt`, `transfer_prompt.txt`,
`prompt_card.txt`. The slides and the copy-ready appendix reproduce
them verbatim via `\lstinputlisting`. Synthetic or approved open
data only; paste after the five-clause contract (Topic 1.4; revisited in Topic 1.9) into
Copilot on a CUHK account.


---

## topics/W10/T10_5/prompts/T10_5_prompts.md

# Topic 10.5 prompts (source only; students copy from the slides)

Copy-ready prompts, in deck order: `prompt_residual_plot.txt` (10.5.1),
`prompt_funnel.txt` (10.5.2), `prompt_curvature.txt` (10.5.3),
`prompt_log_salary.txt` (10.5.4), and the reusable `prompt_card.txt`.
Each is reproduced complete on its slide and in the Copy-ready prompts
appendix; this file is the maintainer source, not a student handout.


---

## topics/W10/T10_6/prompts/influence_prompts.md

# Topic 10.6 prompts (source only; students copy from slides)

## Weak prompt (do not use)

Fit a line to my data, remove any outliers so the
R-squared looks better, and tell me the slope.

## Improved prompt

You are a statistics tutor helping me check influence
diagnostics in simple linear regression. I am using
Copilot with my CUHK account, and the data are synthetic.

Data: the file data/influence_synthetic.csv has 10 rows
and columns id, x and y. Both x and y are numeric with
no units and no missing-value code. Nine x values lie
between 1 and 5, and one x value equals 12.

Question: fit y on x by least squares and measure how
much each single point influences the fit. Do not delete,
winsorise or downweight any row in the headline fit.

Write runnable code in R (base R only) and in Python
(numpy and pandas only) that does all of the following:
1. Prints the number of rows read and the number of rows
   with missing x or y, before any statistic.
2. Fits the line with an intercept and prints the slope,
   the residual standard deviation s with the n minus 2
   divisor, and R-squared.
3. Prints each row's leverage, internally standardised
   residual and Cook's distance, and checks that the
   leverages sum to 2.
4. Names the most influential row and prints its residual
   and its deletion residual, defined as the residual
   divided by 1 minus its leverage.
5. Refits without that one row as a sensitivity analysis
   only, and tabulates both fits with n, slope, s and
   R-squared side by side.
6. Prints the screening flags 2p/n for leverage and
   4/(n-p) for Cook's distance, with p = 2.

There is no randomness in this calculation, so no seed
is needed; state that in a comment. Keep results,
interpretation and assumptions in separate sections.
Do not use causal language. End by stating what
provenance question would decide whether the flagged
point should be kept, scoped to a subpopulation, or
fixed as a data error, and say clearly that a larger
R-squared after removal is not by itself a reason
to delete the point.

## Follow-up prompts

Follow-up 1 (debug): Here is the error message I got:
[paste it]. Explain what it means, give corrected code,
and show exactly what changed. Did any row get dropped
silently on the way to the headline fit?

Follow-up 2 (explain the defaults): Explain each line of
the R and Python code. In R, what is the difference
between rstandard and rstudent, and which one did you
use? In Python, where did you write the n minus 2
divisor and the leverage formula by hand, and what
would go wrong if I used numpy std with its default
ddof = 0 for s?

Follow-up 3 (check assumptions): Plot the data with both
fitted lines, with and without the most influential
point, and draw an index plot of Cook's distance.
Which point dominates, is any bar truncated or off
scale, and what can these plots not tell me about
whether the point is an error?

Follow-up 4 (cross-check): Recompute Cook's distance for
the most influential row by hand from its standardised
residual and leverage, using D = (r^2 / 2) * h / (1 - h).
Do R and Python agree to three decimals, and do the
leverages sum to 2 in both languages?

## Method-transfer prompt

You are a statistics tutor helping me check influence
diagnostics in simple linear regression. I am using
Copilot with my CUHK account, and the data are synthetic.

Data: the file data/housing_transfer_synthetic.csv has
10 rows and columns id, area_m2 (floor area in square
metres) and price_hkd_million (price in millions of
Hong Kong dollars). There is no missing-value code.
Nine flats have areas between 35 and 92 square metres,
and one penthouse has an area of 240 square metres.

Question: fit price on area by least squares and measure
how much the penthouse influences the fit. Do not delete
any row in the headline fit. Print the row count and
missing count first, then both fits (with and without
the most influential row) with n, slope in HKD million
per square metre, s and R-squared. Print the penthouse
leverage, internally standardised residual, Cook's
distance and deletion residual, check that the leverages
sum to 2, and compare against the flags 2p/n and
4/(n-p) with p = 2. Give runnable R (base R) and Python
(numpy and pandas) code. There is no randomness, so no
seed is needed. Keep results, interpretation and
assumptions separate, use no causal language, and end
with the provenance question that would decide keep,
scope or fix for the penthouse.

## Prompt card

PROMPT CARD: OUTLIERS, LEVERAGE AND INFLUENCE
1. Name the file, rows, variables, units and any
   missing-value code. Print n and missing first.
2. Say: fit with an intercept; do NOT delete, winsorise
   or downweight any row in the headline fit.
3. Ask for leverage, internally standardised residuals
   and Cook's distance for every row; check leverages
   sum to p (= 2 here).
4. Ask for the deletion residual of the most
   influential row: residual / (1 - leverage).
5. Ask for a sensitivity refit without that row, and a
   table of both fits: n, slope, s, R-squared.
6. Ask for the flags 2p/n and 4/(n-p), labelled as
   screening rules, not tests and not verdicts.
7. Require runnable R and Python code, results /
   interpretation / assumptions kept separate, and no
   causal language.
8. End with provenance: error (fix and document),
   different population (scope the claim), or genuine
   extreme (keep and report sensitivity). A bigger
   R-squared after removal never justifies deletion.


---

## topics/W10/T10_7/prompts/T10_7_prompts.md

# Topic 10.7 prompts (source only; students copy from the slides)

## Weak prompt (fit and interpret) - do not use

```text
Fit a line to my revision data and tell me how much
revision boosts quiz scores, in percent. Predict my
score if I revise for 12 hours.
```

## Improved prompt (fit and interpret)

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching file
"revision_quiz_synthetic.csv" described here; do not
invent rows. The file has 12 rows and 3 columns:
"student" (integer ID), "hours" (self-reported revision
hours in the week before a quiz, numeric, observed from
1 to 9) and "score" (quiz score in marks, numeric).
There are no missing values and no missing-value code.
The students chose their own hours; nothing was
assigned. Question: fit the simple linear regression
of score on hours by least squares, interpret the
slope and intercept with units, and judge the fit.
Write runnable R code (base R, lm and summary) and
runnable Python code (pandas and numpy) that:
(1) print rows read, missing count and valid n first;
(2) report the intercept and slope with units, their
standard errors and t statistics, the residual
standard deviation with its divisor and degrees of
freedom, and R-squared and adjusted R-squared named
separately; (3) predict at 6 and 9 hours, and flag
12 hours as outside the observed range before giving
any number for it; (4) print the residual range and
check |sum of residuals| < 1e-9. There is no randomness
in this task, so no seed is needed; say so. Check
linearity, equal variance, independence and far points
from a residual plot, and state what the code cannot
check. Separate results, interpretation and assumptions.
Use "associated" and "predicted" only: no causal verbs,
no percent language for the slope, and do not say that
R-squared explains students. Follow the five-clause
prompt contract pasted above this prompt.
```

## Follow-up prompts (fit and interpret)

```text
Follow-up 1 (debug): "Here is the error message I got:
[paste it]. Explain what it means and give corrected
code, showing what changed. Did the intercept get
dropped, and did score stay the outcome?"
Follow-up 2 (explain the defaults): "Explain each
line. Where does R add the intercept by default, in
what order does Python return the coefficients, which
divisor gives the residual standard deviation, and why
is adjusted R-squared smaller than R-squared here?"
Follow-up 3 (check assumptions): "Draw residuals
against hours in both languages. Is there a bend, a
fan shape or a far point, and what can this file not
tell you about independence or about cause?"
```

## Weak prompt (reproduce and audit) - do not use

```text
Check whether Copilot got the regression right and
fix its paragraph for me.
```

## Improved prompt (reproduce and audit)

```text
You are helping a non-statistics major in a CUHK
statistics course audit an AI answer. Use only the
synthetic teaching file "revision_quiz_synthetic.csv"
described here; do not invent rows. The file has
12 rows and 3 columns: "student" (integer ID), "hours"
(self-reported revision hours, numeric, observed from
1 to 9) and "score" (quiz score in marks, numeric).
There are no missing values. The students chose their
own hours; nothing was assigned. Copilot reported:
intercept 45.0 marks, slope 3.5, R-squared 0.949,
residual standard deviation 2.13 marks, predicted
score 66 at 6 hours, and the paragraph: "Each extra
revision hour boosts your score by 3.5 percent,
proving revision works. The model explains 94.9
percent of students, so at 12 hours you will score
87." Write runnable R code (base R, lm and summary)
and runnable Python code (pandas and numpy) that:
(1) print rows read, missing count and valid n first;
(2) reproduce the intercept, slope, R-squared,
residual standard deviation and prediction at 6
hours, and compare each with the Copilot value using
tolerances 0.05, 0.005, 0.001, 0.01 and 0.1, saying
"within tolerance" or "outside tolerance" for each;
(3) fit the reversed regression of hours on score and
print its slope, the product of the two slopes, and
the slope as a percent of the mean score; (4) check
|sum of residuals| < 1e-9 and |sum of hours times
residual| < 1e-9. There is no randomness, so no seed
is needed; say so. Then audit every verb, unit and
scope word in the paragraph and rewrite it correctly.
Separate results, interpretation and assumptions. No
causal verbs and no prediction beyond 9 hours stated
as a promise. Follow the five-clause prompt contract
pasted above this prompt.
```

## Follow-up prompts (reproduce and audit)

```text
Follow-up 1 (rounding or error): "For each quantity,
is the difference from the Copilot value rounding or
a real discrepancy? Show the difference, the tolerance
and your verdict, and say what you would check first
if a value fell outside its tolerance."
Follow-up 2 (reversed regression): "Explain why the
slope of hours on score is not 1 divided by 3.5. What
does the product of the two slopes equal, and which
question does each slope answer?"
Follow-up 3 (repair the verbs): "Rewrite the audited
paragraph so that every verb, unit and scope word is
earned by the design and the observed range. Keep the
numbers that survived reproduction and flag the
12-hour value as extrapolation."
```

## Method-transfer prompt

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching
file "transfer_seedlings_synthetic.csv" described
here; do not invent rows. The file has 12 rows and
3 columns: "seedling" (integer ID), "light_hours"
(hours of light per day, numeric, observed from 2 to
8) and "height_cm" (seedling height in centimetres,
numeric). There are no missing values. Question: fit
the simple linear regression of height_cm on
light_hours by least squares and judge the fit. Write
runnable R code (base R, lm and summary) and runnable
Python code (pandas and numpy) that print rows read,
missing count and valid n first; report intercept and
slope with units, residual standard deviation with
divisor and degrees of freedom, R-squared and adjusted
R-squared separately, and the largest absolute
residual with its light_hours value. There is no
randomness, so no seed is needed; say so. Separate
results, interpretation and assumptions; no causal
verbs and no percent language for the slope. Follow
the five-clause prompt contract pasted above.
```

## Prompt card

```text
You are helping a [course/context] student audit an AI
regression. Use only the [synthetic or approved open]
file "[file]" with [N] rows: "[x]" ([type, unit,
observed range, missing code]) and "[y]" ([type,
unit, missing code]). State the design: was [x]
assigned or self-chosen? Fit the simple linear
regression of [y] on [x] by least squares. Write
runnable R code (base R, lm, summary) and Python code
(pandas, numpy) that print rows read, missing count
and valid n first; report intercept and slope with
units, standard errors, residual standard deviation
with divisor and degrees of freedom, R-squared and
adjusted R-squared separately, predictions inside the
observed range with outside values flagged, residual
range, |sum of residuals| < 1e-9, and the reversed
slope with the product of the two slopes. Compare
reproduced values with the AI values using tolerances
decided in advance. State whether a seed is needed.
Check linearity, equal variance, independence and far
points from a residual plot, and say what the code
cannot check. Audit every verb, unit and scope word;
separate results, interpretation and assumptions; no
causal verbs unless the design assigned [x]. Follow
the five-clause prompt contract pasted above.
```


---

## topics/W10/T10_8/prompts/prompts.md

# Topic 10.8 prompts (Copilot, CUHK account; synthetic data only)

## Five-clause contract (paste first, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform
before trusting this output.
```

## Weak prompt (do not use)

```text
Fit a line to my clinic data and tell me whether
referrals cause waiting time. Remove any outliers so
R-squared looks good, then invert the slope to
predict referrals from waiting time.
```

## Improved prompt

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching
file "audit_synthetic.csv" described here; do not
invent rows. The file has 11 rows and 3 columns:
"session" (integer ID), "referrals" (referrals
booked, numeric, no missing-value code) and
"wait_10min" (mean waiting time in units of
10 minutes, numeric, no missing-value code).
Question: audit the simple linear regression of
waiting time on referrals. Write runnable R code
(base R, lm, hatvalues, cooks.distance) and runnable
Python code (pandas and numpy; build influence
measures from formulas and say so) that: (1) print
rows read, missing count, valid n and the referrals
range first; (2) report intercept, slope with units,
R-squared and adjusted R-squared named separately;
(3) report the slope again with waiting time in
minutes and state what happens to R-squared;
(4) give leverage, residual and Cook's distance for
the most influential row, then refit without that
row and report both fits side by side; do not
delete any row from the headline fit; (5) fit
referrals on waiting time as a separate regression,
report both slopes and their product, and never
invert a slope to reverse direction. There is no
randomness in this task, so no seed is needed; say
so. Check linearity, equal variance, independence
and far points, and state what the code cannot
check. Separate results, interpretation and
assumptions. Do not use causal verbs. Follow the
five-clause prompt contract pasted above this prompt.
```

## Follow-up prompts

```text
Debugging: Here is the error message I got: [paste
it]. Explain what it means, give corrected code
showing what changed, and print rows, missing count
and valid n again before any fit.

Defaults: Which defaults did your code use for the
intercept, adjusted R-squared, leverage and Cook's
distance in R and in Python? Where did Python have
to build a measure by hand, and what formula and
divisor did it use?

Assumptions: Plot residuals against referrals and
against fitted values in both languages. Is there a
bend, a fan shape or a far point, and what can this
file not tell you about independence or about why
the far session differs?

Cross-check: Recompute the product of the two
slopes and compare it with R-squared. Then refit
without the most influential row in the other
language and compare every number line by line.
```

## Method-transfer prompt

```text
You are helping a non-statistics major in a CUHK
statistics course. Use only the synthetic teaching
file "transfer_library_synthetic.csv" (scoped: T10_8/transfer_library_synthetic.csv): 13 rows,
"member" (integer ID), "visits" (library visits in a
term, numeric, no missing-value code) and "books"
(books borrowed, numeric, no missing-value code).
Audit the regression of books on visits exactly as
in the clinic audit: print rows, missing count,
valid n and range first; report slope with units,
R-squared and adjusted R-squared; give leverage,
residual and Cook's distance for the most
influential row and both fits with and without it;
fit visits on books separately and check the slope
product against R-squared; never invert a slope.
Write runnable R code (base R) and Python code
(pandas, numpy). No randomness, so no seed is
needed; say so. Separate results, interpretation
and assumptions; no causal verbs. Follow the
five-clause prompt contract pasted above.
```

## Prompt card

```text
You are helping a [course/context] student. Use only
the [synthetic or approved open] file "[file]" with
[N] rows: "[x]" ([type, unit, missing code]) and
"[y]" ([type, unit, missing code]). Audit the
regression of [y] on [x]: slope with units is one
claim, R-squared with n and the x-range is another.
Write runnable R code (base R, lm, hatvalues,
cooks.distance) and Python code (pandas, numpy)
that print rows, missing count, valid n and range
first; report intercept, slope with units,
R-squared and adjusted R-squared separately; rescale
[y] to [new unit] and state the new slope and
R-squared; give leverage, residual and Cook's
distance for the most influential row and report
fits with and without it, deleting nothing from the
headline fit; fit [x] on [y] separately, report
both slopes and their product, never invert. State
whether a seed is needed. Check linearity, equal
variance, independence and far points, and say what
the code cannot check. Separate results,
interpretation and assumptions; no causal verbs.
Follow the five-clause contract pasted above.
```


---

## topics/W11/T11_1/prompts/prompts.md

# Topic 11.1 prompts (source only; students copy from the PDF appendix)

## contract

```text
Paste this five-clause contract first, then your task prompt.
1. Use only the attached file. Before any analysis, report the
rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not
execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment. Do not introduce thresholds, sources or figures
that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.
```

## adjusted_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/revision_seed111_synthetic.csv has 60
rows, one per student. Variables: student_id (ID), hours
(revision hours per week), prior (prior score in marks), score
(final score in marks). Missing values are blank cells.
Question: how does the hours slope change when prior is added
to the model? Write R code (base R, lm) and Python code
(pandas, statsmodels formula API) that first print the rows in
the file and the missing count in each column, then fit score
on hours alone and score on hours plus prior on the SAME
complete rows. Print n, every coefficient with its standard
error, the 95 percent confidence interval for the hours slope
in both models, and R-squared for both models. Name every
default you rely on. Check linearity and residual spread.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because nobody assigned the
hours. The five-clause prompt contract applies; paste it
first. There is no randomness, so no seed is needed. Use
only this synthetic file; upload nothing personal.
```

## fwl_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/revision_seed111_synthetic.csv has 60
rows: student_id (ID), hours (revision hours per week), prior
(prior score in marks), score (final score in marks). Missing
values are blank cells; use the complete rows only and say
how many they are.
Question: show what "holding prior fixed" does, by
partialling out. Write R code (base R, lm) and Python code
(pandas, statsmodels formula API) that first print rows and
missing counts, then regress hours on prior and score on
prior, save both sets of residuals, and regress the score
residuals on the hours residuals. Print that slope, both
residual standard deviations, their correlation, and the
adjusted hours coefficient from the full model, so I can see
they match. Also print fitted scores at prior 60 for 4 and 5
hours. State the standard deviation divisor each language
uses. Keep results, interpretation and assumptions separate.
Use no causal verbs; this is a comparison across rows, not an
intervention. The five-clause prompt contract applies; paste
it first. No randomness, so no seed is needed. Use only this
synthetic file; upload nothing personal.
```

## rows_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/revision_seed111_synthetic.csv has 60
rows: student_id (ID), hours (revision hours per week), prior
(prior score in marks), score (final score in marks). Missing
values are blank cells.
Question: exactly which rows does each model use? Write R
code (base R, lm) and Python code (pandas, statsmodels
formula API) that first print the rows in the file, the
missing count in each column, and how many rows are missing
both hours and prior. Then fit score on hours and score on
hours plus prior twice: once on the full file, relying on
each package default for missing rows, and once on the same
complete rows for both models. Print n and the hours slope
for all four fits, and state each package default for
missing rows by name. Explain in plain words why only the
same-rows comparison is fair. Keep results, interpretation
and assumptions separate. Use no causal verbs, because the
design is observational. The five-clause prompt contract
applies; paste it first. No randomness, so no seed is
needed. Use only this synthetic file; upload nothing
personal.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/rent_transfer_synthetic.csv has 48
rows, one per flat: flat_id (ID), area_sqft (floor area in
square feet), district (Hong Kong Island, Kowloon or New
Territories), rent_hkd (monthly rent in Hong Kong dollars).
There are no missing values.
Question: how does the area slope change when district is
added to the model? Write R code (base R, lm) and Python code
(pandas, statsmodels formula API) that first print rows and
missing cells, then fit rent on area alone and rent on area
plus district on the same rows. Print n, every coefficient
with its standard error, R-squared for both models, and say
which district is the reference level in each language and
why. Keep results, interpretation and assumptions separate.
Use no causal verbs; flats were not assigned to districts.
The five-clause prompt contract applies; paste it first. No
randomness, so no seed is needed. Use only this synthetic
file; upload nothing personal.
```

## followups

```text
Follow-up 1 (debug): "Here is the exact error message and the
line that caused it. Explain the cause and fix only that
line; do not change the rows, the method or any number."
Follow-up 2 (assumptions): "Check linearity, residual spread
and influential rows for the adjusted model. If a check
fails, name the problem, say what you would change, and
rerun on the same rows."
Follow-up 3 (defaults): "Which defaults did your code use for
missing rows, the intercept and the reference level, in R and
in Python? Rerun with the other choice where one exists and
show how each number changes."
Follow-up 4 (cross-check): "Repeat the analysis in the other
language on exactly the same rows, matching every default,
and explain any difference that remains."
Follow-up 5 (verbs): "Rewrite your interpretation with no
causal verbs. Keep every number, and state the rows and the
scope in the first sentence."
```

## prompt_card

```text
Prompt card: multiple regression and adjustment (Topic 11.1)
1. Paste the five-clause contract first.
2. Name the file, rows, variables, types, units, missing
   codes, and which rows will be analysed.
3. Name both models: crude and adjusted, same rows for both.
4. Ask for R (base R lm) and Python (pandas, statsmodels).
5. Print rows and missing counts per column first.
6. Print n, coefficients, standard errors, intervals with
   the method named, and R-squared for both models.
7. Name defaults: missing-row handling, intercept, reference
   level, standard deviation divisor.
8. Check linearity and residual spread; report what fails.
9. Keep results, interpretation and assumptions separate.
10. No causal verbs unless the design assigned treatment.
11. No randomness, so no seed is needed. Audit with
    C.R.O.S.S. before quoting any number.
```


---

## topics/W11/T11_2/prompts/prompts_11_2.md

# Topic 11.2 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompts and prompt card shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync
with content.tex; students copy from the slides.

## Weak prompt
Which faculty is best, and does tutoring help?

## Improved prompt (Part 1 of 2)
I am a non-statistics major analysing synthetic teaching data only, in
Copilot with my CUHK account. Paste the five-clause prompt contract
from Topic 1.9 before this prompt. File 1 is faculty_synthetic.csv
with n=90 rows: score is numeric exam score in points, hours is
numeric study hours per week, faculty is a text category with levels
Arts, Science and Medicine. There are no missing-value codes.
Question 1: fit score on faculty alone, then score on hours plus
faculty, with Arts named explicitly as the reference category.
Print n, missing counts and faculty counts first. Report the
coefficients with units, the predicted score at hours=6 for each
faculty, and Medicine minus Science with its standard error from
the covariance matrix. There is no randomness, so no seed is needed.

## Improved prompt (Part 2 of 2)
Continued, same synthetic data and CUHK Copilot account. File 2 is
tutoring_synthetic.csv with n=120 rows: score in points, hours in
study hours per week, tutored coded 1 for tutored and 0 otherwise;
no missing-value codes. Question 2: fit score on hours, tutored and
their interaction, keeping both lower-order terms. Print n, missing
counts and the tutored count first; report both slopes and the gap
at hours=2, 6 and 8. Please write R code (base R, lm) and Python
code (pandas, numpy, statsmodels formula API) for both questions,
naming every default, and check residual spread by group. Report
computed results, interpretation and assumptions in separate
sections, with no causal language: faculty and tutoring were not
assigned. Synthetic or approved open data only.

## Follow-up prompts
Follow-up 1: Refit with Medicine as the reference category and print
the largest change in any fitted value.
Follow-up 2: Centre hours at 6 and refit the interaction model, then
state in one sentence what the tutored coefficient now means.
Follow-up 3: Explain each line of the code, naming every default,
and say what changes if the levels are renamed so Science sorts
first.

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file]
with [n] rows; [outcome] is [type, unit], [x] is [type, unit], [group]
is a text category with levels [levels]; missing codes are [codes].
Fit [outcome] on [x], [group] and, if asked, their interaction,
keeping both lower-order terms and naming [reference] explicitly as
the reference category. Write R code (base R, lm) and Python code
(pandas, numpy, statsmodels formula API) that prints n, missing and
group counts first, states if a seed is needed (only with
randomness), checks residual spread by group and linearity,
then reports coefficients with units, predictions and gaps only at
stated values of [x], and any unprinted contrast with its standard
error. Separate results, interpretation and assumptions; no causal
language unless assigned. [Paste the Topic 1.4 contract.]


---

## topics/W11/T11_3/prompts/prompts_11_3.md

# Topic 11.3 prompts (source only; students copy from the slides)

## weak_prompt

```text
Does effort improve scores, and is treatment B better?
Adjust for everything in the files and tell me what to do.
```

## improved_prompt

```text
You are helping a non-statistics major in a CUHK statistics
course. Use only the synthetic teaching files described here;
do not invent rows, and do not use real student or patient
data. File 1 is "effort_prior_synthetic.csv" with 400 rows:
"id" (integer ID), "effort" (numeric study-effort index),
"prior" (numeric prior-attainment index, recorded before the
score) and "score" (numeric score). File 2 is
"hospital_recovery_synthetic.csv" with 450 rows: "id"
(integer ID), "treatment" (text, A or B), "severity" (text,
mild or severe, recorded before treatment) and "recovered"
(1 = recovered, 0 = not). Neither file has missing-value
codes; still print the row count and missing count for each
file first, and use identical rows for every model compared.
Question 1: fit score on effort, then score on effort and
prior, then prior on effort, all by least squares; report
both effort slopes, the prior slope, the delta slope, and
check numerically that short = long effort slope + prior
slope times delta. Question 2: tabulate recovery rates by
treatment within each severity stratum and pooled, standardise
both treatments to a 50/50 severity mix, and fit recovered on
treatment and severity, naming the reference level of each
factor. Classify every covariate as pre-treatment or not
before adjusting; do not adjust for any post-treatment
variable such as length of stay, and report the smallest
treatment-by-severity cell count as the overlap check.
Write runnable R code (base R, lm and tapply) and runnable
Python code (pandas and numpy) that print n and missing
counts first. There is no randomness in this task, so no
seed is needed; say so. Check linearity and functional form
(for example an added prior-squared term), overlap, and
state what the code cannot check: unmeasured confounding
and measurement error. Separate computed results,
interpretation and assumptions. Do not use causal language,
because neither design assigned the exposure. Follow the
five-clause prompt contract from Topic 1.4 pasted above
this prompt.
```

## followup_prompts

```text
Debug: "Here is the error message I got: [paste it]. Explain
what it means and give corrected code, showing what changed.
Did both models use exactly the same rows?"
Explain the defaults: "Explain each line. Which level does R
use as the reference for treatment and severity, how is the
same choice made in the Python design matrix, and where is
the intercept in each language?"
Standardise differently: "Now standardise both treatments to
the combined severity mix of the whole file instead of 50/50.
Show the new rates and say whether the gap changed."
Check assumptions: "Add a prior-squared term to the long
model and report its coefficient. What would a curved
confounding path do to the adjusted slope, and what can this
file not tell you about unmeasured confounding?"
Cross-check: "Recompute the short slope from the long slopes
and delta, and the pooled rates from the stratum rates and
weights. Do both identities hold to four decimals in R and
in Python?"
```

## transfer_prompt

```text
You are helping a non-statistics major in a CUHK statistics
course. Use only the synthetic teaching file
"coaching_transfer_synthetic.csv" with 180 rows: "id"
(integer ID), "coaching" (numeric coaching index),
"baseline" (numeric baseline index, recorded before
coaching) and "improvement" (numeric improvement score).
There are no missing-value codes; still print n and missing
counts first and use identical rows for every model. Fit
improvement on coaching, then improvement on coaching and
baseline, then baseline on coaching, by least squares in R
(base R, lm) and Python (pandas, numpy). Report both
coaching slopes, the baseline slope and delta, and check
that short = long coaching slope + baseline slope times
delta. There is no randomness, so no seed is needed; say
so. Check functional form and overlap, classify baseline
as pre-treatment or not, and state what adjustment cannot
fix here. Separate results, interpretation and assumptions;
no causal language. Follow the five-clause prompt contract
from Topic 1.9 pasted above this prompt.
```

## prompt_card

```text
You are helping a [course/context] student. Use only the
[synthetic or approved open] file "[file]" with [N] rows:
"[x]" ([type, unit, timing, missing code]), "[z]"
([type, unit, timing, missing code]) and "[y]" ([type,
unit, missing code]). Print n and missing counts first and
use identical rows for every model. Fit [y] on [x], then
[y] on [x] and [z], then [z] on [x] by least squares in R
(base R, lm) and Python (pandas, numpy); report both [x]
slopes, the [z] slope and delta, and check short = long
[x] slope + [z] slope times delta. If [x] or [z] is a
factor, also give stratum and pooled rates, standardised
rates with named weights, and the reference level of each
factor. Classify every covariate as pre-treatment or not;
never adjust for a mediator or a collider. State whether a
seed is needed (only if randomness is used). Check
functional form and overlap, and state what adjustment
cannot fix: unmeasured confounding and measurement error.
Separate results, interpretation and assumptions; no causal
language unless the design assigned the exposure. Follow
the five-clause prompt contract from Topic 1.4.
```


---

## topics/W11/T11_4/prompts/prompts_11_4.md

# Topic 11.4 prompts (source only; students copy from the slides)

Copy-ready plain-text files shown verbatim on the slides:

- `weak_prompt.txt` — weak prompt, shown only for contrast; do not use.
- `improved_prompt.txt` — improved prompt for `housing_synthetic.csv`
  (62 rows, `-99` missing, valid n = 60), pasted after the five-clause
  contract from Topic 1.4 into Copilot (CUHK account); synthetic or
  approved open data only.
- `followup_prompts.txt` — five follow-ups (debugging, defaults,
  assumptions, remedies, cross-check).
- `transfer_prompt.txt` — method-transfer prompt for
  `transfer_marketing_synthetic.csv` (n = 48).
- `prompt_card.txt` — reusable prompt card with blanks.

Code checked by running: `code/multicollinearity_11_4.R` (R 4.3.3, base R;
`car::vif` not run because package car is not installed in this
environment — the auxiliary-regression VIFs it would report are computed
directly) and `code/multicollinearity_11_4.py` (Python 3.12.3,
statsmodels 0.15.0, pandas 2.1.4, numpy 1.26.4). Verbatim outputs in
`outputs/`. No jamovi.


---

## topics/W11/T11_5/prompts/prompts.md

# Topic 11.5 prompts (Copilot, CUHK account; synthetic data only)

Source copy only; students copy the plain-text listings printed on the
slides and in the copy-ready prompts appendix at the end of the deck.

## Weak prompt (do not use)

See `weak_prompt.txt`. It names no file, rows, variables, units, models
or referees, and it invites the AI to crown a winner by R-squared alone.

## Improved prompt

See `improved_prompt.txt` (quiz_models_synthetic.csv, 120 rows; four
nested models on the same rows; adjusted R-squared, nested F tests, AIC,
BIC and 5-fold CV RMSE all requested), followed verbatim by
`five_clause_contract.txt` (Topic 1.4).

## Follow-up prompts

See `followup_prompts.txt` (sequential anova denominator; AIC/BIC
parameter counting; shuffled CV folds with seed 7).

## Method-transfer prompt (exercise)

See `transfer_prompt.txt` (transfer_delivery_synthetic.csv, 90 rows),
followed verbatim by the five-clause contract.

## Prompt card

See `prompt_card.txt`; fill in every bracket before pasting.


---

## topics/W11/T11_6/prompts/prompts.md

# Topic 11.6 prompts (source only; students use the slides)

- `weak_prompt.txt` — weak prompt, do not use.
- `improved_prompt.txt` — improved audit prompt, copy-ready on slides;
  append `five_clause_contract.txt` (Topic 1.4, verbatim) after it.
- `followup_prompts.txt` — three follow-up prompts.
- `transfer_prompt.txt` — method-transfer prompt for the workplace file;
  append the five-clause contract after it.
- `prompt_card.txt` — prompt card.


---

## topics/W11/T11_7/prompts/prompts.md

# Topic 11.7 prompts (Copilot, CUHK account; synthetic mock data only)

Source copy only; students copy the plain-text listings printed on the
slides and in the copy-ready prompts appendix. Use before any real
capstone results are seen: AI critiques the draft plan and dry-runs the
planned checks on a synthetic mock file; it does not write the plan,
invent data/results, or analyse real data.

## Weak prompt (do not use)

See `weak_prompt.txt`. It hands authorship to the tool, names no file,
rows, variables or referee, and invites a causal claim.

## Improved prompt

See `improved_prompt.txt` (capstone_synthetic.csv (scoped: T11_7/capstone_synthetic.csv), 240 rows, 170
complete cases), followed verbatim by `five_clause_contract.txt`
(Topic 1.4, where the contract is first taught;
Topic 1.9 revisits it).

## Follow-up prompts

See `followup_prompts.txt` (debug, explain the AIC default, assumptions
and plot, cross-check).

## Method-transfer prompt (Exercise 6)

See `transfer_prompt.txt` (transfer_library_synthetic.csv (scoped: T11_7/transfer_library_synthetic.csv), 180 rows,
118 complete cases), followed verbatim by the five-clause contract.

## Prompt card

See `prompt_card.txt`; fill in every bracket before pasting.


---

## topics/W11/T11_8/prompts/prompts.md

# Topic 11.8 prompts (source only; students copy from slides)

## weak_prompt

```text
Analyse my exam practice data and tell me if studying more
improves scores, and whether the model is good.
```

## improved_prompt

```text
You are helping me check a hand-worked exam debrief. Use only
the attached synthetic file exam_practice_synthetic.csv.
Dictionary: id = row number; hours = reported study hours per
week (numeric); prior = prior attainment score in points
(numeric); score = exam score in points (numeric), where the
value -999 codes a missing score. The file has 60 rows.
First print the number of rows read, the missing count in each
column, and the number of complete rows you will analyse.
Then write runnable code in R (base R only) and in Python
(pandas, numpy, scipy; no statsmodels) that: fits the crude
model score on hours and the adjusted model score on hours
and prior, on the same complete rows; prints both hours
slopes with standard errors; prints the 95 percent t interval
for the adjusted hours slope, naming the degrees of freedom;
prints R-squared, adjusted R-squared and the residual
standard deviation with its denominator; prints the variance
inflation factor for hours; and prints the largest absolute
standardised residual and the largest leverage.
State every default you rely on, including how missing rows
are dropped. There is no randomness, so no seed is needed.
Separate computed results, interpretation and assumptions.
Do not use causal language: hours were observed, not assigned.
Append the five-clause contract after this prompt.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts

```text
Follow-up 1 (debug the denominator): "Your residual standard
deviation used which denominator? Recompute it as the square
root of SSE divided by n minus p, print n and p, and say how
the numpy std default would differ."
Follow-up 2 (explain the adjustment): "The adjusted hours
slope is larger than the crude slope here. Explain, using the
sign of the correlation between hours and prior in this file,
why adjustment moved the slope that way, without causal
language."
Follow-up 3 (cross-check the interval): "Recompute the 95
percent interval for the adjusted slope by hand from the
printed estimate, standard error and t critical value, and
confirm it matches the code output to four decimals."
```

## transfer_prompt

```text
You are helping me check a hand-worked exam debrief on a new
synthetic file, transfer_exam_synthetic.csv. Dictionary: id =
row number; hours = reported study hours per week (numeric);
prior = prior attainment score in points (numeric); score =
exam score in points (numeric), where -999 codes a missing
score. The file has 48 rows.
First print the rows read, the missing count in each column,
and the complete rows analysed. Then write runnable code in R
(base R only) and in Python (pandas, numpy, scipy) that fits
score on hours, and score on hours and prior, on the same
complete rows; prints both hours slopes with standard errors;
the 95 percent t interval for the adjusted slope with its
degrees of freedom; R-squared, adjusted R-squared, the
residual standard deviation with its denominator; the
variance inflation factor for hours; and the largest absolute
standardised residual and largest leverage. State every
default, including how missing rows are dropped. There is no
randomness, so no seed is needed. Separate results,
interpretation and assumptions, and do not use causal
language. Append the five-clause contract after this prompt.
```

## prompt_card

```text
PROMPT CARD: checking a regression debrief (post-submission)
Role: "You are helping me check a hand-worked exam debrief."
File: [name], synthetic or approved open data only, [n] rows.
Dictionary: [each variable, type, units, missing-value code].
Print first: rows read, missing per column, complete rows.
Models: [crude] and [adjusted], on the same complete rows.
Report: slopes with standard errors, 95 percent t interval
with degrees of freedom, R-squared, adjusted R-squared,
residual standard deviation with denominator, variance
inflation factor, largest standardised residual and leverage.
Code: R (base R) and Python (pandas, numpy, scipy), runnable.
Defaults: state how missing rows are dropped and every
denominator. No randomness, so no seed is needed (or set one).
Separate results, interpretation and assumptions. No causal
language unless the treatment was assigned.
Then append the five-clause contract, word for word.
```


---

## topics/W12/T12_1/prompts/prediction_explanation_prompts.md

# Topic 12.1 prompts (source only; students copy from slides)

Synthetic teaching data only. Use your CUHK Copilot account. Each improved
prompt below begins with the five-clause prompt contract verbatim (Topic 1.4; revisited in Topic 1.9).
Shipped code checked by running: code/loss_compare.R/.py,
code/complexity_compare.R/.py, code/umbrella_compare.R/.py.
Verbatim outputs in outputs/. No jamovi.

## weak_prompt_loss.txt

```text
Which shuttle model is better? Analyse my errors and tell me the winner.
```

## improved_prompt_loss.txt

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

You are helping a non-statistics major in a CUHK statistics course.
Use only the synthetic teaching file "shuttle_errors_synthetic.csv"
described here; do not invent rows. The file has 6 rows and 3
columns: "journey" (integer ID), "err_a_min" (model A error in
minutes, numeric, -99 means missing) and "err_b_min" (model B error
in minutes, numeric, -99 means missing). Question: which model is
preferred under RMSE and which under MAE, on these held-out
journeys? Write runnable R code (base R only) and runnable Python
code (pandas and numpy, manual formulas, no scikit-learn) that: (1)
print rows read, missing count and valid n first, removing -99 codes
explicitly; (2) report RMSE with denominator n and MAE for each
model, in minutes; (3) also print the n-1 divisor root and the
standard deviation of the errors, naming each denominator or ddof
value, so I can see they are not RMSE; (4) check that RMSE is at
least MAE. There is no randomness in this task, so no seed is
needed; say so. State the assumption that these journeys represent
the journeys we will predict. Separate results, interpretation and
assumptions. Do not declare an overall winner and do not use causal
language.
```

## weak_prompt_complexity.txt

```text
Fit the best polynomial to my data and tell me how accurate it is.
```

## improved_prompt_complexity.txt

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

You are helping a non-statistics major in a CUHK statistics course.
Use only the synthetic teaching files
"complexity_train_synthetic.csv" (60 rows) and
"complexity_test_synthetic.csv" (2000 rows) described here; do not
invent rows. Each file has columns "x" (numeric, no missing code)
and "y" (numeric, no missing code). The data were generated with
seed 121 from a known quadratic truth plus noise with standard
deviation 1, but your code must fit the files as given. Question:
how do training RMSE and test RMSE change as polynomial degree rises
through 0, 1, 2, 3, 5, 8, 12 and 20? Write runnable R code (base R,
lm and predict) and runnable Python code (pandas and numpy polyfit)
that: (1) print train rows, test rows and missing counts first; (2)
fit each degree on the training file only and report training RMSE
and test RMSE with denominator n; (3) in R also report summary sigma
and name its denominator. Fitting is deterministic, so no seed is
needed in the fitting code; say so, and state seed 121 only as the
generation seed. Warn me that choosing the degree by the test curve
would spend the test set. Separate results, interpretation and
assumptions. Do not use causal language.
```

## weak_prompt_umbrella.txt

```text
Umbrellas predict wet pavements, so do umbrellas cause wet pavements?
```

## improved_prompt_umbrella.txt

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

You are helping a non-statistics major in a CUHK statistics course.
Use only the synthetic teaching file "umbrella_model_synthetic.csv"
described here; do not invent rows. The file has 8 rows and 4
columns: "rain", "umbrella" and "wet" (each 0 or 1) and "prob"
(joint probability of that combination, numeric, no missing code).
The model assumes rain is a common cause of umbrella and wet
pavement, with no arrow from umbrella to wet pavement. Question: how
well do umbrellas predict wet pavements, and what would handing out
umbrellas do? Write runnable R code (base R only) and runnable
Python code (pandas and numpy) that: (1) print rows read, missing
count and the sum of prob first; (2) compute the probability of wet
given umbrella equals 1 and given umbrella equals 0, and their
difference, labelled the predictive contrast; (3) compute the
overall probability of wet and state the intervention probability
under the stated model, labelled the causal contrast. There is no
randomness in this task, so no seed is needed; say so. Separate
results, interpretation and assumptions, and name the no-arrow
assumption as an assumption, not a finding. Do not write that
umbrellas cause wet pavements.
```

## followup_prompts.txt

```text
Loss debug: "Here is the error message I got: [paste it]. Explain
what it means and give corrected code, showing what changed. Did the
-99 missing code reach the RMSE?"
Loss defaults: "Explain each line. Why is RMSE not the standard
deviation of the errors, and which denominator or ddof value did
each printed number use?"
Complexity assumptions: "For degrees 2 and 20, compare training
RMSE, test RMSE and R summary sigma. Which denominator does each
use, and why must I not choose the degree from the test curve?"
Umbrella wording: "Rewrite this claim in predictive language only:
umbrella sales cause wet pavements, contrast 0.48. Then state the
causal contrast under the model and the assumption it rests on."
Cross-check: "Recompute one RMSE by hand from the squared errors and
one conditional probability from the joint probabilities. Do the
hand values match the code output to four decimals?"
```

## transfer_prompt.txt

```text
Modify the improved loss prompt for the file
"transfer_ferry_errors_synthetic.csv": 8 synthetic held-out ferry
journeys, columns "journey", "err_e_min" and "err_f_min" (errors in
minutes, numeric, no missing-value code). Run the generated code in
both R and Python and report valid n, RMSE with denominator n and
MAE for each model, and the standard deviation of each error column
with its denominator or ddof named. State which model each loss
prefers and do not declare an overall winner. Name one default
difference between the languages, state one assumption about future
journeys, and finish with a one-sentence C.R.O.S.S. audit.
```

## prompt_card.txt

```text
You are helping a [course/context] student. Paste the five-clause
contract first, word for word. Use only the [synthetic or approved
open] file "[file]" with [N] rows: "[columns, types, units, missing
codes]". My question is [prediction / association / causal], and the
claim I want is [state it]. Write runnable R code (base R) and
Python code (pandas, numpy) that print rows, missing counts and
valid n first; compute [named loss or contrast] with every
denominator named; and check [RMSE at least MAE / probabilities sum
to 1 / training rows only used for fitting]. State whether a seed is
needed and why. Separate results, interpretation and assumptions. Do
not declare an overall winner without naming the loss, do not choose
complexity from the test set, and do not use causal language unless
the design assigned the treatment.
```


---

## topics/W12/T12_2/prompts/validation_prompts.md

# Topic 12.2 prompts (source only; students copy from slides)

Weak, contract, improved, follow-up, transfer prompts and prompt card are in the accompanying .txt files, reproduced verbatim on the slides and appendix.


---

## topics/W12/T12_3/prompts/prompts.md

# Topic 12.3 prompts (source file; students copy from the slides)

## Weak fraud prompt (do not use)

```text
Is my fraud model good? It is 93 percent accurate. Tell me
whether the bank should deploy it.
```

## Improved fraud prompt

```text
You are a statistics tutor helping me check a classification
model. Use Copilot with my CUHK account and only the attached
synthetic file fraud_synthetic.csv. Do not use any real data.
The file has 1000 rows, one per synthetic transaction, and
three columns: actual (1 = fraud, 0 = genuine; this is the
positive class), flagged_loose (1 = alert at a loose
threshold, 0 = no alert) and flagged_strict (1 = alert at a
stricter threshold, 0 = no alert). There are no missing-value
codes; report any missing values you find instead of dropping
rows silently.
First print the rows and columns you read, the missing values
in each column, and the number of actual frauds. Then, for
each threshold, report the four counts TP, FN, FP and TN and
the number of alerts, and check that they sum to 1000.
Then report accuracy, precision, recall, specificity,
balanced accuracy and F1, each with its denominator written
out in words, for example "of alerts" or "of actual fraud".
Also report the majority-class baseline that flags nobody:
its accuracy, recall and balanced accuracy, and say why its
precision is undefined. Do not call recall "accuracy".
Assume a missed fraud costs 20 times a false alarm, and
report the total cost of each threshold in false-alarm units.
Write runnable code in R (base R only) and in Python (pandas
and numpy), and show the actual output of each. There is no
randomness in this task, so no seed is needed. State how
missing values would be handled in each language.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, and do not
recommend deployment from these synthetic rows alone.
Append the five-clause contract from Topic 1.4 (revisited in Topic 1.9) after this
prompt and follow it.
```

## Weak delivery prompt (do not use)

```text
My delivery model has RMSE 14. Is that good? Predict how
long my next order will take.
```

## Improved delivery prompt

```text
You are a statistics tutor helping me check a prediction
model. Use Copilot with my CUHK account and only the two
attached synthetic files. Do not use any real data.
File 1 is delivery_train_synthetic.csv: 40 rows, one per
synthetic Sha Tin food-delivery order, one column called
minutes (delivery time in minutes, a number). File 2 is
delivery_test_synthetic.csv: 50 held-out rows with columns
actual_minutes and predicted_minutes, both in minutes.
There are no missing-value codes; report any missing values
you find instead of dropping rows silently.
First print the rows you read from each file and the missing
values in each column. Then compute the training mean and
the training median in minutes.
On the same 50 test rows, report for three predictors --
always the training mean, always the training median, and
the model predictions -- the SSE, the RMSE and the MAE, all
in minutes where the unit applies. Define RMSE with
denominator n, the number of test rows, and say so.
Report the skill score 1 minus SSE(model) divided by
SSE(mean baseline), and state in one sentence what it does
and does not mean. Do not call it a percentage of variance
explained.
Write runnable code in R (base R only) and in Python (pandas
and numpy), and show the actual output of each. State the
standard-deviation denominator each language uses by
default. There is no randomness in this task, so no seed is
needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, and do not
predict my next order from these synthetic rows.
Append the five-clause contract from Topic 1.4 (revisited in Topic 1.9) after this
prompt and follow it.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Fraud follow-up prompts

```text
Follow-up 1: Repeat the loose-threshold calculation with
genuine transactions as the positive class. Which rate from
the first run does the new precision equal, and why?
Follow-up 2: The cost ratio was assumed, not measured.
Recompute both threshold costs if a missed fraud costs 5
times a false alarm, and state which threshold wins now.
Follow-up 3: Add 9000 genuine transactions that are all
correctly passed. Which of accuracy, precision, recall and
F1 change, and which stay exactly the same? Show the counts.
```

## Delivery follow-up prompts

```text
Follow-up 1: List the three largest model residuals in
minutes, with their signs. How much of the model SSE do
those three rows contribute?
Follow-up 2: Replace the mean baseline with the median
baseline everywhere. Which of RMSE and MAE change, and what
does that say about which baseline each metric rewards?
Follow-up 3: Recompute the RMSE with denominator n minus 1
instead of n. How much does the headline number move, and
which denominator should a test-set RMSE use? Explain.
```

## Method-transfer prompt (Exercise 5)

```text
You are a statistics tutor helping me check a classification
model. Use Copilot with my CUHK account and only the attached
synthetic file transfer_noshow_synthetic.csv. Do not use any
real data.
The file has 800 rows, one per synthetic library seat
booking, and two columns: actual (1 = the student did not
show up, 0 = the student showed up; no-show is the positive
class) and flagged (1 = the system flagged the booking as a
likely no-show, 0 = not flagged). There are no missing-value
codes; report any missing values you find instead of dropping
rows silently.
First print the rows and columns you read, the missing
values in each column, and the number of actual no-shows.
Then report the four counts TP, FN, FP and TN and the number
of flags, and check that they sum to 800.
Then report accuracy, precision, recall, specificity,
balanced accuracy and F1, each with its denominator written
out in words. Also report the majority-class baseline that
flags nobody, on the same rows.
Write runnable code in R (base R only) and in Python
(pandas), and show the actual output of each. State one
default or missing-value difference between the two
languages. There is no randomness in this task, so no seed
is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language. Finish with
a one-sentence C.R.O.S.S. audit of your own output.
Append the five-clause contract from Topic 1.4 (revisited in Topic 1.9) after this
prompt and follow it.
```

## Prompt card: baselines and metrics

```text
PROMPT CARD: BASELINES AND METRICS
Fill in every bracket before pasting into Copilot (CUHK
account), with a synthetic or approved open file attached.
1. Role and file: "You are a statistics tutor. Use only the
attached file [name], [n] rows, one row per [unit]. Columns:
[name, meaning, type, unit, missing codes]. The positive
class is [event], coded [value]."
2. Counts first: "Print rows read, missing per column, and
the number of actual positives. Report TP, FN, FP, TN and
check they sum to n before quoting any rate."
3. Denominators: "Report accuracy, precision, recall,
specificity, balanced accuracy and F1, each with its
denominator in words. Never call recall accuracy."
4. Baseline: "Report the majority-class baseline (or the
training-mean and training-median baselines for a numeric
outcome) on the same rows, next to the model score."
5. Costs and units: "Assume [cost ratio or unit] and report
the total cost, or RMSE and MAE in outcome units with
denominator n stated."
6. Code: "Give runnable R (base R) and Python (pandas,
numpy) code with actual output. State missing-value and
standard-deviation defaults. No randomness, so no seed is
needed [or: set seed ...]."
7. Scope: "Separate results, interpretation and assumptions.
No causal language. No deployment claim from synthetic rows.
End with a one-sentence C.R.O.S.S. audit."
Then append the five-clause contract from Topic 1.4 (revisited in Topic 1.9).
```


---

## topics/W12/T12_4/prompts/prompts.md

# Topic 12.4 prompts (source files; students copy from slides)

## weak_prompt

```text
Here is a fraud file. How accurate is the model, and should we deploy it?
```

## improved_prompt

```text
You are helping me audit a vendor claim, not sell the model. I am a
statistics student checking the claim "98% accurate and ready to deploy"
on the attached file payments_synthetic.csv (synthetic teaching data,
10000 rows). Columns: transaction_id (integer id), amount_hkd (numeric,
Hong Kong dollars), hour (integer 0-23), actual_fraud (0/1 outcome),
flagged (0/1 vendor alert), flagged_low (0/1 alert at a lower
threshold), refund_issued (0/1). No missing-value codes are used; report
any missing values you find.
First print the number of rows, the column names and types, and the
missing count in each column. Then, for the flagged column, compute the
confusion matrix and, with every denominator written out, the accuracy,
recall, precision, specificity and balanced accuracy. Also compute the
majority-baseline accuracy of flagging no one, and the number of alerts.
Give runnable code in R (base R only) and in Python (pandas), and show
the output of each. There is no randomness in these counts, so no seed
is needed. Check and state these assumptions: each row is one
transaction, the outcome is known for every row, and no column is used
before it could exist at decision time. List any column that could only
be known after the outcome, and say why.
Keep computed results, interpretation and assumptions in separate
sections. Do not recommend deployment, and do not use causal language.
Then append the five-clause contract below and follow it.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts

```text
Follow-up 1 (leakage hunt): Repeat the same metrics using refund_issued
as if it were the alert column, then using flagged again. Explain in
two sentences why the first set of numbers must not be quoted as model
performance, referring to when a refund can be issued.
Follow-up 2 (threshold and cost): Repeat the metrics for flagged_low.
Then price three rules - flag no one, flagged, flagged_low - when a
missed fraud costs 50 times one false alarm. Report alerts and cost
beside accuracy, and state which ranking changes.
Follow-up 3 (explain the baseline): Explain, using the prevalence in
this file, how a model can be 98% accurate yet worse than flagging no
one. Show the arithmetic with the counts, not only percentages.
```

## transfer_prompt

```text
You are helping me audit a screening claim. The attached file
hk_parcel_screening_synthetic.csv is synthetic teaching data with 5000
rows, one per parcel. Columns: parcel_id (integer id), weight_kg
(numeric, kilograms), damaged (0/1 outcome), flagged (0/1 screening
alert), claim_paid (0/1). No missing-value codes are used; report any
missing values you find.
First print the number of rows, the column names and types, and the
missing count in each column. Then compute the confusion matrix for
flagged and, with every denominator written out, the accuracy, recall,
precision, specificity and balanced accuracy, plus the
majority-baseline accuracy of flagging no parcel and the number of
alerts. Also repeat the metrics using claim_paid as if it were the
alert, and state whether claim_paid could exist at screening time.
Give runnable code in R (base R only) and in Python (pandas), and show
the output of each. There is no randomness in these counts, so no seed
is needed. Keep computed results, interpretation and assumptions in
separate sections. Do not recommend adoption, and do not use causal
language. Then append the five-clause contract and follow it.
```

## prompt_card

```text
Audit any "x% accurate" claim. Fill in every bracket, then append the
five-clause contract.
You are helping me audit a claim, not sell the model. File: [file name],
[synthetic / approved open] data, [n] rows, one row per [unit].
Columns: [name (type, unit or coding), ...]. Missing codes: [none /
list]. Outcome: [column]. Alert column: [column].
First print rows, columns, types and missing counts. Then compute the
confusion matrix and, denominators written out: accuracy, recall,
precision, specificity, balanced accuracy, majority-baseline accuracy,
and the number of alerts. List any column that could only be known
after the outcome, and say why. If a second threshold or a cost ratio
is given, price every rule and report alerts beside accuracy.
Give runnable R (base R) and Python (pandas) code with its output.
No randomness in counts, so no seed is needed [or: set seed ...].
Separate results, interpretation and assumptions. No deployment
recommendation. No causal language unless the design supports it.
```


---

## topics/W12/T12_5/prompts/prompts.md

# Topic 12.5 copy-ready prompts (source files; students copy from slides)

## weak_prompt
```text
Is this shortlisting tool fair? Analyse the data and tell me
whether it discriminates against Group B.
```

## improved_prompt
```text
You are helping a statistics student audit a shortlisting tool.
Use Copilot with my CUHK account and only the attached file,
which is synthetic teaching data.
File: shortlist_synthetic.csv, 2000 rows, one row per applicant.
Columns: group (text, "A" or "B", 1000 rows each), qualified
(0 or 1, the true qualification status), flagged (0 or 1,
whether the tool shortlisted the applicant). No units apply.
Missing values are coded as empty cells; report them first.
Question: by group, what are the base rate, sensitivity,
false positive rate, precision and selection rate, and which
of equalised odds, predictive parity and selection-rate parity
hold? Use these definitions exactly; do not substitute others.
Write runnable code in R (base R only) and in Python (pandas).
Each program must first print the number of rows and the
number of missing values, then print the counts TP, FN, FP
and TN by group, then the five rates with denominators shown.
Also print a Wald 95 percent confidence interval (normal
approximation, no continuity correction) for the sensitivity
and the precision in each group. There is no randomness in
this task, so no seed is needed. Check and state the
assumption that rows are independent applicants.
Report computed results, interpretation and assumptions in
separate sections. Do not use causal language. Do not use
the word "fair" without naming the definition, and do not
cite any law or threshold that is not in this prompt.
```

## five_clause_contract
```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts
```text
Follow-up 1 (price the alternatives): Holding Group B
sensitivity at 80 percent, compute the false positive rate
and precision if selection-rate parity is forced, and the
selection rate if predictive parity is forced. Show the
arithmetic, not just the answers.
Follow-up 2 (defaults): In R, prop.test applies a Yates
continuity correction by default. Recompute the interval
for the sensitivity difference with and without that
correction, and state which interval you are reporting.
Follow-up 3 (explain): Explain in two sentences why equal
sensitivity and equal false positive rates do not imply
equal precision when base rates differ. Use the posterior
odds formula and our numbers.
```

## transfer_prompt
```text
Adapt the previous prompt to a new file,
screening_transfer_synthetic.csv, 2000 rows, one row per
person screened. Columns: district (text, "X" or "Y", 1000
rows each), case (0 or 1, true case status), referred (0 or
1, whether the programme referred the person). Missing
values are empty cells; report rows and missing first.
By district, report the base rate, sensitivity, false
positive rate, precision and selection rate with
denominators, in R (base R) and Python (pandas), then state
separately whether equalised odds, predictive parity and
selection-rate parity hold. No randomness, so no seed is
needed. Keep results, interpretation and assumptions
separate, use no causal language, and never write "fair"
without naming the definition.
```

## prompt_card
```text
PROMPT CARD: auditing a classifier for fairness
1. Name the definitions yourself: equalised odds,
   predictive parity, selection-rate parity.
2. Give the file, rows, columns, types and missing codes;
   demand rows and missing values first.
3. Demand counts (TP, FN, FP, TN) before rates, and every
   rate with its denominator, by group.
4. Ask for R and Python code, packages named, and a named
   interval method (for example Wald, no correction).
5. Forbid the unqualified word "fair", causal language,
   and any law or threshold not in your prompt.
6. Price each parity before choosing one; then audit the
   output with C.R.O.S.S. before you believe it.
```


---

## topics/W12/T12_6/prompts/prompts.md

# Topic 12.6 prompts (source only; students copy from the slides)

## Five-clause contract (paste first)

1. Use only the attached file. Before any analysis, report the rows
and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment.
Do not introduce thresholds, sources or figures that are not in the
file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## sampling: weak prompt (do not use)

Analyse this canteen survey file and tell me how dissatisfied CUHK
diners are.

## sampling: improved prompt

I am a student auditing sampling bias in a statistics lab. Use
Copilot with my CUHK account and only the attached synthetic
teaching file. The file is canteen_file_synthetic.csv with 5200
rows, one row per recorded diner. Columns: diner_id (text ID),
dissatisfied (0 or 1), selection_prob (probability that a diner
like this was recorded, 0.80 or 0.40) and weight (the reciprocal
of selection_prob). There are no missing-value codes; a blank
would mean missing and must be reported, not treated as zero.
Question: what share of the recorded file is dissatisfied, and
what share do we estimate for the population after
inverse-probability reweighting with the supplied weights?
Please write R code (base R only) and Python code (pandas and
numpy) that work in this order. First print the number of rows
and the missing values in each column. Then print the count of
dissatisfied rows, the unweighted file share, the weighted share
and the sum of the weights. Check that every weight equals the
reciprocal of its selection_prob and that no selection_prob is
zero. State explicitly which rows each number used. There is no
randomness,
so no seed is needed. Report computed results, interpretation and
assumptions in separate sections. Do not use causal language: nobody
assigned the groups, the labels or the selection. End with three
checks a human should perform before trusting this output.

## sampling: follow-ups

Follow-up 1: Rerun the same code but ignore the weight column.
Print the share you get and state in one sentence which
population that number describes.
Follow-up 2: Print the two distinct weights and how many rows
carry each one. Explain why the satisfied rows receive the
larger weight.
Follow-up 3: Suppose the selection probabilities were unknown.
List what extra data, collected outside this file, would let us
estimate them, and say why the file alone cannot.

## label: weak prompt (do not use)

Compare the two districts in this file and tell me which district
has the bigger problem.

## label: improved prompt

I am a student auditing label bias in a statistics lab. Use
Copilot with my CUHK account and only the attached synthetic
teaching file. The file is district_labels_synthetic.csv with
2000 rows, one row per case. Columns: case_id (text ID),
district (text, A or B), true_y (0 or 1, the true outcome, known
only because this is a synthetic teaching file) and labelled_y
(0 or 1, the recorded label). There are no missing-value codes;
a blank would mean missing and must be reported, not treated as
zero.
Question: how do the true rate, the labelled rate, the detection
probability among true cases and the false-label rate among
non-cases compare between the two districts?
Please write R code (base R only) and Python code (pandas) that
work in this order. First print the number of rows and the
missing values in each column. Then, separately for each
district, print n, the true rate, the labelled rate, the
detection probability and the false-label rate, and finally the
ratio of the two labelled rates. Check that each district has
the same n before comparing rates. State explicitly which rows each
number used. There is no randomness,
so no seed is needed. Report computed results, interpretation and
assumptions in separate sections. Do not use causal language: nobody
assigned the groups, the labels or the selection. End with three
checks a human should perform before trusting this output.

## label: follow-ups

Follow-up 1: Rerun using labelled_y only, as a real file would
force us to do. Print the two labelled rates and their ratio,
and state what you can no longer check.
Follow-up 2: Print the detection probability in each district
and the ratio of the detection probabilities. Compare it with
the labelled-rate ratio and explain the difference in one
sentence.
Follow-up 3: Set the false-label rate to zero in a copy of the
calculation and print the labelled rates. State which gap
remains and why.

## proxy: weak prompt (do not use)

I removed the group column, so check that this selection rule is
fair.

## proxy: improved prompt

I am a student auditing proxy variables in a statistics lab.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is proxy_rule_synthetic.csv
with 1000 rows, one row per applicant. Columns: applicant_id
(text ID), group (text, A or B, kept only for the audit and not
used by the rule), proxy_z (0 or 1) and selected (0 or 1, equal
to proxy_z under the rule being audited). There are no
missing-value codes; a blank would mean missing and must be
reported, not treated as zero.
Question: what selection rate does this proxy-only rule produce
in each group, what is the ratio of the two rates, and what
share of the proxy_z equals 1 rows belong to group A?
Please write R code (base R only) and Python code (pandas) that
work in this order. First print the number of rows and the
missing values in each column. Then print, for each group, the
selected count, the group n and the selection rate, then the
rate ratio, then the group share among proxy_z equals 1 rows.
Check that selected equals proxy_z on every row. State explicitly
which rows each number used. There is no randomness,
so no seed is needed. Report computed results, interpretation and
assumptions in separate sections. Do not use causal language: nobody
assigned the groups, the labels or the selection. End with three
checks a human should perform before trusting this output.

## proxy: follow-ups

Follow-up 1: Print the cross-tabulation of group by selected
with row percentages, then with column percentages. State
which table answers the selection-rate question and why.
Follow-up 2: Suppose proxy_z equalled 1 for 50 percent of each
group. Print the selection rates and ratio under that change
and state what made the difference.
Follow-up 3: List three further columns a real file might
contain that could act as proxies, and say how you would audit
each one with the same code.

## loop: weak prompt (do not use)

Simulate this feedback loop and tell me where the attention ends up.

## loop: improved prompt

I am a student auditing a feedback loop in a statistics lab.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is
feedback_loop_synthetic.csv with 5 rows, one row per round.
Columns: round (integer 0 to 4) and attention_share (a
proportion between 0 and 1). There are no missing-value codes;
a blank would mean missing and must be reported, not treated as
zero. The updating rule is an assumption, not a measurement:
the next share is the squared current share divided by the sum
of the squared current share and the squared remaining share.
Question: starting from an attention share of 0.60, what share
does the rule produce in rounds 1 to 4, and does it match the
shipped file?
Please write R code (base R only) and Python code (pandas) that
work in this order. First print the number of rows and the
missing values in each column. Then iterate the rule from 0.60,
printing the share each round to four decimal places, and check
the final value against the file. State that the exponent in
the rule is stipulated. State explicitly which rows each number
used. There is no randomness,
so no seed is needed. Report computed results, interpretation and
assumptions in separate sections. Do not use causal language: nobody
assigned the groups, the labels or the selection. End with three
checks a human should perform before trusting this output.

## loop: follow-ups

Follow-up 1: Rerun the iteration starting from 0.40 instead of
0.60. Print the shares each round and state the symmetry you
observe.
Follow-up 2: Rerun starting from exactly 0.50. Print the shares
and explain in one sentence why nothing moves.
Follow-up 3: Replace the squared share in the rule with the
share itself, so the update is proportional. Print the shares
and state which assumption was driving the runaway.

## Transfer prompt

I am a student transferring a sampling-bias audit to a new
synthetic teaching file. Use Copilot with my CUHK account and
only the attached synthetic file. The file is
clinic_file_synthetic.csv with 2300 rows, one row per recorded
respondent. Columns: respondent_id (text ID), dissatisfied
(0 or 1), selection_prob (0.75 or 0.35) and weight (the
reciprocal of selection_prob). There are no missing-value
codes; a blank would mean missing and must be reported.
Question: what share of the recorded file is dissatisfied, and
what share do we estimate after inverse-probability
reweighting?
Please write R code (base R only) and Python code (pandas and
numpy). First print the rows and missing values per column,
then the dissatisfied count, the unweighted share, the weighted
share and the sum of the weights. Check every weight against
its selection_prob. State explicitly which rows each number used.
There is no randomness,
so no seed is needed. Report computed results, interpretation and
assumptions in separate sections. Do not use causal language: nobody
assigned the groups, the labels or the selection. End with three
checks a human should perform before trusting this output.

## Prompt card

Prompt card: audit the bias before you quote the rate
1. Ask who is in the file: print n, missing per column and the
   selection mechanism before any rate is quoted.
2. Separate the true outcome from the recorded label; print
   detection and false-label rates by group when you can.
3. Audit selection rates by group even when group was deleted;
   a proxy can carry the group information for you.
4. Ask whether predictions created the next file; state the
   updating rule as an assumption, never as a measurement.
5. Reweight only with positive, known or estimable selection
   probabilities, and say where those probabilities came from.
6. No causal language unless the design assigned the
   treatment; end with three human checks.


---

## topics/W12/T12_7/prompts/prompts.md

# Topic 12.7 prompts (source copies; students copy from the slides)

## Weak prompt

```text
"The vendor says the model is 90 percent accurate in both
groups and therefore fair. Check the attached data and tell
me if the model is fair."
```

## Improved prompt

```text
You are helping a statistics student audit a screening model.
Use Copilot with my CUHK account and only the attached file,
which is synthetic teaching data.
File: screening_audit_synthetic.csv, 2000 rows, one row per
person. Columns: group (text, "A" or "B", 1000 rows each),
condition (0 or 1, the true condition status), flagged
(0 or 1, whether the model flagged the person). No units
apply. Missing values are coded as empty cells; report them
first.
Question: by group, what are the prevalence, accuracy, true
positive rate, false positive rate, positive predictive
value and selection rate? Then state, for each of equalised
odds, predictive parity and demographic parity, whether it
holds, using those definitions exactly.
Write runnable code in R (base R only) and in Python
(pandas). Each program must first print the number of rows
and the number of missing values, then print the counts TP,
FN, FP and TN by group, then the six rates with denominators
shown. Also print a Wald 95 percent confidence interval
(normal approximation, no continuity correction) for the
positive predictive value in each group. There is no
randomness in this task, so no seed is needed. Check and
state the assumptions that rows are independent people and
that sensitivity and specificity were transported from the
design setting to this file.
Report computed results, interpretation and assumptions in
separate sections. Do not use causal language. Do not use
the word "fair" without naming the criterion, and do not
cite any law, threshold or policy that is not in this prompt.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
Follow-up 1 (prevalence sweep): "Keeping sensitivity and
specificity at 0.90, print the positive predictive value at
prevalences 0.05, 0.10, 0.25 and 0.50, with code. State the
formula you used and check it against the file figures."
Follow-up 2 (defaults): "Your R interval for the difference
in positive predictive value used a default correction.
Name it, rerun without it, and explain in two sentences
which interval matches the Wald method I asked for."
Follow-up 3 (burden): "Rewrite the interpretation for a
flagged person in group B: out of every 180 flagged people
like them, how many are false flags? Use counts, name the
criterion, and do not use the word fair on its own."
```

## Prompt card

```text
Prompt card: auditing "equally accurate, therefore fair"
1. Attach the synthetic file; name rows, columns, types,
   units and missing-value codes; ask for rows and missing
   values first.
2. Ask for TP, FN, FP, TN by group before any rate, then
   prevalence, accuracy, TPR, FPR, PPV and selection with
   denominators, in R (base R) and Python (pandas).
3. Name the interval method (Wald 95 percent, no continuity
   correction); state transport and independence assumptions.
4. Forbid the word "fair" without a named criterion, causal
   language, and invented laws, thresholds or policies.
5. Separate results, interpretation and assumptions; append
   the five-clause contract; audit with C.R.O.S.S.
```

## Method-transfer prompt

```text
You are helping a statistics student audit an early-alert
flag for tutorial support. Use Copilot with my CUHK account
and only the attached file, which is synthetic teaching data.
File: transfer_synthetic.csv (scoped: T12_7/transfer_synthetic.csv), 1600 rows, one row per student.
Columns: faculty (text, "X" or "Y", 800 rows each),
needs_support (0 or 1, the true need status), flagged
(0 or 1, whether the system flagged the student). No units
apply. Missing values are coded as empty cells; report them
first.
Question: by faculty, what are the prevalence, accuracy, true
positive rate, false positive rate, positive predictive
value and selection rate? Then state, for each of equalised
odds, predictive parity and demographic parity, whether it
holds, using those definitions exactly.
Write runnable code in R (base R only) and in Python
(pandas). Each program must first print the number of rows
and the number of missing values, then print the counts TP,
FN, FP and TN by faculty, then the six rates with
denominators shown. There is no randomness in this task, so
no seed is needed. Check and state the assumption that rows
are independent students.
Report computed results, interpretation and assumptions in
separate sections. Do not use causal language. Do not use
the word "fair" without naming the criterion, and do not
cite any law, threshold or policy that is not in this prompt.
```


---

## topics/W12/T12_8/prompts/prompts.md

# Topic 12.8 prompts (source only; students copy from the slides)

## weak_prompt

```text
Did Block D work? Analyse the gains file and tell me if the
improvement is significant.
```

## improved_prompt

```text
I am a student checking my submitted Block D post-check in the
debrief, after submission. Use Copilot with my CUHK account and
only the attached synthetic teaching file. The file is
postcheck_gains_synthetic.csv (scoped: T12_8/postcheck_gains_synthetic.csv) with 45 rows, one row per starter.
Columns: learner_id (text ID) and gain_points (numeric paired
gain in percentage points). The value -999 means missing because
the learner did not complete the post-check; it is not a real
gain. Question: what is the mean gain among completers, with a
95 percent one-sample t confidence interval, and what is the
attrition rate among starters? Please write R code (base R only)
and Python code (pandas, numpy, scipy) that first prints the
number of starters, completers and missing values, then computes
the mean, the standard deviation with its denominator stated,
the quartiles with the quantile method stated, and the t
interval. There is no randomness, so no seed is needed. Check
the assumptions you can check from the file and say which you
cannot check, including the unequated forms and why learners
left. Report computed results, interpretation and assumptions
in separate sections. Do not claim Block D caused any gain:
there is no comparison group, and completers are not starters.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the starter,
completer and missing counts again.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator and the quantile
method in each language.
3. Plot a histogram of the completer gains with the bin width
stated, and mark the mean and the t interval on it. Do not plot
the -999 missing-value code as data.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every number,
and list any default that makes the two outputs differ.
5. Rewrite your interpretation so it describes completers only,
states the attrition and the unequated forms, and makes no
causal claim about Block D.
```

## transfer_prompt

```text
I am a student checking a new synthetic cohort in the debrief,
after submission. Use Copilot with my CUHK account and only the
attached synthetic teaching file. The file is
transfer_gains_synthetic.csv (scoped: T12_8/transfer_gains_synthetic.csv) with 52 rows, one row per starter.
Columns: learner_id (text ID) and gain_points (numeric paired
gain in percentage points). The value -999 means missing because
the learner did not complete the post-check; it is not a real
gain. Question: what is the mean gain among completers, with a
95 percent one-sample t confidence interval, and what is the
attrition rate among starters? Please write R code (base R only)
and Python code (pandas, numpy, scipy) that first prints the
number of starters, completers and missing values, then computes
the mean, the standard deviation with its denominator stated,
the quartiles with the quantile method stated, and the t
interval. There is no randomness, so no seed is needed. Check
the assumptions you can check from the file and say which you
cannot check. Report computed results, interpretation and
assumptions in separate sections. Do not claim any teaching
caused the gain: there is no comparison group.
```

## prompt_card

```text
PROMPT CARD: checking a post-check gain after submission (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account, after submission.
Data dictionary: [n] rows, one row per [unit]; columns [names,
types, units]; missing-value code [code] means [meaning], never data.
Question and method: [estimand], by [named method, e.g. one-sample
t interval for the mean paired gain]; report attrition separately.
Code: R ([packages]) and Python ([packages]); print starters,
completers and missing counts first; state every default (sd
denominator, quantile type).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked, e.g. unequated forms. Separate results, interpretation
and assumptions.
Scope: no causal language unless the design assigned treatment;
describe completers as completers, not as all starters.
Then append the five-clause contract, word for word.
```


---

## topics/W13/T13_1/prompts/prompts.md

# Topic 13.1 prompts (Copilot, CUHK account; synthetic data only)

Source copy only; students copy the plain-text listings printed on the
slides and in the copy-ready prompts appendix. The weak prompt is shown
for diagnosis only and must not be used as a model.

## Weak prompt (do not use)
See `weak_prompt.txt`: it embeds the verdict ("Confirm that ... raise")
and never says what a blank quiz score means, inviting H4 and H1.

## Improved prompt
See `improved_prompt.txt` (study_hours_synthetic.csv (scoped: T13_1/study_hours_synthetic.csv), 40 rows;
quiz_synthetic.csv (scoped: T13_1/quiz_synthetic.csv), 20 rows with 2 blanks), followed verbatim by
`five_clause_contract.txt`.

## Follow-up prompts
See `followup_prompts.txt` (frame-swap probe, missing-value default,
debug, cross-check).

## Method-transfer prompt (exercise)
See `transfer_prompt.txt` (transfer_practice_synthetic.csv (scoped: T13_1/transfer_practice_synthetic.csv), 24 rows,
3 blank scores), followed verbatim by the five-clause contract.

## Prompt card
See `prompt_card.txt`; fill in every bracket before pasting.


---

## topics/W13/T13_2/prompts/prompts.md

# Topic 13.2 prompts (source only; students copy from the slides)

## weak_prompt

Does the app boost scores? Analyse the attached file and tell me
whether we should require the app.

## improved_prompt

I am a non-statistics major auditing a claim with Copilot on my
CUHK account. Use only the attached synthetic file
app_lab_synthetic.csv. It has 80 rows; one row is one synthetic
student. Variables: student_id (identifier), app_use (yes or no,
self-selected, not assigned), prior_score (numeric, marks) and
outcome_score (numeric, marks). In outcome_score, the value -99
means "not recorded"; it is not a score and must be treated as
missing before any calculation.
Claim to audit: "Based on n = 80 students, app users scored 10
percentage points higher (p = 0.01). The app clearly boosts
scores, so requiring it would raise the class average."
Please write R code (base R only) and Python code (pandas, numpy
and scipy) that first print the rows read, the missing outcome
count in each group and the analysed n in each group, then print
each group mean and standard deviation in marks stating the
denominator or ddof, run a two-sided Welch two-sample t test
(state that Welch is used and why), print the difference in
marks and as a relative percent of the non-user mean, print the
prior-score means by group, and fit an ANCOVA of outcome_score
on app_use plus prior_score for the analysed rows. Also print
what the group means would be if -99 were wrongly treated as a
score, so I can see the size of that error.
There is no randomness in summarising this fixed file, so no
seed is needed. Give computed results, interpretation and
assumptions in separate sections. Use association verbs only,
because app use was self-selected; do not claim the app boosts
scores or that requiring it would raise the average, and make
no claim about real students. The five-clause prompt contract
below applies.

## five_clause_contract

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## followup_prompts

Debug: "Here is the exact error message: [paste]. Explain what
caused it, fix the code, and show what changed in the output."
Explain a default: "Why do R t.test and scipy ttest_ind give
slightly different p-values on these rows? State which test each
one runs by default, then recompute both as Welch tests."
Missing code: "Show the group means with -99 treated as missing
and with -99 treated as a score, and explain which rows move
each mean and by how much."
Assumptions: "List every assumption behind the Welch test and
the ANCOVA here, say which ones the file lets us check, and say
what unmeasured difference between choosers and non-choosers
could still explain the adjusted difference."
Cross-check: "Write the same audit in the other language so I
can cross-check every number, and list any default that differs
between the two versions."

## transfer_prompt

I am a non-statistics major auditing a claim with Copilot on my
CUHK account. Use only the attached synthetic file
transfer_workshop_synthetic.csv (scoped: T13_2/transfer_workshop_synthetic.csv). It has 60 rows; one row is one
synthetic student. Variables: student_id (identifier), workshop
(yes or no, self-selected, not assigned), prior_score (numeric,
marks) and outcome_score (numeric, marks). In outcome_score,
the value -9 means "not recorded"; it is not a score and must
be treated as missing before any calculation.
Claim to audit: "Based on n = 60 students, workshop students
scored 8 percentage points higher, so the workshop clearly
raises scores and should be required."
Please write R code (base R only) and Python code (pandas, numpy
and scipy) that first print the rows read, the missing outcome
count in each group and the analysed n in each group, then print
each group mean and standard deviation in marks stating the
denominator or ddof, run a two-sided Welch two-sample t test,
print the difference in marks and as a relative percent of the
non-workshop mean, print the prior-score means by group, and
fit an ANCOVA of outcome_score on workshop plus prior_score for
the analysed rows.
There is no randomness in summarising this fixed file, so no
seed is needed. Give computed results, interpretation and
assumptions in separate sections, with association verbs only
and no claim about real students. The five-clause prompt
contract applies. End with a one-sentence C.R.O.S.S. audit of
your own output.

## prompt_card

I am a non-statistics major auditing [claim] with Copilot on my
CUHK account. Use only the attached [synthetic/open] file
[file]. It has [rows] rows; one row is one [unit]. Variables:
[group variable] ([levels]; state whether it was assigned or
self-selected), [prior/baseline variable] ([type, unit]) and
[outcome variable] ([type, unit]). Missing-value codes are
[codes and meaning, or "none"]; treat them as missing before
any calculation and never as scores.
Please write R code ([packages]) and Python code ([packages])
that first print rows read, missing counts by group and analysed
n by group, then group means and standard deviations with units
and the denominator or ddof stated, the named test I ask for
(for two means: two-sided Welch t test, not a silent default),
the difference in original units and as a relative percent, the
baseline means by group, and any adjusted model I name. Also
print what changes if the missing code is wrongly kept.
Set a seed only if simulation is used; otherwise state that no
seed is needed. Give computed results, interpretation and
assumptions separately. Use causal verbs only if the design
assigned the treatment, and make no claim beyond these rows.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.


---

## topics/W13/T13_3/prompts/prompts.md

# Topic 13.3 prompts (Copilot, CUHK account; synthetic data only)

Source copy only; students copy the plain-text listings printed on the
slides and in the copy-ready prompts appendix. The disclosure template
taught in this topic is a proposed shape, not institutional policy; no
official CUHK AI-use policy wording is quoted in these prompts.

## Weak prompt (do not use)

See `weak_prompt.txt`. It names no file, variables, units, seed,
replicate count, hash or method, and it invites a causal claim
("if the app works") and a real-rainfall reading of a teaching model.

## Improved prompt (used in the worked example)

See `improved_prompt.txt` (`lab_file_v1_synthetic.csv`, 80 rows,
74 analysed; synthetic event model p = 0.51, B = 10000, seeds 112
twice and 594), followed verbatim by `five_clause_contract.txt`.

## Follow-up prompts

See `followup_prompts.txt` (file version v1 vs v2 — executed, output in
`../outputs/followup_file_versions_python.txt`; explain a default;
debug; disclosure draft).

## Method-transfer prompt (exercise)

See `transfer_prompt.txt` (`transfer_club_synthetic.csv`, 48 rows,
45 analysed; p = 0.30, B = 5000, seeds 2026 twice and 7), followed
verbatim by the five-clause contract.

## Prompt card

See `prompt_card.txt`; fill in every bracket before pasting.


---

## topics/W13/T13_4/prompts/prompts.md

# Topic 13.4 prompts (Copilot, CUHK account; synthetic data only)

Source copy only; students copy the plain-text listings printed on the
slides and in the copy-ready prompts appendix.

- `weak_prompt_1.txt`, `improved_prompt_1.txt`: one percentage
  (survey_support_synthetic.csv), followed verbatim by
  `five_clause_contract.txt`; follow-ups in `followup_prompts_1.txt`.
- `weak_prompt_2.txt`, `improved_prompt_2.txt`: two-group gap
  (group_support_synthetic.csv), followed verbatim by the contract;
  follow-ups in `followup_prompts_2.txt`.
- `transfer_prompt.txt`: method-transfer exercise
  (transfer_library_synthetic.csv (scoped: T13_4/transfer_library_synthetic.csv)), followed verbatim by the contract.
- `prompt_card.txt`: fill in every bracket before pasting.


---

## topics/W13/T13_5/prompts/prompts.md

# Topic 13.5 prompts (source only; students copy from the slides)

## Weak prompt

```text
Clean my capstone data and tell me how many students I have and
whether the missing values matter. Delete anything that looks
wrong and give me the final sample size for my model.
```

## Improved prompt

```text
You are helping a non-statistics major audit a synthetic teaching
dataset in Copilot (CUHK account). Use only the attached synthetic
file capstone_audit_raw_synthetic.csv (252 rows) and the attached
synthetic file attendance_synthetic.csv (238 rows). Never ask for
real student identifiers: the id values here are synthetic labels,
and for real capstone data I would attach only a de-identified
extract with linking identifiers kept apart.
One row should represent one student. Variables: id (synthetic
label), group (A or B), faculty_code (numeric code 1 to 4; the
text value "SCI" is a coding fault to flag, not to recode silently),
age (years), sleep_hours (hours per night; -99 is a suspected
sentinel code for missing), prior_score (points, no missing
values), outcome (points, blank means missing) and hours (study
hours per week, blank means missing). The attendance file has id
and sessions_attended (count).
Question: audit the files before any modelling. Do not model the
outcome and do not use causal language.
Write R code (base R only) and Python code (pandas) that I can run
locally. First print the rows read and the missing values in each
column. Then count duplicate id values, keep the first copy of
each id in a copy of the data, and print the row count before and
after. Count missing outcome, missing hours, missing both and
complete cases, and check the complete-case count against the
identity students minus missing outcome minus missing hours plus
missing both. Report outcome missingness separately for groups A
and B. Flag, but do not overwrite, the "SCI" codes, sleep_hours
equal to -99, and ages below 10 or above 100; report each fault
count and also the number of distinct affected rows. Compare the
mean prior_score between students with observed and missing
outcome. Left-join the attendance file onto the deduplicated
students, print the rows kept, matched, capstone-only and
second-file-only, and state why an inner join would be wrong here.
State every default you rely on, including how each language
treats missing values in a mean and which denominator each
standard deviation uses. There is no randomness in this audit, so
no seed is needed; say so explicitly.
Give computed results, interpretation and assumptions separately.
Do not claim the missingness mechanism is proved, do not delete
anything silently, and do not introduce figures that are not in
the files or this prompt. The five-clause prompt contract
(Topic 1.9) applies: I append it word for word after this prompt.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Follow-up prompts

```text
Follow-up 1 (debug the count): "Your fault counts add to 18. Show
code that counts distinct affected rows instead, and explain why
the two numbers can differ when one row carries two faults."
Follow-up 2 (explain a default): "R printed NA for the outcome
mean while pandas printed a number. Show both settings side by
side, state how many observed values each mean used, and tell me
which sentence I may write in my report."
Follow-up 3 (cross-check the join): "Show the row count after a
left join and after an inner join on the same two files, and list
what the inner join silently dropped. Do not change my files."
```

## Method-transfer prompt

```text
You are helping a non-statistics major audit a synthetic teaching
dataset in Copilot (CUHK account). Use only the attached synthetic
file workshop_transfer_synthetic.csv (scoped: T13_5/workshop_transfer_synthetic.csv) (96 rows). Never ask for real
identifiers: the id values here are synthetic labels, and for real
data I would attach only a de-identified extract.
One row should represent one workshop participant. Variables: id
(synthetic label), mode ("online" or "in_person"), rating
(satisfaction score, blank means missing) and minutes (minutes
attended, blank means missing).
Question: audit the file before any summary. Do not compare modes
causally and do not model anything.
Write R code (base R only) and Python code (pandas) that I can run
locally. First print the rows read and the missing values in each
column. Then count duplicate id values, keep the first copy of
each id in a copy of the data, and print the row count before and
after. Count missing rating, missing minutes, missing both and
complete cases, and check the complete-case count against the
identity participants minus missing rating minus missing minutes
plus missing both. Print the mean rating in both languages and
state every missing-value default, including how many observed
values each mean used. There is no randomness in this audit, so
no seed is needed; say so explicitly.
Give computed results, interpretation and assumptions separately.
Do not claim the missingness mechanism is proved, do not delete
anything silently, and do not introduce figures that are not in
the file or this prompt. The five-clause prompt contract
(Topic 1.9) applies: I append it word for word after this prompt.
```

## Prompt card

```text
You are helping a non-statistics major audit [synthetic or
approved open / de-identified] data in Copilot (CUHK account).
Use only the attached file [file name, rows]. Never ask for real
identifiers; linking identifiers stay apart from analysis columns.
One row should represent [unit of observation]. Variables:
[name (type, unit, valid range, missing or sentinel codes), ...].
Question: audit before any modelling; no causal language.
Write R code ([packages]) and Python code ([packages]) that I can
run locally. First print rows read and missing values per column.
Count duplicates on [key], keep the first copy in a copy of the
data, and print counts before and after every removal. Count
missing [variable 1], missing [variable 2], missing both and
complete cases, checked against the inclusion-exclusion identity.
Flag coding faults and implausible values without overwriting
them; report fault counts and distinct affected rows separately.
For any join, use a left join from [main file], print rows kept,
matched and unmatched on both sides, and verify the row count.
State every default (missing values in means, standard-deviation
denominator). Set a seed only if randomness is used; otherwise
state that no seed is needed. Give computed results,
interpretation and assumptions separately, never claim the
missingness mechanism is proved, and delete nothing silently.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```


---

## topics/W13/T13_6/prompts/prompts.md

# Topic 13.6 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Analyse the confidence file and tell me if the students are
overconfident and why.
```

## Improved prompt

```text
I am a student checking my submitted hallucination quiz in the
debrief. Use Copilot with my CUHK account and only the two
attached synthetic teaching files. File 1 is
cohort_bins_synthetic.csv with 5 rows, one row per confidence
bin. Columns: bin_centre (numeric stated confidence as a
proportion), n (integer responses in the bin) and correct
(integer correct verdicts in the bin). File 2 is
student_verdicts_synthetic.csv with 10 rows, one row per quiz
item. Columns: item (integer 1 to 10), confidence (numeric
proportion from 0.50 to 1.00) and correct (1 if the verdict was
correct, 0 if not). There are no missing values in either file;
please confirm that when you read them. Question: what are the
cohort accuracy, mean confidence, calibration gap and Brier
score, using each bin centre as the confidence of every
response in that bin, and what are the same summaries for the
one student? Also report the top-bin fraction correct with its
Wald binomial standard error, named as such. Please write R
code (base R only) and Python code (pandas and numpy) that
first prints the row counts, the total responses and the
missing values in each column, then computes the summaries
above. For the student confidences, also report the standard
deviation with its denominator stated and the median with its
quantile method stated, and name each tool default. There is
no randomness, so no seed is needed. Check the assumptions
you can check from the files, including that correct never
exceeds n, and state what you cannot check, including the
bin-centre approximation. Report computed results,
interpretation and assumptions in separate sections. Do not
claim why any student was confident or not: these files record
verdicts, not causes.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the row
counts, total responses and missing values again.
2. Explain each line of this code, naming every default
argument, especially the standard-deviation denominator and
the quantile method for the median.
3. Plot the calibration points, one point per bin with the bin
size labelled, against the perfect-calibration diagonal. State
the bin-centre convention on the plot itself.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every
number, and list any default that makes the two outputs differ.
5. Rewrite your interpretation so it reports the gap with the
bin sizes, names the Wald standard error for the top bin, and
makes no claim about why students were confident.
```

## Item-drafting prompt (post-submission only)

```text
Draft 10 claims for a hallucination quiz: exactly 3 sound and
7 flawed, one flawed item per target failure H1, H2, H4, H5
and H6, with repeats allowed. For each claim, give a proposed
verdict, the failure code if flawed, and a one-line
justification. Use synthetic data only, and use a deliberately
non-real venue for any fabricated citation. Do not cite real
sources, and do not reveal the mix to students.
```

## Transfer prompt

```text
I am a student checking a new synthetic cohort in the debrief.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is
transfer_bins_synthetic.csv with 5 rows, one row per
confidence bin. Columns: bin_centre (numeric stated
confidence as a proportion), n (integer responses in the bin)
and correct (integer correct verdicts in the bin). There are
no missing values; please confirm that when you read the file.
Question: what are the accuracy, mean confidence, calibration
gap and Brier score, using each bin centre as the confidence
of every response in that bin, and what is the top-bin
fraction correct with its Wald binomial standard error, named
as such? Please write R code (base R only) and Python code
(pandas and numpy) that first prints the row count, the total
responses and the missing values in each column, then computes
the summaries above. There is no randomness, so no seed is
needed. Check that correct never exceeds n, and state the
bin-centre approximation as an assumption. Report computed
results, interpretation and assumptions in separate sections.
Do not claim why any student was confident or not: this file
records verdicts, not causes.
```

## Prompt card

```text
PROMPT CARD: checking calibration after submission (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns
[names, types, units]; missing-value code [code] means
[meaning], never data; or state: no missing values.
Question and method: [accuracy, mean confidence, gap and
Brier score], with [bin-centre convention or row-level
confidences stated]; name every interval or standard-error
method, for example Wald binomial standard error.
Code: R ([packages]) and Python ([packages]); print row
counts, totals and missing counts first; state every default
(sd denominator, quantile method).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot
be checked, including any binning approximation. Separate
results, interpretation and assumptions.
Scope: no causal language about why people were confident;
report bin sizes beside every bin percentage.
Then append the five-clause contract, word for word.
```


---

## topics/W13/T13_7/prompts/five_clause_contract.md

1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform before
trusting this output.


---

## topics/W13/T13_7/prompts/followup_prompts.md

Follow-up 1 (defaults): "Recompute Q1 of score with the
inverted-CDF quantile definition instead of the default
linear (type 7) definition, and print both values to
three decimals. Which rows, if any, changed?"
Follow-up 2 (defaults): "Print the SD of score with
ddof = 1 and with ddof = 0, and state which one your
first summary used and why the two differ."
Follow-up 3 (assumptions): "Redo the score histogram
with right-closed bins instead of left-closed bins.
Report every count that changes, and check whether any
score sits exactly on a bin edge."


---

## topics/W13/T13_7/prompts/improved_prompt.md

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


---

## topics/W13/T13_7/prompts/prompt_card.md

PROMPT CARD: EXPLORE BEFORE YOU MODEL
Attach synthetic or approved open data only, in
Copilot Chat with your CUHK account. State the file
name, rows, columns, types, units and blank meaning.
Order: rows and missingness first; missingness by
subgroup with denominators; summaries with n;
histogram with bin width and n; fences flag, never
delete; correlations on stated rows, exploratory.
Forbid silent deletion, modelling and causal verbs.
Demand runnable R and Python code before results,
results separated from interpretation/assumptions.
Append the five-clause contract (Topic 1.4; revisited in Topic 1.9) verbatim.
Audit with C.R.O.S.S. before believing any sentence.


---

## topics/W13/T13_7/prompts/prompts.md

# Topic 13.7 prompts (source copies; students copy from the slides)

## weak_prompt

Analyse the attached student data and prove that tutoring
boosts final scores. Remove any outliers, summarise the
results, and tell me the average score.

## improved_prompt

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

## five_clause_contract

1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform before
trusting this output.

## followup_prompts

Follow-up 1 (defaults): "Recompute Q1 of score with the
inverted-CDF quantile definition instead of the default
linear (type 7) definition, and print both values to
three decimals. Which rows, if any, changed?"
Follow-up 2 (defaults): "Print the SD of score with
ddof = 1 and with ddof = 0, and state which one your
first summary used and why the two differ."
Follow-up 3 (assumptions): "Redo the score histogram
with right-closed bins instead of left-closed bins.
Report every count that changes, and check whether any
score sits exactly on a bin edge."

## transfer_prompt

You are my statistics workbench in Copilot Chat (CUHK
account). I attach one synthetic teaching file only:
transfer_workshop_synthetic.csv (scoped: T13_7/transfer_workshop_synthetic.csv), 180 rows, 4 columns.
baseline = baseline quiz (points, complete).
practice = practice hours per week (blank = missing).
attended = 1 if the workshop was attended, else 0.
quiz = final quiz (points, blank = missing).
Explore only: no model, no row deletion, no causal
verbs. First print rows, columns, missing counts and
the complete-case count. Then report practice
missingness for baseline below 52 and at least 52,
with denominators; n, mean, median, sample SD, Q1 and
Q3 for baseline, practice and quiz on observed rows;
mean quiz on complete cases and on all observed quiz
scores, each with its n; IQR fences for quiz with the
flagged count, keeping flagged rows; and, on complete
cases, correlations of practice and baseline with quiz,
labelled exploratory, plus mean quiz by attended group
with n and SD. Write runnable code in base R and in
Python (pandas, numpy) printing every number, code
before results. There is no randomness, so no seed is
needed. Separate results, interpretation and
assumptions, then append the five-clause contract from
Topic 1.9 word for word.

## prompt_card

PROMPT CARD: EXPLORE BEFORE YOU MODEL
Attach synthetic or approved open data only, in
Copilot Chat with your CUHK account. State the file
name, rows, columns, types, units and blank meaning.
Order: rows and missingness first; missingness by
subgroup with denominators; summaries with n;
histogram with bin width and n; fences flag, never
delete; correlations on stated rows, exploratory.
Forbid silent deletion, modelling and causal verbs.
Demand runnable R and Python code before results,
results separated from interpretation/assumptions.
Append the five-clause contract (Topic 1.4; revisited in Topic 1.9) verbatim.
Audit with C.R.O.S.S. before believing any sentence.


---

## topics/W13/T13_7/prompts/transfer_prompt.md

You are my statistics workbench in Copilot Chat (CUHK
account). I attach one synthetic teaching file only:
transfer_workshop_synthetic.csv (scoped: T13_7/transfer_workshop_synthetic.csv), 180 rows, 4 columns.
baseline = baseline quiz (points, complete).
practice = practice hours per week (blank = missing).
attended = 1 if the workshop was attended, else 0.
quiz = final quiz (points, blank = missing).
Explore only: no model, no row deletion, no causal
verbs. First print rows, columns, missing counts and
the complete-case count. Then report practice
missingness for baseline below 52 and at least 52,
with denominators; n, mean, median, sample SD, Q1 and
Q3 for baseline, practice and quiz on observed rows;
mean quiz on complete cases and on all observed quiz
scores, each with its n; IQR fences for quiz with the
flagged count, keeping flagged rows; and, on complete
cases, correlations of practice and baseline with quiz,
labelled exploratory, plus mean quiz by attended group
with n and SD. Write runnable code in base R and in
Python (pandas, numpy) printing every number, code
before results. There is no randomness, so no seed is
needed. Separate results, interpretation and
assumptions, then append the five-clause contract from
Topic 1.9 word for word.


---

## topics/W13/T13_7/prompts/weak_prompt.md

Analyse the attached student data and prove that tutoring
boosts final scores. Remove any outliers, summarise the
results, and tell me the average score.


---

## topics/W14/T14_1/prompts/prompt_card.md

PROMPT CARD -- capstone main analysis (fill in and reuse)
Paste the five-clause contract from Topic 1.4 (revisited in Topic 1.9) first, word
for word. Then add: file name and that the data are
synthetic or approved open data only; rows, variables,
types, units, missing codes and data dictionary; the
pre-declared headline estimand and model; print n and
missing counts first; name the exact method (for example
Welch, not pooled) and the packages; same rows for crude
and adjusted fits; diagnostics and validation specified
in advance; seed only if randomness is used; results,
interpretation and assumptions kept separate; association
language unless the design assigned the treatment.


---

## topics/W14/T14_1/prompts/prompt_followup1.md

Follow-up 1: rerun the tutoring comparison as a pooled
(Student) two-sample t-test instead of Welch, on the same
205 complete cases. Show the changed t, degrees of freedom
and p-value, and state in one sentence which assumption
the pooled version adds.


---

## topics/W14/T14_1/prompts/prompt_followup2.md

Follow-up 2: refit the adjusted model after dropping the
one row whose absolute standardised residual exceeds 3
(n = 204). Show the new hours and tutoring coefficients
beside the original ones, and do not replace the headline
with this refit.


---

## topics/W14/T14_1/prompts/prompt_followup3.md

Follow-up 3: add a squared hours term to the adjusted
model on the same 205 rows. Report the squared term with
its p-value, and state whether the straight-line hours
term is contradicted, in association language only.


---

## topics/W14/T14_1/prompts/prompt_improved.md

You are helping with a FlippedStat capstone main analysis in
Microsoft Copilot Chat on my CUHK account. Use only the
synthetic file capstone_synthetic.csv (scoped: T14_1/capstone_synthetic.csv) that I attach; do not use any
real student data.
1. Use only the attached file. Before any analysis, report
the rows and columns you read and the missing values in
each column.
2. Show the code or formula for every number. If you did
not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design assigned
the treatment. Do not introduce thresholds, sources or
figures that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.
Data dictionary: 240 rows. id = row number. hours = study
hours per week (numeric, blank = missing). prior = prior
attainment score (numeric). tutor = 1 if tutored, 0 if
not (self-selected). score = final score (numeric, blank
= missing). holdout = "train" or "test" for complete
cases, blank otherwise.
Task: use complete cases only and print n and the missing
counts first. (a) Compare score by tutor with a Welch
two-sample t interval (unequal variances), not a pooled
test. (b) Fit score on hours alone, then fit the
pre-declared adjusted model score on hours, prior and
tutor on exactly the same rows; headline the adjusted
hours slope with its 95% confidence interval. No
covariate shopping. (c) Report standardised residuals,
leverage and Cook's D, and the holdout RMSE against a
mean-only baseline using the holdout column. There is no
randomness in these fits, so no seed is needed; do not
re-split the data.
Write runnable R code (base R only) and runnable Python
code (pandas, numpy, scipy) that read capstone_synthetic.csv (scoped: T14_1/capstone_synthetic.csv) and
print every number above. In Python state explicitly how
you force the Welch version, because the scipy default
differs from R. Keep interpretation in association
language only.


---

## topics/W14/T14_1/prompts/prompt_weak.md

Analyse my capstone data and tell me whether tutoring works
and how much study hours help. Give me the key numbers.


---

## topics/W14/T14_2/prompts/prompts.md

# Topic 14.2 prompts (source only; students copy from slides)

## weak_verify_prompt

```text
Check my regression results are right and confirm the hours
effect is real. The slope was about 1.42. Just verify it
quickly and tell me it is robust.
```

## improved_verify_prompt

```text
I am a student verifying a capstone regression report.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is capstone_synthetic.csv (scoped: T14_2/capstone_synthetic.csv)
with 240 rows, one row per student. Columns: id (row
number), hours (numeric self-reported study hours per
week), prior (numeric prior attainment in points), tutor
(1 if tutored, 0 if not), score (numeric score in points)
and holdout (train or test for complete cases, blank
otherwise). A blank hours or score value means missing;
it is not zero. Nobody assigned hours or tutoring.
The report claims, on 205 complete cases, an adjusted
hours slope of 1.42 points per hour with a 95 percent
confidence interval of 0.93 to 1.91, a t statistic of 5.73
and a tutoring coefficient of 2.69, from regressing score
on hours, prior and tutor.
Question: are those reported numbers the numbers that the
stated method produces on the stated rows?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that work in this order. First print the
number of rows, the missing values in each column and the
complete-case count. Then refit the stated model on the
complete cases and print n, each coefficient, its standard
error, t statistic and an ordinary least squares t 95
percent confidence interval. Then verify the hours slope
by a second route that could disagree: residualise score
and hours on prior and tutor, regress the score residual
on the hours residual with no intercept, and print that
slope to four decimal places. Then check the printed t
statistic and interval endpoints from the estimate and
standard error alone. Apply this tolerance rule: a
recomputation verifies a rounded report if it differs by
at most half a unit of the last reported digit. State
explicitly which rows each fit used and what each tool
does by default with missing values. There is no
randomness, so no seed is needed. Report computed results,
interpretation and assumptions in separate sections, using
association language only.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_verify_prompts

```text
Follow-up 1: Refit the same model on all 227 rows with
mean-imputed hours instead of the 205 complete cases.
Print n and the hours slope, and explain why this is a
sensitivity check and not a verification of the report.
Follow-up 2: Explain in plain words why the
residual-on-residual slope must equal the adjusted hours
slope, and name one coding mistake that would break that
equality.
Follow-up 3: The second route prints 1.38 instead of
1.4191. Apply the tolerance rule, state pass or fail, and
list what you would check first about rows and variables.
```

## weak_sensitivity_prompt

```text
Run some sensitivity checks on my regression and confirm
the results are fully robust and tutoring works. Pick
whatever checks look best and summarise the conclusion.
```

## improved_sensitivity_prompt

```text
I am a student stress-testing a capstone regression report.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is capstone_synthetic.csv (scoped: T14_2/capstone_synthetic.csv)
with 240 rows, one row per student. Columns: id (row
number), hours (numeric self-reported study hours per
week), prior (numeric prior attainment in points), tutor
(1 if tutored, 0 if not), score (numeric score in points)
and holdout (train or test for complete cases, blank
otherwise). A blank hours or score value means missing;
it is not zero. Nobody assigned hours or tutoring.
The primary fit regresses score on hours, prior and tutor
on 205 complete cases and reports an hours slope of 1.42
points per hour (95 percent confidence interval 0.93 to
1.91) and a tutoring coefficient of 2.69.
Question: how far do those conclusions move when each of
five logged analytic decisions is changed one at a time?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that work in this order. First print the
number of rows, the missing values in each column and the
complete-case count, then refit and print the primary fit.
Then run exactly one check per logged decision, printing
the hours estimate, an ordinary least squares t 95 percent
confidence interval, the tutoring coefficient where the
model has one, and n for every check: (1) mean-impute the
missing hours values with the observed-hours mean and
refit; (2) drop the complete case with the largest
absolute standardised residual and refit; (3) replace
hours by log(1 + hours), and separately add hours squared,
converting each to a marginal effect at 6 hours per week
before comparing; (4) drop tutor from the covariate set;
(5) refit separately below and at or above prior 62.
Do not choose checks after seeing results and do not drop
any check from the report. State explicitly which rows
each fit used and what each tool does by default with
missing values. There is no randomness, so no seed is
needed. Report computed results, interpretation and
assumptions in separate sections, using association
language only, and give a separate verdict for hours and
for tutoring.
```

## followup_sensitivity_prompts

```text
Follow-up 1: Convert the log(1 + hours) coefficient to a
marginal effect at 3 and at 6 hours per week. Explain why
the two marginal effects differ and why neither is
directly the primary slope.
Follow-up 2: Print the tutoring coefficient and its 95
percent confidence interval in each prior subgroup, and
state whether a blanket robustness sentence is justified.
Follow-up 3: One check was omitted from a draft report and
it crosses zero. Rewrite the verdict so that every logged
check is reported with its estimate, interval and n.
```

## transfer_prompt

```text
I am a student verifying and stress-testing a regression
report on a new file. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file is
transfer_athletes_synthetic.csv with 150 rows, one row per
athlete. Columns: athlete_id (text ID), baseline (numeric
baseline fitness in points), hours (numeric self-reported
training hours per week), coach (1 if coached, 0 if not)
and performance (numeric performance in points). A blank
hours or performance value means missing; it is not zero.
Nobody assigned training hours or coaching.
Question: what is the adjusted association between hours
and performance, adjusting for baseline and coach, on the
complete cases, and how far does it move under one
sensitivity check per logged decision?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that work in this order. First print the
number of rows, the missing values in each column and the
complete-case count. Then fit performance on hours,
baseline and coach on the complete cases, printing n, the
hours slope, its standard error and an ordinary least
squares t 95 percent confidence interval. Then verify
that slope by residualising performance and hours on
baseline and coach. Then run one check per decision,
printing estimate, interval and n each time: mean-impute
missing hours; drop the largest absolute standardised
residual; drop coach; split at the complete-case median
of baseline. State which rows each fit used and what
each tool does by default with missing values. There is
no randomness, so no seed is needed. Report computed
results, interpretation and assumptions separately, using
association language only, with a separate verdict for
hours and for coaching.
```

## prompt_card

```text
Prompt card: verify first, then price fragility.
1. Attach only the named synthetic or approved file; use
   Copilot with your CUHK account; append the five-clause
   contract from Topic 1.4 (revisited in Topic 1.9) word for word.
2. Count first: rows, missing values per column, and the
   complete-case denominator before any fit.
3. Verify every headline number by a second route that
   could disagree; apply the half-unit tolerance rule.
4. One sensitivity check per logged decision; print the
   estimate, 95 percent interval and n for every check.
5. Convert transformed coefficients to a marginal effect
   at a stated value before comparing them.
6. Separate verdicts per claim; association language
   unless the design assigned the treatment.
```


---

## topics/W14/T14_3/prompts/prompts.md

# Topic 14.3 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Write my capstone report for me. Analyse the revision data and
prove that an extra revision hour raises scores, with a strong
headline for the memo.
```

## Improved prompt

```text
I am a student writing my capstone report. Use Copilot with my
CUHK account and only the attached synthetic teaching file. The
file is capstone_synthetic.csv (scoped: T14_3/capstone_synthetic.csv) with 240 rows, one row per
student, identical to the Topic 14.1 capstone file. Columns:
id (integer ID), hours (numeric, revision hours), prior
(numeric, prior attainment points), tutor (0/1, tutored or
not), score (numeric, exam points) and holdout (train/test,
empty where the model row is incomplete). Empty cells mean
missing; they are not zeros and there is no numeric
missing-value code. Question: among students with similar
prior attainment and the same tutoring status, how many points
higher is the score per extra revision hour, with a 95 percent
t confidence interval? Please write R code (base R only) and
Python code (pandas, numpy, scipy) that first prints the rows
in the file, the missing values in each model column and the
complete rows analysed, then fits the crude model score on
hours and the adjusted model score on hours, prior and tutor
by least squares on the complete rows. Print both slopes with
standard errors, and for the adjusted model also t, degrees of
freedom, the p-value, the 95 percent t interval, the
intercept, the prior and tutor coefficients with the tutor
interval, and R-squared. Name every default that matters,
especially how each tool handles missing rows and why holdout
is excluded from the complete-case rule. There is no
randomness, so no seed is needed. Check the assumptions you
can check from the file, such as residual spread, and say
which you cannot check. Report computed results,
interpretation and assumptions in separate sections. Revision
hours and tutoring were observed, not assigned, so do not use
causal language and do not draft a policy headline.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Follow-up prompts

```text
1. Show the crude and adjusted slopes side by side, fit prior
on hours and tutor on hours, and check the identity crude =
adjusted + prior coefficient times the first slope + tutor
coefficient times the second slope. Explain in one sentence
why the crude slope is larger, without causal language.
2. Check the adjusted model residuals: print the residual
standard deviation, the largest absolute residual and a
Shapiro-Wilk normality check in both R and Python. Say what
these checks can and cannot establish about the interval.
3. Rewrite the headline and the five memo lines (Measured,
Missing, Comparison, Supported, Not supported) so every number
matches the output above, the comparison is students with
similar prior attainment and the same tutoring status, and no
verb claims that requiring an extra hour would raise scores.
```

## Transfer prompt

```text
I am a student checking a new synthetic dataset. Use Copilot
with my CUHK account and only the attached synthetic teaching
file. The file is transfer_bridges_synthetic.csv with 48 rows,
one row per bridge. Columns: bridge_id (text ID), defects
(numeric, defect count), inspections (numeric, inspections per
year) and age (numeric, bridge age in years). Empty cells mean
missing; they are not zeros. Question: among bridges of similar
age, how many fewer defects are associated with one more
inspection per year, with a 95 percent t confidence interval?
Please write R code (base R only) and Python code (pandas,
numpy, scipy) that first prints the rows, the missing values in
each column and the complete rows, then fits defects on
inspections and defects on inspections and age by least squares
on the complete rows, printing both slopes with standard
errors and, for the adjusted slope, t, degrees of freedom, the
p-value, the interval, the age coefficient and R-squared. Name
the missing-row default in each tool. There is no randomness,
so no seed is needed. Check residual spread and say what you
cannot check. Separate results, interpretation and assumptions.
Inspections were observed, not assigned, so use no causal
language.
```

## Prompt card

```text
PROMPT CARD: reproducing capstone report numbers (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns [names,
types, units]; missing values are [empty cells / code], never
zeros or real values.
Question and method: [estimand], by [named method, e.g. least
squares adjusting for prior attainment and tutoring status,
95 percent t interval on the residual degrees of freedom].
Code: R ([packages]) and Python ([packages]); print rows,
missing per column and complete rows first; state the
missing-row default in each tool.
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [residuals, spread]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned treatment;
the memo Supported line must be no stronger than the report.
Then append the five-clause contract, word for word.
```


---

## topics/W14/T14_4/prompts/prompts.md

# Topic 14.4 prompts (source only; students copy from slides)

- `contract.txt` — five-clause prompt contract (Topic 1.4; revisited in Topic 1.9), verbatim.
- `audit_prompt.txt` — improved peer-review audit prompt (Part B).
- `followups.txt` — debug, assumptions and adjustment follow-ups.
- `transfer_prompt.txt` — method-transfer exercise prompt.
- `prompt_card.txt` — fill-in prompt card.

Weak prompt shown for contrast on slides: "Review my peer's report and
give it a score. Is the analysis good?" — it uploads someone else's
draft, asks the tool to make the rubric judgement, and specifies no
data, no recomputation and no claim budget.


---

## topics/W14/T14_5/prompts/prompts.md

# Topic 14.5 prompts — Oral briefing

Use in Copilot Chat with your CUHK account. Synthetic or approved open
data only; never upload personal or confidential data. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies to every prompt below.

## Weak prompt (do not use)

> Write a punchy five-minute script proving revision works and telling
> students what to do.

It names no file, no denominator, no interval, no word budget and no
refusal, and "proving" invites causal language the design cannot support.

## Improved prompt, in full

```text
I am a student using Copilot on my CUHK account to prepare a
five-minute recorded briefing for a non-specialist. Use synthetic
data only. The file data/capstone_synthetic.csv (scoped: T14_5/capstone_synthetic.csv) has 240 rows.
Variables: id (ID), hours (revision hours, numeric, blank means
missing), prior (starting score in points, numeric), tutor
(tutoring status, 0 or 1), score (final score in points, numeric,
blank means missing), holdout (train/test label, blank where the
model variables are incomplete). Nobody was assigned revision
time; this is an observational design.
First recompute the headline numbers. Write R code (base R) and
Python code (pandas, numpy, scipy) that first print the number of
rows, the missing count in each model column, and the complete-
case n for hours, prior, tutor and score. Then fit score on
hours, prior and tutor by least squares on those complete cases
and print the hours slope, its standard error, t, degrees of
freedom, and the 95 percent t interval, naming how each language
handles incomplete rows by default. There is no randomness, so no
seed is needed; say so.
Then draft a spoken script of at most 650 words (130 words per
minute for five minutes). Keep these exactly: the denominator
"205 had complete information" out of 240, the interval "roughly
0.9 to 1.9" points, and this refusal sentence verbatim: "But
nobody was assigned revision time, so this does not show
requiring the hour would raise anyone's score." List every number
you use and where it came from. Keep computed results,
interpretation and assumptions in separate sections, use no
causal language, and do not promise any individual student a
score gain. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Follow-up prompts

```text
Follow-up 1 (debug): "Here is the exact error I got: [paste it].
Explain which default or missing-value rule caused it, give
corrected R and Python code, and show exactly what changed. Do not
change any number that was already correct."
Follow-up 2 (explain defaults): "Explain each line of the code and
every default: na.omit in R lm, dropna in pandas, and why numpy
lstsq gives no standard error. Which printed numbers would change
if incomplete rows were kept or blanks were treated as zero?"
Follow-up 3 (assumptions and scope): "Check the assumptions behind
the interval: linearity, residual spread, and whether the 35
incomplete records could shift the slope. Then shorten the script
by 100 words without removing the denominator, the interval, or
the refusal sentence, and list every number that remains."
```

## Method-transfer prompt

```text
I am a student using Copilot on my CUHK account to prepare a
five-minute recorded briefing for a non-specialist. Use synthetic
data only. The file data/library_transfer_synthetic.csv has 48
rows. Variables: student_id (ID), hours (library workshop hours,
numeric, blank means missing), prior (starting reading score in
points, numeric, blank means missing), score (final reading score
in points, numeric). Nobody was assigned workshop hours; students
chose how long to attend, so this is an observational design.
Write R code (base R) and Python code (pandas, numpy, scipy) that
first print the number of rows, the missing count in each column,
and the complete-case n. Then fit score on hours and prior by
least squares on complete cases and print the hours slope, its
standard error, t, degrees of freedom, and the 95 percent t
interval, naming how each language handles incomplete rows by
default. There is no randomness, so no seed is needed; say so.
Then give one spoken sentence for a non-specialist that keeps the
denominator, the spoken interval, and the refusal that no
requirement effect is shown. Keep computed results, interpretation
and assumptions in separate sections and use no causal language.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Prompt card

```text
Prompt card - Topic 14.5 Oral briefing
I am [role] using Copilot on my CUHK account; synthetic or approved
open data only. The file [file] has [n] rows. Variables are [names,
types, units]; missing codes are [codes]. The design is [who was or
was not assigned what], so causal language is [allowed / not
allowed]. First write R code ([packages]) and Python code
([packages]) that print rows, missing counts and complete-case n,
then recompute [headline estimate, method, interval] and name every
default. Seed only if randomness is used; otherwise say none is
needed. Then draft a spoken script of at most [word budget] words
for a non-specialist, keeping exactly: the denominator [x of n],
the interval [spoken rounding], and this refusal sentence verbatim:
"[refusal]". List every number used. Keep results, interpretation
and assumptions separate. The five-clause prompt contract (Topic
1.9) applies. Audit with C.R.O.S.S. before recording.
```


---

## topics/W14/T14_6/prompts/prompts.md

# Topic 14.6 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Summarise the exit survey and tell me if students
liked the programme.
```

## Improved prompt

```text
I am a student reporting a programme exit survey. Use Copilot
with my CUHK account and only the attached synthetic teaching
file. The file is exit_survey_synthetic.csv with 45 rows, one
row per invited student. Columns: student_id (text ID) and
item_check_ai (integer 1 to 5 for the item "Improved how I
check AI-assisted analysis", where 1 is strongly disagree and
5 is strongly agree). The value -9 means the student did not
respond; it is not a real answer. Denominator: 38 of the 45
invited students responded. Question: report the response
rate, the full count distribution for categories 1 to 5, the
number who agree or strongly agree, the median category, the
quartiles and the mean as a summary index only. Please write
R code (base R only) and Python code (pandas and numpy) that
first prints the invited, respondent and missing counts, then
computes those summaries. Keep the categories in the order
1 to 5, never in alphabetical or frequency order. State the
standard-deviation denominator and the quantile method each
tool uses. There is no randomness, so no seed is needed.
Check the assumptions you can check from the file and say
which you cannot, including the ordinal scale and the seven
nonrespondents. Report computed results, interpretation and
assumptions in separate sections. Describe respondents as
respondents, never as all students, and make no causal claim
about the programme: there is no comparison group.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the invited,
respondent and missing counts again.
2. Explain each line of this code, naming every default: the
category ordering, the standard-deviation denominator and the
quantile method in each language.
3. Plot the count distribution as bars in category order 1 to 5,
with the denominator "38 of 45 invited" in the title. Do not
plot the -9 missing-value code as a category.
4. Rewrite your summary so it reports respondents only, prices
the seven nonrespondents under a stated assumption, and makes
no claim that the programme caused anything.
```

## Transfer prompt

```text
I am a student reporting a library workshop feedback survey.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is
transfer_library_synthetic.csv (scoped: T14_6/transfer_library_synthetic.csv) with 60 rows, one row per
invited attendee. Columns: attendee_id (text ID) and
item_workshop (integer 1 to 5, where 1 is strongly disagree
and 5 is strongly agree). The value -9 means the attendee did
not respond; it is not a real answer. Question: report the
response rate, the full count distribution for categories 1
to 5, the number who agree or strongly agree, the median
category, the quartiles and the mean as a summary index only.
Please write R code (base R only) and Python code (pandas and
numpy) that first prints the invited, respondent and missing
counts, then computes those summaries. Keep the categories in
the order 1 to 5, never in alphabetical or frequency order.
State the standard-deviation denominator and the quantile
method each tool uses. There is no randomness, so no seed is
needed. Report computed results, interpretation and
assumptions in separate sections. Describe respondents as
respondents, never as all attendees, and make no causal
claim: there is no comparison group.
```

## Prompt card

```text
PROMPT CARD: summarising a Likert exit-survey item (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [invited person]; columns
[names, types]; item wording "[exact wording]", scale 1 to 5 with
labels [labels]; missing-value code [code] means [meaning].
Denominator: [respondents] of [invited] responded; say so first.
Question and method: response rate, full distribution in category
order, agree count, median category, quartiles, mean as an index.
Code: R ([packages]) and Python ([packages]); print invited,
respondent and missing counts first; state every default (category
ordering, sd denominator, quantile method).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: ordinal scale; price nonrespondents under a stated
assumption. Separate results, interpretation and assumptions.
Scope: respondents are respondents, not everyone invited; no
causal language unless the design assigned treatment.
Then append the five-clause contract, word for word.
```
