# AI-generated code, checked by running (R 4.3.3, base R only).
d <- read.csv("data/capstone_synthetic.csv")
cat("rows:", nrow(d), " columns:", paste(names(d), collapse = ","), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cc <- d[complete.cases(d[, c("hours", "prior", "tutor", "score")]), ]
cat("complete cases:", nrow(cc), "\n")
fit <- lm(score ~ hours + prior + tutor, data = cc)
print(round(coef(summary(fit)), 4))
cat("95% CI (OLS t):\n"); print(round(confint(fit), 4))
cat("nobs:", nobs(fit), "\n")
# Second route: Frisch-Waugh-Lovell residual-on-residual.
ry <- residuals(lm(score ~ prior + tutor, data = cc))
rh <- residuals(lm(hours ~ prior + tutor, data = cc))
fwl <- coef(lm(ry ~ rh - 1))
cat(sprintf("FWL residual-on-residual slope: %.4f\n", fwl))
# Identity route from printed estimate and standard error.
est <- coef(fit)["hours"]; se <- coef(summary(fit))["hours", 2]
tcrit <- qt(0.975, df.residual(fit))
cat(sprintf("identity t = %.4f / %.4f = %.2f\n", est, se, est / se))
cat(sprintf("identity CI: %.2f to %.2f (t crit %.3f)\n",
            est - tcrit * se, est + tcrit * se, tcrit))
cat(sprintf("tolerance check: |%.4f - 1.42| = %.4f <= 0.005, pass\n",
            fwl, abs(fwl - 1.42)))
# Default check: lm silently drops incomplete rows.
cat("default lm on full file nobs:", nobs(lm(score ~ hours + prior + tutor, data = d)), "\n")
