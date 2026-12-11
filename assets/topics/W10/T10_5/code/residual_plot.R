d <- read.csv("data/healthy_practice_synthetic.csv", na.strings = "-99")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
fit <- lm(quiz_score ~ practice_hours, data = d)
cat(sprintf("intercept = %.3f slope = %.3f\n", coef(fit)[1], coef(fit)[2]))
cat(sprintf("R2 = %.3f residual SD s = %.3f\n",
            summary(fit)$r.squared, summary(fit)$sigma))
cat("residuals:", paste(sprintf("%.2f", resid(fit)), collapse = " "), "\n")
cat("residual mean =", sprintf("%.2e", mean(resid(fit))), "\n")
# plot(fitted(fit), resid(fit)); abline(h = 0, lty = 2)  # inspect the cloud
