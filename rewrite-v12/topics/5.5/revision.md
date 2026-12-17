```html
<section class="lesson" data-topic="5.5">
  <h2>5.5 Addition Law</h2>

  <div class="fs15-deck">Companion slides for Topic 5.5 (Addition Law): <a href="slides/topics/W05/T5_5/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_5/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/uvUGHhXqOWk" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 5.4 we learned how to count outcomes. We now move from counting outcomes to combining events. The question sounds simple: what is the probability that event A or event B occurs? The answer is usually "add, then correct for overlap".</p>

  <p><strong>Study time: about 60 minutes (5.5.1 30 · 5.5.2 15 · 5.5.3 15).</strong></p>

  <h3>5.5.1 Two Events</h3>

  <p>The counting habit from this chapter still applies. Before writing any formula, identify the overlap. If some cases belong to both events, adding the two probabilities counts those cases twice.</p>

  <div class="callout definition">
    <strong>General addition law</strong><br>
    For any two events, the probability of A or B equals the probability of A plus the probability of B, minus the probability that both occur.
  </div>

  <div class="fsaeq">
\[
P(A\cup B)=P(A)+P(B)-P(A\cap B)
\]
  </div>

  <p>In statistics, <strong>or</strong> is inclusive unless stated otherwise. "A or B" means A, B or both.</p>

  <p>The overlap is not optional. It must come from data, a table, a Venn diagram or a stated assumption. If the overlap is unknown, the union is unknown.</p>

  <p>The same relationship can be rearranged.</p>

  <div class="fsaeq">
\[
P(A\cap B)=P(A)+P(B)-P(A\cup B)
\]
  </div>

  <p>Any three of the four quantities determine the fourth.</p>

  <h4>Worked Example: Economics or Psychology</h4>

  <p>Return to the 100 students from Topic 5.2.</p>

  <ul>
    <li>30 study Economics.</li>
    <li>25 study Psychology.</li>
    <li>10 study both.</li>
  </ul>

  <p>Fill the Venn diagram from the inside out.</p>

  <ul>
    <li>Economics only = 20</li>
    <li>Both = 10</li>
    <li>Psychology only = 15</li>
    <li>Neither = 55</li>
  </ul>

  <div class="fsaeq">
\[
P(E\cup P)
=
0.30+0.25-0.10
=
0.45
\]
  </div>

  <p>Among 100 students, 45 study Economics, Psychology or both. The overlap of 10 students is the part that would otherwise be counted twice.</p>

  <div class="callout note">
    <strong>Invitation-list analogy</strong><br>
    Imagine counting guests from two invitation lists. Anyone appearing on both lists must be counted once, not twice.
    <br><br>
    <strong>Where the picture breaks:</strong> if the overlap is unknown, the total guest count is unknown too. The overlap must be measured, not guessed.
  </div>

  <div class="callout note">
    <strong>Venn diagram: union and positive association</strong><br>
    P(A)=0.30, P(B)=0.25, P(A∩B)=0.10 gives P(A∪B)=0.45.
    <br><br>
    <strong>Positively associated (P(A)P(B)=0.075)</strong>.
    <br>
    Comparison:
    P(A)P(B)=0.30×0.25=0.075, whereas P(A∩B)=0.10.
    This previews the idea of dependence and independence in Topic 5.7.
  </div>

  <h4>Diamonds or Face Cards</h4>

  <p>A standard deck contains 13 diamonds and 12 face cards. Three cards are both diamonds and face cards: J♦, Q♦ and K♦.</p>

  <div class="fsaeq">
\[
P(\text{diamond})
=
\frac{13}{52}
\]

\[
P(\text{face card})
=
\frac{12}{52}
\]

\[
P(\text{diamond or face card})
=
\frac{13}{52}
+
\frac{12}{52}
-
\frac{3}{52}
=
\frac{22}{52}
=
\frac{11}{26}
\]
  </div>

  <p>The region counts are:</p>

  <ul>
    <li>10 diamonds but not face cards</li>
    <li>3 both</li>
    <li>9 face cards but not diamonds</li>
  </ul>

  <p>Adding the three disjoint regions gives 22 cards.</p>

  <h4>A Classic Dataset Example</h4>

  <p><strong>US LendingClub dataset (OpenIntro Statistics).</strong> Among 10,000 loans:</p>

  <ul>
    <li>1,495 were joint applications.</li>
    <li>4,789 borrowers held a mortgage.</li>
    <li>950 belonged to both groups.</li>
  </ul>

  <p>This is a named US dataset and is included because it is a standard teaching example, not because it represents Hong Kong borrowers.</p>

  <div class="fsaeq">
\[
1495+4789-950
=
5334
\]
  </div>

  <p>Therefore 5,334 of the 10,000 loans were either joint applications, mortgage holders, or both.</p>

  <div class="fsaeq">
\[
P(\text{joint or mortgage})
=
\frac{5334}{10000}
=
0.5334
\]
  </div>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code below.</li>
      <li>Verify the Economics/Psychology result.</li>
      <li>Verify the card calculation.</li>
      <li>Verify the languages inclusion–exclusion calculation.</li>
      <li>Verify the LendingClub union probability.</li>
      <li>Check every result independently using a calculator or spreadsheet.</li>
    </ol>
  </div>

  <pre class="r-code">0.30 + 0.25 - 0.10

13/52 + 12/52 - 3/52

22/52

50 + 40 + 20 - 15 - 8 - 6 + 3

100 - (50 + 40 + 20 - 15 - 8 - 6 + 3)

(1495 + 4789 - 950) / 10000</pre>

  <pre class="r-output">[1] 0.45
[1] 0.4230769
[1] 0.4230769
[1] 84
[1] 16
[1] 0.5334</pre>

  <div class="callout note">
    <strong>Python counterpart</strong>
    <pre>0.30 + 0.25 - 0.10
13/52 + 12/52 - 3/52
22/52
50 + 40 + 20 - 15 - 8 - 6 + 3
100 - 84
(1495 + 4789 - 950) / 10000</pre>

    <pre>0.45000000000000007
0.4230769230769231
0.4230769230769231
84
16
0.5334</pre>

    <p>Python prints full floating-point values, whereas R rounds the display. The numerical results agree.</p>
  </div>

  <div class="callout warning">
    <strong>Boole's inequality</strong><br>
    The sum P(A)+P(B) is always an upper bound for P(A∪B). Equality occurs only when the overlap is empty.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> P(A)=0.6, P(B)=0.5 and P(A∪B)=0.8. Find P(A∩B).</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
P(A\cap B)
=
0.6+0.5-0.8
=
0.3
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Why is P(A∩B) subtracted?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> because the overlap was counted twice.</p>
  </div>

  <p><em>The next step is the special case where the overlap is exactly zero.</em></p>

  <h3>5.5.2 Mutually Exclusive Events</h3>

  <p>Sometimes two events cannot occur together. In that situation there is no overlap to subtract.</p>

  <div class="callout definition">
    <strong>Mutually exclusive (disjoint) events</strong><br>
    Two events are mutually exclusive if they cannot occur simultaneously.
  </div>

  <div class="fsaeq">
\[
P(A\cap B)=0
\]
  </div>

  <p>Substituting this into the addition law gives:</p>

  <div class="fsaeq">
\[
P(A\cup B)
=
P(A)+P(B)
\]
  </div>

  <h4>Worked Example: One Die</h4>

  <p>The events "roll a 2" and "roll a 5" cannot happen on the same throw.</p>

  <div class="fsaeq">
\[
P(2\text{ or }5)
=
\frac16+\frac16
=
\frac26
\]
  </div>

  <p>Now compare that with:</p>

  <ul>
    <li>Even number</li>
    <li>Number greater than 3</li>
  </ul>

  <p>These overlap at 4 and 6, so the simple addition rule does not apply.</p>

  <div class="callout note">
    <strong>Rooms-with-no-shared-doorway analogy</strong><br>
    Disjoint events are like rooms that do not connect. A person can be in one room or the other, but never both.
    <br><br>
    <strong>Where the picture breaks:</strong> categories that appear exclusive may not be exclusive in real data. A student can take both Economics and Psychology, so those categories overlap.
  </div>

  <h4>Common Examples</h4>

  <ul>
    <li>A single die showing different faces.</li>
    <li>Win, draw and loss in one match.</li>
    <li>ABO blood types.</li>
    <li>A student assigned to exactly one faculty.</li>
  </ul>

  <p>Not mutually exclusive:</p>

  <ul>
    <li>Economics and Psychology.</li>
    <li>Rain and cold.</li>
  </ul>

  <div class="callout warning">
    <strong>Important:</strong> disjoint is not independent.
    <br><br>
    If two events with positive probabilities are mutually exclusive, learning that one occurred forces the probability of the other to zero. That is strong dependence, not independence.
  </div>

  <p>The complement rule follows from the same idea. Event A and event Aᶜ are disjoint and together cover the whole sample space, so:</p>

  <div class="fsaeq">
\[
P(A^c)=1-P(A)
\]
  </div>

  <div class="callout note">
    <strong>Sorting interactive</strong>
    <ul>
      <li>Die shows 1; die shows 6 → Mutually exclusive</li>
      <li>Student is in Year 1; student is in Year 2 → Mutually exclusive</li>
      <li>Rain today; cold today → Not mutually exclusive</li>
      <li>Even number; number &gt; 3 → Not mutually exclusive</li>
      <li>Win; draw (same match) → Mutually exclusive</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> P(Arts)=0.18, P(Science)=0.22 and each student belongs to exactly one faculty. Find P(Arts or Science).</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
0.18+0.22=0.40
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> If A and B are mutually exclusive, what is P(A∩B)?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> 0.</p>
  </div>

  <p><em>With two events understood, we can extend the same idea to three events.</em></p>

  <h3>5.5.3 Three Events</h3>

  <p>With three events, there are several overlaps instead of one. Inclusion–exclusion keeps track of them systematically.</p>

  <div class="callout definition">
    <strong>Inclusion–exclusion for three events</strong><br>
    Add the three single probabilities, subtract the three pairwise overlaps, then add back the triple overlap.
  </div>

  <div class="fsaeq">
\[
P(A\cup B\cup C)
=
P(A)+P(B)+P(C)
-P(A\cap B)
-P(A\cap C)
-P(B\cap C)
+P(A\cap B\cap C)
\]
  </div>

  <p>The final addition is necessary because the triple-overlap region is removed too many times when the pairwise overlaps are subtracted.</p>

  <h4>Worked Example: Languages Among 100 Students</h4>

  <ul>
    <li>English: 50</li>
    <li>Mandarin: 40</li>
    <li>Japanese: 20</li>
    <li>English & Mandarin: 15</li>
    <li>English & Japanese: 8</li>
    <li>Mandarin & Japanese: 6</li>
    <li>All three: 3</li>
  </ul>

  <div class="fsaeq">
\[
50+40+20-15-8-6+3
=
84
\]
  </div>

  <p>Therefore 84 students learn at least one language.</p>

  <div class="fsaeq">
\[
100-84
=
16
\]
  </div>

  <p>So 16 students learn none of the three languages.</p>

  <p>Filling the diagram from the inside out gives:</p>

  <ul>
    <li>English only = 30</li>
    <li>Mandarin only = 22</li>
    <li>Japanese only = 9</li>
    <li>English & Mandarin only = 12</li>
    <li>English & Japanese only = 5</li>
    <li>Mandarin & Japanese only = 3</li>
    <li>All three = 3</li>
    <li>None = 16</li>
  </ul>

  <div class="callout note">
    <strong>Party-head-count analogy</strong><br>
    Imagine guests belonging to several clubs. Inclusion–exclusion is a careful head count that prevents people from being counted repeatedly.
    <br><br>
    <strong>Where the picture breaks:</strong> one incorrect overlap affects every later total. The region check is part of the method, not decoration.
  </div>

  <p>Beyond three events, a table or the complement rule is often easier and less error-prone than extending inclusion–exclusion further.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> P(A)=P(B)=P(C)=0.3, each pairwise overlap is 0.1 and the triple overlap is 0.05. Find P(at least one).</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
0.3+0.3+0.3-0.1-0.1-0.1+0.05
=
0.65
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> In the inclusion–exclusion formula, what happens to the triple overlap?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> it is added back.</p>
  </div>

  <p><em>This idea returns in 8.8.2 Bonferroni and Holm adjustments.</em></p>

  <p><em>We can now combine events with “or”. The next topic asks the companion question: how does a probability change when another event is known to have occurred?</em></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Retained Hong Kong examples: Economics/Psychology students, faculties, languages, die outcomes.
   - Kept the loans example exactly as required but explicitly labelled it as the **OpenIntro US LendingClub dataset** rather than Hong Kong data.
   - No other US-context replacements were needed.

2. **Equation boxes fixed**
   - Mathematics-only equation boxes used throughout.
   - Included:
     - General addition law.
     - Rearranged overlap formula.
     - Disjoint-event simplification.
     - Complement rule.
     - Three-event inclusion–exclusion formula.
     - Worked numerical calculations.
   - Definitions, warnings and interpretations remain in prose or callouts.

3. **R code / workbench added**
   - Added WebR workbench task.
   - Added R code and output for:
     - 0.30 + 0.25 − 0.10 = 0.45.
     - 13/52 + 12/52 − 3/52 = 22/52 = 11/26.
     - Languages inclusion–exclusion giving 84 students and 16 learning none.
     - LendingClub union probability = 0.5334.
   - Added a Python counterpart with verified outputs for comparison.

4. **Readings dropped or left empty**
   - No readings appear in the lesson body.
   - No DELETE-list readings existed.
   - Reclassified KAN-PC is not presented as a reading.

5. **Examples / figures / widgets kept**
   - Economics/Psychology Venn example (20, 10, 15, 55; probability 0.45).
   - Positive-association comparison using 0.10 versus 0.075, with the original “positively associated” label restored.
   - Diamonds-or-face-cards example (11/26).
   - OpenIntro US LendingClub loans example (1,495; 4,789; 950), now completed with the union calculation 5,334/10,000 = 0.5334.
   - One-die disjoint example (2 or 5).
   - Even-or-greater-than-3 overlap contrast.
   - Faculty, blood-type, rain/cold and win/draw examples.
   - Three-language inclusion–exclusion example with all required region counts.
   - Sorting interactive and Venn-based activities.
   - All Try 1 and Quick Check items with answers.

6. **Anything uncertain**
   - The packet references several interactive widgets and visual layouts whose implementation details are not present in the frozen render. The rewrite preserves their required teaching purpose, labels and numerical values.
   - R outputs were not executed directly because Rscript is unavailable on the current VM. The displayed values were verified by independent Python recomputation during audit and match the required calculations.