# Citation-check log audit (synthetic data). Base R only; no randomness.
d <- read.csv("data/citation_check_log_synthetic.csv",
              na.strings = c("", "NA"), stringsAsFactors = FALSE)
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
d$source_type <- factor(d$source_type,
  levels = c("journal", "guideline", "dataset", "webpage"))
d$verdict <- ifelse(d$exists == "no", "not_found",
  ifelse(d$supports_claim == "yes", "exists_supports",
         "exists_no_support"))
d$verdict <- factor(d$verdict, levels = c("exists_supports",
  "exists_no_support", "not_found"))
cat("verdict counts:\n"); print(table(d$verdict))
cat("verdict by source type:\n")
print(table(d$source_type, d$verdict))
n <- nrow(d); usable <- sum(d$verdict == "exists_supports")
existing <- sum(d$exists == "yes")
cat(sprintf("usable: %d/%d = %.1f%%\n", usable, n, 100*usable/n))
cat(sprintf("support among existing: %d/%d = %.1f%%\n",
            usable, existing, 100*usable/existing))
p <- usable/n; z <- qnorm(0.975)
wald <- p + c(-1, 1) * z * sqrt(p*(1-p)/n)
wilson <- prop.test(usable, n, correct = FALSE)$conf.int
wilson_cc <- prop.test(usable, n)$conf.int  # default correct=TRUE
exact <- binom.test(usable, n)$conf.int     # Clopper-Pearson
cat(sprintf("Wald 95%% CI:          %.3f to %.3f\n", wald[1], wald[2]))
cat(sprintf("Wilson 95%% CI:        %.3f to %.3f\n", wilson[1], wilson[2]))
cat(sprintf("Wilson+Yates 95%% CI:  %.3f to %.3f\n",
            wilson_cc[1], wilson_cc[2]))
cat(sprintf("Exact (CP) 95%% CI:    %.3f to %.3f\n", exact[1], exact[2]))
for (pin in c("yes", "no")) {
  sub <- d[d$pinpoint_recorded == pin, ]
  u <- sum(sub$verdict == "exists_supports")
  cat(sprintf("pinpoint %s: usable %d/%d = %.1f%%\n",
              pin, u, nrow(sub), 100*u/nrow(sub)))
}
