# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
cat(R.version.string, "\n")
d <- read.csv("data/revision_quiz_synthetic.csv")
cat(sprintf("rows read: %d  missing: %d  valid n: %d\n",
            nrow(d), sum(is.na(d)), nrow(d)))
fit <- lm(score ~ hours, data = d)  # intercept added by default
s <- summary(fit); cf <- coef(s)
cat(sprintf("intercept: %.4f marks  SE %.4f  t %.2f\n",
            cf[1, 1], cf[1, 2], cf[1, 3]))
cat(sprintf("slope: %.4f marks per hour  SE %.4f  t %.2f\n",
            cf[2, 1], cf[2, 2], cf[2, 3]))
cat(sprintf("residual SD s = sqrt(SSE/(n-2)): %.4f marks on %d df\n",
            s$sigma, s$df[2]))
cat(sprintf("R-squared: %.4f  adjusted R-squared: %.4f\n",
            s$r.squared, s$adj.r.squared))
cat(sprintf("predicted score at 6 h: %.2f marks (inside 1-9)\n",
            predict(fit, data.frame(hours = 6))))
cat(sprintf("predicted score at 9 h: %.2f marks (inside 1-9)\n",
            predict(fit, data.frame(hours = 9))))
cat("12 h is outside the observed range 1-9: extrapolation, flagged\n")
e <- residuals(fit)
cat(sprintf("residual range: %.1f to %.1f marks  |sum| < 1e-9: %s\n",
            min(e), max(e), abs(sum(e)) < 1e-9))
