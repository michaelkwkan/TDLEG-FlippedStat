# AI-generated code, checked by running. Topic 3.6 standardisation and shape.
# Run from this topic folder: Rscript code/T3_6_shape.R
cat(R.version.string, "\n")                 # version, for reproducibility
d <- read.csv("data/rainfall_synthetic.csv") # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
x <- d$rainfall_mm[d$rainfall_mm != -99]     # -99 = missing code
cat("missing rainfall_mm:", sum(d$rainfall_mm == -99), "\n")
cat("valid n:", length(x), "\n")
n <- length(x); xbar <- mean(x); s <- sd(x)  # sd() divides by n - 1
cat(sprintf("mean %.4f  median %.4f  sample sd (n-1) %.4f\n",
            xbar, median(x), s))
z <- as.numeric(scale(x))  # scale(): centre by mean, divide by sample sd
cat("z-scores:", paste(sprintf("%.3f", z), collapse = " "), "\n")
cat(sprintf("mean(z) %.4f  sd(z) %.4f  max z %.4f\n",
            mean(z), sd(z), max(z)))
# Central moments use divisor n; base R has no skewness/kurtosis
# function, and the moments package is not assumed, so use formulas.
m2 <- mean((x - xbar)^2); m3 <- mean((x - xbar)^3); m4 <- mean((x - xbar)^4)
g1 <- m3 / m2^1.5;  G1 <- sqrt(n * (n - 1)) / (n - 2) * g1  # adjusted
b2 <- m4 / m2^2;    g2 <- b2 - 3                            # excess
G2 <- (n - 1) / ((n - 2) * (n - 3)) * ((n + 1) * g2 + 6)   # adjusted
cat(sprintf("m2 %.4f  m3 %.4f  m4 %.4f\n", m2, m3, m4))
cat(sprintf("moment g1 %.4f  adjusted G1 %.4f\n", g1, G1))
cat(sprintf("b2 %.4f  excess g2 %.4f  adjusted G2 %.4f\n", b2, g2, G2))
cat("check mean - median:", xbar - median(x), "(positive: right skew)\n")
