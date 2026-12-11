# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_dry_run.R
d <- read.csv("data/transfer_library_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
cat("missing reading/baseline/library:", colSums(is.na(d)), "\n")
rep <- !is.na(d$library_hours)
cat("complete cases:", sum(rep), " non-reporters:", sum(!rep), "\n")
cat("mean baseline rep/non:", sprintf("%.2f %.2f",
    mean(d$baseline[rep]), mean(d$baseline[!rep])), "\n")
cat("mean reading_score rep/non:", sprintf("%.2f %.2f",
    mean(d$reading_score[rep]), mean(d$reading_score[!rep])), "\n")
cat("sd baseline (n-1):", sprintf("%.4f", sd(d$baseline)), "\n")
fit <- lm(reading_score ~ library_hours + baseline, data = d)  # na.omit drops 62
fit0 <- lm(reading_score ~ library_hours, data = d, subset = rep)
cat("n in primary fit:", nobs(fit), "\n")
ci <- confint(fit)["library_hours", ]
se <- coef(summary(fit))["library_hours", "Std. Error"]
cat("library_hours slope:", sprintf("%.4f", coef(fit)["library_hours"]),
    " SE:", sprintf("%.4f", se), "\n")
cat("95% CI library_hours:", sprintf("%.4f %.4f", ci[1], ci[2]),
    " R2:", sprintf("%.4f", summary(fit)$r.squared), "\n")
cat("residual SD:", sprintf("%.4f", summary(fit)$sigma),
    " max hat:", sprintf("%.4f", max(hatvalues(fit))), "\n")
cat("AIC primary/library-only:", sprintf("%.2f %.2f",
    AIC(fit), AIC(fit0)), " delta:",
    sprintf("%.2f", AIC(fit0) - AIC(fit)), "\n")
base <- predict(lm(library_hours ~ baseline, data = d), newdata = d)
for (delta in c(-1, -0.5, 0, 0.5, 1)) {
  h <- d$library_hours; h[!rep] <- pmax(base[!rep] + delta, 0)
  cat("delta", sprintf("%+.1f", delta), "slope",
      sprintf("%.4f", coef(lm(d$reading_score ~ h + d$baseline))[2]), "\n")
}
