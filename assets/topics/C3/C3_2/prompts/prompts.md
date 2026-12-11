# C3.2 prompts

## Prompt
I am a student analysing a synthetic teaching dataset for topic C3.2 (ANCOVA: Comparing Groups While Adjusting for a Covariate). The file 'data/synthetic.csv' (scoped: C3_2/synthetic.csv) has 36 rows and 3 columns: t (month index 1-36), y (synthetic monthly measure), group (A or B). There are no missing-value codes. My task is: In R and Python, simulate the synthetic two-class ANCOVA data with pre-test means 60 and 65, common slope 0.8 and adjusted means 74 and 76, fit the centred-covariate model, and verify the recovered adjusted means and the residual-variance reduction against the unadjusted comparison.. Please write R code (base R) and Python code (standard library) that: (1) prints n and missing counts first; (2) states the seed and every assumption; (3) computes the summaries and checks the assumptions the method needs; (4) presents results, interpretation and assumptions separately, with no causal language unless the design supports it; (5) ends with three checks I should perform. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9). Synthetic data only.

## Weak prompt
Analyse this data and tell me the answer.

## Follow-ups
1. Explain each assumption check in plain words.
2. Rerun with a new seed and report what changes.
3. Cross-check the R and Python defaults (sd denominator, autocorrelation definition).
