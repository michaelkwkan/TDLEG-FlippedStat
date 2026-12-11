cat(R.version.string, "\n")
d <- read.csv("data/transfer_printers_synthetic.csv")
cat("rows", nrow(d), "missing cells", sum(is.na(d)), "\n")
fit <- glm(count ~ new_printer + offset(log(pages_k)),
           family = poisson, data = d)
print(round(coef(summary(fit)), 4))
cat("rate ratio new vs old", round(exp(coef(fit)[2]), 4), "\n")
pearson <- sum(residuals(fit, type = "pearson")^2)
cat("Pearson X2", round(pearson, 4), "df", fit$df.residual,
    "phi", round(pearson / fit$df.residual, 4), "\n")
quasi <- glm(count ~ new_printer + offset(log(pages_k)),
             family = quasipoisson, data = d)
print(round(coef(summary(quasi)), 4))
print(round(exp(confint.default(quasi)), 4))  # Wald intervals
