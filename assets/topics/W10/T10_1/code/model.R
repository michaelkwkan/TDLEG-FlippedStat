# Simple linear model: AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/study_hours_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("study_hours range:", range(d$study_hours),
    " mean:", mean(d$study_hours), "\n")
cat("quiz_score range:", range(d$quiz_score),
    " mean:", mean(d$quiz_score), "\n")
fit <- lm(quiz_score ~ study_hours, data = d)  # y ~ x
a <- unname(coef(fit)[1]); b <- unname(coef(fit)[2])
cat(sprintf("a = %.4f marks, b = %.4f marks per hour\n", a, b))
cat(sprintf("fitted at mean x = 6.5: %.4f marks\n",
            a + b * mean(d$study_hours)))
r <- residuals(fit)
cat(sprintf("student 6: fitted = %.4f, residual = %.4f\n",
            a + b * 6, r[6]))
cat("residual signs in x order:",
    paste(ifelse(r > 0, "+", "-"), collapse = ""), "\n")
cat(sprintf("mean |residual| halves: %.4f / %.4f marks\n",
            mean(abs(r[1:6])), mean(abs(r[7:12]))))
cat(sprintf("residual SD (n-2) = %.4f marks\n",
            sqrt(sum(r^2) / (nrow(d) - 2))))
