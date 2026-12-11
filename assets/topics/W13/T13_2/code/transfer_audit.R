# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_audit.R
d <- read.csv("data/transfer_workshop_synthetic.csv")
cat("rows read:", nrow(d), "\n")
d$outcome <- ifelse(d$outcome_score == -9, NA, d$outcome_score)
for (g in c("yes", "no")) {
  s <- d[d$workshop == g, ]
  cat("workshop", g, ": in file", nrow(s),
      " missing", sum(is.na(s$outcome)),
      " analysed", sum(!is.na(s$outcome)), "\n")
  cat("  mean", sprintf("%.4f", mean(s$outcome, na.rm = TRUE)),
      " sd (n-1)", sprintf("%.4f", sd(s$outcome, na.rm = TRUE)),
      " prior mean", sprintf("%.4f", mean(s$prior_score)), "\n")
}
tt <- t.test(outcome ~ workshop, data = d)  # Welch by default
cat("Welch t:", sprintf("%.4f", -tt$statistic),
    " df:", sprintf("%.4f", tt$parameter),
    " two-sided p:", sprintf("%.4f", tt$p.value), "\n")
fit <- lm(outcome ~ workshop + prior_score, data = d)
cat("ANCOVA adjusted difference (yes - no):",
    sprintf("%.4f", coef(summary(fit))["workshopyes", "Estimate"]),
    " SE:", sprintf("%.4f", coef(summary(fit))["workshopyes", "Std. Error"]),
    " p:", sprintf("%.4f", coef(summary(fit))["workshopyes", "Pr(>|t|)"]), "\n")
