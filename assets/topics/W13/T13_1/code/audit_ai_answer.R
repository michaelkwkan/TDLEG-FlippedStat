# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/audit_ai_answer.R
d <- read.csv("data/study_hours_synthetic.csv")
q <- read.csv("data/quiz_synthetic.csv")
cat("study rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
cat("quiz rows:", nrow(q), " missing:", sum(is.na(q$score)), "\n")
cat("quiz mean, R default mean():", mean(q$score), "\n")
cat("quiz mean recorded (na.rm=TRUE):",
    sprintf("%.4f", mean(q$score, na.rm = TRUE)), "\n")
cat("quiz mean blanks-as-zero (wrong):",
    sprintf("%.4f", sum(q$score, na.rm = TRUE) / nrow(q)), "\n")
cat("sd study_hours (n-1):", sprintf("%.4f", sd(d$study_hours)), "\n")
fit <- lm(score ~ study_hours, data = d)
cat("intercept:", sprintf("%.4f", coef(fit)[1]),
    " slope marks/hour:", sprintf("%.4f", coef(fit)[2]), "\n")
ct <- cor.test(d$study_hours, d$score)  # Pearson; Fisher interval
cat("Pearson r:", sprintf("%.4f", ct$estimate),
    " t:", sprintf("%.4f", ct$statistic),
    " df:", ct$parameter, " p:", sprintf("%.4f", ct$p.value), "\n")
cat("Fisher 95% interval:", sprintf("%.4f", ct$conf.int[1]),
    sprintf("%.4f", ct$conf.int[2]), "\n")
