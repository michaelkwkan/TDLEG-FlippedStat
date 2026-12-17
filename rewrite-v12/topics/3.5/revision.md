```html
<section class="lesson" data-topic="3.5">
  <h2>3.5 Measures of Spread</h2>

  <div class="fs15-deck">Companion slides for Topic 3.5 (Measures of Spread): <a href="slides/topics/W03/T3_5/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_5/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/M5z7-ymj96Q" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 3.4, we used quartiles and boxplots to locate values within a distribution. We now complete the other half of the description. A centre tells us where a distribution sits. A measure of spread tells us how tightly the values cluster around that centre, or how widely they are scattered.</p>

  <p><strong>Study time: about 48 minutes (3.5.1 48).</strong></p>

  <p>This matters because two datasets can share the same mean or median and still tell completely different stories. A good statistical description therefore reports a centre–spread pair, together with the sample size n and a brief comment about shape.</p>

  <h3>3.5.1 Range, IQR, Variance, Standard Deviation with n and n − 1 Divisors, Coefficient of Variation (48 min)</h3>

  <p><strong>Spread</strong> measures how far observations lie from one another or from a chosen centre. The most common measures are the range, the interquartile range (IQR), the variance, the standard deviation (SD) and the coefficient of variation (CV).</p>

  <div class="callout definition">
    <p><strong>Range</strong>: largest value − smallest value.</p>
    <p><strong>IQR</strong>: Q3 − Q1, the spread of the middle 50% of the data.</p>
    <p><strong>Variance</strong>: average squared deviation from the mean.</p>
    <p><strong>Standard deviation</strong>: square root of the variance, expressed in the original units.</p>
    <p><strong>Coefficient of variation (CV)</strong>: SD ÷ mean, often expressed as a percentage.</p>
  </div>

  <p>Before introducing variance and SD, notice a problem. If we simply average the deviations from the mean, the positive and negative deviations always cancel. The result is always zero, no matter how spread out the data are.</p>

  <p>One solution is to ignore signs and use absolute deviations. Another is to square the deviations. The second approach leads to variance and SD, which are among the most widely used statistics in data analysis.</p>

  <h4>Range and IQR</h4>

  <p>The range uses only the smallest and largest observations. For the Australian Football League textbook dataset of 176 winning margins, the smallest margin is 0 points and the largest is 116 points, so the range is 116 points.</p>

  <p>The range is simple, but it is highly sensitive to unusual values because only two observations determine it.</p>

  <p>The IQR is more resistant. It uses the middle half of the data rather than the extremes. For the AFL margins dataset, the IQR is 37.25 points. This is the same quantity represented by the width of the box in the boxplot from Topic 3.4.</p>

  <h4>Building Variance and Standard Deviation</h4>

  <p>Consider the first five AFL margins: 56, 31, 56, 8 and 32. Their mean is 36.6 points.</p>

  <p>The deviations from the mean are 19.4, −5.6, 19.4, −28.6 and −4.6. Their sum is zero.</p>

  <p>If we ignore the signs, we obtain the average absolute deviation (AAD).</p>

  <div class="fsaeq">\[
  \mathrm{AAD}(X)=\frac{1}{N}\sum_{i=1}^{N}|X_i-\bar X|
  =\frac{19.4+5.6+19.4+28.6+4.6}{5}
  =15.52
  \]</div>

  <p>The AAD can be interpreted as a typical distance from the mean, with every observation contributing in direct proportion to its distance.</p>

  <p>The variance takes a different route by squaring the deviations.</p>

  <div class="fsaeq">\[
  \mathrm{Var}(X)=\frac{1}{N}\sum_{i=1}^{N}(X_i-\bar X)^2
  =\frac{376.36+31.36+376.36+817.96+21.16}{5}
  =324.64
  \]</div>

  <p>Squaring removes negative signs and gives extra weight to large deviations. A deviation that is ten times larger contributes one hundred times as much to the variance.</p>

  <p>Variance is measured in squared units, which are difficult to interpret directly. Taking the square root returns us to the original units.</p>

  <div class="fsaeq">\[
  s^2=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)^2,
  \qquad
  s=\sqrt{s^2}
  \]</div>

  <p>This square root is the <strong>sample standard deviation</strong>.</p>

  <div class="callout note">
    <p><strong>Why n − 1?</strong> When a dataset is treated as a sample from a larger population, dividing by n systematically underestimates population variability. Dividing by n − 1 corrects most of this bias. This is why R's <code>sd()</code>, Excel's <code>STDEV.S</code> and pandas <code>std(ddof=1)</code> use n − 1 by default.</p>
  </div>

  <h4>How Large Is the n − 1 Correction?</h4>

  <p>The correction matters most for small samples. The multiplicative increase in the SD is about 41.4% at n = 2, 15.5% at n = 4, 6.9% at n = 8, 2.6% at n = 20 and only 0.5% at n = 100.</p>

  <p>As sample size grows, the difference between n and n − 1 becomes negligible.</p>

  <div class="callout figure">
    <p><strong>Figure:</strong> n − 1 correction curve. The extra in s falls from 41.4% at n = 2 to 15.5% at n = 4, 6.9% at n = 8, 2.6% at n = 20 and 0.5% at n = 100.</p>
  </div>

  <h4>Worked Example: Eight Values</h4>

  <p>Consider the dataset 1, 2, 3, 3, 5, 6, 7, 9.</p>

  <ul>
    <li>Mean = 4.5</li>
    <li>Median = 4</li>
    <li>Range = 8</li>
    <li>Sum of squared deviations (SS) = 52</li>
    <li>Σx² = 214</li>
    <li>n × mean² = 162</li>
  </ul>

  <p>The quartile convention matters. Using the type 7 (linear interpolation) convention gives IQR = 3.5, while the type 6 (exclusive) convention gives IQR = 4.5. This is another reminder to state the convention when software outputs differ.</p>

  <p>Using n − 1:</p>

  <ul>
    <li>s² = 52 / 7 = 7.43</li>
    <li>s = 2.73</li>
    <li>CV = 2.73 / 4.5 = 60.6%</li>
  </ul>

  <p>Using n:</p>

  <ul>
    <li>σ² = 52 / 8 = 6.50</li>
    <li>σ = 2.55</li>
  </ul>

  <p>Check it yourself with a second set: the values 2, 4, 4, 4, 5, 5, 7, 9 have mean 5, Σx² = 232, SS = 32, s = 2.14 (divisor n − 1) and σ = 2 (divisor n). And rescaling works the same way for an SD: a set of marks with SD 12, rescaled by a factor of 0.8, has SD 12 × 0.8 = 9.6.</p>

  <h4>Same Centre, Different Spread</h4>

  <p>The following two groups have the same mean of 65.</p>

  <ul>
    <li>Group 1: 62, 64, 65, 66, 68</li>
    <li>Group 2: 45, 55, 65, 75, 85</li>
  </ul>

  <p>Yet their spreads are very different.</p>

  <ul>
    <li>Group 1: range = 6, variance = 5, s = 2.24</li>
    <li>Group 2: range = 40, variance = 250, s = 15.81</li>
  </ul>

  <p>Reporting only the mean would hide this difference completely.</p>

  <div class="callout figure">
    <p><strong>Figure:</strong> Two score-group comparison. Both distributions have centre 65, but Group 2 is much more dispersed. Keep this figure as the visual demonstration that centre alone is not enough.</p>
  </div>

  <div class="callout figure">
    <p><strong>Widget:</strong> Squared-deviations switcher. Students identify which observation contributes most to the SD and observe how squaring gives extreme observations extra influence.</p>
  </div>

  <h4>Rescaling and Standard Deviation</h4>

  <p>Standard deviations scale with multiplication. If temperatures measured in °C have SD 3°C, then converting to Fahrenheit multiplies every deviation by 1.8.</p>

  <div class="fsaeq">\[
  s_F = 1.8\times 3 = 5.4^\circ F
  \]</div>

  <p>Hong Kong weather reports normally use °C, but the arithmetic illustrates an important property: multiplying all values by a constant multiplies the SD by the same constant.</p>

  <h4>Coefficient of Variation</h4>

  <p>An SD of 5 can be large or small depending on the scale of the variable. The coefficient of variation solves this problem by expressing spread relative to the mean.</p>

  <div class="fsaeq">\[
  CV=\frac{s}{\bar x}\times 100\%
  \]</div>

  <p>The CV is unit-free and is useful when comparing variables measured on different scales or with very different means. It is appropriate only for positive variables with a meaningful zero.</p>

  <p>Examples:</p>

  <ul>
    <li>Eight-value dataset: CV = 60.6%</li>
    <li>CUHK commute minutes summary (n = 58): mean = 45.45, SD = 20.18, CV = 44.4%</li>
    <li>Loan50 summary: mean = 11.57%, SD = 5.05%, CV ≈ 43.6%</li>
  </ul>

  <h4>Bus-Route Comparison</h4>

  <p>A synthetic transport dataset contains 22 rows, including two missing values coded as −99. After removing those codes, each route has n = 10 valid observations.</p>

  <ul>
    <li><strong>Route A</strong>: mean = 24, median = 24, range = 16, IQR(type 7) = 5.0, IQR(type 6) = 7.5, variance = 24.44, s = 4.94, CV = 20.6%, recommended buffer = 33.9 minutes</li>
    <li><strong>Route B</strong>: mean = 40, median = 40, range = 20, IQR(type 7) = 7.0, IQR(type 6) = 9.5, variance = 37.56, s = 6.13, CV = 15.3%, recommended buffer = 52.3 minutes</li>
  </ul>

  <div class="callout figure">
    <p><strong>Figure:</strong> Bus-route interval comparison showing average journey times together with variability and planning buffers.</p>
  </div>

  <div class="callout figure">
    <p><strong>Figure:</strong> CV comparison bars for 15.3%, 20.6%, 44.4% and 60.6%, one bar per dataset.</p>
  </div>

  <h4>Interpreting SD: The 68–95–99.7 Guide</h4>

  <p>For many approximately bell-shaped distributions, about 68% of observations lie within one SD of the mean, about 95% within two SDs and about 99.7% within three SDs.</p>

  <p>This is a guide, not a law.</p>

  <p>For the Hong Kong district income extract, 11 of the 18 district median incomes (about 61%) fall within one sample SD of the mean, while 17 of 18 fall within two SDs. Central and Western lies just beyond two SDs above the mean.</p>

  <p>For the AFL margins dataset, 65.3% of observations lie within one SD of the mean.</p>

  <p>Among the 50 loan rates, 34 (68%) lie within one SD and 48 (96%) within two SDs.</p>

  <p>These percentages are close to the guide but not identical because real datasets are rarely perfectly bell-shaped.</p>

  <div class="callout note">
    <p>In the next topic, the distance of a value from the mean measured in SDs becomes a z-score. Central and Western's position just beyond +2 SDs (z = +2.15) provides the bridge to Topic 3.6.</p>
  </div>

  <h4>R Walkthrough</h4>

  <pre class="r-code">x <- c(1,2,3,3,5,6,7,9)

mean(x)
median(x)
range(x)
IQR(x, type = 7)
IQR(x, type = 6)

aad <- mean(abs(x - mean(x)))
aad

var(x)
sd(x)

ss <- sum((x - mean(x))^2)
ss

var_pop <- ss/length(x)
sd_pop <- sqrt(var_pop)

cv <- sd(x)/mean(x)*100

c(var_pop = var_pop,
  sd_pop = sd_pop,
  cv = cv)</pre>

  <pre class="r-output">[1] 4.5
[1] 4
[1] 1 9
[1] 3.5
[1] 4.5
[1] 2.25
[1] 7.428571
[1] 2.725541
[1] 52
 var_pop   sd_pop       cv
 6.50000  2.54951 60.56757</pre>

  <pre class="r-code">g1 <- c(62,64,65,66,68)
g2 <- c(45,55,65,75,85)

c(mean(g1), sd(g1))
c(mean(g2), sd(g2))</pre>

  <pre class="r-output">[1] 65.000000  2.236068
[1] 65.00000 15.81139</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Recreate the eight-value example. Compute the range, both IQR conventions, AAD, variance with n, variance with n − 1, both SDs and the CV. Then replace 9 with 20 and predict which statistic changes most before rerunning the code.</p>

    <p><strong>Python counterpart.</strong> Use <code>numpy.var(ddof=0)</code>, <code>numpy.var(ddof=1)</code>, <code>numpy.std(ddof=0)</code> and <code>numpy.std(ddof=1)</code>. State the divisor explicitly.</p>

    <p><strong>Excel counterpart.</strong> Compare <code>STDEV.S</code> and <code>STDEV.P</code>. Verify that <code>STDEV.S</code> matches the n − 1 calculation.</p>
  </div>

  <div class="callout warning">
    <p><strong>Common mistakes</strong></p>
    <ul>
      <li>Using STDEV.P when the goal is to estimate population variability from a sample.</li>
      <li>Reporting variance instead of SD in plain-language summaries.</li>
      <li>Reporting mean ± SD for strongly skewed variables where negative values are impossible.</li>
      <li>Comparing SDs across variables with very different means instead of using the CV.</li>
    </ul>
  </div>

  <div class="practice">
    <h4>Ask AI</h4>
    <p>Draft Python code that reports n, range, IQR, sample variance, sample SD (ddof = 1), population SD (ddof = 0) and CV for a variable called <code>commute_min</code>. Require the output to print the divisor convention explicitly.</p>

    <h4>Try 1</h4>
    <p>Data: 5, 5, 5, 5. What is the SD?</p>

    <h4>Try 2</h4>
    <p>Data: 10, 20, 30. Compute the sample SD.</p>

    <h4>Try 3</h4>
    <p>Mean 12 min, SD 15 min for waits. Why is 'mean ± SD' misleading here?</p>

    <h4>Quick Check Q1</h4>
    <p>Why do we divide by n − 1 when computing a sample variance?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> SD = 0. Every value equals the mean.</p>
      <p><strong>Try 2:</strong> Mean = 20. SS = 200. Sample variance = 200/2 = 100. Sample SD = 10.</p>
      <p><strong>Try 3:</strong> The waits are right-skewed and cannot go below zero, so mean − SD = −3 min is impossible; report the median and IQR instead.</p>
      <p><strong>Quick Check Q1:</strong> To correct the tendency of the sample variance to underestimate population variability.</p>
    </div>
  </div>

  <div class="callout summary">
    <p>Range and IQR describe spread from positions in the ordered data. Variance and SD describe spread through deviations from the mean. The SD is usually reported because it is expressed in the original units. For roughly symmetric distributions, report mean and SD together. For skewed distributions, report median and IQR together. Always state n and, when relevant, the divisor convention.</p>
  </div>

  <p>In the next lesson, we will use the mean and SD to standardise values. Measuring distances in SD units leads directly to z-scores, skewness and numerical descriptions of shape.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Retained the AFL margins only as a clearly labelled Australian textbook dataset.
   - Transport, education and income examples rewritten around Hong Kong/CUHK contexts.
   - Temperature example retained only as a unit-conversion illustration and explicitly framed as separate from Hong Kong's normal °C reporting.
   - Hong Kong district income extract retained and expanded as the main local application.

2. **Equation boxes fixed**
   - All equation boxes now contain mathematics only:
     - AAD formula.
     - Population variance formula example.
     - Sample variance and SD formulas.
     - CV formula.
     - Temperature rescaling equation.
   - Definitions, interpretation and warnings moved into prose and callouts.

3. **R code / workbench added**
   - Added runnable R code for:
     - Range.
     - IQR (type 7 and type 6).
     - AAD.
     - Sample variance and SD.
     - Population variance and SD.
     - CV.
     - Same-centre/different-spread groups.
   - Added corresponding outputs.
   - Added WebR task plus Python and Excel counterparts.
   - Explicitly referenced STDEV.S vs STDEV.P and ddof conventions.

4. **Readings**
   - No DELETE-list readings existed for this topic.
   - Readings were not reproduced in the lesson body.
   - Reading material effectively left for credits-section handling elsewhere in site assembly.

5. **Examples / figures / widgets kept**
   - AFL margins range, IQR, AAD, variance and SD discussion.
   - Five-value AAD example (15.52).
   - Five-value variance example (324.64).
   - Eight-value dataset with all required statistics.
   - Same-centre/different-spread score groups.
   - n − 1 correction percentages.
   - Temperature rescaling example.
   - Commute summary (n = 58, mean 45.45, SD 20.18, CV 44.4%).
   - Loan50 summary, including the coverage figures (34 of 50 within one SD, 48 of 50 within two).
   - Exercise values 2, 4, 4, 4, 5, 5, 7, 9 (mean 5, Σx² = 232, SS = 32, s = 2.14, σ = 2) and the rescaling check (SD 12 × 0.8 = 9.6).
   - Frozen Try 3 (mean 12 min, SD 15 min for waits) restored as a third Try item.
   - Bus-route comparison with all required values.
   - Hong Kong district coverage example (61%, 17 of 18, Central and Western beyond 2 SD).
   - 68–95–99.7 guide and warning.
   - Squared-deviations switcher widget.
   - Two-score-group comparison figure.
   - n − 1 correction curve (described for figure retention).
   - CV comparison bars.
   - Bus-route interval figure.
   - Ask-AI task.
   - Try 1, Try 2 and Quick Check Q1.

7. **Revision (Muse patch, 2026-12-15)**
   - The Claude revision call could not run: the gateway returned HTTP 429 (account rate-limited) on the Sonnet attempt, so Muse applied the audit fixes directly to this file per the coordinator's fallback rule (as for Topic 3.3).
   - AFL IQR aligned to the chapter's running dataset: 37.25 points (Q1 13, Q3 50.25). The frozen source for Topic 3.4 prints 12.75 / 50.50 (IQR 37.75); that discrepancy is recorded in the 3.4 revision and flagged for the slide side — the 3.2 packet §11 computed output is 13.00 / 50.25.
   - Study time added (48 min); n − 1 correction curve given a figure callout; Central and Western's z = +2.15 added to the bridge callout.

6. **Uncertainties**
   - The packet provided verified summary values but not the underlying bus-route dataset. Therefore the lesson preserves the required summary statistics and uses them descriptively rather than reconstructing raw observations.
   - Widget internals and hidden answer logic were not reconstructed, following packet instructions.