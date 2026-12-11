# AI-generated code, checked by running. Topic 8.8.1 FWER.
# Run from this topic folder: Rscript code/fwer_simulation.R
cat(R.version.string, "\n")  # base R only; no packages needed
d <- read.csv("data/fwer_scenarios_synthetic.csv")  # synthetic
cat("rows in file:", nrow(d), "\n")                  # counts first
cat("missing values:", sum(is.na(d)), "\n")
for (i in seq_len(nrow(d))) {
  m <- d$n_tests[i]; a <- d$alpha[i]
  cat(sprintf("m=%d alpha=%.2f exact FWER=%.4f E[FP]=%.2f\n",
              m, a, 1 - (1 - a)^m, m * a))  # independence assumed
}
cat(sprintf("median smallest p, m=20: %.4f\n", 1 - 0.5^(1/20)))
set.seed(20261210)  # simulation: seed stated, as prompt required
B <- 20000; m <- 20
p <- matrix(runif(B * m), nrow = B)  # uniform p under global null
est <- mean(apply(p, 1, min) <= 0.05)
cat(sprintf("simulated FWER (B=%d, seed 20261210): %.4f\n", B, est))
cat(sprintf("Monte Carlo SE: %.4f\n", sqrt(est * (1 - est) / B)))
cat(sprintf("mean false positives per family: %.3f\n",
            mean(rowSums(p <= 0.05))))  # exact value is m*alpha = 1
