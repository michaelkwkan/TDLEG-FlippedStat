# AI-generated code, checked by running (R 4.3.3, base R only)
d <- read.csv("data/transfer_training_synthetic.csv")
cat(R.version.string, "\n")
rep <- !is.na(d$training_hours)
cat("rows", nrow(d), "reporters", sum(rep),
    "non-reporters", sum(!rep), "\n")
print(round(aggregate(
  cbind(baseline, productivity) ~ rep, d, mean), 2))
fit1 <- lm(productivity ~ training_hours, d, subset = rep)
fit2 <- lm(productivity ~ training_hours + baseline,
           d, subset = rep)
cat("crude n", nobs(fit1), "slope",
    round(coef(fit1)["training_hours"], 2), "\n")
cat("adjusted n", nobs(fit2), "slope",
    round(coef(fit2)["training_hours"], 2), "SE",
    round(sqrt(diag(vcov(fit2)))["training_hours"], 2),
    "\n")
print(round(confint(fit2)["training_hours", ], 2))
silent <- lm(productivity ~ training_hours + baseline, d)
cat("no subset: nobs", nobs(silent),
    "(54 rows dropped silently)\n")
imp <- lm(training_hours ~ baseline, d, subset = rep)
slopes <- sapply(c(-1, -0.5, 0, 0.5, 1), function(delta) {
  h <- d$training_hours
  h[!rep] <- pmax(predict(imp, d[!rep, ]) + delta, 0)
  coef(lm(d$productivity ~ h + d$baseline))["h"]
})
cat("sensitivity slopes", round(slopes, 2), "\n")
