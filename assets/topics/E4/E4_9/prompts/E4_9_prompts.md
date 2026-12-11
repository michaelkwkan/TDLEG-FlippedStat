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
