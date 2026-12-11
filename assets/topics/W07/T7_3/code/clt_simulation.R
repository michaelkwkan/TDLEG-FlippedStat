# AI-generated code, checked by running. Topic 7.3 CLT simulation.
# Run from this topic folder: Rscript code/clt_simulation.R
cat(R.version.string, "\n")
d <- read.csv("data/clt_scenarios_synthetic.csv")
cat("rows:", nrow(d), "missing cells:", sum(is.na(d)), "\n")
set.seed(7303)  # fixed seed: the simulation is reproducible
skew <- function(x) mean((x - mean(x))^3) / mean((x - mean(x))^2)^1.5
for (i in seq_len(nrow(d))) {
  n <- d$n[i]; B <- d$replicates[i]; mu <- d$mu_min[i]
  xbar <- rowMeans(matrix(rexp(B * n, rate = 1 / mu), nrow = B))
  cat(sprintf("n=%d sim mean %.3f sd %.3f skew %.3f\n",
              n, mean(xbar), sd(xbar), skew(xbar)))
  cat(sprintf("  theory mean %.1f sd %.3f skew %.3f\n",
              mu, d$sigma_min[i] / sqrt(n), 2 / sqrt(n)))
  for (t in c(12, 15)) {
    exact <- pgamma(t, shape = n, scale = mu / n, lower.tail = FALSE)
    clt <- pnorm(t, mu, d$sigma_min[i] / sqrt(n), lower.tail = FALSE)
    cat(sprintf("  P(xbar>%d) sim %.4f exact %.4f CLT %.4f\n",
                t, mean(xbar > t), exact, clt))
  }
  cat(sprintf("  q99 sim %.3f exact %.3f CLT %.3f\n",
              quantile(xbar, 0.99), qgamma(0.99, n, scale = mu / n),
              qnorm(0.99, mu, d$sigma_min[i] / sqrt(n))))
}
