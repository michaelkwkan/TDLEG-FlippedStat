# Selective reporting and sample-size simulation (base R)
set.seed(20261210)          # randomness: seed pinned
B <- 20000; k <- 10         # simulated trials; outcomes per trial
# All k null hypotheses true: independent standard normal statistics
z <- matrix(rnorm(B * k), nrow = B, ncol = k)
reject <- abs(z) > qnorm(0.975)        # two-sided level 0.05 each
cat(sprintf("primary-only rejection rate: %.4f\n", mean(reject[, 1])))
cat(sprintf("any-of-10 rejection rate:    %.4f\n",
            mean(rowSums(reject) > 0)))
cat(sprintf("theory 1 - 0.95^10:          %.4f\n", 1 - 0.95^k))
bonf <- abs(z) > qnorm(1 - 0.05 / (2 * k))  # Bonferroni level 0.005
cat(sprintf("Bonferroni any-of-10 rate:   %.4f\n",
            mean(rowSums(bonf) > 0)))
# Sample size by formula, then power by simulation (normal approx.)
n <- ceiling(2 * ((1.96 + 0.84) * 10 / 5)^2)
se <- 10 * sqrt(2 / n)
diff <- rnorm(B, mean = 5, sd = se)    # true difference 5, SD 10
power <- mean(abs(diff / se) > qnorm(0.975))
cat(sprintf("n per group (formula): %d\n", n))
cat(sprintf("simulated power at n=%d: %.4f (MC SE %.4f)\n",
            n, power, sqrt(power * (1 - power) / B)))
cat(R.version.string, "\n")
