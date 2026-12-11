# Least squares fit: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/study_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("x range:", range(d$study_hours), " y range:",
    range(d$quiz_marks), "\n")
fit <- lm(quiz_marks ~ study_hours, data = d)  # intercept in by default
cat("a (marks) =", round(coef(fit)[1], 4),
    " b (marks/hour) =", round(coef(fit)[2], 4), "\n")
cat("SSE =", round(sum(resid(fit)^2), 2),
    " r =", round(cor(d$study_hours, d$quiz_marks), 4), "\n")
cat("sx =", round(sd(d$study_hours), 4),
    " sy =", round(sd(d$quiz_marks), 4), "\n")
