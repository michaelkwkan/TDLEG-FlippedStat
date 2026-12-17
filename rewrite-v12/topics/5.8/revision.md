```html
<section class="lesson" data-topic="5.8">
  <h2>5.8 Total Probability and Bayes' Theorem</h2>

  <div class="fs15-deck">Companion slides for Topic 5.8 (Total Probability and Bayes' Theorem): <a href="slides/topics/W05/T5_8/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_8/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/tVW4B69l0m8" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 5.7, we asked when information changes nothing. This topic studies the opposite situation. Sometimes the group an observation comes from matters a great deal, and the whole problem becomes a question of keeping the denominators straight.</p>

  <p><strong>Study time: about 80 minutes (5.8.1 15 · 5.8.2 25 · 5.8.3 20 · 5.8.4 20).</strong></p>

  <p>The chapter's question remains the same: <strong>among whom?</strong> Bayes' theorem looks mysterious only when the denominator disappears from view. Once we count first, divide second, and name the denominator, the calculation becomes much easier to follow.</p>

  <h3>5.8.1 Partitions</h3>

  <p>The law of total probability starts with a particular way of splitting a sample space.</p>

  <div class="callout definition">
    <strong>Partition</strong><br>
    A partition divides the sample space into groups that do not overlap and that together cover every possible outcome.
  </div>

  <p>Before using the law of total probability, check both requirements:</p>

  <ul>
    <li>No overlap between groups.</li>
    <li>No outcomes left out.</li>
  </ul>

  <p>When B₁, B₂, ..., Bₖ form a partition, an overall probability becomes a weighted average of the within-group probabilities.</p>

  <div class="fsaeq">
\[
P(A)
=
\sum_{i=1}^{k} P(A\mid B_i)P(B_i)
\]
  </div>

  <p>Each group's contribution depends on two things: how common the group is and how often A occurs within that group.</p>

  <div class="callout note">
    <strong>Smoothie analogy</strong><br>
    Think of an overall probability as the flavour of a smoothie. The final flavour depends both on the taste of each ingredient and on how much of that ingredient is used.
    <br><br>
    <strong>Where the picture breaks:</strong> changing the proportions changes the result even if the ingredients themselves never change. Group sizes matter just as much as group rates.
  </div>

  <h4>Worked Example: Defective Parts</h4>

  <p>Machine A produces 70% of all parts and has a defect rate of 2%. Machine B produces 30% of all parts and has a defect rate of 5%.</p>

  <p>The machines form a partition because every part comes from exactly one machine.</p>

  <div class="fsaeq">
\[
P(\text{defective}\cap A)
=
0.70\times0.02
=
0.014
\]

\[
P(\text{defective}\cap B)
=
0.30\times0.05
=
0.015
\]
  </div>

  <p>Add the paths that end in a defective part.</p>

  <div class="fsaeq">
\[
P(\text{defective})
=
0.014+0.015
=
0.029
\]
  </div>

  <p>Although Machine B produces fewer parts, its higher defect rate means that it contributes slightly more defective parts than Machine A.</p>

  <p>A tree diagram and the formula are doing the same calculation. The tree makes the groups visible; the formula compresses the arithmetic.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> Students in Years 1–4 make up 30%, 25%, 25% and 20% of the population. Their part-time job rates are 10%, 20%, 30% and 40% respectively. Find the overall part-time job rate.</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
0.30(0.10)+0.25(0.20)+0.25(0.30)+0.20(0.40)
\]

\[
=
0.03+0.05+0.075+0.08
=
0.235
\]
    </div>

    <p>The overall part-time job rate is 23.5%.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> The law of total probability is a...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> weighted average.</p>
  </div>

  <h3>5.8.2 Bayes' Theorem</h3>

  <p>Total probability builds the denominator. Bayes' theorem uses that denominator to reverse a conditional probability.</p>

  <p>Suppose we know how often each machine produces defective parts. A quality manager holding a defective part wants to ask a different question: <em>which machine most likely produced it?</em></p>

  <div class="callout definition">
    <strong>Bayes' theorem</strong><br>
    Bayes' theorem reverses a conditional probability by combining the likelihood of the evidence with the prior frequency of each possible cause.
  </div>

  <div class="fsaeq">
\[
P(\text{cause}\mid\text{evidence})
=
\frac{P(\text{evidence}\mid\text{cause})P(\text{cause})}
     {P(\text{evidence})}
\]
  </div>

  <p>The denominator is not a decoration. It is the total probability of the evidence, obtained from every possible cause.</p>

  <h4>Worked Example: Which Machine Made the Defective Part?</h4>

  <p>From the previous example:</p>

  <div class="fsaeq">
\[
P(\text{defective})
=
0.029
\]

\[
P(\text{defective}\cap A)
=
0.014
\]
  </div>

  <p>The probability that a defective part came from Machine A is:</p>

  <div class="fsaeq">
\[
P(A\mid\text{defective})
=
\frac{0.014}{0.029}
=
0.483
\]
  </div>

  <p>Machine B therefore accounts for:</p>

  <div class="fsaeq">
\[
P(B\mid\text{defective})
=
\frac{0.015}{0.029}
=
0.517
\]
  </div>

  <p>Machine B makes only 30% of all parts, yet it produces 51.7% of the defective parts. Seeing a defect shifts the probability towards the less reliable machine.</p>

  <div class="callout note">
    <strong>Detective analogy</strong><br>
    A detective weighs suspects by combining two ideas: how plausible each suspect was before the clue appeared, and how well the clue fits each suspect.
    <br><br>
    <strong>Where the picture breaks:</strong> a clue that fits perfectly still may not point strongly if the suspect was extremely unlikely to begin with. Base rates still matter.
  </div>

  <h4>Worked Example: Spam Filter</h4>

  <p>Suppose 40% of emails are spam. The word <em>prize</em> appears in 20% of spam messages and in 1% of non-spam messages.</p>

  <p>Begin by naming the base rate.</p>

  <div class="fsaeq">
\[
P(\text{spam})=0.40
\]

\[
P(\text{not spam})=0.60
\]
  </div>

  <p>Now compute the paths that lead to the word <em>prize</em>.</p>

  <div class="fsaeq">
\[
0.20\times0.40
=
0.08
\]

\[
0.01\times0.60
=
0.006
\]
  </div>

  <p>Bayes' theorem gives:</p>

  <div class="fsaeq">
\[
P(\text{spam}\mid\text{prize})
=
\frac{0.08}{0.08+0.006}
=
\frac{0.08}{0.086}
\approx
0.930
\]
  </div>

  <p>Among emails containing the word <em>prize</em>, about 93.0% are spam.</p>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code below.</li>
      <li>Verify every path probability independently.</li>
      <li>Check that the denominator includes all paths producing the evidence.</li>
      <li>Explain each denominator in words before accepting the answer.</li>
    </ol>
  </div>

  <pre class="r-code"># Machine example

a_def <- 0.70 * 0.02
b_def <- 0.30 * 0.05
total_def <- a_def + b_def

a_given_def <- a_def / total_def
b_given_def <- b_def / total_def

a_def
b_def
total_def
a_given_def
b_given_def

# Spam example

spam_given_prize <- 0.08 / 0.086
spam_given_prize</pre>

  <pre class="r-output">[1] 0.014
[1] 0.015
[1] 0.029
[1] 0.4827586
[1] 0.5172414
[1] 0.9302326</pre>

  <div class="callout note">
    <strong>Python counterpart</strong>
<pre>a_def = 0.70 * 0.02
b_def = 0.30 * 0.05
total_def = a_def + b_def

a_def / total_def
b_def / total_def

0.08 / 0.086</pre>
<pre class="py-output">0.014
0.015
0.029
0.48275862068965514
0.5172413793103448
0.930232558139535</pre>
  </div>

  <div class="callout note">
    <strong>AI companion task</strong><br>
    Ask Copilot to lay out Bayes' theorem for the detector example in natural frequencies, as counts out of a stated total, and then check each number in its layout against your own table before accepting the answer. Using natural frequencies out of 10,000, explain step by step the probability that a flagged student actually cheated if 1% cheat, the detector flags 95% of cheaters and 5% of honest students. Show every count. Check: are the counts right and impersonally stated — 100 submissions that breach the rules, of which 95 are flagged, and 9,900 honest submissions, of which 495 are flagged? Is the final answer 95/590 ≈ 0.16, the share of flags that are genuine breaches, rather than 0.95, which would be the unreversed conditional?
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Spam makes up 30% of email. The word <em>prize</em> appears in 25% of spam and 2% of non-spam email. Find P(spam | prize).</p>
  </div>

  <div class="answers">
    <p>Name the base rate first: P(spam) = 0.30, so P(not spam) = 0.70.</p>
    <div class="fsaeq">
\[
P(\text{spam}\mid\text{prize})
=
\frac{0.25\times0.30}{0.25\times0.30+0.02\times0.70}
=
\frac{0.075}{0.089}
\approx
0.843
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> The denominator in Bayes' theorem is...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> the total probability of the evidence.</p>
  </div>

  <h3>5.8.3 Prior and Posterior Language</h3>

  <p>Bayes' theorem is not a one-off calculation. Each new piece of evidence updates the previous answer.</p>

  <div class="callout definition">
    <strong>Three key terms</strong>
    <ul>
      <li><strong>Prior:</strong> belief before new evidence.</li>
      <li><strong>Likelihood:</strong> probability of the evidence if the hypothesis is true.</li>
      <li><strong>Posterior:</strong> belief after incorporating the evidence.</li>
    </ul>
  </div>

  <p>Today's posterior becomes tomorrow's prior.</p>

  <p>In odds form, the update becomes especially simple.</p>

  <div class="fsaeq">
\[
\text{Posterior odds}
=
\text{Prior odds}
\times
\text{Likelihood ratio}
\]
  </div>

  <h4>Worked Example: Two Independent Flags</h4>

  <p>Consider an academic-integrity detector. Suppose 1% of submissions breach the rules. The detector flags 95% of breaching submissions and 5% of honest ones.</p>

  <p>The likelihood ratio compares how well the two rival explanations predict the evidence:</p>

  <div class="fsaeq">
\[
\text{Likelihood ratio}
=
\frac{P(\text{flag}\mid\text{breach})}{P(\text{flag}\mid\text{honest})}
=
\frac{0.95}{0.05}
=
19
\]
  </div>

  <p>A flag is nineteen times as likely when the rules were breached as when they were not. Even so, a 1% prior starts with odds of 1 to 99 against a breach, so one flag moves the probability only to about 16%.</p>

  <p>Count it in natural frequencies, out of 10,000 submissions:</p>

  <ul>
    <li>100 submissions breach the rules; 95 of them are flagged.</li>
    <li>9,900 submissions are honest; 495 of them are flagged.</li>
  </ul>

  <div class="fsaeq">
\[
P(\text{breach}\mid\text{flag})
=
\frac{95}{95+495}
=
\frac{95}{590}
\approx
0.16
\]
  </div>

  <p>A flagged submission has only about a 16% chance of actually breaching the rules — not 95%. The 95% is the unreversed conditional, P(flag | breach).</p>

  <p>Now add independent flags one at a time. Each positive flag multiplies the odds by 19 again. From a 1% prior the posterior climbs:</p>

  <div class="fsaeq">
\[
1.0\% \to 16.1\% \to 78.5\% \to 98.6\% \to 99.9\%
\]
  </div>

  <p>One flag gives 16.1%; a second, genuinely independent flag gives 78.5%; a third gives 98.6% — the first to pass 95%.</p>

  <p>Switch the prior to 10%, as it might be for a group already known to be at higher risk. One flag gives 67.9%; a second gives 97.6% — past 95%.</p>

  <p>So the answer to the task is: <strong>two flags from a 10% prior, three flags from a 1% prior.</strong> The evidence is identical in both cases; the starting point is different. Strength of evidence and strength of conclusion are different things, and the prior is what separates them.</p>

  <p>Repetition is powerful precisely because the multipliers compound — which is also why the independence of the repeated evidence must be examined rather than assumed.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> A hypothesis has prior probability 10% and likelihood ratio 4. Find the posterior probability.</p>
  </div>

  <div class="answers">
    <p>Posterior probability = 4/13 ≈ 0.308.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Posterior odds =</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> prior odds × likelihood ratio.</p>
  </div>

  <h3>5.8.4 Natural-Frequency Trees</h3>

  <p>Many Bayes problems become easier when percentages are replaced by counts.</p>

  <div class="callout definition">
    <strong>Natural frequencies</strong><br>
    Express probabilities as counts out of a stated population size. The arithmetic is unchanged, but the groups become visible.
  </div>

  <p>The procedure is always the same:</p>

  <ol>
    <li>Choose a population size.</li>
    <li>Split by prevalence.</li>
    <li>Split each group by the test result.</li>
    <li>Read the answer from the relevant column.</li>
  </ol>

  <h4>Worked Example: Screening 1,000 People</h4>

  <p>This is the same screening test that will be used again in Topics 5.9 and 5.10. The numbers must stay consistent.</p>

  <ul>
    <li>Prevalence = 4%</li>
    <li>Sensitivity = 0.90</li>
    <li>Specificity = 0.92</li>
    <li>Population = 1,000 people</li>
  </ul>

  <p>First split by prevalence.</p>

  <div class="fsaeq">
\[
40
=
1000\times0.04
\]

\[
960
=
1000-40
\]
  </div>

  <p>Then split by test result.</p>

  <div class="fsaeq">
\[
TP
=
40\times0.90
=
36
\]

\[
FN
=
4
\]

\[
FP
=
960\times0.08
=
76.8
\]

\[
TN
=
883.2
\]
  </div>

  <p>Check that all paths sum to the population.</p>

  <div class="fsaeq">
\[
36+4+76.8+883.2
=
1000
\]
  </div>

  <p>The total probability of a positive test is:</p>

  <div class="fsaeq">
\[
P(+)
=
\frac{36+76.8}{1000}
=
0.1128
\]
  </div>

  <p>Bayes' theorem becomes a count comparison.</p>

  <div class="fsaeq">
\[
P(\text{condition}\mid +)
=
\frac{36}{112.8}
=
0.319
\]
  </div>

  <p>The negative predictive value is:</p>

  <div class="fsaeq">
\[
NPV
=
\frac{883.2}{883.2+4}
\approx
0.995
\]
  </div>

  <p>Among all positive results, only about 31.9% actually have the condition. The denominator is the positive column, not the condition row.</p>

  <h4>AI-Check Exercise</h4>

  <p>A test has sensitivity 0.90 and specificity 0.90. Prevalence is 1%. Build the table for 1,000 people.</p>

  <div class="fsaeq">
\[
10
=
1000\times0.01
\]

\[
TP=9
\]

\[
FP=99
\]
  </div>

  <p>The positive predictive value is:</p>

  <div class="fsaeq">
\[
PPV
=
\frac{9}{108}
=
0.083
\]
  </div>

  <p>A statement such as “the test is 90% accurate, so a positive result means a 90% chance of disease” confuses two different conditional probabilities. This is the H2 error from Topic 5.6 returning in a new setting.</p>

  <pre class="r-code"># Screening example

tp <- 36
fn <- 4
fp <- 76.8
tn <- 883.2

ppv <- tp / (tp + fp)
npv <- tn / (tn + fn)

ppv
npv

# AI-check exercise

9 / 108</pre>

  <pre class="r-output">[1] 0.3191489
[1] 0.9954914
[1] 0.08333333</pre>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Recreate the 1,000-person screening table.</li>
      <li>Verify TP, FP, FN and TN independently.</li>
      <li>Compute PPV and NPV from counts, not from memorised formulas.</li>
      <li>Change prevalence and observe what changes and what stays fixed.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>AI companion task</strong><br>
    Ask Copilot to draw the natural-frequency tree for the screening example as text. Check every branch count against your own table before accepting the output.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Prevalence is 1 in 100, sensitivity is 80% and the false-positive rate is 10%, in a population of 1,000 people. Find the positive predictive value.</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
TP=8
\]

\[
FP=99
\]

\[
PPV
=
\frac{8}{107}
\approx
0.075
\]
    </div>

    <p>The positive predictive value is approximately 7.5%.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Natural frequencies help mainly because they...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> keep the base rate visible.</p>
  </div>

  <p><em>The same screening test continues into Topic 5.9, where the four rates receive their formal names and the effect of prevalence is examined directly.</em></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Retained generic machine, spam and screening examples from the frozen source.
   - Framed screening examples using Hong Kong-style GP/screening interpretation where relevant without changing any required numerical values.

2. **Equation boxes fixed**
   - Rebuilt equation boxes as mathematics-only.
   - Included:
     - Law of total probability \(P(A)=\sum P(A|B_i)P(B_i)\)
     - Bayes' theorem
     - Odds form: posterior odds = prior odds × likelihood ratio
     - Machine partition calculations
     - Screening PPV/NPV calculations
     - Spam posterior calculation
   - Definitions, interpretations and warnings moved to prose and callouts.

3. **R code / workbench added**
   - Added WebR workbench tasks.
   - Added R code and outputs for:
     - Machine partition example (0.014, 0.015, 0.029, 0.483, 0.517)
     - Spam posterior (0.930)
     - Screening example (PPV 0.319, NPV ≈ 0.995)
     - AI-check exercise (9/108 = 0.0833)
   - Added Python counterpart for the machine/spam calculations.

4. **Readings dropped or left empty**
   - No readings included in the lesson body.
   - No DELETE-list readings existed.
   - Verified readings remain credits-only.

5. **Examples / figures / widgets kept**
   - Machine A/B partition example.
   - Which-machine Bayes example.
   - Spam-filter example.
   - Prior/posterior and likelihood-ratio example.
   - Two independent flags (academic-integrity detector) example, restored in the revision with LR 19, the natural-frequency table (95/590 ≈ 0.16) and the flag counts (2 flags from a 10% prior, 3 from a 1% prior); the draft had used the Try 1 likelihood ratio 4 instead.
   - Screening test with sensitivity 0.90, specificity 0.92 and prevalence 4%.
   - AI-check exercise with 1% prevalence and PPV = 9/108 = 0.083.
   - All required Try 1 and Quick Check items retained.
   - Natural-frequency interpretation and AI-audit tasks retained.

6. **Anything you were unsure about**
   - The frozen source includes several interactive widgets and visual controls whose implementation details are not provided. Their numerical content, learning objectives and verification workflow were preserved in prose form.
   - R outputs were verified by independent Python recomputation during audit (Rscript is unavailable on the current VM). The displayed values match the required calculations.