# AI-generated code, checked by running. Run from the T8_5 folder.
d <- read.csv("data/formats_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("total n:", sum(d$count), "\n")
fit <- chisq.test(d$count, p = rep(0.25, 4))  # goodness of fit, no Yates
print(fit)
cat("expected:", fit$expected, "\n")
cat("Pearson residuals:", round(fit$residuals, 4), "\n")
cat("adjusted residuals (stdres):", round(fit$stdres, 4), "\n")
cat(R.version.string, "\n")
