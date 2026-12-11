d <- read.csv("data/salary_experience_synthetic.csv", na.strings = "-99")
cat("n =", nrow(d), " missing =", sum(is.na(d)), "\n")
cat("all salary > 0:", all(d$salary_hkd000 > 0), "\n")
raw <- lm(salary_hkd000 ~ experience_years, data = d)
fit <- lm(log(salary_hkd000) ~ experience_years, data = d)
cat(sprintf("raw R2 = %.3f (different y scale: do not compare)\n",
            summary(raw)$r.squared))
cat(sprintf("log-y: a = %.4f b = %.4f R2 = %.3f s = %.4f\n", coef(fit)[1],
            coef(fit)[2], summary(fit)$r.squared, summary(fit)$sigma))
cat(sprintf("exact pct per year = %.2f\n", 100 * (exp(coef(fit)[2]) - 1)))
cat(sprintf("fitted median at x=0 (HK$000) = %.2f\n", exp(coef(fit)[1])))
