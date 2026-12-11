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
