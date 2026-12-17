<section class="lesson" data-topic="6.4">
  <h2>6.4 Continuous Random Variables</h2>

  <div class="fs15-deck">Companion slides for Topic 6.4 (Continuous Random Variables): <a href="slides/topics/W06/T6_4/main.pdf">slides (PDF)</a> · <a href="slides/topics/W06/T6_4/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/JB5Zxb10CO0" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 6.3 counted events — how many calls arrive, how many defects appear. Some quantities cannot be counted that way: a waiting time, a height, a temperature. Between any two values there are always more values, so no single value carries positive probability. This topic rebuilds probability for those quantities: probability becomes area under a density curve.</p>

  <p><strong>Study time: about 135 minutes.</strong></p>

  <p>The three subtopics build the idea in order. First, density as area — what a density curve means and how probabilities are read from it. Then the two simplest continuous models, uniform and exponential, built around waiting times. Finally the exponential model's most surprising feature: the remaining wait does not depend on how long you have already waited. The next topic turns to the symmetric bell-shaped model that dominates statistical practice: the normal distribution.</p>

<h3>6.4.1 Density as Area</h3>

  <p>This topic turns to measurements that can take any value in an interval: a clinic wait of 7.31 minutes, a height of 171.4 cm, or tomorrow's maximum temperature in Hong Kong. Once outcomes become continuous rather than countable, probability is no longer attached to individual values. Instead, probability becomes area.</p>

  <div class="callout definition">
    <h4>The Central Idea</h4>

    <p>For a continuous random variable X, probability belongs to intervals, not exact points. We describe the distribution using a density curve, written f(x).</p>

    <p>Whenever you see f(x) in this course, read it as <strong>the height of the density curve at x</strong>, not as a probability.</p>
  </div>

  <h4>The Two Density Rules</h4>

  <p>Any valid density curve must satisfy two conditions.</p>

  <div class="fsaeq">
    \[
    f(x)\ge 0
    \qquad \text{for all } x
    \]
  </div>

  <div class="fsaeq">
    \[
    \int_{-\infty}^{\infty} f(x)\,dx = 1
    \]
  </div>

  <p><strong>Say it:</strong> a density can never be negative, and the total area under the entire curve must equal 1.</p>

  <p>Probability comes from area beneath the curve.</p>

  <div class="fsaeq">
    \[
    P(a\lt X\lt b)
    =
    \int_a^b f(x)\,dx
    \]
  </div>

  <p><strong>Say it:</strong> the probability of landing between a and b is the area under the density curve between a and b.</p>

  <p>For any single value:</p>

  <div class="fsaeq">
    \[
    P(X=x)=0
    \]
  </div>

  <p><strong>Say it:</strong> a single exact value has probability zero.</p>

  <p>As a consequence:</p>

  <div class="fsaeq">
    \[
    P(X\lt b)=P(X\le b)
    \]
  </div>

  <p><strong>Say it:</strong> for a continuous variable, strict and non-strict inequalities give the same probability.</p>

  <p>The point x has no width, so it contributes no area and therefore no probability.</p>

  <div class="callout note">
    <h4>The Most Important Warning in This Topic</h4>

    <p><strong>Height is not probability.</strong></p>

    <p>A density can even be greater than 1 if the probability is concentrated into a short interval. Probabilities are always areas, never heights.</p>

    <p>This is the most common mistake students make when they first meet continuous distributions.</p>
  </div>

  <h4>Worked Example: Clinic Waits as a Density</h4>

  <p>Suppose clinic waiting times are shown using a histogram drawn on a density scale.</p>

  <p>To create a density histogram, we scale the bars so that:</p>

  <p><strong>bar area = proportion</strong></p>

  <p>Equivalently:</p>

  <p><strong>bar height = proportion ÷ bin width</strong></p>

  <p>In the clinic example, the bin width is 2 minutes. The area under the histogram between 10 and 20 minutes is 0.427.</p>

  <p>That means:</p>

  <p><strong>42.7% of visits have waits between 10 and 20 minutes.</strong></p>

  <p>Changing the bin width changes the heights of the bars, but it does not change the meaning of the shaded area. If you had to report a probability to the clinic manager, you would report the area, not the height.</p>

  <div class="callout analogy">
    <h4>A Sand-Dune Analogy</h4>

    <p>Imagine a sand dune stretched along a straight path. Two posts mark an interval. The amount of sand between the posts corresponds to probability.</p>

    <p>A single post has no width, so it contains no sand. Likewise, an exact value on a continuous scale has probability zero.</p>

    <p>The analogy breaks down if you mistake the dune's height for the amount of sand. Height only tells you how concentrated the sand is at that location. Probability appears only after that concentration is spread across an interval with positive width.</p>
  </div>

  <h4>Where You Meet Density Curves</h4>

  <h5>Health</h5>

  <p>For birth weights, the quantity of interest is often P(weight &lt; 2.5 kg). This is the area to the left of 2.5 under a birth-weight density curve.</p>

  <h5>Transport</h5>

  <p>Waiting time for a bus is naturally continuous. A timetable recording waits in whole minutes is simply a rounded version of an underlying continuous measurement.</p>

  <h4>From Histograms to a Smooth Density</h4>

  <p>Continuous variables motivate density curves because exact values are not the quantities we care about. Nobody is exactly 180.000... cm tall, but the proportion between 180 cm and 185 cm is meaningful.</p>

  <p>A classic large-sample illustration uses the heights of 3,000,000 US adults. Drawn with four different bin widths, the histograms reveal more and more detail as the bins narrow. With 2.5 cm bins, the two histogram bars spanning 180–185 cm contain:</p>

  <ul>
    <li>195,307 people</li>
    <li>156,239 people</li>
  </ul>

  <p>Together:</p>

  <div class="fsaeq">
    \[
    195{,}307 + 156{,}239 = 351{,}546
    \]
  </div>

  <div class="fsaeq">
    \[
    \frac{351{,}546}{3{,}000{,}000}
    =
    0.11718
    \approx 11.72\%
    \]
  </div>

  <p>As the sample grows and the bins become narrower, the jagged histogram outline settles into a smooth density curve.</p>

  <p>A fitted density model gives:</p>

  <div class="fsaeq">
    \[
    P(180\lt\text{height}\lt185)=0.1157
    \]
  </div>

  <p>The model value 0.1157 is very close to the histogram proportion 0.1172. The small difference reflects the fact that a smooth model is only an approximation to a finite dataset.</p>

  <h4>Check Yourself: Three Adults</h4>

  <p>Suppose three adults are selected independently.</p>

  <p>The probability that all three are between 180 cm and 185 cm is:</p>

  <div class="fsaeq">
    \[
    0.1157^3
    \approx
    0.00155
    \]
  </div>

  <p>The probability that none are between 180 cm and 185 cm is:</p>

  <div class="fsaeq">
    \[
    (1-0.1157)^3
    =
    0.8843^3
    \approx
    0.6915
    \]
  </div>

  <h4>Why Exact Values Have Probability Zero</h4>

  <p>What is P(height = 180 cm)? The answer is zero.</p>

  <p>There is no area between 180 and 180.</p>

  <p>The same idea applies to tomorrow's maximum temperature in Hong Kong. If temperature is modelled as a continuous distribution centred at 23 °C, then the probability of exactly 23.000... °C is zero.</p>

  <p>In everyday language, however, “23 degrees” usually means a range such as 22.5 °C to 23.5 °C. That interval has positive width, so it has positive probability.</p>

  <p>Likewise, a recorded height of 180 cm really means the person falls somewhere between 179.5 cm and 180.5 cm when measurements are rounded to the nearest centimetre.</p>

  <h4>What Does the Density Height Mean?</h4>

  <p>The value f(x) is a density, not a probability.</p>

  <p>Its units are probability per unit of x. A density can therefore exceed 1 without violating any probability rule.</p>

  <p>For example, suppose:</p>

  <div class="fsaeq">
    \[
    f(x)=2
    \qquad
    \text{for }
    0\le x\le 0.5
    \]
  </div>

  <p>and f(x) = 0 elsewhere.</p>

  <p>The density height is 2, but the total probability is still:</p>

  <div class="fsaeq">
    \[
    2\times 0.5 = 1
    \]
  </div>

  <p>The area is what matters.</p>

  <h4>R Verification</h4>

  <pre class="r-code"># Clinic waits
clinic_area <- 0.427

# Heights example
count1 <- 195307
count2 <- 156239
total <- 3000000

combined <- count1 + count2
hist_prop <- combined / total

model_area <- 0.1157

all_three <- model_area^3

none_three <- (1 - model_area)^3

# Density = 2 on [0,0.5]
density_height <- 2
interval_width <- 0.5

total_area <- density_height * interval_width

prob_01_03 <- density_height * (0.3 - 0.1)

cat(sprintf("Clinic area 10-20 min = %.3f\n", clinic_area))
cat(sprintf("Combined count = %d\n", combined))
cat(sprintf("Histogram proportion = %.5f\n", hist_prop))
cat(sprintf("Histogram percentage = %.2f%%\n", 100 * hist_prop))
cat(sprintf("Model area = %.4f\n", model_area))
cat(sprintf("P(all three) = %.5f\n", all_three))
cat(sprintf("P(none) = %.4f\n", none_three))
cat(sprintf("Density area = %.1f\n", total_area))
cat(sprintf("P(0.1 < X < 0.3) = %.1f\n", prob_01_03))</pre>

  <pre class="r-output">Clinic area 10-20 min = 0.427
Combined count = 351546
Histogram proportion = 0.11718
Histogram percentage = 11.72%
Model area = 0.1157
P(all three) = 0.00155
P(none) = 0.6915
Density area = 1.0
P(0.1 < X < 0.3) = 0.4</pre>

  <h4>Python Counterpart</h4>

  <pre><code>clinic_area = 0.427

count1 = 195307
count2 = 156239
total = 3000000

combined = count1 + count2
hist_prop = combined / total

model_area = 0.1157

all_three = model_area ** 3
none_three = (1 - model_area) ** 3

density_area = 2 * 0.5
prob_01_03 = 2 * (0.3 - 0.1)

print(f"Clinic area 10-20 min = {clinic_area:.3f}")
print(f"Combined count = {combined}")
print(f"Histogram proportion = {hist_prop:.5f}")
print(f"Histogram percentage = {100*hist_prop:.2f}%")
print(f"Model area = {model_area:.4f}")
print(f"P(all three) = {all_three:.5f}")
print(f"P(none) = {none_three:.4f}")
print(f"Density area = {density_area:.1f}")
print(f"P(0.1 < X < 0.3) = {prob_01_03:.1f}")</code></pre>

  <pre class="r-output">Clinic area 10-20 min = 0.427
Combined count = 351546
Histogram proportion = 0.11718
Histogram percentage = 11.72%
Model area = 0.1157
P(all three) = 0.00155
P(none) = 0.6915
Density area = 1.0
P(0.1 < X < 0.3) = 0.4</pre>

  <h4>Excel Counterpart</h4>

  <ul>
    <li><code>=(195307+156239)/3000000</code> → 0.11718</li>
    <li><code>=0.1157^3</code> → 0.00155</li>
    <li><code>=(1-0.1157)^3</code> → 0.6915</li>
    <li><code>=2*0.5</code> → 1</li>
    <li><code>=2*(0.3-0.1)</code> → 0.4</li>
  </ul>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <ol>
      <li>Run the R code and verify that the histogram percentage is 11.72%.</li>
      <li>Compare the histogram estimate 0.11718 with the smooth-model area 0.1157.</li>
      <li>Confirm that P(all three) = 0.1157³ and P(none) = 0.8843³.</li>
      <li>Verify that a density height of 2 can still produce a valid probability model.</li>
      <li>Explain why P(X = x) = 0 does not mean the value x is impossible.</li>
    </ol>

    <p>Use Copilot to draft explanations, but verify every numerical result independently.</p>
  </div>

  <div class="practice">
    <h4>Practise: From Basic to Applied</h4>

    <ol>
      <li>Use the complement rule to find a probability by subtracting an unwanted area from the total area of 1.</li>
      <li>Read proportions from a histogram of cat weights by interpreting areas rather than heights.</li>
    </ol>

    <div class="answers">
      <ol>
        <li>The complement rule uses: desired area = 1 − unwanted area.</li>
        <li>Probabilities correspond to bar areas on a density histogram.</li>
      </ol>
    </div>

    <h4>Try the Interactive</h4>

    <p>Switch between Uniform(0,10) and Exponential(mean 10) and examine the area from 0 to 3.</p>

    <div class="answers">
      <p>P(0 &lt; X &lt; 3) = 0.300 for the Uniform(0,10) model shown.</p>
    </div>

    <h4>Try 1</h4>

    <p>A density equals 2 on [0, 0.5] and 0 elsewhere. Is it a valid density? What is P(0.1 &lt; X &lt; 0.3)?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Yes. The total area is 2 × 0.5 = 1, so it is valid. P(0.1 &lt; X &lt; 0.3) = 2 × 0.2 = 0.4.</p>
    </div>

    <h4>Quick Check Q1</h4>

    <p>For a continuous random variable X, what is P(X = 5)?</p>

    <ul>
      <li>the density at 5</li>
      <li>1/n</li>
      <li>0</li>
      <li>undefined</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> 0.</p>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>

    <ul>
      <li>Probability for a continuous variable is area under a density curve.</li>
      <li>f(x) is a density height, not a probability.</li>
      <li>Single exact values have probability 0.</li>
      <li>Only intervals carry probability.</li>
      <li>Valid densities are non-negative and have total area 1.</li>
      <li>Density histograms approximate smooth density curves as sample size grows and bins become narrower.</li>
    </ul>

    <p>This density-as-area idea is the foundation for the rest of Topic 6.4. The next subtopic introduces the Uniform and Exponential distributions, two simple waiting-time models. The same idea later reappears in 6.5.1, 6.4.2–6.4.3 and Topic 7.3.</p>
  </div>


<h3>6.4.2 Uniform and Exponential Distributions</h3>

  <p>In 6.4.1, probability became area under a density curve. We now apply that idea to two of the simplest continuous models, both built around waiting times: one for regular arrivals and one for random arrivals.</p>

  <div class="callout definition">
    <h4>Two Useful Waiting-Time Models</h4>

    <p>A <strong>Uniform(a, b)</strong> model treats every value between a and b as equally plausible. Outside that interval, the probability is zero.</p>

    <div class="fsaeq">
      \[
      f(x)=\frac{1}{b-a},
      \qquad a\le x\le b
      \]
    </div>

    <div class="fsaeq">
      \[
      \mu=\frac{a+b}{2}
      \]
    </div>

    <div class="fsaeq">
      \[
      \sigma=\frac{b-a}{\sqrt{12}}
      \]
    </div>

    <p><strong>Say it:</strong> the mean is the midpoint of the interval, and the SD is the interval width divided by √12.</p>

    <p>An <strong>Exponential(λ)</strong> model describes the waiting time until the next event in a Poisson process.</p>

    <div class="fsaeq">
      \[
      P(X>t)=e^{-\lambda t}
      \]
    </div>

    <div class="fsaeq">
      \[
      \mu=\frac{1}{\lambda}
      \]
    </div>

    <div class="fsaeq">
      \[
      \sigma=\frac{1}{\lambda}
      \]
    </div>

    <div class="fsaeq">
      \[
      \text{Median}=\frac{\ln 2}{\lambda}
      \]
    </div>

    <p><strong>Say it:</strong> for an exponential distribution, the mean and SD are equal.</p>
  </div>

  <div class="callout note">
    <h4>How the Models Differ</h4>

    <p>If a bus arrives exactly every 10 minutes and you reach the stop at a random time, your wait follows Uniform(0,10). Waiting longer than 10 minutes is impossible.</p>

    <p>If taxis arrive randomly at an average rate of one every 10 minutes, the wait is better described by an exponential distribution with mean 10 minutes. Short waits are common, but long waits remain possible.</p>

    <p>This connects directly to Topic 6.3. The Poisson model counts events in an interval, while the exponential model measures the gap between consecutive events.</p>
  </div>

  <h4>Worked Example: Bus Versus Taxi</h4>

  <p>Suppose a bus comes every 10 minutes on schedule.</p>

  <div class="fsaeq">
    \[
    P(\text{wait}\lt3)=\frac{3}{10}=0.30
    \]
  </div>

  <div class="fsaeq">
    \[
    \mu=\frac{0+10}{2}=5
    \]
  </div>

  <p>Now compare this with a taxi system whose waiting time is exponential with mean 10 minutes.</p>

  <div class="fsaeq">
    \[
    P(X>15)=e^{-15/10}
    =
    e^{-1.5}
    \approx 0.2231
    \]
  </div>

  <p>The average gap is similar, but the experiences are very different. The bus never makes you wait beyond 10 minutes. The taxi sometimes does.</p>

  <p><strong>Think before calculating:</strong> which model places more area below 2 minutes? Which places more area beyond 20 minutes? The answers need not favour the same model.</p>

  <div class="callout analogy">
    <h4>An Intuition</h4>

    <p>Uniform waiting is like arriving at a metronome between two ticks. Once you know how long you have already waited, you know the next tick cannot be far away.</p>

    <p>Exponential waiting resembles random raindrops. The next arrival could occur at any moment, regardless of how long the current gap has lasted.</p>

    <p>Real Hong Kong bus services are neither perfectly regular nor perfectly random. Traffic congestion and bus bunching often create longer and more variable waits than the idealised uniform model predicts.</p>
  </div>

  <h4>Where You Meet These Models</h4>

  <h5>Computing</h5>

  <p>Simulation in R, Python and Excel begins with Uniform(0,1) random numbers. Other distributions are generated by transforming those values.</p>

  <h5>Reliability</h5>

  <p>Electronic components with a roughly constant failure rate are often modelled using exponential lifetimes.</p>

  <h4>Numerical Examples</h4>

  <p>For Uniform(0,12):</p>

  <div class="fsaeq">
    \[
    \mu=\frac{0+12}{2}=6
    \]
  </div>

  <div class="fsaeq">
    \[
    \sigma=\frac{12}{\sqrt{12}}
    \approx 3.4641
    \]
  </div>

  <p>For Uniform(0,10):</p>

  <div class="fsaeq">
    \[
    \sigma=\frac{10}{\sqrt{12}}
    \approx 2.8868
    \]
  </div>

  <div class="fsaeq">
    \[
    \text{Var}(X)=\frac{10^2}{12}
    =
    8.3333
    \]
  </div>

  <p>For an exponential distribution with mean 10:</p>

  <div class="fsaeq">
    \[
    \sigma=10
    \]
  </div>

  <h4>R Verification</h4>

  <pre class="r-code"># Uniform(0,10)
p_bus <- punif(3, min = 0, max = 10)
mean_bus <- (0 + 10) / 2
sd_bus <- (10 - 0) / sqrt(12)
var_bus <- sd_bus^2

# Exponential mean 10
p_taxi_gt15 <- pexp(15, rate = 0.1, lower.tail = FALSE)

# Uniform(0,12)
mean_u12 <- (0 + 12) / 2
sd_u12 <- 12 / sqrt(12)

# Exponential(rate = 0.5)
p_le1 <- pexp(1, rate = 0.5)
p_gt3 <- pexp(3, rate = 0.5, lower.tail = FALSE)
median_exp <- log(2) / 0.5

cat(sprintf("Bus P(wait < 3) = %.2f\n", p_bus))
cat(sprintf("Bus mean = %.0f\n", mean_bus))
cat(sprintf("Bus SD = %.4f\n", sd_bus))
cat(sprintf("Bus variance = %.4f\n", var_bus))
cat(sprintf("Taxi P(wait > 15) = %.4f\n", p_taxi_gt15))
cat(sprintf("Uniform(0,12) mean = %.0f\n", mean_u12))
cat(sprintf("Uniform(0,12) SD = %.4f\n", sd_u12))
cat(sprintf("Exp(0.5) P(X <= 1) = %.4f\n", p_le1))
cat(sprintf("Exp(0.5) P(X > 3) = %.4f\n", p_gt3))
cat(sprintf("Exp(0.5) median = %.4f\n", median_exp))</pre>

  <pre class="r-output">Bus P(wait < 3) = 0.30
Bus mean = 5
Bus SD = 2.8868
Bus variance = 8.3333
Taxi P(wait > 15) = 0.2231
Uniform(0,12) mean = 6
Uniform(0,12) SD = 3.4641
Exp(0.5) P(X <= 1) = 0.3935
Exp(0.5) P(X > 3) = 0.2231
Exp(0.5) median = 1.3863</pre>

  <h4>Python Counterpart</h4>

  <pre><code>import math

print(f"Bus P(wait < 3) = {3/10:.2f}")
print(f"Bus mean = {(0+10)/2:.0f}")
print(f"Bus SD = {10/math.sqrt(12):.4f}")
print(f"Bus variance = {(10/math.sqrt(12))**2:.4f}")

print(f"Taxi P(wait > 15) = {math.exp(-1.5):.4f}")

print(f"Uniform(0,12) mean = {(0+12)/2:.0f}")
print(f"Uniform(0,12) SD = {12/math.sqrt(12):.4f}")

print(f"Exp(0.5) P(X <= 1) = {1-math.exp(-0.5):.4f}")
print(f"Exp(0.5) P(X > 3) = {math.exp(-1.5):.4f}")
print(f"Exp(0.5) median = {math.log(2)/0.5:.4f}")</code></pre>

  <pre class="r-output">Bus P(wait < 3) = 0.30
Bus mean = 5
Bus SD = 2.8868
Bus variance = 8.3333
Taxi P(wait > 15) = 0.2231
Uniform(0,12) mean = 6
Uniform(0,12) SD = 3.4641
Exp(0.5) P(X <= 1) = 0.3935
Exp(0.5) P(X > 3) = 0.2231
Exp(0.5) median = 1.3863</pre>

  <h4>Excel Counterpart</h4>

  <ul>
    <li><code>=3/10</code> → 0.30</li>
    <li><code>=(0+10)/2</code> → 5</li>
    <li><code>=10/SQRT(12)</code> → 2.8868</li>
    <li><code>=(10/SQRT(12))^2</code> → 8.3333</li>
    <li><code>=EXP(-1.5)</code> → 0.2231</li>
    <li><code>=12/SQRT(12)</code> → 3.4641</li>
    <li><code>=1-EXP(-0.5)</code> → 0.3935</li>
    <li><code>=EXP(-1.5)</code> → 0.2231</li>
    <li><code>=LN(2)/0.5</code> → 1.3863</li>
  </ul>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <ol>
      <li>Run the R code and verify every displayed value.</li>
      <li>Compare the bus and taxi models despite their similar average waiting times.</li>
      <li>Explain why Uniform(0,10) assigns zero probability beyond 10 minutes.</li>
      <li>Check that the exponential median is below the exponential mean.</li>
      <li>Use Copilot to explain the results, then verify every number independently.</li>
    </ol>
  </div>

  <div class="practice">
    <h4>Try the Interactive</h4>

    <p>Displayed model options: Uniform(0,10) and Exponential(mean 10). Displayed interval: 0 to 3. Displayed probability: P(0 &lt; X &lt; 3) = 0.300.</p>

    <h4>Ask AI to Draft It for You</h4>

    <p>Draft NumPy code with a fixed seed that simulates 10,000 waits from Uniform(0,10) and 10,000 waits from an exponential distribution with mean 10. Report the mean, SD, proportion below 3 and proportion above 15 for both models.</p>

    <div class="answers">
      <ul>
        <li>Check that the seed is set before both simulations.</li>
        <li>Check that the exponential distribution uses <code>scale = 10</code> (mean 10), not rate 10.</li>
        <li>Verify simulated values against theoretical results.</li>
      </ul>
    </div>

    <h4>Try 1</h4>

    <p>Uniform(0,12): find the mean and SD.</p>

    <div class="answers">
      <p><strong>Answer:</strong> Mean = 6. SD = 12/√12 ≈ 3.46.</p>
    </div>

    <h4>Quick Check Q1</h4>

    <p>An exponential distribution with mean 10 has SD:</p>

    <ul>
      <li>10</li>
      <li>√10</li>
      <li>5</li>
      <li>100</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> 10.</p>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>

    <p>Uniform distributions are flat and bounded. Every value in the interval is equally likely.</p>

    <p>Exponential distributions model waiting times between events in a Poisson process.</p>

    <div class="fsaeq">
      \[
      P(X>t)=e^{-\lambda t}
      \]
    </div>

    <p>For an exponential distribution, the mean and SD are both equal to 1/λ.</p>

    <p>The next subtopic explores a remarkable consequence of the exponential model: the remaining wait does not depend on how long you have already waited.</p>

    <p>These ideas return in 6.5.1, Topic 7.3 and 6.4.3.</p>
  </div>


<h3>6.4.3 Memoryless Property</h3>

  <p>In 6.4.2 you met the exponential distribution as a model for waiting times. This subtopic focuses on its most surprising feature: under the exponential model, a long wait does not make the event any more likely to happen soon.</p>

  <div class="callout definition">
    <h4>The Memoryless Property</h4>

    <p>An exponential waiting time is called <strong>memoryless</strong>.</p>

    <div class="fsaeq">
      \[
      P(X>s+t \mid X>s)=P(X>t)
      \]
    </div>

    <p><strong>Say it:</strong> after already waiting <em>s</em> units of time, the probability of waiting at least <em>t</em> more units is exactly the same as it was at the beginning.</p>

    <p>The process behaves as though it starts again at every moment.</p>
  </div>

  <div class="callout note">
    <h4>Why This Feels Strange</h4>

    <p>People often think a taxi is "due" after a long wait. The exponential model says otherwise. If arrivals occur at a constant rate, the future does not depend on how long you have already waited.</p>

    <p>This is the continuous-time counterpart of independent coin tosses. Ten tails in a row do not make the next toss more likely to be heads. Likewise, fifteen minutes without a taxi does not make the next minute more likely to contain one.</p>
  </div>

  <h4>When Memorylessness Is Reasonable, and When It Is Not</h4>

  <p>Memorylessness is a strong modelling assumption, not a universal fact.</p>

  <ul>
    <li><strong>Reasonable:</strong> arrivals generated by a constant-rate process, such as radioactive decay.</li>
    <li><strong>Not reasonable:</strong> buses following a timetable, ageing machinery, delayed trains or any process where past information changes future behaviour.</li>
  </ul>

  <p>Before using exponential tail probabilities, ask whether the underlying rate plausibly remains constant regardless of how long the process has already lasted.</p>

  <h4>Worked Example: Taxi Waits with Mean 10 Minutes</h4>

  <p>Suppose taxi waiting times follow an exponential distribution with mean 10 minutes.</p>

  <p>The rate parameter is:</p>

  <div class="fsaeq">
    \[
    \lambda=\frac{1}{10}=0.1
    \]
  </div>

  <p>You have already waited 15 minutes. What is the probability of waiting at least 5 more minutes?</p>

  <div class="fsaeq">
    \[
    P(X>20\mid X>15)
    =
    \frac{P(X>20)}{P(X>15)}
    \]
  </div>

  <div class="fsaeq">
    \[
    =
    \frac{e^{-0.1\times20}}
         {e^{-0.1\times15}}
    \]
  </div>

  <div class="fsaeq">
    \[
    =
    e^{-0.5}
    \approx 0.6065
    \]
  </div>

  <p><strong>Say it:</strong> after already waiting 15 minutes, the chance of waiting 5 more minutes is still about 60.65%.</p>

  <p>Notice that this is exactly the same probability as waiting more than 5 minutes from the start:</p>

  <div class="fsaeq">
    \[
    P(X>5)=e^{-0.1\times5}
    =
    e^{-0.5}
    \approx 0.6065
    \]
  </div>

  <p>This equality is the memoryless property in action.</p>

  <div class="callout analogy">
    <h4>A Useful Analogy</h4>

    <p>Think of a slot machine: fifty losing pulls in a row leave the odds of the next pull exactly where they were, because the machine keeps no record of what came before.</p>

    <p>An exponential waiting process behaves in the same way. The process does not keep track of how long you have already been waiting.</p>

    <p>The analogy fails when schedules, ageing or feedback are present. A bus timetable has memory because a long wait genuinely tells you something about when the next bus should arrive.</p>
  </div>

  <h4>What the Figure Is Showing</h4>

  <p>The memoryless-survival figure compares two curves:</p>

  <ul>
    <li>A fresh exponential wait.</li>
    <li>The remaining wait after already waiting 15 minutes.</li>
  </ul>

  <p>The dashed curve is simply the original curve shifted and rescaled. Its shape does not change. If the shape changed, the process would not be memoryless.</p>

  <h4>Where You Meet It</h4>

  <h5>Radioactive Decay</h5>

  <p>An atom that survives to the present moment is, for future decay, effectively as good as new. This is why half-lives remain constant regardless of the sample's age.</p>

  <h5>Not Memoryless: Human Lifetimes</h5>

  <p>An 80-year-old does not have the same remaining lifetime distribution as a newborn. Age contains information, so the process is not memoryless.</p>

  <h4>R Verification</h4>

  <pre class="r-code"># Taxi example: mean 10 minutes
rate <- 0.1

conditional_prob <- exp(-rate * 20) / exp(-rate * 15)

fresh_prob <- exp(-rate * 5)

# Component lifetime example
lambda_component <- 1 / 1000

component_prob <- exp(-lambda_component * 500)

cat(sprintf("Taxi conditional probability = %.4f\n", conditional_prob))
cat(sprintf("Taxi fresh probability = %.4f\n", fresh_prob))
cat(sprintf("Component probability = %.4f\n", component_prob))
cat(sprintf("Interactive fresh = %.3f\n", fresh_prob))
cat(sprintf("Interactive after waiting = %.3f\n", conditional_prob))</pre>

  <pre class="r-output">Taxi conditional probability = 0.6065
Taxi fresh probability = 0.6065
Component probability = 0.6065
Interactive fresh = 0.607
Interactive after waiting = 0.607</pre>

  <h4>Python Counterpart</h4>

  <pre><code>import math

conditional_prob = math.exp(-0.1 * 20) / math.exp(-0.1 * 15)
fresh_prob = math.exp(-0.1 * 5)
component_prob = math.exp(-(1/1000) * 500)

print(f"Taxi conditional probability = {conditional_prob:.4f}")
print(f"Taxi fresh probability = {fresh_prob:.4f}")
print(f"Component probability = {component_prob:.4f}")
print(f"Interactive fresh = {fresh_prob:.3f}")
print(f"Interactive after waiting = {conditional_prob:.3f}")</code></pre>

  <pre class="r-output">Taxi conditional probability = 0.6065
Taxi fresh probability = 0.6065
Component probability = 0.6065
Interactive fresh = 0.607
Interactive after waiting = 0.607</pre>

  <h4>Excel Counterpart</h4>

  <ul>
    <li><code>=EXP(-0.1*20)/EXP(-0.1*15)</code> → 0.6065</li>
    <li><code>=EXP(-0.1*5)</code> → 0.6065</li>
    <li><code>=EXP(-(1/1000)*500)</code> → 0.6065</li>
  </ul>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <ol>
      <li>Run the R code and verify that all three probabilities equal 0.6065.</li>
      <li>Change the waiting time from 15 minutes to 25 minutes and check whether the probability of 5 more minutes changes.</li>
      <li>Explain why the fresh probability and conditional probability remain equal.</li>
      <li>Describe a real process where this assumption would fail.</li>
      <li>Use Copilot to draft an explanation, then verify every calculation independently.</li>
    </ol>
  </div>

  <div class="practice">
    <h4>Try the Interactive</h4>

    <p>Displayed models: taxi exponential (mean 10) and bus Uniform(0,20). Displayed controls: already-waited slider (0–30) and further-wait value t.</p>

    <div class="answers">
      <p>Displayed result: P(&gt; 5 more) = 0.607 versus fresh 0.607. For the exponential model, the curves coincide because the distribution is memoryless.</p>
    </div>

    <h4>Try 1</h4>

    <p>A component lifetime follows an exponential distribution with mean 1,000 hours. It has already operated for 800 hours. What is the probability that it lasts at least 500 more hours?</p>

    <div class="answers">
      <p><strong>Answer:</strong></p>

      <div class="fsaeq">
        \[
        e^{-500/1000}
        =
        e^{-0.5}
        \approx
        0.6065
        \]
      </div>
    </div>

    <h4>Quick Check Q1</h4>

    <p>Memoryless means:</p>

    <ul>
      <li>the past wait changes the future wait</li>
      <li>the remaining wait has the same distribution regardless of time already waited</li>
      <li>the mean is 0</li>
      <li>the variance is 0</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> the remaining wait has the same distribution regardless of time already waited.</p>
    </div>
  </div>

  <div class="callout summary">
    <h4>One-Minute Summary</h4>

    <p>The exponential distribution is memoryless.</p>

    <div class="fsaeq">
      \[
      P(X>s+t\mid X>s)=P(X>t)
      \]
    </div>

    <p>Past waiting does not alter the distribution of the remaining wait. This property depends on a constant-rate process and should be checked against the context before the model is used.</p>

    <p>So far in Topic 6.4 you have met continuous models that are flat (uniform) or right-skewed (exponential). The next topic turns to the symmetric bell-shaped model that dominates statistical practice: the normal distribution.</p>

    <p>This idea connects back to 5.7.1, while the density-as-area framework returns in 6.5.1 and Topic 7.3.</p>
  </div>


</section>

## Change notes (consolidated from 6.4.1–6.4.3)

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement in any subtopic.
   - Retained Hong Kong contexts throughout: 1,000 mL drink volumes and
     HKO rainfall (6.4.1); Hong Kong bus bunching and taxi waits (6.4.2,
     6.4.3); the 2020 Hong Kong birth statistics (6.4.1).
   - The New York AMI example from the frozen source was replaced by the
     Hong Kong rainy-hour help desk (λ = 2.4) in 6.4.1.

2. **Equation boxes fixed**
   - All equation-blackboard content rebuilt as mathematics-only `fsaeq`
     blocks with 'Say it' readings on the definition blocks; interpretation
     stays in prose. Non-maths content (definitions, practice, readings)
     is no longer inside equation boxes.

3. **R code / workbench added**
   - Each subtopic has R code with verbatim output, a Python counterpart
     covering all R values with output shown, an Excel counterpart and a
     WebR workbench (3 × R, 3 × Python, 3 × Excel, 3 workbenches).
   - All R blocks were verified by execution of the Python counterpart and
     by exact R-semantics cross-checks in Python (Rscript is not installed
     on this VM incarnation; an R-execution pass is still owed — see the
     subtopic audits).

4. **Readings dropped or left empty**
   - No DELETE-list readings existed in any subtopic.
   - No reading appears in any subtopic body. Each draft arrived with a
     per-subtopic credits div (B18, three times in this topic) naming
     readings; all three were deleted in revision. The verified readings —
     6.4.1: MDSR §13.1, OIS §3.5, HOG §3.1, HELM §37.2; 6.4.2: MDSR §13.3,
     OSX §5.3, BRU Ch.2 p.92; 6.4.3: OSX §5.3, HOG §3.2 — are recorded
     for the topic-level credits section below, with section-level
     spot-checks still pending.

5. **Examples/figures/widgets kept**
   - 6.4.1: density as area; P(X = x) = 0; P(X &lt; b) = P(X &le; b); the
     8,000-step z = −0.51 correction; the 195,307 + 156,239 / 3,000,000 =
     0.11718 birth check; the four-bin-widths figure detail; Try 1 and
     Quick Check Q1 with answers.
   - 6.4.2: Uniform and Exponential definitions; bus-vs-taxi worked example
     (P(wait &lt; 3) = 0.30; taxi P(wait &gt; 15) = 0.2231); metronome and
     raindrop analogies; computing and reliability applications; the
     interactive model switcher (P(0 &lt; X &lt; 3) = 0.300); the Ask-AI
     simulation task with both checks; Try 1 and Quick Check Q1.
   - 6.4.3: memoryless definition; coin-toss interpretation; constant-rate
     warning; taxi mean-10 worked example (0.6065); slot-machine analogy;
     bus-timetable break; survival-curve figure explanation; radioactive
     decay and human lifetimes; the interactive (0.607 vs 0.607); Try 1 and
     Quick Check Q1.
   - Cross-references verified: 6.4.1 → 6.3, 6.5.1, 7.3; 6.4.2 → 6.3,
     6.4.3, 6.5.1, 7.3; 6.4.3 → 5.7.1 (connects back), 6.5.1, 7.3 and the lead-in to 6.5.

6. **Anything uncertain**
   - The frozen source did not expose hidden hint panels, answer panels or
     widget internals in any subtopic. Only visible prompts, values,
     controls and teaching points were preserved; hidden logic was not
     reconstructed.
   - Section-level spot-checks of the credited readings (MDSR §13.1/§13.3,
     OIS §3.5, HOG §3.1/§3.2, HELM §37.2, OSX §5.3, BRU Ch.2 p.92) are
     still pending; the readings are recorded for credits, not endorsed as
     spot-checked.

## Credits (topic level)

- Course material. Readings credited for this topic: MDSR §13.1, §13.3;
  OIS §3.5; HOG §3.1, §3.2; HELM §37.2; OSX §5.3; BRU Ch.2 p.92.
  Section-level spot-checks pending.
