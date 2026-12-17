<section class="lesson" data-topic="2.6">
  <h2>2.6 Proportions and Margin of Error</h2>

  <div class="fs15-deck">Companion slides for Topic 2.6 (Proportions and Margin of Error): <a href="slides/topics/W02/T2_6/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_6/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/klkXiBu3q4g" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 2.5 named the error no calculation removes. This topic quantifies the error calculation <em>can</em> describe: the ordinary sampling wobble that remains even when the design is sound. A proportion always travels with its count and its sample size, and the margin of error says how far the truth could sit from the estimate.</p>

  <p><strong>Study time: about 155 minutes.</strong></p>

  <p>The topic works in three steps. First, the sample proportion itself — a count divided by a total, a mean in disguise — and why it is almost never exactly equal to the population proportion (2.6.1). Then the margin of error, the typical size of the wobble and the square-root law that governs it (2.6.2). Finally, the interval the margin builds, and the rule for judging whether a population claim stands: it must hold for the whole interval, not just at the point estimate (2.6.3). By the end you can say, for any reported percentage, how much to trust it — and the ethics question, whether a precise number is permission to use it, stays with you alongside every interval you build.</p>

<h3>2.6.1 Sample Proportion</h3>

  <p>Topic 2.5 named the errors that good arithmetic cannot fix. Topic 2.6 turns to a different question: if the design is sound, how much ordinary sampling wobble should you expect just from observing one sample instead of the whole population?</p>

  <h4>From a Count to a Proportion</h4>

  <p>Many survey results are reported as percentages, but every percentage begins as a count.</p>

  <p>The sample proportion, written <strong>p̂</strong> and read “p-hat”, is the proportion of sampled units with the characteristic of interest. It is computed as a count divided by a sample size:</p>

  <p><strong>p̂ = x / n</strong></p>

  <p>where <strong>x</strong> is the number of successes and <strong>n</strong> is the sample size.</p>

  <p>The sample proportion is a <strong>statistic</strong>. Its job is to estimate the corresponding population proportion <strong>p</strong>, which is usually unknown.</p>

  <div class="callout warning">
    <p><strong>Never report a percentage by itself.</strong></p>

    <p>Report the count and sample size beside it. For example:</p>

    <p><strong>35.0% (42 of 120)</strong></p>

    <p>A result of 35% based on 20 people and a result of 35% based on 2,000 people do not deserve the same level of confidence, even though the percentages are identical.</p>
  </div>

  <h4>A Proportion Is a Mean in Disguise</h4>

  <p>Suppose every gym user in the hall survey is coded as 1 and every non-user is coded as 0.</p>

  <p>The average of that column is exactly the sample proportion. In other words, p̂ is simply the mean of a column containing only 0s and 1s.</p>

  <p>This connection matters because many ideas developed for averages will later reappear for proportions.</p>

  <p>Even under perfect sampling, p̂ is almost never exactly equal to p. Different random samples produce slightly different values. Quantifying that variation is the purpose of the next lesson.</p>

  <h4>Worked Example: Weekly Gym Use</h4>

  <p>Return to the synthetic hall-survey population used throughout this topic.</p>

  <p>Among n = 120 residents, x = 42 report using the gym weekly.</p>

  <pre class="r-code">x <- 42
n <- 120

phat <- x / n
se <- sqrt(phat * (1 - phat) / n)
me <- 1.96 * se

lower <- phat - me
upper <- phat + me

cat(sprintf("p-hat=%.3f\n", phat))
cat(sprintf("SE=%.4f\n", se))
cat(sprintf("ME=%.4f\n", me))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

  <pre class="r-output">p-hat=0.350
SE=0.0435
ME=0.0853
Interval=(0.265, 0.435)</pre>

  <p>The estimate is p̂ = 0.350, or 35.0%.</p>

  <p>The approximate margin of error is 0.0853, so the interval runs from 26.5% to 43.5%.</p>

  <p>The known population value for this synthetic example is 31.6%, which lies inside the interval.</p>

  <div class="practice">
    <p><strong>Task.</strong> Ignore the margin of error for the moment. How far is the sample estimate from the population value?</p>

    <div class="answers">
      <p>35.0% − 31.6% = 3.4 percentage points.</p>
    </div>
  </div>

  <div class="callout note">
    <p><strong>Beads-in-a-jar analogy</strong></p>

    <p>Think of p̂ as the proportion of red beads in one handful taken from a large jar, while p is the proportion of red beads in the entire jar.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>Different handfuls produce different proportions. That handful-to-handful variation is exactly what sampling variability means.</p>
  </div>

  <h4>Where You Meet Sample Proportions</h4>

  <p><strong>Health.</strong> If 38 of 250 sampled adults smoke, then p̂ = 38/250 = 0.152, or 15.2%. The count and sample size should travel with the percentage.</p>

  <p><strong>Sports.</strong> A penalty taker who scores 17 of 20 penalties has p̂ = 0.85. The proportion looks impressive, but n = 20 is small enough that a few different outcomes would change the estimate substantially.</p>

  <h4>Parameters, Point Estimates and Error</h4>

  <p>A survey is usually conducted to learn about a population that is too large to question completely.</p>

  <p>The unknown population quantity is the <strong>parameter</strong>. The number computed from the sample is the <strong>point estimate</strong>.</p>

  <div class="callout definition">
    <p><strong>Example</strong></p>

    <ul>
      <li>Population approval rating → parameter p.</li>
      <li>Reported survey result of 45% → point estimate p̂.</li>
    </ul>
  </div>

  <p>It is important to separate two different sources of error:</p>

  <table>
    <thead>
      <tr>
        <th>Feature</th>
        <th>Sampling error</th>
        <th>Bias</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>What causes it?</td>
        <td>Random variation from sample to sample.</td>
        <td>A systematic push in one direction.</td>
      </tr>
      <tr>
        <td>Does larger n help?</td>
        <td>Yes.</td>
        <td>No.</td>
      </tr>
      <tr>
        <td>Main remedy</td>
        <td>Larger samples and margin-of-error calculations.</td>
        <td>Better sampling, measurement and questionnaire design.</td>
      </tr>
      <tr>
        <td>Example</td>
        <td>Two random polls of 1,000 people giving 44% and 47% in the same week.</td>
        <td>A leading question that consistently pushes support upward.</td>
      </tr>
    </tbody>
  </table>

  <p>The calculations in Topic 2.6 address sampling error. They do not repair bias.</p>

  <h4>A Named US Polling Example: The Marist Poll</h4>

  <p>The Marist poll — a named US poll — reported p̂ = 0.66 from a sample of n = 1,018 respondents.</p>

  <pre class="r-code">phat <- 0.66
n <- 1018

se <- sqrt(phat * (1 - phat) / n)
moe <- 1.96 * se

lower <- phat - moe
upper <- phat + moe

rough <- 1 / sqrt(n)

cat(sprintf("SE=%.4f\n", se))
cat(sprintf("MOE95=%.4f\n", moe))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))
cat(sprintf("1/sqrt(n)=%.4f\n", rough))</pre>

  <pre class="r-output">SE=0.0148
MOE95=0.0291
Interval=(0.631, 0.689)
1/sqrt(n)=0.0313</pre>

  <p>The reported margin of error of roughly 3 percentage points agrees closely with the quick approximation 1/√n = 0.0313.</p>

  <h4>Commuting Example</h4>

  <p>Suppose 42% of a sample of 600 commuters report a particular travel pattern.</p>

  <p>The percentage alone is incomplete. The count matters too.</p>

  <pre class="r-code">n <- 600
phat <- 0.42

count <- phat * n
se <- sqrt(phat * (1 - phat) / n)
moe <- 1.96 * se

lower <- phat - moe
upper <- phat + moe

cat(sprintf("Count=%.0f\n", count))
cat(sprintf("SE=%.4f\n", se))
cat(sprintf("MOE=%.4f\n", moe))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

  <pre class="r-output">Count=252
SE=0.0201
MOE=0.0395
Interval=(0.381, 0.459)</pre>

  <p>The estimate is 42%, but the underlying count is 252 of 600 respondents. Both pieces of information belong in a proper report.</p>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run all three R code blocks.</li>
      <li>Verify p̂ = 42/120 = 0.350.</li>
      <li>Verify the gym interval 26.5%–43.5%.</li>
      <li>Verify the US poll interval (0.631, 0.689).</li>
      <li>Verify that 42% of 600 corresponds to 252 respondents.</li>
      <li>Explain why “42%” is less informative than “42% (252 of 600)”.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>from math import sqrt

x = 42
n = 120

phat = x / n
se = sqrt(phat * (1 - phat) / n)
me = 1.96 * se

print(f"p-hat={phat:.3f}")
print(f"SE={se:.4f}")
print(f"ME={me:.4f}")
print(f"Interval=({phat - me:.3f}, {phat + me:.3f})")

phat = 0.66
n = 1018
se = sqrt(phat * (1 - phat) / n)
moe = 1.96 * se
print(f"SE={se:.4f}")
print(f"MOE95={moe:.4f}")
print(f"Interval=({phat - moe:.3f}, {phat + moe:.3f})")
print(f"1/sqrt(n)={1 / sqrt(n):.4f}")

n = 600
phat = 0.42
count = phat * n
se = sqrt(phat * (1 - phat) / n)
moe = 1.96 * se
print(f"Count={count:.0f}")
print(f"SE={se:.4f}")
print(f"MOE={moe:.4f}")
print(f"Interval=({phat - moe:.3f}, {phat + moe:.3f})")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">p-hat=0.350
SE=0.0435
ME=0.0853
Interval=(0.265, 0.435)
SE=0.0148
MOE95=0.0291
Interval=(0.631, 0.689)
1/sqrt(n)=0.0313
Count=252
SE=0.0201
MOE=0.0395
Interval=(0.381, 0.459)</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=42/120</code> returns 0.350.</li>
      <li><code>=SQRT(0.35*(1-0.35)/120)</code> returns approximately 0.0435.</li>
      <li><code>=1.96*SQRT(0.35*(1-0.35)/120)</code> returns approximately 0.0853.</li>
      <li><code>=0.42*600</code> returns 252.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Parameter and point-estimate exercise.</strong></p>

    <div class="answers">
      <p>If a poll reports 45% approval, the parameter is the true approval proportion in the population, while 45% is the point estimate obtained from the sample.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> In Excel, how can you compute p̂ from a column containing “Yes” and “No” responses?</p>

    <div class="answers">
      <p>Use COUNTIF to count the “Yes” responses, then divide by the total number of responses. For example:</p>

      <p><code>=COUNTIF(A:A,"Yes")/COUNTA(A:A)</code></p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> If 19 of 50 respondents answer “Yes”, what is p̂?</p>

    <ul>
      <li>0.19</li>
      <li>0.38</li>
      <li>0.50</li>
      <li>19</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> 0.38, because 19/50 = 0.38.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas to carry forward</strong></p>

    <ul>
      <li>Compute the sample proportion as p̂ = x/n.</li>
      <li>Always report the count x and sample size n alongside the percentage.</li>
      <li>A proportion is the mean of 0/1-coded data.</li>
      <li>p̂ estimates p but almost never equals it exactly.</li>
      <li>Sampling variability creates wobble even when the survey design is sound.</li>
      <li>Bias and sampling error are different problems and require different remedies.</li>
    </ul>
  </div>

  <p>This subtopic introduced the statistic p̂. The next lesson, <strong>2.6.2 Approximate 95% margin of error</strong>, measures how much sampling variability we should expect around that estimate. Later, these ideas return in <strong>6.2.1 Bernoulli trials</strong> and <strong>7.8.1 Wald interval and its failures</strong>.</p>

<h3>2.6.2 Approximate 95% Margin of Error</h3>

  <p>In the previous lesson you met the sample proportion p̂. The next question is unavoidable: if p̂ is not exactly equal to the population proportion p, how much ordinary sampling variation should you expect?</p>

  <h4>Attaching Uncertainty to a Proportion</h4>

  <p>A sample proportion is only one draw from many possible random samples. The margin of error gives a practical way to describe how much that estimate might move from sample to sample.</p>

  <p>The approximate 95% margin of error is:</p>

  <p><strong>ME ≈ 1.96 × √(p̂(1 − p̂)/n)</strong></p>

  <p>The square-root term is called the <strong>standard error (SE)</strong>. It measures the typical size of the sample-to-sample wobble. Multiplying by 1.96 expands that typical wobble to a range that captures about 95% of random samples.</p>

  <p>For quick mental arithmetic, a useful upper bound is:</p>

  <p><strong>ME ≈ 1/√n</strong></p>

  <p>This shortcut slightly overstates the margin in most situations, but it is easy to calculate without a calculator.</p>

  <h4>The Hall-Survey Example</h4>

  <p>Return to the gym-use estimate from the previous lesson: p̂ = 0.350 from n = 120 residents.</p>

  <pre class="r-code">phat <- 42/120
n <- 120

se <- sqrt(phat * (1 - phat) / n)
me <- 1.96 * se

bound <- 1 / sqrt(n)

cat(sprintf("SE=%.4f\n", se))
cat(sprintf("ME=%.4f\n", me))
cat(sprintf("Bound=%.3f\n", bound))</pre>

  <pre class="r-output">SE=0.0435
ME=0.0853
Bound=0.091</pre>

  <p>The calculated margin is ±8.5 percentage points. The quick upper bound gives ±9.1 percentage points.</p>

  <p>The shortcut is deliberately conservative. It represents the largest margin you would expect for that sample size, occurring when p̂ is close to 50%.</p>

  <h4>The Square-Root Law</h4>

  <p>Many students expect that doubling the sample size halves the uncertainty. It does not.</p>

  <p>The margin shrinks according to a square-root relationship. To halve the margin, you must quadruple the sample size.</p>

  <pre class="r-code">n <- c(120, 400, 1000, 1600)
bound <- 1 / sqrt(n)

for(i in seq_along(n)){
  cat(sprintf("n=%d MOE=%.3f\n", n[i], bound[i]))
}</pre>

  <pre class="r-output">n=120 MOE=0.091
n=400 MOE=0.050
n=1000 MOE=0.032
n=1600 MOE=0.025</pre>

  <p>Going from 1,000 respondents to 4,000 respondents cuts the margin roughly from ±3.2 percentage points to ±1.6 percentage points, but requires four times as much data collection.</p>

  <div class="callout note">
    <p><strong>Camera-on-a-tripod analogy</strong></p>

    <p>A larger sample is like a heavier tripod. The camera wobbles less, so the image is steadier.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>A heavier tripod cannot help if the camera is pointed at the wrong scene. In the same way, a larger sample reduces sampling error but does nothing to remove bias.</p>
  </div>

  <h4>What a Margin of Error Does Not Measure</h4>

  <p>The formula describes random sampling variation only.</p>

  <p>It says nothing about selection bias, undercoverage, non-response bias, response bias or measurement bias.</p>

  <p>A voluntary poll with 10,000 respondents can have a tiny formula margin of error and still be seriously misleading because the sample was never random in the first place.</p>

  <h4>Worked Example: p̂ = 0.58, n = 400</h4>

  <p>Consider a survey with p̂ = 0.58 and n = 400.</p>

  <pre class="r-code">phat <- 0.58
n <- 400

se <- sqrt(phat * (1 - phat) / n)
me <- 1.96 * se

lower <- phat - me
upper <- phat + me

cat(sprintf("SE=%.4f\n", se))
cat(sprintf("ME=%.3f\n", me))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

  <pre class="r-output">SE=0.0247
ME=0.048
Interval=(0.532, 0.628)</pre>

  <p>The margin is approximately ±4.8 percentage points, producing an interval from 53.2% to 62.8%.</p>

  <p>Notice that the entire interval lies above 50%. If 50% represents the threshold for a majority, every plausible population value in this interval remains above that threshold.</p>

  <h4>How Large a Sample Is Needed?</h4>

  <p>Suppose you want a margin of approximately ±3 percentage points.</p>

  <pre class="r-code">target <- 0.03

n_worst <- ceiling((0.98 / target)^2)

p <- 0.42
n_p42 <- ceiling((1.96^2 * p * (1-p)) / target^2)

cat(sprintf("WorstCase=%d\n", n_worst))
cat(sprintf("p42=%d\n", n_p42))</pre>

  <pre class="r-output">WorstCase=1068
p42=1040</pre>

  <p>If nothing is known about the population proportion, planning for the worst case requires about 1,068 observations.</p>

  <p>If previous evidence suggests p ≈ 0.42, the required sample size falls slightly to about 1,040.</p>

  <h4>Worst-Case Margins for Common Sample Sizes</h4>

  <pre class="r-code">n <- c(100, 400, 1000, 2500, 10000)
moe <- 0.98 / sqrt(n)

for(i in seq_along(n)){
  cat(sprintf("n=%d MOE=%.4f\n", n[i], moe[i]))
}</pre>

  <pre class="r-output">n=100 MOE=0.0980
n=400 MOE=0.0490
n=1000 MOE=0.0310
n=2500 MOE=0.0196
n=10000 MOE=0.0098</pre>

  <p>This table makes the square-root law visible. Reducing the margin becomes progressively more expensive as the target precision increases.</p>

  <h4>Where You Meet It</h4>

  <p><strong>Elections.</strong> A poll of about 1,000 respondents typically has a margin close to ±3 percentage points. A reported lead of only two percentage points is therefore inside the sampling noise and should not automatically be described as a lead.</p>

  <h4>Exercise</h4>

  <p>A survey finds p̂ = 0.36 from n = 250 people.</p>

  <pre class="r-code">phat <- 0.36
n <- 250

count <- phat * n
se <- sqrt(phat * (1 - phat) / n)
moe <- 1.96 * se

lower <- phat - moe
upper <- phat + moe

cat(sprintf("Count=%.0f\n", count))
cat(sprintf("SE=%.4f\n", se))
cat(sprintf("MOE=%.4f\n", moe))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

  <pre class="r-output">Count=90
SE=0.0304
MOE=0.0595
Interval=(0.300, 0.420)</pre>

  <div class="practice">
    <p><strong>Ask AI to draft it for you</strong></p>

    <p>Explain step by step, for a first-year student, how to compute an approximate 95% margin of error for a proportion of 0.58 from a random sample of 400. Show the formula and each intermediate number. State what the margin does NOT account for.</p>

    <div class="answers">
      <p><strong>Verification checklist</strong></p>
      <ul>
        <li>Do the intermediate numbers match 0.0247 and 0.048?</li>
        <li>Does the explanation state the random-sample assumption?</li>
        <li>Does it explicitly state that bias is not covered?</li>
      </ul>
    </div>
  </div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run every R code block.</li>
      <li>Verify the gym margin ±0.0853.</li>
      <li>Verify the quick bound 1/√120 = 0.091.</li>
      <li>Verify the interval 53.2%–62.8% for p̂ = 0.58 and n = 400.</li>
      <li>Verify the sample-size requirements 1,068 and 1,040.</li>
      <li>Explain why quadrupling n only halves the margin.</li>
      <li>Explain why none of these calculations detect bias.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>from math import sqrt, ceil

phat = 42 / 120
n = 120
se = sqrt(phat * (1 - phat) / n)
me = 1.96 * se
print(f"SE={se:.4f}")
print(f"ME={me:.4f}")
print(f"Bound={1 / sqrt(n):.3f}")

for n in (120, 400, 1000, 1600):
    print(f"n={n} MOE={1 / sqrt(n):.3f}")

phat = 0.58
n = 400
se = sqrt(phat * (1 - phat) / n)
me = 1.96 * se
print(f"SE={se:.4f}")
print(f"ME={me:.3f}")
print(f"Interval=({phat - me:.3f}, {phat + me:.3f})")

target = 0.03
print(f"WorstCase={ceil((0.98 / target) ** 2)}")
print(f"p42={ceil((1.96 ** 2 * 0.42 * 0.58) / target ** 2)}")

for n in (100, 400, 1000, 2500, 10000):
    print(f"n={n} MOE={0.98 / sqrt(n):.4f}")

phat = 0.36
n = 250
count = phat * n
se = sqrt(phat * (1 - phat) / n)
moe = 1.96 * se
print(f"Count={count:.0f}")
print(f"SE={se:.4f}")
print(f"MOE={moe:.4f}")
print(f"Interval=({phat - moe:.3f}, {phat + moe:.3f})")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">SE=0.0435
ME=0.0853
Bound=0.091
n=120 MOE=0.091
n=400 MOE=0.050
n=1000 MOE=0.032
n=1600 MOE=0.025
SE=0.0247
ME=0.048
Interval=(0.532, 0.628)
WorstCase=1068
p42=1040
n=100 MOE=0.0980
n=400 MOE=0.0490
n=1000 MOE=0.0310
n=2500 MOE=0.0196
n=10000 MOE=0.0098
Count=90
SE=0.0304
MOE=0.0595
Interval=(0.300, 0.420)</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=SQRT(0.58*(1-0.58)/400)</code> gives approximately 0.0247.</li>
      <li><code>=1.96*SQRT(0.58*(1-0.58)/400)</code> gives approximately 0.048.</li>
      <li><code>=1/SQRT(625)</code> gives 0.04.</li>
      <li><code>=(0.98/0.03)^2</code> gives approximately 1067.1, requiring 1,068 after rounding up.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> What is the quick upper bound for n = 625?</p>

    <div class="answers">
      <p>1/√625 = 1/25 = 0.04, so the approximate worst-case margin is ±4 percentage points.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> To halve the margin of error you need:</p>

    <ul>
      <li>twice the current sample size</li>
      <li>half the sample</li>
      <li>a census</li>
      <li>four times the sample</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> four times the sample.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas to carry forward</strong></p>

    <ul>
      <li>ME ≈ 1.96 × √(p̂(1 − p̂)/n).</li>
      <li>The standard error measures the typical size of the sampling wobble.</li>
      <li>1/√n provides a useful worst-case approximation.</li>
      <li>Margins shrink according to a square-root law, not a linear law.</li>
      <li>A margin of error describes random sampling variation only.</li>
      <li>A tiny margin of error does not guarantee an unbiased result.</li>
    </ul>
  </div>

  <p>The next lesson turns the margin of error into an interval and asks a practical question: does the population claim still hold across the entire interval, or only at the sample estimate? These ideas return later in <strong>7.6.3 Width and sample size</strong> and <strong>7.10.2 The cost of halving the margin of error</strong>.</p>

<h3>2.6.3 When a Population Claim Is Supported</h3>

  <p>In the previous lesson you learned how to compute a margin of error. The next step is the one that matters in practice: turning an estimate into an interval and deciding what you may honestly claim about the population.</p>

  <h4>Use the Whole Interval, Not the Point Estimate</h4>

  <p>A sample estimate on its own is not enough. Combine it with its margin of error to form an interval running from <strong>p̂ − ME</strong> to <strong>p̂ + ME</strong>.</p>

  <p>A population claim is supported only if that claim remains true for <strong>every value in the interval</strong>.</p>

  <div class="callout definition">
    <p><strong>The majority rule</strong></p>

    <ul>
      <li>If the entire interval lies above 50%, a majority claim is supported.</li>
      <li>If the interval includes 50%, the evidence supports only “roughly evenly split”, regardless of whether the point estimate is above or below 50%.</li>
    </ul>
  </div>

  <p>Before making any population claim, check three conditions:</p>

  <ol>
    <li>The sample was drawn randomly from the correct population.</li>
    <li>Non-response was not severe enough to distort the result.</li>
    <li>The question wording was neutral.</li>
  </ol>

  <p>When reporting a result, include the population, sampling method, sample size, response rate and interval. A reader should not need to trust your summary without seeing the supporting evidence.</p>

  <div class="callout note">
    <p><strong>Where the margin comes from</strong></p>

    <p>The margin used throughout this topic is approximately 1.96 × SE. The probability underneath is built in Module 3, and the interval is derived properly in Module 4 with its conditions stated. For now, the important skill is reading the interval correctly. The interpretation does not change when the derivation arrives.</p>
  </div>

  <h4>Worked Example: Can We Say “About a Third Use the Gym”?</h4>

  <p>The hall-survey estimate was 35.0%, with a margin of error of 8.5 percentage points.</p>

  <pre class="r-code">phat <- 42/120

se <- sqrt(phat*(1-phat)/120)
me <- 1.96*se

lower <- phat - me
upper <- phat + me

cat(sprintf("Lower=%.3f\n", lower))
cat(sprintf("Upper=%.3f\n", upper))</pre>

  <pre class="r-output">Lower=0.265
Upper=0.435</pre>

  <p>The interval runs from 26.5% to 43.5%.</p>

  <p>Because one-third is approximately 33.3%, and 33.3% lies comfortably inside the interval, the statement “about a third use the gym” is compatible with the data.</p>

  <p>Across 400 simulated samples from the same population, 383 intervals captured the true value.</p>

  <pre class="r-code">captured <- 383
total <- 400

rate <- captured / total

cat(sprintf("CaptureRate=%.4f\n", rate))
cat(sprintf("Percent=%.1f\n", 100*rate))</pre>

  <pre class="r-output">CaptureRate=0.9575
Percent=95.8</pre>

  <p>The figure shown in the lesson displays 60 intervals, but those 60 intervals are a subset of a larger simulation containing 400 intervals. The overall capture rate is 383/400 = 95.75%, which rounds to 95.8%.</p>

  <div class="callout note">
    <p><strong>Fishing-net analogy</strong></p>

    <p>Think of the interval as a fishing net cast around the truth. A majority claim is like a line drawn at 50%.</p>

    <p>If the entire net sits above 50%, a majority claim is supported. If the net crosses 50%, the evidence does not support a majority claim.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>Bias can move the entire net sideways without changing its width. A narrow interval is not a guarantee of accuracy.</p>
  </div>

  <h4>Where You Meet It</h4>

  <p><strong>Elections.</strong> If Candidate A is estimated at 51% with a margin of error of ±3 percentage points, values below 50% remain plausible. The correct description is “too close to call”.</p>

  <p><strong>Marketing.</strong> Suppose 70% of 200 randomly selected customers report satisfaction.</p>

  <pre class="r-code">phat <- 0.70
n <- 200

se <- sqrt(phat*(1-phat)/n)
me <- 1.96*se

cat(sprintf("SE=%.4f\n", se))
cat(sprintf("ME=%.4f\n", me))
cat(sprintf("ME_points=%.1f\n", 100*me))</pre>

  <pre class="r-output">SE=0.0324
ME=0.0635
ME_points=6.4</pre>

  <p>The margin is approximately ±6.4 percentage points. Because the entire interval remains above 50%, the data support a claim of majority satisfaction, provided the response rate was high enough.</p>

<div class="callout extension">
  <p><strong>Extension — Why does “estimate ± 1.96 SE” work?</strong> Prerequisite: the interval p̂ ± 1.96 SE from this subtopic. The normal distribution and its 95% rule are developed in Module 3 — this box shows the algebra that uses them. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Why Does “Estimate ± 1.96 SE” Work?</h4>

  <p>The logic behind the interval can be summarised in three mathematical steps.</p>

  <p><strong>Step 1: express the estimation error in standard-error units.</strong></p>

  <div class="fsaeq">
  \[
  Z=\frac{\hat p-p}{SE}
  \]
  </div>

  <p><strong>Say it:</strong> Z measures how many standard errors separate the estimate from the true population value.</p>

  <p><strong>Step 2: use the approximate normal distribution.</strong></p>

  <div class="fsaeq">
  \[
  P(-1.96 \le Z \le 1.96)\approx 0.95
  \]
  </div>

  <p><strong>Say it:</strong> About 95% of the standard normal distribution lies within 1.96 standard deviations of zero.</p>

  <p><strong>Step 3: rearrange the inequality to isolate p.</strong></p>

  <div class="fsaeq">
  \[
  -1.96SE \le \hat p-p \le 1.96SE
  \Longleftrightarrow
  \hat p-1.96SE \le p \le \hat p+1.96SE
  \]
  </div>

  <p><strong>Say it:</strong> The unknown population proportion must lie between the estimate minus the margin and the estimate plus the margin.</p>
</div>

  <p>The important interpretation follows from the method, not from any particular dataset. Roughly 95% of intervals constructed this way capture the true population value, while roughly 5% miss it.</p>

  <p>The 95% refers to the long-run performance of the method. A single interval either contains the truth or it does not.</p>

  <h4>Worked Check: A Labelled US Example</h4>

  <p>This example uses a reported US survey result: 322 of 765 adults said they could not meet an unexpected US$400 expense.</p>

  <pre class="r-code">x <- 322
n <- 765

phat <- x/n
se <- sqrt(phat*(1-phat)/n)

lower <- phat - 1.96*se
upper <- phat + 1.96*se

cat(sprintf("p-hat=%.4f\n", phat))
cat(sprintf("SE=%.4f\n", se))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

  <pre class="r-output">p-hat=0.4209
SE=0.0178
Interval=(0.386, 0.456)</pre>

  <h4>Lab Activity: Watch Coverage Happen</h4>

  <p>In the lab, 100 intervals are generated from the same population and checked against the true value. As the process is repeated, the proportion of successful captures settles near the confidence level.</p>

  <p>Two interactives let you drive the interval yourself. The margin slider changes n and p̂ and shows the interval moving: at p̂ = 58% and n = 400 the margin is ±4.8 points, the interval is 53.2%–62.8%, and 1,040 respondents would be needed for a ±3-point margin at this p̂. The draw-a-sample activity shows a population of 400 dots for sleep hours, with μ = 6.73 and seed 7, the course default: draw 20 dots and watch x̄ move from draw to draw while μ never moves.</p>

  <div class="practice">
    <p><strong>Majority-claim sorting</strong></p>

    <div class="answers">
      <ul>
        <li>p̂ = 0.58, n = 400, random sample → <strong>Majority supported</strong> (53.2%–62.8%).</li>
        <li>p̂ = 0.52, n = 400, random sample → <strong>Not supported</strong> (47.1%–56.9% includes 50%).</li>
        <li>p̂ = 0.75, n = 5,000, online poll → <strong>Not supported</strong> (self-selected sample).</li>
        <li>p̂ = 0.62, n = 900, random sample, 80% response → <strong>Majority supported</strong> (58.8%–65.2%).</li>
      </ul>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> p̂ = 0.55, n = 1,600 from a random sample. Is a majority supported?</p>

    <div class="answers">
      <pre class="r-code">phat <- 0.55
n <- 1600

se <- sqrt(phat*(1-phat)/n)
me <- 1.96*se

lower <- phat - me
upper <- phat + me

cat(sprintf("SE=%.4f\n", se))
cat(sprintf("ME=%.4f\n", me))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

      <pre class="r-output">SE=0.0124
ME=0.0244
Interval=(0.526, 0.574)</pre>

      <p>Yes. The entire interval lies above 50%, so a majority claim is supported.</p>
    </div>
  </div>

  <h4>Additional Checks</h4>

  <pre class="r-code"># Vaccine fever
x1 <- 24
n1 <- 800
p1 <- x1/n1
se1 <- sqrt(p1*(1-p1)/n1)
me1 <- 1.96*se1

# Quality-control defects
x2 <- 18
n2 <- 500
p2 <- x2/n2
se2 <- sqrt(p2*(1-p2)/n2)
me2 <- 1.96*se2

# Hong Kong transport
x3 <- 744
n3 <- 1200
p3 <- x3/n3
se3 <- sqrt(p3*(1-p3)/n3)
me3 <- 1.96*se3

# Invitations
invites <- ceiling(1068/0.30)

cat(sprintf("Vaccine=(%.3f, %.3f)\n", p1-me1, p1+me1))
cat(sprintf("QC=(%.3f, %.3f)\n", p2-me2, p2+me2))
cat(sprintf("HKTransport=(%.3f, %.3f)\n", p3-me3, p3+me3))
cat(sprintf("Invitations=%d\n", invites))</pre>

  <pre class="r-output">Vaccine=(0.018, 0.042)
QC=(0.020, 0.052)
HKTransport=(0.593, 0.647)
Invitations=3560</pre>

  <p>Read the three intervals as claims, not just as numbers. The vaccine interval is (0.018, 0.042). The quality-control interval is (0.020, 0.052), and because 5% lies inside it, 'below 5%' is NOT established. The Hong Kong transport interval is (0.593, 0.647), which lies entirely above 50%, so a majority claim is supported there.</p>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run every R block on this page.</li>
      <li>Verify the gym interval 26.5%–43.5%.</li>
      <li>Verify the 95.8% capture rate from 383/400.</li>
      <li>Verify the US example interval (0.386, 0.456).</li>
      <li>Verify the majority-sorting intervals.</li>
      <li>Verify the vaccine, QC and Hong Kong transport intervals.</li>
      <li>Explain why a narrow interval can still be misleading if the sample is biased.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>from math import sqrt, ceil

phat = 42 / 120
se = sqrt(phat * (1 - phat) / 120)
me = 1.96 * se
print(f"Lower={phat - me:.3f}")
print(f"Upper={phat + me:.3f}")

captured = 383
total = 400
rate = captured / total
print(f"CaptureRate={rate:.4f}")
print(f"Percent={100 * rate:.1f}")

phat = 0.70
n = 200
se = sqrt(phat * (1 - phat) / n)
me = 1.96 * se
print(f"SE={se:.4f}")
print(f"ME={me:.4f}")
print(f"ME_points={100 * me:.1f}")

x = 322
n = 765
phat = x / n
se = sqrt(phat * (1 - phat) / n)
print(f"p-hat={phat:.4f}")
print(f"SE={se:.4f}")
print(f"Interval=({phat - 1.96 * se:.3f}, {phat + 1.96 * se:.3f})")

phat = 0.55
n = 1600
se = sqrt(phat * (1 - phat) / n)
me = 1.96 * se
print(f"SE={se:.4f}")
print(f"ME={me:.4f}")
print(f"Interval=({phat - me:.3f}, {phat + me:.3f})")

def interval(x, n):
    p = x / n
    m = 1.96 * sqrt(p * (1 - p) / n)
    return f"({p - m:.3f}, {p + m:.3f})"

print(f"Vaccine={interval(24, 800)}")
print(f"QC={interval(18, 500)}")
print(f"HKTransport={interval(744, 1200)}")
print(f"Invitations={ceil(1068 / 0.30)}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Lower=0.265
Upper=0.435
CaptureRate=0.9575
Percent=95.8
SE=0.0324
ME=0.0635
ME_points=6.4
p-hat=0.4209
SE=0.0178
Interval=(0.386, 0.456)
SE=0.0124
ME=0.0244
Interval=(0.526, 0.574)
Vaccine=(0.018, 0.042)
QC=(0.020, 0.052)
HKTransport=(0.593, 0.647)
Invitations=3560</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=SQRT(0.55*(1-0.55)/1600)</code> → approximately 0.0124.</li>
      <li><code>=1.96*SQRT(0.55*(1-0.55)/1600)</code> → approximately 0.0244.</li>
      <li><code>=0.55-0.0244</code> → approximately 0.526.</li>
      <li><code>=0.55+0.0244</code> → approximately 0.574.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> An online poll with n = 5,000 reports 75%. “Most people agree” is:</p>

    <ul>
      <li>supported — the sample size is large</li>
      <li>supported — the margin of error is small</li>
      <li>not supported — sample self-selected</li>
      <li>true by definition of a poll</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> not supported — sample self-selected.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas from Topic 2.6</strong></p>

    <ul>
      <li>Convert an estimate into an interval before making a population claim.</li>
      <li>A claim is supported only if it holds across the entire interval.</li>
      <li>Check sampling design before trusting the arithmetic.</li>
      <li>The 95% refers to the long-run performance of the method, not the probability attached to a single interval.</li>
      <li>Bias can invalidate a narrow interval just as easily as a wide one.</li>
    </ul>
  </div>

  <p>This closes Topic 2.6. You can now quantify sampling uncertainty and judge whether a population claim is supported. A different question stays with you from here on: even when the numbers are precise, should a particular use of them be trusted or acted upon? Precision is not permission. These ideas return later in <strong>7.6.1 What 95% refers to</strong> and <strong>7.8.2 Wilson interval</strong>.</p>

</section>
## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - The $400-expense example (322 of 765 adults said they could not meet a $400 expense) is a US Federal Reserve survey figure — labelled explicitly as a US example, keeping the same arithmetic (p-hat, SE, interval).
   - The Marist poll is a named US poll — labelled as such and named in the body.
   - All other examples are CUHK / Hong Kong settings (hall survey, commuting, penalty taker, Hong Kong transport).

2. **Equation boxes fixed**
   - The frozen source carries three equation boxes and ALL THREE ARE REAL MATHEMATICS — kept as mathematics in an Extension box in 2.6.3 (Core + Extension restructuring, 2026-12-15), each with its 'Say it' reading: Z = (p-hat − p)/SE is approximately standard normal; P(−1.96 ≤ Z ≤ 1.96) ≈ 0.95; and the rearrangement −1.96·SE ≤ p-hat − p ≤ 1.96·SE ⟺ p-hat − 1.96·SE ≤ p ≤ p-hat + 1.96·SE.
   - The folded 'EQUATION BLACKBOARD' shells in 2.6.1 and 2.6.2 hold prose, not maths, and were deleted. The margin formula ME ≈ 1.96 × √(p-hat(1 − p-hat)/n) appears inline in prose and in R code, never in an invented box.

3. **R code / workbench added**
   - The frozen source has no R code at all for this topic. All three subtopics now have runnable R code with exact output, a WebR workbench task, and a Python counterpart with Excel instructions.
   - 2.6.1: gym n = 120, x = 42, p-hat = 0.350, SE 0.0435, ME 0.0853, interval (0.265, 0.435); Marist poll p-hat = 0.66, n = 1,018, SE 0.0148, MOE95 0.0291, interval (0.631, 0.689), rough 1/√n = 0.0313; commute n = 600, 42%, count 252, SE 0.0201, MOE 0.0395, interval (0.381, 0.459).
   - 2.6.2: gym margin and bound; ME ≈ 1/√n figure (0.091/0.050/0.032/0.025); p-hat = 0.58, n = 400, SE 0.0247, ME 0.048, interval (0.532, 0.628); required n for ME 0.03 — worst case 1,068, p = 0.42 → 1,040; worst-case MOE table (0.0980/0.0490/0.0310/0.0196/0.0098); exercise n = 250, p-hat = 0.36, count 90, SE 0.0304, MOE 0.0595, interval (0.300, 0.420).
   - 2.6.3: hall interval 26.5%–43.5%; coverage rate 383/400 = 95.75% ≈ 95.8%; marketing SE 0.0324, ME 0.0635; $400 expense p-hat = 0.4209, SE 0.0178, interval (0.386, 0.456); Try 1 p-hat = 0.55, n = 1,600, SE 0.0124, ME 0.0244, interval (0.526, 0.574); majority-sorting intervals (0.532, 0.628), (0.471, 0.569), (0.588, 0.652); vaccine fever 24/800, interval (0.018, 0.042); QC defects 18/500, interval (0.020, 0.052); HK transport 744/1,200, interval (0.593, 0.647); invitations 1,068 at 30% response → 3,560.

4. **Readings dropped or left empty**
   - No readings from the DELETE list. OIS §5.1, OIS §5.2, LEV §6.2 and LEV §6.4 (all verified real) are kept as credits-section entries only (assembly); no author or source names appear in the lesson body, and no "Read:" or "Source:" lines exist anywhere in the body.
   - The jamovi-book adaptation credits are CREDIT-ONLY and stay in the credits location; jamovi is never named in the lesson body.

5. **Examples / figures / widgets kept**
   - Sample proportion (p-hat = x/n; count and n beside the percentage; proportion as a mean in disguise; p-hat almost never exactly p); gym worked example with truth 31.6% inside the interval; beads-in-a-jar analogy; parameters, point estimates and error with the sampling-error-vs-bias table; health (38/250 = 15.2%) and sports (17/20) examples.
   - Margin of error (ME ≈ 1.96 × √(p-hat(1 − p-hat)/n); SE as the wobble; 1.96 for ~95%; 1/√n bound; square-root law; what the margin does NOT cover); camera-on-a-tripod analogy; ME ≈ 1/√n figure; p-hat = 0.58, n = 400 worked example; elections example; n-and-p-hat sliders; n needed for ±3 points.
   - Population claims (whole-interval rule; majority rule; three pre-claim checks; scope-attached reporting; bridge box with Module 3/Module 4); gym 'about a third' worked example; 60-intervals figure (60 of 400, 383/400 = 95.75% ≈ 95.8%); fishing-net analogy; the three derivation equations with 'Say it' readings (now in an Extension box); $400 worked check; lab activity; elections and marketing examples; draw-a-sample-of-20 interactive (400 dots, sleep hours, μ = 6.73, seed 7); majority-claims sorting (all 4 rows). Week 2 remediation (2026-12-15): the 'Exercises 5.4 and 5.27' stub was removed — no exercise question data is recoverable (only the parts (a)–(g) description at frozen 2.6.txt line 494 and the credits line at line 500; nothing in deck T2_6).
   - 3× Try 1 and 3× Quick Check Q1 with answers, the 2.6.2 Ask-AI prompt with its three checks, the 2.6.1 parameter/point-estimate exercise.
   - Cross-references restored as explicit forward pointers: 2.6.1 → 6.2.1, 7.8.1; 2.6.2 → 7.6.3, 7.10.2; 2.6.3 → 7.6.1, 7.8.2.
   - Builds on 2.5 (bias is the error no calculation removes; 2.6 quantifies the sampling wobble) and closes the topic, handing on to 2.7 (precision is not permission).

6. **Anything uncertain**
   - The source does not expose hidden widget logic, hints, auto-marking rules or interactive behaviour. Only visible table structure, labels and teaching purpose were preserved. The draw-a-sample-of-20 interactive's visible text is not in the rendered source, so only its stated parameters (400 dots, sleep hours, μ = 6.73, seed 7) are described — no widget logic is invented.
   - **Number recomputed, recorded (do not silently fix):** the frozen source's marketing example says a survey of 200 customers finding 70% satisfied has 'a margin of about ±6.5 percentage points'. Recompute: SE = √(0.7 × 0.3 / 200) = 0.0324, ME = 1.96 × 0.0324 = 0.0635, i.e. about ±6.4 points, not 6.5. The rewrite uses the recomputed figure.
   - **Figure-caption check, recorded:** the 60-intervals figure shows 60 intervals but the text says 'Across 400 simulated samples … 95.8% of the intervals caught the truth' (383/400 = 95.75% ≈ 95.8%) — the figure is a 60-interval subset of the 400-sample simulation; the rewrite states that explicitly so the two numbers do not look contradictory.
   - The leading version's wording in the 2.5 split-ballot worked example is not in the rendered source; that flag belongs to 2.5, not this topic.
   - R output in this topic was verified by exact R semantics plus Python cross-check, because Rscript is absent on this VM incarnation.

7. **Core + Extension restructuring (2026-12-15, BRIEF.md §10)**
   - One Extension box in 2.6.3: "Why does “estimate ± 1.96 SE” work?" (the three derivation equations Z = (p̂ − p)/SE, P(−1.96 ≤ Z ≤ 1.96) ≈ 0.95, and the rearrangement to p̂ ± 1.96 SE, each with its 'Say it' reading). Prerequisite states the normal distribution and its 95% rule are developed in Module 3. The two 95%-interpretation paragraphs ("Roughly 95% of intervals constructed this way capture the true population value..." and "The 95% refers to the long-run performance of the method...") stay in the core, so the summary bullet on the 95% stays supported by core content; the "Where the margin comes from" callout (probability built in Module 3, interval derived in Module 4) stays in the core unchanged.
   - Repeated SE/ME boilerplate check: a sentence-level duplicate scan of the 2.6 body (sentences > 60 characters, code blocks excluded) found ZERO repeated sentences. The gym example's SE/ME/interval (0.0435 / 0.0853 / 26.5%–43.5%) is recomputed in 2.6.1, 2.6.2 and 2.6.3, but each time with a different teaching point (first computation, then margin and bound, then the whole-interval claim) — it is the deliberate shared-example thread, not literal boilerplate, so nothing was removed.
   - Word counts (body only, change notes excluded; same method): core 3,744 words, extension 186 words, total 3,930 words (before: 3,867; +63 is the box header). Core is still above the ~2,500-word guide: three subtopics, each with worked examples, R/Python/Excel and graded practice; the only Module-3-ahead material was the Z algebra, now boxed. No core substance was cut to chase the number.
   - All 2.6.3 numbers re-verified in Python in this pass (hall 42/120 → SE 0.0435, ME 0.0853, interval (0.265, 0.435); $400 expense 322/765 → p̂ = 0.4209, SE 0.0178, interval (0.386, 0.456); Try 1 p̂ = 0.55, n = 1,600 → SE 0.0124, ME 0.0244, interval (0.526, 0.574); 383/400 = 95.75% ≈ 95.8%; marketing SE 0.0324, ME 0.0635).
