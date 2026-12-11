# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_practice_synthetic.csv")
cat("rows:", nrow(d), " missing scores:", sum(is.na(d$score)), "\n")
cat("mean score, R default mean():", mean(d$score), "\n")
cat("mean recorded (na.rm=TRUE):",
    sprintf("%.4f", mean(d$score, na.rm = TRUE)), "\n")
cat("mean blanks-as-zero (wrong):",
    sprintf("%.4f", sum(d$score, na.rm = TRUE) / nrow(d)), "\n")
ok <- complete.cases(d)
cat("analysed pairs:", sum(ok),
    " sd practice_minutes (n-1):",
    sprintf("%.4f", sd(d$practice_minutes[ok])), "\n")
fit <- lm(score ~ practice_minutes, data = d)
ct <- cor.test(d$practice_minutes, d$score)
cat("intercept:", sprintf("%.4f", coef(fit)[1]),
    " slope marks/minute:", sprintf("%.4f", coef(fit)[2]), "\n")
cat("Pearson r:", sprintf("%.4f", ct$estimate),
    " t:", sprintf("%.4f", ct$statistic),
    " df:", ct$parameter, " p:", sprintf("%.4f", ct$p.value), "\n")
cat("Fisher 95% interval:", sprintf("%.4f", ct$conf.int[1]),
    sprintf("%.4f", ct$conf.int[2]), "\n")
