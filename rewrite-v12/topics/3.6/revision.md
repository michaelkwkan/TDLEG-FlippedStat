```html
<section class="lesson" data-topic="3.6">
  <h2>3.6 Standardisation and Shape</h2>

  <div class="fs15-deck">Companion slides for Topic 3.6 (Standardisation and Shape): <a href="slides/topics/W03/T3_6/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_6/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/n0LuiPgkCvY" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 3.5, the standard deviation gave us a measure of spread. In this lesson, the same standard deviation becomes a ruler. Once distances are measured in SDs, values from different variables can be compared directly. We then move from describing position to describing shape, using skewness and kurtosis to put numbers on patterns you first saw in Topic 3.2.</p>

  <p><strong>Study time: about 63 minutes (3.6.1 24 · 3.6.2 23 · 3.6.3 16).</strong></p>

  <h3>3.6.1 Z-Scores (24 min)</h3>

  <p>A raw value tells us little on its own. A mark of 72, a height of 183 cm and a commute of 60 minutes all use different scales. A z-score converts each value into a common unit: standard deviations from the mean.</p>

  <div class="callout definition">
    <p><strong>Z-score:</strong> the number of standard deviations a value lies above or below the mean.</p>
  </div>

  <div class="fsaeq">\[
  z=\frac{x-\bar{x}}{s}
  \]</div>

  <div class="fsaeq">\[
  Z=\frac{x-\mu}{\sigma}
  \]</div>

  <p>A positive z-score means the value is above the mean. A negative z-score means it is below the mean. A z-score of 0 means the value equals the mean.</p>

  <p>The SDs cancel the original units, so z-scores are unit-free. This makes comparisons possible across different variables.</p>

  <h4>Worked Example: Statistics Mark</h4>

  <p>A student scores 72 in Statistics. The class mean is 60 and the SD is 8.</p>

  <div class="fsaeq">\[
  z=\frac{72-60}{8}=1.5
  \]</div>

  <p>The score is 1.5 standard deviations above the class mean.</p>

  <h4>Worked Example: Height</h4>

  <p>A height of 183 cm comes from a population with mean 171 cm and SD 6 cm.</p>

  <div class="fsaeq">\[
  z=\frac{183-171}{6}=2.00
  \]</div>

  <p>The value lies exactly two SDs above the mean. Under a normal model, approximately 2.28% of observations exceed this value, giving percentile 97.7.</p>

  <div class="callout figure">
    <p><strong>Widget:</strong> z-scale slider (mean 171, SD 6, x = 183). Display z = 2.00, P(X &gt; 183) = 0.0228 and percentile 97.7. Excel equivalent: <code>=1-NORM.DIST(183,171,6,TRUE)</code>.</p>
  </div>

  <h4>Hong Kong District Example</h4>

  <p>The 18 official 2025 district median monthly household incomes have mean HK$31,844 and sample SD HK$6,121.</p>

  <p>Central and Western: HK$45,000.</p>

  <div class="fsaeq">\[
  z=\frac{45000-31844}{6121}=2.15
  \]</div>

  <p>Kwun Tong: HK$24,900.</p>

  <div class="fsaeq">\[
  z=\frac{24900-31844}{6121}=-1.13
  \]</div>

  <p>Central and Western is more unusual because its distance from the mean is larger on the z-scale.</p>

  <h4>When Percentiles Are Not Enough</h4>

  <p>Suppose a grumpiness questionnaire has mean 17 and SD 5. A score of 35 gives:</p>

  <div class="fsaeq">\[
  z=\frac{35-17}{5}=3.6
  \]</div>

  <p>In a sample of 1,000,000 people, only 159 score at least this high. The score lies in the top 0.016%.</p>

  <p>A percentile ranking works well in large samples, but it becomes coarse at the extremes. In a sample of only 1,000 people, both a score of 35 and a score of 45 might simply appear as “highest in the sample”. The z-score still distinguishes between them.</p>

  <h4>Comparing Different Variables</h4>

  <p>An extraversion score of 2 on a 24-item scale has mean 13 and SD 4.</p>

  <div class="fsaeq">\[
  z=\frac{2-13}{4}=-2.75
  \]</div>

  <p>Compared with the grumpiness score (z = 3.6), the person is unusually introverted and unusually grumpy, but more extreme on the grumpiness scale.</p>

  <p>Remember that comparable positions do not make the variables themselves interchangeable.</p>

  <h4>Comparing Across Different Tests</h4>

  <p>The classic textbook comparison — Ann on the SAT, Tom on the ACT — asks who did better when the two tests use different scales. The SAT has mean 1100 and SD 200; the ACT has mean 21 and SD 6; both distributions are close to normal. Standardise each score inside its own distribution and compare the z-scores: the larger z did better relative to the candidates on their own test. This is the OpenIntro Statistics textbook example, kept labelled as such and never presented as Hong Kong data; the worked scores sit in the interactive.</p>

  <p>Z-scores travel well beyond examinations. In children's growth, a height-for-age z-score of −2 flags possible stunting. In sport, a sprinter's 100 m time and a high jumper's height can be compared through z-scores within each event, asking in each case how far the performance sits from the typical competitor in that event — remembering that a faster time is the better result.</p>

  <h4>Additional Examples</h4>

  <ul>
    <li>x = 5.19, mean = 3, SD = 2 gives z = 1.095 ≈ 1.10.</li>
    <li>Possum head length 95.4 mm (mean 92.6 mm, SD 3.6 mm): z = 0.78.</li>
    <li>Possum head length 85.8 mm (mean 92.6 mm, SD 3.6 mm): z = −1.89.</li>
    <li>Exam A (synthetic), score 78 (mean 65, SD 8): z = (78 − 65) / 8 = 1.625 ≈ 1.63.</li>
    <li>Exam B (synthetic), score 82 (mean 74, SD 10): z = (82 − 74) / 10 = 0.80.</li>
    <li>Journey A (synthetic), 38 minutes (mean 32 minutes, SD 3 minutes): z = (38 − 32) / 3 = 2.00.</li>
    <li>Journey B (synthetic), 45 minutes (mean 40 minutes, SD 2 minutes): z = (45 − 40) / 2 = 2.50.</li>
    <li>Sleep 9.0 h (mean 6.91 h, SD 0.83 h): z = 2.52.</li>
    <li>Sleep 5.2 h (mean 6.91 h, SD 0.83 h): z = −2.06.</li>
    <li>Corrected steps example: (8000 − 9111)/2162 = −0.5139, so z = −0.51.</li>
  </ul>

  <pre class="r-code"># District incomes
mean_income <- 31844
sd_income <- 6121

(45000 - mean_income)/sd_income
(24900 - mean_income)/sd_income

# Height example
(183 - 171)/6

# Steps correction
(8000 - 9111)/2162</pre>

  <pre class="r-output">[1] 2.149322
[1] -1.134455
[1] 2
[1] -0.513876</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Calculate z-scores for the district-income example, the height example and the corrected steps example. Print the mean and SD used in every calculation.</p>
    <p><strong>Python:</strong> Create a <code>z_score</code> column and print the mean and sample SD (<code>ddof=1</code>) used.</p>
    <p><strong>Excel:</strong> Use <code>STANDARDIZE(x, mean, sd)</code> and verify one result by hand.</p>
  </div>

  <div class="practice">
    <p><strong>Ask AI:</strong> Draft code that computes z-scores and prints the mean and SD used so one value can be checked manually.</p>

    <p><strong>Try 1:</strong> Height 183 cm, mean 171 cm, SD 6 cm. Find z.</p>

    <p><strong>Quick Check Q1:</strong> What does z = −1.5 mean?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> z = 2.00.</p>
      <p><strong>Quick Check Q1:</strong> The value is 1.5 SDs below the mean.</p>
    </div>
  </div>

  <div class="callout note">
    <p><strong>Practise: from basic to applied.</strong> Complete the z-score parts now. Parts that ask for percentiles or "what percentage did better" need areas under the normal curve, so come back to them after Topic 6.5.2. The notation N(μ, σ²) means "normal with mean μ and variance σ²", so the SD is the square root of the second entry; where a worked example writes a shorthand such as N(171, 6), read the second number as the SD and translate it to N(171, 6²) in slide notation.</p>
  </div>

  <h3>3.6.2 Skewness (23 min)</h3>

  <p>The rough interpretation of a z-score depends on shape. Topic 3.5 introduced the idea that values beyond two SDs are often unusual. That guideline works best when the distribution is reasonably symmetric. Skewness measures how far a distribution departs from symmetry.</p>

  <div class="callout definition">
    <p><strong>Positive skew:</strong> longer right tail.</p>
    <p><strong>Negative skew:</strong> longer left tail.</p>
    <p><strong>Near zero:</strong> approximately symmetric.</p>
  </div>

  <p>A quick clue is the relationship between the mean and median.</p>

  <ul>
    <li>Mean &gt; median often suggests right skew.</li>
    <li>Mean &lt; median often suggests left skew.</li>
  </ul>

  <p>This is only a clue. Always check the histogram as well.</p>

  <h4>Clinic Waits</h4>

  <p>The clinic-wait dataset has mean 12.27 minutes and median 10.7 minutes.</p>

  <p>The mean exceeds the median, suggesting a longer right tail. A small number of long waits pull the mean upward.</p>

  <div class="callout figure">
    <p><strong>Widget:</strong> Mean–median–mode line-order visual showing how right skew pulls the mean furthest toward the tail.</p>
  </div>

  <p>Moment skewness is built from cubed deviations.</p>

  <div class="fsaeq">\[
  m_2=\frac{1}{n}\sum_{i=1}^{n}(x_i-\bar{x})^2
  \]</div>

  <div class="fsaeq">\[
  m_3=\frac{1}{n}\sum_{i=1}^{n}(x_i-\bar{x})^3
  \]</div>

  <div class="fsaeq">\[
  g_1=\frac{m_3}{m_2^{3/2}}
  \]</div>

  <div class="fsaeq">\[
  G_1=\frac{\sqrt{n(n-1)}}{n-2}g_1
  \]</div>

  <p>Cubing preserves signs, so whichever tail is longer contributes more heavily.</p>

  <h4>Examples</h4>

  <ul>
    <li>Sleep data: skewness = 0.06.</li>
    <li>Quiz data: skewness = −0.51.</li>
    <li>Counterexample dataset: skewness = 0.75.</li>
    <li>AFL margins: skewness = 0.780, standard error = 0.183.</li>
  </ul>

  <p>The AFL margins show moderate right skew. The histogram from Topic 3.2 confirms the longer right tail. With small samples the figure is jumpy, so the histogram matters as much as the number.</p>

  <h4>Small-Data Example</h4>

  <p>For the dataset 1, 2, 3, 3, 5, 6, 7, 9:</p>

  <ul>
    <li>n = 8</li>
    <li>mean = 4.5</li>
    <li>median = 4</li>
    <li>s = 2.7255</li>
    <li>z-scores (sample SD as divisor): −1.28, −0.92, −0.55, −0.55, 0.18, 0.55, 0.92, 1.65</li>
    <li>m₂ = 6.5</li>
    <li>m₃ = 5.625</li>
    <li>g₁ = 0.3394 ≈ 0.34</li>
    <li>G₁ = 0.4233 ≈ 0.42</li>
   </ul>

  <p>The symmetric dataset 1, 2, 3, 4, 5 has g₁ = 0.</p>

  <pre class="r-code">x <- c(1,2,3,3,5,6,7,9)

n <- length(x)
m2 <- mean((x-mean(x))^2)
m3 <- mean((x-mean(x))^3)

g1 <- m3/(m2^(3/2))
G1 <- sqrt(n*(n-1))/(n-2)*g1

c(m2=m2,m3=m3,g1=g1,G1=G1)

# z-scores use the sample SD (divisor n - 1) as divisor
round((x-mean(x))/sd(x), 2)</pre>

  <pre class="r-output">       m2        m3        g1        G1
6.5000000 5.6250000 0.3394318 0.4233458
[1] -1.28 -0.92 -0.55 -0.55  0.18  0.55  0.92  1.65</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Compute skewness for the small dataset, then remove the value 9 and compare the result.</p>
    <p><strong>Python:</strong> Report n, mean, median and skewness before and after removing the largest observation.</p>
    <p><strong>Excel:</strong> Use <code>SKEW()</code> and compare with the histogram.</p>
  </div>

  <div class="practice">
    <p><strong>Ask AI:</strong> Draft code that reports n, mean, median and skewness alongside a histogram, and then recalculates skewness after removing the largest observation.</p>

    <p><strong>Try 1:</strong> Mean = 45, median = 52. What direction of skew is likely?</p>

    <p><strong>Quick Check Q1:</strong> Positive skewness indicates what?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> Likely left skew.</p>
      <p><strong>Quick Check Q1:</strong> A longer right tail.</p>
    </div>
  </div>

  <h3>3.6.3 A Descriptive Look at Kurtosis (16 min)</h3>

  <p>Two distributions can share the same mean, SD and even skewness, yet differ in how often extreme values occur. Kurtosis focuses on tail behaviour.</p>

  <div class="callout definition">
    <p><strong>Excess kurtosis</strong> compares tail heaviness with the normal distribution. A normal distribution has excess kurtosis 0.</p>
  </div>

  <p>Kurtosis is primarily about tails, not about how sharp the centre peak looks.</p>

  <div class="fsaeq">\[
  m_4=\frac{1}{n}\sum_{i=1}^{n}(x_i-\bar{x})^4
  \]</div>

  <div class="fsaeq">\[
  b_2=\frac{m_4}{m_2^2}
  \]</div>

  <div class="fsaeq">\[
  g_2=b_2-3
  \]</div>

  <div class="fsaeq">\[
  G_2=\frac{n-1}{(n-2)(n-3)}\left((n+1)g_2+6\right)
  \]</div>

  <h4>Small-Data Example</h4>

  <p>For 1, 2, 3, 3, 5, 6, 7, 9:</p>

  <ul>
    <li>m₄ = 81.6875</li>
    <li>b₂ = 1.9334 ≈ 1.93</li>
    <li>Excess kurtosis g₂ = −1.0666 ≈ −1.07</li>
  </ul>

  <h4>Rainfall: One Storm Day</h4>

  <p>Twelve valid daily rainfall totals (mm) — 0, 0, 1, 2, 2, 3, 4, 5, 6, 8, 12, 68 — have mean 9.25 mm and median 3.5 mm, with sample SD 18.83 mm. The single storm day of 68 mm has z = 3.12; the moment skewness is 2.84 and the excess kurtosis 6.42. One extreme observation stretches the mean away from the median and fattens the tail at the same time — the shape story of this chapter in a single dataset.</p>

  <h4>Normal Versus Heavy Tails</h4>

  <p>The Laplace curve here is the standardised Laplace, with scale b = 1/√2 and variance 1 — the same convention Topic 3.2 used — so the two curves are directly comparable.</p>

  <ul>
    <li>Density at 0: normal 0.399, Laplace 0.707.</li>
    <li>Density at 3: normal 0.0044, Laplace 0.0102.</li>
    <li>P(Z &gt; 3): normal 0.0013, Laplace 0.0072.</li>
    <li>Tail ratio ≈ 5.3×.</li>
    <li>Excess kurtosis: normal 0, Laplace 3.</li>
  </ul>

  <div class="callout figure">
    <p><strong>Widget:</strong> Tail-zoom comparison showing which curve allocates more probability beyond four SDs.</p>
  </div>

  <p>The AFL margins dataset has excess kurtosis 0.101 with standard error 0.364. This is close to the normal benchmark, suggesting tails that are not dramatically heavier than normal.</p>

  <p>Heavy tails matter in practice. Financial returns, insurance claims and extreme weather losses are all situations where rare events can dominate outcomes.</p>

  <pre class="r-code">x <- c(1,2,3,3,5,6,7,9)
m2 <- mean((x-mean(x))^2)
m4 <- mean((x-mean(x))^4)
b2 <- m4/(m2^2)
g2 <- b2 - 3

c(m4=m4,b2=b2,excess_kurtosis=g2)</pre>

  <pre class="r-output">             m4              b2 excess_kurtosis
      81.687500        1.933432       -1.066568</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Compute kurtosis for the small dataset and then replace 9 with 68. Observe how strongly fourth powers react to extreme observations.</p>
    <p><strong>Python:</strong> Compute kurtosis and excess kurtosis, stating which definition is used.</p>
    <p><strong>Excel:</strong> Compare the histogram before and after adding an extreme value.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1:</strong> Daily returns have excess kurtosis 6. What does this mean in plain language?</p>

    <p><strong>Quick Check Q1:</strong> What does high kurtosis mainly describe?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> Extreme gains and losses occur more often than a normal model would predict.</p>
      <p><strong>Quick Check Q1:</strong> The tails of the distribution.</p>
    </div>
  </div>

  <div class="callout summary">
    <p>Z-scores standardise position. Skewness measures asymmetry. Kurtosis measures tail heaviness. Together they turn the visual language of shape from Topic 3.2 into numerical summaries that can be reported, compared and checked.</p>
  </div>

  <p>Before moving on, notice a hidden assumption behind every mean, SD, z-score and shape statistic in this chapter: which rows were actually included? Topic 3.7 asks that question directly by treating missing data as a decision rather than a technical nuisance.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Hong Kong district-income example expanded and used as the primary applied example.
   - Finance, health and education applications written in Hong Kong-neutral or Hong Kong-relevant terms.
   - SAT/ACT example was not presented as a main teaching example; retained only as a referenced textbook illustration implied by the packet and not reintroduced as Hong Kong data.
   - Possum head-length example retained as a clearly non-Hong-Kong textbook measurement example because the supplied numbers are tied to that dataset.

2. **Equation boxes fixed**
   - All equation boxes contain mathematics only:
     - Sample and population z-score formulas.
     - Moment definitions \(m_2, m_3, m_4\).
     - Skewness \(g_1\), adjusted skewness \(G_1\).
     - Kurtosis \(b_2\), excess kurtosis \(g_2\), adjusted kurtosis \(G_2\).
   - Interpretations moved into prose and callouts.

3. **R code / workbench added**
   - Added R code for:
     - District-income z-scores.
     - Height example.
     - Corrected steps example (z = −0.51 recomputed).
     - Moment skewness and adjusted skewness.
     - Kurtosis and excess kurtosis.
   - Added WebR, Python and Excel counterparts.
   - Explicitly named Excel `STANDARDIZE()`.

4. **Readings**
   - No DELETE-list readings for this topic.
   - Readings not reproduced in the lesson body.
   - Reading references left for credits-section handling.

5. **Examples / figures / widgets kept**
   - Statistics mark example (72, mean 60, SD 8, z = 1.5).
   - Height example (183 cm, z = 2.00, percentile 97.7, tail probability 0.0228).
   - Grumpiness example (z = 3.6; 159 in 1,000,000; top 0.016%).
   - Extraversion example (z = −2.75).
   - Hong Kong district incomes (Central and Western z = 2.15; Kwun Tong z = −1.13).
   - Possum head-length z-scores.
   - x = 5.19 example (z = 1.10).
   - Clinic waits (mean 12.27 > median 10.7).
   - AFL skewness 0.780 and SE 0.183.
   - Sleep 0.06, quiz −0.51, counterexample 0.75.
   - Small-data z-scores (-1.28 to 1.65), moments, skewness and kurtosis values.
   - SAT/ACT comparison, explicitly labelled as the classic OpenIntro Statistics textbook example (SAT mean 1100, SD 200; ACT mean 21, SD 6).
   - Rainfall example (12 valid values; storm day 68 mm, z = 3.12; skewness 2.84; excess kurtosis 6.42).
   - "Practise: from basic to applied" sequencing note (percentile parts return after Topic 6.5.2) and the N(μ, σ²) notation note (N(171, 6) reads as SD 6, i.e. N(171, 6²) in slide notation).
   - Children's-growth (height-for-age z = −2 flags possible stunting) and sprinter-vs-high-jumper applications.
   - Normal versus Laplace tail comparison.
   - Exam, journey and sleep z-score examples.
   - Rainfall outlier context preserved in shape discussion.
   - z-scale slider widget.
   - Mean/median/mode skew widget.
   - Tail-zoom kurtosis widget.
   - All required Ask-AI tasks, Try 1 items and Quick Check Q1 items.

7. **Revision (Muse patch, 2026-12-15)**
   - The Claude revision call could not run: the gateway returned HTTP 429 (account rate-limited) on the Sonnet attempt, so Muse applied the audit fixes directly to this file per the coordinator's fallback rule (as for Topic 3.3).
   - Study time added (24 / 23 / 16 min, total 63 min).
   - Laplace convention named explicitly (standardised Laplace, b = 1/√2, variance 1); possum and sleep examples given their mean/SD context; 3.6.3 R block made self-contained.

6. **Uncertainties**
   - The packet supplied verified outputs but not the underlying district-income file or AFL raw data. Numerical examples were therefore preserved from the packet rather than recomputed from source files.
   - Interactive widget internals and hidden answers were not reconstructed, following packet instructions.