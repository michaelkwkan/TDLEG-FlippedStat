# AI-generated code, checked by running. Run from T7_5 folder.
set.seed(7505); B <- 20000; n <- 25; mu <- 42; sig <- 12
cat("model: Normal(mu=42, sigma=12), n=25, B=20000, seed 7505\n")
x <- matrix(rnorm(B * n, mu, sig), B, n); xb <- rowMeans(x)
s2 <- apply(x, 1, var)          # R var() divides by n-1
s2n <- s2 * (n - 1) / n         # divisor-n version, explicit
summ <- function(e, t) c(bias = mean(e) - t,
  var = mean((e - mean(e))^2), mse = mean((e - t)^2))
out <- rbind(mean = summ(xb, 42), shrink = summ(0.8 * xb + 8, 42),
             s2_n_1 = summ(s2, 144), s2_n = summ(s2n, 144))
print(round(out, 3))
cat("theory MSE: mean 5.76, shrink 3.85,",
    "s2(n-1) 1728, s2(n) 1625.70\n")
cat("MCSE of simulated bias of mean:",
    round(sd(xb) / sqrt(B), 3), "\n")
cat(R.version.string, "\n")
