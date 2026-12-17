<section class="lesson" data-topic="4.6">
  <h2>4.6 Joining and Reshaping Tables</h2>

  <div class="fs15-deck">Companion slides for Topic 4.6 (Joining and Reshaping Tables): <a href="slides/topics/W04/T4_6/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_6/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/VL-eErZb8S8" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Real data arrive in several tables, and the tables do not speak to each other on their own. Keys tell the computer which rows belong together — and a wrong key, a duplicated key, or a careless join can quietly produce a dataset that looks complete while it is wrong. This topic is about assembling tables correctly in the first place: checking keys before you join, keeping a row ledger so nothing disappears or multiplies unnoticed, and reshaping a table when the next step needs a different layout.</p>

  <p><strong>Study time: about 215 minutes.</strong></p>

  <p>The topic works in four steps. First the keys: what makes a key trustworthy, and the three checks to run before any join (4.6.1). Then the joins themselves: inner joins that drop unmatched rows and left joins that keep them, with the row ledger as the audit trail (4.6.2). Then the opposite danger: duplicated keys that multiply rows, so totals and averages are inflated by rows nobody typed (4.6.3). Finally reshaping: wide and long layouts, and the row check that proves a reshape lost nothing (4.6.4). By the end you can join tables, verify the join, and rearrange a table — and you can prove each step with a count. That closes Act 3 of Week 4; the next topic turns to the code itself, and how to read AI-written code critically.</p>

<h3>4.6.1 Keys</h3>

  <p>In 4.5 you learned to present data honestly. Now the work moves one step earlier: putting the tables together correctly, because a chart cannot rescue rows that were joined to the wrong people.</p>

  <p>When data arrive in more than one table, the computer needs a reliable way to recognise which rows belong together. That job is done by a <strong>key</strong>. Before you think about joins, row counts or reshaping, you should check whether the key itself is trustworthy.</p>

  <div class="callout definition">
    <p><strong>Primary key</strong>: a variable (or combination of variables) that uniquely identifies each row in its own table.</p>
    <p><strong>Foreign key</strong>: a variable in another table that refers back to that primary key.</p>
    <p>A useful memory aid is: <em>unique at home, referring abroad</em>. A primary key must identify exactly one row in its own table. A foreign key points to that identifier from somewhere else.</p>
  </div>

  <p>Before joining any tables, check three things:</p>

  <ul>
    <li><strong>Uniqueness</strong>: is the key unique where it is supposed to be unique?</li>
    <li><strong>Type</strong>: are both tables storing the key in the same form? To a computer, the text value <code>"0123"</code> is different from the number <code>123</code>.</li>
    <li><strong>Formatting</strong>: do spaces, capitalisation or other formatting differences prevent values from matching?</li>
  </ul>

  <p>Students often want to join data using names. That is usually a mistake. Two people may share the same name, one person's name may be recorded in different ways, and names carry personal information that is unnecessary for most analyses. A purpose-built identifier is usually a much better choice.</p>

  <p>For example, two different students could both be recorded as <em>Chan Tai Man</em>. Even if the names are unique today, a spelling change, missing middle name or extra space can break a join tomorrow. An ID is designed specifically to identify a case and nothing more.</p>

  <div class="callout note">
    <p><strong>Composite keys</strong></p>
    <p>Sometimes no single column is unique. In that situation, several columns can work together as the key. For example, <code>(student_id, course_code)</code> may uniquely identify an enrolment record even though each variable repeats by itself. Forgetting part of a composite key is a common cause of duplicated rows, which you will examine later in this topic.</p>
  </div>

  <h4>Worked Example: Students and Enrolments</h4>

  <p>Suppose a student table stores one row per student.</p>

  <table>
    <thead>
      <tr>
        <th>student_id</th>
        <th>name</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>S001</td><td>Chan</td></tr>
      <tr><td>S002</td><td>Lee</td></tr>
      <tr><td>S003</td><td>Wong</td></tr>
    </tbody>
  </table>

  <p>Here, <code>student_id</code> is unique, so it can serve as the primary key.</p>

  <p>Now consider an enrolment table.</p>

  <table>
    <thead>
      <tr>
        <th>student_id</th>
        <th>course</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>S001</td><td>STAT1011</td></tr>
      <tr><td>S001</td><td>ECON1010</td></tr>
      <tr><td>S003</td><td>STAT1011</td></tr>
      <tr><td>S009</td><td>MATH1010</td></tr>
    </tbody>
  </table>

  <p>In this table, <code>student_id</code> is acting as a foreign key. Each enrolment record claims to belong to a student in the student table.</p>

  <p><strong>Question:</strong> which value breaks the foreign-key rule?</p>

  <p>The answer is <strong>S009</strong>. It appears in the enrolment table but not in the student table. That row refers to a student record that does not exist. If you do not detect that problem before joining, rows may disappear later and the reason may not be obvious.</p>

  <div class="callout note">
    <p><strong>Picture it</strong></p>
    <p>A key is like a luggage tag carrying your booking number. The tag allows an airport system to reconnect you with the correct bag after many bags have travelled through the same process.</p>
    <p><strong>Where the picture breaks:</strong> if two bags carry the same tag, the system no longer knows which bag belongs to which traveller. Duplicate keys create the same kind of confusion in a dataset.</p>
  </div>

  <h4>Checking the Example in R</h4>

  <p>The safest habit is to verify the key before joining. The code below reconstructs the printed tables and checks uniqueness, missing values and orphan foreign-key values.</p>

  <pre class="r-code">students <- data.frame(
  student_id = c("S001", "S002", "S003"),
  name = c("Chan", "Lee", "Wong"),
  stringsAsFactors = FALSE
)

enrolments <- data.frame(
  student_id = c("S001", "S001", "S003", "S009"),
  course = c("STAT1011", "ECON1010", "STAT1011", "MATH1010"),
  stringsAsFactors = FALSE
)

cat(sprintf("Students rows: %d\n", nrow(students)))
cat(sprintf("Enrolments rows: %d\n", nrow(enrolments)))

cat(sprintf("Primary key unique: %s\n",
            !anyDuplicated(students$student_id)))

cat(sprintf("Primary key non-missing: %s\n",
            !any(is.na(students$student_id) |
                   students$student_id == "")))

orphans <- setdiff(
  unique(enrolments$student_id),
  students$student_id
)

cat(sprintf("Orphan IDs: %s\n",
            paste(orphans, collapse = ", ")))</pre>

  <pre class="r-output">Students rows: 3
Enrolments rows: 4
Primary key unique: TRUE
Primary key non-missing: TRUE
Orphan IDs: S009</pre>

  <h4>Workbench</h4>

  <div class="workbench">
    <p><strong>WebR task</strong></p>
    <ol>
      <li>Run the R code above.</li>
      <li>Confirm that the student table has 3 rows and the enrolment table has 4 rows.</li>
      <li>Verify that <code>student_id</code> is unique and non-missing in the student table.</li>
      <li>Identify the orphan foreign-key value.</li>
      <li>Add a duplicate student ID to the student table and rerun the uniqueness check. What changes?</li>
    </ol>
  </div>

  <h4>Python Counterpart</h4>

  <pre><code>import pandas as pd

students = pd.DataFrame({
    "student_id": ["S001", "S002", "S003"],
    "name": ["Chan", "Lee", "Wong"]
})

enrolments = pd.DataFrame({
    "student_id": ["S001", "S001", "S003", "S009"],
    "course": ["STAT1011", "ECON1010", "STAT1011", "MATH1010"]
})

print(f"Students rows: {len(students)}")
print(f"Enrolments rows: {len(enrolments)}")

print(
    "Primary key unique:",
    students["student_id"].is_unique
)

print(
    "Primary key non-missing:",
    students["student_id"].notna().all()
    and (students["student_id"] != "").all()
)

orphans = sorted(
    set(enrolments["student_id"])
    - set(students["student_id"])
)

print("Orphan IDs:", ", ".join(orphans))</code></pre>

  <pre class="r-output">Students rows: 3
Enrolments rows: 4
Primary key unique: True
Primary key non-missing: True
Orphan IDs: S009</pre>

  <h4>Excel Counterpart</h4>

  <p>If the student IDs are in <code>A2:A4</code> of the student table and the enrolment IDs are in <code>D2:D5</code>:</p>

  <ul>
    <li>Check uniqueness with <code>=COUNTIF($A$2:$A$4,A2)</code> and confirm every result equals 1.</li>
    <li>Check missing IDs with <code>=COUNTBLANK(A2:A4)</code>.</li>
    <li>Check whether an enrolment ID exists in the student table with <code>=COUNTIF($A$2:$A$4,D2)</code>.</li>
    <li>The enrolment row containing <code>S009</code> returns 0 and therefore violates the foreign-key rule.</li>
  </ul>

  <h4>Where You Meet Keys in Practice</h4>

  <p><strong>Health</strong></p>

  <p>A patient ID can connect visits, prescriptions and laboratory results belonging to the same person. The identifier performs the matching work without relying on a name that other patients might share.</p>

  <p><strong>Retail</strong></p>

  <p>An order ID links an order summary to the individual items purchased. A product ID links those items to the product catalogue.</p>

  <h4>Key Judgement Exercise</h4>

  <div class="practice">
    <table>
      <thead>
        <tr>
          <th>Candidate key</th>
          <th>Judgement</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>student_id</td>
          <td><strong>Good key</strong></td>
        </tr>
        <tr>
          <td>student name</td>
          <td><strong>Poor key</strong></td>
        </tr>
        <tr>
          <td>(student_id, course_code)</td>
          <td><strong>Good key</strong></td>
        </tr>
        <tr>
          <td>date of birth</td>
          <td><strong>Poor key</strong></td>
        </tr>
        <tr>
          <td>HKID number</td>
          <td><strong>Poor key</strong></td>
        </tr>
      </tbody>
    </table>

    <div class="answers">
      <p><strong>Why?</strong></p>
      <ul>
        <li><code>student_id</code> is designed to identify students.</li>
        <li>Names and dates of birth are not reliably unique.</li>
        <li><code>(student_id, course_code)</code> can uniquely identify an enrolment record.</li>
        <li>HKID numbers are unique, but they expose unnecessary personal information and are unsuitable for most teaching datasets when a dedicated student ID already exists.</li>
      </ul>
    </div>
  </div>

  <h4>Ask AI</h4>

  <div class="callout note">
    <p><strong>Prompt for Copilot</strong></p>

    <p>Draft pandas code that checks whether <code>student_id</code> is unique and non-missing in <code>students.csv</code>, prints any duplicated IDs, and checks whether every <code>student_id</code> in <code>enrolments.csv</code> exists in <code>students.csv</code>. Read IDs as text.</p>

    <p>Before running the draft, verify three things:</p>

    <ul>
      <li>Are IDs read as text using <code>dtype=str</code>?</li>
      <li>Are duplicated IDs printed rather than merely counted?</li>
      <li>Does the code report the enrolment IDs that have no matching student record?</li>
    </ul>

    <p>Do not stop at “a problem exists”. An auditable workflow identifies the actual offending IDs. Recompute the checks yourself and compare the results line by line.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong>. Why is HKID a poor key for a course dataset even though it is unique?</p>

    <div class="answers">
      <p>Uniqueness alone is not enough. A course dataset usually already has a dedicated student identifier. Using HKID introduces unnecessary personal information, creates privacy risks and makes data sharing more difficult. A purpose-built student ID identifies the student just as effectively while exposing less sensitive information.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong>. A primary key must be:</p>

    <ul>
      <li>always a number</li>
      <li>a person's name</li>
      <li>sorted in ascending order</li>
      <li><strong>unique and non-missing</strong></li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> unique and non-missing.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Keys tell a computer which rows belong together.</li>
      <li>A primary key is unique in its own table.</li>
      <li>A foreign key refers to that primary key from another table.</li>
      <li>Check uniqueness, type and formatting before joining.</li>
      <li>Use identifiers rather than names whenever possible.</li>
      <li>Record orphan values such as S009 before you join tables.</li>
    </ul>
  </div>

  <p>In 4.6.2, the focus shifts from identifying rows to deciding what happens when tables are actually joined. The first item in your row ledger will be the row count before and after the join, because that is how you discover who disappeared.</p>

  <div class="callout note">
    <p><strong>Where this returns</strong></p>
    <p>You will use these ideas again in <strong>4.6.2</strong> when comparing join types and in <strong>2.1.2</strong> when checking that a dataset really contains one row per unit.</p>
  </div>

<h3>4.6.2 Inner and Left Joins</h3>

  <p>In 4.6.1 you checked whether the keys could be trusted. Now comes the next decision: once the tables are joined, which rows should remain in the result?</p>

  <p>A spreadsheet, database or programming language will happily perform different types of joins. The software does not know whether the unmatched rows are irrelevant mistakes or the exact cases you need to study. That judgement belongs to you.</p>

  <div class="callout definition">
    <p><strong>Inner join</strong>: keeps only rows that find a match in both tables.</p>
    <p><strong>Left join</strong>: keeps every row from the left table. If no match exists on the right, the new columns are filled with missing values.</p>
  </div>

  <p>The phrase <em>every row</em> matters. A left join protects rows from disappearing, but it does not guarantee that each row appears only once. If one row on the left matches several rows on the right, multiple rows will be created in the result.</p>

  <div class="callout note">
    <p><strong>The row ledger</strong></p>
    <p>Whenever you join tables, record:</p>
    <ul>
      <li>rows in the left table;</li>
      <li>rows in the right table;</li>
      <li>rows after the join;</li>
      <li>unmatched rows on the left;</li>
      <li>unmatched rows on the right.</li>
    </ul>
    <p>This takes less than a minute and often reveals problems before they reach a report, dashboard or AI-generated summary.</p>
  </div>

  <p>If your goal is to count students who have not enrolled in any course, start from the student table and use a left join. If your goal is to analyse only complete student-course pairs, an inner join may be appropriate. In either case, you should report what disappeared.</p>

  <h4>Worked Example: The Tiny Join</h4>

  <p>Return to the student and enrolment tables from the previous subtopic.</p>

  <p><strong>Question:</strong> which join should you use if you want to count students with no enrolments?</p>

  <p>An inner join produces 3 rows. Student Lee disappears because there is no matching enrolment. The orphan enrolment S009 also disappears because there is no matching student.</p>

  <p>A left join from the student table produces 4 rows. Lee remains in the result, with missing values in the enrolment columns. That makes the absence of an enrolment visible rather than hidden.</p>

  <table>
    <thead>
      <tr>
        <th>Row ledger</th>
        <th>Inner join</th>
        <th>Left join (students)</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>Students table</td><td>3</td><td>3</td></tr>
      <tr><td>Enrolments table</td><td>4</td><td>4</td></tr>
      <tr><td>Rows after join</td><td>3</td><td>4</td></tr>
      <tr><td>Student with no enrolment (Lee)</td><td>Dropped</td><td>Kept</td></tr>
      <tr><td>Orphan enrolment (S009)</td><td>Dropped</td><td>Dropped</td></tr>
    </tbody>
  </table>

  <div class="callout note">
    <p><strong>Picture it</strong></p>
    <p>An inner join is like a dance floor where only people who found partners remain. A left join keeps everyone from one side of the room, whether they found a partner or not.</p>
    <p><strong>Where the picture breaks:</strong> the people who disappear are often the most important group. Students with no enrolment, patients with no follow-up appointment and customers who never placed an order are frequently the cases that need investigation. Removing them should always be a deliberate and documented choice.</p>
  </div>

  <h4>Checking the Tiny Join in R</h4>

  <pre class="r-code">students <- data.frame(
  student_id = c("S001", "S002", "S003"),
  name = c("Chan", "Lee", "Wong"),
  stringsAsFactors = FALSE
)

enrolments <- data.frame(
  student_id = c("S001", "S001", "S003", "S009"),
  course = c("STAT1011", "ECON1010", "STAT1011", "MATH1010"),
  stringsAsFactors = FALSE
)

inner_joined <- merge(students, enrolments,
                      by = "student_id")

left_joined <- merge(students, enrolments,
                     by = "student_id",
                     all.x = TRUE)

left_unmatched <- sum(is.na(left_joined$course))
right_unmatched <- sum(
  !(enrolments$student_id %in% students$student_id)
)

cat(sprintf("Students rows: %d\n", nrow(students)))
cat(sprintf("Enrolments rows: %d\n", nrow(enrolments)))
cat(sprintf("Inner join rows: %d\n", nrow(inner_joined)))
cat(sprintf("Left join rows: %d\n", nrow(left_joined)))
cat(sprintf("Left unmatched: %d\n", left_unmatched))
cat(sprintf("Right unmatched: %d\n", right_unmatched))</pre>

  <pre class="r-output">Students rows: 3
Enrolments rows: 4
Inner join rows: 3
Left join rows: 4
Left unmatched: 1
Right unmatched: 1</pre>

  <p>The ledger reveals exactly what happened. One student had no enrolment and one enrolment had no student record.</p>

  <h4>Interactive Join Example</h4>

  <p>The next table illustrates a more subtle problem. Here the student table contains a duplicated record for ID 103.</p>

  <table>
    <thead>
      <tr>
        <th>id</th>
        <th>name</th>
        <th>course</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>101</td><td>Chan</td><td>STAT1011</td></tr>
      <tr><td>102</td><td>Lee</td><td>STAT1011</td></tr>
      <tr><td>102</td><td>Lee</td><td>ECON1010</td></tr>
      <tr><td>103</td><td>Wong</td><td>STAT1011</td></tr>
      <tr><td>103</td><td>Wong</td><td>MATH1010</td></tr>
      <tr><td>103</td><td>Wong (dup)</td><td>STAT1011</td></tr>
      <tr><td>103</td><td>Wong (dup)</td><td>MATH1010</td></tr>
    </tbody>
  </table>

  <p>The audit trail is:</p>

  <ul>
    <li>students table: 5 rows;</li>
    <li>enrolments table: 6 rows;</li>
    <li>inner join: 7 rows;</li>
    <li>ID 105 has no student record and is lost in both join types;</li>
    <li>ID 103 appears twice in the student table, so its two enrolments appear twice.</li>
  </ul>

  <p>You can verify the row count directly:</p>

  <ul>
    <li>101 contributes 1 row;</li>
    <li>102 contributes 2 rows;</li>
    <li>103 contributes 2 × 2 = 4 rows because two student records match two enrolment records.</li>
  </ul>

  <p>Total rows after the inner join:</p>

  <p><strong>1 + 2 + 4 = 7 rows.</strong></p>

  <h4>Checking the Interactive Example in R</h4>

  <pre class="r-code"># The fifth student (id 104) has no enrolments: the stated counts force it —
# 5 student rows and inner 7 = 1 + 2 + 4, so the fifth row contributes 0.
students2 <- data.frame(
  student_id = c(101, 102, 103, 103, 104),
  name = c("Chan", "Lee", "Wong",
           "Wong (dup)", NA_character_)
)

enrolments2 <- data.frame(
  student_id = c(101, 102, 102,
                 103, 103, 105),
  course = c("STAT1011", "STAT1011",
             "ECON1010", "STAT1011",
             "MATH1010", "STAT1011")
)

inner2 <- merge(students2, enrolments2,
                by = "student_id")

left_only_students <- sum(
  !(students2$student_id %in%
      enrolments2$student_id)
)

right_only_enrolments <- sum(
  !(enrolments2$student_id %in%
      students2$student_id)
)

cat(sprintf("Students rows: %d\n", nrow(students2)))
cat(sprintf("Enrolments rows: %d\n", nrow(enrolments2)))
cat(sprintf("Inner join rows: %d\n", nrow(inner2)))
cat(sprintf("Left unmatched: %d\n", left_only_students))
cat(sprintf("Right unmatched: %d\n", right_only_enrolments))</pre>

  <pre class="r-output">Students rows: 5
Enrolments rows: 6
Inner join rows: 7
Left unmatched: 1
Right unmatched: 1</pre>

  <h4>Workbench</h4>

  <div class="workbench">
    <p><strong>WebR task</strong></p>
    <ol>
      <li>Run the tiny-join code and verify all six ledger values.</li>
      <li>Confirm that the inner join has 3 rows and the left join has 4 rows.</li>
      <li>Identify which student remains only in the left join.</li>
      <li>Run the interactive example.</li>
      <li>Verify the calculation 101:1 + 102:2 + 103:(2 × 2) = 7.</li>
      <li>Record the unmatched rows on each side of the join.</li>
    </ol>
  </div>

  <h4>Python Counterpart</h4>

  <pre><code>import pandas as pd

students = pd.DataFrame({
    "student_id": ["S001", "S002", "S003"],
    "name": ["Chan", "Lee", "Wong"]
})

enrolments = pd.DataFrame({
    "student_id": ["S001", "S001", "S003", "S009"],
    "course": ["STAT1011", "ECON1010",
               "STAT1011", "MATH1010"]
})

inner_joined = students.merge(
    enrolments,
    on="student_id",
    how="inner"
)

left_joined = students.merge(
    enrolments,
    on="student_id",
    how="left"
)

left_unmatched = left_joined["course"].isna().sum()
right_unmatched = (~enrolments["student_id"].isin(
    students["student_id"]
)).sum()

print(f"Students rows: {len(students)}")
print(f"Enrolments rows: {len(enrolments)}")
print(f"Inner join rows: {len(inner_joined)}")
print(f"Left join rows: {len(left_joined)}")
print(f"Left unmatched: {left_unmatched}")
print(f"Right unmatched: {right_unmatched}")

students2 = pd.DataFrame({
    "student_id": [101, 102, 103, 103, 104],
    "name": ["Chan", "Lee", "Wong", "Wong (dup)", None]
})

enrolments2 = pd.DataFrame({
    "student_id": [101, 102, 102, 103, 103, 105],
    "course": ["STAT1011", "STAT1011", "ECON1010",
               "STAT1011", "MATH1010", "STAT1011"]
})

inner2 = students2.merge(enrolments2, on="student_id", how="inner")
left_only = (~students2["student_id"].isin(
    enrolments2["student_id"])).sum()
right_only = (~enrolments2["student_id"].isin(
    students2["student_id"])).sum()

print(f"Students rows: {len(students2)}")
print(f"Enrolments rows: {len(enrolments2)}")
print(f"Inner join rows: {len(inner2)}")
print(f"Left unmatched: {left_only}")
print(f"Right unmatched: {right_only}")</code></pre>

  <pre class="r-output">Students rows: 3
Enrolments rows: 4
Inner join rows: 3
Left join rows: 4
Left unmatched: 1
Right unmatched: 1
Students rows: 5
Enrolments rows: 6
Inner join rows: 7
Left unmatched: 1
Right unmatched: 1</pre>

  <h4>Excel Counterpart</h4>

  <p>In Excel Power Query:</p>

  <ol>
    <li>Load the students and enrolments tables.</li>
    <li>Merge Queries using <strong>Left Outer</strong> to reproduce a left join.</li>
    <li>Count rows before and after the merge.</li>
    <li>Filter for null course values to identify students with no enrolment.</li>
    <li>Repeat with <strong>Inner</strong> join and compare the row counts.</li>
  </ol>

  <p>The row ledger should show 3 students, 4 enrolments, 3 rows after the inner join, 4 rows after the left join, 1 unmatched student and 1 unmatched enrolment.</p>

  <h4>Where You Meet Joins in Practice</h4>

  <p><strong>Health</strong></p>

  <p>A hospital may left-join a patient table to follow-up records. Patients with no follow-up visit remain visible as missing values, which helps identify potential drop-outs.</p>

  <p><strong>Business</strong></p>

  <p>If a company inner-joins customers and orders, customers who never purchased anything disappear. Any later analysis of “customers” is really analysing buyers only. The join has already removed the evidence needed to study non-buyers.</p>

  <div class="callout note">
    <p><strong>Ask AI</strong></p>

    <p>Draft pandas code that left-joins <code>students.csv</code> to <code>enrolments.csv</code> on <code>student_id</code> using <code>indicator=True</code>, then prints the number of rows before and after the join and reports how many records are labelled <code>left_only</code>.</p>

    <p>Before running the draft, verify:</p>

    <ul>
      <li>Is <code>how="left"</code> used?</li>
      <li>Is <code>indicator=True</code> included and summarised?</li>
      <li>Are row counts printed before and after the join?</li>
    </ul>

    <p>As an independent check, recompute the row ledger yourself and compare every count with the AI-generated output.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong>. A left table contains 200 rows. You perform a left join using a right-side key that is unique and matches at most once for each left row. How many rows should appear after the join?</p>

    <div class="answers">
      <p><strong>Answer:</strong> 200 rows. A left join keeps every row from the left table. With a unique right-side key, no additional rows are created.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong>. Which join keeps every row of the left table?</p>

    <ul>
      <li>inner</li>
      <li>cross</li>
      <li><strong>left</strong></li>
      <li>none</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> left join.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>
    <ul>
      <li>An inner join keeps matched rows only.</li>
      <li>A left join keeps every row from the left table.</li>
      <li>Unmatched cases should be reported, not silently ignored.</li>
      <li>A row ledger records rows in, rows out and unmatched cases.</li>
      <li>The ledger tells you whether rows disappeared before you interpret any result.</li>
    </ul>
  </div>

  <p>In 4.6.3 you will see the opposite danger. A join can lose rows, but it can also create extra rows when keys are duplicated. The same row ledger that catches disappearing cases also reveals unexpected growth in the joined dataset.</p>

  <div class="callout note">
    <p><strong>Where this returns</strong></p>
    <p>You will meet these ideas again in <strong>4.6.3</strong> when examining duplicated keys and row explosion, and in <strong>4.7.2</strong> when checking for silent removal of rows during analysis.</p>
  </div>

<h3>4.6.3 Duplicated Keys and Row Explosion</h3>

  <p>In 4.6.2, the row ledger helped you catch rows that disappeared. The same ledger catches the opposite problem: a join that quietly creates extra rows.</p>

  <p>A sudden increase in row count is not automatically an error, but it is always a signal to stop and investigate. If the increase was not expected, you should assume the join needs checking before you trust any totals, averages or charts built from it.</p>

  <div class="callout definition">
    <p><strong>Row explosion</strong> occurs when duplicated keys on one or both sides of a join create more matched rows than expected. In a many-to-many join, every copy on the left matches every copy on the right.</p>
  </div>

  <p>The danger is that the output often looks perfectly reasonable. Every row appears valid. Names, courses and values all look plausible. The only obvious warning sign may be the row count itself.</p>

  <h4>Why Duplicated Keys Multiply Rows</h4>

  <p>Suppose one key appears twice in the left table and three times in the right table. Every left copy matches every right copy.</p>

  <div class="fsaeq">
  \[
  2 \times 3 = 6
  \]
  </div>

  <p><strong>Say it:</strong> two copies on the left matched three copies on the right, producing six joined rows for that single key.</p>

  <p>That multiplication is the core mechanism behind row explosion. The software is doing exactly what you asked. The problem is usually that the duplicated key was not expected.</p>

  <div class="callout note">
    <p><strong>Common causes</strong></p>
    <ul>
      <li>Duplicate records in one or both tables.</li>
      <li>Using the wrong variable as the join key.</li>
      <li>Joining on only part of a composite key.</li>
    </ul>
    <p>These problems require different fixes. That is why the row ledger comes before the repair. First identify where the duplication occurred. Then decide what a single row in each table is supposed to represent.</p>
  </div>

  <p>Before performing a join, write down the row count you expect to see afterwards. A prediction made beforehand is a test. A prediction invented after seeing the result is only a justification.</p>

  <p>As an additional safeguard, tell the software what relationship you expect. In pandas, for example, <code>validate="one_to_many"</code> or <code>validate="one_to_one"</code> can force the merge to fail if the keys violate your assumptions.</p>

  <h4>Worked Example: 200 Students Become 520 Rows</h4>

  <p>Imagine that you expect roughly one row per student-course combination. A joined dataset containing hundreds of extra rows deserves investigation.</p>

  <p><strong>Question:</strong> if a key appears 4 times in the left table and 4 times in the right table, how many rows does that key create after an inner join?</p>

  <div class="answers">
    <p><strong>Answer:</strong> 16 rows.</p>
  </div>

  <div class="fsaeq">
  \[
  4 \times 4 = 16
  \]
  </div>

  <p><strong>Say it:</strong> four copies on the left matched four copies on the right, creating sixteen joined rows for that key.</p>

  <div class="callout note">
    <p><strong>Picture it</strong></p>
    <p>Imagine a photocopier set to copy everything twice, followed by a second machine that also duplicates every page: one page becomes four, even though nobody typed any new information.</p>
    <p><strong>Where the picture breaks:</strong> duplicated dataset rows are often invisible. The records still look legitimate. Averages, totals and charts may appear normal while being wrong. Counting rows is therefore a statistical quality check, not merely administrative tidying.</p>
  </div>

  <h4>Where the 520 Rows Come From</h4>

  <table>
    <thead>
      <tr>
        <th>Table</th>
        <th>Rows</th>
        <th>Key structure</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>students_by_semester.csv</td>
        <td>400</td>
        <td>200 students × 2 semesters</td>
      </tr>
      <tr>
        <td>enrolments.csv</td>
        <td>260</td>
        <td>student_id</td>
      </tr>
      <tr>
        <td>Join on student_id</td>
        <td>520</td>
        <td>Σ(2 × enrolments per student)</td>
      </tr>
    </tbody>
  </table>

  <p>The student table contains two records for each student because each student appears once per semester.</p>

  <div class="fsaeq">
  \[
  200 \times 2 = 400
  \]
  </div>

  <p><strong>Say it:</strong> 200 students recorded across two semesters produce 400 rows before the join.</p>

  <p>Each enrolment therefore matches twice.</p>

  <div class="fsaeq">
  \[
  2 \times 260 = 520
  \]
  </div>

  <p><strong>Say it:</strong> each of the 260 enrolment records finds two matching student rows, producing 520 joined rows.</p>

  <p>For a single student with three enrolments:</p>

  <div class="fsaeq">
  \[
  2 \times 3 = 6
  \]
  </div>

  <p><strong>Say it:</strong> two semester records matched three enrolments, producing six joined rows. Three of those six rows are duplicates created by the join.</p>

  <h4>Checking the Result in R</h4>

  <p>The original workflow uses the following code.</p>

  <pre class="r-code">s <- read.csv("students_by_semester.csv")
e <- read.csv("enrolments.csv")

nrow(merge(s, e, by = "student_id"))

s1 <- s[!duplicated(s$student_id), ]

nrow(s1)

nrow(merge(s1, e, by = "student_id"))</pre>

  <pre class="r-output">[1] 520
[1] 200
[1] 260</pre>

  <p>The row ledger explains each result:</p>

  <ul>
    <li>400 student-semester rows joined to 260 enrolments produce 520 rows.</li>
    <li>Removing duplicate student IDs leaves 200 students.</li>
    <li>Joining the deduplicated table to enrolments produces 260 rows.</li>
  </ul>

  <h4>Python Verification of the Arithmetic</h4>

  <pre><code>students_unique = 200
semesters_per_student = 2
enrolments = 260

students_by_semester = (
    students_unique *
    semesters_per_student
)

joined_rows = (
    semesters_per_student *
    enrolments
)

deduplicated_students = (
    students_by_semester //
    semesters_per_student
)

rejoined_rows = enrolments

print(
    f"students_by_semester rows: "
    f"{students_by_semester}"
)
print(f"joined rows: {joined_rows}")
print(
    f"deduplicated students: "
    f"{deduplicated_students}"
)
print(f"rejoined rows: {rejoined_rows}")</code></pre>

  <pre class="r-output">students_by_semester rows: 400
joined rows: 520
deduplicated students: 200
rejoined rows: 260</pre>

  <h4>Excel Verification</h4>

  <p>Two useful audit checks are:</p>

  <ul>
    <li><code>=ROWS(A2:A401)</code> → 400</li>
    <li><code>=SUMPRODUCT(COUNTIF(students!A2:A401,enrolments!A2:A261))</code> → 520</li>
  </ul>

  <p>The second formula counts how many student-table matches exist for each enrolment record and adds them together. If every enrolment matches twice, the result becomes 520.</p>

  <h4>Where Row Explosion Appears in Practice</h4>

  <p><strong>Retail</strong></p>

  <p>Suppose a retailer joins orders to promotions using only <code>product_id</code>. If one product was associated with two promotions, every order for that product may appear twice. Revenue appears to increase even though no customer spent additional money.</p>

  <p>Whenever a merge is followed by an unexpectedly large increase in sales, transactions or customers, treat the jump as a potential data problem until the row ledger proves otherwise.</p>

  <h4>Interactive Example</h4>

  <p>The same join example from 4.6.2 still demonstrates the problem: the duplicated ID 103 in the student table turns 5 student rows and 6 enrolment rows into 7 inner-join rows, and ID 105, which has no student record, is lost in both join types. The full table and its row-by-row audit are in 4.6.2.</p>

  <div class="workbench">
    <p><strong>WebR task</strong></p>
    <ol>
      <li>Run the R code.</li>
      <li>Verify the three reported outputs: 520, 200 and 260.</li>
      <li>Recompute the arithmetic by hand using 200 students, 2 semesters and 260 enrolments.</li>
      <li>Explain why the first join produces 520 rows but the second produces 260.</li>
      <li>State which table contains the duplicated student records.</li>
    </ol>
  </div>

  <div class="callout note">
    <p><strong>Ask AI</strong></p>

    <p>Add a safety check to a pandas merge so that it raises an error if <code>student_id</code> is not unique in the left table. Also print the number of rows before and after the join.</p>

    <p>Before running the draft, verify:</p>

    <ul>
      <li>Does the code use <code>validate="one_to_many"</code> or <code>validate="one_to_one"</code>?</li>
      <li>Does it print row counts before and after the merge?</li>
    </ul>

    <p>As an independent audit, recompute the expected row count yourself before running the code. Compare your prediction with the reported output.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong>. Key K appears 3 times in the left table and 4 times in the right table. How many rows for K appear after an inner join?</p>

    <div class="answers">
      <p><strong>Answer:</strong></p>
      <div class="fsaeq">
      \[
      3 \times 4 = 12
      \]
      </div>
      <p>Twelve rows. Every left copy matches every right copy.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong>. Row explosion happens when:</p>

    <ul>
      <li><strong>the key is duplicated on both sides</strong></li>
      <li>the key is unique on both sides of the join</li>
      <li>you use a left join</li>
      <li>there are missing values</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> the key is duplicated on both sides.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>
    <ul>
      <li>Duplicated keys can multiply rows during a join.</li>
      <li>Many-to-many joins inflate counts and double-count totals.</li>
      <li>Row explosion often looks harmless until you check row counts.</li>
      <li>Write expected row counts before joining.</li>
      <li>Use validation checks such as <code>validate="one_to_many"</code> where appropriate.</li>
    </ul>
  </div>

  <p>Joins combine information from different tables. In 4.6.4, the focus changes to reshaping a single table by turning columns into rows and rows back into columns while preserving the underlying information.</p>

  <div class="callout note">
    <p><strong>Where this returns</strong></p>
    <p>You will revisit these ideas in <strong>4.6.4</strong> when checking row counts after reshaping data and in <strong>13.5.1</strong> when auditing rows, missingness, coding and data protection.</p>
  </div>

<h3>4.6.4 Wide and Long Layouts</h3>

  <p>In 4.6.3 you saw how joins combine tables side by side. This final subtopic is about a different operation: keeping the same information but rearranging the rows and columns so that the next step in your analysis becomes easier.</p>

  <p>The key idea is that a dataset can have more than one useful layout. The values do not change. The students do not change. The measurement occasions do not change. Only the organisation changes.</p>

  <div class="callout definition">
    <p><strong>Wide layout</strong>: one row per unit, with repeated measurements stored in separate columns such as <code>quiz1</code>, <code>quiz2</code> and <code>quiz3</code>.</p>

    <p><strong>Long layout</strong>: one row per measurement, with variables such as <code>student_id</code>, <code>quiz</code> and <code>mark</code>. The measurement occasion becomes a variable rather than part of a column name.</p>
  </div>

  <p>Wide layout is convenient when you want to read all information about one person across a single row. Long layout is often more convenient for grouping, filtering, plotting change over time and fitting statistical models because the measurement occasion is available as a regular variable.</p>

  <p>In R, reshaping is commonly performed with <code>pivot_longer()</code> and <code>pivot_wider()</code>. In pandas, the corresponding operations are often performed with <code>melt()</code> and <code>pivot()</code>.</p>

  <p>Whatever software you use, reshaping should change the arrangement only. The values should remain the same. The students should remain the same. The measurement occasions should remain the same.</p>

  <h4>The Row Check</h4>

  <p>A quick audit check can often detect mistakes immediately. If each unit has the same number of measurements, the number of rows in long format should equal:</p>

  <div class="fsaeq">
  \[
  \text{Long rows} = \text{Units} \times \text{Measures}
  \]
  </div>

  <p>For example, with 200 students measured on 3 occasions:</p>

  <div class="fsaeq">
  \[
  200 \times 3 = 600
  \]
  </div>

  <p><strong>Say it:</strong> 200 students measured three times should produce exactly 600 rows in long format.</p>

  <p>After converting back to wide format, the row count should return to 200. Any other result suggests that rows have been duplicated or lost during the reshaping process.</p>

  <h4>Worked Example: Sleep Diary</h4>

  <p>Consider a sleep diary recorded across three days.</p>

  <table>
    <thead>
      <tr>
        <th>student</th>
        <th>Mon sleep</th>
        <th>Tue sleep</th>
        <th>Wed sleep</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>S1</td>
        <td>7.0</td>
        <td>6.8</td>
        <td>7.4</td>
      </tr>
      <tr>
        <td>S2</td>
        <td>6.5</td>
        <td>NA</td>
        <td>6.1</td>
      </tr>
    </tbody>
  </table>

  <p>This wide table has 2 rows because there are 2 students.</p>

  <p>After reshaping to long format:</p>

  <table>
    <thead>
      <tr>
        <th>student</th>
        <th>day</th>
        <th>sleep_h</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>S1</td><td>Mon</td><td>7.0</td></tr>
      <tr><td>S1</td><td>Tue</td><td>6.8</td></tr>
      <tr><td>S1</td><td>Wed</td><td>7.4</td></tr>
      <tr><td>S2</td><td>Mon</td><td>6.5</td></tr>
      <tr><td>S2</td><td>Tue</td><td>NA</td></tr>
      <tr><td>S2</td><td>Wed</td><td>6.1</td></tr>
    </tbody>
  </table>

  <p>The same information now occupies 6 rows because there are 2 students and 3 measurement occasions.</p>

  <p>Notice that the missing Tuesday value remains present. Reshaping changes the structure, not the underlying information.</p>

  <p><strong>Question:</strong> how many rows would 120 students measured across 7 days produce in long format?</p>

  <div class="answers">
    <p><strong>Answer:</strong></p>
    <div class="fsaeq">
    \[
    120 \times 7 = 840
    \]
    </div>
    <p>840 rows.</p>
  </div>

  <div class="callout note">
    <p><strong>Picture it</strong></p>

    <p>Wide and long layouts are like a book's index and its pages. Both contain the same information, but they organise it differently for different tasks.</p>

    <p><strong>Where the picture breaks:</strong> some questions are genuinely easier in one layout than the other. Rather than forcing one format to do everything, it is usually better to switch layouts and verify the row count after each change.</p>
  </div>

  <h4>Checking the Reshape in R</h4>

<pre class="r-code">library(tidyr)

# The sleep-diary table from the worked example, in wide layout:
# one row per student, one column per day.
sleep_wide <- data.frame(
  student = c("S1", "S2"),
  Mon = c(7.0, 6.5),
  Tue = c(6.8, NA),
  Wed = c(7.4, 6.1)
)

sleep_long <- pivot_longer(sleep_wide,
                           cols = c(Mon, Tue, Wed),
                           names_to = "day",
                           values_to = "sleep_h")

print(as.data.frame(sleep_long))

cat(sprintf("Long rows: %d\n", nrow(sleep_long)))

# Pivoting back should restore the wide layout exactly.
sleep_back <- pivot_wider(sleep_long,
                          names_from = day,
                          values_from = sleep_h)

cat(sprintf("Rows after pivoting back: %d\n", nrow(sleep_back)))

# The class table from the interactive example: sex is hidden in the
# column names, so the long form has one row per class x sex combination.
class_wide <- data.frame(
  class = c("4A", "4B"),
  Boys = c(14, 17),
  Girls = c(16, 12)
)

class_long <- pivot_longer(class_wide,
                           cols = c(Boys, Girls),
                           names_to = "sex",
                           values_to = "count")

print(as.data.frame(class_long))

cat(sprintf("Class table boys: %d\n",
            sum(class_long$count[class_long$sex == "Boys"])))
cat(sprintf("Class table girls: %d\n",
            sum(class_long$count[class_long$sex == "Girls"])))
cat(sprintf("Class table students: %d\n", sum(class_long$count)))
cat(sprintf("Class table long rows: %d\n", nrow(class_long)))</pre>

  <pre class="r-output">  student day sleep_h
1      S1 Mon     7.0
2      S1 Tue     6.8
3      S1 Wed     7.4
4      S2 Mon     6.5
5      S2 Tue      NA
6      S2 Wed     6.1
Long rows: 6
Rows after pivoting back: 2
  class   sex count
1    4A  Boys    14
2    4A Girls    16
3    4B  Boys    17
4    4B Girls    12
Class table boys: 31
Class table girls: 28
Class table students: 59
Class table long rows: 4</pre>

  <p>The row ledger confirms that the expected counts are preserved throughout the reshaping process.</p>

  <h4>Python Counterpart</h4>

  <pre><code>import pandas as pd

# Sleep diary, wide layout, as in the lesson table
sleep_wide = pd.DataFrame({
    "student": ["S1", "S2"],
    "Mon": [7.0, 6.5],
    "Tue": [6.8, float("nan")],
    "Wed": [7.4, 6.1],
})

sleep_long = sleep_wide.melt(
    id_vars="student", var_name="day", value_name="sleep_h"
)
day_order = pd.CategoricalDtype(["Mon", "Tue", "Wed"], ordered=True)
sleep_long["day"] = sleep_long["day"].astype(day_order)
sleep_long = sleep_long.sort_values(
    ["student", "day"]
).reset_index(drop=True)

print(sleep_long.to_string(index=False))
print(f"Long rows: {len(sleep_long)}")

sleep_back = sleep_long.pivot(
    index="student", columns="day", values="sleep_h"
).reset_index()
print(f"Rows after pivoting back: {len(sleep_back)}")

# Class table from the interactive example, wide layout
class_wide = pd.DataFrame({
    "class": ["4A", "4B"],
    "Boys": [14, 17],
    "Girls": [16, 12],
})

class_long = class_wide.melt(
    id_vars="class", var_name="sex", value_name="count"
)
sex_order = pd.CategoricalDtype(["Boys", "Girls"], ordered=True)
class_long["sex"] = class_long["sex"].astype(sex_order)
class_long = class_long.sort_values(
    ["class", "sex"]
).reset_index(drop=True)

print(class_long.to_string(index=False))
print(
    "Class table boys:",
    class_long.loc[class_long["sex"] == "Boys", "count"].sum(),
)
print(
    "Class table girls:",
    class_long.loc[class_long["sex"] == "Girls", "count"].sum(),
)
print(f"Class table students: {class_long['count'].sum()}")
print(f"Class table long rows: {len(class_long)}")</code></pre>

  <pre class="r-output">student day  sleep_h
     S1 Mon      7.0
     S1 Tue      6.8
     S1 Wed      7.4
     S2 Mon      6.5
     S2 Tue      NaN
     S2 Wed      6.1
Long rows: 6
Rows after pivoting back: 2
class   sex  count
   4A  Boys     14
   4A Girls     16
   4B  Boys     17
   4B Girls     12
Class table boys: 31
Class table girls: 28
Class table students: 59
Class table long rows: 4</pre>


  <h4>Excel Counterpart</h4>

  <p>When checking a reshape manually, compute the expected number of long-format rows before performing the transformation:</p>

  <ul>
    <li>2 students × 3 days = 6 rows</li>
    <li>120 students × 7 days = 840 rows</li>
    <li>200 students × 3 measures = 600 rows</li>
  </ul>

  <p>After converting long data back to wide format, confirm that the number of student rows returns to its original value.</p>

  <h4>Where You Meet Wide and Long Layouts</h4>

  <p><strong>Health</strong></p>

  <p>Blood pressure recorded at visits 1 to 4 is often presented in wide format in reports because all measurements for a patient appear together. The same data are often converted to long format when plotting each patient's trajectory across time.</p>

  <p><strong>Sports</strong></p>

  <p>Goals scored in individual matches can be stored in long format when analysing a season because matches can be grouped, filtered and compared easily. A wide layout may be more convenient when reading a player's match record across a single row.</p>

  <h4>Interactive Example</h4>

  <table>
    <thead>
      <tr>
        <th>class</th>
        <th>Boys</th>
        <th>Girls</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>4A</td><td>14</td><td>16</td></tr>
      <tr><td>4B</td><td>17</td><td>12</td></tr>
    </tbody>
  </table>

  <p>This table is easy to read, but the variable <strong>sex</strong> is hidden inside the column names. A tidy long version would store sex as a variable and place the counts in a separate column, making grouping and comparison easier.</p>

  <div class="workbench">
    <p><strong>WebR task</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Verify that 2 students measured across 3 days produce 6 long-format rows.</li>
      <li>Verify that 120 × 7 = 840.</li>
      <li>Verify that 200 × 3 = 600.</li>
      <li>Confirm that pivoting the sleep diary back to wide format returns exactly 2 rows.</li>
      <li>Explain why the class table becomes easier to analyse when sex is stored as a variable rather than embedded in column names.</li>
    </ol>
  </div>

  <div class="callout note">
    <p><strong>Ask AI</strong></p>

    <p>Draft pandas code that melts columns <code>quiz1</code>, <code>quiz2</code> and <code>quiz3</code> into long format (<code>student_id</code>, <code>quiz</code>, <code>mark</code>), prints the number of rows, then pivots back to wide format and checks whether the rebuilt table equals the original.</p>

    <p>Before running the draft, verify:</p>

    <ul>
      <li>Does the long-format row count equal students × 3?</li>
      <li>Does the round-trip check compare the rebuilt table with the original table?</li>
    </ul>

    <p>As an independent audit, calculate the expected row count before running the code and compare it with the reported output.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong>. A dataset contains 250 students measured at 4 time points. How many rows should appear in long format?</p>

    <div class="answers">
      <div class="fsaeq">
      \[
      250 \times 4 = 1000
      \]
      </div>

      <p><strong>Answer:</strong> 1,000 rows.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1</strong>. Which layout is usually best for plotting change over time by group?</p>

    <ul>
      <li><strong>long</strong></li>
      <li>wide</li>
      <li>neither</li>
      <li>PDF</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> long layout.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Wide format stores one row per unit.</li>
      <li>Long format stores one row per measurement.</li>
      <li>Reshaping should change organisation, not information.</li>
      <li>Always check that long rows equal units × measures.</li>
      <li>After pivoting back, the original row count should be restored.</li>
    </ul>

    <p>Tables have now been assembled, checked and reshaped. One remaining source of error sits inside the code itself: defaults and settings chosen on your behalf. The next topic examines how to read AI-generated code critically and uncover assumptions that may not be visible at first glance.</p>
  </div>

  <div class="callout note">
    <p><strong>Where this returns</strong></p>

    <p>You will revisit these ideas in <strong>2.1.1</strong> when discussing tidy data and in <strong>7.9.3</strong> when working with paired differences.</p>
  </div>
</section>

## Change notes

### 4.6.1

1. **US contexts replaced and Hong Kong replacements**
   - No US examples required replacement. Retained Hong Kong/CUHK framing, HKID discussion, student dataset and localised wording.

2. **Equation boxes fixed**
   - Removed the folded EQUATION BLACKBOARD entirely.
   - No mathematics in this subtopic requires an `fsaeq` box, consistent with the packet instructions.

3. **R code / workbench added**
   - Added runnable R code using only the printed students/enrolments tables.
   - Output is derived from the code and shows:
     - Students rows = 3
     - Enrolments rows = 4
     - Primary key unique = TRUE
     - Primary key non-missing = TRUE
     - Orphan ID = S009
   - Added WebR workbench activity.
   - Added Python counterpart covering all R checks and showing matching output.
   - Added Excel counterpart for uniqueness, missing-value and orphan-key checks.

4. **Readings dropped or left empty**
   - No readings from the DELETE list.
   - No readings named in the lesson body — verified references survive only as credits-section entries (an earlier draft listed them in a body callout; deleted in revision).
   - Flagged the database-book chapter pointer as unverified because the original source marked it with “?”.

5. **Examples / figures / widgets kept**
   - Primary key / foreign key concept.
   - Three pre-join checks: uniqueness, type, formatting.
   - Names as poor keys; IDs as preferred identifiers.
   - Composite key example `(student_id, course_code)`.
   - Students/enrolments worked example.
   - Required counts preserved: students = 3, enrolments = 4.
   - Orphan foreign key preserved: S009.
   - Luggage-tag analogy and its limitation.
   - Health and retail applications.
   - Key-judgement interactive content preserved with answers:
     - student_id
     - student name
     - (student_id, course_code)
     - date of birth
     - HKID number
   - Ask-AI prompt preserved and updated with topic-relevant verification checks.
   - Try 1 preserved with answer.
   - Quick Check Q1 preserved with answer.
   - Cross-references to 4.5, 4.6.2 and 2.1.2 preserved.

6. **Anything uncertain**
   - The original interactive widget logic and hidden feedback were not visible in the rendered source and were therefore not reconstructed.
   - The database text itself is verified, but the specific chapter reference in the frozen source was explicitly marked uncertain and has been treated as unverified.

### 4.6.2

1. **US contexts replaced and Hong Kong replacements**
   - No US examples required replacement.
   - Retained CUHK-style student/enrolment examples and Hong Kong-relevant health/business contexts.

2. **Equation boxes fixed**
   - Removed the folded EQUATION BLACKBOARD entirely.
   - No `fsaeq` box added because this subtopic contains no genuine mathematics requiring an equation box.

3. **R code / workbench added**
   - Added runnable R code for the tiny join.
   - Added runnable R code for the interactive join example.
   - Added actual output blocks matching the code-derived counts.
   - Added row-ledger checks (rows in each table, rows after join, unmatched rows on both sides).
   - Added WebR workbench activities.
   - Added Python counterparts with output covering all R-reported values (tiny join and interactive example, both blocks, with output shown exactly as executed; the draft's Python covered only the tiny join).
   - Added Excel/Power Query counterpart.

4. **Readings dropped or left empty**
   - No readings from the DELETE list.
   - No readings named in the lesson body — verified references survive only as credits-section entries (an earlier draft listed them in a body callout; deleted in revision).
   - Flagged the database-book chapter pointer as unverified because the source marks it with “?”.

5. **Examples / figures / widgets kept**
   - Inner join vs left join concept.
   - Warning that left joins preserve rows but may still duplicate them.
   - Row ledger concept.
   - Week 4 remediation (2026-12-15): the two one-row tables stating the student/enrolment row counts (3 and 4) were removed — the row ledger table carries the same numbers with the join comparison, so nothing is lost.
   - Tiny example with preserved counts:
     - students = 3
     - enrolments = 4
     - inner join = 3
     - left join = 4
     - Lee removed by inner join
     - orphan S009 removed.
   - Dance-floor analogy and limitation.
   - Health and business examples.
   - Interactive example content preserved:
     - students = 5
     - enrolments = 6
     - inner join = 7
     - duplicated ID 103
     - orphan ID 105
     - verification 101:1 + 102:2 + 103:(2 × 2) = 7.
   - Ask-AI prompt preserved with verification checklist.
   - Try 1 preserved with answer (200 rows).
   - Quick Check Q1 preserved with answer.
   - Cross-references to 4.6.1, 4.6.3 and 4.7.2 preserved.

6. **Anything uncertain**
   - Hidden interactive widget logic, hint text and answer-reveal behaviour were not visible in the rendered source and therefore were not reconstructed.
   - The packet requires exact outputs; outputs shown are derived from the displayed code and stated tables rather than from any unseen source files.

### 4.6.3

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Retained CUHK/student-enrolment framing and the original retail example.

2. **Equation boxes fixed**
   - Removed the empty EQUATION BLACKBOARD shell.
   - Added genuine mathematics only in `fsaeq` blocks:
     - \(2 \times 3 = 6\)
     - \(4 \times 4 = 16\)
     - \(200 \times 2 = 400\)
     - \(2 \times 260 = 520\)
     - \(2 \times 3 = 6\) (three-enrolment example)
     - \(3 \times 4 = 12\) (Try 1)
   - Added “Say it” interpretations after each mathematical expression.

3. **R code / workbench added**
   - Kept the source R workflow unchanged in substance.
   - Included the required R outputs:
     - 520
     - 200
     - 260
   - Added WebR workbench tasks.
   - Added Python counterpart covering all R-derived quantities:
     - 400
     - 520
     - 200
     - 260
   - Added Excel checks including:
     - `ROWS(...) → 400`
     - `SUMPRODUCT(...) → 520`

4. **Readings dropped or left empty**
   - No readings from the DELETE list.
   - No readings named in the lesson body — verified references survive only as credits-section entries (an earlier draft listed them in a body callout; deleted in revision).
   - Flagged the database-book chapter pointer as unverified because the original source marks it with “?”.

5. **Examples / figures / widgets kept**
   - Row-explosion concept.
   - Causes: duplicated records, wrong key, incomplete composite key.
   - Prevention via uniqueness checks and `validate="one_to_many"`.
   - Advance expectation of row counts.
   - Worked example:
     - 200 students → 520 rows.
     - 4 × 4 = 16 task.
     - 2 × 3 = 6 row-explosion example.
   - Photocopier analogy and limitation.
   - Retail revenue-doubling example.
   - Data section:
     - 400 = 200 × 2.
     - 260 enrolments.
     - 520 joined rows.
     - deduplicated 200 students.
     - rejoined 260 rows.
     - one student with 3 enrolments → 6 joined rows, 3 duplicates.
   - Interactive example: the id 101–103 join table is kept once, in 4.6.2; 4.6.3 now points to it instead of repeating it (Week 4 remediation, 2026-12-15) — same facts: students 5, enrolments 6, inner join 7, duplicated ID 103, orphan ID 105.
   - Ask-AI prompt and checklist.
   - Try 1 and answer.
   - Quick Check Q1 and answer.
   - Cross-references to 4.6.2, 4.6.4 and 13.5.1.

6. **Anything uncertain**
   - Hidden widget behaviour, hint text and reveal logic were not visible in the rendered source and were therefore not reconstructed.
   - The R code references external CSV files not provided in the packet; the displayed outputs are the outputs explicitly associated with the preserved workflow and are independently justified in the surrounding arithmetic explanation.

### 4.6.4

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific examples required replacement.
   - Retained the original health and sports contexts.

2. **Equation boxes fixed**
   - Removed the empty EQUATION BLACKBOARD shell.
   - Added genuine mathematics only:
     - Long rows = Units × Measures.
     - 200 × 3 = 600.
     - 120 × 7 = 840.
     - 250 × 4 = 1,000 (Try 1 answer).
   - Included required “Say it” interpretation for the 200 × 3 = 600 row check.

3. **R code / workbench added**
   - Week 4 remediation (2026-12-15): the trivial multiplication blocks (2 × 3, 120 × 7, 250 × 4, 200 × 3) were replaced by one real `pivot_longer()` / `melt()` example that reshapes the sleep-diary table from the worked example (2 wide rows → 6 long rows, NA kept, pivot back to 2 rows), plus a `pivot_longer()` of the class table (Boys 31, Girls 28, 59 students, 4 long rows). Reshaped output verified in Python; the 250 × 4 row check is kept as Try 1 and was removed only from the code and Excel echo blocks.
     - Wide 2 rows → Long 6 rows (real reshape, not multiplication).
     - Pivot back → 2 rows (sleep diary).
   - Added exact output block matching the code.
   - Added WebR workbench activities.
   - Added Python counterpart covering every R-reported value (including the class table) and showing output.
   - Added Excel checking workflow.

4. **Readings dropped or left empty**
   - No readings from the DELETE list.
   - No readings named in the lesson body — verified references survive only as credits-section entries (an earlier draft listed them in a body callout; deleted in revision).

5. **Examples / figures / widgets kept**
   - Wide vs long concept.
   - Wide-to-long and long-to-wide interpretation.
   - Sleep diary example:
     - S1/S2.
     - Mon/Tue/Wed.
     - One NA.
     - Wide 2 rows → Long 6 rows.
   - Tidy-data interpretation.
   - Book index/pages analogy and limitation.
   - Health example.
   - Sports example.
   - Class-table interactive:
     - 4A Boys 14 Girls 16.
     - 4B Boys 17 Girls 12.
     - Sex hidden in column names.
   - Ask-AI prompt and verification checklist.
   - Try 1 and answer.
   - Quick Check Q1 and answer.
   - Required counts:
     - 840 (120 × 7 question).
     - 1,000 (Try 1: 250 × 4).
     - 600 (200 × 3 row check).
     - 2 after pivoting the sleep diary back.
   - Cross-references to 2.1.1 and 7.9.3.
   - Topic hand-off to 4.7 preserved.

6. **Anything uncertain**
   - Hidden widget behaviour, toggle logic, hints and answer-reveal mechanics were not visible in the rendered source and therefore were not reconstructed.
   - The packet specifies counts rather than underlying files; all numerical results shown are derived directly from the stated counts and row-check arithmetic.
