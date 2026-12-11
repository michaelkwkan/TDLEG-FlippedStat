# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
d <- read.csv("data/study_hours_synthetic.csv")
cat(sprintf("rows read: %d\n", nrow(d)))
cat(sprintf("missing (-99): %d\n", sum(d$hours == -99)))
d <- d[d$hours != -99 & d$marks != -99, ]
cat(sprintf("valid n: %d\n", nrow(d)))
fit <- lm(marks ~ hours, data = d)  # intercept included by default
s <- summary(fit)
cat(sprintf("intercept a: %.4f marks\n", coef(fit)[1]))
cat(sprintf("slope b: %.4f marks per hour\n", coef(fit)[2]))
cat(sprintf("residual std error s_e: %.4f marks on %d df\n",
            s$sigma, s$df[2]))
cat(sprintf("R-squared: %.4f  adjusted R-squared: %.4f\n",
            s$r.squared, s$adj.r.squared))
cat(sprintf("correlation r: %.4f  r^2: %.4f\n",
            cor(d$hours, d$marks), cor(d$hours, d$marks)^2))
e <- residuals(fit)
cat(sprintf("|sum of residuals| < 1e-9: %s\n", abs(sum(e)) < 1e-9))
i <- which.max(abs(e))
cat(sprintf("largest |residual|: %.2f marks at hours = %d\n",
            abs(e[i]), d$hours[i]))
cat(sprintf("SSE: %.2f  SST: %.2f  1-SSE/SST: %.4f\n",
            sum(e^2), sum((d$marks - mean(d$marks))^2),
            1 - sum(e^2) / sum((d$marks - mean(d$marks))^2)))
