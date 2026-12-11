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
