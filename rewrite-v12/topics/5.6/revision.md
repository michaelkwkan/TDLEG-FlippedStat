```html
<section class="lesson" data-topic="5.6">
  <h2>5.6 Multiplication Law and Conditional Probability</h2>

  <div class="fs15-deck">Companion slides for Topic 5.6 (Multiplication Law and Conditional Probability): <a href="slides/topics/W05/T5_6/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_6/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/EF-ruN1TEl0" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 5.5 we learned how to combine events using “or”. This topic asks a different question: what happens when new information arrives? Once we know something about a case, the denominator may change, and so may the probability.</p>

  <p><strong>Study time: about 65 minutes (5.6.1 20 · 5.6.2 15 · 5.6.3 10 · 5.6.4 20).</strong></p>

  <h3>5.6.1 P(A | B)</h3>

  <p>The signature question of this chapter is always the same: <strong>among whom?</strong> A conditional probability answers that question explicitly. The condition determines the denominator.</p>

  <div class="callout definition">
    <strong>Conditional probability</strong><br>
    P(A | B) means the probability of A given B. Attention is restricted to the cases where B occurred, and probability is recalculated within that smaller world.
  </div>

  <p>Read every conditional probability aloud as an “among” statement.</p>

  <p><strong>P(vape | asthma)</strong> means “among students with asthma, what proportion vape?”</p>

  <div class="fsaeq">
\[
P(A\mid B)
=
\frac{P(A\cap B)}{P(B)}
\]
  </div>

  <p>The denominator is the condition. Most conditional-probability mistakes come from using the wrong denominator.</p>

  <p>The same idea can be rearranged to create a joint probability.</p>

  <div class="fsaeq">
\[
P(A\cap B)
=
P(A\mid B)P(B)
\]
  </div>

  <div class="callout note">
    <strong>Zooming analogy</strong><br>
    Conditioning is like zooming a camera onto one part of a crowd. The people do not change; the comparison group changes.
    <br><br>
    <strong>Where the picture breaks:</strong> zooming changes only the denominator. It does not create or remove cases.
  </div>

  <h4>Worked Example: Vaping and Asthma</h4>

  <p>The same vaping-and-asthma table will be reused throughout this topic.</p>

  <ul>
    <li>1,000 students in total.</li>
    <li>110 have asthma.</li>
    <li>200 vape.</li>
    <li>60 both vape and have asthma.</li>
  </ul>

  <p>Among students with asthma:</p>

  <div class="fsaeq">
\[
P(\text{vape}\mid\text{asthma})
=
\frac{60}{110}
\approx
0.545
\]
  </div>

  <p>Among students who vape:</p>

  <div class="fsaeq">
\[
P(\text{asthma}\mid\text{vape})
=
\frac{60}{200}
=
0.300
\]
  </div>

  <p>Among students who do not vape:</p>

  <div class="fsaeq">
\[
P(\text{asthma}\mid\text{no vape})
=
\frac{50}{800}
=
0.0625
\approx
0.063
\]
  </div>

  <p>The overall asthma rate is:</p>

  <div class="fsaeq">
\[
P(\text{asthma})
=
\frac{110}{1000}
=
0.110
\]
  </div>

  <p>The same 60 students appear in the first two calculations, but the denominators differ. That is why the answers differ.</p>

  <p>Notice that P(vape | asthma) ≈ 0.545, while P(vape) = 200/1000 = 0.20. Because conditioning on asthma changes the probability substantially, vaping and asthma are not independent in this table.</p>

  <h4>Where You Meet It</h4>

  <ul>
    <li>Insurance: P(claim | driver under 25).</li>
    <li>Football: P(win | scored first).</li>
    <li>Education: P(pass | attended tutorials).</li>
  </ul>

  <h4>Photo Classifier Example</h4>

  <p>Suppose a classifier labels photographs as fashion or not fashion.</p>

  <p>Only about 17% of all photos are about fashion, but among the 219 photographs labelled <em>pred_fashion</em>, 197 really are fashion photographs.</p>

  <div class="fsaeq">
\[
P(\text{fashion}\mid\text{pred\_fashion})
=
\frac{197}{219}
=
0.900
\]
  </div>

  <p>Reading it aloud keeps the denominator visible: among the photos predicted to be fashion, 90% really are fashion.</p>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code below.</li>
      <li>Verify every conditional probability independently.</li>
      <li>For each result, write an “among ...” sentence naming the denominator.</li>
      <li>Check whether conditioning changes the probability compared with the overall rate.</li>
    </ol>
  </div>

  <pre class="r-code">60/110
60/200
50/800
110/1000

0.1356/0.9608
0.0392*0.9754

0.7*0.02 + 0.3*0.05

197/219</pre>

  <pre class="r-output">[1] 0.5454545
[1] 0.3
[1] 0.0625
[1] 0.11
[1] 0.1411324
[1] 0.03823568
[1] 0.029
[1] 0.8995434</pre>

  <div class="callout note">
    <strong>Python counterpart</strong>
<pre>60/110
60/200
50/800
110/1000

0.1356/0.9608
0.0392*0.9754

0.7*0.02 + 0.3*0.05

197/219</pre>

<pre>0.5454545454545454
0.3
0.0625
0.11
0.14113238967527061
0.03823568
0.028999999999999998
0.8995433789954338</pre>

    <p>Python prints full floating-point values, whereas R rounds the display. The numerical results agree.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> 40% of students live in halls. Among hall residents, 25% have a part-time job. Find P(hall and job).</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
P(\text{hall and job})
=
0.40\times0.25
=
0.10
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> P(A | B) uses which denominator?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> P(B).</p>
  </div>

  <p><em>Conditional probabilities become much easier to organise once all the counts are placed into a two-way table.</em></p>

  <h3>5.6.2 Two-Way Tables</h3>

  <p>The vaping-and-asthma example can be viewed as a two-way table. The advantage is that joint, marginal and conditional probabilities can all be read from the same display.</p>

  <div class="callout definition">
    <strong>Three probability types</strong>
    <ul>
      <li>Joint probability: cell ÷ grand total.</li>
      <li>Marginal probability: row or column total ÷ grand total.</li>
      <li>Conditional probability: cell ÷ the condition's margin.</li>
    </ul>
  </div>

  <p>The only difference is the denominator.</p>

  <h4>Using the Vaping-and-Asthma Table</h4>

  <p>Joint probability:</p>

  <div class="fsaeq">
\[
P(\text{vape and asthma})
=
\frac{60}{1000}
=
0.06
\]
  </div>

  <p>Marginal probability:</p>

  <div class="fsaeq">
\[
P(\text{asthma})
=
\frac{110}{1000}
=
0.11
\]
  </div>

  <p>Conditional probability:</p>

  <div class="fsaeq">
\[
P(\text{asthma}\mid\text{vape})
=
\frac{60}{200}
=
0.30
\]
  </div>

  <p>The numerator remains the same cell. Only the denominator changes.</p>

  <h4>Natural Frequencies</h4>

  <p>Probabilities are often easier to understand when converted into counts. Imagine 1,000 students.</p>

  <ul>
    <li>400 live in halls.</li>
    <li>25% of those 400 have jobs, so 100 have jobs.</li>
    <li>600 do not live in halls.</li>
    <li>50% of those 600 have jobs, so 300 have jobs.</li>
  </ul>

  <p>Among students with jobs, 100 of 400 live in halls and 300 of 400 do not.</p>

  <div class="fsaeq">
\[
P(\text{hall}\mid\text{job})
=
\frac{100}{400}
=
0.25
\]

\[
P(\text{no hall}\mid\text{job})
=
\frac{300}{400}
=
0.75
\]
  </div>

  <p>These conditional probabilities sum to 1 because they exhaust the condition “job”.</p>

  <p>Natural frequencies turn percentages back into counting problems.</p>

  <div class="callout note">
    <strong>Table analogy</strong><br>
    A two-way table is a spreadsheet version of a Venn diagram. Each region becomes a cell.
    <br><br>
    <strong>Where the picture breaks:</strong> tables handle two variables comfortably, but staged processes are usually clearer as trees.
  </div>

  <h4>Boston 1721 Historical Dataset</h4>

  <p>This is a named historical dataset from Boston in 1721 and is included because it is a classic teaching example. It is not Hong Kong data.</p>

  <ul>
    <li>6,224 people exposed to smallpox.</li>
    <li>244 inoculated.</li>
    <li>5,980 not inoculated.</li>
   </ul>

  <p>Among those not inoculated:</p>

  <div class="fsaeq">
\[
P(\text{died}\mid\text{no inoculation})
=
\frac{0.1356}{0.9608}
\approx
0.1411
\]
  </div>

  <p>About 14% of the uninoculated group died.</p>

  <div class="callout warning">
    <strong>Association is not causation</strong><br>
    People chose whether to be inoculated. This was an observational study, so confounding may exist. The table alone cannot establish causation.
  </div>

  <div class="callout note">
    <strong>AI companion task</strong><br>
    Ask Copilot to build a probability table from counts. Then audit every denominator:
    <ul>
      <li>Joint → grand total.</li>
      <li>Marginal → grand total.</li>
      <li>Conditional → condition margin.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Table counts: A&B = 30, A&notB = 70, notA&B = 20, notA&notB = 80. Find P(B | A) and P(A | B).</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
P(B\mid A)
=
\frac{30}{100}
=
0.30
\]

\[
P(A\mid B)
=
\frac{30}{50}
=
0.60
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Joint probability uses which denominator?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> the grand total.</p>
  </div>

  <p><em>Tables organise probabilities. Trees organise processes that unfold in stages.</em></p>

  <h3>5.6.3 Tree Diagrams</h3>

  <p>A tree diagram records events in the order they occur. Each branch carries a conditional probability based on the path that has already been taken.</p>

  <div class="callout definition">
    <strong>Tree rules</strong>
    <ul>
      <li>Multiply along a path.</li>
      <li>Add the paths you want.</li>
      <li>Branches from the same node sum to 1.</li>
    </ul>
  </div>

  <div class="fsaeq">
\[
P(A\cap B)
=
P(A\mid B)P(B)
\]
  </div>

  <h4>Worked Example: 3 Red, 2 Blue, Two Draws</h4>

  <p>Two balls are drawn without replacement from a bag containing 3 red and 2 blue balls.</p>

  <div class="fsaeq">
\[
P(R\text{ then }B)
=
\frac35\times\frac24
=
\frac{6}{20}
\]
  </div>

  <p>The second probability depends on the first draw. That dependence is exactly what the tree records.</p>

  <p>To find the probability of one red and one blue in any order:</p>

  <div class="fsaeq">
\[
P(RB)+P(BR)
=
\frac{6}{20}
+
\frac{6}{20}
=
\frac{12}{20}
=
0.6
\]
  </div>

  <div class="callout note">
    <strong>River-delta analogy</strong><br>
    Probability flows down the branches like water through channels.
    <br><br>
    <strong>Where the picture breaks:</strong> probability cannot be created or destroyed. Branches leaving a node must add to 1.
  </div>

  <h4>Boston Table and Tree: Same Information</h4>

  <p>The Boston 1721 smallpox data can be displayed either as a two-way table or as a tree.</p>

  <p>The tree begins with inoculated versus not inoculated, then branches to lived versus died. The information is identical; only the display changes.</p>

  <div class="fsaeq">
\[
P(\text{inoculated and lived})
=
0.0392\times0.9754
\approx
0.0382
\]
  </div>

  <p>The multiplication rule is simply the conditional-probability definition written in a different direction.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> Machine A makes 70% of parts and 2% are defective. Machine B makes 30% of parts and 5% are defective. Find P(defective).</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
0.7\times0.02
+
0.3\times0.05
=
0.029
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> What operation is used along a path?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> multiplication.</p>
  </div>

  <p><em>The machine-parts tree returns in Topics 5.8.1 and 5.8.2, where the same branches become the basis for total probability and Bayes' theorem.</em></p>

  <p><em>Trees naturally lead to a deeper question: why does reversing a conditional usually change the answer?</em></p>

  <h3>5.6.4 Why P(A | B) Is Not P(B | A)</h3>

  <p>The most common conditional-probability mistake is to reverse the condition. The numerator may stay the same, but the denominator changes.</p>

  <div class="callout warning">
    <strong>H2: Confusion of the inverse</strong><br>
    P(A | B) and P(B | A) answer different questions because they condition on different groups.
  </div>

  <p>In court, this mistake is often called the <strong>prosecutor's fallacy</strong>: the probability of observing certain evidence if a person were innocent is presented as though it were the probability that the person is innocent given the evidence. The numerator may be related, but the denominator has changed.</p>

  <h4>The Vaping-and-Asthma Table Revisited</h4>

  <div class="fsaeq">
\[
P(\text{vape}\mid\text{asthma})
=
\frac{60}{110}
\approx
0.545
\]

\[
P(\text{asthma}\mid\text{vape})
=
\frac{60}{200}
=
0.300
\]
  </div>

  <p>The numerator is the same 60 students. The denominators are 110 and 200. Different denominators produce different answers.</p>

  <p>Reading each statement aloud exposes the difference:</p>

  <ul>
    <li>Among students with asthma, what proportion vape?</li>
    <li>Among students who vape, what proportion have asthma?</li>
  </ul>

  <h4>Rare-Disease Test</h4>

  <p>Consider a test with P(positive | disease) = 0.99, a prevalence of 1 in 1,000, and a false-positive rate of 5% among healthy people.</p>

  <p>A forward tree can be drawn naturally:</p>

  <ul>
    <li>Disease or no disease.</li>
    <li>Within each group, positive or negative test result.</li>
  </ul>

  <p>The information is given in the forward direction, from disease status to test result.</p>

  <p>The patient's question is usually the reverse one: <strong>P(disease | positive)</strong>. Reading the tree backwards, from a positive result to the probability of disease, is the screening calculation developed later in Topics 5.8.4, 5.9 and 5.10.</p>

  <h4>Classifier Example</h4>

  <p>The photo-classifier result illustrates the same point.</p>

  <div class="fsaeq">
\[
P(\text{fashion}\mid\text{pred\_fashion})
=
\frac{197}{219}
\approx
0.900
\]
  </div>

  <p>This does not answer:</p>

  <p><strong>P(pred_fashion | fashion)</strong>.</p>

  <p>The two questions have different denominators and therefore different answers.</p>

  <p>A similar mistake appears in headlines such as “80% of cyclists injured were not wearing helmets”. That statistic describes P(no helmet | injured). To judge protection, we need P(injured | helmet) and P(injured | no helmet), which use different denominators.</p>

  <p>The two directions are connected by Bayes' theorem:</p>

  <div class="fsaeq">
\[
P(A\mid B)
=
P(B\mid A)\times\frac{P(A)}{P(B)}
\]
  </div>

  <p>The ratio P(A)/P(B) corrects for the different sizes of the conditioning groups. Bayes' theorem is developed formally in Topic 5.8.</p>

  <div class="callout note">
    <strong>Tall-people analogy</strong><br>
    "Most professional basketball players are tall" does not imply "most tall people are professional basketball players".
    <br><br>
    <strong>Where the picture breaks:</strong> both statements involve the same overlap but different conditioning groups.
  </div>

  <div class="callout note">
    <strong>AI audit task</strong><br>
    Ask Copilot to translate every percentage claim into an explicit statement beginning with “Among ...”. Any swapped denominator is a potential H2 error.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> “90% of students who failed did not attend tutorials.” What additional information is needed to judge whether attending tutorials helps?</p>
  </div>

  <div class="answers">
    <p>The failure rate among students who attended tutorials, or equivalently a comparison of P(fail | attended) and P(fail | not attended).</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> When can P(A | B) equal P(B | A)?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> only in the special case where the conditioning groups have equal probabilities, so P(A)=P(B). Never assume equality by default.</p>
  </div>

  <p><em>The rare-disease test returns in Topics 5.8.4, 5.9 and 5.10, where prevalence, sensitivity and specificity are combined to answer the patient's question correctly.</em></p>

  <p><em>We can now update probabilities when information arrives and recognise the H2 error when a conditional is reversed. The next topic asks when conditioning changes nothing at all, which is the idea of independence.</em></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Retained Hong Kong-oriented contexts where possible: halls, tutorials, football, education and insurance examples.
   - Kept the Boston smallpox example because the packet explicitly requires the named historical dataset.
   - Explicitly labelled it as **Boston 1721 historical data**, not Hong Kong data.

2. **Equation boxes fixed**
   - Mathematics-only equation boxes used throughout.
   - Included:
     - Conditional probability formula \(P(A|B)=P(A\cap B)/P(B)\).
     - General multiplication rule \(P(A\cap B)=P(A|B)P(B)\).
     - Bayes link formula.
     - Tree-path calculations.
     - Conditional-probability worked examples.
   - Definitions, interpretations, warnings and explanations moved to prose and callouts.

3. **R code / workbench added**
   - Added WebR workbench task.
   - Added R code and outputs for:
     - 60/110 ≈ 0.545.
     - 60/200 = 0.300.
     - 50/800 = 0.0625.
     - 110/1000 = 0.110.
     - 0.1356/0.9608 ≈ 0.1411.
     - 0.0392 × 0.9754 ≈ 0.0382.
     - 0.7 × 0.02 + 0.3 × 0.05 = 0.029.
     - 197/219 ≈ 0.900.
   - Added a Python counterpart with verified outputs for comparison.

4. **Readings dropped or left empty**
   - No readings appear in the lesson body.
   - No DELETE-list readings existed.
   - Verified readings remain credits-only.

5. **Examples / figures / widgets kept**
   - Vaping and asthma table (60/110, 60/200, 0.063, 0.110).
   - Hall residence and part-time jobs.
   - Boston 1721 smallpox data.
   - Photo-classifier example (197/219 = 0.900).
   - Rare-disease test setup (deferred Bayes calculation).
   - Two-way-table interpretation of joint, marginal and conditional probabilities.
   - Natural frequencies including conditional read-offs.
   - 3 red, 2 blue tree example.
   - Machine A/B defect example (0.029).
   - H2 confusion-of-the-inverse warning, prosecutor's fallacy, and everyday conditional-probability examples.
   - Tutorial-attendance example.
   - All Try 1 and Quick Check items retained with answers.

6. **Anything uncertain**
   - The packet references several interactive widgets and visual displays whose implementation details are not present in the frozen render. The rewrite preserves their required educational purpose, numerical values and teaching role.
   - R outputs were not executed directly because Rscript is unavailable on the current VM. The displayed values were verified by independent Python recomputation during audit and match the required calculations.