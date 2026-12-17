```html
<section class="lesson" data-topic="4.5">

<h2>4.5 Misleading and Accessible Charts</h2>

  <div class="fs15-deck">Companion slides for Topic 4.5 (Misleading and Accessible Charts): <a href="slides/topics/W04/T4_5/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_5/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/Q-wJAbz_HrM" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

<p>Topic 4.4 focused on choosing the right chart. This topic assumes the chart has already been chosen and asks a harder question: can the chart be trusted? A chart may use the correct encoding and still mislead through scale choices, hidden variation, inaccessible design, or unstable comparisons. The habit for this topic is simple: read the numbers, not just the picture.</p>

  <p><strong>Study time: about 100 minutes.</strong></p>

<h3>4.5.1 Truncated Axes</h3>

<p>Bar charts encode values through length. If the value axis does not start at zero, the visual comparison becomes distorted.</p>

<div class="callout definition">
<strong>Key idea.</strong> Bar charts should start their value axis at zero because the reader is comparing lengths. Line charts, dot plots and scatterplots compare positions and may use a different starting point if clearly labelled.
</div>

<p>Suppose satisfaction ratings are 51% and 53%. The actual difference is small. However, if the axis begins at 50, the visible bar heights become 1 and 3, making one bar appear three times larger than the other.</p>

<div class="callout note">
<strong>Analogy.</strong> A truncated bar chart is like a photograph cropped so that everyone's legs are removed. The remaining image exaggerates height differences.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Cropping can be harmless when showing positions along a scale, but it is misleading when the chart asks readers to compare lengths.
</div>

<div class="fsaeq">
\[
\text{True ratio}
=
\frac{53}{51}
\approx 1.04
\]

\[
\text{Visible ratio after truncation}
=
\frac{3}{1}
=
3
\]
</div>

<p>The same trap appears in advertising and in politics. A battery-life chart shows 10.2 hours against 10.6 hours with the axis starting at 10: the visible stubs are 0.2 and 0.6, so the longer bar looks three times the shorter one for a difference of only 0.4 hours. Vote-share bars drawn from 40% can make a 3-point lead look like a landslide. In both cases the numbers barely differ; only the axis does.</p>

<pre class="r-code">true_ratio <- 53/51
apparent_ratio <- 3/1

round(true_ratio, 2)
apparent_ratio</pre>

<pre class="r-output">[1] 1.04
[1] 3</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Recompute the ratio for 98 versus 99 when the axis starts at 97. Compare the apparent ratio with the true ratio.</p>
</div>

<p><strong>Python/Excel counterpart:</strong> Compute 53/51 and compare it with the visible stub ratio implied by the truncated axis.</p>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft a bar chart comparing satisfaction ratings of 51% and 53%, with the value axis starting at zero and the exact values labelled.
<br><strong>Verification:</strong> recompute the apparent ratio by hand from the visible bar heights (53/51 ≈ 1.04 with a zero baseline) and check that the axis starts at zero before trusting the picture.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Values are 98 and 99. The axis starts at 97. What apparent ratio do the visible bar heights suggest?</p>
<div class="answers">
<p>The visible heights are 1 and 2, so the apparent ratio is 2:1 even though the true ratio is only 99/98 ≈ 1.01.</p>
</div>
</div>

<p><strong>Quick check.</strong> A bar chart must start its value axis at what value?</p>

<div class="answers">
<p>Zero — because readers compare bar lengths, and a truncated axis distorts those lengths.</p>
</div>

<h3>4.5.2 Mean-Only Bars</h3>

<p>A zero baseline fixes the axis problem, but a chart can still hide the data.</p>

<div class="callout definition">
<strong>Key idea.</strong> A mean-only bar reveals the average but hides the sample size, spread, overlap, outliers and distribution shape.
</div>

<p>Consider treatment and control groups with means of 72 and 68. Those means could come from almost completely separated groups or from groups with substantial overlap. The bars alone cannot tell you which.</p>

<div class="callout note">
<strong>Analogy.</strong> Showing only the mean is like reporting a restaurant's average review score while hiding the reviews themselves.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Sometimes the average is all you need — usually it isn't. Before settling for a mean, ask what decision the chart must support; if the decision depends on overlap, extremes or consistency, the hidden reviews are the very thing you need to see.
</div>

<p>The interactive uses a synthetic simulation with seed 1. One draw produced means of 72.6 and 66.5 with SD = 4. In that draw, roughly 1 of the 25 observations in the higher group fell below the other group's mean. This is a property of that simulated draw, not a universal rule.</p>

<p>Science papers are full of "dynamite plots" — a bar for the mean with a thin error bar on top, and nothing else. Two tutorial groups can look equally solid in that format even when one has n = 6 and the other n = 60: the bars are the same height, but the evidence behind them is not. A mean without n, spread or the raw points is a claim without its supporting evidence.</p>

<pre class="r-code">mean_treat <- 72
mean_control <- 68

difference <- mean_treat - mean_control
difference</pre>

<pre class="r-output">[1] 4</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Simulate two groups with means near 72.6 and 66.5, SD = 4, seed = 1. Display both the mean bars and the raw observations. Compare the stories they tell.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft a chart of treatment and control means (72 vs 68) that shows the raw observations alongside the means, with n and SD labelled for each group.
<br><strong>Verification:</strong> check that the chart shows the spread and the sample size, not only the two means — and that the error bars are labelled as SE or SD, since SE is often much smaller than SD.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Error bars are labelled “±1 SE”. Why might they appear reassuringly small?</p>
<div class="answers">
<p>Because a standard error measures uncertainty in the mean rather than the spread of individual observations. SE is often much smaller than the SD.</p>
</div>
</div>

<p><strong>Quick check.</strong> What does a mean-only bar hide?</p>

<div class="answers">
<p>The spread, the sample size, the overlap between groups, outliers and the shape of the distribution.</p>
</div>

<h3>4.5.3 Dual Axes</h3>

<p>Dual-axis charts can create relationships that disappear when the scales change.</p>

<div class="callout definition">
<strong>Key idea.</strong> With two independently chosen y-axes, the apparent relationship between two lines becomes partly a design choice.
</div>

<p>In the worked example, one series rises and falls while the other changes only slightly. Changing the right-hand axis range makes the two lines appear strongly related, weakly related, or unrelated without changing any data values. With the right-hand axis set to [4.9, 5.9] the lines track closely; widen it to [0, 6] and the apparent relationship flattens; [3, 8] and [5, 5.9] give two more different impressions — four pictures from the same data.</p>

<div class="callout note">
<strong>Analogy.</strong> A dual-axis chart is like placing two maps with different scales on top of each other and then claiming the roads match.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Overlaying maps at the same scale is fine — index numbers do exactly that, putting both series on a base of 100. The problem is different scales, not overlaying itself.
</div>

<p>The revenue-versus-satisfaction example is particularly revealing. Revenue (HK$m) changes substantially, while satisfaction changes by only 3.5 points. A carefully chosen axis range can make them appear to move together.</p>

<pre class="r-code">satisfaction_change <- 3.5
satisfaction_change</pre>

<pre class="r-output">[1] 3.5</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Redraw the same two series using stacked panels and then using indices with base = 100. Compare the conclusions.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft two replacements for a dual-axis chart of revenue (HK$m) against satisfaction (%): stacked panels with a shared x-axis, and both series indexed to 100.
<br><strong>Verification:</strong> check that neither replacement lets an axis range manufacture a relationship — and confirm that satisfaction really changed by only 3.5 points before describing the two series as moving together.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Name two alternatives to a dual-axis chart.</p>
<div class="answers">
<p>Stacked panels with a shared x-axis; indexing both series to 100; a scatterplot if the relationship itself is the question.</p>
</div>
</div>

<p><strong>Quick check.</strong> Why are dual-axis charts risky?</p>

<div class="answers">
<p>Because the designer controls the apparent relationship by choosing the two axis ranges — the same data can be made to look strongly related, weakly related or unrelated.</p>
</div>

<h3>4.5.4 Colour-Blind Palettes</h3>

<p>A chart that cannot be read by part of its audience is not fully communicating.</p>

<div class="callout definition">
<strong>Key idea.</strong> Never rely on colour alone. Use colour-blind-safe palettes and reinforce distinctions with labels, line styles or symbols.
</div>

<p>Approximately 1 in 12 men and 1 in 200 women experience some form of colour-vision deficiency. Red-green combinations are particularly problematic.</p>

<p>The three-region example shows how a chart that appears clear under normal viewing conditions can become difficult to interpret under a red-green deficiency simulation. An Okabe-Ito palette plus direct labels remains readable. Check the same chart under a greyscale simulation too: if the distinctions survive without colour at all, the design does not depend on colour.</p>

<p>Traffic-light dashboards are a common failure: red, amber and green dots with no words. Add text labels — "Late", "On track" — so the message survives colour-vision deficiency. Rainbow scales fail the other way: they invent false boundaries on maps, making smooth gradients look like sharp steps where none exist.</p>

<div class="callout note">
<strong>Analogy.</strong> A colour-only chart is like putting important instructions on a door in a script that some readers cannot decipher.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Accessible design helps everyone — including people reading a printout or a projector in a bright room, where colour is washed out for every reader.
</div>

<div class="workbench">
<p><strong>WebR task.</strong> Recolour a red-green chart with an Okabe-Ito palette and direct labels. Check it under a red-green deficiency simulation and in greyscale, and confirm the message is readable in both.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft a three-region line chart that does not rely on colour alone: use an Okabe-Ito palette, different line styles, and direct labels.
<br><strong>Verification:</strong> check the chart under a red-green deficiency simulation and in greyscale — if a distinction disappears in either view, it depended on colour alone.
</div>

<div class="practice">
<p><strong>Try 1.</strong> A map uses red for high values and green for low values. Suggest a better design.</p>
<div class="answers">
<p>Use a colour-blind-safe palette such as viridis or a blue-orange scale, and include labels or a legend that does not rely on colour alone.</p>
</div>
</div>

<p><strong>Quick check.</strong> Which colour pair is the most problematic for colour-vision deficiency?</p>

<div class="answers">
<p>Red and green.</p>
</div>

<h3>4.5.5 Alternative Text</h3>

<p>Accessibility also requires a text version of the chart's message.</p>

<div class="callout definition">
<strong>Good chart alt text contains:</strong> chart type, variables and units, the main message, and the most important numbers.
</div>

<p>The MTR-versus-bus commute chart provides a useful example. For the actual course dataset, MTR users (n = 64) have shorter and less variable commutes than bus users (n = 56).</p>

<p>The alt-text interactive uses a separate illustrative dataset and must remain separate from the main dataset. In that illustrative example, both groups have n = 40, with medians 35 and 50 minutes and IQRs 10 and 25 minutes respectively.</p>

<p>Three drafts for the same chart show what "good" means. Draft A: "chart". Draft B: "Bar chart of commute times." Draft C: "Side-by-side boxplot of commute times in minutes: MTR (n = 40), median 35, IQR 10; bus (n = 40), median 50, IQR 25 — bus commutes are longer and more variable." Only draft C carries the chart type, the variables and units, the main message and the most important numbers.</p>

<div class="callout note">
<strong>Analogy.</strong> Alt text is like describing a photograph to a friend over the phone. Tell them what it is and why it matters.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> You don't read out every pixel — just what matters: the type, the variables, the message and the key numbers.
</div>

<div class="workbench">
<p><strong>WebR task.</strong> Write alt text for the MTR-versus-bus boxplot using the four-part checklist (type, variables and units, main message, most important numbers). Read it aloud and check that a listener who cannot see the chart still gets the message.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft alt text for the MTR-versus-bus boxplot covering chart type, variables and units, the main message, and the most important numbers.
<br><strong>Verification:</strong> check the draft against the four-part checklist, and confirm the numbers match the chart (MTR n = 64, bus n = 56) rather than the separate n = 40 illustrative dataset.
</div>

<div class="practice">
<p><strong>Try 1.</strong> What is wrong with alt text that simply says “chart”?</p>
<div class="answers">
<p>It gives no chart type, variables, message or numbers, so the information is effectively unavailable.</p>
</div>
</div>

<p><strong>Quick check.</strong> What must good alt text include?</p>

<div class="answers">
<p>The chart type, the variables and units, the main message, and the most important numbers.</p>
</div>

<h3>4.5.6 Small-Group Suppression</h3>

<p>Even an honest and accessible chart can mislead when it ranks groups that are too small.</p>

<div class="callout definition">
<strong>Key idea.</strong> Small groups produce more extreme results by chance. The highest-ranked and lowest-ranked groups are often the smallest groups.
</div>

<p>The synthetic example contains 12 groups with the same true satisfaction rate of 70%. Despite identical underlying performance, small groups scatter widely and often occupy the top or bottom of the ranking.</p>

<p>The funnel-plot interactive uses a synthetic dataset with seed 66 and a true mean of 3.6 for every group. In one draw without a minimum n, the top three were Music (n = 4), Arts (n = 120) and Science (n = 140). Music's place reflects the greater variability expected from very small samples — but Arts and Science show that even large groups can sit at the top by chance. The funnel is about spread, not only size.</p>

<p>The same pattern haunts hospitals' mortality league tables, where small hospitals swing to the top and bottom of the ranking, and lists of the "best" small schools, whose top places often reflect small numbers regressing to the mean rather than genuinely better performance.</p>

<div class="callout note">
<strong>Analogy.</strong> Small groups are small boats in a storm. They swing more dramatically than large ships even when neither is better.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> A big swing in a small boat might still be real — you need more data to tell. Smallness makes extremes likely, not impossible.
</div>

<div class="fsaeq">
\[
SE \propto \frac{1}{\sqrt{n}}
\]
</div>

<p>As n increases, expected random variation shrinks. This is why funnel plots narrow for larger groups.</p>

<p>A minimum n of 10 or 20 is a judgement, not a magic number — the right threshold depends on the decision the ranking must support.</p>

<pre class="r-code">n_small <- 4
n_large <- 144

relative_se <- sqrt(n_large/n_small)

round(relative_se, 1)</pre>

<pre class="r-output">[1] 6</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Simulate 12 groups with a true satisfaction rate of 70% using a fixed seed. Rank them, then repeat after applying minimum-n thresholds of 10 and 20.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft a funnel plot for 12 groups with the same true satisfaction rate of 70%, showing n for every group and marking the minimum-n threshold.
<br><strong>Verification:</strong> check that n is shown for every group, that the funnel narrows as n grows, and that no group below the minimum n is ranked as if its position were solid evidence.
</div>

<div class="practice">
<p><strong>Try 1.</strong> Why are the highest-ranked and lowest-ranked groups often the smallest?</p>
<div class="answers">
<p>Because small samples experience larger random fluctuations, making extreme results more likely even when all groups have the same underlying performance.</p>
</div>
</div>

<p><strong>Quick check.</strong> What should you do before ranking small groups?</p>

<div class="answers">
<p>Suppress groups below a minimum n, and always show n alongside any ranking.</p>
</div>

<p><strong>Topic summary.</strong> Read the axis before believing the bars. Look beyond means to the underlying data. Treat dual-axis charts with suspicion. Design for readers with different visual abilities. Write alt text that communicates the message. Finally, never rank tiny groups without showing n and uncertainty. In the next topic, we move beneath the charts themselves and examine the tables that produced them.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No major US-to-Hong Kong replacements required because the frozen topic is already largely Hong Kong-framed.
   - HK$ revenue, MTR/bus examples and Hong Kong educational contexts retained.
   - Colour-vision prevalence figures retained as general accessibility facts, not presented as Hong Kong-specific statistics.

2. **Equation boxes fixed**
   - Added mathematics-only boxes for:
     - True ratio 53/51 ≈ 1.04 versus apparent 3:1 ratio under truncation.
     - Funnel-plot variability concept using \(SE \propto 1/\sqrt{n}\).
   - Removed prose-style equation content.

3. **R code / workbench added**
   - Added R code and outputs for:
     - Truncated-axis ratio calculation.
     - Mean difference calculation.
     - Satisfaction change of 3.5 points.
     - Small-group variability illustration.
   - Added WebR tasks for all six subtopics.
   - Added Python/Excel counterpart references where appropriate.

4. **Readings dropped or left empty**
   - No readings dropped because §10 DELETE list is empty.
   - External readings omitted from lesson body and left for credits/reference sections only.

5. **Examples / figures / widgets kept**
   - 51% versus 53% truncation example.
   - Battery-life bars (10.2 vs 10.6 hours, axis from 10, visible stubs 3:1) and vote-share bars from 40% making a 3-point lead look like a landslide.
   - Treatment versus control mean-only bars.
   - "Dynamite plots" in science papers, and tutorial-group means (n = 6 vs n = 60) looking equally solid.
   - Dual-axis revenue/satisfaction example.
   - Colour-blind-safe palette example.
   - MTR/bus alt-text example.
   - Small-group funnel-plot example with seed-66 synthetic data; full top 3 without a minimum (Music n = 4, Arts n = 120, Science n = 140); hospitals' mortality league tables and "best" small schools regressing to the mean.
   - One Ask Copilot prompt per subtopic, each with its own verification check; one Quick Check per subtopic.
   - "Where the picture breaks" added to the restaurant, maps, door-sign, phone and small-boats analogies.
   - Dual-axis right-axis ranges ([4.9, 5.9] / [0, 6] / [3, 8] / [5, 5.9]); traffic-light text labels ("Late" / "On track"); rainbow-scale warning; three-draft alt-text comparison; minimum-n judgement sentence; greyscale simulation check; revenue in HK$m.

6. **Anything uncertain**
   - The packet did not include the exact widget implementation details, so interactive descriptions were rewritten from the frozen narrative rather than reconstructed pixel-for-pixel.
   - Seed-1 and seed-66 simulations are explicitly described as single synthetic draws, not general empirical facts.
   - No raw data were supplied for simulations, so only calculations directly supported by the packet were reproduced.