# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
d <- read.csv("data/audit_synthetic.csv")
cat(sprintf("rows read: %d\n", nrow(d)))
cat(sprintf("missing cells: %d\n", sum(is.na(d))))
cat(sprintf("valid n: %d  referrals range: %d to %d\n",
            nrow(d), min(d$referrals), max(d$referrals)))
fit <- lm(wait_10min ~ referrals, data = d)  # intercept by default
s <- summary(fit)
cat(sprintf("intercept a: %.4f (10-min units)\n", coef(fit)[1]))
cat(sprintf("slope b_yx: %.4f 10-min units per referral\n", coef(fit)[2]))
cat(sprintf("R-squared: %.4f  adjusted R-squared: %.4f\n",
            s$r.squared, s$adj.r.squared))
cat(sprintf("slope in minutes: %.4f min per referral, R2 unchanged\n",
            60 * coef(fit)[2]))
h <- hatvalues(fit); D <- cooks.distance(fit); e <- residuals(fit)
i <- which.max(D)
cat(sprintf("most influential row: %d (referrals=%d, wait=%g)\n",
            i, d$referrals[i], d$wait_10min[i]))
cat(sprintf("leverage h: %.4f  residual e: %.4f  Cook D: %.4f\n",
            h[i], e[i], D[i]))
fit2 <- lm(wait_10min ~ referrals, data = d[-i, ])
cat(sprintf("without row %d: a=%.4f b=%.4f R-squared=%.4f\n",
            i, coef(fit2)[1], coef(fit2)[2], summary(fit2)$r.squared))
rev <- lm(referrals ~ wait_10min, data = d)  # separate regression
cat(sprintf("reversed slope b_xy: %.4f referrals per 10-min unit\n",
            coef(rev)[2]))
cat(sprintf("product b_yx*b_xy: %.4f  R-squared: %.4f\n",
            coef(fit)[2] * coef(rev)[2], s$r.squared))
cat(sprintf("naive inverse 1/b_yx: %.4f (do not use)\n", 1 / coef(fit)[2]))
