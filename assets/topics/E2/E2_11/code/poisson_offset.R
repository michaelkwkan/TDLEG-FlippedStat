cat(R.version.string, "\n")
d <- read.csv("data/shuttle_synthetic.csv")
cat("rows", nrow(d), "missing cells", sum(is.na(d)), "\n")
print(aggregate(cbind(count, trips_k) ~ rainy, data = d, sum))
fit <- glm(count ~ rainy + offset(log(trips_k)),
           family = poisson, data = d)
print(round(coef(summary(fit)), 4))
cat("rate ratio rainy vs dry", round(exp(coef(fit)[2]), 4), "\n")
print(round(exp(confint.default(fit)), 4))  # Wald intervals
pearson <- sum(residuals(fit, type = "pearson")^2)
cat("residual df", fit$df.residual,
    "deviance", round(fit$deviance, 4), "\n")
cat("Pearson X2", round(pearson, 4),
    "phi", round(pearson / fit$df.residual, 4), "\n")
quasi <- glm(count ~ rainy + offset(log(trips_k)),
             family = quasipoisson, data = d)
print(round(coef(summary(quasi)), 4))
cat("quasi-Poisson Wald CI for rate ratio",
    round(exp(confint.default(quasi)[2, ]), 4), "\n")
