# Method transfer: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/transfer_workshop_synthetic.csv")
cat("rows in file:", nrow(d),
    " missing sessions/baseline/outcome:",
    sum(is.na(d$sessions)), sum(is.na(d$baseline)),
    sum(is.na(d$outcome)), "\n")
cc <- d[complete.cases(d), ]
cat("complete rows analysed:", nrow(cc), "\n")
fit <- lm(outcome ~ sessions + baseline, data = cc)
s <- summary(fit); ci <- confint(fit, "sessions")
cat("adjusted sessions coef =",
    round(coef(fit)["sessions"], 4),
    " SE =", round(s$coefficients["sessions", 2], 4),
    " df =", fit$df.residual, "\n")
cat("95% CI = (", sprintf("%.4f", ci[1]), ",", round(ci[2], 4),
    ")  R-squared =", round(s$r.squared, 4), "\n", sep = "")
