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
