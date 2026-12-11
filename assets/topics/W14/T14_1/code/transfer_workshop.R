# Method-transfer answer code -- checked by running (R 4.3.3)
d <- read.csv("data/transfer_workshop.csv")
print(colSums(is.na(d)))
cc <- d[complete.cases(d), ]
cat("complete cases:", nrow(cc), "\n")
w <- t.test(quiz ~ workshop, data = cc)   # Welch by default in R
cat(sprintf("Welch gap %.2f, t = %.2f, df = %.1f, p = %.3f\n",
            -diff(w$estimate), w$statistic, w$parameter, w$p.value))
fit <- lm(quiz ~ revision_hours + prior + workshop, data = cc)
print(round(coef(summary(fit))[, 1:2], 2))
print(round(confint(fit), 2))
cat(sprintf("R2 = %.3f, residual SD = %.2f, df = %d\n",
            summary(fit)$r.squared, summary(fit)$sigma, fit$df.residual))
