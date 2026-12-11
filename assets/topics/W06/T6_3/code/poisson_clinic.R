# AI-generated code, checked by running (R 4.3.3, base R only)
# Synthetic teaching data only. No randomness, so no seed is needed.
d <- read.csv("data/clinic_hourly_synthetic.csv")
cat(sprintf("R %s | rows read: %d\n", getRversion(), nrow(d)))
cat(sprintf("missing (-99): %d\n", sum(d$calls == -99)))
x <- d$calls[d$calls != -99]              # calls per hour, count
cat(sprintf("valid n: %d\n", length(x)))
lam <- mean(x); s2 <- var(x)              # var() divides by n - 1
cat(sprintf("mean (lambda-hat): %.4f calls/hour\n", lam))
cat(sprintf("variance: %.4f  var/mean: %.4f\n", s2, s2 / lam))
D <- (length(x) - 1) * s2 / lam           # Fisher dispersion statistic
cat(sprintf("dispersion D: %.2f on %d df\n", D, length(x) - 1))
cat(sprintf("chi-square approx. upper-tail p: %.4f\n",
            pchisq(D, length(x) - 1, lower.tail = FALSE)))
cat(sprintf("P(X = 0)  = dpois(0, lam)      = %.4f\n", dpois(0, lam)))
cat(sprintf("P(X <= 2) = ppois(2, lam)      = %.4f\n", ppois(2, lam)))
cat(sprintf("P(X >= 6) = 1 - ppois(5, lam)  = %.4f\n", 1 - ppois(5, lam)))
cat(sprintf("half-hour lambda: %.4f  P(X = 0) = %.4f\n",
            lam / 2, dpois(0, lam / 2)))
cat(sprintf("95%% quantile qpois(0.95, lam) = %d calls\n",
            qpois(0.95, lam)))
