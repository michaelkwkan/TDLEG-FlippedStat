# Crude vs adjusted: AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/revision_seed111_synthetic.csv")
cat("rows in file:", nrow(d), " missing hours/prior/score:",
    sum(is.na(d$hours)), sum(is.na(d$prior)), sum(is.na(d$score)), "\n")
cc <- na.omit(d)  # same complete rows for BOTH models
cat("complete rows analysed:", nrow(cc), "\n")
crude <- lm(score ~ hours, data = cc)          # intercept in by default
adj <- lm(score ~ hours + prior, data = cc)
for (nm in c("crude", "adjusted")) {
  f <- if (nm == "crude") crude else adj
  cat(nm, "n =", nobs(f), " R-squared =", round(summary(f)$r.squared, 4), "\n")
  print(round(coef(summary(f))[, 1:2], 4))     # estimate, std. error
}
cat("adjusted hours 95% CI:", round(confint(adj)["hours", ], 4), "\n")
