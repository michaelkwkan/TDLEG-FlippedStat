```html
<section class="lesson" data-topic="3.2">
  <h2>3.2 Distribution Shapes</h2>

  <div class="fs15-deck">Companion slides for Topic 3.2 (Distribution Shapes): <a href="slides/topics/W03/T3_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/Jf5wx2bXfqI" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 3.1, you counted values and checked denominators. Those counts are now turned into pictures. A frequency table tells us how many observations fall into each category; a distribution plot shows how a numerical variable is spread across the number line.</p>

  <p><strong>Study time: about 98 minutes (3.2.1 29 · 3.2.2 26 · 3.2.3 16 · 3.2.4 27).</strong></p>

  <p>This topic introduces the language that the rest of the chapter depends on. Before we calculate a centre or a measure of spread, we must first look at the shape of the data.</p>

  <h3>3.2.1 Histograms and Bin Width (29 min)</h3>

  <p>A histogram groups numerical values into intervals called <strong>bins</strong>. The bars touch because the scale is continuous. The choice of bin width is not a technical detail. It can change what you see.</p>

  <div class="callout definition">
    <p>A histogram is a summary of a numerical variable. Always report the sample size n and the bin width used to construct it.</p>
  </div>

  <p>Consider the synthetic CUHK sleep-hours dataset. There are 56 valid observations (3 blanks and 1 "unknown" are excluded and must be reported). The mean is 6.91 hours and the median is 7.0 hours.</p>

  <p>With a bin width of 1.0 hour, the counts are:</p>

  <ul>
    <li>[5,6): 7</li>
    <li>[6,7): 19</li>
    <li>[7,8): 25</li>
    <li>[8,9): 4</li>
    <li>[9,10): 1</li>
  </ul>

  <p>With a bin width of 0.5 hour, starting at 5 hours, the same data produce counts:</p>

  <ul>
    <li>3, 4, 9, 10, 16, 9, 3, 1, 1, 0</li>
  </ul>

  <p>Neither histogram is wrong. They emphasise different features of the same dataset. A good habit is to try several widths and describe only the features that remain visible across them.</p>

  <div class="fsaeq">
  \[
  \text{Density height}
  =
  \frac{\text{Bin count}}
       {n \times \text{Bin width}}
  \]
  </div>

  <p>For the 1-hour sleep histogram, the density heights are:</p>

  <ul>
    <li>0.125</li>
    <li>0.339</li>
    <li>0.446</li>
    <li>0.071</li>
    <li>0.018</li>
  </ul>

  <div class="fsaeq">
  \[
  \int f(x)\,dx = 1
  \]
  </div>

  <p>A density plot replaces bars with a smooth curve. The vertical axis is no longer a count. Instead, the total area under the curve equals 1.</p>

  <p>The synthetic commute dataset (n = 58 valid) provides another example. Its mean is 45.45 minutes and its median is 45.5 minutes. Using bins [0,30), [30,45), [45,60), [60,120), the counts are 12, 14, 17 and 15. The corresponding density heights are 0.0069, 0.0161, 0.0195 and 0.0043.</p>

  <p>The Australian Football League textbook dataset (2010 season, n = 176) illustrates another important lesson: software defaults differ. R’s <code>hist()</code> chooses 8 pretty bins, Python chooses 10, and an automatic choice gives 8 &mdash; three different pictures of the same 176 margins. Never describe a histogram before checking how it was constructed.</p>

  <pre class="r-code">sleep_counts_w1 &lt;- c(7,19,25,4,1)
sleep_counts_w05 &lt;- c(3,4,9,10,16,9,3,1,1,0)

sum(sleep_counts_w1)
sum(sleep_counts_w05)

# With the 56 sleep values in `sleep` (survey file):
# right = FALSE makes the bins left-closed, [a, b), as in the lists above:
# hist(sleep, breaks = seq(5, 10, by = 1), right = FALSE)    # width 1.0
# hist(sleep, breaks = seq(5, 10, by = 0.5), right = FALSE)  # width 0.5</pre>

  <pre class="r-output">[1] 56
[1] 56</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Build two histograms of the sleep-hours variable, one with width 1.0 and one with width 0.5. Write down three features that appear in both plots and one feature that appears in only one plot.</p>
    <p><strong>Python/Excel counterpart:</strong> Specify bin boundaries explicitly rather than accepting software defaults.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> If n = 100, what does the √n rule suggest as a starting point for the number of bins?</p>
    <div class="answers">
      <p>√100 = 10 bins.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> The sleep counts at width 1.0 are 7, 19, 25, 4, 1. What is n, and what does the tallest bar&rsquo;s density height of 0.446 mean?</p>
    <div class="answers">
      <p>n = 7 + 19 + 25 + 4 + 1 = 56. A density height of 0.446 over a 1.0-hour bin means 0.446 &times; 1.0 = 44.6% of the 56 sleep values fall in [7, 8).</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to draw a histogram of the sleep data with a bin width you choose and defend, rather than accepting the software default &mdash; then check that its bin counts sum to 56 and that it reports the bin width it used.</p>
  </div>

  <h3>3.2.2 Dotplots (26 min)</h3>

  <p>Histograms summarise values into groups. Dotplots do the opposite. Every observation remains visible.</p>

  <div class="callout note">
    <p>Dotplots work best for small and moderate sample sizes. When n becomes large, the dots overlap and the display loses clarity.</p>
  </div>

  <p>Consider the first 20 clinic waits:</p>

  <p>15, 12, 15, 8, 18, 15, 11, 9, 8, 8, 4, 4, 15, 9, 8, 10, 21, 13, 16, 16.</p>

  <p>Because repeated values are stacked, the tallest stacks immediately identify the most common waiting times. The values 8 and 15 tie as modes.</p>

  <p>Now imagine one further patient who waited 50 minutes. The new point would appear far to the right of the main cluster. The centre of the data would change only slightly, but the shape would immediately look more stretched.</p>

  <p>The same waits drive the bin-width slider in the workbench: slide it from 1 to 12 minutes and watch the waits over 40 minutes disappear into one broad bar at wide bins. A wide bin can hide the very tail you are trying to see.</p>

  <p>The sleep-hours dataset contains a stack of six observations at exactly 7.0 hours. A histogram hides that detail. A dotplot reveals it immediately.</p>

  <pre class="r-code">waits &lt;- c(15,12,15,8,18,15,11,9,8,8,
           4,4,15,9,8,10,21,13,16,16)

table(waits)</pre>

  <pre class="r-output">waits
 4  8  9 10 11 12 13 15 16 18 21
 2  4  2  1  1  1  1  4  2  1  1</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Create a stacked dotplot of the 20 clinic waits. Add a new value of 50 and describe what changes and what stays the same.</p>
    <p><strong>Python/Excel counterpart:</strong> Construct the stacking explicitly because many tools do not provide a built-in dotplot.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Scores: 6, 7, 7, 8, 8, 8, 9, 2. What does the dotplot reveal that the mean of 6.875 does not?</p>
    <div class="answers">
      <p>The score of 2 stands apart from the main cluster. The distribution is not centred evenly around the mean.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> In the 20 clinic waits, which waiting time occurs most often, and how many times?</p>
    <div class="answers">
      <p>8 and 15 tie as modes, 4 times each.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to build a dotplot of the 20 clinic waits. Many tools have no built-in dotplot, so ask it to construct the stacking explicitly and verify the stack heights against the <code>table(waits)</code> counts above (8 and 15 stacked 4 high).</p>
  </div>

  <h3>3.2.3 Stem-and-Leaf Plots (16 min)</h3>

  <p>A stem-and-leaf plot preserves the original data while showing shape. It is often described as a histogram that keeps the digits.</p>

  <div class="callout warning">
    <p>Always provide a key. Without a key, the values cannot be reconstructed.</p>
  </div>

  <p>For the quiz scores:</p>

  <p>33, 48, 53, 54, 54, 56, 57, 58, 60, 62, 63, 64, 65, 66, 68, 70, 70, 82</p>

  <p>The stem-and-leaf plot is:</p>

  <pre>
3 | 3
4 | 8
5 | 344678
6 | 0234568
7 | 00
8 | 2
  </pre>

  <p>Key: 5 | 3 means 53.</p>

  <p>The leaves are sorted. Counting all leaves gives n = 18. The plot therefore acts as both a graph and an ordered dataset.</p>

  <p>The mean is 60.17 and the median is 61.0. The shape already hints that the median may sit slightly above the mean.</p>

  <pre class="r-code">scores &lt;- c(33,48,53,54,54,56,57,58,
            60,62,63,64,65,66,68,70,70,82)

mean(scores)
median(scores)</pre>

  <pre class="r-output">[1] 60.16667
[1] 61</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Reconstruct the original quiz scores from the stem-and-leaf plot. Verify that the reconstructed dataset contains 18 values.</p>
    <p><strong>Python/Excel counterpart:</strong> Compare the leaf counts with the corresponding histogram bar counts. They should agree exactly.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Given 1 | 2 5 8 ; 2 | 0 3 3 7 ; 3 | 1, list the data values.</p>
    <div class="answers">
      <p>12, 15, 18, 20, 23, 23, 27, 31.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> How many leaves sit on the stem 6 in the quiz-score plot, and what values do they give?</p>
    <div class="answers">
      <p>Seven leaves (0, 2, 3, 4, 5, 6, 8): 60, 62, 63, 64, 65, 66, 68. The leaf counts must match the histogram bar counts exactly.</p>
    </div>
  </div>

  <h3>3.2.4 Modality, Skew and Heavy Tails (27 min)</h3>

  <p>You can now draw a distribution. The next step is to describe it. Throughout the rest of this chapter, shape comes before centre.</p>

  <div class="callout definition">
    <p>Describe shape using modality, skew, tails, gaps and outliers. Only after that should you summarise centre and spread.</p>
  </div>

  <p><strong>Modality</strong> refers to the number of prominent peaks.</p>

  <ul>
    <li>Unimodal: one clear peak</li>
    <li>Bimodal: two clear peaks</li>
    <li>Multimodal: more than two peaks</li>
    <li>Uniform: no clear peak at all &mdash; every value roughly equally likely</li>
  </ul>

  <p>For each of the five shapes &mdash; unimodal, bimodal, uniform, right-skewed, left-skewed &mdash; ask where the mean sits relative to the median, and why. In a right-skewed shape the mean is pulled above the median; in a left-skewed shape it is pulled below; in a symmetric or uniform shape the two centres sit close together.</p>

  <p>The clinic waits dataset is approximately unimodal. The combined commute times of MTR users and bus users may appear bimodal because two groups have been mixed together.</p>

  <p><strong>Skew</strong> is named after the direction of the long tail, not the location of the peak.</p>

  <ul>
    <li>Right-skewed: tail extends right</li>
    <li>Left-skewed: tail extends left</li>
    <li>Symmetric: tails are roughly balanced</li>
  </ul>

  <p>The sleep-hours dataset has moment skewness 0.06, indicating an almost symmetric shape. The quiz scores have skewness −0.51, indicating moderate left skew. The counterexample dataset [5, 5, 5, 9, 9, 9, 9, 9, 9, 15] has mean 8.4, median 9.0 and skewness 0.75, indicating right skew.</p>

  <p>Heavy tails refer to a greater frequency of extreme observations than a bell-shaped distribution would predict.</p>

  <p>To see how heavy a tail can be, compare a bell-shaped distribution with the same centre and spread. For a standard normal distribution, the density at x = 0 is 0.399 and at x = 3 it is only 0.0044, with P(Z &gt; 3) ≈ 0.0013 — barely more than one value in a thousand lies that far out. A heavy-tailed distribution puts much more probability that far from the centre.</p>

  <div class="callout extension">
  <p><strong>Extension — A heavier tail: the standardised Laplace distribution.</strong> Prerequisite: you are comfortable with a density function, and with the idea of standardising a distribution so that its variance is 1. The variance formula for the Laplace distribution is given inside the box. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <p>The Laplace distribution is a symmetric, sharply peaked distribution with heavier tails than the normal distribution. Its density is \(f(x) = \frac{1}{2b} e^{-|x|/b}\), where b is the scale, and its variance is \(2b^2\). To compare it fairly with the standard normal, it must first be standardised to unit variance: setting \(2b^2 = 1\) gives \(b = 1/\sqrt{2}\), the unit-variance version.</p>

  <p>For that standardised Laplace distribution, the density at x = 0 is 0.707 and at x = 3 it is 0.0102, with P(Z &gt; 3) ≈ 0.0072. Compare that with the standard normal's P(Z &gt; 3) ≈ 0.0013: the tail probability is about 5.3 times larger. The same centre and the same spread, yet a value beyond 3 is more than five times as likely — that is what a heavy tail means in numbers.</p>

  <p>Name the Laplace scale whenever you use these numbers. A naive b = 1 Laplace has variance 2, not 1, and gives different values entirely: density 0.500 at x = 0, 0.0249 at x = 3, and P(Z &gt; 3) ≈ 0.0249.</p>
  </div>

  <p>The AFL 2010 winning-margin dataset provides the chapter's main large example. Most matches were decided by fewer than 50 points, while a small number exceeded 100 points. The distribution is unimodal and right-skewed.</p>

  <p>Summary statistics for that dataset:</p>

  <ul>
    <li>n = 176</li>
    <li>Mean = 35.32</li>
    <li>Median = 30.5</li>
    <li>s = 26.12</li>
    <li>Q1 = 13</li>
    <li>Q3 = 50.25</li>
  </ul>

  <p>The fact that the mean exceeds the median is consistent with the right-skewed shape. Topic 3.3 explains why.</p>

  <p>A small seedling dataset makes the same point in miniature: median 59.5, mean 59.79. The two centres sit close together, as they should for a roughly symmetric shape &mdash; and the small gap, mean just above median, already hints at which side the longer tail lies.</p>

  <p>For the grouped clinic waits example (n = 48), 62.5% waited 30 minutes or less, 8.33% waited more than 60 minutes, the median estimate is 24.4 minutes and the mean estimate is 29.4 minutes. The longer waits pull the mean to the right.</p>

  <pre class="r-code">shape_summary &lt;- data.frame(
  Dataset = c("Sleep","Quiz","Counterexample"),
  Skewness = c(0.06,-0.51,0.75)
)

shape_summary</pre>

  <pre class="r-output">         Dataset Skewness
1          Sleep     0.06
2           Quiz    -0.51
3 Counterexample     0.75</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Draw a histogram of the sleep-hours data and write a shape description containing n, modality, skew, tails and any possible outliers. Then compare your description with one generated by Copilot and verify every claim against the graph.</p>
    <p><strong>Python/Excel counterpart:</strong> Produce the same histogram and compare the software-generated description with your own.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Insurance claims: most are small, but a few are extremely large. What shape would you expect?</p>
    <div class="answers">
      <p>Right-skewed with a heavy right tail.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> A distribution has mean 35.32 and median 30.5. Which tail is likely longer, and why?</p>
    <div class="answers">
      <p>The right tail: the mean sits above the median because large values pull it to the right, the typical sign of right skew.</p>
    </div>
  </div>

  <p>You can now count a variable, draw its distribution and describe its shape. The next topic asks a natural follow-up question: where is the centre of that distribution? The answer will depend on the shapes you have just learned to recognise.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Hong Kong-focused examples promoted: CUHK sleep hours, commute times and clinic waits.
   - AFL dataset retained only as the explicitly labelled Australian Football League 2010 textbook dataset.
   - No US Census, IRS or US institutional examples retained.
   - Dollar references replaced by Hong Kong-context examples where needed.

2. **Equation boxes fixed**
   - Equation boxes contain mathematics only:
     - Density height formula.
     - Area-under-density equals 1 statement.
   - Shape vocabulary (unimodal, skew, heavy tails) moved into prose and callouts.

3. **R code / workbench added**
   - Added runnable R code and outputs for:
     - Histogram count verification.
     - Dotplot frequency counts.
     - Quiz-score mean and median.
     - Shape-summary table.
   - Added one WebR workbench task per subtopic.
   - Added Python/Excel counterpart guidance.

4. **Readings**
   - No DELETE-list readings existed.
   - Reading material omitted from lesson body and left for credits handling.

5. **Examples / figures / widgets kept**
   - Sleep histogram examples with both bin widths and exact counts, including the sleep mean (6.91) and median (7.0), the commute mean (45.45) and median (45.5), the software-default bin counts (R 8, Python 10, auto 8), the bin-width slider (1 to 12 minutes), the uniform shape, and the standardised Laplace scale (b = 1/&radic;2) with densities at 0 (0.399 / 0.707).
   - Density heights for sleep and commute examples.
   - Clinic waits (20 waits) and the 50-minute additional patient question.
   - Quiz-score stem-and-leaf example with exact values.
   - Seedling example restored in the revision (median 59.5, mean 59.79) in 3.2.4.
   - Counterexample dataset with mean 8.4, median 9.0 and skewness 0.75.
   - Clinic waits grouped summary (62.5%, 8.33%, median estimate 24.4, mean estimate 29.4).
   - Normal versus Laplace tail comparison numbers.
   - AFL 2010 summary statistics.
   - Shape vocabulary: unimodal, bimodal, symmetric, left-skewed, right-skewed, heavy-tailed.
   - Required Try 1 practice retained for all four subtopics, plus one Quick Check per subtopic and the Ask-AI tasks for the histogram bin width (3.2.1), the dotplot (3.2.2) and the shape description (3.2.4) &mdash; restored in the revision; the draft had Try 1 only.

6. **Uncertainties**
   - The packet references verified slide-deck code and datasets that were not directly available in the conversation. R outputs were therefore restricted to computations that can be reproduced directly from the supplied values.
   - Interactive widget behaviour was described conceptually rather than implemented because exact UI specifications were not provided.
   - All R outputs were recomputed by the auditor in Python; R itself was not run on this VM. The 3.2.1 <code>hist()</code> calls are shown commented because the 56 sleep values live in the survey file, not in the packet; only the count verification was executed.

7. **Core + Extension restructuring (2026-12-15, BRIEF §10)**
   - The standardised Laplace (b = 1/√2) material in 3.2.4 moved into one Extension box, in place, fully taught (definition, variance 2b², densities 0.707 / 0.0102, P(Z &gt; 3) ≈ 0.0072, 5.3× ratio, naive-b = 1 warning with its own values 0.500 / 0.0249 / 0.0249). All numbers re-verified in Python; nothing deleted, nothing changed.
   - The core keeps the standard-normal baseline (f(0) 0.399, f(3) 0.0044, P(Z &gt; 3) ≈ 0.0013) plus a glue sentence defining heavy tails in words, so the core still reads coherently and every Quick Check / Try item remains doable from the core alone.
   - Word counts (body-only, tags stripped, whitespace split): core 1,953 / extension 243 / total 2,196.