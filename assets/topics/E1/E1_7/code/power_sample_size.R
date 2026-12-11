# Power and sample size (base R)
d <- read.csv(
  "data/planning_inputs_synthetic.csv")
cat("rows:", nrow(d), " missing cells:",
    sum(is.na(d)), "\n")
print(d, row.names = FALSE)
base <- d[d$scenario == "base_two_sample", ]
delta <- base$delta
sd <- base$sd; alpha <- base$alpha
# Normal (z) approximation, two-sided
n_z <- 2 * sd^2 *
  (qnorm(1 - alpha / 2) + qnorm(0.80))^2 /
  delta^2
cat(sprintf("z formula: n = %.2f -> %d per group\n",
            n_z, ceiling(n_z)))
# Exact t: delta and sd entered separately
exact <- power.t.test(
  delta = delta, sd = sd, sig.level = alpha,
  power = 0.80, type = "two.sample",
  alternative = "two.sided")
cat(sprintf("exact t: n = %.2f -> %d per group\n",
            exact$n, ceiling(exact$n)))
for (n in c(142, 143)) {
  p <- power.t.test(
    n = n, delta = delta, sd = sd,
    sig.level = alpha, type = "two.sample",
    alternative = "two.sided")$power
  cat(sprintf("exact t power at n=%d: %.3f\n",
              n, p))
}
paired <- power.t.test(
  delta = 3, sd = 9, sig.level = 0.05,
  power = 0.80, type = "paired",
  alternative = "two.sided")
cat(sprintf("paired exact t: n = %.2f -> %d pairs\n",
            paired$n, ceiling(paired$n)))
one <- power.t.test(
  delta = delta, sd = sd, sig.level = alpha,
  power = 0.80, type = "two.sample",
  alternative = "one.sided")
cat(sprintf(paste0(
  "one-sided exact t (trap): ",
  "n = %.2f -> %d per group\n"),
  one$n, ceiling(one$n)))
# Simulate the planned pooled t test exactly,
# via its sufficient statistics (normality)
set.seed(20261210)
B <- 10000; n <- 142; df <- 2 * n - 2
diff <- rnorm(B, delta, sd * sqrt(2 / n))
sp <- sd * sqrt(rchisq(B, df) / df)
sim <- mean(abs(diff / (sp * sqrt(2 / n))) >
              qt(0.975, df))
cat(sprintf(paste0(
  "simulated power (B=%d, seed 20261210): ",
  "%.3f, MC SE %.3f\n"),
  B, sim, sqrt(sim * (1 - sim) / B)))
cat(R.version.string, "\n")
