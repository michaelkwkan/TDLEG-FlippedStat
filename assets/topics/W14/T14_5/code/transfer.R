# Transfer briefing check: AI-generated code, checked by running.
cat(R.version.string, "\n")
d <- read.csv("data/library_transfer_synthetic.csv")
cat("rows:", nrow(d), " missing hours:", sum(is.na(d$hours)),
    " missing prior:", sum(is.na(d$prior)),
    " missing score:", sum(is.na(d$score)), "\n")
cat("complete cases analysed:", sum(complete.cases(d)),
    "of", nrow(d), "\n")
fit <- lm(score ~ hours + prior, data = d)  # na.omit by default
s <- summary(fit)$coefficients
ci <- confint(fit, "hours", level = 0.95)
cat(sprintf("adjusted slope hours = %.4f points per hour\n", s["hours", 1]))
cat(sprintf("SE = %.4f  t = %.4f  df = %d\n",
            s["hours", 2], s["hours", 3], fit$df.residual))
cat(sprintf("95%% CI = (%.4f, %.4f); prior coef = %.4f\n",
            ci[1], ci[2], s["prior", 1]))
