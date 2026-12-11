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
