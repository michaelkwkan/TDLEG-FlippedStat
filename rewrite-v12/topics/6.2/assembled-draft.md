<section class="lesson" data-topic="6.2">
  <h2>6.2 Binomial Distribution</h2>

  <div class="fs15-deck">Companion slides for Topic 6.2 (Binomial Distribution): <a href="slides/topics/W06/T6_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W06/T6_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/1S1fY696FkM" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 6.1 gave you the general language of random variables — probability mass functions, means and variances, and the idea of a mean as a balance point. This topic puts that language to work on the simplest question that repeats: a yes/no trial, run a fixed number of times, with the successes counted.</p>

  <p><strong>Study time: about 245 minutes.</strong></p>

  <p>The habit to build here is the one the whole chapter runs on: name the model, state its conditions, check them, and report the uncertainty that remains. The binomial needs four conditions — BINS — and this topic earns each of them before any probability is calculated.</p>
<h3>6.2.1 Bernoulli Trials</h3>

  <p>The simplest random variable of all is a trial with only two possible outcomes, coded as 1 and 0.</p>

  <h4>A Single Yes/No Outcome</h4>

  <p>A <strong>Bernoulli trial</strong> records whether a chosen outcome occurs.</p>

  <div class="callout definition">
    <p>A Bernoulli random variable takes the value <strong>1</strong> with probability <em>p</em> and the value <strong>0</strong> with probability <em>1 − p</em>.</p>
    <p>The outcome labelled as "success" is simply the outcome being counted. A success could mean a student passes, a product is defective, a patient becomes infected, or a delivery arrives late. The mathematics does not care whether the outcome sounds positive or negative. What matters is that the label is used consistently.</p>
  </div>

  <p>Because the variable can only be 0 or 1, counting successes and averaging observations become the same operation. This simple fact will later explain why sample proportions behave like averages.</p>

  <h4>Mean and Variance of a Bernoulli Variable</h4>

  <p>Applying the general formulas from Topic 6.1 gives the mean and variance of a Bernoulli random variable.</p>

  <div class="fsaeq">
  \[
  E[X] = \mu = p
  \]
  </div>

  <div class="fsaeq">
  \[
  \operatorname{Var}(X)=\sigma^2=p(1-p)
  \]
  </div>

  <div class="fsaeq">
  \[
  \sigma=\sqrt{p(1-p)}
  \]
  </div>

  <div class="callout note">
    <p><strong>Say it:</strong> the average value of a Bernoulli variable equals its success probability <em>p</em>, and its standard deviation is the square root of <em>p(1 − p)</em>.</p>
    <p>You should derive these results once using the Topic 6.1 formulas rather than memorising them as isolated facts. The practice section below asks you to do exactly that.</p>
  </div>

  <h4>Why Uncertainty Is Greatest at p = 0.5</h4>

  <p>When <em>p</em> is close to 0 or close to 1, the outcome is fairly predictable. Most observations are the same, so the spread is small.</p>

  <p>At <em>p = 0.5</em>, however, success and failure are equally likely. The outcome is maximally uncertain, and the variance reaches its largest possible value.</p>

  <div class="fsaeq">
  \[
  \operatorname{Var}(X)=p(1-p)
  \]
  </div>

  <p>Substituting <em>p = 0.5</em> gives</p>

  <div class="fsaeq">
  \[
  \operatorname{Var}(X)=0.5(1-0.5)=0.25
  \]
  </div>

  <div class="fsaeq">
  \[
  \sigma=\sqrt{0.25}=0.5
  \]
  </div>

  <p>This maximum variance of 0.25 is not just a curiosity. Earlier in the course, the approximate worst-case margin of error for a proportion was introduced as roughly <em>1/\(\sqrt{n}\)</em>. That conservative rule comes from using the largest possible Bernoulli spread, which occurs at <em>p = 0.5</em>.</p>

  <h4>Worked Example: A Penalty Taker</h4>

  <p>Suppose a football player scores a penalty with probability 0.75.</p>

  <div class="callout example">
    <p>Let success mean "scores". Then:</p>
    <ul>
      <li><em>p = 0.75</em></li>
      <li><em>1 − p = 0.25</em></li>
    </ul>

    <div class="fsaeq">
    \[
    \mu=p=0.75
    \]
    </div>

    <div class="fsaeq">
    \[
    \sigma^2=p(1-p)=0.75(0.25)=0.1875
    \]
    </div>

    <div class="fsaeq">
    \[
    \sigma=\sqrt{0.1875}\approx0.433
    \]
    </div>
  </div>

  <p>If you move <em>p</em> gradually from 0 towards 1, the variance curve rises to its peak at 0.5 and then falls symmetrically. The symmetry occurs because swapping the labels "success" and "failure" replaces <em>p</em> by <em>1 − p</em>, but the expression <em>p(1 − p)</em> stays unchanged.</p>

  <h4>An Intuition: The Light Switch Model</h4>

  <p>A Bernoulli trial behaves like a light switch that can be only ON or OFF. Each attempt has a fixed chance of being ON.</p>

  <p>This picture is useful because many later probability models are built by repeating the same two-outcome trial.</p>

  <div class="callout warning">
    <p><strong>Where the analogy breaks down:</strong> real systems often change over time. A student's chance of answering correctly may improve with practice. A machine may wear out. Weather patterns may persist from one day to the next. When the probability changes or observations influence each other, the simple Bernoulli model becomes less appropriate.</p>
  </div>

  <h4>Where Bernoulli Trials Appear</h4>

  <ul>
    <li><strong>Health:</strong> each vaccinated person is infected (1) or not infected (0).</li>
    <li><strong>Quality control:</strong> each phone leaving a production line is defective (1) or acceptable (0).</li>
    <li><strong>Web analytics:</strong> each visitor clicks an advertisement (1) or does not click (0).</li>
  </ul>

  <p>In every case, the observed proportion is simply the average of many 0/1 observations.</p>

  <h4>Building the Idea in a Hong Kong Insurance Setting</h4>

  <p>Consider a Hong Kong insurer. Historical records show that 70% of customers remain below their annual policy excess during the year.</p>

  <p>Define success as "stays below the annual excess". Then:</p>

  <div class="fsaeq">
  \[
  p=0.7,\qquad q=1-p=0.3
  \]
  </div>

  <p>The choice of label is arbitrary. If we instead call "exceeds the excess" a success, the mathematics is unchanged and the probabilities simply swap places.</p>

  <p>Suppose ten customers produce the sequence</p>

  <p><strong>1 1 1 0 1 0 0 1 1 0</strong></p>

  <p>The sample proportion of successes is the mean of these ten Bernoulli values.</p>

  <div class="fsaeq">
  \[
  \hat p=\frac{1+1+1+0+1+0+0+1+1+0}{10}
  =\frac{6}{10}
  =0.6
  \]
  </div>

  <p>This is why proportions can be analysed using the same tools that we use for averages.</p>

  <div class="callout extension">
    <p><strong>Extension — Waiting for the first success: the geometric distribution.</strong> Prerequisite: Bernoulli trials and the mean and variance formulas from this subtopic. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

    <p>Instead of asking whether one customer stays below the excess, we can ask how many customers must be checked before the first success appears. That question leads to the <strong>geometric distribution</strong>.</p>

    <p>For independent and identically distributed (iid) Bernoulli trials, the probability that the first success occurs on trial <em>n</em> is:</p>

    <div class="fsaeq">
    \[
    P(\text{first success on trial }n)
    =(1-p)^{n-1}p
    \]
    </div>

    <p>The geometric distribution has:</p>

    <div class="fsaeq">
    \[
    \mu=\frac{1}{p}
    \]
    </div>

    <div class="fsaeq">
    \[
    \sigma^2=\frac{1-p}{p^2}
    \]
    </div>

    <div class="fsaeq">
    \[
    \sigma=\sqrt{\frac{1-p}{p^2}}
    \]
    </div>

    <div class="callout note">
      <p><strong>Say it:</strong> if success becomes more likely, the expected waiting time becomes shorter.</p>
    </div>

    <p>For example:</p>

    <div class="fsaeq">
    \[
    p=0.8
    \quad\Rightarrow\quad
    \mu=\frac{1}{0.8}=1.25
    \]
    </div>

    <div class="fsaeq">
    \[
    p=0.1
    \quad\Rightarrow\quad
    \mu=\frac{1}{0.1}=10
    \]
    </div>

    <p>With a high success probability, the first success usually arrives quickly. With a low success probability, the wait is much longer.</p>

      <h4>Example: First Success Within Three Customers</h4>

    <p>Using <em>p = 0.7</em>, the events "first success on trial 1", "first success on trial 2" and "first success on trial 3" cannot occur simultaneously. Their probabilities therefore add.</p>

    <div class="fsaeq">
    \[
    0.7+0.21+0.063=0.973
    \]
    </div>

    <p>So the probability of obtaining the first success within three customers is 0.973.</p>

      <h4>Example: Drivers Below the Annual Excess</h4>

    <p>Suppose 88% of drivers remain below the annual excess.</p>

    <div class="fsaeq">
    \[
    \mu=\frac{1}{0.88}\approx1.14
    \]
    </div>

    <div class="fsaeq">
    \[
    \sigma=\sqrt{\frac{0.12}{0.88^2}}
    \approx0.39
    \]
    </div>

    <p>On average, the first success appears after only about 1.14 files. The small standard deviation shows that the waiting time is usually very short.</p>

      <h4>R: Checking the Geometric Results</h4>

<pre class="r-code">within3 <- 0.7 + 0.21 + 0.063

mean_wait_driver <- 1 / 0.88
sd_wait_driver <- sqrt(0.12 / 0.88^2)

mean_wait_08 <- 1 / 0.8
mean_wait_01 <- 1 / 0.1

cat(sprintf("P(first success within 3) = %.3f\n", within3))
cat(sprintf("Mean wait (p=0.88) = %.2f\n", mean_wait_driver))
cat(sprintf("SD wait (p=0.88) = %.2f\n", sd_wait_driver))
cat(sprintf("Mean wait (p=0.8) = %.2f\n", mean_wait_08))
cat(sprintf("Mean wait (p=0.1) = %.2f\n", mean_wait_01))</pre>

<pre class="r-output">P(first success within 3) = 0.973
Mean wait (p=0.88) = 1.14
SD wait (p=0.88) = 0.39
Mean wait (p=0.8) = 1.25
Mean wait (p=0.1) = 10.00</pre>

    <div class="workbench">
        <h4>WebR Workbench Task</h4>
      <p>Run the code above and verify each reported value.</p>
      <ol>
        <li>Replace 0.88 by 0.95 and observe how the geometric mean waiting time changes.</li>
        <li>Explain why increasing <em>p</em> decreases both the mean waiting time and its standard deviation.</li>
      </ol>
    </div>

      <h4>Python Counterpart</h4>

<pre><code>import math

within3 = 0.7 + 0.21 + 0.063

mean_wait_driver = 1 / 0.88
sd_wait_driver = math.sqrt(0.12 / (0.88 ** 2))

mean_wait_08 = 1 / 0.8
mean_wait_01 = 1 / 0.1

print(f"P(first success within 3) = {within3:.3f}")
print(f"Mean wait (p=0.88) = {mean_wait_driver:.2f}")
print(f"SD wait (p=0.88) = {sd_wait_driver:.2f}")
print(f"Mean wait (p=0.8) = {mean_wait_08:.2f}")
print(f"Mean wait (p=0.1) = {mean_wait_01:.2f}")</code></pre>

<pre class="r-output">P(first success within 3) = 0.973
Mean wait (p=0.88) = 1.14
SD wait (p=0.88) = 0.39
Mean wait (p=0.8) = 1.25
Mean wait (p=0.1) = 10.00</pre>

      <h4>Excel Counterpart</h4>

    <p>Use the following formulas:</p>

    <ul>
      <li><code>=0.7+0.21+0.063</code> → 0.973</li>
      <li><code>=1/0.88</code> → 1.136364 (≈ 1.14)</li>
      <li><code>=SQRT(0.12/(0.88^2))</code> → 0.393648 (≈ 0.39)</li>
      <li><code>=1/0.8</code> → 1.25</li>
      <li><code>=1/0.1</code> → 10</li>
    </ul>

    <p>These two practice items belong to this box; the subtopic's core practice items are Practice 1 and 2 in the practice section below.</p>

    <div class="practice">
      <h4>Practice 3</h4>
      <p>A factory tests transistors one at a time. If the probability that a transistor is faulty is <em>p</em>, explain how the waiting time until the first faulty transistor can be modelled.</p>

      <div class="answers">
        <p>The waiting time follows a geometric distribution with success probability <em>p</em>. The probability of waiting exactly <em>n</em> tests is <em>(1-p)<sup>n-1</sup>p</em>.</p>
      </div>

      <h4>Practice 4</h4>
      <p>Without calculating first, predict what happens to the geometric mean waiting time and standard deviation when <em>p</em> increases.</p>

      <div class="answers">
        <p>Both decrease. Since <em>μ = 1/p</em> and <em>σ = √((1-p)/p²)</em>, larger success probabilities lead to shorter and less variable waits.</p>
      </div>
    </div>
  </div>

  <h4>R: Checking the Bernoulli Results</h4>

<pre class="r-code">p <- seq(0, 1, by = 0.01)
var_curve <- p * (1 - p)

max_var <- max(var_curve)
p_at_max <- p[which.max(var_curve)]
sd_at_max <- sqrt(max_var)

cat(sprintf("Maximum variance = %.2f\n", max_var))
cat(sprintf("Occurs at p = %.1f\n", p_at_max))
cat(sprintf("SD at p = 0.5 = %.1f\n", sd_at_max))</pre>

<pre class="r-output">Maximum variance = 0.25
Occurs at p = 0.5
SD at p = 0.5 = 0.5</pre>

  <div class="workbench">
    <h4>WebR Workbench Task</h4>
    <p>Run the code above and verify each reported value.</p>
    <ol>
      <li>Confirm that the Bernoulli variance reaches 0.25 at <em>p = 0.5</em>.</li>
    </ol>
  </div>

  <h4>Python Counterpart</h4>

<pre><code>import math

max_var = 0.5 * (1 - 0.5)
sd_at_max = math.sqrt(max_var)

print(f"Maximum variance = {max_var:.2f}")
print(f"Occurs at p = {0.5:.1f}")
print(f"SD at p = 0.5 = {sd_at_max:.1f}")</code></pre>

<pre class="r-output">Maximum variance = 0.25
Occurs at p = 0.5
SD at p = 0.5 = 0.5</pre>

  <h4>Excel Counterpart</h4>

  <p>Use the following formulas:</p>

  <ul>
    <li><code>=0.5*(1-0.5)</code> → 0.25</li>
    <li><code>=SQRT(0.25)</code> → 0.5</li>
  </ul>

  <h4>Try It Yourself</h4>

  <p>Before the practice items, try the interactive on the page. It shows a binomial distribution for <em>n</em> = 10 trials with <em>p</em> = 0.25 and <em>k</em> = 5, displaying P(X ≥ 5) = 0.0781, a mean of 2.50 and an SD of 1.37, with the Excel formula =1-BINOM.DIST(4,10,0.25,TRUE). Treat these numbers as a preview: they are what the interactive displays, and the next subtopics derive them — the tail probability in 6.2.3, the mean and SD in 6.2.4. Change one control at a time and predict the direction of change before you run it.</p>

  <div class="practice">
    <h4>Try 1</h4>
    <p>At which value of <em>p</em> is the variance of a Bernoulli variable largest?</p>

    <div class="answers">
      <p><strong>Answer:</strong> <em>p = 0.5</em>. The variance equals <em>p(1-p)</em> and reaches its maximum value of 0.25 at 0.5.</p>
    </div>

    <h4>Quick Check Q1</h4>
    <p>The mean of a Bernoulli(<em>p</em>) variable is:</p>
    <ul>
      <li>p</li>
      <li>1</li>
      <li>p(1 − p)</li>
      <li>0.5</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> <em>p</em>.</p>
    </div>

    <h4>Practice 1</h4>
    <p>Use the expected-value formula from Topic 6.1 to derive <em>μ = p</em> for a Bernoulli variable.</p>

    <div class="answers">
      <div class="fsaeq">
      \[
      E[X]
      =1(p)+0(1-p)
      =p
      \]
      </div>
    </div>

    <h4>Practice 2</h4>
    <p>Use the variance formula from Topic 6.1 to derive the Bernoulli standard deviation. Where does the factor <em>1-p</em> enter?</p>

    <div class="answers">
      <div class="fsaeq">
      \[
      E[X^2]=1^2(p)+0^2(1-p)=p
      \]
      </div>

      <div class="fsaeq">
      \[
      \operatorname{Var}(X)
      =E[X^2]-\mu^2
      =p-p^2
      =p(1-p)
      \]
      </div>

      <div class="fsaeq">
      \[
      \sigma=\sqrt{p(1-p)}
      \]
      </div>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>
    <ul>
      <li>A Bernoulli variable records a single yes/no outcome using 1 and 0.</li>
      <li>The mean is <em>p</em> and the variance is <em>p(1-p)</em>.</li>
      <li>The largest possible variance is 0.25 at <em>p = 0.5</em>.</li>
      <li>A sample proportion is the average of many Bernoulli observations.</li>
      <li>Repeating the trial a fixed number of times leads to binomial counts — the subject of the rest of this topic. Waiting for the first success is a different question, taken up in the Extension box above.</li>
    </ul>
    <p>This idea returns in <strong>6.2.4 Mean and variance</strong> and in <strong>2.6.2 Approximate 95% margin of error</strong>.</p>
    <p>The binomial model requires a fixed number of trials. In Topic 6.3 we will move to counts that do not have a fixed <em>n</em>, leading to the Poisson distribution and its connection with the binomial model.</p>
  </div>

<h3>6.2.2 Conditions</h3>

  <p>In 6.2.1, the core asked about a single yes/no trial, and its Extension box asked a different question: <em>how long do we wait for the first success?</em> Now the question changes: if we repeat a Bernoulli trial a fixed number of times, <em>how many successes do we get?</em> Before we can use a binomial model, we must check whether the situation satisfies four conditions.</p>

  <div class="callout definition">
    <h4>The BINS Checklist</h4>
    <p>Let X be the number of successes observed. We model X as <strong>Binomial(n, p)</strong> only when all four conditions below hold:</p>
    <ul>
      <li><strong>B</strong> = Binary outcomes: each trial is either a success or a failure.</li>
      <li><strong>I</strong> = Independent trials: one trial does not affect another.</li>
      <li><strong>N</strong> = Number of trials fixed: n is decided before the experiment begins.</li>
      <li><strong>S</strong> = Same probability: the probability of success, p, stays constant from trial to trial.</li>
    </ul>
  </div>

  <p>The checklist matters because binomial probabilities rely on all four assumptions at the same time. If even one condition fails, the binomial model may no longer describe the situation accurately.</p>

  <div class="callout note">
    <h4>Why Some Common Examples Fail</h4>
    <p><strong>Aces in five cards drawn without replacement</strong> do not satisfy the independence condition. Once a card has been removed, the composition of the deck changes. The probability of drawing an ace on the next draw changes as well, so the same-p condition also fails.</p>

    <p><strong>Rainy days in a week</strong> often fail independence because weather tends to arrive in spells. A rainy day today makes a rainy day tomorrow more likely. The probability of rain also changes across seasons, so the same-p condition is difficult to justify.</p>

    <p>There is one important practical exception. When sampling without replacement from a very large population, removing a small number of observations barely changes the success probability. If the sample size is less than about 10% of the population, the binomial model is usually a reasonable approximation. This is called the <strong>10% rule</strong>.</p>
  </div>

  <h4>Worked Example: Checking Four Situations</h4>

  <p>Before calculating any probability, check the conditions.</p>

  <table>
    <thead>
      <tr>
        <th>Situation</th>
        <th>B</th>
        <th>I</th>
        <th>N</th>
        <th>S</th>
        <th>Binomial?</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Heads in 10 fair coin tosses</td>
        <td>✔</td>
        <td>✔</td>
        <td>✔</td>
        <td>✔ (p = 0.5)</td>
        <td>Yes</td>
      </tr>
      <tr>
        <td>Aces in 5 cards without replacement</td>
        <td>✔</td>
        <td>✘</td>
        <td>✔</td>
        <td>✘</td>
        <td>No</td>
      </tr>
      <tr>
        <td>Rainy days in a week</td>
        <td>✔</td>
        <td>✘</td>
        <td>✔</td>
        <td>✘ (seasonal effects)</td>
        <td>Probably not</td>
      </tr>
      <tr>
        <td>Tosses until the first head</td>
        <td>✔</td>
        <td>✔</td>
        <td>✘</td>
        <td>✔</td>
        <td>No (geometric)</td>
      </tr>
    </tbody>
  </table>

  <p>Heads in 10 fair coin tosses passes every check, so the number of heads follows a Binomial(10, 0.5) model.</p>

  <p><strong>Think about it:</strong> which BINS condition do you think fails most often in real datasets? Independence is usually the hardest condition to justify because observations are often linked through time, location, behaviour or shared environments.</p>

  <div class="callout analogy">
    <h4>An Airport-Security Analogy</h4>
    <p>Imagine BINS as a four-item airport security check. A situation must pass every check before it can board the “binomial flight”. Failing a single check is enough to stop it.</p>

    <p>Like real airport screening, however, some minor issues are tolerated. Sampling 1% of a very large population without replacement technically breaks independence, but the effect is often negligible. The important point is to make that judgement deliberately rather than assuming everything is fine automatically.</p>
  </div>

  <h4>Where You Meet Binomial Conditions</h4>

  <ul>
    <li><strong>Fits:</strong> guessing answers on 10 multiple-choice questions with 4 options each. If every guess is random, the count of correct answers is Binomial(10, 0.25).</li>
    <li><strong>Fails I:</strong> rainy days next week.</li>
    <li><strong>Fails S:</strong> free throws taken by a player who becomes tired during a game, causing p to change.</li>
    <li><strong>Fails N:</strong> the number of driving-test attempts needed before a pass. The number of trials is not fixed beforehand, so this is a waiting-time problem rather than a binomial one.</li>
  </ul>

  <h4>Keep Geometric and Binomial Separate</h4>

  <p>The geometric and binomial distributions are built from the same Bernoulli-trial idea, but they answer different questions.</p>

  <ul>
    <li><strong>Geometric:</strong> counts trials up to and including the first success. The outcome is a waiting time.</li>
    <li><strong>Binomial:</strong> counts successes in a fixed number of trials. The outcome is an integer between 0 and n.</li>
  </ul>

  <p>A useful first question is therefore: <em>am I counting how long it takes, or how many successes occur?</em></p>

  <h4>Setup for the Next Subtopic</h4>

  <p>Suppose four named policyholders each have probability 0.3 of exceeding their annual insurance excess during a year, and the outcomes are independent.</p>

  <p>What is the probability that <strong>exactly one</strong> of the four exceeds the excess?</p>

  <p>The names matter. One specific customer exceeding the excess is different from another specific customer exceeding it. In 6.2.3 we will see how binomial probabilities count all such arrangements efficiently.</p>

  <p>Here is a second setup. Imagine rolling 20 dice. Each die has a skull on one face and blank symbols on the other five faces.</p>

  <ul>
    <li>n = 20</li>
    <li>p = 1/6 ≈ 0.167</li>
    <li>X = number of skulls</li>
    <li>Target probability: P(X = 4)</li>
  </ul>

  <p>The bar at 4 skulls has height about 0.20, or 0.2022 to four decimal places — the R code below confirms it, and the next subtopic derives it from the binomial formula.</p>

  <p>The shape of a binomial distribution changes with n and p. With 20 fair coins (p = 0.5), the distribution is centred and symmetric. With 100 fair coins, the distribution covers a wider range of counts, although the proportion of heads becomes more stable.</p>

  <p><strong>Check yourself:</strong> a smoker faces roughly a 0.3 lifetime chance of a severe lung condition. If you consider four friends who smoke, do the binomial conditions appear reasonable? Keep this question in mind. We return to it in 6.2.3.</p>

  <h4>R Verification: Checking Binomial Situations</h4>

  <p>The BINS checklist is conceptual, but we can verify the numerical examples that satisfy the conditions.</p>

  <pre class="r-code"># Heads in 10 fair tosses
n1 <- 10
p1 <- 0.5

# Probability of exactly 5 heads
prob_5_heads <- dbinom(5, size = n1, prob = p1)

# Dice with skull on one face
n2 <- 20
p2 <- 1/6

# Probability of exactly 4 skulls
prob_4_skulls <- dbinom(4, size = n2, prob = p2)

cat(sprintf("P(X = 5) for Bin(10, 0.5) = %.4f\n", prob_5_heads))
cat(sprintf("P(X = 4) for Bin(20, 1/6) = %.4f\n", prob_4_skulls))</pre>

  <pre class="r-output">P(X = 5) for Bin(10, 0.5) = 0.2461
P(X = 4) for Bin(20, 1/6) = 0.2022</pre>

  <h4>Python Counterpart</h4>

  <pre><code>from math import comb

p1 = comb(10, 5) * (0.5 ** 5) * (0.5 ** 5)

p2 = comb(20, 4) * ((1/6) ** 4) * ((5/6) ** 16)

print(f"P(X = 5) for Bin(10, 0.5) = {p1:.4f}")
print(f"P(X = 4) for Bin(20, 1/6) = {p2:.4f}")</code></pre>

  <pre class="r-output">P(X = 5) for Bin(10, 0.5) = 0.2461
P(X = 4) for Bin(20, 1/6) = 0.2022</pre>

  <h4>Excel Counterpart</h4>

  <p>Use the following formulas:</p>

  <ul>
    <li><code>=BINOM.DIST(5,10,0.5,FALSE)</code> → 0.2461</li>
    <li><code>=BINOM.DIST(4,20,1/6,FALSE)</code> → 0.2022</li>
  </ul>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <p>Run the R code above. Then answer the following questions.</p>

    <ol>
      <li>Why is Binomial(10, 0.5) appropriate for the coin-toss example?</li>
      <li>Which BINS condition would fail if the coin were changed after every toss?</li>
      <li>Confirm numerically that P(X = 4) ≈ 0.2022 for the skull-dice example.</li>
      <li>Explain why the probability can be computed with a binomial model even though a skull is an undesirable outcome.</li>
    </ol>

    <p>Use Copilot to explain each answer, but verify every statement against the BINS checklist yourself.</p>
  </div>

  <div class="practice">
    <h4>Try It: Sorting Situations</h4>

    <p>Classify each situation.</p>

    <ul>
      <li>Heads in 20 fair coin tosses</li>
      <li>Aces in a 5-card hand</li>
      <li>Correct guesses on 10 four-option MCQs</li>
      <li>Rainy days next week</li>
      <li>Tosses until the first head</li>
      <li>Yes answers from 1,000 randomly sampled Hong Kong adults</li>
    </ul>

    <div class="answers">
      <ul>
        <li>Heads in 20 fair coin tosses → Binomial</li>
        <li>Aces in a 5-card hand → Not Binomial</li>
        <li>Correct guesses on 10 four-option MCQs → Binomial</li>
        <li>Rainy days next week → Not Binomial</li>
        <li>Tosses until the first head → Not Binomial (geometric)</li>
        <li>Yes answers from 1,000 randomly sampled Hong Kong adults → Approximately Binomial if the 10% rule is reasonable</li>
      </ul>
    </div>

    <h4>Try 1</h4>

    <p>Which BINS condition fails for the number of red cards in 5 draws without replacement from a 52-card deck?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Independence and same p. Removing a card changes the composition of the deck, so later draws are dependent and the probability of success changes.</p>
    </div>

    <h4>Quick Check Q1</h4>

    <p>Which of the following is <strong>not</strong> a binomial condition?</p>

    <ul>
      <li>Normal shape</li>
      <li>Fixed n</li>
      <li>Constant p</li>
      <li>Independent trials</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Normal shape.</p>
    </div>

    <h4>Practise: From Basic to Applied</h4>

    <ol>
      <li>A four-sided spinning top is spun 3 times. Let success mean landing on one specified side, so p = 1/4. Check whether the BINS conditions hold before calculating anything.</li>

      <li>A study investigates fear of spiders among campers sleeping in tents. Would random assignment help a counsellor who wants comparable groups?</li>
    </ol>

    <div class="answers">
      <ol>
        <li>Yes. Outcomes are binary, spins can reasonably be treated as independent, n = 3 is fixed, and p = 1/4 remains constant. A binomial model is appropriate.</li>

        <li>Yes. Random assignment helps create groups that are comparable on average, reducing systematic differences between groups and supporting the independence assumptions needed for later analysis.</li>
      </ol>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>

    <ul>
      <li>Remember BINS: Binary outcomes, Independent trials, fixed Number of trials, Same p.</li>
      <li>Check the conditions before calculating probabilities.</li>
      <li>Sampling without replacement can often be approximated by a binomial model when the sample is less than about 10% of the population.</li>
      <li>The geometric model asks “how long until the first success?”; the binomial model asks “how many successes occur?”</li>
      <li>The next subtopic turns these conditions into actual binomial probability calculations.</li>
    </ul>

    <p>This checklist returns later when we discuss overdispersion in 6.3.3 and when we examine the strengths and weaknesses of the Wald interval in 7.8.1.</p>
  </div>

<h3>6.2.3 Probabilities</h3>

  <p>With the BINS conditions from the previous subtopic satisfied, a single formula can answer questions about exactly <em>k</em> successes, at most <em>k</em> successes, or at least <em>k</em> successes in a binomial setting.</p>

  <div class="callout definition">
    <h4>The Key Idea</h4>
    <p>A binomial probability has two ingredients:</p>
    <ul>
      <li>How many different arrangements produce the required number of successes.</li>
      <li>The probability of any one such arrangement.</li>
    </ul>
    <p>Together they give the probability of exactly <em>k</em> successes.</p>
  </div>

  <p>Questions involving “at most” are cumulative probabilities. Questions involving “at least” can often be answered more efficiently by calculating the opposite event and subtracting from 1.</p>

  <div class="callout note">
    <h4>Software Shortcuts</h4>
    <ul>
      <li><code>=BINOM.DIST(k,n,p,FALSE)</code> gives P(X = k).</li>
      <li><code>=BINOM.DIST(k,n,p,TRUE)</code> gives P(X ≤ k).</li>
    </ul>
  </div>

  <h4>The Binomial Formula</h4>

  <p>The probability of exactly <em>k</em> successes in <em>n</em> independent trials is:</p>

  <div class="fsaeq">
    \[
    P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}
    \]
  </div>

  <p><strong>Say it:</strong> “n choose k, multiplied by p to the power k, multiplied by one minus p to the power n minus k.”</p>

  <p>The combination term counts the possible arrangements of the successes.</p>

  <div class="fsaeq">
    \[
    \binom{n}{k}
    =
    \frac{n!}{k!(n-k)!}
    \]
  </div>

  <div class="fsaeq">
    \[
    n!=n\times(n-1)\times\cdots\times2\times1,
    \qquad
    0!=1
    \]
  </div>

  <p><strong>Say it:</strong> “n choose k”. You may also see the notation nCk or C(n,k).</p>

  <p>A useful check is:</p>

  <div class="fsaeq">
    \[
    \binom{4}{3}
    =
    \frac{4!}{3!\,1!}
    =
    \frac{24}{6}
    =
    4
    \]
  </div>

  <p>This matches the four possible positions for a single failure among four trials.</p>

  <p>Special cases are:</p>

  <div class="fsaeq">
    \[
    \binom{n}{0}
    =
    \binom{n}{n}
    =
    1
    \]
  </div>

  <div class="fsaeq">
    \[
    \binom{n}{1}
    =
    \binom{n}{n-1}
    =
    n
    \]
  </div>

  <p>The same distribution also has summary measures — a mean, a variance and a standard deviation — whose derivation and interpretation are the focus of the next subtopic.</p>

  <h4>Worked Example: Guessing 10 Multiple-Choice Questions</h4>

  <p>Suppose 10 four-option MCQs are answered by random guessing.</p>

  <ul>
    <li>n = 10</li>
    <li>p = 0.25</li>
    <li>X = number correct</li>
  </ul>

  <p>As p changes, the shape of the binomial distribution changes.</p>

  <ul>
    <li>At p = 0.5, the distribution is symmetric.</li>
    <li>For small p, the distribution is right-skewed with a long tail towards larger counts.</li>
    <li>For large p, the distribution is left-skewed, mirroring the small-p case.</li>
  </ul>

  <p>For Binomial(10, 0.25), the mean is 2.5 and the SD is approximately 1.37.</p>

  <div class="callout analogy">
    <h4>A Maze Analogy</h4>
    <p>The binomial formula can be viewed as “how many routes are possible, multiplied by how likely each route is”. If every route with the same number of successes has identical probability, the shortcut works.</p>

    <p>The analogy breaks down when probabilities differ between routes. If p changes from trial to trial, or if trials affect one another, each route must be evaluated separately.</p>
  </div>

  <h4>Where You Meet Binomial Probabilities</h4>

  <ul>
    <li><strong>Quality control:</strong> finding the probability of more than 2 defective items in a batch of 50 when the defect rate is 2%.</li>
    <li><strong>Polling:</strong> finding the probability that at least 30 of 50 voters support a policy when population support is 50%.</li>
  </ul>

  <h4>Why the Formula Works</h4>

  <p>The four-policyholder example from the previous subtopic had two pieces: the number of qualifying arrangements and the probability of any one arrangement.</p>

  <p>For one specific arrangement containing k successes and n − k failures, independence gives a probability of p<sup>k</sup>(1 − p)<sup>n−k</sup>.</p>

  <p>The number of possible arrangements is counted by n choose k. Combining the two pieces produces the binomial formula.</p>

  <h4>Worked Example: 5 of 8 Policyholders Remain Below an Annual Insurance Excess</h4>

  <p>First check the model:</p>

  <ul>
    <li>n = 8 is fixed.</li>
    <li>Each outcome is success or failure.</li>
    <li>The sample is treated as independent.</li>
    <li>p = 0.7 remains constant.</li>
  </ul>

  <p>Only after checking the model should you identify n, p and k, calculate the probability, and interpret the result.</p>

  <p>For this example:</p>

  <p><strong>P(X = 5) = 0.2541</strong>.</p>

  <p>The same answer should be obtained from the formula, R, Python and Excel.</p>

  <h4>Seven Friends Who Smoke</h4>

  <p>Suppose a severe lung condition has probability p = 0.3 and seven smokers are treated as a random sample.</p>

  <p>The expected number affected is:</p>

  <p><strong>E(X) = np = 7 × 0.3 = 2.1</strong>.</p>

  <p>A useful check is to calculate P(X ≤ 2), which equals 0.6471.</p>

  <p>Remember that independence is only an approximation because friends may share environments and behaviours.</p>

  <h4>Returning to the Skull-Dice Example</h4>

  <p>For 20 dice with a skull on one face and blank symbols on the other five faces:</p>

  <ul>
    <li>n = 20</li>
    <li>p = 1/6</li>
    <li>P(X = 4) = 0.2022</li>
  </ul>

  <p>This matches the bar height seen in the distribution from the previous subtopic.</p>

  <h4>R Verification</h4>

  <pre class="r-code"># MCQ example
n <- 10
p <- 0.25

mean_mcq <- n * p
sd_mcq <- sqrt(n * p * (1 - p))
p_ge_5 <- 1 - pbinom(4, size = n, prob = p)

# Skull dice
p_skulls <- dbinom(4, size = 20, prob = 1/6)

# Insurance example
p_5_of_8 <- dbinom(5, size = 8, prob = 0.7)

# Seven smokers
expected_smokers <- 7 * 0.3
p_at_most_2 <- pbinom(2, size = 7, prob = 0.3)

# nCk checks
choose_43 <- choose(4,3)

cat(sprintf("MCQ mean = %.2f\n", mean_mcq))
cat(sprintf("MCQ SD = %.2f\n", sd_mcq))
cat(sprintf("P(X >= 5) = %.4f\n", p_ge_5))
cat(sprintf("P(4 skulls) = %.4f\n", p_skulls))
cat(sprintf("P(X = 5 | n=8,p=0.7) = %.4f\n", p_5_of_8))
cat(sprintf("Expected smokers = %.1f\n", expected_smokers))
cat(sprintf("P(X <= 2) = %.4f\n", p_at_most_2))
cat(sprintf("choose(4,3) = %d\n", choose_43))
cat(sprintf("choose(10,0) = %d\n", choose(10,0)))
cat(sprintf("choose(10,10) = %d\n", choose(10,10)))
cat(sprintf("choose(10,1) = %d\n", choose(10,1)))</pre>

  <pre class="r-output">MCQ mean = 2.50
MCQ SD = 1.37
P(X >= 5) = 0.0781
P(4 skulls) = 0.2022
P(X = 5 | n=8,p=0.7) = 0.2541
Expected smokers = 2.1
P(X <= 2) = 0.6471
choose(4,3) = 4
choose(10,0) = 1
choose(10,10) = 1
choose(10,1) = 10</pre>

  <h4>Python Counterpart</h4>

  <pre><code>from math import comb, sqrt
from scipy.stats import binom

mean_mcq = 10 * 0.25
sd_mcq = sqrt(10 * 0.25 * 0.75)
p_ge_5 = 1 - binom.cdf(4, 10, 0.25)

p_skulls = binom.pmf(4, 20, 1/6)
p_5_of_8 = binom.pmf(5, 8, 0.7)

expected_smokers = 7 * 0.3
p_at_most_2 = binom.cdf(2, 7, 0.3)

print(f"MCQ mean = {mean_mcq:.2f}")
print(f"MCQ SD = {sd_mcq:.2f}")
print(f"P(X >= 5) = {p_ge_5:.4f}")
print(f"P(4 skulls) = {p_skulls:.4f}")
print(f"P(X = 5 | n=8,p=0.7) = {p_5_of_8:.4f}")
print(f"Expected smokers = {expected_smokers:.1f}")
print(f"P(X <= 2) = {p_at_most_2:.4f}")
print(f"choose(4,3) = {comb(4,3)}")
print(f"choose(10,0) = {comb(10,0)}")
print(f"choose(10,10) = {comb(10,10)}")
print(f"choose(10,1) = {comb(10,1)}")</code></pre>

  <pre class="r-output">MCQ mean = 2.50
MCQ SD = 1.37
P(X >= 5) = 0.0781
P(4 skulls) = 0.2022
P(X = 5 | n=8,p=0.7) = 0.2541
Expected smokers = 2.1
P(X <= 2) = 0.6471
choose(4,3) = 4
choose(10,0) = 1
choose(10,10) = 1
choose(10,1) = 10</pre>

  <h4>Excel Counterpart</h4>

  <ul>
    <li><code>=1-BINOM.DIST(4,10,0.25,TRUE)</code> → 0.0781</li>
    <li><code>=BINOM.DIST(4,20,1/6,FALSE)</code> → 0.2022</li>
    <li><code>=BINOM.DIST(5,8,0.7,FALSE)</code> → 0.2541</li>
    <li><code>=BINOM.DIST(2,7,0.3,TRUE)</code> → 0.6471</li>
  </ul>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <p>Run the R code and verify the following:</p>

    <ol>
      <li>Confirm that P(X ≥ 5) is calculated as 1 − P(X ≤ 4).</li>
      <li>Check that the skull-dice probability equals 0.2022.</li>
      <li>Verify that the expected number among seven smokers is 2.1.</li>
      <li>Use <code>sum(dbinom(0:10,10,0.25))</code> to confirm that the probabilities add to 1.</li>
    </ol>

    <p>Use Copilot to draft explanations, but verify every numerical result independently.</p>
  </div>

  <div class="practice">
    <h4>Ask AI</h4>

    <p><strong>Prompt:</strong></p>

    <p>"Draft Python code (scipy.stats.binom) that prints P(X = k) and P(X ≤ k) for k = 0..10 with n = 10, p = 0.25, and P(X ≥ 5). Add a comment with the matching Excel formula for each."</p>

    <div class="answers">
      <p><strong>Verification checks:</strong></p>
      <ul>
        <li>Is P(X ≥ 5) calculated as 1 − cdf(4), not 1 − cdf(5)?</li>
        <li>Do all P(X = k) values sum to 1?</li>
      </ul>
    </div>

    <h4>Try 1</h4>

    <p>n = 4, p = 0.5. Find P(X = 2).</p>

    <div class="answers">
      <p><strong>Answer:</strong> 0.375 — C(4,2)(0.5)²(0.5)² = 6 × 0.0625 = 0.375.</p>
    </div>

    <h4>Quick Check Q1</h4>

    <p>Which Excel formula gives P(X ≤ 4) when n = 10 and p = 0.25?</p>

    <div class="answers">
      <p><strong>Answer:</strong> <code>=BINOM.DIST(4,10,0.25,TRUE)</code></p>
    </div>

    <h4>Practise: From Basic to Applied</h4>

    <ol>
      <li>Calculate a binomial probability using the formula, then list all qualifying orders. The answers must agree.</li>
      <li>Explain where n! comes from using the idea of parking cars in a row.</li>
      <li>For a mixed set of binomial and geometric questions, decide which model applies before calculating.</li>
      <li>Three HK$1 bets on red: list the possible values of Y and use the binomial distribution to find their probabilities.</li>
    </ol>

    <div class="answers">
      <ol>
        <li>The formula and explicit listing count the same successful arrangements and must produce identical probabilities.</li>
        <li>n! counts the number of ways n distinct objects can be arranged in order.</li>
        <li>Geometric answers waiting-time questions; binomial answers fixed-number-of-trials questions.</li>
        <li>Y can be 0, 1, 2 or 3 — the number of the three bets that win. With p the chance of red on one bet, P(Y = k) = C(3,k) p<sup>k</sup>(1 − p)<sup>3−k</sup> for k = 0, 1, 2, 3.</li>
      </ol>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>

    <p>The binomial probability formula is:</p>

    <div class="fsaeq">
      \[
      \binom{n}{k}p^k(1-p)^{n-k}
      \]
    </div>

    <ul>
      <li>The combination term counts arrangements.</li>
      <li>The probability term prices one arrangement.</li>
      <li>For “at least” questions, the complement is often faster.</li>
      <li>Small p produces a long right tail; large p produces a long left tail.</li>
    </ul>

    <p>The next subtopic shifts attention from individual probabilities to the centre and spread of the distribution through its mean and variance. Later, binomial distributions reappear in 8.1.3 when null distributions are introduced.</p>
  </div>

<h3>6.2.4 Mean and Variance</h3>

  <p>The previous subtopic focused on individual binomial probabilities. In many practical situations, however, we first want to know what count is typical and how much variation around that typical value should be expected. The mean identifies the centre, while the standard deviation measures the amount of wobble around that centre.</p>

  <div class="callout definition">
    <h4>Key Formulas for a Binomial(n, p)</h4>

    <p>The mean, variance and standard deviation of a binomial count are:</p>

    <div class="fsaeq">
      \[
      \mu=np
      \]
    </div>

    <div class="fsaeq">
      \[
      \sigma^2=np(1-p)
      \]
    </div>

    <div class="fsaeq">
      \[
      \sigma=\sqrt{np(1-p)}
      \]
    </div>

    <p><strong>Say it:</strong> mean equals n times p; variance equals n times p times one minus p; standard deviation equals the square root of that variance.</p>

    <p>For the sample proportion X/n:</p>

    <div class="fsaeq">
      \[
      E\!\left(\frac{X}{n}\right)=p
      \]
    </div>

    <div class="fsaeq">
      \[
      SD\!\left(\frac{X}{n}\right)
      =
      \sqrt{\frac{p(1-p)}{n}}
      \]
    </div>

    <p><strong>Say it:</strong> the proportion is centred at p, and its standard deviation becomes smaller as n increases.</p>
  </div>

  <div class="callout note">
    <h4>Why These Formulas Make Sense</h4>

    <p>A binomial count is simply the sum of n independent Bernoulli variables. From Topic 6.1, means always add, and independent variances add.</p>

    <p>Each Bernoulli trial contributes:</p>

    <ul>
      <li>Mean = p</li>
      <li>Variance = p(1 − p)</li>
    </ul>

    <p>Adding n copies gives μ = np and σ² = np(1 − p).</p>

    <p>When we divide the count by n to form a proportion, the variability shrinks. The resulting SD of X/n is exactly the quantity that appeared inside the margin-of-error formulas from Week 2, now explained rather than merely quoted.</p>
  </div>

  <div class="callout note">
    <h4>A Rough Usual Range</h4>

    <p>A useful first approximation is:</p>

    <p><strong>usual range ≈ mean ± 2 SD</strong></p>

    <p>Values outside this range are unusual if the model is appropriate. They may occur by chance, but they can also suggest that the assumptions behind the model deserve another look.</p>
  </div>

  <h4>Worked Example: A Call Centre</h4>

  <p>Suppose a call centre takes 50 calls, and each one has a 0.8 chance of being resolved on the first attempt, independently of the rest.</p>

  <ul>
    <li>n = 50</li>
    <li>p = 0.8</li>
    <li>X = number resolved on the first attempt</li>
  </ul>

  <p>The mean number resolved is:</p>

  <div class="fsaeq">
    \[
    \mu=np=50\times0.8=40
    \]
  </div>

  <p>The standard deviation is:</p>

  <div class="fsaeq">
    \[
    \sigma=\sqrt{50\times0.8\times0.2}
    =
    \sqrt{8}
    \approx 2.83
    \]
  </div>

  <p>The usual range is approximately:</p>

  <div class="fsaeq">
    \[
    40 \pm 2(2.83)
    \]
  </div>

  <div class="fsaeq">
    \[
    40 \pm 5.66
    \approx
    34 \text{ to } 46
    \]
  </div>

  <p>A result of 32 successful resolutions lies below this range.</p>

  <p>The distance from the mean is:</p>

  <div class="fsaeq">
    \[
    \frac{40-32}{2.83}
    \approx 2.83
    \]
  </div>

  <p>So 32 is about 2.83 standard deviations below the mean, which is further than the two-standard-deviation boundary used in the usual-range rule.</p>

  <p>The exact binomial probability confirms that this is an unusual outcome:</p>

  <div class="fsaeq">
    \[
    P(X\le 32)=0.0063
    \]
  </div>

  <div class="callout analogy">
    <h4>Balance Point and Wobble</h4>

    <p>Think back to the see-saw interpretation from Topic 6.1. The mean np is the balancing point of the distribution. The standard deviation √(np(1−p)) measures how far the count typically wanders from that balance point.</p>

    <p>The picture is most useful when the distribution is reasonably symmetric. When p is very close to 0 or 1, the distribution is pushed against a boundary and one side of the mean ± 2 SD range may not even be possible.</p>
  </div>

  <h4>Where You Meet These Ideas</h4>

  <h5>Exams</h5>

  <p>If a student randomly guesses 10 multiple-choice questions with four options each, then:</p>

  <ul>
    <li>n = 10</li>
    <li>p = 0.25</li>
    <li>Mean = 2.5</li>
    <li>SD ≈ 1.37</li>
  </ul>

  <p>A score of 8 is approximately:</p>

  <div class="fsaeq">
    \[
    \frac{8-2.5}{1.369}
    \approx 4.02
    \]
  </div>

  <p>That is about four standard deviations above the mean, making it an extraordinarily unlikely outcome under pure guessing.</p>

  <h5>Public Health</h5>

  <p>Suppose 1,000 people each face a 3% risk.</p>

  <ul>
    <li>n = 1000</li>
    <li>p = 0.03</li>
  </ul>

  <div class="fsaeq">
    \[
    \mu=np=1000\times0.03=30
    \]
  </div>

  <div class="fsaeq">
    \[
    \sigma
    =
    \sqrt{1000\times0.03\times0.97}
    \approx 5.39
    \]
  </div>

  <p>Counts in the low twenties or high thirties are therefore ordinary fluctuations around the expected value of 30 rather than immediate evidence that the underlying risk has changed.</p>

  <h4>A Batch of 40 Insurance Files</h4>

  <p>Consider 40 policyholders and suppose the probability of remaining below an annual insurance excess is p = 0.7.</p>

  <div class="fsaeq">
    \[
    \mu=np=40\times0.7=28
    \]
  </div>

  <p>The expected number remaining below the excess is therefore 28.</p>

  <p>Nothing new has been memorised here. We are simply applying the rules for sums of independent variables from Topic 6.1 to n Bernoulli trials.</p>

  <h4>R Verification</h4>

  <pre class="r-code"># Call-centre example
n1 <- 50
p1 <- 0.8

mean1 <- n1 * p1
sd1 <- sqrt(n1 * p1 * (1 - p1))
lower1 <- mean1 - 2 * sd1
upper1 <- mean1 + 2 * sd1

z32 <- (mean1 - 32) / sd1

p_le_32 <- pbinom(32, size = n1, prob = p1)
p_ge_45 <- 1 - pbinom(44, size = n1, prob = p1)

# MCQ example
mean_mcq <- 10 * 0.25
sd_mcq <- sqrt(10 * 0.25 * 0.75)
z8 <- (8 - mean_mcq) / sd_mcq

# Public health example
mean_health <- 1000 * 0.03
sd_health <- sqrt(1000 * 0.03 * 0.97)

# Insurance example
mean_insurance <- 40 * 0.7

# Try 1
mean_try <- 400 * 0.5
sd_try <- sqrt(400 * 0.5 * 0.5)

prop_mean <- 0.5
prop_sd <- sqrt(0.5 * 0.5 / 400)

# Quick Check
sd_qc <- sqrt(100 * 0.5 * 0.5)

cat(sprintf("Call centre mean = %.0f\n", mean1))
cat(sprintf("Call centre SD = %.2f\n", sd1))
cat(sprintf("Usual range ≈ %.0f to %.0f\n", round(lower1), round(upper1)))
cat(sprintf("32 is %.2f SD below mean\n", z32))
cat(sprintf("P(X <= 32) = %.4f\n", p_le_32))
cat(sprintf("P(X >= 45) = %.3f\n", p_ge_45))
cat(sprintf("MCQ mean = %.2f\n", mean_mcq))
cat(sprintf("MCQ SD = %.2f\n", sd_mcq))
cat(sprintf("Score 8 is %.2f SD above mean\n", z8))
cat(sprintf("Public-health mean = %.0f\n", mean_health))
cat(sprintf("Public-health SD = %.1f\n", sd_health))
cat(sprintf("Insurance mean = %.0f\n", mean_insurance))
cat(sprintf("Try1 mean = %.0f\n", mean_try))
cat(sprintf("Try1 SD = %.0f\n", sd_try))
cat(sprintf("Try1 proportion mean = %.3f\n", prop_mean))
cat(sprintf("Try1 proportion SD = %.3f\n", prop_sd))
cat(sprintf("Quick Check SD = %.0f\n", sd_qc))</pre>

  <pre class="r-output">Call centre mean = 40
Call centre SD = 2.83
Usual range ≈ 34 to 46
32 is 2.83 SD below mean
P(X <= 32) = 0.0063
P(X >= 45) = 0.048
MCQ mean = 2.50
MCQ SD = 1.37
Score 8 is 4.02 SD above mean
Public-health mean = 30
Public-health SD = 5.4
Insurance mean = 28
Try1 mean = 200
Try1 SD = 10
Try1 proportion mean = 0.500
Try1 proportion SD = 0.025
Quick Check SD = 5</pre>

  <h4>Python Counterpart</h4>

  <pre><code>from math import sqrt
from scipy.stats import binom

mean1 = 50 * 0.8
sd1 = sqrt(50 * 0.8 * 0.2)

lower1 = mean1 - 2 * sd1
upper1 = mean1 + 2 * sd1

z32 = (mean1 - 32) / sd1
p_le_32 = binom.cdf(32, 50, 0.8)
p_ge_45 = 1 - binom.cdf(44, 50, 0.8)

mean_mcq = 10 * 0.25
sd_mcq = sqrt(10 * 0.25 * 0.75)
z8 = (8 - mean_mcq) / sd_mcq

mean_health = 1000 * 0.03
sd_health = sqrt(1000 * 0.03 * 0.97)

mean_insurance = 40 * 0.7

mean_try = 400 * 0.5
sd_try = sqrt(400 * 0.5 * 0.5)

prop_mean = 0.5
prop_sd = sqrt(0.5 * 0.5 / 400)

sd_qc = sqrt(100 * 0.5 * 0.5)

print(f"Call centre mean = {mean1:.0f}")
print(f"Call centre SD = {sd1:.2f}")
print(f"Usual range ≈ {round(lower1):.0f} to {round(upper1):.0f}")
print(f"32 is {z32:.2f} SD below mean")
print(f"P(X <= 32) = {p_le_32:.4f}")
print(f"P(X >= 45) = {p_ge_45:.3f}")
print(f"MCQ mean = {mean_mcq:.2f}")
print(f"MCQ SD = {sd_mcq:.2f}")
print(f"Score 8 is {z8:.2f} SD above mean")
print(f"Public-health mean = {mean_health:.0f}")
print(f"Public-health SD = {sd_health:.1f}")
print(f"Insurance mean = {mean_insurance:.0f}")
print(f"Try1 mean = {mean_try:.0f}")
print(f"Try1 SD = {sd_try:.0f}")
print(f"Try1 proportion mean = {prop_mean:.3f}")
print(f"Try1 proportion SD = {prop_sd:.3f}")
print(f"Quick Check SD = {sd_qc:.0f}")</code></pre>

  <pre class="r-output">Call centre mean = 40
Call centre SD = 2.83
Usual range ≈ 34 to 46
32 is 2.83 SD below mean
P(X <= 32) = 0.0063
P(X >= 45) = 0.048
MCQ mean = 2.50
MCQ SD = 1.37
Score 8 is 4.02 SD above mean
Public-health mean = 30
Public-health SD = 5.4
Insurance mean = 28
Try1 mean = 200
Try1 SD = 10
Try1 proportion mean = 0.500
Try1 proportion SD = 0.025
Quick Check SD = 5</pre>

  <h4>Excel Counterpart</h4>

  <ul>
    <li><code>=BINOM.DIST(32,50,0.8,TRUE)</code> → 0.0063</li>
    <li><code>=1-BINOM.DIST(44,50,0.8,TRUE)</code> → 0.048</li>
    <li><code>=50*0.8</code> → 40</li>
    <li><code>=SQRT(50*0.8*0.2)</code> → 2.83</li>
    <li><code>=1000*0.03</code> → 30</li>
    <li><code>=SQRT(1000*0.03*0.97)</code> → 5.39</li>
    <li><code>=40*0.7</code> → 28</li>
    <li><code>=400*0.5</code> → 200</li>
    <li><code>=SQRT(400*0.5*0.5)</code> → 10</li>
    <li><code>=SQRT(0.5*0.5/400)</code> → 0.025</li>
    <li><code>=SQRT(100*0.5*0.5)</code> → 5</li>
  </ul>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <ol>
      <li>Run the R code and verify the mean, SD and usual range for the call-centre example.</li>
      <li>Confirm that 32 is 2.83 SDs below the mean.</li>
      <li>Compare the rough usual-range judgement with the exact probability P(X ≤ 32) = 0.0063.</li>
      <li>Verify that the SD of the proportion for Binomial(400, 0.5) is 0.025.</li>
      <li>Explain how √(p(1−p)/n) connects to the margin-of-error ideas from Week 2.</li>
    </ol>

    <p>Use Copilot to draft explanations, but verify every numerical result independently.</p>
  </div>

  <h4>Try It Yourself</h4>

  <p>Before the practice items, return to the interactive previewed in 6.2.1 (n = 10, p = 0.25, k = 5). The mean 2.50 and SD 1.37 it displays are the values this subtopic has just derived, and the tail probability P(X ≥ 5) = 0.0781 was derived in 6.2.3. Change one control at a time and predict the direction of change before you run it.</p>

  <div class="practice">
    <h4>Practise: From Basic to Applied</h4>

    <p>For the call-centre model with n = 50 and p = 0.8, find the mean and SD first. Use the two-SD rule to decide whether 45 or more successful resolutions seems surprising. Then calculate the exact probability and compare the two conclusions.</p>

    <div class="answers">
      <ul>
        <li>Mean = 40.</li>
        <li>SD ≈ 2.83.</li>
        <li>45 is (45 − 40)/2.83 ≈ 1.77 SD above the mean.</li>
        <li>Since 1.77 &lt; 2, the usual-range rule suggests it is not especially surprising.</li>
        <li>P(X ≥ 45) = 0.048.</li>
        <li>The exact probability is small but not inconsistent with the rough two-SD judgement.</li>
      </ul>
    </div>

    <h4>Try 1</h4>

    <p>For Binomial(400, 0.5), find the mean and SD of X. Then find the mean and SD of X/n.</p>

    <div class="answers">
      <p><strong>Answer:</strong> Mean of X = 200; SD of X = 10; mean of X/n = 0.5; SD of X/n = 0.025.</p>
    </div>

    <h4>Quick Check Q1</h4>

    <p>What is the SD of a Binomial(100, 0.5)?</p>

    <ul>
      <li>0.5</li>
      <li>5</li>
      <li>25</li>
      <li>50</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> 5.</p>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>

    <p>A Binomial(n, p) count is built from n independent Bernoulli variables.</p>

    <div class="fsaeq">
      \[
      \mu=np
      \]
    </div>

    <div class="fsaeq">
      \[
      \sigma=\sqrt{np(1-p)}
      \]
    </div>

    <p>The corresponding proportion has standard deviation:</p>

    <div class="fsaeq">
      \[
      \sqrt{\frac{p(1-p)}{n}}
      \]
    </div>

    <p>As n grows, the proportion becomes more stable because its SD shrinks. A quick check of what is typical can often be made using mean ± 2 SD.</p>

    <p>This concludes Topic 6.2. The next topic, 6.3, moves to counts of events occurring in time or space, where there is no fixed number of trials n. These ideas return later in 6.5.3 (Normal approximation) and 7.8.1 (Wald interval and its failures).</p>
  </div>
</section>

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Reframed the US-style health-insurer deductible example as a Hong Kong insurer's annual policy excess while keeping all original probabilities and calculations (p = 0.7, q = 0.3, ten-trial sequence, p̂ = 0.6).
   - Retained the penalty-taker example because it was already location-neutral/Hong Kong-friendly.

2. **Equation boxes fixed**
   - Rebuilt equation content so that every `<div class="fsaeq">` contains mathematics only.
   - Included Bernoulli mean, variance and SD formulas.
   - Included geometric pmf, mean, variance and SD formulas.
   - Moved interpretations, iid explanation and verbal descriptions into prose/callout sections.

3. **R code / workbench added**
   - Added runnable R code computing:
     - Bernoulli variance maximum 0.25 at p = 0.5.
     - SD = 0.5 at p = 0.5.
     - Geometric probability within three trials: 0.973.
     - Driver example mean wait 1.14 and SD 0.39.
     - Mean waits 1.25 (p = 0.8) and 10.00 (p = 0.1).
   - Added matching R output block.
   - Added WebR workbench activity.
   - Added Python counterpart covering all R-computed values with output shown.
   - Added Excel counterpart covering all R-computed values.

4. **Readings dropped or left empty**
   - No DELETE-list readings existed for this subtopic.
   - Removed textbook-reading section from the lesson body as required.
   - Did not create a body reading list.
   - No credits section included because the requested output format is a lesson fragment only.

5. **Examples / figures / widgets kept**
   - Bernoulli definition and interpretation of “success”.
   - Variance-largest-at-p=0.5 teaching point.
   - Link between Bernoulli coding and sample proportions.
   - Penalty taker example (p = 0.75).
   - Light-switch analogy and its limitations.
   - Health, quality-control and web-click examples.
   - Insurance/excess example with p = 0.7 and ten-trial sequence giving p̂ = 0.6.
   - Geometric waiting-time introduction.
   - First success within three customers: 0.7 + 0.21 + 0.063 = 0.973.
   - Drivers example with p = 0.88.
   - Try 1 and Quick Check Q1 with answers.
   - Practice items on deriving μ, deriving σ, faulty-transistor waiting time, and effect of increasing p.
   - Cross-references to 6.2.4 and 2.6.2.
   - Binomial-preview interactive (n = 10, p = 0.25, k = 5, P(X ≥ 5) = 0.0781, mean 2.50, SD 1.37, Excel =1-BINOM.DIST(4,10,0.25,TRUE)) described in the 'Try it yourself' section, with its values labelled as displayed by the interactive and derived in 6.2.3/6.2.4, not computed here.

6. **Uncertainties**
   - The frozen source references interactive widgets and step-through micro-steps whose hidden content is not visible. Only the visible teaching points, numbers and prompts were preserved. No hidden widget answers or logic were reconstructed or invented.
   - The verified reading (OIS §4.3) was not named in the lesson body because body reading lists are disallowed by the packet rules.

1. **US contexts replaced and Hong Kong replacements**
   - Replaced the US-style “customer exceeds the deductible” wording with a Hong Kong insurance context using an annual insurance excess.
   - Retained all source numbers: four policyholders, p = 0.3.
   - Kept Hong Kong references already present in the source (1,000 randomly sampled Hong Kong adults).

2. **Equation boxes fixed**
   - Removed the folded “EQUATION BLACKBOARD” entirely.
   - No new mathematics was introduced because this subtopic is about model conditions rather than formulas.
   - All conditions, interpretations and checklists are presented as prose and callouts.

3. **R code / workbench added**
   - Added runnable R code computing:
     - P(X = 5) for Binomial(10, 0.5) = 0.2461.
     - P(X = 4) for Binomial(20, 1/6) = 0.2022.
   - Added matching verbatim output blocks.
   - Added a WebR workbench task.
   - Added Python counterpart covering all R-computed values with output shown.
   - Added Excel counterpart covering all R-computed values.

4. **Readings dropped or left empty**
   - No readings from the DELETE list because §10 specifies none.
   - No reading section in the lesson body. OIS §4.3 and LEV §5.2 are left for the topic-level credits section at assembly — they are not carried in this subtopic fragment (a per-subtopic credits block naming readings would duplicate the topic-level credits).

5. **Examples, figures and widgets kept**
   - BINS definition and full interpretation.
   - 10% rule.
   - Heads in 10 fair tosses → Binomial(10, 0.5).
   - Aces in 5 cards without replacement → fails I and S.
   - Rainy days in a week → fails I and S.
   - Tosses until first head → geometric, fails N.
   - Airport-security analogy.
   - MCQ guessing example Binomial(10, 0.25).
   - Free-throw same-p failure example.
   - Driving-test geometric example.
   - Geometric-versus-binomial comparison.
   - Four-customer / four-policyholder setup for 6.2.3 (without calculating the answer).
   - Skull-dice example with n = 20, p = 1/6 and P(X = 4) = 0.2022.
   - Distribution-shape discussion (20 coins versus 100 coins).
   - Four-friends-smoking check-yourself setup.
   - Sorting interactive content preserved as a classified exercise.
   - Try 1 retained with answer.
   - Quick Check Q1 retained with answer.
   - Practice items retained (spinning top; campers/fear-of-spiders context).
   - Cross-references to 6.3.3 and 7.8.1 retained.

6. **Anything uncertain**
   - The frozen source references figures and interactive widgets whose internal graphics, hints and logic are not visible. Their teaching purpose, visible prompts and classifications were preserved, but no hidden answers or widget logic were reconstructed.
   - The source only exposed brief descriptions of the “fear of spiders among campers” exercise; no hidden subparts were visible, so only the visible prompt and answerable teaching point were retained.

1. **US contexts replaced and Hong Kong replacements**
   - Reframed the “stay under the deductible” example as policyholders remaining below a Hong Kong insurer’s annual excess.
   - Converted the “three $1 bets on red” practice item to “three HK$1 bets on red”.
   - Retained all source numbers (n = 8, p = 0.7; three bets; etc.).

2. **Equation boxes fixed**
   - Replaced the source’s folded equation-blackboard structure with mathematics-only `fsaeq` blocks.
   - Included:
     - Binomial pmf.
     - Combination formula.
     - Factorial definition and 0! = 1.
     - nCk checks and special cases.
     - μ = np, σ² = np(1−p), σ = √(np(1−p)) — Week 6 remediation: the preview display of these three formulas was removed from 6.2.3 as duplication of 6.2.4's key-formulas box; the forward pointer to 6.2.4 remains.

3. **R code / workbench added**
   - Added runnable R code and output for:
     - Bin(10, 0.25): mean 2.50, SD 1.37, P(X ≥ 5) = 0.0781.
     - Bin(20, 1/6): P(X = 4) = 0.2022.
     - Bin(8, 0.7): P(X = 5) = 0.2541.
     - Bin(7, 0.3): expected value 2.1 and P(X ≤ 2) = 0.6471.
     - nCk checks: (4 3) = 4, (10 0) = 1, (10 10) = 1, (10 1) = 10.
   - Added WebR workbench.
   - Added Python counterpart covering all R values with output shown.
   - Added Excel counterpart covering all probability calculations.

4. **Readings dropped or left empty**
   - No readings from the DELETE list because none were specified.
   - No reading section appears in the lesson body. OIS §4.3, HELM §37.2 and LEV §5.2 are left for the topic-level credits section at assembly — they are not carried in this subtopic fragment (a per-subtopic credits block naming readings would duplicate the topic-level credits).

5. **Examples/figures/widgets kept**
   - Binomial formula interpretation.
   - Excel BINOM.DIST guidance.
   - MCQ guessing example (n = 10, p = 0.25).
   - Shape-slider interpretation (p = 0.1 to 0.9; symmetry at 0.5; right- and left-skew).
   - Maze-path analogy.
   - Quality-control and polling applications.
   - Formula derivation via arrangements × probability of one arrangement.
   - Four-policyholder motivation.
   - 5-of-8 policyholder example.
   - Seven-smoker check-yourself example.
   - Skull-dice example with probability 0.2022.
   - Ask-AI prompt and both verification checks.
   - Interactive summary values (P(X ≥ 5) = 0.0781, mean 2.50, SD 1.37).
   - Try 1 and Quick Check Q1 with answers.
   - All visible practice themes retained, except the 'Random guessing' practice item (Week 6 remediation: removed — it only referenced parts (a)/(b)/(c) of an exercise whose text is in neither the frozen source nor the deck; its model-choice teaching point is already covered by the preceding practice item).

6. **Anything uncertain**
   - The original interactive widgets, hints, animations and hidden answer panels were not visible in the frozen source. Their visible prompts, parameters and teaching purposes were preserved, but no hidden content was reconstructed.
   - The source listed practice themes rather than full exercise text. Only the visible tasks could be retained and answered at the level supported by the frozen source.

1. **US contexts replaced and Hong Kong replacements**
   - Reframed the deductible example as a Hong Kong insurance annual-excess setting.
   - Retained all original numerical values: n = 40, p = 0.7, expected count 28.
   - Call-centre, exam and public-health examples retained because they are already jurisdiction-neutral.

2. **Equation boxes fixed**
   - Removed the template-style equation-blackboard shell.
   - Added mathematics-only `fsaeq` blocks for:
     - μ = np
     - σ² = np(1−p)
     - σ = √(np(1−p))
     - E(X/n) = p
     - SD(X/n) = √(p(1−p)/n)
     - Worked arithmetic for the call-centre example.
   - Kept interpretation and building-block explanations in prose/callouts.

3. **R code / workbench added**
   - Added runnable R code and matching output for:
     - Bin(50, 0.8): mean 40, SD 2.83, usual range 34–46, 32 is 2.83 SD below mean, P(X ≤ 32) = 0.0063, P(X ≥ 45) = 0.048.
     - Bin(10, 0.25): mean 2.50, SD 1.37, score 8 about 4.02 SD above mean.
     - Public-health example: expected 30, SD 5.4.
     - Insurance example: mean 28.
     - Try 1: mean 200, SD 10, proportion mean 0.5, proportion SD 0.025.
     - Quick Check: SD = 5 for Binomial(100, 0.5).
   - Added WebR workbench.
   - Added Python counterpart covering all R values with output shown.
   - Added Excel counterpart covering all R-computed quantities.

4. **Readings dropped or left empty**
   - No readings from the DELETE list because none were specified.
   - No reading section appears in the lesson body. HELM §37.2 and LEV §5.2 are left for the topic-level credits section at assembly — they are not carried in this subtopic fragment (a per-subtopic credits block naming readings would duplicate the topic-level credits).

5. **Examples/figures/widgets kept**
   - Binomial mean, variance and SD formulas.
   - Proportion mean and SD formulas.
   - Building-block interpretation using independent Bernoulli variables.
   - Mean ± 2 SD usual-range rule.
   - Call-centre example including:
     - mean 40,
     - SD 2.83,
     - range 34–46,
     - P(X ≤ 32) = 0.0063,
     - 32 being 2.83 SD below the mean.
   - See-saw / balance-point analogy.
   - Exam guessing example (mean 2.5, SD 1.37, score 8 extraordinary).
   - Public-health example (1,000 people, 3% risk, expected 30, SD about 5.4).
   - Insurance-files example (mean 28).
   - Practice item comparing usual-range judgement with P(X ≥ 45) = 0.048.
   - Binomial-preview interactive (n = 10, p = 0.25, k = 5, P(X ≥ 5) = 0.0781, mean 2.50, SD 1.37) pointed to from the 'Try it yourself' section (described in full in 6.2.1; Week 6 remediation replaced the repeated full description with a pointer); the mean and SD are the values derived in this subtopic and the tail probability was derived in 6.2.3.
   - Try 1 and Quick Check Q1 with answers.
   - Cross-references to 6.5.3 and 7.8.1.
   - Topic hand-off to 6.3 Poisson distribution and rare events.

6. **Anything uncertain**
   - The frozen source exposed the visible interactive settings and outputs but not the internal widget logic. Visible values, prompts and teaching points were preserved; hidden behaviour was not reconstructed.
   - The source did not expose hidden hint-panel text, so no hint content was recreated.

## Core + Extension restructuring (2026-12-15, Muse — local edits only, no gateway calls)

- The geometric distribution packed into 6.2.1 is now one Extension box ("Extension — Waiting for the first success: the geometric distribution"), in place where the material was, in the BRIEF §10 / LESSONS.md box format. Nothing was cut: the geometric pmf, mean/variance/SD formulas, the p = 0.8 / p = 0.1 mean-wait examples, the first-success-within-three-customers example (0.973), the drivers example (mean ≈ 1.14, SD ≈ 0.39), the geometric R/Python/Excel counterparts and the two geometric workbench tasks all moved into the box, fully taught.
- The shared 6.2.1 R/Python/Excel blocks were split: the core blocks now cover only the Bernoulli variance curve (maximum 0.25 at p = 0.5, SD 0.5); the geometric lines moved into the box with their own code blocks and outputs. The core workbench keeps item 1 (Bernoulli variance); the box carries the two geometric workbench tasks. The core R heading is now "R: checking the Bernoulli results" and the box has its own "R: checking the geometric results".
- Practice 3 (transistor waiting time) and Practice 4 (effect of increasing p) moved into the box with the material they need — they are the only 6.2.1 items that require the geometric distribution, and the box notes that the core items are Practice 1 and 2 in the practice section below. Try 1, Quick Check Q1 and Practice 1–2 stay in the core and need only Bernoulli material. 6.2.3's practice item 3 ("mixed set of binomial and geometric questions, decide which model applies") stays in the core: it needs only the one-line geometric-vs-binomial distinction, which 6.2.2's core comparison ("Keep geometric and binomial separate") still teaches. 6.2.2's Try It sorting item ("Tosses until the first head → Not Binomial (geometric)") likewise stays, answered by the same core comparison.
- Glue fixes: the 6.2.1 summary bullet no longer claims the core leads "first to geometric waiting times and then to binomial counts" — it now points to the Extension box for the waiting-time question. The 6.2.2 opening ("In 6.2.1, the question was how long do we wait…") was corrected to attribute the waiting-time question to 6.2.1's Extension box (applied in assembled-draft.md and topics/6.2.2/revision.md). The false "developed further in the next subtopic" claim in the old "Looking ahead" paragraph was dropped with the move.
- Numbers re-verified in Python (no changes): P(X ≥ 5) = 1 − P(X ≤ 4) = 0.0781269… → 0.0781 for Bin(10, 0.25); geometric within-3 sum 0.7 + 0.21 + 0.063 = 0.973 (trial probabilities 0.7, 0.21, 0.063 from (1−p)^(n−1)p at p = 0.7); 1/0.88 = 1.136364 → 1.14; √(0.12/0.88²) = 0.393648 → 0.39; 1/0.8 = 1.25; 1/0.1 = 10; workbench variant 1/0.95 = 1.0526 (answer not stated in the text). Both split Python counterparts were executed and their output matches the shown output blocks exactly.
- Word count (builder method, body-only, tags stripped): core 5,522 + extension 564 = total 6,086 (was 5,971 before; +115 from the box header line, the box practice pointer sentence, the 6.2.2 intro glue and the rewritten summary bullet). 6.2.1 alone: core 1,155 + extension 564 = 1,719. The topic core is still above ~2,500 because the binomial core itself is heavy in every subtopic (6.2.2: 1,467; 6.2.3: 1,278; 6.2.4: 1,519 words) — worked examples plus R/Python/Excel counterparts in each subtopic, which the expand-don't-trim directive forbids cutting. No further Extension candidate was identified in 6.2: the remaining long material is core binomial teaching, not a later-module concept, enrichment example, derivation-only, or second distribution.
- Process note: the first edit pass deleted too much (a Practice 3/4 removal anchored on the wrong occurrence after the box was inserted) and the missing span was reconstructed verbatim from the pre-edit text — box Practice 3/4, core Bernoulli R/Python/Excel + workbench, the 6.2.1 "Try it yourself" paragraph and core practice items (Try 1, Quick Check Q1, Practice 1–2), plus the "Preview: counting successes" paragraph in 6.2.1/revision.md only, where it survives. The repaired files were re-checked: HTML tag balance clean, all items present once, both split Python counterparts executed against their shown outputs.
