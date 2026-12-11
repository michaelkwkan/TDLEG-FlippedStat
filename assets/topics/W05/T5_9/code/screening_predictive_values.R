# AI-generated code, checked by running. Topic 5.9 screening/base rates.
# Run from this topic folder: Rscript code/screening_predictive_values.R
cat(R.version.string, "\n")
d <- read.csv("data/screening_scenarios_synthetic.csv")
cat("rows in file:", nrow(d), "\n")            # diagnostics before results
cat("missing cells:", sum(is.na(d)), "\n")     # no missing-value code used
# Natural frequencies first: split by truth, then by test result.
d$tp <- d$n_total * d$prevalence * d$sensitivity
d$fn <- d$n_total * d$prevalence * (1 - d$sensitivity)
d$fp <- d$n_total * (1 - d$prevalence) * (1 - d$specificity)
d$tn <- d$n_total * (1 - d$prevalence) * d$specificity
# Predictive values condition on the result: read down the columns.
d$ppv <- d$tp / (d$tp + d$fp)                  # P(condition | positive)
d$npv <- d$tn / (d$tn + d$fn)                  # P(no condition | negative)
for (i in seq_len(nrow(d))) {
  cat(sprintf("%s: TP=%.0f FN=%.0f FP=%.0f TN=%.0f\n",
              d$scenario[i], d$tp[i], d$fn[i], d$fp[i], d$tn[i]))
  cat(sprintf("  PPV=%.4f NPV=%.4f FP per TP=%.2f\n",
              d$ppv[i], d$npv[i], d$fp[i] / d$tp[i]))
}
# Checks: counts rebuild each N; same test, PPV rises with prevalence.
cat("counts sum to n_total:",
    all(d$tp + d$fn + d$fp + d$tn == d$n_total), "\n")
cat("PPV at 10% > PPV at 1% (same test):", d$ppv[2] > d$ppv[1], "\n")
cat("no randomness, so no seed is needed\n")
