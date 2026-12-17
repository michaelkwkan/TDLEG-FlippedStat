```html
<section class="lesson" data-topic="4.4">

<h2>4.4 Visual Encoding and Chart Choice</h2>

  <div class="fs15-deck">Companion slides for Topic 4.4 (Visual Encoding and Chart Choice): <a href="slides/topics/W04/T4_4/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_4/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/gipYyyhh0D0" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

<p>Topic 4.3 was about reshaping variables so patterns could be seen fairly. This topic assumes the data are ready and asks a new question: once the pattern is visible, how should it be shown? A good chart is not the prettiest chart. It is the chart that answers one question honestly and with the least effort from the reader.</p>

  <p><strong>Study time: about 65 minutes.</strong></p>

<h3>4.4.1 Position, Length, Area and Colour</h3>

<p>Every chart converts numbers into visual marks. Some visual encodings are easier for the eye to compare than others.</p>

<div class="callout definition">
<strong>Key idea.</strong> For quantitative comparison, people generally judge values most accurately through position on a common scale, then length, then angle, then area, then colour intensity.
</div>

<p>This ranking is not a law. It is a practical guide. When a small difference matters, choose an encoding near the top of the list.</p>

<h4>Worked Example: 40 Versus 44</h4>

<p>The values 40 and 44 differ by 10%. Display the same difference using four encodings: position, length, angle and area. The numerical gap never changes, but the visual impression does.</p>

<p>Position and length make the difference easy to detect. Angle makes the comparison harder. Area hides it most effectively because human eyes are poor at comparing areas precisely.</p>

<div class="callout note">
<strong>Analogy.</strong> Think of visual encodings as measuring instruments. Position is a ruler. Area is estimating the size of a cake by eye. Colour is like judging temperature by touch.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Weak instruments still have uses. Colour is excellent for showing where something happens, even when it is poor at showing exactly how much.
</div>

<p>The IMS 10,000-loan textbook dataset provides a useful comparison. When homeownership categories are shown as a pie chart, it takes effort to see that more borrowers have a mortgage than rent. The same information shown as a bar chart makes that comparison obvious immediately because length is easier to compare than angle.</p>

<p>The encoding interactive uses the same values, 40 and 44, displayed as a bar chart, dot plot, pie chart, heat-map and bubble chart. The purpose is not to change the data. It is to see how the choice of encoding changes what the eye notices first.</p>

<p>The most common mistake is the area trap. If a circle's radius doubles, its area quadruples. The picture looks four times larger even though the value only doubled.</p>

<div class="fsaeq">
\[
A=\pi r^2
\]

\[
\frac{\pi(2r)^2}{\pi r^2}=4
\]
</div>

<pre class="r-code">a <- 40
b <- 44

pct_diff <- (b-a)/a*100

cat("A =", a, "\n")
cat("B =", b, "\n")
cat("Percent difference =", pct_diff, "%\n")

radius_ratio <- 2
area_ratio <- radius_ratio^2

cat("Doubling radius multiplies area by", area_ratio, "\n")</pre>

<pre class="r-output">A = 40
B = 44
Percent difference = 10 %
Doubling radius multiplies area by 4</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Recompute the percentage difference between 40 and 44. Then calculate what happens to area when a circle's radius doubles. Decide which comparison would be easier to show with a bar chart than a bubble chart.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Draft a chart comparing 40 and 44 using a bar chart, pie chart and bubble chart. Explain which encoding makes the 10% difference easiest to judge.</div>

<div class="callout warning">
<strong>Verification.</strong> Check that the underlying values remain 40 and 44 in every chart. The encoding should change, not the numbers.
</div>

<p><strong>Python counterpart:</strong> compute percentage difference and area ratio with simple arithmetic.</p>
<p><strong>Excel counterpart:</strong> use =(44-40)/40 and =(2^2).</p>

<div class="practice">
<p><strong>Try 1.</strong> A designer doubles a circle's radius to represent doubled sales. How many times larger does the symbol appear by area?</p>
<div class="answers"><p>Four times larger. Area depends on the square of the radius.</p></div>
</div>

<div class="practice">
<p><strong>Quick check.</strong> Which encoding is judged most accurately?</p>
<div class="answers"><p>Position on a common scale.</p></div>
</div>

<h3>4.4.2 One Question per Chart</h3>

<p>Choosing a chart begins before any software is opened. Write down the question first.</p>

<div class="callout definition">
<strong>Rule.</strong> One chart should answer one clearly stated question.
</div>

<p>If the question concerns comparison across categories, use a bar chart or dot plot. If it concerns change over time, use a line chart. If it concerns a distribution, use a histogram or boxplot. If it concerns a relationship between two numerical variables, use a scatterplot.</p>

<h4>Worked Example: Fixing an Overloaded Slide</h4>

<p>A slide containing ten unrelated lines forces the reader to guess the message. A chart titled “South grew fastest (+19%)” immediately tells the reader what to look for.</p>

<div class="callout note">
<strong>Analogy.</strong> A good chart is a signpost with one arrow.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Dashboards may contain many charts, but each panel should still answer one question.
</div>

<h4>Mosaic Plots</h4>

<p>The IMS 10,000-loan textbook dataset illustrates why mosaic plots exist. A standardised stacked bar chart preserves proportions but hides group sizes. A mosaic plot preserves both because rectangle area represents counts.</p>

<p>Using the textbook homeownership dataset, first divide the display by homeownership category. Then split each section by application type (individual or joint). Different cut heights indicate association between the variables.</p>

<p>The same dataset can also be viewed by splitting first on application type and then by homeownership category. The view changes, but the underlying association does not.</p>

<h4>Filtering Before Plotting</h4>

<p>Sometimes the chart comes after a filter. In the Australian textbook AFL example, the question concerns Brisbane, Carlton, Fremantle and Richmond between 1987 and 2010 only. Filter first using <code>==</code> to match those teams, then count, then plot.</p>

<pre class="r-code">growth <- 19

cat("South grew fastest by", growth, "%\n")</pre>

<pre class="r-output">South grew fastest by 19 %</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Match five questions to chart types: faculty size, enrolment change, waiting-time distribution, flat size versus rent, and MTR versus bus travel times.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Given a question about change between 2020 and 2025, ask Copilot to recommend a chart type and write an answer-style title.</div>

<div class="callout warning">
<strong>Verification.</strong> Check that the chart type matches the question and that the title states an answer rather than merely naming a dataset.</div>

<div class="practice">
<p><strong>Try 1.</strong> Rewrite the title “Sales 2025” as an answer rather than a label.</p>
<div class="answers"><p>Example: “Online sales reached a record high in 2025”.</p></div>
</div>

<div class="practice">
<p><strong>Quick check.</strong> What is the default chart for change over time?</p>
<div class="answers"><p>A line chart.</p></div>
</div>

<h3>4.4.3 Table or Chart</h3>

<p>Sometimes the best chart is no chart at all.</p>

<div class="callout definition">
<strong>Use a table</strong> when readers need exact values. <strong>Use a chart</strong> when readers need a pattern, trend or comparison.
</div>

<h4>Worked Example: Seven Canteen Prices</h4>

<p>Milk tea HK$42, Fruit cup HK$40, Sandwich HK$38, Noodle soup HK$34, Rice box HK$26, Curry HK$18 and Salad HK$14.</p>

<p>A sorted table is fastest when the reader wants the exact price of a specific item. A bar chart is faster when the reader wants to see the overall ranking.</p>

<div class="callout note">
<strong>Analogy.</strong> A table is a dictionary. A chart is a map.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> Most reports need both. One provides exact values and the other provides structure.
</div>

<p>Good tables should right-align numbers, place units in headings, sort rows meaningfully, round sensibly and avoid heavy gridlines.</p>

<h4>Hong Kong District Profile</h4>

<p>The ranked district table already reveals much of the pattern because there are only 18 districts. Central and Western (HK$45,000) and Wan Chai (HK$43,300) have the highest median monthly household incomes. Kwun Tong (HK$24,900) and Sham Shui Po (HK$25,000) have the lowest. Density ranges from 59,400 persons per sq. km in Kwun Tong to 1,090 in Islands.</p>

<p>For thousands of regions, a map becomes more useful. The US county choropleths are therefore retained as labelled textbook illustrations rather than Hong Kong evidence. In that illustration, poverty is higher across much of the deep South, parts of Arizona and New Mexico, the Mississippi flood plains and large areas of Kentucky. The point is to show how maps reveal geographic pattern, not to make claims about Hong Kong.</p>

<pre class="r-code">prices <- c(42,40,38,34,26,18,14)

cat("Highest price =", max(prices), "\n")
cat("Lowest price =", min(prices), "\n")
cat("Price range =", max(prices)-min(prices), "\n")</pre>

<pre class="r-output">Highest price = 42
Lowest price = 14
Price range = 28</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Decide whether a table or chart better answers each question: exact programme fees, trend in fees over time, pass-rate look-up, or identifying the highest-performing districts.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Ask Copilot whether a table or chart is more suitable for seven canteen prices and require a justification.</div>

<div class="callout warning">
<strong>Verification.</strong> Check whether the reader needs exact values or a pattern. If the recommendation does not match the task, reject it.</div>

<div class="practice">
<p><strong>Try 1.</strong> Name two formatting rules for numeric tables.</p>
<div class="answers"><p>Right-align numbers; include units in headers.</p></div>
</div>

<div class="practice">
<p><strong>Quick check.</strong> A table is best when readers need what?</p>
<div class="answers"><p>Exact values.</p></div>
</div>

<h3>4.4.4 Index Numbers and Base Periods</h3>

<p>Comparing growth becomes difficult when variables use different units or start at different levels.</p>

<div class="callout definition">
<strong>Index number.</strong> Express each value relative to a chosen base period set equal to 100.
</div>

<div class="fsaeq">
\[
\text{Index}
=
100\times
\frac{\text{Value}}{\text{Base value}}
\]
</div>

<h4>Worked Example: Rent Versus Salary</h4>

<p>Suppose monthly rent rises from HK$12,000 to HK$15,600 while salary rises from HK$18,000 to HK$21,600.</p>

<div class="fsaeq">
\[
100\times \frac{15600}{12000}=130
\]

\[
100\times \frac{21600}{18000}=120
\]
</div>

<p>On the original scale, salary values are larger. On the index scale, rent clearly grows faster.</p>

<div class="callout note">
<strong>Analogy.</strong> Index numbers start every runner at the same starting line: 100.
</div>

<div class="callout warning">
<strong>Where the analogy breaks.</strong> The starting line matters. Choosing an unusual base year can exaggerate or hide growth.
</div>

<p>The base-year interactive allows any year from 2018 to 2026 to be used as the starting point. With the default setting, the 2026 rent index is 130.0 and the salary index is 120.0.</p>

<p>An index of 130 means the value is 30% higher than in the base period. It does not mean 130 dollars or 130 percentage points.</p>

<pre class="r-code">rent_index <- 100 * 15600 / 12000
salary_index <- 100 * 21600 / 18000

cat("Rent index =", rent_index, "\n")
cat("Salary index =", salary_index, "\n")

pct_change <- (150-125)/125*100
cat("Year 2 to Year 3 change =", pct_change, "%\n")</pre>

<pre class="r-output">Rent index = 130
Salary index = 120
Year 2 to Year 3 change = 20 %</pre>

<div class="workbench">
<p><strong>WebR task.</strong> Change the base year and recompute the rent and salary indices. Verify that each series is divided by its own base-period value.</p>
</div>

<div class="callout note">
<strong>Ask Copilot.</strong> Generate index numbers for rent and salary using base year 2020 = 100 and explain the interpretation.</div>

<div class="callout warning">
<strong>Verification.</strong> Recompute at least one index by hand. Confirm that 15,600 relative to 12,000 gives 130 and not 30.</div>

<p><strong>Excel counterpart:</strong> =100*current/base.</p>
<p><strong>Python counterpart:</strong> index = 100 * value / base_value.</p>

<div class="practice">
<p><strong>Try 1.</strong> An index moves from 100 to 125 to 150. What is the percentage change from year 2 to year 3?</p>
<div class="answers"><p>(150 − 125) ÷ 125 = 20%.</p></div>
</div>

<div class="practice">
<p><strong>Quick check.</strong> An index of 130 with base year 2020 means what?</p>
<div class="answers"><p>The value is 30% higher than in 2020.</p></div>
</div>

<p><strong>Topic summary.</strong> Start with the question, not the chart. Use encodings that match human perception, choose charts that answer one question, use tables when exact values matter, and use index numbers when growth must be compared across different scales. In the next topic we turn the same tools around and ask how charts can mislead, distort or exclude readers.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Hong Kong district income and density table remains the primary local application.
   - US county choropleths retained only as explicitly labelled textbook illustrations, including their original regional interpretation.
   - AFL finalists example retained and labelled as an Australian textbook dataset (1987–2010).
   - Homeownership examples retained and explicitly labelled as the IMS 10,000-loan textbook dataset.

2. **Equation boxes fixed**
   - Mathematics-only boxes retained:
     - Circle area scaling and radius-doubling trap.
     - Index formula \(100 \times \text{value}/\text{base}\).
     - Rent index = 130 and salary index = 120 calculations.

3. **R code / workbench added**
   - R code and outputs retained for:
     - 40 vs 44 percentage difference.
     - Area scaling.
     - South +19%.
     - Canteen-price summaries.
     - Rent/salary indices.
     - 100 → 125 → 150 growth calculation.
   - WebR tasks retained in all four subtopics.
   - Added Ask-Copilot activities with verification checks in all four subtopics.

4. **Readings dropped or left empty**
   - No readings dropped because §10 contains no DELETE items.
   - Readings remain outside the lesson body.

5. **Examples / figures / widgets kept**
   - 40 vs 44 encoding comparison.
   - Encoding interactive (bar, dot, pie, heat-map, bubble).
   - IMS 10,000-loan pie-versus-bar comparison.
   - Overloaded-slide redesign and “South grew fastest (+19%)”.
   - Mosaic plots, including the standardised-stacked-bar contrast and alternate split order.
   - AFL filter example with `==` filtering and 1987–2010 years.
   - Seven canteen prices with item names.
   - Hong Kong district income and density table.
   - US county map illustrations and their textbook interpretation.
   - Rent-versus-salary index example.
   - Base-year interactive details (2018–2026; 2026 indices 130.0 and 120.0).

6. **Anything uncertain**
   - Interactive behaviour remains reconstructed from the frozen description rather than implementation code.
   - No raw data were supplied for the IMS homeownership dataset or AFL dataset, so explanations use only the verified information provided in the packet.