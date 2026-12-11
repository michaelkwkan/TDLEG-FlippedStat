# AI-generated code, checked by running. Topic 5.10 audit lab.
# Run from topic folder: Rscript code/audit_conditionals.R
cat(R.version.string, "\n")
d <- read.csv("data/audit_counts_synthetic.csv")
cat("rows in file:", nrow(d), "\n")
cat("missing cells:", sum(is.na(d)), "\n")
for (i in seq_len(nrow(d))) {
  r <- d[i, ]
  ppv <- r$tp / (r$tp + r$fp)   # condition on testing +
  npv <- r$tn / (r$tn + r$fn)   # condition on testing -
  acc <- (r$tp + r$tn) / r$population_n
  cat(sprintf("%s PPV %.4f NPV %.4f accuracy %.4f\n",
              r$scenario, ppv, npv, acc))
}
a <- d[d$scenario == "A_general_screening", ]
cat(sprintf("check sens A %.4f spec A %.4f\n",
            a$tp / (a$tp + a$fn), a$tn / (a$tn + a$fp)))
lr <- 0.95 / (1 - 0.90)         # LR+ for the main test
cat(sprintf("LR+ main test %.4f\n", lr))
cat(sprintf("prevalence for PPV=0.50: %.4f\n", 1 / (1 + lr)))
cat("no randomness, so no seed is needed\n")
