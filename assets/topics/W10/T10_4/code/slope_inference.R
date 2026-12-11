# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
d <- read.csv("data/revision_hours_synthetic.csv")
cat(sprintf("rows read: %d\n", nrow(d)))
cat(sprintf("missing (-99): %d\n", sum(d$hours == -99)))
d <- d[d$hours != -99 & d$score != -99, ]
cat(sprintf("valid n: %d  hours range: %d to %d\n",
            nrow(d), min(d$hours), max(d$hours)))
fit <- lm(score ~ hours, data = d)  # intercept included by default
s <- summary(fit); co <- s$coefficients
cat(sprintf("intercept a: %.4f marks\n", co[1, 1]))
cat(sprintf("slope b: %.4f marks per hour  SE(b): %.4f\n",
            co[2, 1], co[2, 2]))
cat(sprintf("t vs 0: %.4f  df: %d  p: %.3e\n",
            co[2, 3], s$df[2], co[2, 4]))
t4 <- (co[2, 1] - 4) / co[2, 2]
cat(sprintf("t vs 4: %.4f  p: %.4f\n", t4, 2 * pt(-abs(t4), s$df[2])))
ci <- confint(fit, "hours", level = 0.95)
cat(sprintf("95%% CI for slope: (%.4f, %.4f) marks per hour\n",
            ci[1], ci[2]))
new <- data.frame(hours = 6)
cm <- predict(fit, new, interval = "confidence", level = 0.95)
pi <- predict(fit, new, interval = "prediction", level = 0.95)
cat(sprintf("at 6 hours fitted mean: %.4f marks\n", cm[1]))
cat(sprintf("95%% CI for mean at 6: (%.4f, %.4f)\n", cm[2], cm[3]))
cat(sprintf("95%% PI for one student at 6: (%.4f, %.4f)\n",
            pi[2], pi[3]))
av <- anova(fit)
cat(sprintf("ANOVA SSR: %.2f (df 1)  SSE: %.2f (df %d)\n",
            av$"Sum Sq"[1], av$"Sum Sq"[2], av$Df[2]))
cat(sprintf("F: %.4f  t^2: %.4f  R-squared: %.4f  s: %.4f\n",
            av$"F value"[1], co[2, 3]^2, s$r.squared, s$sigma))
