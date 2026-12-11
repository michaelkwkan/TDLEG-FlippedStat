# C2.4 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C2.4 (Why Be a Bayesian, and the Limits of the Approach). The file 'data/synthetic.csv' (scoped: C2_4/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, compute the expected utility of adopting the synthetic programme across posterior probabilities from 0 to 1, plot it against the zero utility of doing nothing, and verify that the lines cross at a posterior probability of 0.375.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).
