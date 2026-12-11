# A/B/k sign-up experiment (base R)
d <- read.csv("data/ab_test_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(d)
rates <- d$conversions / d$users
cat(sprintf("rates A %.1f%% B %.1f%% C %.1f%%\n",
            100 * rates[1], 100 * rates[2], 100 * rates[3]))
# Omnibus chi-square test of equal rates (3 x 2 table)
omni <- chisq.test(cbind(d$conversions, d$users - d$conversions))
cat(sprintf("Omnibus chi2 = %.2f, df = %.0f, p = %.3f\n",
            omni$statistic, omni$parameter, omni$p.value))
# Planned pair B vs A: pooled two-proportion z, no Yates
pair <- prop.test(c(560, 480), c(4000, 4000), correct = FALSE)
cat(sprintf("B-A pooled z test: chi2 = %.2f, p = %.4f\n",
            pair$statistic, pair$p.value))
# R default correct = TRUE applies the Yates correction
yates <- prop.test(c(560, 480), c(4000, 4000))
cat(sprintf("With Yates (R default): chi2 = %.2f, p = %.4f\n",
            yates$statistic, yates$p.value))
# Unpooled Wald 95% CI for the risk difference, in pp
p_b <- 560 / 4000; p_a <- 480 / 4000
se <- sqrt(p_b * (1 - p_b) / 4000 + p_a * (1 - p_a) / 4000)
cat(sprintf("B-A %.1f pp, Wald 95%% CI (%.2f, %.2f) pp\n",
            100 * (p_b - p_a),
            100 * (p_b - p_a - 1.96 * se),
            100 * (p_b - p_a + 1.96 * se)))
cat(R.version.string, "\n")
