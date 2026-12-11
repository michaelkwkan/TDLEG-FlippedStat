# AI-generated code, checked by running. Run from the T7_6 folder.
d <- read.csv("data/sleep_synthetic.csv")
x <- d$sleep_hours
cat("n:", length(x), " missing:", sum(is.na(x)), "\n")
cat("mean:", round(mean(x), 4), " sd (n-1):", round(sd(x), 4), "\n")
cat("min:", min(x), " max:", max(x), "\n")
fit <- t.test(x, conf.level = 0.95)  # two-sided t interval, df = n - 1
print(fit$conf.int)
cat("df:", unname(fit$parameter), " t crit:", round(qt(0.975, 27), 4), "\n")
se <- sd(x) / sqrt(length(x))
cat("wrong z interval:", round(mean(x) + c(-1, 1) * 1.959964 * se, 4), "\n")
set.seed(7628)  # randomness is used below, so a seed is needed
B <- 10000; n <- 28; mu <- 6.4; sigma <- 1.0
cov_t <- 0; cov_z <- 0
for (b in 1:B) {
  y <- rnorm(n, mu, sigma); m <- mean(y); s <- sd(y)
  cov_t <- cov_t + (abs(m - mu) <= qt(0.975, n - 1) * s / sqrt(n))
  cov_z <- cov_z + (abs(m - mu) <= 1.959964 * s / sqrt(n))
}
cat("t coverage:", cov_t, "/", B, "=", cov_t / B, "\n")
cat("z-with-s coverage:", cov_z, "/", B, "=", cov_z / B, "\n")
cat(R.version.string, "\n")
