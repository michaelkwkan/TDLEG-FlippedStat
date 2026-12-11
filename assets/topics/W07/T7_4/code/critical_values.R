# AI-generated code, checked by running. Run from the topic directory.
cat(R.version.string, "\n")
waits <- read.csv("data/waits_synthetic.csv")
cat("rows:", nrow(waits), " missing wait_min:", sum(is.na(waits$wait_min)), "\n")
peak <- waits$wait_min[waits$period == "peak"]
off  <- waits$wait_min[waits$period == "off_peak"]
cat("peak: n =", length(peak), " mean =", mean(peak), " sd =", sd(peak), "\n")
cat("off-peak: n =", length(off), " mean =", mean(off), " sd =", sd(off), "\n")
t_stat <- (mean(peak) - 4.0) / (sd(peak) / sqrt(length(peak)))
cat("t statistic (df = 15):", round(t_stat, 4), "\n")
cat("t_15,0.975:", round(qt(0.975, df = 15), 5),
    " two-sided p:", round(2 * pt(-abs(t_stat), df = 15), 5), "\n")
cat("95% CI for mu:", round(mean(peak) + c(-1, 1) * qt(0.975, 15) *
    sd(peak) / sqrt(length(peak)), 4), "\n")
q <- qchisq(c(0.025, 0.975), df = 15)
cat("chi2_15 quantiles 0.025, 0.975:", round(q, 5), "\n")
cat("95% CI for sigma:", round(sqrt(15 * sd(peak)^2 / rev(q)), 4), "\n")
f_stat <- var(peak) / var(off)
cat("F statistic (15, 15):", round(f_stat, 4),
    " F_15,15,0.975:", round(qf(0.975, 15, 15), 5), "\n")
cat("F upper tail:", round(pf(f_stat, 15, 15, lower.tail = FALSE), 5),
    " two-sided p:", round(2 * pf(f_stat, 15, 15, lower.tail = FALSE), 5), "\n")
