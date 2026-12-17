```html
<section class="lesson" data-topic="2.2">
  <h2>2.2 Importing and Checking</h2>

  <div class="fs15-deck">Companion slides for Topic 2.2 (Importing and Checking): <a href="slides/topics/W02/T2_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/rv19LKWk7Z8" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 2.1, you prepared a tidy data rectangle and saved it in a format that could survive being moved between software packages. Now the file is ready to open. Before you calculate a mean, draw a chart or ask Copilot for help, you need to answer a simpler question:</p>

  <p><strong>Study time: about 120 minutes.</strong></p>

  <p><strong>Did the file arrive in the form you expected?</strong></p>

  <p>Most mistakes in data analysis are not mathematical mistakes. They are import mistakes: missing rows, extra columns, wrong variable types, hidden missing-value codes and duplicated records. This topic introduces a routine for checking a file immediately after import. The routine takes only a few minutes and often prevents hours of confusion later.</p>

  <p>Throughout this topic we continue using the chapter's hall-survey file (120 residents; sleep hours, commute time, year of study, satisfaction score and gym use). Remember that this hall-survey file is different from the separate synthetic file <code>w02_survey_synthetic.csv</code> used in the slide deck. The two files contain different values and must not be merged mentally into one example.</p>

  <h3>2.2.1 Row and Column Counts</h3>

  <p>You spent the previous topic making sure each row represented one unit and each column represented one variable. The first import check simply asks whether that structure survived the journey.</p>

  <div class="callout definition">
    <strong>Core idea.</strong> Write down the expected number of rows and columns before opening the file. Take the expectation from the README, codebook, survey platform or data dictionary, not from the file itself. Then compare the imported shape with that independent expectation.
  </div>

  <p>A file that should contain 120 respondents and 6 variables ought to import as 120 × 6. If it arrives as 120 × 7, something changed. If it arrives as 119 × 6, something changed. The counts themselves do not identify the problem, but they tell you where to start looking.</p>

  <ul>
    <li><strong>One row short:</strong> check whether the header was interpreted incorrectly.</li>
    <li><strong>One column too many:</strong> look for a saved index column or a trailing comma.</li>
    <li><strong>Far too many rows:</strong> suspect a bad join or stacked files.</li>
    <li><strong>Far too few rows:</strong> suspect filtering, broken lines or import failures.</li>
  </ul>

  <h4>Worked Example: Shape Check</h4>

  <p>The hall-survey README states:</p>

  <ul>
    <li>120 respondents</li>
    <li>6 variables</li>
  </ul>

  <p>Before opening the file, write down <strong>120 × 6</strong>.</p>

  <p>After import, the software reports <strong>120 × 7</strong>.</p>

  <p>The row count is correct. The extra column turns out to be an empty column created by a trailing comma at the end of every line. The shape check found the problem before any analysis began.</p>

  <div class="callout note">
    <strong>Suitcases at the airport.</strong> Counting rows and columns is like counting your suitcases before leaving the airport. It is fast, and it catches obvious losses immediately. The analogy has limits: the correct number of suitcases does not guarantee that the contents are correct. Likewise, the correct shape does not prove that the imported values are correct. More checks still follow.
  </div>

  <h4>Worked Example: A Sales Export with Rows Missing</h4>

  <p>A sales export should contain 12 months for each of 30 stores, which is 360 rows, but only 330 appear, so 30 rows are missing. That is exactly one month for every store, so look at which months and which stores are present before you guess whether a month failed to export or a store closed.</p>

  <p>The count alone cannot tell you which explanation is right. But the pattern — 30 missing rows, one per store — narrows the search enormously: a whole month missing everywhere points to an export failure, while one store missing every month points to a closure. Counting first, guessing second.</p>

  <h4>Common Import Fingerprints</h4>

  <p>Different import settings leave characteristic clues.</p>

  <ul>
    <li><strong>Header problem:</strong> row count off by one.</li>
    <li><strong>Wrong separator:</strong> many columns collapse into one wide column.</li>
    <li><strong>Quote problem:</strong> text containing commas creates extra columns.</li>
    <li><strong>Skip-lines problem:</strong> notes above the header become fake observations.</li>
    <li><strong>Undeclared missing-value codes:</strong> counts appear correct but summaries become wrong.</li>
  </ul>

  <p>Files from SPSS (.sav), SAS, Stata and Excel carry additional metadata. A useful safety habit is to save a copy as CSV, reopen the CSV and verify that row counts, column counts and missing counts still match the original.</p>

  <h4>Hands-on: Fix a Five-Row Import</h4>

  <p>A small file arrives with five rows. Read it as an import check, not as data to analyse yet:</p>

  <table>
    <tr><th>id</th><th>age</th><th>faculty</th><th>gpa</th></tr>
    <tr><td>1</td><td>19</td><td>Arts</td><td>3.2</td></tr>
    <tr><td>2</td><td>twenty</td><td>Sci</td><td>2.9</td></tr>
    <tr><td>3</td><td>21</td><td>Arts</td><td>-99</td></tr>
    <tr><td>4</td><td>20</td><td></td><td>3.5</td></tr>
    <tr><td>5</td><td>22</td><td>Sci</td><td>3.8</td></tr>
  </table>

  <p>Three problems are visible before any calculation:</p>

  <ul>
    <li><strong>Age column type is text</strong>, because one cell says "twenty" instead of 20.</li>
    <li><strong>Mean GPA is −17.12</strong>, because a −99 code is being averaged in with the genuine values (3.2 + 2.9 − 99 + 3.5 + 3.8 = −85.6; −85.6 ÷ 5 = −17.12).</li>
    <li><strong>Faculty is blank for one row</strong> — one missing value to flag, not to fill in silently.</li>
  </ul>

  <p>The three fixes, in order:</p>

  <ol>
    <li>Fix "twenty" → 20, so the age column becomes numeric.</li>
    <li>Recode −99 → missing, so the GPA mean is computed over genuine values only.</li>
    <li>Flag the blank faculty as missing, and keep a note of it in the fix log.</li>
  </ol>

  <h4>Worked Example: Filtering and Denominators</h4>

  <p>After importing correctly, many analyses use only a subset of rows. Every filter changes the denominator.</p>

  <p>The illustration below is a small made-up example in the shape of the <code>nightgarden.csv</code> file — lines spoken in a British children's TV programme. The ten lines and their speakers are invented to show the filter working, not the file's real contents; what matters here is the filtering, not the words themselves.</p>

  <pre class="r-code">ng <- data.frame(
  speaker = c("iggle-piggle","makka-pakka","makka-pakka",
              "uppsy-daisy","makka-pakka","tombliboo",
              "makka-pakka","iggle-piggle","makka-pakka",
              "makka-pakka"),
  utterance = c("hello","pip","oo","hello","pip",
                "hello","oo","pip","hello","oo")
)

subset(ng, speaker == "makka-pakka")</pre>

  <pre class="r-output">       speaker utterance
2  makka-pakka       pip
3  makka-pakka        oo
5  makka-pakka       pip
7  makka-pakka        oo
9  makka-pakka     hello
10 makka-pakka        oo</pre>

  <p>The original file contains <strong>10 utterances</strong>. The filtered file contains <strong>6 utterances</strong>. Any percentage calculated after the filter must use 6 as its denominator, not 10.</p>

  <p>The same principle appears in a Hong Kong administrative dataset. Suppose the district-profile file contains all 18 District Council districts. Filtering for New Territories districts leaves 9 rows:</p>

  <ul>
    <li>Hong Kong Island: 4</li>
    <li>Kowloon: 5</li>
    <li>New Territories: 9</li>
  </ul>

  <p>Always record both counts.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> You expected 500 rows but imported exactly 1,000 rows. Give two possible causes and explain what you would check.</p>

    <p><strong>Quick Check Q1.</strong> An extra column called <code>Unnamed: 0</code> is most likely:</p>

    <ul>
      <li>a saved row index</li>
      <li>a new variable</li>
      <li>a missing value</li>
      <li>an encoding error</li>
    </ul>

    <div class="answers">
      <p><strong>Try 1 answer:</strong> Possible causes include an accidental append of the same file or a join that duplicated every observation. Check duplicated IDs and inspect the join keys.</p>

      <p><strong>Quick Check answer:</strong> A saved row index.</p>
    </div>
  </div>

  <h3>2.2.2 Variable Types</h3>

  <p>The shape is now correct. The next question moves inside the table.</p>

  <p><strong>What kind of thing is stored in each column?</strong></p>

  <div class="callout definition">
    <strong>Core idea.</strong> Every variable needs an appropriate type: number, text, category or date. The type determines what operations software allows and what summaries make sense.
  </div>

  <p>Software guesses types from appearances. Analysts assign types from meaning. The two do not always agree.</p>

  <p>A single value such as <code>twenty</code>, <code>N/A</code>, <code>45 </code> or <code>3,200</code> may cause an entire numeric column to be imported as text.</p>

  <p>Some values look numeric but are really labels:</p>

  <ul>
    <li>Student ID 0123456</li>
    <li>Resident ID</li>
    <li>Telephone number</li>
    <li>Faculty code 1–5</li>
    <li>Postal code</li>
  </ul>

  <p>None of these should ever be averaged.</p>

  <h4>Matching Measurement Scales to Types</h4>

  <ul>
    <li>Nominal scale → category</li>
    <li>Ordinal scale → ordered category</li>
    <li>Interval or ratio scale → number</li>
    <li>Time variable → date/time</li>
  </ul>

  <h4>Sorting Task: What Type Is Each Column?</h4>

  <p>Decide the right stored type for each of these, from meaning rather than appearance:</p>

  <ul>
    <li><strong>Commute minutes</strong> → number. A quantity to average.</li>
    <li><strong>Student ID 0123456</strong> → text. An identifier; the leading zero matters and the values must never be averaged.</li>
    <li><strong>Faculty code 1–5</strong> → category. The numbers are labels for faculties, not quantities; a "mean faculty code" is meaningless.</li>
    <li><strong>Date of survey</strong> → date. Stored as a calendar date so differences and ordering work.</li>
    <li><strong>Monthly rent (HK$)</strong> → number. A quantity to average, once currency symbols and commas are removed.</li>
    <li><strong>Satisfaction 1–5</strong> → ordered category. The numbers carry an order but the gaps between them are not necessarily equal, so treat the scale as ordinal first (see Topic 1.3).</li>
  </ul>

  <h4>Worked Example: Hall Survey</h4>

  <p>Suppose <code>resident_id</code> is imported as a number.</p>

  <p>That is technically possible but conceptually wrong. A resident ID identifies a person. It is not a measurable quantity. Convert it to text before analysis.</p>

  <p>Similarly, year of study is usually better summarised as category counts than as a single average such as "mean year = 2.3". The average hides whether the sample contains mostly Year 2 students, equal numbers across years or a bimodal mixture of Year 1 and Year 4 students.</p>

  <div class="callout note">
    <strong>Storage-jar analogy.</strong> Labels on storage jars determine how ingredients are used. A wrong label can ruin the recipe. The analogy breaks down because jars themselves can be mislabelled. Always inspect actual values, not only reported types.
  </div>

  <h4>Coercion and Information Loss</h4>

  <p>Changing one type into another is called coercion.</p>

  <ul>
    <li>R: <code>as.factor()</code>, <code>as.numeric()</code>, <code>as.Date()</code></li>
    <li>Python: <code>astype()</code>, <code>pd.to_datetime()</code></li>
    <li>Excel: Text to Columns, VALUE()</li>
  </ul>

  <p>Coercion can lose information. Converting <code>"12 mins"</code> to a number does not produce 12 automatically. It often produces a missing value instead.</p>

  <p>Count missing values before and after every conversion.</p>

  <h4>Examples from Practice</h4>

  <ul>
    <li>Income recorded as <code>30,000</code> is text until commas are removed.</li>
    <li>Blood pressure recorded as <code>120/80</code> contains two values and should be split into systolic and diastolic variables.</li>
  </ul>

  <div class="practice">
    <p><strong>Try 1.</strong> A column called <code>score</code> is imported as text because one cell contains <code>absent</code>. Give two reasonable solutions.</p>

    <p><strong>Quick Check Q1.</strong> A student ID should be stored as:</p>

    <ul>
      <li>text/category</li>
      <li>decimal number</li>
      <li>integer for averaging</li>
      <li>date</li>
    </ul>

    <div class="answers">
      <p><strong>Try 1 answer:</strong> Either keep the variable as text and analyse attendance separately, or recode <code>absent</code> to a declared missing value and convert the remaining values to numbers.</p>

      <p><strong>Quick Check answer:</strong> Text/category.</p>
    </div>
  </div>

  <h3>2.2.3 Missing-Value Codes (Blank, NA, −99)</h3>

  <p>A file can have the correct shape and the correct types yet still produce absurd results.</p>

  <p>Suppose Copilot reports that hall residents sleep only 2.53 hours per night on average. Before accepting the number, ask whether the column contains hidden codes.</p>

  <div class="callout definition">
    <strong>Core idea.</strong> Missing values may appear as blanks, NA, ".", −99, 999 or other sentinel codes. If those codes are treated as genuine values, summaries become misleading.
  </div>

  <p>The codebook decides what a code means. Never guess.</p>

  <p>One file may define:</p>

  <ul>
    <li>−97 = don't know</li>
    <li>−98 = refused</li>
    <li>−99 = not applicable</li>
  </ul>

  <p>Another file may use the same numbers differently.</p>

  <p>Codes often say <em>why</em> data are missing, and the reason can matter for the analysis. If it does, keep a separate reason variable recording it (don't know / refused / not applicable) alongside the recoded missing value, rather than letting the reason vanish when the code is removed.</p>

  <h4>Spot Codes Before You Find the Codebook</h4>

  <p>Simple validation rules help you to spot codes even before you find the codebook: an age between 15 and 100, a satisfaction score between 1 and 5, or hours per day no greater than 24. Any value outside its plausible range is either a code or an error, and either way it must be investigated rather than averaged.</p>

  <h4>Worked Example: sleep_column.csv (SYNTHETIC)</h4>

  <p>The synthetic file <code>sleep_column.csv</code> contains one variable, <code>sleep_h</code>.</p>

  <ul>
    <li>120 cells total</li>
    <li>9 blanks</li>
    <li>6 text entries "NA"</li>
    <li>5 entries coded as −99 (refused)</li>
    <li>100 genuine sleep values</li>
  </ul>

  <pre class="r-code">dat <- read.csv("sleep_column.csv")
sleep <- dat$sleep_h

sum(is.na(sleep))
mean(sleep, na.rm = TRUE)

sleep[sleep == -99] <- NA

sum(is.na(sleep))
mean(sleep, na.rm = TRUE)
median(sleep, na.rm = TRUE)</pre>

  <pre class="r-output">[1] 15
[1] 2.533333
[1] 20
[1] 7.61
[1] 7.5</pre>

  <p>The results deserve careful interpretation.</p>

  <ul>
    <li>15 values are initially recognised as missing.</li>
    <li>The mean is 2.53 hours because five −99 values are still being averaged.</li>
    <li>After recoding −99 to missing, there are 20 missing values.</li>
    <li>The mean rises to 7.61 hours.</li>
    <li>The median changes only slightly, from 7.4 to 7.5.</li>
  </ul>

  <p>The arithmetic behind the shift is easy to verify. The incorrect total is 266. Replacing five values of −99 with missing removes 495 hours from the calculation:</p>

  <ul>
    <li>266 + 495 = 761</li>
    <li>761 ÷ 100 = 7.61</li>
  </ul>

  <p>A mean far below the median is often a warning sign that hidden codes or extreme values require investigation.</p>

  <p>Excel cross-check:</p>

  <ul>
    <li><code>COUNTBLANK()</code> = 9</li>
    <li><code>COUNTIF("NA")</code> = 6</li>
    <li><code>COUNTIF(-99)</code> = 5</li>
    <li><code>AVERAGEIFS(...,">=0")</code> = 7.61</li>
  </ul>

  <div class="callout note">
    <strong>Reserved-table analogy.</strong> A reserved card occupies a seat but no customer is eating there. Sentinel values occupy cells but do not represent genuine measurements. The analogy is imperfect because the reason for missingness may itself contain information worth preserving.
  </div>

  <h4>Additional Synthetic Examples</h4>

  <p><strong>Ward blood-pressure file (SYNTHETIC).</strong></p>

  <ul>
    <li>40 patients</li>
    <li>38 valid readings</li>
    <li>2 values coded as 999</li>
    <li>Correct mean systolic pressure: 128.0</li>
    <li>Codes-kept mean: 171.55</li>
    <li>Sentinel shift: +43.55</li>
  </ul>

  <p><strong>Sha Tin PM2.5 file (SYNTHETIC).</strong></p>

  <ul>
    <li>24 rows</li>
    <li>20 recorded values</li>
    <li>4 values coded as −999</li>
    <li>Correct mean: 30.0</li>
    <li>Codes-kept mean: −141.5</li>
    <li>Zero-filled mean: 25.0</li>
    <li>Understatement from zero-filling: 5.0 (16.7%)</li>
  </ul>

  <p>Both examples demonstrate the same lesson: undeclared codes distort summaries, but replacing missing values with zero can also create distortion.</p>

  <p><strong>Short exercise (SYNTHETIC).</strong> Four values have a valid mean of 20.00. With one −99 code left in, the mean becomes −9.75. The shift is 1 × (−99 − 20) ÷ 4 = −29.75: a single undeclared code moves the mean by almost thirty points. Always recode before summarising.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> Compute the mean of 10, 12, −99 and 14. Then compute the mean again after recoding −99 as missing.</p>

    <p><strong>Quick Check Q1.</strong> A maximum age of 999 is most likely:</p>

    <ul>
      <li>a missing-value code</li>
      <li>a very old person</li>
      <li>a typo for 99</li>
      <li>a valid value</li>
    </ul>

    <div class="answers">
      <p><strong>Try 1 answer:</strong> As stored: (10 + 12 − 99 + 14)/4 = −15.75. After recoding: (10 + 12 + 14)/3 = 12.00. Difference = 27.75. The second mean describes the genuine observations.</p>

      <p><strong>Quick Check answer:</strong> A missing-value code.</p>
    </div>
  </div>

  <h3>2.2.4 First-Look Checklist</h3>

  <p>You have now seen the main import checks separately. The final step is to combine them into one routine that you run on every new file.</p>

  <div class="callout definition">
    <strong>The eight-step first-look checklist.</strong>
    <ol>
      <li>Compare rows × columns with expectations.</li>
      <li>Inspect column names.</li>
      <li>Check variable types.</li>
      <li>Count missing values and declared codes.</li>
      <li>Review minimum, maximum and mean of numeric variables.</li>
      <li>List unique values of categorical variables.</li>
      <li>Search for duplicate cases.</li>
      <li>Keep a written log of every fix.</li>
    </ol>
  </div>

  <p>The checklist is intentionally repetitive. The goal is not creativity. The goal is to catch problems while they are still cheap to fix.</p>

  <h4>Worked Example: Hall Survey</h4>

  <ul>
    <li>Shape: 120 × 6, exactly as expected.</li>
    <li>Column names: one variable appears as <code>hall </code> with a trailing space.</li>
    <li>Types: checked against meaning.</li>
    <li>Missing values: reviewed column by column.</li>
    <li>Ranges: checked for impossible values.</li>
    <li>Categories: reviewed for inconsistent spelling.</li>
    <li>Duplicates: searched by ID.</li>
    <li>Fix log: updated.</li>
  </ul>

  <p>The category check reveals:</p>

  <ul>
    <li>Science = 81</li>
    <li>science = 4</li>
    <li>SCI = 2</li>
  </ul>

  <p>Those are three spellings of one faculty, not three faculties.</p>

  <p>The duplicate check finds that student ID 1042 appears twice. If the duplicate is accidental, every downstream count and percentage becomes slightly inflated.</p>

  <div class="callout note">
    <strong>Doctor's triage.</strong> The checklist resembles triage in a clinic. The same quick checks happen in the same order every time. The analogy breaks down because some problems, especially biased sampling, will not appear on any dashboard. The next topic begins investigating questions that a file inspection alone cannot answer.
  </div>

  <h4>Checklist Items and What They Catch</h4>

  <ul>
    <li><strong>Max age = 212</strong> → range check.</li>
    <li><strong>Science vs science </strong> → category-values check.</li>
    <li><strong>student_id 1042 twice</strong> → duplicate check.</li>
    <li><strong>312 expected, 309 imported</strong> → count check.</li>
    <li><strong>score stored as text</strong> → type check.</li>
    <li><strong>income contains 40 blanks</strong> → missing-values check.</li>
  </ul>

  <h4>Ask Copilot, Then Verify</h4>

  <p>The checklist forms the first half of every Copilot lab in this course. Copilot can generate reports quickly, but you must verify each item against the file itself.</p>

  <p>Ask Copilot to draft count checks that compare the imported shape with expectations you supply yourself, rather than letting the tool invent them — for example, draft pandas code that loads <code>survey.csv</code>, prints the number of rows and columns, lists the column names, and prints a warning if the row count is not 312 or the column count is not 18. Read the draft before running anything: check that the expected numbers are yours (312, 18), not invented, and that it prints the column names so you can spot an <code>Unnamed: 0</code>.</p>

  <div class="workbench">
    <h4>WebR Workbench Task</h4>

    <p>Run a complete first-look audit on the hall-survey file.</p>

    <ol>
      <li>Import the dataset.</li>
      <li>Print shape and column names.</li>
      <li>Print variable types.</li>
      <li>Count missing values by column.</li>
      <li>Summarise numeric variables.</li>
      <li>List category values and frequencies.</li>
      <li>Search for duplicated IDs.</li>
      <li>Create a short audit log describing every issue found.</li>
    </ol>

    <p>Before using Copilot, write down what you expect to find. After Copilot produces its report, verify every count manually.</p>

    <p>The function below is a task template to run on your own file — adapt the file name and column names, then compare its output with your independent checks, number by number.</p>

    <pre class="r-code">first_look <- function(df) {
  cat("Shape:\n")
  print(dim(df))

  cat("\nColumn names:\n")
  print(names(df))

  cat("\nTypes:\n")
  print(sapply(df, class))

  cat("\nMissing values:\n")
  print(colSums(is.na(df)))

  num_cols <- sapply(df, is.numeric)

  cat("\nNumeric summaries:\n")
  print(summary(df[, num_cols, drop = FALSE]))

  cat("\nDuplicate rows:\n")
  print(sum(duplicated(df)))
}</pre>
  </div>

  <h4>Python and Excel Counterparts</h4>

  <ul>
    <li><strong>Python:</strong> use <code>df.shape</code>, <code>df.dtypes</code>, <code>df.isna().sum()</code>, <code>df.describe()</code> and <code>df.duplicated()</code>.</li>
    <li><strong>Excel:</strong> use filters, COUNTBLANK, COUNTIF, conditional formatting and PivotTables to perform equivalent checks.</li>
  </ul>

  <div class="practice">
    <p><strong>Try 1.</strong> Name two checklist items that would detect missing values coded as −99, and explain what each would show.</p>

    <p><strong>Quick Check Q1.</strong> Which checklist item would reveal the difference between <code>Science</code> and <code>science </code>?</p>

    <div class="answers">
      <p><strong>Try 1 answer:</strong> The missing-values check may reveal unusual counts once codes are recoded, while the range/minimum check may reveal impossible values such as −99 in a positive-only variable.</p>

      <p><strong>Quick Check answer:</strong> Listing the unique values of categorical variables.</p>
    </div>
  </div>

  <h3>Topic Summary</h3>

  <p>A tidy rectangle is only the beginning. After every import:</p>

  <ol>
    <li>Check the shape.</li>
    <li>Check the types.</li>
    <li>Check the missing-value codes.</li>
    <li>Run the eight-step first-look checklist.</li>
  </ol>

  <p>By the end of this topic you should be able to open a file and say, with evidence, that it appears internally consistent. That is a useful achievement, but it still leaves an unanswered question.</p>

  <p>The checklist can tell you whether the file looks clean. It cannot tell you <strong>how the data were collected</strong>.</p>

  <p>That question drives the next topic. A perfectly clean file can still support a weak claim if the study design was weak. In Topic 2.3 we move from checking the file itself to asking how the data came into existence and what conclusions the design allows us to make.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US examples appeared in the rendered source requiring replacement.
   - Retained and expanded Hong Kong examples already present: CUHK hall survey, Hong Kong district file (18 districts), Census & Statistics Department contexts, Sha Tin PM2.5 example.
   - The nightgarden example is a British children's TV programme and is now labelled as such in the body; its illustration rows are explicitly labelled as made-up values, not the file's real contents.

2. **Equation boxes fixed**
   - Deleted all four folded "EQUATION BLACKBOARD" sections.
   - No new equation boxes added because Topic 2.2 contains no genuine mathematics requiring symbolic display.
   - Complied with chapter-plan instruction that W2 equation boxes should contain mathematics only.

3. **R code / workbench added**
   - R example for filtering the nightgarden illustration, with printed subset output. The illustration rows are labelled as made-up values in the shape of the file, because the frozen source gives only the code and the count n = 10, not the file's contents.
   - R code for the sleep-column missing-value recode with the required outputs: 15, 2.53, 20, 7.61, 7.5.
   - WebR workbench task covering the complete first-look checklist, with the `first_look()` function labelled as a task template for the student to run on their own file.
   - Python and Excel counterparts for checklist activities.

4. **Readings dropped or retained**
   - No readings deleted because §10 lists no DELETE items.
   - Readings not printed in body text and no "Read:" or "Source:" sections included.
   - Verified readings remain for credits location only, per packet instructions.

5. **Examples, figures and widgets kept**
   - Preserved:
     - 120 × 6 expected vs 120 × 7 imported.
     - Sales export 360 expected vs 330 observed (restored in the revision; the draft's change notes had claimed it while the body lacked it).
     - Five-row fix-it table: age "twenty", GPA −99 (mean −17.12), blank faculty, with the three fixes (restored in the revision).
     - Nightgarden filtering example (n = 10 utterances; 6 kept after filtering).
     - 18 districts = 4 + 5 + 9.
     - Resident ID type correction.
     - Variable-type matching rules and the six-item type-choice sorting task (restored in the revision).
     - Validation rules: age 15–100, satisfaction 1–5, hours per day ≤ 24; keep a reason variable when the reason for missingness matters (restored in the revision).
     - Income "30,000" text example.
     - Blood pressure "120/80" split example.
     - Sleep-column file (120 cells; 9 blanks; 6 NA; 5 × −99; 100 genuine values).
     - Mean 2.53 vs 7.61 and median 7.4 → 7.5.
     - Try-1 calculation: −15.75 vs 12.00; difference 27.75.
     - Science 81 / science 4 / SCI 2.
     - student_id 1042 duplicate.
     - 312 expected vs 309 imported.
     - income 40 blanks.
     - max age 212.
     - Ask-AI prompt checking 312 rows / 18 columns (restored in the revision).
     - Deck synthetic examples:
       - Ward BP (128.0 vs 171.55; shift 43.55).
       - Sha Tin PM2.5 (30.0 vs 25.0 vs −141.5; understatement 5.0).
       - Short exercise: valid mean 20.00 vs codes-kept −9.75; shift −29.75 (added in the revision).

6. **Uncertainties / flags**
   - The nightgarden file's real contents are not in the frozen source and no `nightgarden.csv` exists in the slide data directory, so the filtering illustration uses explicitly labelled made-up rows. The teaching point (filtering changes the denominator) is unaffected.
   - Website and slide-deck sleep examples were kept distinct:
     - Website: `sleep_column.csv` (120 cells, 5 × −99, mean 7.61 after recoding).
     - Deck: `w02_survey_synthetic.csv` sleep variable (56 valid observations, mean 6.91, no −99 in sleep; −99 appears in commute).
   - This discrepancy is preserved and not merged.

7. **Revision method (Muse patch)**
   - The API revision call was refused three times (see audit §H: the model claimed the complete draft was truncated). Per the coordinator's 2026-12-15 guidance, Muse applied the audit fixes B1–B6 directly to the draft to produce this revision, and recorded each fix in the audit (§I). No topic was split into subtopic calls. The `first_look()` function is labelled as a task template. Week 2 remediation (2026-12-15): the "Quick diagnostic" callout was deleted — it repeated Try 1's 500-vs-1,000-rows question and answer verbatim; Try 1 is kept as the single version.

8. **CSV recovery (2026-12-16, Muse-only fix pass)**
   - `sleep_column.csv` recovered from the frozen standalone build's `FSWEBR_DATA` embedded-data store (`rewrite/fixpass/data/sleep_column.csv`): 120 rows, 9 blank, 6 "NA", 5 × −99, 100 genuine values.
   - The recovered file sums to 761.0, not the packet's 760.65 — the packet figure was wrong. Corrected the worked arithmetic (incorrect total 266, not 265.65; 266 + 495 = 761; 761 ÷ 100 = 7.61) and the R output block (first mean prints `[1] 2.533333`, not `[1] 2.53`). Prose rounded values (2.53, 7.61) are unchanged: they are 2dp restatements of the exact values.
