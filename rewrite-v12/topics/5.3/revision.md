```html
<section class="lesson" data-topic="5.3">
  <h2>5.3 Interpretations and Axioms</h2>

  <div class="fs15-deck">Companion slides for Topic 5.3 (Interpretations and Axioms): <a href="slides/topics/W05/T5_3/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_3/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/_Z8iGJoLMLA" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In the previous topic we learned how to list outcomes and define events. We now take the next step. Once a probability has been attached to an event, what does that number actually mean? Different answers exist, but all acceptable probabilities must obey the same rules.</p>

  <p><strong>Study time: about 70 minutes (5.3.1 40 · 5.3.2 15 · 5.3.3 15), plus about 15 minutes of reading.</strong></p>

  <h3>5.3.1 Classical, Frequency and Subjective Views</h3>

  <p>The chapter's running question is still the same: <strong>among whom?</strong> In Topic 5.2 we counted outcomes. In this topic we ask what the resulting probability is supposed to represent.</p>

  <div class="callout definition">
    <strong>Three interpretations of probability</strong>
    <ul>
      <li><strong>Classical:</strong> probability comes from symmetry and equally likely outcomes.</li>
      <li><strong>Frequency:</strong> probability is the long-run proportion observed over many repetitions.</li>
      <li><strong>Subjective:</strong> probability is a coherent degree of belief based on available information.</li>
    </ul>
  </div>

  <p>These interpretations disagree about meaning, but they agree on arithmetic. The same probability rules apply in all three cases.</p>

  <h4>Worked Example: Ten Tosses, Seven Heads</h4>

  <p>Suppose a coin is tossed ten times and produces seven heads.</p>

  <p>A common reaction is to suspect bias. However, seven or more heads occurs in about 17% of sets of ten tosses from a fair coin. That is unusual, but not remotely rare enough to be convincing evidence that the coin is unfair.</p>

  <p>The result is telling us more about the small sample size than about the coin.</p>

  <div class="callout note">
    <strong>Spinner analogy</strong><br>
    Classical probability is reasoning from the symmetry of a perfectly balanced spinner. Frequency probability is watching the spinner thousands of times. Subjective probability is expressing confidence about a spinner you have not yet seen.
    <br><br>
    <strong>Where the picture breaks:</strong> no single interpretation answers every question equally well. A casino game, a weather forecast and a doctor's judgement about one patient are not the same kind of probability statement.
  </div>

  <div class="callout note">
    <strong>Coin-settle slider</strong><br>
    Running proportion of heads as the number of tosses increases from 10 to 5,000.
  </div>

  <div class="callout note">
    <strong>Four simulated 1,000-toss sequences</strong><br>
    Different random seeds produce different paths, but all settle near 0.5 in the long run.
  </div>

  <div class="callout note">
    <strong>Flip-10,000-times interactive</strong><br>
    Log-scale horizontal axis. Course default seed = 1. After 10 flips: 0.50. After 10,000 flips: 0.503.
  </div>

  <h4>Where You Meet the Three Interpretations</h4>

  <ul>
    <li><strong>Classical:</strong> P(rolling a 6) = 1/6.</li>
    <li><strong>Frequency:</strong> 3% of 10,000 past MTR trips were delayed by more than five minutes, so P(delay) ≈ 0.03.</li>
    <li><strong>Subjective:</strong> a Hong Kong football pundit says there is a 30% chance of winning tonight.</li>
  </ul>

  <div class="callout note">
    <strong>Real Hong Kong public extract</strong><br>
    Learning purpose: estimate an unknown Hong Kong quantity honestly while preserving uncertainty and data provenance. Do not treat the extract as the population itself.
  </div>

  <h4>Calibration and Forecast Probabilities</h4>

  <p>The Hong Kong Observatory may issue a 70% rain forecast. A single day cannot be repeated, but the forecasting procedure can be evaluated across many days.</p>

  <p>A strict frequentist faces a difficulty with a statement such as “60% chance of rain on 2 November 2048”. That day happens only once. The usual workaround is to evaluate all days that received a 60% forecast and check whether rain occurred on about 60% of them.</p>

  <p>Suppose there were 200 past days with a 70% forecast and rain occurred on 131 of them.</p>

  <p>That observed proportion is 131/200 = 65.5%.</p>

  <p>The binomial standard error is:</p>

  <div class="fsaeq">
\[
SE=\sqrt{\frac{p(1-p)}{n}}
=\sqrt{\frac{0.7(0.3)}{200}}
\approx 0.032
\]
  </div>

  <p>The observed 65.5% is about 1.4 standard errors below 70%, which is not strong evidence of miscalibration.</p>

  <pre class="r-code">binom.test(131, 200, p = 0.7)$p.value</pre>

  <pre class="r-output">[1] 0.1654965</pre>

  <p>Excel approximation:</p>

  <pre>=BINOM.DIST(131,200,0.7,TRUE)*2</pre>

  <pre>≈ 0.19</pre>

  <p>The R result and Excel approximation tell the same story: no clear evidence that the forecasting procedure is miscalibrated.</p>

  <h4>Three Ways to Read “80%”</h4>

  <p>Suppose two robot football teams, Arduino Arsenal and C Milan, are about to play and someone says Arsenal has an 80% chance of winning.</p>

  <ul>
    <li>It could mean that if the match were replayed indefinitely, Arsenal would win about 8 games in every 10.</li>
    <li>It could mean a fair bet is 1 on C Milan to receive 5, or 4 on Arsenal to receive 5.</li>
    <li>It could mean the speaker's belief in an Arsenal win is four times as strong as their belief in a C Milan win.</li>
  </ul>

  <p>Those statements are related, but they are not identical. Much confusion about probability comes from sliding between them without noticing.</p>

  <h4>The Frequentist and Subjective Views in Practice</h4>

  <p>Consider the sequence:</p>

  <p>T, H, H, H, H, T, T, H, H, H, H, T, H, H, T, T, T, T, T, H</p>

  <p>There are 11 heads in 20 tosses, so the observed proportion of heads is 11/20 = 55%.</p>

  <p>The running proportion starts at 0.00 after the opening tail, rises as high as 0.80 after five tosses, and only gradually settles as more tosses accumulate. The law of large numbers promises eventual stability, not a smooth path.</p>

  <h4>R Simulation: Watching a Coin Settle</h4>

  <pre class="r-code">set.seed(1)

tosses <- sample(c("H","T"),10000,replace=TRUE)
p_hat <- cumsum(tosses=="H")/seq_along(tosses)

round(p_hat[10],3)
round(p_hat[10000],3)</pre>

  <pre class="r-output">[1] 0.6
[1] 0.498</pre>

  <div class="callout note">
    <strong>Running-proportion figure</strong><br>
    A 100,000-roll-style running-proportion plot shows different simulated paths settling near 0.5 as the denominator grows.
    <br><br>
    The flip-10,000 interactive's own seed-1 draw shows 0.50 after 10 tosses and 0.503 after 10,000 tosses. That is a different random draw from the same process, illustrating that different paths can still settle near the same long-run value.
  </div>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the simulation.</li>
      <li>Verify the proportion after 10 tosses and after 10,000 tosses.</li>
      <li>Change the seed and compare the path.</li>
      <li>Check that different paths still settle near 0.5.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>Interpretation sorting</strong>
    <ul>
      <li>P(rolling a 6) = 1/6 → Classical</li>
      <li>3% of past flights cancelled → Frequency</li>
      <li>"I'm 80% sure I passed" → Subjective</li>
      <li>Mark Six jackpot odds → Classical</li>
      <li>70% rain forecast → Frequency / Subjective calibration discussion</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> After 10 flips with 7 heads, does the law of large numbers mean tails are now more likely than heads on the next flip?</p>
  </div>

  <div class="answers">
    <p>No. The next flip is still 50–50 for a fair coin. The law of large numbers works by <strong>swamping</strong>, not compensation. Future tosses gradually dilute the effect of the early imbalance.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Which interpretation requires a repeatable process?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> Frequency.</p>
  </div>

  <p><em>This idea returns in 6.6.1 Monte Carlo simulation and 7.2.1 repeated sampling.</em></p>

  <h3>5.3.2 The Axioms</h3>

  <p>The three interpretations disagree about meaning. They do not disagree about the rules.</p>

  <div class="callout definition">
    <strong>The three probability axioms</strong>
  </div>

  <div class="fsaeq">
\[
0 \le P(A) \le 1
\]

\[
P(S)=1
\]

\[
P(A\cup B)=P(A)+P(B)
\quad\text{for disjoint }A,B
\]
  </div>

  <p>Every probability rule used later in the course is built from these three statements.</p>

  <p>They are also powerful error-detection tools. If an AI system claims a 120% chance of an event, the answer is automatically wrong before any deeper discussion begins.</p>

  <h4>Worked Example: The Football Pundit</h4>

  <p>Suppose a pundit reports:</p>

  <ul>
    <li>P(A wins) = 0.60</li>
    <li>P(B wins) = 0.55</li>
    <li>P(draw) = 0.10</li>
  </ul>

  <p>These outcomes are disjoint and exhaustive.</p>

  <p>The probabilities sum to:</p>

  <div class="fsaeq">
\[
0.60+0.55+0.10=1.25
\]
  </div>

  <p>This violates the axioms.</p>

  <p>If the ratios are preserved and the probabilities are rescaled to sum to 1, the coherent version is:</p>

  <ul>
    <li>0.48</li>
    <li>0.44</li>
    <li>0.08</li>
  </ul>

  <div class="callout note">
    <strong>Pundit bar chart</strong><br>
    Compare the incoherent probabilities 0.60 / 0.55 / 0.10 (total 1.25) with the rescaled coherent probabilities 0.48 / 0.44 / 0.08 (total 1.00).
  </div>

  <div class="callout note">
    <strong>Board-game analogy</strong><br>
    The axioms are like the rules of a board game. Different players can choose different strategies, but nobody is allowed to move pieces off the board.
    <br><br>
    <strong>Where the picture breaks:</strong> the rules tell you what is legal, not which move is best.
  </div>

  <p>Bookmakers provide a useful contrast. Their implied probabilities often add to more than 100%. That extra amount is the <strong>overround</strong>, which reflects pricing and profit margins rather than coherent beliefs.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> Suppose P(A)=0.7 and P(B)=0.5, and A and B are disjoint.</p>
  </div>

  <div class="answers">
    <p>Impossible. Disjoint events would require P(A∪B)=1.2, which exceeds 1 and violates the axioms.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Disjoint exhaustive outcomes must have probabilities that...</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> sum to 1.</p>
  </div>

  <p><em>This idea returns in 5.3.3 and later in 13.1.1 (error codes H1–H6).</em></p>

  <h3>5.3.3 Complement Rule</h3>

  <p>The first major consequence of the axioms is the complement rule. It often turns a difficult counting problem into a simple one.</p>

  <p>If counting the event is hard, count its opposite and subtract from 1.</p>

  <div class="fsaeq">
\[
P(A^c)=1-P(A)
\]
  </div>

  <p>For repeated independent trials:</p>

  <div class="fsaeq">
\[
P(\text{at least one})
=
1-(1-p)^n
\]
  </div>

  <h4>Worked Example: At Least One Six in Four Rolls</h4>

  <p>The direct approach requires many overlapping cases. The complement approach is easier.</p>

  <div class="fsaeq">
\[
P(\text{no six})
=
\left(\frac56\right)^4
\approx 0.482
\]

\[
P(\text{at least one six})
=
1-\left(\frac56\right)^4
\approx 0.518
\]
  </div>

  <p>The common error is to calculate 4 × (1/6) ≈ 0.667. That double-counts outcomes containing two or more sixes.</p>

  <div class="callout note">
    <strong>Empty-seat analogy</strong><br>
    When a hall is almost full, counting the empty seats may be easier than counting everyone present.
    <br><br>
    <strong>Where the picture breaks:</strong> the complement is only useful when the opposite event is genuinely easier to compute.
  </div>

  <div class="callout note">
    <strong>At-least-one curves</strong><br>
    Curves for p = 0.167, 0.05, 0.01 and 0.001 across increasing n.
    <br>
    Example: p = 0.01 gives approximately 0.039 at n = 4 and approximately 0.974 at n = 365.
  </div>

  <div class="callout note">
    <strong>At-least-one calculator</strong><br>
    p = 0.05, n = 20:
    <ul>
      <li>P(at least one) = 0.642</li>
      <li>naive n × p = 1.00</li>
      <li>tries to exceed 50% = 14</li>
      <li>tries to exceed 95% = 59</li>
    </ul>
  </div>

  <h4>Where You Meet It</h4>

  <ul>
    <li>20 independent tests with 5% false-positive rates:
      1 − 0.95²⁰ ≈ 0.64.</li>
    <li>1% daily risk over a year:
      1 − 0.99³⁶⁵ ≈ 0.974.</li>
    <li>10 independent components each 99% reliable:
      0.99¹⁰ ≈ 0.904.</li>
  </ul>

  <div class="practice">
    <p><strong>Try 1.</strong> Suppose P(rain on a given day)=0.2 and days are independent. What is the probability of at least one rainy day in the next five days?</p>
  </div>

  <div class="answers">
    <div class="fsaeq">
\[
1-0.8^5
=
0.67232
\]
    </div>

    <p>The calculation assumes independence. In Hong Kong that assumption is questionable because weather often arrives in multi-day spells.</p>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Why is 4 × (1/6) wrong for “at least one six in four rolls”?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> it double-counts outcomes containing multiple sixes.</p>
  </div>

  <p><em>This idea returns in 6.2.3 probabilities and 8.8.1 forking paths.</em></p>

  <div class="callout summary">
    <strong>Topic summary</strong>
    <ul>
      <li>Probability can be interpreted through symmetry, long-run frequency or coherent belief.</li>
      <li>The law of large numbers works through swamping, not compensation.</li>
      <li>All interpretations obey the same three axioms.</li>
      <li>The complement rule converts many “at least one” problems into simple calculations.</li>
      <li>The next topic asks how to count sample spaces that are too large to list directly.</li>
    </ul>
  </div>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No American contexts required replacement in this topic.
   - Retained Hong Kong examples: MTR delays, Hong Kong football pundit, Hong Kong Observatory forecasts.
   - Retained and restored the Arduino Arsenal vs C Milan robot-football illustration because the packet explicitly permits it.

2. **Equation boxes fixed**
   - Rebuilt equation boxes to contain mathematics only.
   - Included:
     - Binomial standard error formula.
     - Three probability axioms.
     - Complement rule.
     - At-least-one formula.
     - Worked complement calculations.
   - All interpretations and explanations remain in prose.

3. **R code / workbench added**
   - Kept the required `binom.test(131, 200, p = 0.7)$p.value` example with verified executed output.
   - Kept the Excel `BINOM.DIST` approximation example.
   - Added R simulation for the running proportion of heads over 10,000 tosses with verified executed output.
   - Added WebR workbench task.

4. **Readings dropped or left empty**
   - No reading list appears in the lesson body.
   - No DELETE-list readings existed.
   - Reading references remain credits-only.

5. **Examples / figures / widgets kept**
   - Seven heads in ten tosses (~17%).
   - Calibration example (131/200 = 65.5%).
   - SE ≈ 0.032 and about 1.4 SE below 70%.
   - MTR 3% delay example.
   - Hong Kong football subjective probability.
   - HKO forecast interpretation, including the 2 November 2048 one-off forecast example.
   - Arduino Arsenal vs C Milan 80% example with all three interpretations.
   - 20-toss sequence (11 heads in 20 tosses, 55%) and running-proportion discussion.
   - Coin-settle interactive.
   - Running-proportion figure.
   - Four-sequence simulation figure.
   - Interpretation-sorting interactive.
   - Pundit incoherent probabilities and coherent rescaling.
   - Pundit bar chart.
   - Bookmaker overround discussion.
   - At-least-one-six example.
   - Daily-risk, false-positive and reliability examples.
   - All required Try-it and Quick Check items.

6. **Uncertainties**
   - The packet references several interactive widgets and figures whose full implementation details are not present in the rendered source. Required values, labels and teaching behaviour were preserved.
   - The displayed R outputs were verified by execution during audit. The flip-10,000 interactive uses a different random draw from the printed R simulation, so its displayed values (0.50 and 0.503) do not match the R code output (0.6 and 0.498), which is expected and was explained explicitly in the lesson.