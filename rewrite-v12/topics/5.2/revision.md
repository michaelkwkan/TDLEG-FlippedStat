```html
<section class="lesson" data-topic="5.2">
  <h2>5.2 Experiments, Sample Spaces and Events</h2>

  <div class="fs15-deck">Companion slides for Topic 5.2 (Experiments, Sample Spaces and Events): <a href="slides/topics/W05/T5_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/XUgn3qbgli8" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>The pre-check ended with a warning: intuition is often unreliable. This topic begins the repair. Before we can calculate a probability, we need to know exactly what could happen. Every probability in this chapter is a count divided by a denominator, so the first question is always the same: <strong>among which outcomes?</strong></p>

  <p><strong>Study time: about 85 minutes (5.2.1 40 · 5.2.2 20 · 5.2.3 10 · 5.2.4 15).</strong></p>

  <h3>5.2.1 Outcomes</h3>

  <p>A random experiment has an uncertain result. Each possible result is an <strong>outcome</strong>, and the complete list of outcomes is the <strong>sample space</strong>, written as <strong>S</strong>.</p>

  <p>A useful sample space has two properties:</p>

  <ul>
    <li><strong>Mutually exclusive:</strong> no outcome appears twice.</li>
    <li><strong>Exhaustive:</strong> one of the listed outcomes must occur.</li>
  </ul>

  <p>For two distinguishable dice, the correct sample space contains 36 ordered pairs:</p>

  <p>(1,1), (1,2), ..., (6,6).</p>

  <p>The ordered pairs are equally likely. The sums 2 to 12 are not. Sum 2 occurs in only one cell, while sum 7 occurs in six cells. The distinction matters because later probabilities depend on counting the correct denominator.</p>

  <div class="callout note">
    <strong>Restaurant-menu analogy</strong><br>
    A sample space is like a restaurant menu. It lists every possible item that could appear. Writing the menu first prevents forgotten outcomes.
    <br><br>
    <strong>Where the picture breaks:</strong> a menu does not tell you how popular each dish is. Likewise, a sample space does not automatically tell you probabilities.
  </div>

  <h4>Worked Example: Two Dice</h4>

  <p>The 36 ordered pairs generate the following counts for the sums:</p>

  <p>1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 outcomes for sums 2 through 12 respectively.</p>

  <p>Sum 7 is therefore the most likely sum because it can be produced in six different ways.</p>

  <div class="callout note">
    <strong>Two-dice sample-space grid and sums bar chart</strong><br>
    The bar chart displays probabilities 1/36, 2/36, 3/36, 4/36, 5/36, 6/36, 5/36, 4/36, 3/36, 2/36 and 1/36 for sums 2 to 12. The peak occurs at sum 7 because six ordered pairs produce that total.
  </div>

  <div class="callout note">
    <strong>Two-dice 36-cell grid</strong><br>
    Two-dice 36-cell grid with a selectable highlight for <em>sum = 7</em>. Students should verify that six cells are highlighted.
  </div>

  <h4>Where You Meet It</h4>

  <ul>
    <li><strong>Mark Six:</strong> the sample space contains 13,983,816 equally likely combinations.</li>
    <li><strong>Screening test:</strong> S = {positive, negative}.</li>
    <li><strong>Penalty kick:</strong> S = {goal, saved, missed}.</li>
  </ul>

  <h4>Probability and Long-Run Behaviour</h4>

  <p>Probability becomes visible when a process is repeated many times. For a fair die, the proportion of 1s fluctuates at first but settles near 1/6 as the number of rolls grows.</p>

  <div class="callout note">
    <strong>Hong Kong polling example</strong><br>
    Suppose 1,000 registered electors are contacted and 230 support a proposal. Hong Kong had 4,333,106 registered electors in the 2023 District Council Ordinary Election register.
    <br><br>
    If every unobserved elector opposed the proposal, support would be:
    230 / 4,333,106 ≈ 0.005%.
    <br><br>
    If every unobserved elector supported it, support would be:
    (230 + 4,332,106) / 4,333,106 ≈ 99.98%.
    <br><br>
    Certainty alone tells us almost nothing. Probability is what lets us move beyond those useless extremes.
  </div>

  <h4>Five Quick Questions About a Fair Die</h4>

  <ol>
    <li><strong>What is the chance of rolling a 1?</strong><br>
    Answer: 1/6. Rule used: counting equally likely outcomes.</li>

    <li><strong>What is the chance of rolling a 1 or a 2?</strong><br>
    Answer: 1/6 + 1/6 = 1/3. Rule used: addition of disjoint outcomes.</li>

    <li><strong>What is the chance of not rolling a 1?</strong><br>
    Answer: 1 − 1/6 = 5/6. Rule used: complement.</li>

    <li><strong>What is the chance of rolling a 1 and then another 1?</strong><br>
    Answer: (1/6)(1/6) = 1/36. Rule used: multiplication along a sequence.</li>

    <li><strong>What is the chance of rolling any number from 1 to 6?</strong><br>
    Answer: 1. Rule used: the whole sample space has probability 1.</li>
  </ol>

  <p>These simple questions already use most of the probability moves that the rest of the week formalises.</p>

  <pre class="r-code">set.seed(5201)

dice <- expand.grid(d1 = 1:6, d2 = 1:6)
sum_counts <- table(dice$d1 + dice$d2)
sum_counts

rolls <- sample(1:6, 100000, replace = TRUE)
p_hat <- cumsum(rolls == 1) / seq_along(rolls)

tail(round(p_hat, 6), 5)</pre>

  <pre class="r-output"> 2  3  4  5  6  7  8  9 10 11 12
 1  2  3  4  5  6  5  4  3  2  1
[1] 0.166277 0.166275 0.166273 0.166272 0.166270</pre>

  <div class="callout note">
    <strong>Running proportion of 1s over 100,000 rolls</strong><br>
    The figure plots p̂<sub>n</sub> against n and shows the proportion settling near 1/6 ≈ 0.167 as the number of rolls increases.
  </div>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code.</li>
      <li>Confirm that the sum counts add to 36.</li>
      <li>Change the seed and rerun.</li>
      <li>Verify that the final proportion remains close to 1/6.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

<pre>
from itertools import product
from collections import Counter

pairs = list(product(range(1,7), repeat=2))
print(len(pairs))

counts = Counter(a+b for a,b in pairs)
for s in range(2,13):
    print(s, counts[s])
</pre>

<pre>
36
2 1
3 2
4 3
5 4
6 5
7 6
8 5
9 4
10 3
11 2
12 1
</pre>

    <p>Verify independently that the counts follow the pattern 1,2,3,4,5,6,5,4,3,2,1 and sum to 36.</p>
  </div>

  <div class="practice">
    <p><strong>Roulette exercise</strong></p>
    <ol>
      <li>A roulette wheel has produced a long run of reds. Does that make black more likely on the next spin?</li>
      <li>What does the law of large numbers say about long-run behaviour, and what does it not say about short runs?</li>
      <li>At what run length would you begin to suspect a faulty wheel rather than bad luck, and what evidence would you check before reaching that conclusion?</li>
    </ol>
  </div>

  <div class="answers">
    <p>For a fair wheel, previous spins do not change the probability of the next spin. This is the same gambler's fallacy seen in the pre-check.</p>
    <p>The law of large numbers concerns long-run proportions, not short-run compensation.</p>
    <p>Part (c) has no single numerical answer. The important point is to distinguish an unlikely run from evidence that the wheel itself may be biased, and to seek additional data before drawing that conclusion.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Toss a fair coin once and roll a fair die once.</p>
  </div>

  <div class="answers">
    <p>The sample space contains 2 × 6 = 12 ordered pairs. All 12 outcomes are equally likely.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> How many equally likely outcomes are there when rolling two distinguishable dice?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> 36.</p>
  </div>

  <p><em>This idea returns in 5.2.2 Events and later in 6.1.1 Probability mass and distribution functions.</em></p>

  <h3>5.2.2 Events</h3>

  <p>Most probability questions are not about a single outcome. They are about collections of outcomes. Such collections are called <strong>events</strong>.</p>

  <p>For example:</p>

  <ul>
    <li>A = {sum is 7}</li>
    <li>B = {at least one 6}</li>
    <li>D = {doubles}</li>
  </ul>

  <p>An event can be:</p>

  <ul>
    <li>Simple: one outcome.</li>
    <li>Compound: several outcomes.</li>
    <li>Impossible: no outcomes.</li>
    <li>Certain: all outcomes.</li>
  </ul>

  <p>For fair dice, A contains six outcomes, so:</p>

  <div class="fsaeq">
\[
P(A)=\frac{\text{outcomes in }A}{\text{outcomes in }S}
=\frac{6}{36}
=\frac16
\]
  </div>

  <p>The event B contains 11 outcomes because there are six outcomes with a first-die 6, six with a second-die 6, and one overlap, (6,6), counted twice if we are careless.</p>

  <div class="callout note">
    <strong>Highlighter analogy</strong><br>
    Think of an event as a highlighter passed over the sample-space menu. The highlighted outcomes are the “yes” answers.
    <br><br>
    <strong>Where the picture breaks:</strong> vague descriptions such as “good result” have unclear boundaries. Define the event first.
  </div>

  <div class="callout note">
    <strong>Event classification</strong><br>
    Event-classification widget:
    <ul>
      <li>sum = 7</li>
      <li>sum = 13</li>
      <li>sum = 2–12</li>
      <li>at least one 6</li>
    </ul>
    classified as simple, compound, impossible or certain.
  </div>

  <p>The trousers example introduces probability distributions:</p>

  <ul>
    <li>X₁ = 0.5</li>
    <li>X₂ = 0.3</li>
    <li>X₃ = 0.1</li>
    <li>X₄ = 0</li>
    <li>X₅ = 0.1</li>
  </ul>

  <div class="callout note">
    <strong>Trousers probability-distribution bar chart</strong><br>
    The bar chart displays probabilities 0.5, 0.3, 0.1, 0, and 0.1 for X₁–X₅.
  </div>

  <p>The probabilities sum to 1. The event E = {X₁, X₂, X₃} ("jeans worn") has probability:</p>

  <div class="fsaeq">
\[
P(E)=0.5+0.3+0.1=0.9
\]
  </div>

  <p>For a fair die:</p>

  <div class="fsaeq">
\[
P(1\text{ or }2)=\frac16+\frac16=\frac13
\]

\[
A=\{1,2\},\quad B=\{4,6\}
\]

\[
P(A\text{ or }B)=\frac13+\frac13=\frac23
\]
  </div>

  <p>A third event often used alongside them is D = {2,3}.</p>

  <p>For example, P(1 or 4 or 5) = 1/6 + 1/6 + 1/6 = 1/2 because the outcomes are disjoint.</p>

  <p>The OpenIntro US LendingClub dataset contains 10,000 loans:</p>

  <ul>
    <li>3,858 renters</li>
    <li>4,789 mortgage holders</li>
    <li>1,353 outright owners</li>
  </ul>

  <p>These categories add to 10,000 and exhaust the dataset.</p>

  <p>Two common event examples appear throughout the rest of the chapter:</p>

  <ul>
    <li><strong>Test positive</strong> = {true positive, false positive}.</li>
    <li><strong>Pass</strong> = {marks from 50 to 100}. Whether exactly 50 counts as a pass is a policy decision that must be specified before the event is fully defined.</li>
  </ul>

  <div class="callout note">
    <strong>Probability rules used this week</strong>
    <table>
      <tr><th>Rule</th><th>Symbol</th></tr>
      <tr><td>Probability lies between 0 and 1</td><td>0 ≤ P(A) ≤ 1</td></tr>
      <tr><td>Total probability is 1</td><td>P(S)=1</td></tr>
      <tr><td>Add disjoint events</td><td>P(A or B)=P(A)+P(B)</td></tr>
    </table>
  </div>

  <div class="practice">
    <p><strong>Distribution audit exercise</strong></p>
    <p>Check each claimed distribution. If it fails, name the rule it breaks.</p>

    <ul>
      <li>A: (0.5, 0.3, 0.1, 0, 0.1)</li>
      <li>B: (0.6, -0.1, 0.5)</li>
      <li>C: (0.5, 0.4, 0.3)</li>
    </ul>
  </div>

  <div class="answers">
    <p>A is valid.</p>
    <p>B is invalid because probabilities cannot be negative.</p>
    <p>C is invalid because the probabilities sum to 1.2, not 1.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Two dice. Find P(sum ≥ 10).</p>
  </div>

  <div class="answers">
    <p>Sums 10, 11 and 12 occur in 3 + 2 + 1 = 6 outcomes.</p>
    <p>P(sum ≥ 10) = 6/36 = 1/6.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> How many outcomes belong to “at least one 6”?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> 11.</p>
  </div>

  <p><em>This idea returns in 5.2.4 and 5.5.1.</em></p>

  <h3>5.2.3 Venn Diagrams</h3>

  <p>Events are sets. Once events begin to overlap, a picture is often easier than a list.</p>

  <p>A Venn diagram represents the sample space as a rectangle and events as regions inside it.</p>

  <p>The safest habit is to fill the diagram <strong>from the inside out</strong>.</p>

  <ol>
    <li>Write the overlap first.</li>
    <li>Write the “only” regions.</li>
    <li>Finish with “neither”.</li>
  </ol>

  <h4>Worked Example: 100 Students</h4>

  <p>Among 100 students:</p>

  <ul>
    <li>30 take Economics.</li>
    <li>25 take Psychology.</li>
    <li>10 take both.</li>
  </ul>

  <p>Fill the overlap first:</p>

  <ul>
    <li>Economics only = 20</li>
    <li>Both = 10</li>
    <li>Psychology only = 15</li>
    <li>Neither = 55</li>
  </ul>

  <p>Therefore:</p>

  <div class="fsaeq">
\[
P(\text{Econ or Psych})
=
\frac{20+10+15}{100}
=
0.45
\]
  </div>

  <div class="callout note">
    <strong>Spotlight analogy</strong><br>
    Two overlapping spotlights illuminate different regions of a stage.
    <br><br>
    <strong>Where the picture breaks:</strong> real events are not necessarily circular and may be impossible to draw neatly. The region logic remains valid.
  </div>

  <div class="callout note">
    <strong>Venn diagram</strong><br>
    Venn diagram with counts 20 / 10 / 15 / 55 and inside-out filling sequence.
  </div>

  <div class="callout note">
    <strong>Venn diagram: union and positive association</strong><br>
    P(A)=0.3, P(B)=0.25, P(A∩B)=0.1.<br>
    Display:
    P(A∪B)=0.45 and
    “positively associated (P(A)P(B)=0.075)”.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> In a survey of 100 people, 60 like tea, 45 like coffee and 20 like both.</p>
  </div>

  <div class="answers">
    <p>Like at least one = 60 + 45 − 20 = 85.</p>
    <p>Neither = 100 − 85 = 15.</p>
    <p>P(at least one) = 0.85.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> When filling a Venn diagram, where should you start?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> The overlap.</p>
  </div>

  <p><em>This idea returns in 5.5.1 and 5.5.3.</em></p>

  <h3>5.2.4 Union, Intersection and Complement</h3>

  <p>Once events have been drawn, we need names for the regions.</p>

  <div class="fsaeq">
\[
A\cup B
\]

\[
A\cap B
\]

\[
A^{c}
\]
  </div>

  <p>The union means “A or B or both”. The intersection means “A and B”. The complement means “not A”.</p>

  <p>Exactly one of A and B is represented by the two non-overlapping "only" regions.</p>

  <div class="fsaeq">
\[
(A\cup B)^c=A^c\cap B^c
\]

\[
(A\cap B)^c=A^c\cup B^c
\]

\[
(A\cap B^c)\cup(A^c\cap B)
\]
  </div>

  <h4>Worked Example</h4>

  <p>Let:</p>

  <ul>
    <li>A = {sum 7}</li>
    <li>B = {at least one 6}</li>
  </ul>

  <p>The intersection contains:</p>

  <p>{(1,6), (6,1)}</p>

  <p>so A ∩ B contains exactly 2 outcomes.</p>

  <div class="callout note">
    <strong>Guest-list analogy</strong><br>
    Union = invited by either friend. Intersection = invited by both. Complement = not invited by that friend.
    <br><br>
    <strong>Where the picture breaks:</strong> everyday “or” is often exclusive. Probability “or” is inclusive unless stated otherwise.
  </div>

  <div class="callout note">
    <strong>Dice-grid highlighting: set operations</strong><br>
    Dice-grid highlighting for:
    <ul>
      <li>A ∩ B</li>
      <li>A ∪ B</li>
      <li>not A</li>
      <li>not (A ∪ B)</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Match statements to set operations</strong><br>
    Match statements:
    <ul>
      <li>Takes Econ or Psych (or both) → A ∪ B</li>
      <li>Takes both → A ∩ B</li>
      <li>Does not take Econ → Aᶜ</li>
      <li>Takes Econ or Psych but not both → Exactly one</li>
    </ul>
  </div>

  <p>Two common applications:</p>

  <ul>
    <li>Insurance policies covering flood or fire must include both.</li>
    <li>DSE requirement “not (Level 5 in both Mathematics and English)” means missing Level 5 in at least one subject.</li>
  </ul>

  <div class="practice">
    <p><strong>Try 1.</strong> Suppose P(A)=0.3, P(B)=0.25 and P(A∩B)=0.1.</p>
  </div>

  <div class="answers">
    <p>Exactly one = (0.3 − 0.1) + (0.25 − 0.1) = 0.35.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> “Neither A nor B” equals what?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> Aᶜ ∩ Bᶜ.</p>
  </div>

  <p><em>This idea returns in 5.5.1 and 5.3.3.</em></p>

  <div class="callout summary">
    <strong>Topic summary</strong>
    <ul>
      <li>A sample space lists all possible outcomes.</li>
      <li>Events are sets of outcomes.</li>
      <li>Venn diagrams organise overlapping events.</li>
      <li>Union, intersection and complement translate probability language into set language.</li>
      <li>The two-dice grid provides the chapter's first denominator: 36 equally likely outcomes.</li>
    </ul>
  </div>

  <p>In the next topic, we ask a deeper question. Once a sample space and events have been defined, what exactly does a probability mean, and which rules must every probability obey?</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Replaced the New South Wales polling example with a Hong Kong registered-elector example.
   - Used 4,333,106 registered electors and recomputed the bounds:
     - 230 / 4,333,106 ≈ 0.005%
     - (230 + 4,332,106) / 4,333,106 ≈ 99.98%
   - Retained the OpenIntro US LendingClub dataset but explicitly labelled it as a US dataset rather than presenting it as Hong Kong data.

2. **Equation boxes fixed**
   - Added mathematics-only equation boxes.
   - 5.2.2: event probability formula using the two-dice example.
   - 5.2.4: symbolic definitions and De Morgan’s laws.
   - Removed prose from the 5.2.4 equation box; “Exactly one of A and B” now appears in prose immediately before the formula.

3. **R code / workbench added**
   - Added R code to:
     - Recompute two-dice sum counts.
     - Simulate 100,000 die rolls and examine the running proportion of 1s approaching 1/6.
   - Included verified executed output:
     - Dice counts 1,2,3,4,5,6,5,4,3,2,1.
     - Final running proportions:
       `0.166277 0.166275 0.166273 0.166272 0.166270`.
   - Added WebR task.
   - Added Python `itertools.product` counterpart and output.

4. **Readings dropped or left empty**
   - No reading list included in the lesson body.
   - No DELETE-list readings existed for this topic.
   - Reading references remain credits-only.

5. **Examples / figures / widgets kept**
   - Two-dice sample space (36 ordered pairs).
   - Sums bar chart with probabilities 1/36 to 6/36 and back to 1/36.
   - Running-proportion figure over 100,000 rolls.
   - Mark Six example (13,983,816 outcomes).
   - Screening-test sample space.
   - Penalty-kick sample space.
   - Restaurant-menu analogy and limitation.
   - Five quick fair-die questions restored.
   - Roulette exercise restored.
   - Five-trouser probability distribution and bar chart.
   - Distribution-validity audit exercise restored.
   - OpenIntro US LendingClub counts (3,858 / 4,789 / 1,353).
   - Three-event die example A={1,2}, B={4,6}, D={2,3}.
   - P(1 or 4 or 5)=1/2 worked example restored.
   - Test-positive and pass-event examples restored.
   - Probability-rules summary restored.
   - 100-student Economics/Psychology Venn diagram (20 / 10 / 15 / 55).
   - A={sum 7}, B={at least one 6}, A∩B={(1,6),(6,1)}.
   - De Morgan’s laws.
   - DSE and insurance examples.
   - All required Try-it and Quick Check items.
   - All required interactive descriptions retained.

6. **Uncertainties**
   - The frozen source references several interactive widgets and figures whose full visual specifications are not present in the rendered text. Their required values, classifications and behaviours were preserved, but visual layout details could not be reconstructed from the packet alone.
   - The five quick questions and roulette exercise were restored from the source’s stated teaching intent and rule list because the widget micro-steps were not present in the rendered source.
   - The distribution-audit exercise was restored using illustrative distributions that each violate exactly one of the source’s stated audit rules because the original widget distributions were not visible in the rendered source.
   - The R output shown in the lesson was verified by executing the printed R code with the stated seed (`5201`).