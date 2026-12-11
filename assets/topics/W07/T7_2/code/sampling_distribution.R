# AI-generated code, checked by running. Topic 7.2 sampling distributions.
# Run from this topic folder: Rscript code/sampling_distribution.R
cat(R.version.string, "\n")
d <- read.csv("data/commute_sample_synthetic.csv")  # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing commute_min:", sum(d$commute_min == -99), "\n")
x <- d$commute_min[d$commute_min != -99]            # -99 = missing code
cat("valid n:", length(x), "\n")
cat("sample mean xbar (min):", round(mean(x), 3), "\n")
cat("sample sd s (min):", round(sd(x), 3), "\n")    # sd() divides by n - 1
cat("estimated SE = s/sqrt(n) (min):",
    round(sd(x) / sqrt(length(x)), 3), "\n")
set.seed(7202)  # fixed seed: the simulation is random
k <- (45 / 20)^2; theta <- 20^2 / 45                # gamma: mu = 45, sigma = 20
means <- replicate(10000, mean(rgamma(25, shape = k, scale = theta)))
cat("simulated means: B = 10000, n = 25, seed = 7202\n")
cat("mean of sample means (min):", round(mean(means), 3), "\n")
cat("sd of sample means (min):", round(sd(means), 3), "\n")
cat("theory: mu = 45  sigma/sqrt(n) =", 20 / sqrt(25), "\n")
for (n in c(25, 100, 400))
  cat(sprintf("SE at n = %d: %.3f min\n", n, 20 / sqrt(n)))
cat("SE(phat), p = 0.16, n = 800:",
    round(sqrt(0.16 * 0.84 / 800), 4), "\n")
