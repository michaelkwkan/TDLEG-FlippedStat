# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
cat(R.version.string, "\n")
d <- read.csv("data/revision_quiz_synthetic.csv")
cat(sprintf("rows read: %d  missing: %d  valid n: %d\n",
            nrow(d), sum(is.na(d)), nrow(d)))
fit <- lm(score ~ hours, data = d)  # score ON hours: direction pinned
s <- summary(fit)
rep <- c(intercept = unname(coef(fit)[1]), slope = unname(coef(fit)[2]),
         R2 = s$r.squared, residSD = s$sigma,
         pred6 = unname(predict(fit, data.frame(hours = 6))))
cop <- c(45.0, 3.5, 0.949, 2.13, 66); tol <- c(.05, .005, .001, .01, .1)
for (i in seq_along(rep))
  cat(sprintf("%s: reproduced %.4f vs Copilot %g, diff %.4f, %s\n",
              names(rep)[i], rep[i], cop[i], abs(rep[i] - cop[i]),
              ifelse(abs(rep[i] - cop[i]) <= tol[i],
                     "within tolerance", "OUTSIDE tolerance")))
rev <- coef(lm(hours ~ score, data = d))[2]  # reversed regression
cat(sprintf("reversed slope (hours on score): %.4f hours per mark\n", rev))
cat(sprintf("product of slopes: %.4f (= R-squared, not 1)\n",
            coef(fit)[2] * rev))
cat(sprintf("slope as percent of mean score: %.2f%% (not the slope)\n",
            100 * coef(fit)[2] / mean(d$score)))
e <- residuals(fit)
cat(sprintf("|sum of residuals| < 1e-9: %s  ",
            abs(sum(e)) < 1e-9))
cat(sprintf("|sum hours*residual| < 1e-9: %s\n",
            abs(sum(d$hours * e)) < 1e-9))
