# Binomial probabilities, tutorial model Bin(12, 0.4)
d <- read.csv("data/tutorial_attendance_synthetic.csv")
cat("rows read:", nrow(d), "\n")
cat("missing attended (-9):", sum(d$attended == -9), "\n")
cat("observed attended:", sum(d$attended == 1),
    "of", nrow(d), "\n")
n <- 12; p <- 0.4  # assumed, not estimated from file
cat("model: Bin(n =", n, ", p =", p, ")\n")
cat(sprintf("P(X = 5)  dbinom          = %.4f\n",
            dbinom(5, size = n, prob = p)))
cat(sprintf("P(X <= 3) pbinom          = %.4f\n",
            pbinom(3, size = n, prob = p)))
cat(sprintf("P(X >= 5) 1 - pbinom(4)   = %.4f\n",
            1 - pbinom(4, size = n, prob = p)))
q90 <- qbinom(0.90, size = n, prob = p)
cat(sprintf("90th percentile qbinom    = %d\n", q90))
cat(sprintf("P(X <= q90) check         = %.4f\n",
            pbinom(q90, size = n, prob = p)))
cat(sprintf("mean = %.2f  var = %.2f  sd = %.4f\n",
            n*p, n*p*(1-p), sqrt(n*p*(1-p))))
cat(R.version.string, "\n")
