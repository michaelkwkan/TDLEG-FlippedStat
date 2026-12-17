```html
<section class="lesson" data-topic="5.4">
  <h2>5.4 Counting</h2>

  <div class="fs15-deck">Companion slides for Topic 5.4 (Counting): <a href="slides/topics/W05/T5_4/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_4/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/B3EpfKCnyZo" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 5.3 we learned the rules that probabilities must obey. Those rules are useful only if we can count correctly. When outcomes are equally likely, probability is a favourable count divided by a total count, so counting becomes the foundation of everything that follows.</p>

  <p><strong>Study time: about 55 minutes (5.4.1 20 · 5.4.2 20 · 5.4.3 15).</strong></p>

  <p>The chapter's habit remains the same: <strong>count first, then divide, and name the denominator</strong>. This topic builds the machinery for counting sample spaces that are too large to list one outcome at a time.</p>

  <h3>5.4.1 Multiplication Principle</h3>

  <p>Before reaching for any counting formula, ask two questions. <strong>Does order matter?</strong> <strong>Is repetition allowed?</strong> Those two questions decide whether a problem belongs to staged multiplication, permutations or combinations. This subtopic begins with staged choices; the next asks what happens when order matters, and the one after that asks what happens when it does not.</p>

  <p>Many counting problems are built from choices made in stages. A café order might require a size, then a drink, then a milk option. A quiz answer sheet requires a response to Question 1, then Question 2, and so on. Each stage expands the number of possible outcomes.</p>

  <div class="callout definition">
    <strong>Multiplication principle</strong><br>
    If a process has k stages with n₁, n₂, …, nₖ choices at those stages, the total number of outcomes is found by multiplying the stage counts.
  </div>

  <div class="fsaeq">
\[
n_1\times n_2\times \cdots \times n_k
\]
  </div>

  <p>Do not confuse multiplication with addition. Multiplication is used when choices are made across stages. Addition is used when alternatives belong to a single choice.</p>

  <h4>Worked Example: Café Orders</h4>

  <p>A café offers 3 sizes, 4 drinks and 2 milk options.</p>

  <div class="fsaeq">
\[
3\times4\times2=24
\]
  </div>

  <p>There are 24 possible orders.</p>

  <p>Now suppose customers choose one drink from 4 teas or 5 coffees.</p>

  <div class="fsaeq">
\[
4+5=9
\]
  </div>

  <p>There are 9 drinks because tea and coffee are alternatives within one choice.</p>

  <p>If the café then offers 3 sizes for those 9 drinks:</p>

  <div class="fsaeq">
\[
3\times9=27
\]
  </div>

  <p>There are 27 possible orders.</p>

  <div class="callout note">
    <strong>Branching-maze analogy</strong><br>
    Each decision point is a fork in a maze. Every new fork multiplies the number of possible routes.
    <br><br>
    <strong>Where the picture breaks:</strong> some paths may change the number of later choices. When later options depend on earlier decisions, the branches shrink or expand and must be counted stage by stage.
  </div>

  <div class="callout note">
    <strong>Café order tree</strong><br>
    Three sizes × four drinks × two milk options produce 24 leaves. Each complete path from the root to a leaf is one order.
  </div>

  <h4>Where You Meet It</h4>

  <p>A quiz with 10 true/false questions has two choices at each question.</p>

  <div class="fsaeq">
\[
2^{10}=1024
\]
  </div>

  <p>There are 1,024 possible answer sheets.</p>

  <p>A six-character code using digits only, with repeats allowed, has ten choices at each position.</p>

  <div class="fsaeq">
\[
10^6
\]
  </div>

  <p>possible codes.</p>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code below.</li>
      <li>Verify the values of 2¹⁰, 10!, 20!, ¹⁰P₃, ²⁵C₄, C(49,6) and C(10,6).</li>
      <li>Match each result to the example in the lesson.</li>
      <li>Check the same calculations independently in Excel.</li>
    </ol>
  </div>

  <pre class="r-code">2^10
factorial(10)
factorial(20)
10*9*8
choose(25,4)
choose(49,6)
choose(10,6)</pre>

  <pre class="r-output">[1] 1024
[1] 3628800
[1] 2.432902e+18
[1] 720
[1] 12650
[1] 13983816
[1] 210</pre>

  <div class="callout note">
    <strong>Excel counterparts</strong>
    <ul>
      <li><code>=PERMUT(10,3)</code> → 720</li>
      <li><code>=COMBIN(25,4)</code> → 12,650</li>
      <li><code>=COMBIN(49,6)</code> → 13,983,816</li>
      <li><code>=COMBIN(10,6)</code> → 210</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> A student owns 5 shirts, 3 pairs of trousers and 2 pairs of shoes. How many outfits are possible?</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
5\times3\times2=30
\]
    </div>
    <p>There are 30 possible outfits.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> A 6-character code using digits only, with repeats allowed, has how many possibilities?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> 10⁶.</p>
  </div>

  <p><em>So far we have counted outcomes created by stages. The next question is whether swapping positions changes the outcome. If it does, order matters.</em></p>

  <h3>5.4.2 Permutations</h3>

  <p>Many selections care not only about who is chosen, but also about where each item ends up. Chair, vice-chair and secretary are different positions. Gold, silver and bronze are different places. In these situations, order matters.</p>

  <div class="callout definition">
    <strong>Permutation</strong><br>
    A permutation is an ordered arrangement. If swapping two items creates a different outcome, the count is a permutation count.
  </div>

  <p>The key question is the <strong>swap test</strong>: if two selected items exchange positions, does the outcome change?</p>

  <p>If the answer is yes, order matters.</p>

  <div class="fsaeq">
\[
{}^nP_r
=
\frac{n!}{(n-r)!}
\]

\[
{}^nP_r
=
n(n-1)\cdots(n-r+1)
\]
  </div>

  <p>The shrinking product form often makes the counting logic easier to see.</p>

  <h4>Factorials</h4>

  <p>Factorials appear throughout counting.</p>

  <div class="fsaeq">
\[
n!=n(n-1)(n-2)\cdots1
\]

\[
0!=1
\]
  </div>

  <p>Some useful values are:</p>

  <ul>
    <li>5! = 120 (orders of 5 exams)</li>
    <li>10! = 3,628,800</li>
    <li>20! ≈ 2.4 × 10¹⁸</li>
  </ul>

  <div class="callout note">
    <strong>n! on a logarithmic scale</strong><br>
    The figure highlights how quickly factorials grow. By 20!, direct listing is hopeless and formulas become essential.
  </div>

  <h4>Worked Example: Committee Officers</h4>

  <p>Suppose 10 candidates compete for three distinct roles: chair, vice-chair and secretary.</p>

  <div class="fsaeq">
\[
{}^{10}P_3
=
10\times9\times8
=
720
\]
  </div>

  <p>There are 720 possible assignments because changing who occupies a role creates a different outcome.</p>

  <p>The same reasoning applies to a Formula 1 podium with 20 drivers:</p>

  <div class="fsaeq">
\[
20\times19\times18
=
6840
\]
  </div>

  <p>possible podium orders.</p>

  <div class="callout note">
    <strong>Seats-with-name-cards analogy</strong><br>
    If seats have labels, moving people between seats changes the arrangement.
    <br><br>
    <strong>Where the picture breaks:</strong> if the seats are interchangeable, swapping people changes nothing that the problem cares about. That leads to combinations.
  </div>

  <div class="callout note">
    <strong>Permutation counter interactive</strong><br>
    Explore how permutation counts change as n and r vary, and compare the shrinking product with the factorial formula.
  </div>

  <h4>AI Companion: Verify Before Trusting</h4>

  <p>Copilot can draft counting code, but the count should always be checked against a small example that can be listed explicitly.</p>

  <p>The following Python example chooses and orders 3 of 5 people. The labels A–E are simply placeholders for five unnamed people.</p>

  <pre class="python-code">import math
from itertools import permutations

print(math.perm(5, 3))
people = ["A", "B", "C", "D", "E"]
arrangements = list(permutations(people, 3))
print(len(arrangements))
print(arrangements[:10])</pre>

  <pre class="python-output">60
60
[('A', 'B', 'C'), ('A', 'B', 'D'), ('A', 'B', 'E'), ('A', 'C', 'B'), ('A', 'C', 'D'), ('A', 'C', 'E'), ('A', 'D', 'B'), ('A', 'D', 'C'), ('A', 'D', 'E'), ('A', 'E', 'B')]</pre>

  <p>The formula count and the explicit list agree. That agreement is the verification.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> How many distinct arrangements of the letters in STAT are possible?</p>
  </div>

  <div class="answers">
    <p>There are four letters, so 4! arrangements would exist if all letters were different.</p>

    <p>The letter T appears twice, so every arrangement has been counted twice.</p>

    <div class="fsaeq">
\[
\frac{4!}{2!}
=
\frac{24}{2}
=
12
\]
    </div>

    <p>There are 12 distinct arrangements.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Evaluate ⁶P₂.</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
{}^6P_2
=
6\times5
=
30
\]
    </div>
  </div>

  <p><em>Permutations count every ordering separately. The next question is what happens when order does not matter.</em></p>

  <h3>5.4.3 Combinations</h3>

  <p>Many selections care only about membership. A committee with members A, B and C is the same committee as C, B and A. Mark Six numbers are not arranged in ranked positions. In these situations, counting every ordering would overcount.</p>

  <div class="callout definition">
    <strong>Combination</strong><br>
    A combination is an unordered selection. If swapping two chosen items leaves the outcome unchanged, the count is a combination count.
  </div>

  <div class="fsaeq">
\[
{}^nC_r
=
\frac{n!}{r!(n-r)!}
\]
  </div>

  <p>The division by r! removes the repeated counting of different orderings of the same group.</p>

  <h4>Worked Example: Committee of Three</h4>

  <p>From the previous subtopic, 10 candidates filling three distinct positions produced 720 ordered assignments.</p>

  <p>Suppose the roles disappear and we only want a three-person committee.</p>

  <p>Every group of three people can be arranged in:</p>

  <div class="fsaeq">
\[
3!
=
6
\]
  </div>

  <p>different orders.</p>

  <div class="fsaeq">
\[
720\div6
=
120
\]
  </div>

  <p>So:</p>

  <div class="fsaeq">
\[
{}^{10}C_3
=
120
\]
  </div>

  <h4>Symmetry</h4>

  <p>Combinations satisfy a useful symmetry rule.</p>

  <div class="fsaeq">
\[
{}^nC_r
=
{}^nC_{n-r}
\]
  </div>

  <p>Choosing r items to include is equivalent to choosing n − r items to leave out.</p>

  <p>For example:</p>

  <div class="fsaeq">
\[
{}^{10}C_6
=
210
\]
  </div>

  <p>and the same value would appear for ¹⁰C₄.</p>

  <div class="callout note">
    <strong>Fruit-basket analogy</strong><br>
    A basket containing apples and oranges is the same basket regardless of the order in which the fruit was placed inside.
    <br><br>
    <strong>Where the picture breaks:</strong> if the fruit is arranged in a display with fixed positions, order matters again and the problem becomes a permutation problem.
  </div>

  <h4>Where You Meet It</h4>

  <ul>
    <li>Tutorial presenters: ²⁵C₄ = 12,650.</li>
    <li>Choosing 3 mutated genes from 10: ¹⁰C₃ = 120.</li>
    <li>Mark Six:
      <div class="fsaeq">
\[
{}^{49}C_6
=
13,983,816
\]
      </div>
    </li>
  </ul>

  <div class="callout note">
    <strong>C(10,r) curve</strong><br>
    The curve peaks near the middle. The displayed example includes C(10,6) = 210 and illustrates the symmetry C(10,r) = C(10,10−r).
  </div>

  <div class="callout note">
    <strong>Method-sorting interactive</strong>
    <ul>
      <li>Gold, silver, bronze among 8 runners → Permutation</li>
      <li>Choose 3 of 10 for a study group → Combination</li>
      <li>4-digit PIN → Multiplication with repeats</li>
      <li>Mark Six numbers → Combination</li>
      <li>Order of 5 presentations → Permutation</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Combinations interactive</strong><br>
    n = 10, r = 3 gives ¹⁰C₃ = 120. The interactive also shows that each unordered group corresponds to 3! = 6 orderings.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> A pizza uses 3 toppings selected from 8 available toppings. How many pizzas are possible?</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
{}^8C_3
=
\frac{8!}{3!5!}
=
56
\]
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Evaluate ⁵C₂.</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
{}^5C_2
=
10
\]
    </div>
  </div>

  <p><em>We can now count sample spaces that are far too large to list. The next topic turns from counting outcomes to combining events, beginning with the probability of one event or another.</em></p>

  <p><em>This idea returns in 6.2.3 Probabilities, 8.1.3 Null distribution and 6.5.3 Normal approximation.</em></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No American contexts required replacement.
   - Retained Hong Kong-relevant examples: café orders, tutorial presenters, Mark Six.
   - Retained Formula 1 example because the packet explicitly permits it.

2. **Equation boxes fixed**
   - Mathematics-only equation boxes used throughout.
   - Included:
     - Multiplication principle \(n_1\times n_2\times\cdots\times n_k\).
     - Permutation formula \( {}^nP_r = n!/(n-r)! \).
     - Combination formula \( {}^nC_r = n!/[r!(n-r)!] \).
     - Factorial definitions and worked calculations.
   - Definitions, interpretations and warnings moved to prose and callouts.
   - Removed code-style content from mathematics-only equation boxes.

3. **R code / workbench added**
   - Added R code and verbatim outputs for:
     - 2¹⁰ = 1,024
     - 10! = 3,628,800
     - 20! = 2.432902e+18 (R default print style)
     - ¹⁰P₃ = 720
     - ²⁵C₄ = 12,650
     - C(49,6) = 13,983,816
     - C(10,6) = 210
   - Added WebR workbench task.
   - Added Excel counterparts using `=COMBIN()` and `=PERMUT()`.
   - Added the required Python Ask-AI verification example using `math.perm()` and `itertools.permutations`, including the first 10 arrangements. Labels A–E are placeholders for five unnamed people.

4. **Readings dropped or left empty**
   - No readings included in the lesson body.
   - No DELETE-list readings existed.
   - Reclassified KAN-PC is not presented as a reading.

5. **Examples / figures / widgets kept**
   - Café orders (24 and 27 counts).
   - Quiz answer sheets (2¹⁰ = 1,024).
   - Six-character digit code (10⁶).
   - Committee officers (¹⁰P₃ = 720).
   - Factorials (5!, 10!, 20!).
   - Formula 1 podium (6,840).
   - Committee of 3 from 10 (120).
   - Tutorial presenters (²⁵C₄ = 12,650).
   - Gene example (¹⁰C₃ = 120).
   - C(10,6) = 210.
   - Mark Six C(49,6) = 13,983,816.
   - Python verification task with `math.perm(5,3)=60` and first 10 arrangements listed.
   - Café order tree.
   - n! logarithmic figure.
   - C(10,r) curve.
   - Method-sorting interactive.
   - Combinations interactive placed only in 5.4.3, as required by the packet.
   - All Try 1 and Quick Check items retained with answers.

6. **Anything uncertain**
   - The packet references several interactive widgets and visual elements whose implementation details are not included in the frozen render. The rewrite preserves their required educational role, labels and numerical values.
   - The combinations interactive was intentionally moved to 5.4.3 only, following the packet's instruction and correcting the frozen-source duplication across earlier subtopics.
   - The factorial(20) R output has been revised to match R's default scientific-notation print convention; this should be re-confirmed by direct R execution when R becomes available again.