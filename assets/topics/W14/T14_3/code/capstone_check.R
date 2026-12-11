# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder. No randomness, so no seed is needed.
d <- read.csv("data/capstone_synthetic.csv")
cat("rows in file:", nrow(d), "\n")
cat("missing score/hours/prior/tutor:", sum(is.na(d$score)),
    sum(is.na(d$hours)), sum(is.na(d$prior)), sum(is.na(d$tutor)), "\n")
vars <- c("score", "hours", "prior", "tutor")
cc <- d[complete.cases(d[, vars]), ]  # holdout is not a model variable
cat("complete rows analysed:", nrow(cc), "\n")
crude <- lm(score ~ hours, data = cc)
fit <- lm(score ~ hours + prior + tutor, data = cc)
s <- summary(fit)$coefficients
ci <- confint(fit, "hours")  # t interval on residual df
ci_tutor <- confint(fit, "tutor")
cat(sprintf("crude slope: %.3f (SE %.3f)\n", coef(crude)["hours"],
            summary(crude)$coefficients["hours", "Std. Error"]))
cat(sprintf("adjusted slope: %.3f (SE %.3f) t = %.2f df = %d\n",
            s["hours", "Estimate"], s["hours", "Std. Error"],
            s["hours", "t value"], fit$df.residual))
cat(sprintf("95%% t CI: (%.2f, %.2f)  p = %.2g\n", ci[1], ci[2],
            s["hours", "Pr(>|t|)"]))
cat(sprintf("intercept: %.3f  prior: %.3f  R-squared: %.3f\n",
            s["(Intercept)", "Estimate"], s["prior", "Estimate"],
            summary(fit)$r.squared))
cat(sprintf("tutor: %.3f (SE %.3f)  95%% t CI: (%.2f, %.2f)\n",
            s["tutor", "Estimate"], s["tutor", "Std. Error"],
            ci_tutor[1], ci_tutor[2]))
