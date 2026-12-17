```html
<section class="lesson" data-topic="5.9">
  <h2>5.9 Screening and Base Rates</h2>

  <div class="fs15-deck">Companion slides for Topic 5.9 (Screening and Base Rates): <a href="slides/topics/W05/T5_9/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_9/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/iVHhIGk5grQ" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 5.8, Bayes' theorem turned a test result into an answer to a patient's question. This topic slows down and names the four rates that appear inside every screening table. The arithmetic is familiar; the challenge is remembering which denominator belongs to which question.</p>

  <p><strong>Study time: about 60 minutes (5.9.1 25 · 5.9.2 35).</strong></p>

  <p>The chapter's habit remains unchanged: <strong>count first, then divide, and name the denominator.</strong> Most mistakes in screening arise because somebody silently switches denominators halfway through the argument.</p>

  <h3>5.9.1 Sensitivity, Specificity, Positive and Negative Predictive Values</h3>

  <p>The natural-frequency tree from Topic 5.8 gave us four counts: true positives, false positives, false negatives and true negatives. Those counts can be combined into four rates, but each rate answers a different question.</p>

  <div class="callout definition">
    <strong>The four screening rates</strong>
    <ul>
      <li><strong>Sensitivity:</strong> among people who truly have the condition, how many test positive?</li>
      <li><strong>Specificity:</strong> among people who truly do not have the condition, how many test negative?</li>
      <li><strong>Positive predictive value (PPV):</strong> among people who test positive, how many truly have the condition?</li>
      <li><strong>Negative predictive value (NPV):</strong> among people who test negative, how many truly do not have the condition?</li>
    </ul>
  </div>

  <p>The distinction is entirely about direction. Sensitivity and specificity begin with the true condition status. PPV and NPV begin with the observed test result.</p>

  <div class="fsaeq">
\[
\text{Sensitivity}
=
P(+\mid \text{condition})
\]

\[
\text{Specificity}
=
P(-\mid \text{no condition})
\]

\[
\text{PPV}
=
P(\text{condition}\mid +)
\]

\[
\text{NPV}
=
P(\text{no condition}\mid -)
\]
  </div>

  <p>Sensitivity and specificity are read <strong>down the columns</strong>, within each true-status group. PPV and NPV are read <strong>across the rows</strong>, within each test-result group. That change of denominator is the whole distinction.</p>

  <p>The false-positive rate is simply the complement of specificity within the healthy group.</p>

  <div class="fsaeq">
\[
\text{False-positive rate}
=
1-\text{specificity}
\]
  </div>

  <h4>Worked Example: 1,000 People at 4% Prevalence</h4>

  <p>This is the same screening test introduced in Topic 5.8 and used again in Topic 5.10.</p>

  <ul>
    <li>Prevalence = 4%</li>
    <li>Sensitivity = 0.90</li>
    <li>Specificity = 0.92</li>
    <li>Population = 1,000 people</li>
  </ul>

  <p>The natural-frequency table contains:</p>

  <ul>
    <li>TP = 36</li>
    <li>FN = 4</li>
    <li>FP = 76.8</li>
    <li>TN = 883.2</li>
  </ul>

  <p>Now attach the correct denominator to each question.</p>

  <div class="fsaeq">
\[
\text{Sensitivity}
=
\frac{36}{36+4}
=
\frac{36}{40}
=
0.90
\]

\[
\text{Specificity}
=
\frac{883.2}{883.2+76.8}
=
\frac{883.2}{960}
=
0.92
\]

\[
\text{PPV}
=
\frac{36}{36+76.8}
=
\frac{36}{112.8}
=
0.319
\]

\[
\text{NPV}
=
\frac{883.2}{883.2+4}
=
\frac{883.2}{887.2}
=
0.995
\]
  </div>

  <p>If a patient is holding a positive result, PPV is the quantity that answers their question. Sensitivity does not. Specificity does not. Overall accuracy does not.</p>

  <div class="callout note">
    <strong>Net-and-fish analogy</strong><br>
    Sensitivity measures how many fish the net catches out of all the fish in the lake. PPV measures how many things inside the net are actually fish.
    <br><br>
    <strong>Where the picture breaks:</strong> a huge net can catch nearly every fish and still bring up mostly seaweed. A highly sensitive test can therefore produce many false alarms.
  </div>

  <pre class="r-code"># 1,000-person screening table

tp <- 36
fn <- 4
fp <- 76.8
tn <- 883.2

sensitivity <- tp / (tp + fn)
specificity <- tn / (tn + fp)
ppv <- tp / (tp + fp)
npv <- tn / (tn + fn)

sensitivity
specificity
ppv
npv</pre>

  <pre class="r-output">[1] 0.9
[1] 0.92
[1] 0.3191489
[1] 0.9954914</pre>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code above.</li>
      <li>Identify the denominator used by each rate.</li>
      <li>Explain in words why sensitivity and PPV are different despite both involving true positives.</li>
      <li>Check each result by hand from the count table.</li>
    </ol>
  </div>

  <div class="callout warning">
    <strong>Two common mistakes</strong>
    <ul>
      <li>Saying “the test is 90% accurate, so you have a 90% chance” confuses a property of the test with the meaning of a particular result.</li>
      <li>Quoting overall accuracy, (TP + TN)/n, as though it describes a positive result. The healthy group usually dominates that calculation.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> A table gives TP = 45, FN = 5, FP = 95 and TN = 855. Find the sensitivity, specificity and PPV. State the denominator for each.</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
\text{Sensitivity}
=
\frac{45}{45+5}
=
\frac{45}{50}
=
0.90
\]

\[
\text{Specificity}
=
\frac{855}{855+95}
=
\frac{855}{950}
=
0.90
\]

\[
\text{PPV}
=
\frac{45}{45+95}
=
\frac{45}{140}
\approx
0.321
\]
    </div>

    <p>The denominators are 50, 950 and 140 respectively. Each rate answers a different question because each uses a different denominator.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> PPV answers...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> Of positives, how many are sick?</p>
  </div>

  <h3>5.9.2 Effect of Prevalence</h3>

  <p>The four rates are now named. Two of them stay fixed when the test stays fixed. Two of them move when the population changes.</p>

  <div class="callout definition">
    <strong>Prevalence effect</strong><br>
    PPV and NPV depend on prevalence, even when sensitivity and specificity remain unchanged.
  </div>

  <p>At low prevalence, the healthy population is enormous. Even a small false-positive rate applied to a huge group can generate many false alarms. At high prevalence, genuine cases become much more common among the positives.</p>

  <p>Ignoring prevalence is called <strong>base-rate neglect</strong>. In this course it is one form of the recurring H2 error: treating the wrong conditional probability as the one that matters.</p>

  <h4>Worked Example: GP Clinic Versus Specialist Clinic</h4>

  <p>Use exactly the same test:</p>

  <ul>
    <li>Sensitivity = 0.90</li>
    <li>Specificity = 0.92</li>
  </ul>

  <p>Only the prevalence changes.</p>

  <div class="fsaeq">
\[
\text{PPV}
=
\frac{\text{sens}\cdot p}
{\text{sens}\cdot p+(1-\text{spec})(1-p)}
\]
  </div>

  <p>At a GP clinic, prevalence is 4%.</p>

  <div class="fsaeq">
\[
p=0.04
\]

\[
PPV
=
\frac{0.90(0.04)}
{0.90(0.04)+0.08(0.96)}
=
0.319
\]
  </div>

  <p>At a specialist clinic, prevalence is 20%.</p>

  <div class="fsaeq">
\[
p=0.20
\]

\[
PPV
=
\frac{0.90(0.20)}
{0.90(0.20)+0.08(0.80)}
=
0.738
\]
  </div>

  <p>The same test produces a PPV of about 0.32 in the GP clinic and about 0.74 in the specialist clinic. The test did not change. The patients did.</p>

  <div class="callout note">
    <strong>Needles-in-a-haystack analogy</strong><br>
    Prevalence describes how many needles are in the haystack before searching begins. The same detector behaves differently when needles are common than when they are rare.
    <br><br>
    <strong>Where the picture breaks:</strong> real tests do not always have perfectly fixed sensitivity and specificity across every population, so prevalence is not the only source of variation.
  </div>

  <pre class="r-code"># PPV and NPV by prevalence

sens <- 0.90
spec <- 0.92

p <- c(0.005, 0.01, 0.02, 0.04, 0.10, 0.20, 0.50)

ppv <- sens*p / (sens*p + (1-spec)*(1-p))
npv <- spec*(1-p) / (spec*(1-p) + (1-sens)*p)

data.frame(
  Prevalence = p,
  PPV = round(ppv, 3),
  NPV = round(npv, 3)
)</pre>

  <pre class="r-output">  Prevalence   PPV   NPV
1      0.005 0.054 0.999
2      0.010 0.102 0.999
3      0.020 0.187 0.998
4      0.040 0.319 0.995
5      0.100 0.556 0.988
6      0.200 0.738 0.974
7      0.500 0.918 0.902</pre>

  <div class="callout note">
    <strong>Python counterpart</strong>
<pre>sens = 0.90
spec = 0.92

for p in [0.005,0.01,0.02,0.04,0.10,0.20,0.50]:
    ppv = sens*p/(sens*p + (1-spec)*(1-p))
    npv = spec*(1-p)/(spec*(1-p) + (1-sens)*p)
    print(round(p,3), round(ppv,3), round(npv,3))</pre>

<pre>0.005 0.054 0.999
0.01 0.102 0.999
0.02 0.187 0.998
0.04 0.319 0.995
0.1 0.556 0.988
0.2 0.738 0.974
0.5 0.918 0.902</pre>
  </div>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the prevalence table.</li>
      <li>Verify PPV ≈ 0.319 at 4% prevalence.</li>
      <li>Verify PPV ≈ 0.738 at 20% prevalence.</li>
      <li>Explain why sensitivity and specificity stay fixed while PPV changes.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>AI companion task</strong><br>
    Ask Copilot to draft Python code producing PPV and NPV for prevalences 0.5%, 1%, 2%, 4%, 10%, 20% and 50%, using sensitivity 0.90 and specificity 0.92. Before accepting the output, verify that it reproduces PPV ≈ 0.319 at 4% prevalence and PPV ≈ 0.738 at 20% prevalence, and check that the formula exactly matches the one shown above.
  </div>

  <p>Mammography, COVID rapid antigen tests and newborn screening are all described by the same four rates. Any claim about a screening programme is incomplete until you know whether it is quoting sensitivity, specificity, PPV or NPV.</p>

  <p>Airport scanners are often configured for high sensitivity, accepting many false alarms so that genuine threats are rarely missed. The consequence is that the PPV of any single alarm can be low, which is why a secondary check is built into the process rather than acting on the first alert alone.</p>

  <p>The same reasoning applies to plagiarism detectors and AI-text detectors. An advertised accuracy figure tells you very little about what a single flag means for one student, because the interpretation depends on prevalence and on which denominator the reported rate uses.</p>

  <p>Fraud detection faces the same constraint. If a system flags 1% of transactions but only 0.1% of transactions are truly fraudulent, genuine fraud can fill at most one tenth of the flagged row, so most flags must be false alarms however strong the model appears.</p>

  <p>Prevalence also changes across settings. Testing everyone passing through an airport, where prevalence is very low, is a different activity from testing people who already have symptoms, where prevalence is much higher, even when the identical test kit is used.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> At a prevalence of 50%, with sensitivity and specificity both equal to 0.90, what is the PPV?</p>
  </div>

  <div class="answers">
    <p>Start with 1,000 people.</p>

    <div class="fsaeq">
\[
500 \text{ have the condition}
\]

\[
500 \text{ do not}
\]

\[
TP=450
\]

\[
FP=50
\]

\[
PPV
=
\frac{450}{450+50}
=
\frac{450}{500}
=
0.90
\]
    </div>

    <p>The symmetry of the set-up makes PPV equal to 0.90.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> As prevalence falls, PPV...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> falls.</p>
  </div>

  <p><em>You now have every ingredient needed for the audit lab in Topic 5.10: the correct denominator, the prevalence effect, and the habit of recomputing a claim instead of accepting it at face value. These four rates return later in 12.3.2 Confusion Matrix and 12.3.3 Precision and Recall, where the same denominator choices reappear in a machine-learning setting.</em></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Retained the classic mammogram screening reference as a screening application.
   - Used Hong Kong framing through GP clinics, specialist clinics, airport screening and local screening interpretation.

2. **Equation boxes fixed**
   - Rebuilt equation boxes as mathematics-only.
   - Included:
     - Sensitivity = P(+ | condition)
     - Specificity = P(− | no condition)
     - PPV = P(condition | +)
     - NPV = P(no condition | −)
     - False-positive rate = 1 − specificity
     - PPV prevalence formula
     - Full worked calculations for screening rates and prevalence effects
   - Definitions and interpretations moved to prose and callouts.

3. **R code / workbench added**
   - Added R code and outputs for:
     - 1,000-person screening table (sensitivity, specificity, PPV, NPV)
     - PPV/NPV versus prevalence table (0.5%, 1%, 2%, 4%, 10%, 20%, 50%)
   - Added WebR workbench tasks.
   - Added Python counterpart for the prevalence table.
   - Values reproduce PPV ≈ 0.319 at 4% prevalence and PPV ≈ 0.738 at 20% prevalence.

4. **Readings dropped or left empty**
   - No readings included in the lesson body.
   - No DELETE-list readings existed.
   - Verified readings remain credits-only.

5. **Examples / figures / widgets kept**
   - 1,000-person screening table (TP 36, FN 4, FP 76.8, TN 883.2).
   - Sensitivity, specificity, PPV and NPV distinction.
   - GP clinic (4% prevalence, PPV ≈ 0.32) versus specialist clinic (20% prevalence, PPV ≈ 0.74).
   - Base-rate neglect and H2 discussion.
   - Mammography, COVID rapid antigen tests and newborn screening applications.
   - Airport scanner example with high sensitivity and secondary screening.
   - Plagiarism detector and AI-text detector interpretation example.
   - Fraud-detection example (1% flagged versus 0.1% fraudulent).
   - Ask-AI prevalence-table task and verification checklist.
   - Both required Try 1 exercises and Quick Checks.
   - Net-and-fish analogy and needles-in-a-haystack analogy with limitations.

6. **Anything you were unsure about**
   - The frozen source references interactive widgets and sorting activities whose implementation details are not provided. Their educational purpose and numerical content were preserved in prose form.
   - R outputs were verified by Python recomputation during audit because Rscript was unavailable on the audit VM. Two prevalence-table output cells were corrected during revision: PPV at 0.5% prevalence (0.054) and NPV at 20% prevalence (0.974). All other printed values matched the audited computations.