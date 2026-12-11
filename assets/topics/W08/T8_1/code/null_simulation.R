# AI-generated code, checked by running. Topic 8.1.3 null simulation.
# Run from this topic folder: Rscript code/null_simulation.R
cat(R.version.string, "\n")  # base R only; no packages needed
d <- read.csv("data/app_scores_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")             # n/missing first
cat("missing score_points:", sum(is.na(d$score_points)), "\n")
set.seed(20261210)                              # randomness: seed stated
B <- 20000; n <- 36; mu0 <- 65; sigma <- 9; z_obs <- 3.2 / 1.5
# Null world: sample means of n = 36 from Normal(65, 9), so the
# mean has sd 9/sqrt(36) = 1.5; z uses that known sigma.
means <- rnorm(B, mean = mu0, sd = sigma / sqrt(n))
z_sim <- (means - mu0) / (sigma / sqrt(n))
tail_count <- sum(abs(z_sim) >= z_obs)
p_hat <- tail_count / B
cat(sprintf("B = %d  z_obs = %.4f\n", B, z_obs))
cat(sprintf("sim mean z = %.4f  sim sd z = %.4f\n", mean(z_sim), sd(z_sim)))
cat(sprintf("tail count = %d  simulated p = %.4f\n", tail_count, p_hat))
cat(sprintf("Monte Carlo SE = %.4f\n", sqrt(p_hat * (1 - p_hat) / B)))
