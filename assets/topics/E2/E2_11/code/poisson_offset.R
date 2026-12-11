cat(R.version.string, "\n")
d <- read.csv("data/shuttle_synthetic.csv")
cat("rows", nrow(d), "missing cells", sum(is.na(d)), "\n")
print(d)
fit <- glm(count ~ rainy + offset(log(trips_k)),
           family = poisson, data = d)
print(round(coef(summary(fit)), 4))
cat("rate ratio rainy vs dry", round(exp(coef(fit)[2]), 4), "\n")
print(round(exp(confint.default(fit)), 4))  # Wald intervals
cat("residual df", fit$df.residual,
    "deviance", round(fit$deviance, 4), "\n")
cat("dispersion not estimable: residual df is 0\n")
