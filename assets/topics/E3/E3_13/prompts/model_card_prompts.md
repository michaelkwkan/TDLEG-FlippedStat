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
