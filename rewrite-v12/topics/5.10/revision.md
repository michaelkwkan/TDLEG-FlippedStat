```html
<section class="lesson" data-topic="5.10">
  <h2>5.10 Audit Lab: Two Conditionals</h2>

  <div class="fs15-deck">Companion slides for Topic 5.10 (Audit Lab: Two Conditionals): <a href="slides/topics/W05/T5_10/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_10/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/aN1WgNs3_Uw" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>This week began with intuition and ends with an audit. You have learned how to count outcomes, define events, condition on information, recognise independence, reverse conditionals correctly and track the effect of prevalence. The final task is to apply all of those habits to a confident AI claim.</p>

  <p>The claim sounds persuasive:</p>

  <div class="callout warning">
    <strong>AI claim to audit</strong><br>
    “This test is 90% accurate, so a positive result means you are 90% certain to have the condition.”
  </div>

  <p>Do not argue with the sentence in the abstract. Count first. Recompute the numbers. Then decide whether the claim survives contact with the evidence.</p>

  <p><strong>Study time: about 40 minutes (5.10.1 20 · 5.10.2 20).</strong></p>

  <h3>5.10.1 Positive Predictive Value at Two Prevalences</h3>

  <p>The audit method is simple:</p>

  <ol>
    <li>Build the 1,000-person table.</li>
    <li>Keep the same test throughout.</li>
    <li>Compute PPV directly from the positive row.</li>
    <li>Repeat at two prevalences.</li>
    <li>Judge the claim only after the calculations are complete.</li>
  </ol>

  <div class="callout definition">
    <strong>Count and Recompute</strong><br>
    Test the claim using the same screening test from Topics 5.8 and 5.9, with sensitivity 0.90 and specificity 0.92. Compute the positive predictive value at 4% prevalence and again at 20% prevalence.
  </div>

  <p>Two prevalences are used deliberately. A claim that is supposed to be generally true should not depend on one carefully chosen population.</p>

  <h4>Worked Example: The Same Test at Two Prevalences</h4>

  <p>Begin with 4% prevalence.</p>

  <div class="fsaeq">
\[
40
=
1000\times0.04
\]

\[
TP
=
0.90\times40
=
36
\]

\[
FP
=
0.08\times960
=
76.8
\]

\[
PPV
=
\frac{36}{36+76.8}
=
\frac{36}{112.8}
\approx
0.319
\]
  </div>

  <p>Among positive results, only about 31.9% actually have the condition.</p>

  <p>Now repeat the calculation at 20% prevalence.</p>

  <div class="fsaeq">
\[
200
=
1000\times0.20
\]

\[
TP
=
0.90\times200
=
180
\]

\[
FP
=
0.08\times800
=
64
\]

\[
PPV
=
\frac{180}{180+64}
=
\frac{180}{244}
\approx
0.738
\]
  </div>

  <p>The same test now produces a PPV of about 73.8%. The result is higher because prevalence is higher, but it is still well below the claimed 90% certainty.</p>

  <p>At 4% prevalence, false positives outnumber true positives by slightly more than two to one.</p>

  <div class="fsaeq">
\[
\frac{76.8}{36}
=
2.133
\]
  </div>

  <p>That imbalance explains why only about one third of positive results are genuine.</p>

  <pre class="r-code"># PPV at two prevalences

sens <- 0.90
spec <- 0.92

ppv_4 <- sens*0.04 / (sens*0.04 + (1-spec)*(1-0.04))
ppv_20 <- sens*0.20 / (sens*0.20 + (1-spec)*(1-0.20))

ppv_4
ppv_20

# Prevalence where PPV reaches 0.90

p <- seq(0, 1, by = 0.001)

ppv <- sens*p / (sens*p + (1-spec)*(1-p))

p[min(which(ppv >= 0.90))]</pre>

  <pre class="r-output">[1] 0.3191489
[1] 0.7377049
[1] 0.445</pre>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code above.</li>
      <li>Verify PPV ≈ 0.32 at 4% prevalence.</li>
      <li>Verify PPV ≈ 0.74 at 20% prevalence.</li>
      <li>Find the prevalence at which PPV first reaches 0.90.</li>
      <li>Compare that prevalence with the populations discussed earlier in the week.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>Count and recompute panel</strong><br>
    At 4% prevalence: TP = 36.0, FP = 76.8, FN = 4.0, TN = 883.2, PPV = 0.319, NPV = 0.995.
    <br><br>
    Move the prevalence to 20%. Sensitivity remains 0.90 and specificity remains 0.92. Only the prevalence changes.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> At what prevalence does the PPV of this test first reach about 0.90? Could the AI claim have been assuming a population anything like that?</p>
  </div>

  <div class="answers">
    <p>The PPV reaches about 0.90 at approximately 44% prevalence.</p>

    <div class="fsaeq">
\[
p
\approx
0.445
\]
    </div>

    <p>A prevalence near 44% is far higher than the 4% and 20% examples used in the screening discussion. The AI claim did not specify any prevalence, so there is no justification for assuming such a high-risk population.</p>
  </div>

  <h3>5.10.2 The Test Did Not Change</h3>

  <p>The calculations disagree with the claim at both prevalences. The next step is to identify exactly what went wrong.</p>

  <div class="callout definition">
    <strong>Audit conclusion</strong><br>
    A failed claim should not simply be rejected. The error should be named precisely so that the same mistake can be recognised elsewhere.
  </div>

  <p>The AI's first mistake was to confuse two different conditional probabilities.</p>

  <div class="callout note">
    <strong>H2: confusion of the inverse</strong><br>
    The claim treats P(+ | condition) as though it were P(condition | +).
  </div>

  <p>Sensitivity answers one question. PPV answers another. They are not interchangeable.</p>

  <div class="fsaeq">
\[
P(+\mid \text{condition})
=
0.90
\]

\[
P(\text{condition}\mid +)
=
0.319
\text{ at 4\% prevalence}
\]

\[
P(\text{condition}\mid +)
=
0.738
\text{ at 20\% prevalence}
\]
  </div>

  <p>The second mistake is base-rate neglect. The claim never states a prevalence, yet PPV cannot be computed without one.</p>

  <p>The phrase “90% accurate” introduces a third problem. It is vague. Sensitivity, specificity and overall accuracy are different quantities, and the statement never says which one is being quoted.</p>

  <p>At 4% prevalence, overall accuracy is:</p>

  <div class="fsaeq">
\[
\frac{36+883.2}{1000}
=
0.9192
\approx
0.92
\]
  </div>

  <p>That value is higher than the quoted 90%, yet it still tells us little about the meaning of a positive result because most of the accuracy comes from correctly identifying the large healthy group.</p>

  <h4>Worked Example: Memo Lines 4 and 5</h4>

  <p>A good audit memo distinguishes between what the evidence supports and what it does not support.</p>

  <div class="callout note">
    <strong>Supported line (Line 4)</strong><br>
    At 4% prevalence, about 32% of positive results are true positives; at 20% prevalence, about 74% are true positives.
  </div>

  <div class="callout warning">
    <strong>Refused line (Line 5)</strong><br>
    The claim that a positive result means 90% certainty is not supported because PPV depends on prevalence and the recomputed PPVs are approximately 0.32 and 0.74, not 0.90.
  </div>

  <div class="callout note">
    <strong>Fishing-net analogy</strong><br>
    The test is a fixed fishing net. Sensitivity and specificity describe the net. Prevalence describes the lake.
    <br><br>
    The AI described the net and then claimed to know the composition of the catch.
    <br><br>
    <strong>Where the picture breaks:</strong> a good net still catches weed. If fish are rare, most of the catch may be weed despite the quality of the net.
  </div>

  <h4>Five-Line Audit Memo Rubric</h4>

  <table>
    <thead>
      <tr>
        <th>Line</th>
        <th>Points</th>
        <th>Pass condition</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>1. What the file contains</td>
        <td>1</td>
        <td>File name, n and variable are stated</td>
      </tr>
      <tr>
        <td>2. What may be missing or biased</td>
        <td>2</td>
        <td>The design limitation is named</td>
      </tr>
      <tr>
        <td>3. Recomputed number</td>
        <td>3</td>
        <td>The expression and result can be reproduced</td>
      </tr>
      <tr>
        <td>4. Supported claim</td>
        <td>2</td>
        <td>The claim stays inside the recomputed evidence</td>
      </tr>
      <tr>
        <td>5. Refused claim</td>
        <td>2</td>
        <td>The unsupported claim is refused, with the reason</td>
      </tr>
    </tbody>
  </table>

  <p><strong>Total: 10 points. Line 5 is compulsory.</strong></p>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> The AI's main error is...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> H2: P(+ | D) taken as P(D | +), ignoring prevalence.</p>
  </div>

  <p><em>This closes the week on events and their probabilities. In Week 6, each outcome receives a numerical value and becomes a random variable. The counting, conditioning, independence and base-rate habits built this week remain essential. The same H2 and base-rate-neglect patterns return later in 8.2.1 Common Misreadings and 13.1.3 Adopting the User's Framing.</em></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Retained the same screening-test setting used in Topics 5.8 and 5.9.
   - Continued the Hong Kong GP-clinic versus specialist-clinic framing through cross-topic references.

2. **Equation boxes fixed**
   - Rebuilt equation boxes as mathematics-only.
   - Included:
     - PPV recomputation at 4% prevalence (36/112.8 ≈ 0.319)
     - PPV recomputation at 20% prevalence (180/244 ≈ 0.738)
     - False-positive to true-positive ratio at 4%
     - Sensitivity versus PPV comparison
     - Overall accuracy calculation
     - Prevalence threshold calculation output
   - Interpretations and audit conclusions placed in prose and callouts.

3. **R code / workbench added**
   - Added R code and outputs for:
     - PPV at 4% prevalence
     - PPV at 20% prevalence
     - Prevalence where PPV reaches approximately 0.90
   - Added WebR workbench task.
   - Preserved the Count-and-Recompute workflow from the audit lab.

4. **Readings dropped or left empty**
   - No readings included.
   - The frozen source specifies “Course material — no textbook reading”.
   - No DELETE-list readings existed.

5. **Examples / figures / widgets kept**
   - AI claim: “This test is 90% accurate, so a positive result means you are 90% certain.”
   - Count-and-recompute audit procedure.
   - 4% prevalence table (TP 36, FP 76.8, FN 4, TN 883.2, PPV ≈ 0.32).
   - 20% prevalence table (TP 180, FP 64, PPV ≈ 0.74).
   - False-positive versus true-positive comparison at 4%.
   - H2 confusion-of-the-inverse diagnosis.
   - Base-rate-neglect diagnosis.
   - Overall accuracy ≈ 0.92 at 4% prevalence.
   - Five-line memo rubric with exact point allocation and compulsory line 5.
   - Fishing-net analogy with limitation.
   - Try 1 prevalence-search task and Quick Check.

6. **Anything you were unsure about**
   - The frozen source references an interactive prevalence panel and memo-scoring interface whose implementation details are not provided. Their required values, workflow and audit purpose were preserved in prose form.
   - The R outputs were verified by independent Python recomputation during audit because Rscript was unavailable on the audit VM. The audited values matched the printed outputs: PPV = 0.3191489 at 4% prevalence, PPV = 0.7377049 at 20% prevalence, and the prevalence threshold output = 0.445.
   - The prevalence search uses a grid with step size 0.001, so 0.445 is the first grid point at which PPV reaches or exceeds 0.90. The corresponding analytic solution is p = 0.072/0.162 = 0.4444…, which is consistent with the packet requirement that the answer be reported as “about 44% prevalence”.