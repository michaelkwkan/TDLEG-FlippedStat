# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/dry_run_plan.R
d <- read.csv("data/capstone_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
cat("missing score/prior/hours:", colSums(is.na(d)), "\n")
rep <- !is.na(d$hours)
cat("complete cases:", sum(rep), " non-reporters:", sum(!rep), "\n")
cat("mean prior rep/non:", sprintf("%.2f %.2f",
    mean(d$prior[rep]), mean(d$prior[!rep])), "\n")
cat("mean score rep/non:", sprintf("%.2f %.2f",
    mean(d$score[rep]), mean(d$score[!rep])), "\n")
cat("sd prior (n-1):", sprintf("%.4f", sd(d$prior)), "\n")
fit <- lm(score ~ hours + prior, data = d)  # na.omit drops 70
fit0 <- lm(score ~ hours, data = d, subset = rep)
cat("n in primary fit:", nobs(fit), "\n")
ci <- confint(fit)["hours", ]
se <- coef(summary(fit))["hours", "Std. Error"]
cat("hours slope:", sprintf("%.4f", coef(fit)["hours"]),
    " SE:", sprintf("%.4f", se), "\n")
cat("95% CI hours:", sprintf("%.4f %.4f", ci[1], ci[2]),
    " R2:", sprintf("%.4f", summary(fit)$r.squared), "\n")
cat("residual SD:", sprintf("%.4f", summary(fit)$sigma),
    " max hat:", sprintf("%.4f", max(hatvalues(fit))), "\n")
cat("AIC primary/hours-only:", sprintf("%.2f %.2f",
    AIC(fit), AIC(fit0)), " delta:",
    sprintf("%.2f", AIC(fit0) - AIC(fit)), "\n")
base <- predict(lm(hours ~ prior, data = d), newdata = d)
for (delta in c(-1, -0.5, 0, 0.5, 1)) {
  h <- d$hours; h[!rep] <- pmax(base[!rep] + delta, 0)
  cat("delta", sprintf("%+.1f", delta), "slope",
      sprintf("%.4f", coef(lm(d$score ~ h + d$prior))[2]), "\n")
}
