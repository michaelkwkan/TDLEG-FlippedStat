d <- read.csv("data/funnel_cafe_synthetic.csv", na.strings = "-99")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
fit <- lm(revenue_hkd000 ~ tables, data = d)
e <- resid(fit)
cat(sprintf("intercept = %.3f slope = %.3f R2 = %.3f\n",
            coef(fit)[1], coef(fit)[2], summary(fit)$r.squared))
cat(sprintf("resid SD first 7 = %.3f last 7 = %.3f (sd, n-1)\n",
            sd(e[1:7]), sd(e[9:15])))
cat(sprintf("spread ratio = %.2f\n", sd(e[9:15]) / sd(e[1:7])))
# plot(fitted(fit), e); abline(h = 0, lty = 2)  # look for the funnel
