# Rescaling units: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/study_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
d$minutes <- d$study_hours * 60
d$proportion <- d$quiz_marks / 100
f1 <- lm(quiz_marks ~ minutes, data = d)
f2 <- lm(proportion ~ study_hours, data = d)
cat("b per minute =", round(coef(f1)[2], 5),
    " a =", round(coef(f1)[1], 4), "\n")
cat("b proportion/hour =", round(coef(f2)[2], 5),
    " (= percentage points/hour x 100)\n")
cat("r unchanged:", round(cor(d$minutes, d$quiz_marks), 4),
    round(cor(d$study_hours, d$proportion), 4), "\n")
