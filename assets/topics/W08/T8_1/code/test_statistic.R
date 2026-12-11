# AI-generated code, checked by running. Topic 8.1.2 test statistic.
# Run from this topic folder: Rscript code/test_statistic.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/app_scores_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")             # n/missing first
cat("missing score_points:", sum(is.na(d$score_points)), "\n")
x <- d$score_points; n <- length(x); mu0 <- 65
cat(sprintf("mean = %.4f  sd (n-1) = %.4f\n", mean(x), sd(x)))
se <- sd(x) / sqrt(n)                           # sd() uses n - 1
cat(sprintf("SE = %.4f  gap = %.4f\n", se, mean(x) - mu0))
cat(sprintf("z = %.4f\n", (mean(x) - mu0) / se))
