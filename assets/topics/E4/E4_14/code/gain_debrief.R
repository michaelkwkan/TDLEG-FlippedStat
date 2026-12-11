d <- read.csv("data/gain_summary_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
enrolled <- d$enrolled; n <- d$completers
gain <- d$mean_gain_pp; sd_gain <- d$sd_gain_pp
cat("enrolled:", enrolled, " completers:", n, "\n")
cat("attrition percent:", round(100 * (enrolled - n) / enrolled, 1), "\n")
se <- sd_gain / sqrt(n)
tcrit <- qt(0.975, df = n - 1)
cat("mean gain pp:", gain, " sd pp:", sd_gain, "\n")
cat(sprintf("standard error pp: %.2f\n", se))
cat("t critical (df 37):", round(tcrit, 2), "\n")
cat("95 percent t interval pp:", round(gain - tcrit * se, 1),
    "to", round(gain + tcrit * se, 1), "\n")
cat("item 1 correlation:", 18.0 / (4.0 * 6.0), "\n")
cat("item 3 z-score:", (58 - 42) / 8, "\n")
cat(R.version.string, "\n")
