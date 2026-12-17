```html
<section class="lesson" data-topic="4.2">

<h2>4.2 Two Numerical Variables</h2>

  <div class="fs15-deck">Companion slides for Topic 4.2 (Two Numerical Variables): <a href="slides/topics/W04/T4_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/g_TlliqLWIc" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

<p>In Topic 4.1 you compared groups. The habit was to look beyond a single summary and compare centre, spread and sample size together. This topic asks a different question: what happens when every case contributes two numerical measurements instead of one?</p>

  <p><strong>Study time: about 115 minutes.</strong></p>

<p>A scatterplot is the main tool. Later in the topic we will add a numerical summary, Pearson's <em>r</em>, but the order matters. First look at the picture. Then decide whether a single number deserves to summarise it.</p>

<h3>4.2.1 Scatterplots</h3>

<p>When both variables are numerical, every case contributes a pair of values. A scatterplot preserves that pairing by turning each case into a single dot.</p>

<div class="callout definition">
<strong>Definition.</strong> A scatterplot displays one dot per case. The horizontal axis usually holds the explanatory variable and the vertical axis usually holds the response variable.
</div>

<p>The pairing is the important part. Two separate histograms can show the distributions of revision hours and quiz scores, but they cannot show which student's revision time belonged to which score.</p>

<h4>Worked Example: Revision Hours and Quiz Score</h4>

<p>For n = 120 students, each dot represents one student. The horizontal position records revision hours per week and the vertical position records quiz score. The cloud shows a positive association, but the first task is not to calculate anything. It is to look for the pattern.</p>

<div class="callout note">
<strong>Question.</strong> Can you find a student who revised many hours but still scored poorly? If so, what other factors might explain that outcome?
</div>

<p>A scatterplot is like a night sky. You look for constellations: lines, curves, clusters and unusual points.</p>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Human eyes find patterns even when none exist. That is why description comes before explanation.
</div>

<h4>Hong Kong Application: District Income and Density</h4>

<p>Using <em>hk_district_profile_2016_2025.csv</em>, plot 2025 median monthly household income against 2025 population density for the 18 District Council districts.</p>

<p>Several districts combine high density with moderate incomes, while Central and Western and Wan Chai stand out with high incomes. The purpose is not to claim causation. The purpose is to see whether any pattern exists before attempting an explanation.</p>

<p>The same question appears wherever two measurements meet. Flat size against monthly rent in Sha Tin: larger flats generally rent for more, but the pattern is not a clean line. Patient age against systolic blood pressure: blood pressure tends to rise with age, with wide variation at every age. A football team's expected goals (xG) against the goals it actually scored: the two move together, but finishing luck scatters the points around the trend.</p>

<p>One more example is borrowed from a textbook, and labelled as such. The <em>loan50</em> dataset (OpenIntro Statistics) plots total income against loan amount for 50 loans in US dollars: most borrowers earn below $100,000, and a few earn more than $250,000. It is an American textbook dataset, not Hong Kong data, and it is kept here only because the shape — a rising cloud with a long right tail — is worth seeing once.</p>

<h4>Reading Scatterplots Well</h4>

<ul>
<li>Label both axes and units.</li>
<li>Check whether overplotting hides dense regions.</li>
<li>Use transparency, smaller points or jitter when many points overlap.</li>
<li>Add colour or shape for a third variable only if readability remains clear.</li>
</ul>

<pre class="r-code"># Summary values from the worked example
n <- 120
r <- 0.58

cat("Students:", n, "\n")
cat("Correlation:", r, "\n")
cat("R-squared:", round(r^2, 3), "\n")</pre>

<pre class="r-output">Students: 120
Correlation: 0.58
R-squared: 0.336</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Create a scatterplot of revision hours against quiz score. Add transparency (alpha &lt; 1). Count only complete pairs. Identify one student who does not follow the overall pattern.</p>
</div>

<p><strong>Python counterpart:</strong> use matplotlib or seaborn scatterplots with alpha = 0.5.</p>

<p><strong>Excel counterpart:</strong> Insert → Scatter → markers only, then inspect unusual points manually.</p>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft code to draw a scatterplot of revision hours against quiz score, with transparency so dense regions stay visible, axes labelled with units, and unusual points marked.
<br><strong>Verification:</strong> check that both axes carry their units, that only complete pairs are plotted (n = 120), and that any student who revised many hours but scored poorly is visible as a point, not averaged away.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Sleep hours are rounded to whole hours for 300 students. Why might the scatterplot appear as several vertical stripes?</p>

<div class="answers">
<p>Because many students share exactly the same recorded x-value. Rounding causes points to stack at integer sleep-hour values.</p>
</div>
</div>

<p><strong>Quick check.</strong> The response variable usually goes on which axis?</p>

<div class="answers">
<p>The vertical (y) axis. The explanatory variable usually goes on the horizontal (x) axis.</p>
</div>

<div class="practice">
<p><strong>Sketch exercises.</strong> For each description, sketch the scatterplot you would expect — axes labelled, points placed by hand — and say what the picture would show.</p>
<p>(a) A positive association. (b) A negative association. (c) No association. (d) A linear association. (e) A nonlinear association. (f) A ∩ shape. (g) Growth that starts quickly and then levels off at 1,000,000 cells.</p>

<div class="answers">
<p>(a) A cloud rising from lower left to upper right. (b) A cloud falling from upper left to lower right. (c) A shapeless cloud with no tilt. (d) Points hugging a straight line. (e) Points following a curve rather than a line. (f) Points rising then falling. (g) A steep rise that flattens into a horizontal line at 1,000,000 cells.</p>
</div>

<p><strong>Try 2.</strong> Lifespan is plotted against gestation period for 62 mammals, one point per species. Sketch the pattern you expect, and say why two points for closely related species are not fully independent observations.</p>

<div class="answers">
<p>Longer gestation generally goes with longer lifespan, so the cloud should rise. But species that share a recent ancestor inherit similar lifespans and gestations, so their points carry overlapping information — they are not 62 fully independent draws.</p>
</div>
</div>

<h3>4.2.2 Direction, Form and Strength</h3>

<p>A scatterplot becomes useful only when it can be described clearly. Use the same four-part structure every time.</p>

<div class="callout definition">
<strong>Description template.</strong> Direction → Form → Strength → Unusual features.
</div>

<ul>
<li><strong>Direction:</strong> positive or negative.</li>
<li><strong>Form:</strong> linear, curved or clustered.</li>
<li><strong>Strength:</strong> how tightly points follow the form.</li>
<li><strong>Unusual features:</strong> outliers, clusters, gaps or changing spread.</li>
</ul>

<p>Strength is not the same as steepness. A shallow but tight relationship can be strong. A steep but scattered relationship can be weak.</p>

<p>Think of a road. Direction is whether it rises or falls. Form is whether it is straight or winding. Strength is how wide the road is. An outlier is a landslide that distracts attention from the main route.</p>

<h4>Four-Panel Exercise</h4>

<ul>
<li>Strong positive linear.</li>
<li>Weak negative linear.</li>
<li>Curved inverted-U.</li>
<li>Two clusters plus an outlier.</li>
</ul>

<p>The curved panel is the one a single correlation coefficient describes least well.</p>

<h4>Where You Meet This Idea</h4>

<p><strong>Housing.</strong> Flat size against monthly rent for 80 flats: larger flats rent for more, but a few luxury flats sit well above the trend — expensive for their size, and visible as points far above the cloud.</p>

<p><strong>Sleep.</strong> Quiz scores rise with sleep up to about seven hours a night and then level off. More sleep helps until the body has had enough; beyond that, extra hours add nothing to the score.</p>

<h4>Parenthood Dataset</h4>

<p>The textbook dataset records 100 days of observations for a parent: their sleep, their baby's sleep, their next-day grumpiness score and the day number.</p>

<p>Comparing the scatterplots reveals an important idea. Two relationships can have the same direction but different strengths. They can also have similar strengths but opposite directions.</p>

<pre class="r-code">corr <- matrix(
c(1.000, 0.628, -0.903,
  0.628, 1.000, -0.566,
 -0.903,-0.566, 1.000),
 nrow = 3, byrow = TRUE)

colnames(corr) <- rownames(corr) <-
c("sleep","baby","grump")

corr</pre>

<pre class="r-output">       sleep   baby  grump
sleep  1.000  0.628 -0.903
baby   0.628  1.000 -0.566
grump -0.903 -0.566  1.000</pre>

<div class="workbench">
<p><strong>WebR task.</strong> For each pair of variables in the parenthood matrix, write a four-part description before looking at the correlation coefficient.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft a four-part description — direction, form, strength, unusual features — for a scatterplot of temperature against hot-drink sales, before computing any correlation.
<br><strong>Verification:</strong> check the description against the plot itself: a falling band with one high festival day should be described as negative, linear, moderately strong, with one outlier — and the correlation should be read only after that description is written.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Temperature versus hot-drink sales falls steadily in a moderately tight band, with one festival day far above the rest.</p>

<div class="answers">
<p>There is a moderately strong negative linear relationship between temperature and hot-drink sales, with one unusually high sales day above the general pattern.</p>
</div>
</div>

<p><strong>Quick check.</strong> The points spread out more as x increases — a fan shape. In the four-part description, what kind of feature is that?</p>

<div class="answers">
<p>An unusual feature: changing spread.</p>
</div>

<div class="practice">
<p><strong>Sorting task.</strong> Classify each statement as Direction, Form, Strength or Unusual feature.</p>
<p>(a) "As x increases, y tends to decrease." (b) "The points follow a curve that rises then falls." (c) "The points hug the trend closely." (d) "The spread of y grows as x grows." (e) "One point sits far from all the others."</p>

<div class="answers">
<p>(a) Direction. (b) Form. (c) Strength. (d) Unusual feature (changing spread). (e) Unusual feature (outlier).</p>
</div>
</div>

<h3>4.2.3 Correlation as Description</h3>

<p>Once the scatterplot has been examined, Pearson's <em>r</em> provides a numerical summary of the direction and strength of the linear component.</p>

<div class="callout definition">
<strong>Definition.</strong> Pearson's correlation coefficient r measures the direction and strength of a linear relationship and ranges from −1 to +1.
</div>

<p>Correlation is unit-free because it is built from standardised values.</p>

<div class="fsaeq">
\[
r=\frac{\sum z_x z_y}{n-1}
\]
</div>

<p>The coefficient can also be written using covariance.</p>

<div class="fsaeq">
\[
\mathrm{Cov}(X,Y)
=
\frac{1}{n-1}
\sum_{i=1}^{n}
(X_i-\bar{x})(Y_i-\bar{y})
\]
</div>

<div class="fsaeq">
\[
r_{XY}
=
\frac{\mathrm{Cov}(X,Y)}
{s_X s_Y}
\]
</div>

<p>Sample covariance and sample SDs are used consistently here, so the denominator is n − 1.</p>

<h4>Revision and Quiz Example</h4>

<p>The revision dataset has n = 120 students and r = 0.58.</p>

<p>Students above average on both variables contribute positive products. Students above average on one variable but below average on the other contribute negative products.</p>

<p>The coefficient is the balance between those positive and negative contributions.</p>

<h4>Z-Product Interactive</h4>

<p>This is a different dataset with n = 20.</p>

<div class="fsaeq">
\[
r=
\frac{12.94-0.93}{19}
=
\frac{12.01}{19}
=
0.632
\]
</div>

<p>The arithmetic is consistent because n − 1 = 19 implies n = 20 complete pairs.</p>

<h4>Important Limits of r</h4>

<ul>
<li>r is not a percentage.</li>
<li>r is not a slope.</li>
<li>r does not imply causation.</li>
<li>r describes only linear association.</li>
</ul>

<p>Pearson's r is like a rubber band stretched along a straight stick: it measures how tightly the points hug that stick. Where the picture breaks: a rubber band cannot follow a bend, so r says nothing about how well a curve fits — only about how well a straight line does.</p>

<p>Correlation in context: the share prices of two Hong Kong bank stocks move together with r ≈ 0.7 — a strong positive linear relationship, but not a claim that one bank causes the other's price to move. Height against weight shows a moderate-to-strong positive r. And ice-cream sales against drownings are positively correlated, not because ice cream causes drowning, but because temperature drives both: hot days bring both more ice cream and more swimming.</p>

<pre class="r-code">r <- 0.58

cat("r =", r, "\n")
cat("R-squared =", round(r^2,3), "\n")

r2 <- (12.94 - 0.93)/19
cat("Interactive r =", round(r2,3), "\n")</pre>

<pre class="r-output">r = 0.58
R-squared = 0.336
Interactive r = 0.632</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Recompute r = 0.632 from the z-score products. Then square r = 0.60 to confirm that R² = 0.36 is a different quantity from r = 0.60.</p>
</div>

<p><strong>Excel counterpart:</strong> use <code>=CORREL()</code> on complete pairs only.</p>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft code that computes Pearson's r from z-score products for the revision-hours and quiz-score summaries, and checks the result against the scatterplot description.
<br><strong>Verification:</strong> recompute r from the z-score products yourself — (12.94 − 0.93)/19 = 0.632 for the n = 20 interactive — and confirm that r is unchanged when hours are converted to minutes, since positive rescaling leaves standardised values unchanged.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Converting hours to minutes changes r how?</p>

<div class="answers">
<p>It does not change r because positive rescaling leaves standardised values unchanged.</p>
</div>

<p><strong>Try 2.</strong> r = −0.85 between price and units sold.</p>

<div class="answers">
<p>There is a strong negative linear relationship between price and units sold. Before trusting the coefficient, inspect the scatterplot for curvature, clusters and influential outliers.</p>
</div>
</div>

<p><strong>Quick check.</strong> If r = 0, the two variables are unrelated. True or false?</p>

<div class="answers">
<p>False as stated. r = 0 means no <em>linear</em> relationship. A strong curved relationship — an inverted U, for instance — can still have r near zero.</p>
</div>

<div class="practice">
<p><strong>Pairing exercise.</strong> Match each r value to the scatterplot it best describes: (a) r = 0.95, (b) r = 0.6, (c) r = 0, (d) r = −0.4, (e) r = −0.9. The five pictures are: a tight rising cloud; a loose rising cloud; a shapeless cloud; a loose falling cloud; a tight falling cloud.</p>

<div class="answers">
<p>(a) Tight rising cloud. (b) Loose rising cloud. (c) Shapeless cloud. (d) Loose falling cloud. (e) Tight falling cloud.</p>
</div>

<p><strong>Try 3.</strong> Heights are recorded in inches in one file and in centimetres in another. How does r between height and weight change?</p>

<div class="answers">
<p>It does not change. Converting inches to centimetres is a positive rescaling, and r is built from standardised values, so it is unit-free.</p>
</div>

<p><strong>Try 4.</strong> In a dataset of married couples, every husband is exactly 3 years older than his wife. What is r between husbands' and wives' ages? What if every wife is exactly half as old as her husband?</p>

<div class="answers">
<p>r = +1 in both cases. The first is an exact increasing straight line (wife's age = husband's age − 3); the second is also an exact increasing straight line (wife's age = husband's age ÷ 2). Any exact increasing straight-line relationship has r = +1.</p>
</div>
</div>

<h3>4.2.4 Nonlinear Association</h3>

<p>A scatterplot should always be inspected before reporting a correlation coefficient. Some of the strongest relationships in practice are not linear.</p>

<div class="callout definition">
<strong>Nonlinear association.</strong> The relationship follows a curve, plateau, U-shape or inverted-U rather than a straight line.
</div>

<p>Pearson's r measures straight-line association. When a relationship bends, positive and negative contributions may cancel.</p>

<h4>Sleep and Quiz Score</h4>

<p>The relationship between sleep and quiz score is an inverted U. Performance improves up to about seven hours of sleep and then declines.</p>

<p>The numerical summaries are:</p>

<ul>
<li>Pearson r = 0.20</li>
<li>Spearman ρ = 0.08</li>
</ul>

<p>Both values are small, yet the relationship is clearly real. The problem is not the data. The problem is the summary.</p>

<p>Pearson's r is like a ruler placed on a winding road. A ruler cannot describe a bend.</p>

<p>Spearman's ρ can follow a steadily increasing or steadily decreasing trend, but it still cannot describe a relationship that turns around.</p>

<p>Other bends you will meet: the J-shaped relationship between alcohol and some health outcomes, where risk is lowest at moderate intake and higher at both ends; advertising, where extra spending brings diminishing returns and the curve flattens; enzyme activity against temperature, an inverted U that rises to an optimum and then falls as the enzyme denatures. In every case the scatterplot shows the shape first, and no single correlation coefficient can stand in for it.</p>

<h4>Anscombe's Quartet</h4>

<p>Four famous datasets share:</p>

<ul>
<li>mean x = 9</li>
<li>mean y ≈ 7.50</li>
<li>r ≈ 0.816</li>
<li>ŷ = 3 + 0.5x</li>
</ul>

<p>Yet one dataset is approximately linear, one is curved, one is dominated by an outlier and one depends on a single influential point.</p>

<div class="callout warning">
<strong>Lesson.</strong> Identical summaries can conceal completely different pictures.
</div>

<h4>Try the r-Target Interactive</h4>

<p>Set a target of r = 0.6 and try to build a cloud that reaches it. Then try the same target with a curved cloud, with x restricted to values above 6, and with one outlier added. In the worked setting (n = 80, seed 42), the linear cloud gives Pearson r = 0.68 and Spearman ρ = 0.68 — but the same target can be hit by very different pictures, which is why the target alone is never the whole story.</p>

<p>Context also matters. In some fields, r = 0.30 is impressive. In others, anything below 0.95 may be inadequate. Correlation must be interpreted against the standards of the discipline: for instrument calibration, r = 0.95 is the kind of value expected; for psychology benchmark datasets, r = 0.9 is the reference point; for response time against intelligence, r = 0.3 already counts as excellent.</p>

<pre class="r-code">pearson <- 0.20
spearman <- 0.08

cat("Pearson r =", pearson, "\n")
cat("Spearman rho =", spearman, "\n")</pre>

<pre class="r-output">Pearson r = 0.2
Spearman rho = 0.08</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Compare a linear cloud and an inverted-U cloud. Record Pearson's r and Spearman's ρ. Decide whether either coefficient captures the actual shape.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft code that compares Pearson's r and Spearman's ρ on a linear cloud and on an inverted-U cloud, and reports both coefficients for each.
<br><strong>Verification:</strong> check both coefficients against the plots: on the inverted U, Pearson's r and Spearman's ρ should both be small even though the relationship is real — if either coefficient looks large, the cloud is not the shape you intended.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Age versus reaction speed for people aged 5–80 gives r = 0.02. Sketch a plausible pattern.</p>

<div class="answers">
<p>Reaction speed may improve through childhood, peak in early adulthood and then decline in older age. The resulting curve can produce a near-zero correlation despite a strong relationship.</p>
</div>
</div>

<p><strong>Quick check.</strong> Anscombe's quartet shows that identical summaries can hide very different patterns. True or false?</p>

<div class="answers">
<p>True. All four datasets share the same means, correlation and fitted line, yet their scatterplots tell four different stories.</p>
</div>

<p><strong>Topic summary.</strong> Scatterplots reveal relationships between two numerical variables. Describe them using direction, form, strength and unusual features. Pearson's r summarises the linear part of the pattern, but it is never a substitute for the graph. A number cannot see bends, clusters or influential points.</p>

<p>The next topic asks what to do when the pattern is difficult to see because of skewness, unequal spread or curvature. We will transform variables and then carry the results back to the original scale.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Hong Kong district income versus population density promoted as the main local scatterplot example.
   - US counties poverty-income illustration not used as a central worked example.
   - `loan50` retained as a labelled OpenIntro Statistics textbook dataset in US dollars (most borrowers below $100,000, a few above $250,000), not presented as Hong Kong data.
   - Mammal lifespan/gestation (62 mammals) and cell-growth sketches kept as labelled textbook exercises, not Hong Kong data.

2. **Equation boxes fixed**
   - Added mathematics-only boxes:
     - \(r=\sum z_x z_y/(n-1)\)
     - Sample covariance formula
     - \(r=\mathrm{Cov}(X,Y)/(s_Xs_Y)\)
     - Verified interactive calculation \(r=(12.94-0.93)/19=0.632\)
   - Removed prose from equation sections.

3. **R code / workbench added**
   - Added R code and outputs for:
     - r and R² calculation.
     - Parenthood correlation matrix.
     - z-product recomputation.
     - Pearson versus Spearman example.
   - Added WebR tasks for all four subtopics.
   - Added Python/Excel counterparts where relevant.

4. **Readings dropped or left empty**
   - No readings dropped because §10 contains no DELETE items.
   - Readings not printed in lesson body; intended for credits section only.

5. **Examples / figures / widgets kept**
   - Revision hours vs quiz score (n = 120, r = 0.58).
   - Hong Kong districts income vs density.
   - Sha Tin flat size vs rent, patient age vs systolic blood pressure, and team expected goals vs goals scored.
   - Flat size vs rent with luxury flats above the trend (n = 80); quiz scores rising with sleep to about 7 hours, then levelling off.
   - Parenthood dataset and correlation matrix.
   - Four-panel direction/form/strength exercise.
   - z-product interpretation.
   - Two Hong Kong bank stocks (r ≈ 0.7); height vs weight (moderate-to-strong positive r); ice-cream sales vs drownings (temperature confounds).
   - Lifespan vs gestation for 62 mammals; cell-growth sketch levelling off at 1,000,000 cells.
   - J-shaped alcohol/health, advertising diminishing returns, enzyme activity vs temperature inverted U.
   - Verbal scale for |r| with field benchmarks (instrument calibration 0.95; psychology benchmark datasets 0.9; response time vs intelligence 0.3 excellent).
   - Sleep-versus-quiz inverted U.
   - Anscombe's quartet.
   - r-target interactive (target r = 0.6; linear/curved; restrict x > 6; add outlier; n = 80, Pearson r = 0.68, Spearman ρ = 0.68, seed 42).
   - Sketch exercises, Direction/Form/Strength/Unusual sorting task, r-value pairing exercise, inches vs centimetres, and exact-linear-rules items (r = +1).
   - One Ask Copilot prompt per subtopic, each with its own verification check; one Quick Check per subtopic.

6. **Uncertainties**
   - The packet references additional frozen-source visual assets and step-by-step micro-interactions not reproducible from the text alone. The rewrite preserves their teaching content but not their exact interface wording.
   - Correlation matrix values were retained exactly as provided and checked for internal consistency (symmetry, diagonal 1, |r| ≤ 1) rather than recomputed from unavailable raw data.