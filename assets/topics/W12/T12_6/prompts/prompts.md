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
