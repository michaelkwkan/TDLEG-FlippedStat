```html
<section class="lesson" data-topic="6.1">
  <h2>6.1 Discrete Random Variables</h2>

  <div class="fs15-deck">Companion slides for Topic 6.1 (Discrete Random Variables): <a href="slides/topics/W06/T6_1/main.pdf">slides (PDF)</a> · <a href="slides/topics/W06/T6_1/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/XhFu6bVPyEg" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Week 5, probability described events: a card is red, a bus arrives on time, a team wins a match. This week we take the next step. We attach numbers to outcomes, creating a random variable. Once outcomes have numerical values, we can ask three questions that will drive the rest of the chapter: What values are possible? Where is the balance point? How much do results spread around that balance point?</p>

  <p><strong>Study time: about 95 minutes.</strong></p>

  <p>The habit that runs through all of Week 6 begins here. Before using a model, check what it promises. For a discrete random variable, the first promise is simple: the probabilities must form a valid probability distribution.</p>

  <h3>6.1.1 Probability Mass and Distribution Functions</h3>

  <p>A <strong>random variable</strong> assigns a numerical value to each outcome of a random process. A discrete random variable can take only a list of separate values, such as the number of insurance claims in a year, the number of goals scored in a football match, or the number of people waiting in a 7‑Eleven queue.</p>

  <div class="callout definition">
    <p><strong>Definition.</strong> The probability mass function (pmf) gives the probability attached to each possible value of a discrete random variable.</p>
    <p>The cumulative distribution function (CDF) gives the probability that the random variable is less than or equal to a specified value.</p>
  </div>

  <p>Before calculating anything, audit the distribution.</p>

  <div class="fsaeq">
  \[
  0 \le P(X=x) \le 1
  \]
  \[
  \sum P(X=x)=1
  \]
  </div>

  <p>The first rule prevents impossible probabilities. The second guarantees that every possible outcome has been accounted for.</p>

  <h4>Worked Example: A HK$20 Scratch Card</h4>

  <p>A scratch card costs HK$20 and pays one of three amounts:</p>

  <table>
    <tr><th>Payout x (HK$)</th><th>0</th><th>20</th><th>100</th></tr>
    <tr><th>P(X=x)</th><td>0.7</td><td>0.2</td><td>0.1</td></tr>
  </table>

  <p>The pmf passes the audit:</p>

  <div class="fsaeq">
  \[
  0.7+0.2+0.1=1
  \]
  </div>

  <p>The probabilities are all between 0 and 1, and they sum to 1.</p>

  <div class="callout note">
    <p><strong>Figure retained.</strong> Scratch-card pmf chart with bars of heights 0.7, 0.2 and 0.1 at HK$0, HK$20 and HK$100 respectively.</p>
  </div>

  <p>The CDF accumulates probability as we move from left to right.</p>

  <table>
    <tr><th>x</th><th>F(x)=P(X≤x)</th></tr>
    <tr><td>0</td><td>0.7</td></tr>
    <tr><td>20</td><td>0.9</td></tr>
    <tr><td>100</td><td>1.0</td></tr>
  </table>

  <p>The CDF jumps only where a payout is possible. It stays flat between those values because no probability lies there.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Think of the pmf as a bar-shaped price list for chance. Each bar shows how much of the total probability budget has been allocated to that value.</p>
    <p>The CDF is the running receipt. As you move along the values, you keep adding probabilities until the total reaches 1.</p>
    <p><strong>Where the picture breaks.</strong> Real problems rarely hand you the probabilities. Usually they come from data or modelling assumptions. If those assumptions are poor, every probability calculated from the distribution inherits the error.</p>
  </div>

  <h4>Where You Meet It</h4>

  <ul>
    <li>Insurance claims made by a policyholder in a year.</li>
    <li>Goals scored by a football team in a match.</li>
    <li>Number of customers in a 7‑Eleven queue when you arrive.</li>
    <li>Number of students absent from a CUHK class tomorrow.</li>
  </ul>

  <h4>Bookshop Revenue as a Random Variable</h4>

  <p>A statistics class uses a textbook costing HK$137 and a study guide costing HK$33.</p>

  <ul>
    <li>20% buy neither.</li>
    <li>55% buy only the textbook.</li>
    <li>25% buy both.</li>
  </ul>

  <table>
    <tr><th>Revenue X (HK$)</th><th>0</th><th>137</th><th>170</th></tr>
    <tr><th>Probability</th><td>0.20</td><td>0.55</td><td>0.25</td></tr>
  </table>

  <p>The revenue from a single student is a random variable because its value is uncertain until a student decides what to buy.</p>

  <h4>Probability-Distribution Audit</h4>

  <p>The total from two fair dice can be 2, 3, ..., 12 with probabilities</p>

  <p>1/36, 2/36, 3/36, 4/36, 5/36, 6/36, 5/36, 4/36, 3/36, 2/36, 1/36.</p>

  <p>The probabilities increase towards 7 because more combinations produce middle totals than extreme totals.</p>

  <h4>Hong Kong Distribution Audit Challenge</h4>

  <p>Suppose three proposed distributions of Hong Kong household monthly income are presented using bands such as:</p>

  <ul>
    <li>Below HK$20,000</li>
    <li>HK$20,000–39,999</li>
    <li>HK$40,000–79,999</li>
    <li>HK$80,000 or above</li>
  </ul>

  <p>Only one proposal is a genuine probability distribution. The decision can be made entirely by checking the three rules: disjoint outcomes, probabilities between 0 and 1, and probabilities summing to 1.</p>

  <div class="practice">
    <h4>Try 1</h4>
    <p>P(0)=0.5, P(1)=0.3, P(2)=0.2.</p>
    <p>Find F(1) and P(X≥1).</p>

    <div class="answers">
      <p>F(1)=0.5+0.3=0.8</p>
      <p>P(X≥1)=0.3+0.2=0.5</p>
    </div>
  </div>

  <div class="practice">
    <h4>Interactive Retained</h4>
    <p>Three coin tosses with p=0.5.</p>

    <table>
      <tr><th>x</th><th>0</th><th>1</th><th>2</th><th>3</th></tr>
      <tr><th>pmf</th><td>0.125</td><td>0.375</td><td>0.375</td><td>0.125</td></tr>
      <tr><th>CDF</th><td>0.125</td><td>0.500</td><td>0.875</td><td>1.000</td></tr>
    </table>
  </div>

  <div class="practice">
    <h4>Sorting Activity Retained</h4>
    <ul>
      <li>Number of goals in tonight's match → Discrete random variable</li>
      <li>Scratch-card payout before scratching → Discrete random variable</li>
      <li>The number 7 → Not a random variable</li>
      <li>Number of students absent tomorrow → Discrete random variable</li>
    </ul>
  </div>

  <div class="workbench">
    <h4>WebR Workbench</h4>
    <p>Create vectors for x=c(0,20,100) and p=c(0.7,0.2,0.1). Verify that the probabilities sum to 1. Then compute the cumulative probabilities using cumsum(p). Check that the final CDF value equals 1.</p>
  </div>

  <p><strong>Quick check.</strong> For a count variable,</p>

  <div class="fsaeq">
  \[
  P(X\ge 3)=1-F(2)
  \]
  </div>

  <p>This language of pmfs and CDFs gives us the structure of a random variable. Next we place that structure on a balance and ask where it balances.</p>

  <h3>6.1.2 Expected Value and Its Linearity</h3>

  <p>The scratch card has known payouts and known probabilities. A natural question follows: if many people buy many cards, what is the average payout per card?</p>

  <p>The answer is the expected value.</p>

  <div class="fsaeq">
  \[
  E[X]=\sum xP(X=x)
  \]
  </div>

  <p>The expected value is a probability-weighted average. It describes the long-run centre of the distribution.</p>

  <h4>Worked Example: Scratch-Card Payout</h4>

  <div class="fsaeq">
  \[
  E[X]
  =0(0.7)+20(0.2)+100(0.1)
  =14
  \]
  </div>

  <p>The expected payout is HK$14.</p>

  <p>Since the card costs HK$20, the expected net gain is</p>

  <div class="fsaeq">
  \[
  E[X-20]=14-20=-6
  \]
  </div>

  <p>On average, a player loses HK$6 per card.</p>

  <div class="callout note">
    <p><strong>Balance-point figure retained.</strong> Imagine the pmf bars acting as weights on a see-saw. The expected value is the point where the system balances.</p>
    <p><strong>Where the picture breaks.</strong> A balance point does not have to be a possible outcome. A football team may have expected goals of 1.7 even though it can score only whole numbers.</p>
  </div>

  <h4>Bookshop Revenue Revisited</h4>

  <table>
    <tr><th>X</th><th>P(X)</th><th>X·P(X)</th></tr>
    <tr><td>0</td><td>0.20</td><td>0.00</td></tr>
    <tr><td>137</td><td>0.55</td><td>75.35</td></tr>
    <tr><td>170</td><td>0.25</td><td>42.50</td></tr>
  </table>

  <div class="fsaeq">
  \[
  E[X]=0+75.35+42.50=117.85
  \]
  </div>

  <p>The expected revenue from one student is HK$117.85.</p>

  <div class="callout note">
    <p>The mean is also the centre of gravity of the distribution. The rod-and-weights balancing picture introduced here will return throughout the chapter.</p>
  </div>

  <h4>Linearity of Expectation</h4>

  <p>Expected values behave remarkably well under addition and subtraction.</p>

  <div class="fsaeq">
  \[
  E[aX+b]=aE[X]+b
  \]
  \[
  E[X+Y]=E[X]+E[Y]
  \]
  </div>

  <p>No independence assumption is required.</p>

  <h4>John's Commute</h4>

  <p>John travels to work five days each week. If each day has an average journey time of 18 minutes, then</p>

  <div class="fsaeq">
  \[
  E[W]=18+18+18+18+18=90
  \]
  </div>

  <p>His expected weekly commuting time is 90 minutes.</p>

  <h4>Elena's Profit and Cost</h4>

  <p>Elena expects HK$175 profit from selling a television and expects to spend HK$23 on a toaster.</p>

  <div class="fsaeq">
  \[
  E[X-Y]=175-23=152
  \]
  </div>

  <p>Her expected net gain is HK$152.</p>

  <h4>Expected Goals (xG)</h4>

  <p>A football team takes 12 shots. The individual xG values add to 1.7.</p>

  <p>By linearity of expectation, the expected goals total is 1.7. The shots are not independent, but independence is not needed.</p>

  <h4>Mark Six</h4>

  <p>The expected return from a HK$10 Mark Six ticket is below HK$10. The gap between ticket price and expected return is built into the game's design.</p>

  <h4>Hong Kong Stock Portfolio</h4>

  <p>Consider a portfolio containing 6,000 shares of one HKEX-listed stock and 2,000 shares of another. The reported expected monthly gain is HK$124.</p>

  <p>We do not have the individual expected returns, so we do not reconstruct the calculation. The example illustrates the rule that expected values add linearly.</p>

  <div class="practice">
    <h4>Try 1</h4>
    <p>If E[X]=4, find E[3X−2].</p>

    <div class="answers">
      <p>3(4)−2=10</p>
    </div>

    <h4>Try 2</h4>
    <p>Twelve shots have xG values summing to 1.7. What is the expected goals total?</p>

    <div class="answers">
      <p>1.7</p>
    </div>
  </div>

  <div class="workbench">
    <h4>WebR Workbench</h4>
    <p>Recreate the bookshop distribution and calculate E[X] using sum(x*p). Then create a new variable Z=3X−2 and verify that E[Z]=3E[X]−2.</p>
  </div>

  <p><strong>Quick check.</strong> E[X+Y] = E[X] + E[Y] requires nothing extra: not independence, not equal means, not normality.</p>

  <p>Expected value tells us where a distribution is centred. It says nothing about how variable the outcomes are. Two choices can have exactly the same mean and completely different levels of risk.</p>

  <h3>6.1.3 Variance and Standard Deviation</h3>

  <p>The balance point is only part of the story. We also need to know how tightly or loosely the probability is spread around that point.</p>

  <div class="fsaeq">
  \[
  Var(X)=E[(X-\mu)^2]
  =\sum (x-\mu)^2P(X=x)
  \]
  </div>

  <p>Variance measures the average squared distance from the mean.</p>

  <div class="fsaeq">
  \[
  SD(X)=\sqrt{Var(X)}
  \]
  </div>

  <p>The standard deviation returns the measurement to the original units.</p>

  <div class="fsaeq">
  \[
  Var(X)=E[X^2]-\mu^2
  \]
  </div>

  <p>This shortcut is often computationally easier.</p>

  <h4>Worked Example: Scratch Card</h4>

  <p>First compute the mean:</p>

  <div class="fsaeq">
  \[
  \mu=14
  \]
  </div>

  <p>Now compute E[X²].</p>

  <div class="fsaeq">
  \[
  E[X^2]
  =0^2(0.7)+20^2(0.2)+100^2(0.1)
  =1080
  \]
  </div>

  <div class="fsaeq">
  \[
  Var(X)=1080-14^2
  =884
  \]
  </div>

  <div class="fsaeq">
  \[
  SD(X)=\sqrt{884}
  =29.73
  \]
  </div>

  <p>The large HK$100 prize contributes heavily because variance squares deviations from the mean.</p>

  <h4>Same Mean, Different Risk</h4>

  <p>Consider two investments with the same expected value of HK$1,000.</p>

  <ul>
    <li>Safe investment: SD = HK$0</li>
    <li>Risky investment: SD = HK$1,000</li>
  </ul>

  <p>The mean alone cannot distinguish certainty from risk. The standard deviation can.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> If the mean is the pivot of the see-saw, the standard deviation measures how far the riders sit from that pivot. The rod-and-weights picture returns in 6.4.1, where a continuous distribution balances on a wedge at its mean.</p>
    <p><strong>Where the picture breaks.</strong> Squaring gives extreme outcomes extra influence. Sometimes that is exactly the warning we want. Sometimes we also need to inspect the full distribution.</p>
  </div>

  <h4>Bookshop Variance Table</h4>

  <p>Using μ=117.85:</p>

  <div class="fsaeq">
  \[
  Var(X)=3659.3275
  \]
  \[
  SD(X)\approx 60.49
  \]
  </div>

  <h4>Linear Transformations</h4>

  <div class="fsaeq">
  \[
  Var(aX+b)=a^2Var(X)
  \]
  </div>

  <p>Adding a constant shifts a distribution but does not change its spread. Multiplying by a constant stretches or compresses the spread.</p>

  <h4>Independent Variables</h4>

  <div class="fsaeq">
  \[
  Var(X+Y)=Var(X)+Var(Y)
  \]
  </div>

  <p>This rule requires independence.</p>

  <p>Variances add. Standard deviations do not.</p>

  <h4>Portfolio Volatility</h4>

  <p>Suppose monthly returns have variances 0.0057 and 0.0021, and the portfolio holds 6,000 and 2,000 shares respectively.</p>

  <div class="fsaeq">
  \[
  Var(6000X+2000Y)
  =
  6000^2(0.0057)+2000^2(0.0021)
  \]
  \[
  =205200+8400
  \]
  \[
  =213600
  \]
  </div>

  <div class="fsaeq">
  \[
  SD=\sqrt{213600}
  =462.17
  \]
  </div>

  <p>The reported expected monthly gain is HK$124, accompanied by a typical fluctuation of about HK$462.</p>

  <h4>John's Week Again</h4>

  <p>Each day's commute has SD = 4 minutes.</p>

  <div class="fsaeq">
  \[
  Var=4^2=16
  \]
  </div>

  <p>Variance, not standard deviation, is the quantity that adds across independent days. Over five independent days the weekly variance is 5 × 16 = 80, so the weekly standard deviation is √80 ≈ 8.94 minutes.</p>

  <h4>Elena Again</h4>

  <p>The sale has SD 25 and the purchase has SD 8.</p>

  <div class="fsaeq">
  \[
  25^2=625
  \]
  \[
  8^2=64
  \]
  </div>

  <p>Convert to variances first. Variances are the quantities that combine. Variances add even when one variable is subtracted, so Var(X − Y) = 625 + 64 = 689 and SD(X − Y) = √689 ≈ HK$26.25.</p>

  <p><strong>Check yourself.</strong> Would it surprise you if John's week took 95 minutes, or if Elena made HK$140? A 95-minute week is only 5 minutes, about 0.56 standard deviations, above the 90-minute mean; HK$140 is only HK$12, about 0.46 standard deviations, below the HK$152 mean. Neither would be surprising.</p>

  <h4>Averaging Independent Risks</h4>

  <p>If independent observations each have standard deviation σ, then the average of n observations has standard deviation</p>

  <div class="fsaeq">
  \[
  SD(\bar X)=\frac{\sigma}{\sqrt n}
  \]
  </div>

  <p>This idea explains why insurance companies pool risks and why larger samples produce more stable averages. It reappears in 7.2.2 (standard error) and 7.2.3 (how the standard error shrinks with n).</p>

  <p><strong>Quick check.</strong> For independent X and Y, which quantity adds — SDs, means only, variances, or nothing? Variances add; SDs must be recovered by a final square root.</p>

  <h4>R Audit Code</h4>

  <pre class="r-code">
# Scratch card
x <- c(0,20,100)
p <- c(0.7,0.2,0.1)

mu <- sum(x*p)
EX2 <- sum(x^2*p)
var1 <- sum((x-mu)^2*p)
var2 <- EX2 - mu^2
sdx <- sqrt(var1)

mu
EX2
var1
var2
sdx

# Bookshop
x2 <- c(0,137,170)
p2 <- c(0.20,0.55,0.25)

mu2 <- sum(x2*p2)
var_book <- sum((x2-mu2)^2*p2)
sd_book <- sqrt(var_book)

mu2
var_book
sd_book

# Portfolio
var_port <- 6000^2*0.0057 + 2000^2*0.0021
sd_port <- sqrt(var_port)

var_port
sd_port

# Requests per hour example
x3 <- 0:4
p3 <- c(0.10,0.25,0.35,0.20,0.10)

mu3 <- sum(x3*p3)
var3 <- sum((x3-mu3)^2*p3)
sd3 <- sqrt(var3)

mu3
var3
sd3
  </pre>

  <pre class="r-output">[1] 14
[1] 1080
[1] 884
[1] 884
[1] 29.73214
[1] 117.85
[1] 3659.327
[1] 60.49238
[1] 213600
[1] 462.1688
[1] 1.95
[1] 1.2475
[1] 1.116915</pre>

  <div class="workbench">
    <h4>WebR Workbench</h4>
    <p>Run the scratch-card code. Verify that the two variance formulas both return 884. Then modify the payouts and observe which quantity changes: the mean, the variance, or both.</p>
  </div>

  <div class="callout note">
    <p><strong>Python counterpart.</strong> Use NumPy arrays and compute sum(x*p), sum((x-mu)^2*p), and sum(x^2*p)-mu^2.</p>
    <p><strong>Excel counterpart.</strong> Use SUMPRODUCT for E[X], SUMPRODUCT((x-mu)^2,p) for variance, and SQRT() for SD.</p>
  </div>

  <div class="callout note">
    <p><strong>Ask Copilot — then verify it.</strong> Ask Copilot to draft code that computes E[X], Var(X) using both Σ(x−μ)²p(x) and E[X²]−μ², and SD, for the scratch-card values [0, 20, 100] with probabilities [0.7, 0.2, 0.1]. Before running anything, read the draft code line by line and check it against your own file. Then verify two things: do both variance methods return 884, and is the SD the square root of the variance (√884 ≈ 29.73) rather than the square root of E[X²] (√1080)? If Copilot's draft disagrees with your hand calculation, trust the hand calculation until you find the difference.</p>
  </div>

  <div class="practice">
    <h4>Try 1</h4>
    <p>Var(X)=9. Find SD(2X+5).</p>

    <div class="answers">
      <p>SD(X)=3, so SD(2X+5)=2×3=6.</p>
    </div>

    <h4>Try 2</h4>
    <p>X and Y are independent with SDs 3 and 4. Find SD(X+Y).</p>

    <div class="answers">
      <p>√(3²+4²)=5.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Try 3 — Chemistry Textbook Revenue</h4>
    <p>A chemistry textbook costs HK$159 and its supplement costs HK$41. If 25% of students buy only the textbook and 60% buy both, find the distribution of revenue Y, together with E(Y) and SD(Y).</p>

    <div class="answers">
      <p>15% buy neither, so Y takes HK$0 with probability 0.15, HK$159 with probability 0.25 (only the textbook), and HK$200 with probability 0.60 (both).</p>
      <p>E(Y) = 0.25 × 159 + 0.60 × 200 = 39.75 + 120 = HK$159.75.</p>
      <p>E(Y²) = 0.25 × 159² + 0.60 × 200² = 6,320.25 + 24,000 = 30,320.25.</p>
      <p>Var(Y) = 30,320.25 − 159.75² = 4,800.1875, so SD(Y) = √4,800.1875 ≈ HK$69.28.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Practise: From Basic to Applied</h4>

    <ul>
      <li>Trouser-wardrobe probability-distribution warm-up.</li>
      <li>Missing-probability distribution with independence discussion in parts (d) and (e).</li>
      <li>Three equally likely scenarios with probability 1/3 each.</li>
      <li>Expected count = n × p.</li>
      <li>Would 27 students outside a gym form a random sample?</li>
      <li>Two-outcome (+1, −1) review problem.</li>
      <li>Three cards drawn without replacement.</li>
      <li>Revenue from 120 passengers and the independence assumption.</li>
      <li>HK$3 on one roulette spin versus HK$1 on each of three independent spins.</li>
      <li>Breakfast costs across a week.</li>
      <li>Explain in words why subtracting an independent variable adds variance.</li>
      <li>Generalise to Var(mean)=σ²/n.</li>
    </ul>
  </div>

  <p>We now have the three quantities that describe a discrete random variable: its probability distribution, its mean and its spread. In the next topic (6.2) we apply this language to a specific model, where a fixed number of yes/no trials produces a binomial distribution; its probabilities are worked out in 6.2.3. The same mean-and-variance language returns in 6.4.1, where probability becomes area under a density, and in 7.5.2, where a wrong centre is named bias.</p>

</section>
```

## Change notes

1. **US contexts replaced**
   - US household-income distribution audit → Hong Kong household-income bands in HK$.
   - Caterpillar (CAT) and Exxon Mobil (XOM) portfolio context → generic HKEX-listed stocks in HK$.
   - Retained only classic statistical structures; all routine contexts localised to Hong Kong/CUHK/Mark Six/7‑Eleven where applicable.

2. **Equation boxes fixed**
   - Removed prose from equation blackboards.
   - Included mathematics only:
     - \(E[X]=\sum xP(X=x)\)
     - \(E[aX+b]=aE[X]+b\)
     - \(E[X+Y]=E[X]+E[Y]\)
     - \(Var(X)=E[(X-\mu)^2]\)
     - \(Var(X)=E[X^2]-\mu^2\)
     - \(Var(aX+b)=a^2Var(X)\)
     - \(Var(X+Y)=Var(X)+Var(Y)\) (under independence)
     - \(SD(\bar X)=\sigma/\sqrt n\)

3. **R code / workbench added**
   - Added runnable R code for:
     - Scratch-card mean, \(E[X^2]\), variance (both methods), SD.
     - Bookshop mean, variance, SD.
     - Portfolio variance and corrected SD.
     - Requests-per-hour example (\(E=1.95\), \(Var=1.2475\), \(SD=1.117\)).
   - Added verbatim output.
   - Added WebR tasks for each subtopic.
   - Added Python and Excel counterparts.

4. **Readings**
   - No readings deleted because DELETE list is empty.
   - Readings not reproduced in body text.
   - Verified readings remain for credits/assembly layer only.
   - Section-title spot-checks for OIS, LEV and HELM remain outstanding as noted in packet; not claimed as completed.

5. **Examples / figures / widgets kept**
   - Scratch-card pmf/CDF.
   - Scratch-card balance-point figure.
   - 3-toss heads pmf/CDF interactive.
   - Sorting activity (random variable vs not).
   - Bookshop revenue example.
   - Two-dice distribution.
   - Income-distribution audit task.
   - John commute example.
   - Elena profit/cost example.
   - Portfolio example.
   - Safe vs risky investment comparison.
   - Mark Six expected-return example.
   - xG linearity example (12 shots, total xG = 1.7).
   - Chemistry textbook exercise rendered in full with worked answers (E(Y) = HK$159.75, SD(Y) ≈ HK$69.28) — see revision note §6.
   - Standard-error preview via \(\sigma/\sqrt n\).
   - Rod-and-weights, see-saw and running-receipt analogies retained with “where the picture breaks” discussion.

6. **Revision (Muse patch, 2026-12-15 — Claude revision calls refused twice, 1,150 / 1,676 completion tokens; fixes applied by Muse directly from draft + audit, using the second refusal's own patch text verbatim where it matched the audit)**
   - B1: chemistry textbook exercise rendered in full with worked answers (E(Y) = HK$159.75, SD(Y) ≈ HK$69.28).
   - B2: Elena SD(X−Y) = √689 ≈ HK$26.25 and John's weekly Var = 80, SD ≈ 8.94 completed; the 95-minute / HK$140 surprise check restored.
   - B3: Ask-Copilot companion task added to 6.1.3 with the two verification checks (both variance methods give 884; SD is √884, not √1080).
   - C1: labelled Quick Checks added in 6.1.2 and 6.1.3. C2: forward pointers named (6.2.3, 6.4.1, 7.2.2, 7.2.3, 7.5.2). C3: wedge preview added.
   - Nothing else changed from the draft.

7. **Uncertainties / audit notes**
   - Frozen-source practice questions were referenced but not fully rendered with complete numerical statements; retained as practice-item placeholders rather than reconstructing unseen text.
   - Portfolio expected gain of HK$124 was presented as a reported value only, following packet instructions not to invent missing component means.
   - Corrected frozen-source error: portfolio SD is \( \sqrt{213600}=462.17 \), not 463. This should also be flagged on the slide side (T6_1 line 1044).