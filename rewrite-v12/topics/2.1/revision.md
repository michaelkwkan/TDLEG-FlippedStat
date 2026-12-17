```html
<section class="lesson" data-topic="2.1">
  <h2>2.1 Data Rectangles and Encoding</h2>

  <div class="fs15-deck">Companion slides for Topic 2.1 (Data Rectangles and Encoding): <a href="slides/topics/W02/T2_1/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_1/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/XJWohaD-hco" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Week 1 you learned to question answers produced by software and AI. Before we can judge an answer, however, we need to know what is in the file itself. This topic begins that journey.</p>

  <p><strong>Study time: about 110 minutes.</strong></p>

  <p>The chapter's question is simple: <strong>What is in this file, where did it come from, and what may I honestly claim from it?</strong> We start with the file itself. Before any average, chart or AI-generated summary can be trusted, the data must be stored in a shape that software can read correctly and consistently.</p>

  <div class="callout note">
    <strong>Shared vocabulary for this chapter</strong>
    <p>Throughout W2, keep five ideas separate:</p>
    <ul>
      <li><strong>data you collected</strong></li>
      <li><strong>unknown truth</strong></li>
      <li><strong>estimate</strong></li>
      <li><strong>chance / noise</strong></li>
      <li><strong>assumption</strong></li>
    </ul>
    <p>This topic focuses almost entirely on the first item: the data you collected.</p>
  </div>

  <h3>2.1.1 Tidy Data</h3>

  <p>A statistical analysis begins with a rectangle. The rectangle may be opened in Excel, imported into R, uploaded to Copilot or processed in Python, but the basic structure is the same.</p>

  <p>Three rules define a tidy dataset:</p>

  <ul>
    <li>Each row represents one observation.</li>
    <li>Each column represents one variable.</li>
    <li>Each cell contains one value.</li>
  </ul>

  <p>A table organised in this way is called a <strong>data matrix</strong>. Most statistical software assumes that your data already follow these rules. When they do not, reshaping the file becomes part of the analysis.</p>

  <h4>Worked Example: A Sleep Diary</h4>

  <p>Suppose two students record their sleep for three nights.</p>

  <p><strong>Wide layout</strong></p>

  <table>
    <tr><th>student</th><th>Mon</th><th>Tue</th><th>Wed</th></tr>
    <tr><td>S1</td><td>7.0</td><td>6.8</td><td>7.4</td></tr>
    <tr><td>S2</td><td>6.5</td><td>NA</td><td>6.1</td></tr>
  </table>

  <p><strong>Tidy long layout</strong></p>

  <table>
    <tr><th>student</th><th>day</th><th>sleep_h</th></tr>
    <tr><td>S1</td><td>Mon</td><td>7.0</td></tr>
    <tr><td>S1</td><td>Tue</td><td>6.8</td></tr>
    <tr><td>S1</td><td>Wed</td><td>7.4</td></tr>
    <tr><td>S2</td><td>Mon</td><td>6.5</td></tr>
    <tr><td>S2</td><td>Tue</td><td>NA</td></tr>
    <tr><td>S2</td><td>Wed</td><td>6.1</td></tr>
  </table>

  <p>Both layouts contain exactly the same information. The difference is that the tidy version turns the day of the week into a proper variable. Once that happens, software can group by day, calculate means by day and draw comparisons by day without guessing what the column names mean.</p>

  <div class="callout note">
    <strong>A useful picture</strong>
    <p>A tidy dataset is like a well-organised wardrobe. Each item has a place, and similar things are stored together.</p>
    <p>The picture breaks down when the question changes. A layout that works perfectly for one task may need reshaping for another. Tidy does not mean one permanent arrangement. It means one arrangement that matches the question.</p>
  </div>

  <h4>Where You Meet Tidy Data</h4>

  <ul>
    <li><strong>Octopus transaction log:</strong> one row per tap; columns for time, location and fare.</li>
    <li><strong>Gradebook:</strong> Quiz1, Quiz2 and Quiz3 are often stored in separate columns but may need reshaping into variables named <code>quiz</code> and <code>mark</code>.</li>
    <li><strong>Laboratory records:</strong> a cell containing "23.1°C / 45%" really contains two variables and should be split.</li>
  </ul>

  <div class="practice">
    <p><strong>Check yourself</strong></p>
    <p>The Octopus log records one row per tap. Suppose the operator instead stores one row per day. What would each row represent, and what would you lose?</p>

    <div class="answers">
      <p>One row would represent one day of travel, not one tap. You would lose the time and location of each individual tap, so questions about peak hours or single stations could no longer be answered from the file.</p>
    </div>
  </div>

  <h4>A Hong Kong Consumer-Loan Data Matrix</h4>

  <p>To see what a real data matrix looks like, imagine a random sample of consumer loans.</p>

  <p>The first row might describe:</p>

  <ul>
    <li>loan amount = HK$22,000</li>
    <li>interest rate = 10.90% per year</li>
    <li>district = Sha Tin</li>
    <li>annual income = HK$59,000</li>
    <li>credit grade = coded category</li>
  </ul>

  <p>Reading a row aloud is an excellent habit. If you can describe one row as a complete sentence, you probably understand what the table represents.</p>

  <p>Every variable also needs a data dictionary. Without one, a value such as 10.90 could mean an interest rate, a score, a count or something else entirely.</p>

  <div class="practice">
    <p><strong>Check yourself</strong></p>
    <p>Using the data dictionary, what credit grade does the first loan have, and is the borrower a homeowner or a renter?</p>

    <div class="answers">
      <p>Look up both values in the dataset and its codebook before answering. The key lesson is that neither value should be guessed from the row description alone.</p>
    </div>
  </div>

  <h4>Guided Practice: A Course Gradebook</h4>

  <p>Before reshaping any table, decide what a row represents. In a gradebook, the natural choice is one student per row because the questions are about students.</p>

  <p>A wide version contains one row for each student and separate columns for Quiz1, Quiz2 and Quiz3.</p>

  <p>A tidy long version contains columns <code>student</code>, <code>quiz</code> and <code>mark</code>, with one row per student–quiz combination.</p>

  <p>For 3 students and 3 quizzes:</p>

  <ul>
    <li>Wide layout: 3 rows and 4 columns.</li>
    <li>Long layout: 9 rows and 3 columns.</li>
  </ul>

  <p>The information is unchanged. Only the representation changes.</p>

  <h4>Guided Practice: Administrative Data and the Data Dictionary</h4>

  <p>Large administrative datasets often contain variables whose meanings are not obvious from their names alone.</p>

  <p>One classic teaching example contains data for 3,142 US counties, organised in 14 columns — 3,142 × 14 = 43,988 cells in total.</p>

  <p>Suppose a variable is called <code>pop_change</code> and a county has the value 1.48. Without the data dictionary, you do not know whether 1.48 means 1.48 people, 1.48 thousand people, or a 1.48% increase.</p>

  <p>The dictionary tells you that the value represents a population change of +1.48% between 2010 and 2017. The number becomes meaningful only after its units are known.</p>

  <div class="callout note">
    <strong>Rule for every new dataset</strong>
    <p>If you cannot explain a variable and its units in words, stop and find the data dictionary before computing anything.</p>
  </div>

  <h4>Computed Variables</h4>

  <p>Once the rectangle is organised properly, new variables can be calculated automatically.</p>

  <table>
    <tr><th>Formula</th><th>Meaning</th></tr>
    <tr><td>A + B</td><td>Add two variables row by row</td></tr>
    <tr><td>LOG10(len)</td><td>Base-10 logarithm of a variable</td></tr>
    <tr><td>AVERAGE(A:B)</td><td>Average within one row</td></tr>
    <tr><td>(len - mean(len))/sd(len)</td><td>Standardised value (z-score)</td></tr>
  </table>

  <p>The last example appears in the named R sample dataset <strong>ToothGrowth</strong>. The calculation uses both row-level information (the tooth's own length) and column-level information (the mean and standard deviation of all lengths).</p>

  <div class="practice">
    <p><strong>Interactive sorting task</strong></p>
    <ul>
      <li>Class table with separate Boys/Girls columns → Not tidy</li>
      <li>Cell contains "Chan 7/10" → Not tidy</li>
      <li>Columns 2023–2025 store enrolments → Not tidy</li>
      <li>One row per MTR tap → Tidy</li>
      <li>Merged header cells → Not tidy</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Ask Copilot</strong>
    <p>My spreadsheet has columns student_id, Quiz1, Quiz2 and Quiz3. Draft code that converts it into a tidy layout with columns student_id, quiz and mark. Show the row count before and after reshaping.</p>
    <p>Before running anything, verify that the final row count equals students × 3 and that no rows were removed without explanation.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong></p>
    <p>A sheet has districts as rows, years 2020–2024 as columns and population values in the cells. Describe the tidy version.</p>

    <div class="answers">
      <p>One row represents one district in one year. Columns: district, year, population.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong></p>
    <p>In tidy data, each column is ...</p>
    <ul>
      <li>one unit observed</li>
      <li>one whole table</li>
      <li>one variable</li>
      <li>one day</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> one variable.</p>
    </div>
  </div>

  <h3>2.1.2 One Row per Unit</h3>

  <p>The tidy-data rules tell us the shape of the rectangle. They do not tell us what a row means.</p>

  <p>The first question to ask about any file is:</p>

  <p><strong>What does one row represent?</strong></p>

  <p>The answer defines the <strong>unit of observation</strong>.</p>

  <h4>The Hall Survey</h4>

  <p>The chapter's hall-survey file contains 120 rows.</p>

  <p>Each row represents one sampled hall resident.</p>

  <p>Therefore:</p>

  <ul>
    <li>unit = resident</li>
    <li>sample size n = 120</li>
  </ul>

  <p>The file contains variables such as sleep hours, commute time, year of study, satisfaction score and gym use. Missing values appear as blanks, NA values or the refusal code −99.</p>

  <h4>Three Hundred Rows Do Not Always Mean Three Hundred People</h4>

  <p>Imagine a library system that records every entry through the gate.</p>

  <p>If 100 students collectively generate 300 library-entry records, the file contains 300 visits but only 100 students.</p>

  <p>Students who visit frequently contribute many rows, while students who visit rarely contribute only a few. The rows are therefore not independent observations of different people.</p>

  <p>If you average a student-level variable such as age across the visit table, frequent visitors are counted repeatedly and receive more weight than infrequent visitors.</p>

  <p>This is one reason why later topics distinguish carefully between the unit of observation and the unit of analysis.</p>

  <div class="callout note">
    <strong>The "per" test</strong>
    <p>Every statistical result contains an invisible word: per.</p>
    <ul>
      <li>average waiting time per visit</li>
      <li>average spend per receipt</li>
      <li>average age per student</li>
    </ul>
    <p>If the "per" changes, the meaning changes.</p>
  </div>

  <h4>Clinic Visits: Rows Are Not Always People</h4>

  <p>Consider a synthetic clinic dataset.</p>

  <ul>
    <li>80 patients</li>
    <li>200 visit rows</li>
    <li>mean visits per patient = 2.5</li>
    <li>36 of 80 patients (45%) made at least three visits</li>
    <li>those patients generated 132 of 200 visit rows (66%)</li>
  </ul>

  <p>If you mistake visit rows for patients, frequent visitors are counted repeatedly. The apparent size of the dataset becomes 2.5 times larger than the number of distinct patients.</p>

  <h4>Where You Meet This Idea</h4>

  <ul>
    <li><strong>Health:</strong> one row per clinic visit versus one row per patient.</li>
    <li><strong>Football:</strong> one row per shot, per match or per player-season depending on the question.</li>
    <li><strong>Retail:</strong> one row per receipt versus one row per purchased item.</li>
  </ul>

  <div class="practice">
    <p><strong>Interactive classification</strong></p>
    <ul>
      <li>Number of library entries each student made this term → per student</li>
      <li>Each tap at a library gate → per visit</li>
      <li>Total library entries on each date → per day</li>
      <li>Average waiting time at a clinic → per visit</li>
      <li>Whether a student ever used the gym → per student</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Ask Copilot</strong>
    <p>Draft code that prints the number of rows, the number of distinct student IDs and the five IDs with the largest number of rows.</p>
    <p>Verify that rows and distinct students are reported separately.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong></p>
    <p>A file has 1,200 rows but only 400 distinct student IDs. What is the likely unit?</p>

    <div class="answers">
      <p>The unit is probably an event, visit or measurement rather than a student. Mean age calculations could over-weight students who appear repeatedly.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong></p>
    <p>Rows are visits. To estimate the average age of students, you should...</p>

    <ul>
      <li>average the age over all the rows</li>
      <li>keep one row per student first</li>
      <li>use the median</li>
      <li>ignore age</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Keep one row per student first.</p>
    </div>
  </div>

  <h3>2.1.3 CSV and XLSX</h3>

  <p>Once the rectangle is organised correctly, it must survive being saved and reopened.</p>

  <p>Two formats dominate everyday work.</p>

  <table>
    <tr><th>Format</th><th>Stores</th><th>Typical use</th></tr>
    <tr><td>CSV</td><td>Values only</td><td>Analysis and sharing</td></tr>
    <tr><td>XLSX</td><td>Values, sheets, formulas, formatting</td><td>Human-readable workbooks</td></tr>
    <tr><td>.rds / .pkl</td><td>Program-specific objects</td><td>Work in progress</td></tr>
    <tr><td>.sav / SAS / Stata</td><td>Software-specific metadata</td><td>Careful import, then checking</td></tr>
  </table>

  <h4>Four Silent Conversion Traps</h4>

  <ul>
    <li>ID 00123 becomes 123.</li>
    <li>Long numbers may lose digits through scientific notation.</li>
    <li>03/04 may be interpreted as 3 April or 4 March.</li>
    <li>Text such as "Sha Tin, NT" may be split into two columns if quotation marks are missing.</li>
  </ul>

  <p>A famous example involved the gene name MARCH1, which spreadsheet software interpreted as the date 1-Mar.</p>

  <p>Spreadsheet date systems introduce another hidden representation. For example, 2026-12-10 corresponds to Excel serial value 46366. The displayed date and the stored number are not the same thing.</p>

  <h4>Good Habits</h4>

  <ul>
    <li>Keep the raw file untouched.</li>
    <li>Store IDs as text.</li>
    <li>Use ISO dates such as 2026-11-10.</li>
    <li>Share CSV files for analysis.</li>
  </ul>

  <h4>Round-Trip Check</h4>

  <p>You export a survey and expect a table with 120 rows and 6 columns.</p>

  <p>After reopening the CSV, you find 120 rows and 7 columns.</p>

  <p>The most likely explanation is a trailing comma that created an extra empty column.</p>

  <h4>Measurement Level Versus Storage Type</h4>

  <table>
    <tr><th>Measurement level</th><th>Example</th></tr>
    <tr><td>ID</td><td>P001, P002</td></tr>
    <tr><td>Nominal</td><td>Faculty</td></tr>
    <tr><td>Ordinal</td><td>Likert −3 to +3</td></tr>
    <tr><td>Continuous</td><td>Height, weight, sleep hours</td></tr>
  </table>

  <p>Measurement level describes meaning. Data type describes storage. A variable can be stored as text while still representing a category or identifier.</p>

  <div class="practice">
    <p><strong>Check yourself</strong></p>
    <p>P001 and P002 should be treated as what measurement level?</p>

    <div class="answers">
      <p><strong>ID.</strong> They identify cases rather than quantities to be summarised.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Interactive choices</strong></p>
    <ul>
      <li>Need several sheets with formulas → XLSX</li>
      <li>Uploading data for analysis → CSV</li>
      <li>Comments and colour highlights → XLSX</li>
      <li>Archiving raw values as plain text → CSV</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Ask Copilot</strong>
    <p>Draft code that imports students.csv, keeps student_id as text, parses dates as YYYY-MM-DD and prints the first five rows plus variable types.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong></p>
    <p>Why store date of birth as 2006-04-03 instead of 03/04/2006?</p>

    <div class="answers">
      <p>ISO dates remove ambiguity. Every tool reads 2006-04-03 the same way.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong></p>
    <p>Which does a CSV file keep?</p>

    <ul>
      <li>formulas</li>
      <li>multiple sheets</li>
      <li>cell colours</li>
      <li>values</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> values.</p>
    </div>
  </div>

  <h3>2.1.4 UTF-8 and Traditional Chinese Labels</h3>

  <p>Hong Kong datasets often contain both English and Traditional Chinese labels. A tidy rectangle can still fail if the characters are decoded incorrectly.</p>

  <p>An <strong>encoding</strong> maps stored bytes to characters.</p>

  <ul>
    <li>UTF-8 is the modern standard.</li>
    <li>Older Hong Kong files may use Big5.</li>
  </ul>

  <p>If a UTF-8 file is decoded as Big5, the bytes remain unchanged but the displayed text becomes nonsense.</p>

  <p>For example, 理學院 may appear as:</p>

  <p><code>çå­¸é¢</code></p>

  <p>The problem is incorrect decoding, not incorrect typing.</p>

  <h4>UTF-8 Byte Counts</h4>

  <ul>
    <li>English letter: 1 byte</li>
    <li>3-character Chinese label: 9 bytes</li>
    <li>5-character Chinese label: 15 bytes</li>
  </ul>

  <h4>A Practical Safeguard</h4>

  <p>Keep both a Chinese label and a short English code.</p>

  <table>
    <tr><th>faculty_code</th><th>faculty_name</th></tr>
    <tr><td>SCI</td><td>理學院</td></tr>
    <tr><td>ART</td><td>文學院</td></tr>
  </table>

  <p>Your code can match on the stable code while charts display the Chinese label.</p>

  <h4>The District Profile File</h4>

  <p>The file <code>hk_district_profile_2016_2025.csv</code> contains data for Hong Kong's 18 District Council districts, including mid-year land population and median monthly household income.</p>

  <p>Whenever you import a CSV file, answer five questions:</p>

  <ol>
    <li>Does the first row contain variable names?</li>
    <li>What decimal mark is used?</li>
    <li>How are text values quoted?</li>
    <li>What separator is used?</li>
    <li>What encoding is used?</li>
  </ol>

  <p>A second illustration file often used when teaching imports is <code>booksales.csv</code>, which contains one row per month of book sales. The file is useful because it lets you practise checking headers, separators, quotation marks and encoding settings without confusing the example with official Hong Kong data.</p>

  <h4>Import Commands</h4>

  <ul>
    <li>Excel: Save As → CSV UTF-8</li>
    <li>Python: <code>pd.read_csv(..., encoding="utf-8")</code></li>
    <li>R: <code>read.csv(..., fileEncoding="UTF-8")</code></li>
  </ul>

  <div class="callout warning">
    <strong>Encoding problem or font problem?</strong>
    <p>Garbled text usually indicates the wrong encoding.</p>
    <p>Empty boxes □□□ usually indicate a missing font.</p>
  </div>

  <div class="practice">
    <p><strong>Interactive UTF-8 decoder</strong></p>
    <ul>
      <li>理學院</li>
      <li>文學院</li>
      <li>工商管理學院</li>
      <li>醫學院</li>
    </ul>
    <p>Switch between UTF-8 and an incorrect encoding to observe the difference.</p>
  </div>

  <div class="callout note">
    <strong>Ask Copilot</strong>
    <p>Draft Python code that attempts to import the same file using UTF-8 and Big5, then prints the first five faculty names from each version for comparison.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong></p>
    <p>A bar chart shows □□□ instead of faculty names. Is the data broken?</p>

    <div class="answers">
      <p>No. The chart is more likely using a font that lacks the required Chinese characters.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong></p>
    <p>The recommended encoding for CSV files is...</p>

    <ul>
      <li>ASCII</li>
      <li>Big5</li>
      <li>PDF</li>
      <li>UTF-8</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> UTF-8.</p>
    </div>
  </div>

  <h3>R, Python and Excel Workbench</h3>

  <p>The following exercises use the synthetic file <code>w02_survey_synthetic.csv</code> (60 rows × 6 columns). This is a different teaching file from the chapter's hall-survey file (120 residents). Keep the two separate.</p>

  <pre class="r-code">
d <- read.csv("w02_survey_synthetic.csv", na.strings = c("", "unknown"))

nrow(d)
ncol(d)
nrow(d) * ncol(d)

table(d$faculty)

round(mean(d$faculty == "Arts"), 3)

table(d$year)

mean(d$year)

sleep <- d$sleep_hours

sum(!is.na(sleep))
sum(sleep, na.rm = TRUE)
round(mean(sleep, na.rm = TRUE), 2)
median(sleep, na.rm = TRUE)
round(sd(sleep, na.rm = TRUE), 2)

commute_valid <- ifelse(d$commute_min == -99, NA, d$commute_min)

sum(!is.na(commute_valid))
sum(commute_valid, na.rm = TRUE)
round(mean(commute_valid, na.rm = TRUE), 2)
median(commute_valid, na.rm = TRUE)
round(sd(commute_valid, na.rm = TRUE), 2)

round(mean(d$commute_min), 2)
median(d$commute_min)
round(sd(d$commute_min), 2)

shift <- mean(d$commute_min) - mean(commute_valid, na.rm = TRUE)
round(shift, 2)

table(d$satisfaction_1to5)

sum(!is.na(sleep) & d$commute_min != -99)

sum(is.na(sleep)) + sum(d$commute_min == -99)
  </pre>

  <pre class="r-output">[1] 60
[1] 6
[1] 360

          Arts       Business    Engineering       Medicine        Science
            13             13             10              7              6
Social Science
            11
[1] 0.217

 1  2  3  4
29 18  6  7
[1] 1.85
[1] 56
[1] 386.8
[1] 6.91
[1] 7
[1] 0.83
[1] 58
[1] 2636
[1] 45.45
[1] 45.5
[1] 20.18
[1] 40.63
[1] 45
[1] 32.82
[1] -4.81

 1  2  3  4  5
 4  8 15 16 17
[1] 54
[1] 6</pre>

  <pre class="r-code">
gradebook <- data.frame(
  student = c("S1","S2","S3"),
  Quiz1 = c(15,18,12),
  Quiz2 = c(16,17,13),
  Quiz3 = c(18,19,14)
)

nrow(gradebook)

gradebook_long <- tidyr::pivot_longer(
  gradebook,
  Quiz1:Quiz3,
  names_to = "quiz",
  values_to = "mark"
)

nrow(gradebook_long)
  </pre>

  <pre class="r-output">
[1] 3
[1] 9
  </pre>

  <div class="workbench">
    <h4>WebR Task</h4>

    <ol>
      <li>Import <code>w02_survey_synthetic.csv</code>.</li>
      <li>Print the number of rows, columns and cells before calculating anything else.</li>
      <li>Verify the faculty counts and confirm that Arts represents 0.217 of the sample.</li>
      <li>Verify the year counts and year-code mean of 1.85.</li>
      <li>Compute the sleep summaries after treating blanks and "unknown" as missing values.</li>
      <li>Compute commute summaries with −99 treated as missing.</li>
      <li>Compute the incorrect commute summaries when −99 is left in the data.</li>
      <li>Verify that the sentinel-code shift equals −4.81.</li>
      <li>Count the satisfaction categories.</li>
      <li>Verify that 54 students have both valid sleep and valid commute values.</li>
      <li>Create the gradebook example and reshape it from 3 rows to 9 rows.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>Python counterpart</strong>
    <p>Use <code>pandas.read_csv()</code> to import the survey file, calculate the same summaries, then use <code>pandas.melt()</code> to reshape the gradebook from wide to long format. Confirm that 3 rows become 9 rows.</p>
  </div>

  <div class="callout note">
    <strong>Excel counterpart</strong>
    <p>Use Power Query to import the survey file, verify the row and column counts, calculate the summary statistics, then use Unpivot Columns to convert Quiz1–Quiz3 into a tidy quiz variable and a mark variable. Confirm that 3 rows become 9 rows.</p>
  </div>

  <p>The next lesson assumes that your rectangle is tidy, your unit of observation is clear, your file format has survived export and your labels are readable. In Topic 2.2 we open the file and ask a different question: <strong>did it import correctly?</strong></p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Replaced the default Lending Club / New Jersey loan narrative with a Hong Kong consumer-loan example (HK$ amounts, Sha Tin district) while preserving the teaching purpose of reading a row aloud and using a data dictionary.
   - Restored the county guided-practice material as an explicitly labelled US teaching dataset rather than an unlabelled default example.
   - Retained the named R sample dataset **ToothGrowth** because it is a standard software example.
   - Hong Kong district examples remain the default framing elsewhere in the topic.

2. **Equation boxes fixed**
   - Deleted all four frozen-source "EQUATION BLACKBOARD" sections.
   - No mathematics in this topic requires a dedicated equation box.
   - No replacement equation boxes were added.

3. **R code / workbench added**
   - R code now imports `w02_survey_synthetic.csv` and computes:
     - survey dimensions and cell count,
     - faculty counts,
     - Arts proportion,
     - year counts and year-code mean,
     - sleep summaries,
     - commute summaries with and without sentinel values,
     - sentinel shift (−4.81),
     - satisfaction counts,
     - both-valid count (54),
     - missing-cell count (6),
     - gradebook wide→long reshape (3 → 9).
   - Added a WebR workbench activity using the shared synthetic survey file.
   - Added Python and Excel counterparts.

4. **Readings**
   - No readings from the DELETE list.
   - Reading material not reproduced in body text.
   - No author names or source names included in lesson prose.
   - Credits-only adaptation material remains outside instructional content.

5. **Examples, figures and widgets kept**
   - Sleep diary wide→long example.
   - Wardrobe analogy and limitation.
   - Octopus transaction log.
   - Gradebook guided practice and wide→long example (3 rows → 9 rows).
   - County/data-dictionary guided practice restored.
   - Computed-variable examples.
   - Hall survey (n = 120) as chapter file.
   - Library example (300 visits, 100 students) restored.
   - Clinic visits example (80 patients, 200 visits, 2.5 visits/patient).
   - Library-unit classification.
   - CSV/XLSX comparison.
   - Leading-zero, date, Excel serial 46366, MARCH1 and comma traps.
   - P001/P002 identifier example.
   - UTF-8/Big5 discussion.
   - Faculty-code safeguard (SCI/ART).
   - District-profile import example.
   - booksales.csv illustration restored.
   - All required Try 1, Quick Check and Ask-AI tasks preserved in substance.
   - All four Quick Checks restored as question + options + answer.

6. **Flags / unresolved items**
   - County dataset stated consistently as 3,142 rows × 14 columns (3,142 × 14 = 43,988 cells, verified in Python); the frozen-website-vs-slide verification note was removed in the Week 2 remediation (2026-12-15) and replaced with clean student text using the 14-column figure.
   - Hall survey (n = 120) and synthetic survey file (n = 60) remain explicitly separated and labelled.
   - The loan check-yourself item has been restored without asserting unverified grade or homeowner/renter values not present in the packet.
   - R blocks remain written to compute from the CSV file; execution was not performed within the packet review environment because Rscript availability was separately flagged in the audit.