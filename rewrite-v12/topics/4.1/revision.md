```html
<section class="lesson" data-topic="4.1">

  <h2>4.1 Comparing Groups</h2>

  <div class="fs15-deck">Companion slides for Topic 4.1 (Comparing Groups): <a href="slides/topics/W04/T4_1/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_1/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/aasPo-7YvsY" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Week 3 you learned how to describe one numerical variable at a time. You looked at centre, spread, shape and unusual values, and you learned that a summary is only useful when it reflects what the data actually look like.</p>

  <p><strong>Study time: about 100 minutes.</strong></p>

  <p>This week begins the next step. Real questions rarely stop at one group. Students travel by different transport modes. Districts gain or lose population. Clinics serve different patient groups. Once there is more than one group, the challenge is no longer description alone. The challenge is comparison.</p>

  <p>The first lesson of Week 4 is simple: a comparison needs more than one number. Whenever you compare groups, show the sample size, describe the centre, describe the spread, and make sure the visual display allows a fair comparison.</p>

  <h3>4.1.1 Side-by-Side Boxplots</h3>

  <p>Suppose someone tells you that the average bus commute is longer than the average MTR commute. That statement may be true, but it is incomplete. Are bus journeys consistently longer, or only occasionally longer? Are most journeys similar, with a few extreme delays? Do both groups contain the same number of observations?</p>

  <p>A side-by-side boxplot answers these questions by placing one boxplot beside another on the same scale. Because the axis is shared, the eye can compare the groups directly.</p>

  <div class="callout definition">
    <strong>Definition.</strong> A side-by-side boxplot displays one boxplot for each group on a common axis so that centre, spread, shape and unusual observations can be compared together.
  </div>

  <p>When reading a side-by-side boxplot, follow the same sequence every time:</p>

  <ul>
    <li>Compare the centres (usually the medians).</li>
    <li>Compare the spreads (usually the IQRs and whiskers).</li>
    <li>Look for skewness and outliers.</li>
    <li>Check the sample sizes.</li>
  </ul>

  <p>The picture is like a row of suitcases at the airport. You can immediately see which suitcase is larger, which is unevenly packed and which has something sticking out. The limitation is the same: a suitcase hides what is inside. Two groups with very different internal patterns can produce similar-looking boxplots, especially when a dataset contains two clusters.</p>

  <h4>Worked Example: MTR Versus Bus Commutes</h4>

  <p>The commuting dataset contains two groups:</p>

  <ul>
    <li>MTR: n = 64, median = 36.0 minutes, IQR = 10.5 minutes.</li>
    <li>Bus: n = 56.</li>
  </ul>

  <p>The side-by-side boxplots use a shared horizontal axis running from 20 to 90 minutes.</p>

  <p>A useful comparison is:</p>

  <div class="callout note">
    <strong>Interpretation.</strong> Bus commutes are typically longer than MTR commutes and are considerably more variable. The difference is visible both in the higher centre and the wider spread of the bus distribution.
  </div>

  <p>Notice that this statement mentions both centre and spread. A sentence that reports only one of them misses part of the comparison.</p>

  <h4>Hong Kong Application: District Incomes and Population Change</h4>

  <p>The file <em>hk_district_profile_2016_2025.csv</em> contains one row for each of Hong Kong's 18 District Council districts. Ten districts gained population between 2016 and 2025, while eight lost population.</p>

  <p>To compare the groups, examine the 2025 median monthly household income recorded for each district.</p>

  <ul>
    <li>Districts that lost population: median district income HK$33,800.</li>
    <li>Districts that gained population: median district income HK$30,350.</li>
  </ul>

  <div class="callout warning">
    <strong>Warning.</strong> The median of 18 district-level medians is not the official Hong Kong median household income. The official 2025 figure is HK$30,000 for households across Hong Kong as a whole.
  </div>

  <p>This comparison is observational. It describes differences between the two groups but cannot establish why those differences exist. Population change was not randomly assigned to districts.</p>

  <p>If you build side-by-side boxplots from these district incomes, the same reading strategy applies: compare centre, spread, shape and n before attempting any explanation.</p>

  <h4>Where You Meet This Idea</h4>

  <p><strong>Education.</strong> Two tutorial groups may have similar median marks but very different spreads. One class may be clustered around the middle while another contains both struggling and outstanding students.</p>

  <p><strong>Health.</strong> Length of hospital stay often shows long upper whiskers because a small number of complex cases remain in hospital far longer than typical patients.</p>

  <p><strong>Sport.</strong> Distance covered per match differs by playing position. Midfielders often show higher centres, while goalkeepers usually have much smaller spreads.</p>

  <p><strong>Transport.</strong> Two routes can both average 35 minutes, yet one has an SD of 3 minutes and the other an SD of 12 minutes. For someone trying to catch a connection, the spread matters as much as the average, because spread is what describes the bad days.</p>

  <p><strong>Medicine.</strong> A drug may lower mean blood pressure by 5 mmHg, yet individual responses range from −25 to +10 mmHg. Reporting only the mean hides the variation experienced by individual patients, including those for whom the drug appears to do harm.</p>

  <h4>Interactive Focus</h4>

  <p>The MTR-versus-bus widget includes a switch between a shared axis and independent axes.</p>

  <div class="callout warning">
    <strong>Common mistake.</strong> Independent axes can make small differences appear dramatic. A side-by-side boxplot only works as intended when all groups share the same scale.
  </div>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Draft code to draw side-by-side boxplots of commute time by transport mode, ordered by median, with the sample size shown for each group.
    <br><strong>Verification:</strong> check that the plot uses one shared axis, that the ordering is computed from the data rather than typed in, and that the groups show n = 64 (MTR) and n = 56 (bus) as stated in the summaries.
  </div>

  <div class="workbench">
    <h5>WebR Workbench Task</h5>
    <p>Recreate the district-income comparison from the summary values.</p>
    <ol>
      <li>Create a two-row summary table containing the gained and lost groups.</li>
      <li>Verify that the lost-population group has the higher median district income.</li>
      <li>Write one sentence describing the comparison without suggesting causation.</li>
      <li>Add the official Hong Kong median income and explain why it measures something different.</li>
    </ol>
  </div>

  <div class="practice">
    <h5>Try It</h5>
    <p>Group A: median 60, IQR 5.</p>
    <p>Group B: median 62, IQR 30.</p>
    <p>Write one comparative sentence.</p>

    <div class="answers">
      <p>Group B has a slightly higher centre, but its scores are far more variable. The difference in spread is much larger than the difference in medians.</p>
    </div>
  </div>

  <p><strong>Quick check.</strong> What is the most important design rule for side-by-side boxplots?</p>

  <div class="answers">
    <p>A shared axis.</p>
  </div>

  <p><strong>Key idea.</strong> A side-by-side boxplot is not about drawing two boxes. It is about making a fair comparison. Always report centre and spread together, and always show the groups on the same scale.</p>

  <h3>4.1.2 Small Multiples</h3>

  <p>Two groups fit comfortably in one display. Five, ten or twenty groups often do not. The solution is not to abandon comparison, but to repeat the same chart in a grid.</p>

  <div class="callout definition">
    <strong>Definition.</strong> Small multiples are a collection of identical charts, one per group, arranged in a grid with common scales.
  </div>

  <p>Each panel uses the same axes, the same visual encoding and the same measurement units. The reader can then focus on what changes from group to group.</p>

  <p>The analogy is a comic strip. Every frame is drawn from the same viewpoint. Because the frame size stays fixed, attention moves naturally to the differences between scenes. If one frame suddenly zooms in, the comparison becomes misleading.</p>

  <h4>Worked Example: Quiz Scores by Faculty</h4>

  <p>Suppose quiz scores are displayed as five histograms:</p>

  <ul>
    <li>Arts: n = 21</li>
    <li>Business: n = 31</li>
    <li>Engineering: n = 17</li>
    <li>Science: n = 33</li>
    <li>Social Sciences: n = 18</li>
  </ul>

  <p>Every panel uses the same 0–100 score scale.</p>

  <p>Engineering has the smallest sample size. Because its histogram is based on fewer observations, the apparent shape should be interpreted more cautiously than the shape of the Science panel.</p>

  <p>The lesson is not that small samples are useless. The lesson is that shape becomes less stable as n decreases, so n should always be displayed.</p>

  <h4>Clinic Waiting-Time Panels</h4>

  <p>A second example uses clinic waiting times. These six panels are a separate example — six clinics with 60 waits each, not the single audit-lab file of Topics 4.7–4.8 — and each panel contains n = 60 observations.</p>

  <ul>
    <li>Business: median 11 minutes</li>
    <li>Engineering: median 13 minutes</li>
    <li>Arts: median 13 minutes</li>
    <li>Science: median 16 minutes</li>
    <li>Law: median 18 minutes</li>
    <li>Medicine: median 27 minutes</li>
  </ul>

  <p>When the scales are shared, Medicine clearly sits further to the right and shows a broader distribution. If each panel uses a different scale, that comparison becomes much harder and may even become misleading.</p>

  <div class="callout note">
    <strong>Good practice.</strong> Order panels meaningfully, for example by median waiting time, calendar order or a natural progression. Random ordering makes patterns harder to see.
  </div>

  <p>When groups differ greatly in size, consider displaying densities rather than counts. Densities allow shape comparisons without allowing larger groups to dominate the display simply because they contain more observations.</p>

  <h4>Where You Meet This Idea</h4>

  <p><strong>Public health.</strong> One line chart per district can reveal where flu-like illness is increasing.</p>

  <p><strong>Business.</strong> Monthly sales for 20 stores are often easier to compare using 20 small charts than a single crowded figure.</p>

  <p><strong>Sport.</strong> One shot map per player makes positional differences visible immediately.</p>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Draft code to draw a small-multiples display of clinic waiting times, one panel per clinic, with common scales, panels ordered by median wait, and n shown in each panel title.
    <br><strong>Verification:</strong> confirm that every panel shares the same x- and y-axis scales, and that the panel order agrees with the stated medians 11, 13, 13, 16, 18 and 27 minutes.
  </div>

  <div class="workbench">
    <h5>WebR Workbench Task</h5>
    <ol>
      <li>Create six clinic panels using the stated medians and equal sample sizes.</li>
      <li>Arrange panels from the lowest to the highest median.</li>
      <li>Compare a shared-scale version with a free-scale version.</li>
      <li>Write two sentences explaining why the shared-scale version supports fairer comparisons.</li>
    </ol>
  </div>

  <div class="practice">
    <h5>Try It</h5>
    <p>Why might a designer choose density instead of counts in small multiples?</p>

    <div class="answers">
      <p>Because densities allow the shapes of distributions to be compared even when the groups contain different numbers of observations.</p>
    </div>
  </div>

  <p><strong>Quick check.</strong> Panels in a small-multiples display should have identical scales.</p>

  <div class="answers">
    <p>True.</p>
  </div>

  <p><strong>Key idea.</strong> Small multiples extend the shared-axis principle to many groups. Every panel should use the same scales, and every panel should show its sample size.</p>

  <h3>4.1.3 Comparing Centre and Spread Together</h3>

  <p>Pictures help us compare groups, but eventually we may want a numerical description of the separation. A difference in means is informative only when we also know how much variability surrounds those means.</p>

  <p>Imagine two groups whose means differ by 5 marks. If both groups have SD = 2, the separation is substantial. If both groups have SD = 20, the groups overlap heavily.</p>

  <p>The standardised gap compares the difference in means with the typical variation in the data.</p>

  <div class="fsaeq">
\[
s_p=
\sqrt{
\frac{(n_1-1)s_1^2+(n_2-1)s_2^2}
{n_1+n_2-2}
}
\]
  </div>

  <p>Here \(s_p\) is the pooled SD of the two groups.</p>

  <div class="fsaeq">
\[
d=\frac{\bar{x}_1-\bar{x}_2}{s_p}
\]
  </div>

  <p>This standardised gap is commonly called Cohen's d.</p>

  <h4>Worked Example: Bus Versus MTR</h4>

  <p>The summary statistics are:</p>

  <ul>
    <li>Bus: mean = 49.0 min, SD = 16.8 min, n = 56</li>
    <li>MTR: mean = 37.1 min, SD = 8.4 min, n = 64</li>
  </ul>

  <div class="fsaeq">
\[
s_p=
\sqrt{
\frac{(56-1)(16.8)^2+(64-1)(8.4)^2}
{56+64-2}
}
\approx 13.01
\]
  </div>

  <div class="fsaeq">
\[
d=
\frac{49.0-37.1}{13.01}
\approx 0.915
\]
  </div>

  <p>The average bus commute is therefore about 0.91 pooled SDs higher than the average MTR commute.</p>

  <div class="callout note">
    <strong>Interpretation.</strong> A value around 0.9 indicates a noticeable difference in group centres, but substantial overlap between individuals still remains.
  </div>

  <p>To build intuition, the interactive slider lets you vary d directly.</p>

  <ul>
    <li>d = 0.2 → overlap ≈ 92%, higher-group member wins ≈ 56% of the time.</li>
    <li>d = 0.5 → overlap ≈ 80%, higher-group member wins ≈ 64% of the time.</li>
    <li>d = 0.8 → overlap ≈ 69%, higher-group member wins ≈ 71% of the time.</li>
  </ul>

  <p>Even when d reaches 0.8, the groups are far from perfectly separated. The statistic describes average differences between groups, not certainty about individuals.</p>

  <p>The mean-difference interactive makes the same point with one setting: a difference of 5 marks with a common SD of 10 marks gives d = 0.50, an overlap of about 80%, and a randomly chosen member of the higher group scoring above a randomly chosen member of the lower group about 64% of the time.</p>

  <p>The image to keep in mind is two crowds standing in the same square. The centres tell us where the crowds stand. The spreads tell us how tightly each crowd is packed. Both pieces of information matter.</p>

  <p>The analogy breaks down when the groups have very different shapes. Two distributions can have the same centre and spread while differing in skewness or clustering.</p>

  <h4>Grouped Summaries in Software</h4>

  <p>Suppose a clinical-trial dataset records mood gain for participants receiving one of three drugs (placebo, anxifree or joyzepam) and one of two therapy conditions (CBT or none).</p>

  <p>There are:</p>

  <ul>
    <li>6 participants per drug group;</li>
    <li>9 participants per therapy group;</li>
    <li>18 participants in total;</li>
    <li>3 participants in each drug × therapy combination.</li>
  </ul>

  <p>The overall mean mood gain is 0.88, but that single number hides the differences that motivated the study. Grouped summaries reveal those differences.</p>

  <div class="callout warning">
    <strong>Splitting too finely.</strong> With only three observations per cell, further subdivision quickly produces groups of size one or zero. Statistics such as SD then become undefined, leading to NaN or Inf values.
  </div>

  <div class="callout note">
    <strong>Scientific notation.</strong> Software often writes very small and very large numbers using exponent notation. For example, 6.51e−4 = 0.000651 and 6.51e+4 = 65,100.
  </div>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Draft code that reports n, mean, SD, median, Q1, Q3 and IQR for each drug group and each therapy group in the clinical-trial file, and computes Cohen's d for the bus-versus-MTR comparison from the published group summaries.
    <br><strong>Verification:</strong> recompute the pooled SD by hand from the summaries and confirm the code gives s<sub>p</sub> ≈ 13.01 and d ≈ 0.915; check that no group is split so finely that its SD is undefined.
  </div>

  <h4>R Code: Recomputing the Worked Examples</h4>

  <pre class="r-code"># District comparison from stated summaries
lost_median  <- 33800
gained_median <- 30350

cat("Lost-population districts:", lost_median, "\n")
cat("Gained-population districts:", gained_median, "\n")
cat("Difference:", lost_median - gained_median, "\n")

# Bus versus MTR
mean_bus <- 49.0
mean_mtr <- 37.1
sd_bus <- 16.8
sd_mtr <- 8.4
n_bus <- 56
n_mtr <- 64

sp <- sqrt(((n_bus-1)*sd_bus^2 +
            (n_mtr-1)*sd_mtr^2) /
           (n_bus+n_mtr-2))

d <- (mean_bus - mean_mtr)/sp

cat("Pooled SD:", round(sp,3), "\n")
cat("Cohen d:", round(d,3), "\n")

# Standardised-gap reference values: overlap and win probability from
# the normal distribution, not typed values.
# Overlap of two unit-variance normals d apart is 2*Phi(-d/2);
# P(a member of the higher group beats one of the lower group) is Phi(d/sqrt(2)).
d_vals <- c(0.2,0.5,0.8)
overlap <- round(200 * pnorm(-d_vals/2))
winprob <- round(100 * pnorm(d_vals/sqrt(2)))

data.frame(
  d=d_vals,
  overlap_pct=overlap,
  win_pct=winprob
)</pre>

  <pre class="r-output">Lost-population districts: 33800
Gained-population districts: 30350
Difference: 3450
Pooled SD: 13.009
Cohen d: 0.915
    d overlap_pct win_pct
1 0.2          92      56
2 0.5          80      64
3 0.8          69      71</pre>

  <div class="workbench">
    <h5>WebR Workbench Task</h5>
    <ol>
      <li>Run the code and verify the pooled SD.</li>
      <li>Confirm that d ≈ 0.915 for the bus-versus-MTR comparison.</li>
      <li>Change the SDs while keeping the mean difference fixed.</li>
      <li>Observe how the standardised gap changes even though the raw difference remains 11.9 minutes.</li>
      <li>Write one sentence explaining why centre and spread must be reported together.</li>
    </ol>
  </div>

  <h4>Python and Excel Counterparts</h4>

  <p><strong>Python:</strong> use NumPy or pandas to compute the pooled SD from the published group summaries and then calculate Cohen's d.</p>

  <p><strong>Excel:</strong> compute the pooled SD using the formula above, then calculate d as (49.0 − 37.1) ÷ pooled SD. Verify that the result is approximately 0.915.</p>

  <div class="practice">
    <h5>Try It</h5>
    <p>Group A: median 40, IQR 4.</p>
    <p>Group B: median 44, IQR 30.</p>
    <p>Is “B is higher” a useful summary?</p>

    <div class="answers">
      <p>No. Group B has a higher centre, but it is also much more variable. The spread is an essential part of the comparison.</p>
    </div>
  </div>

  <p><strong>Quick check.</strong> A 5-point difference in means is most convincing when SDs are small.</p>

  <div class="answers">
    <p>Correct.</p>
  </div>

  <p><strong>Topic summary.</strong> Comparing groups means more than comparing averages. Good comparisons report sample size, centre and spread together. Side-by-side boxplots compare a small number of groups. Small multiples extend the same idea to many groups. Standardised differences place a gap in means in the context of the variability around those means.</p>

  <p>In the next topic, the comparison changes direction. Instead of asking whether one group differs from another, we will ask whether two numerical variables move together. The main tool will be the scatterplot.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Replaced the US-counties illustration as the primary teaching example with the Hong Kong district dataset (`hk_district_profile_2016_2025.csv`).
   - Retained the Hong Kong district gained/lost population comparison as the main deep-dive example.
   - Did not reproduce the US wall-of-numbers illustration as a teaching centrepiece. The Hong Kong district comparison now carries the narrative. No county-level Hong Kong figures were invented.

2. **Equation boxes fixed**
   - Removed prose-only equation blackboards.
   - Added genuine mathematics only:
     - Pooled SD formula.
     - Cohen's d formula.
     - Worked pooled-SD computation for bus vs MTR.
     - Worked Cohen's d calculation.
   - Definitions, interpretation and warnings moved into prose/callout boxes.

3. **R code / workbench added**
   - Added runnable R code based only on stated summary statistics.
   - Recomputed:
     - District median comparison (HK$33,800 vs HK$30,350).
     - Difference HK$3,450.
     - Pooled SD for bus/MTR (13.009).
     - Cohen's d (0.915).
   - Added verbatim output.
   - Added WebR workbench activities for all three subtopics.
   - Added Python and Excel counterpart guidance.

4. **Readings dropped or retained**
   - No readings dropped because the audit packet lists no DELETE items for this topic.
   - Readings were not printed in the lesson body, consistent with the rewrite instructions.
   - Credits-section style reading references should be handled elsewhere in site infrastructure.

5. **Examples / figures / widgets kept**
   - MTR vs bus commute comparison.
   - Hong Kong district gained/lost population example.
   - Exam marks, hospital stay and football-position examples.
   - Faculty quiz-score small multiples.
   - Clinic waiting-time small multiples.
   - Transport example (two 35-minute routes, SD 3 vs 12) and medicine example (mean blood-pressure reduction 5 mmHg, responses −25 to +10) restored.
   - One Ask Copilot prompt per subtopic, each with its own verification check.
   - Mean-difference interactive (difference 5, SD 10 → d = 0.50, overlap ≈ 80%, win probability ≈ 64%).
   - Clinical-trial grouped-summary example.
   - Shared-axis and free-axis discussion.
   - d-slider interpretation values (0.2, 0.5, 0.8).
   - Required analogies retained with their limitations:
     - Suitcases.
     - Comic-strip frames.
     - Two crowds.

6. **Uncertainties**
   - The overlap and win-probability values are now computed in R from the normal distribution (overlap = 2Φ(−d/2); win probability = Φ(d/√2)), giving 92/80/69 and 56/64/71 — the audited values, recomputed rather than copied.
   - The district dataset is referenced from the packet description rather than reconstructed because raw district-level values were intentionally not provided.