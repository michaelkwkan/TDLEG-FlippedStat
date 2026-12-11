# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/check_revision.R
d <- read.csv("data/revision_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
cat("hours range:", range(d$revision_hours), "\n")
cat("sd hours (n-1):", sprintf("%.4f", sd(d$revision_hours)), "\n")
fit <- lm(exam_score ~ revision_hours, data = d)
cat("intercept:", sprintf("%.4f", coef(fit)[1]),
    " slope:", sprintf("%.4f", coef(fit)[2]), "\n")
cat("Pearson r:", sprintf("%.4f", cor(d$revision_hours, d$exam_score)),
    " r^2:", sprintf("%.4f", cor(d$revision_hours, d$exam_score)^2), "\n")
cat("R-squared from lm:", sprintf("%.4f", summary(fit)$r.squared), "\n")
cat("predicted score at 8 hours:",
    sprintf("%.4f", coef(fit)[1] + 8 * coef(fit)[2]), "\n")
cat("30 hours is outside the fitted range; no prediction reported.\n")
