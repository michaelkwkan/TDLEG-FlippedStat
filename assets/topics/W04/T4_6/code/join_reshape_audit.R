# Join and reshape audit: keys, ledger, explosion, grain,
# wide-to-long invariants. Base R only. Run from topic folder.
cat(R.version.string, "\n")
students <- read.csv("data/students_synthetic.csv")
enrol <- read.csv("data/enrolments_synthetic.csv")
quiz <- read.csv("data/quiz_wide_synthetic.csv")
qinfo <- read.csv("data/quiz_info_synthetic.csv")
for (nm in c("students", "enrol", "quiz", "qinfo")) {
  d <- get(nm)
  cat(nm, "rows:", nrow(d), " missing cells:",
      sum(is.na(d)), "\n")
}
# 4.6.1 uniqueness checks: distinct count vs rows, no NA
uniq <- function(x) !anyNA(x) && anyDuplicated(x) == 0
cat("students sid is a primary key:", uniq(students$sid),
    " distinct:", length(unique(students$sid)), "\n")
cat("enrolments sid is a primary key:", uniq(enrol$sid),
    " distinct:", length(unique(enrol$sid)), "\n")
pair <- paste(enrol$sid, enrol$course)
cat("(sid, course) is a composite key:", uniq(pair),
    " distinct:", length(unique(pair)), "\n")
# 4.6.2 ledger: matches m_i per student, predict, then join
m <- table(factor(enrol$sid, levels = students$sid))
cat("matches m_i for 101,102,103,104:",
    paste(as.integer(m), collapse = ","), "\n")
cat("ledger predicts inner:", sum(m),
    " left:", sum(pmax(1, m)), "\n")
inner <- merge(students, enrol, by = "sid")
left <- merge(students, enrol, by = "sid", all.x = TRUE)
cat("actual inner rows:", nrow(inner),
    " actual left rows:", nrow(left), "\n")
cat("left-unmatched students:",
    paste(setdiff(students$sid, enrol$sid),
          collapse = ","), "\n")
cat("right-unmatched enrolments:",
    paste(setdiff(enrol$sid, students$sid),
          collapse = ","), "\n")
cat("STAT1011 enrolments before/after inner join:",
    sum(enrol$course == "STAT1011"), "/",
    sum(inner$course == "STAT1011"), "\n")
# 4.6.3 duplicated key: student 101 copied once
dup_students <- rbind(students, students[1, ])
dup_inner <- merge(dup_students, enrol, by = "sid")
cat("duplicated 101: inner rows", nrow(inner), "->",
    nrow(dup_inner), " rows for 101:",
    sum(dup_inner$sid == 101), "\n")
# grain change: Science share of students vs left rows
cat("Science share of students:",
    mean(students$faculty == "Science"),
    " of left-join rows:",
    mean(left$faculty == "Science"), "\n")
# 4.6.4 wide to long, keeping the missing occasion
long <- reshape(quiz, varying = c("q1", "q2", "q3"),
                v.names = "score", timevar = "quiz",
                times = 1:3, idvar = "student",
                direction = "long")
cat("long rows:", nrow(long), " non-missing scores:",
    sum(!is.na(long$score)), "\n")
joined <- merge(long, qinfo, by = "quiz")
cat("long joined to quiz_info rows:", nrow(joined),
    " mean pct:", mean(100 * joined$score /
    joined$max_mark, na.rm = TRUE), "\n")
# duplicated cell 7 and 9: aggregate() averages by default
cells <- data.frame(student = c("Chan", "Chan"),
                    quiz = c(1, 1), score = c(7, 9))
cat("duplicated cell averaged by aggregate():",
    aggregate(score ~ student + quiz, cells, mean)$score,
    "\n")
cat("No randomness, so no seed is needed.\n")
