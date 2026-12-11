d <- read.csv("data/curvature_sessions_synthetic.csv", na.strings = "-99")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
fit <- lm(score_gain ~ sessions, data = d)
fit2 <- lm(score_gain ~ sqrt(sessions), data = d)
cat(sprintf("linear: a = %.3f b = %.3f R2 = %.3f s = %.3f\n", coef(fit)[1],
            coef(fit)[2], summary(fit)$r.squared, summary(fit)$sigma))
cat(sprintf("sqrt-x: a = %.3f b = %.3f R2 = %.3f s = %.3f\n", coef(fit2)[1],
            coef(fit2)[2], summary(fit2)$r.squared, summary(fit2)$sigma))
e <- resid(fit)
cat(sprintf("resid means by thirds: %.3f %.3f %.3f\n",
            mean(e[1:4]), mean(e[5:8]), mean(e[9:12])))
