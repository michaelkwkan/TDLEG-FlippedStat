# AI-generated code, checked by running (R 4.3.3, base R only)
d <- read.csv("data/study_hours_audit_synthetic.csv")
cat(R.version.string, "\n")
rep <- !is.na(d$hours)
cat("rows", nrow(d), "reporters", sum(rep),
    "non-reporters", sum(!rep), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
print(round(aggregate(cbind(prior, score) ~ rep, d, mean), 2))
wt <- t.test(prior ~ rep, d)  # Welch (unpooled) by default
cat("Welch prior t", round(unname(wt$statistic), 2),
    "df", round(unname(wt$parameter), 1),
    "p", round(wt$p.value, 4), "\n")
fit1 <- lm(score ~ hours, d, subset = rep)
fit2 <- lm(score ~ hours + prior, d, subset = rep)
cat("crude n", nobs(fit1), "slope",
    round(coef(fit1)["hours"], 2), "SE",
    round(sqrt(diag(vcov(fit1)))["hours"], 2),
    "R2", round(summary(fit1)$r.squared, 3), "\n")
cat("adjusted n", nobs(fit2), "slope",
    round(coef(fit2)["hours"], 2), "SE",
    round(sqrt(diag(vcov(fit2)))["hours"], 2),
    "R2", round(summary(fit2)$r.squared, 3), "\n")
print(round(confint(fit2)["hours", ], 2))  # OLS t interval
silent <- lm(score ~ hours + prior, d)  # no subset argument
cat("no subset: nobs", nobs(silent), "slope",
    round(coef(silent)["hours"], 2),
    "(70 rows dropped silently)\n")
imp <- lm(hours ~ prior, d, subset = rep)
for (delta in c(-1, -0.5, 0, 0.5, 1)) {
  h <- d$hours
  h[!rep] <- pmax(predict(imp, d[!rep, ]) + delta, 0)
  f <- lm(d$score ~ h + d$prior)
  cat("delta", delta, "adjusted slope",
      round(coef(f)["h"], 2), "\n")
}
