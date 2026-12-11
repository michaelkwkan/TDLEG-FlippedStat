# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/audit_app.R
d <- read.csv("data/app_lab_synthetic.csv")
cat("rows read:", nrow(d), "\n")
# -99 means "not recorded"; read.csv does NOT know this by default.
d$outcome <- ifelse(d$outcome_score == -99, NA, d$outcome_score)
for (g in c("yes", "no")) {
  s <- d[d$app_use == g, ]
  cat("app", g, ": in file", nrow(s),
      " missing", sum(is.na(s$outcome)),
      " analysed", sum(!is.na(s$outcome)), "\n")
  cat("  mean", sprintf("%.4f", mean(s$outcome, na.rm = TRUE)),
      " sd (n-1)", sprintf("%.4f", sd(s$outcome, na.rm = TRUE)),
      " prior mean", sprintf("%.4f", mean(s$prior_score)), "\n")
  cat("  naive mean keeping -99:",
      sprintf("%.4f", mean(s$outcome_score)), "\n")
}
# t.test default is Welch (var.equal = FALSE).
tt <- t.test(outcome ~ app_use, data = d)
cat("Welch t:", sprintf("%.4f", -tt$statistic),
    " df:", sprintf("%.4f", tt$parameter),
    " two-sided p:", sprintf("%.4f", tt$p.value), "\n")
cat("difference (yes - no) marks:",
    sprintf("%.4f", mean(d$outcome[d$app_use == "yes"], na.rm = TRUE) -
            mean(d$outcome[d$app_use == "no"], na.rm = TRUE)), "\n")
fit <- lm(outcome ~ app_use + prior_score, data = d)
cat("ANCOVA adjusted difference (yes - no):",
    sprintf("%.4f", coef(summary(fit))["app_useyes", "Estimate"]),
    " SE:", sprintf("%.4f", coef(summary(fit))["app_useyes", "Std. Error"]),
    " p:", sprintf("%.4f", coef(summary(fit))["app_useyes", "Pr(>|t|)"]), "\n")
