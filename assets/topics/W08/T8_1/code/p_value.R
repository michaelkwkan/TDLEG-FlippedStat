# AI-generated code, checked by running. Topic 8.1.4 p-value.
# Run from this topic folder: Rscript code/p_value.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/app_scores_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")             # n/missing first
cat("missing score_points:", sum(is.na(d$score_points)), "\n")
x <- d$score_points; n <- length(x); mu0 <- 65; alpha <- 0.05
z <- (mean(x) - mu0) / (sd(x) / sqrt(n))
cat(sprintf("z = %.4f  alpha = %.2f (pre-specified, two-sided)\n", z, alpha))
# pnorm default is lower.tail = TRUE, so the upper tail needs
# lower.tail = FALSE; doubling gives the two-sided p-value.
cat(sprintf("p two-sided (normal) = %.4f\n", 2 * pnorm(z, lower.tail = FALSE)))
tt <- t.test(x, mu = mu0)  # default alternative = "two.sided"
cat(sprintf("t statistic = %.4f  df = %d\n", tt$statistic, tt$parameter))
cat(sprintf("p two-sided (t, df=35) = %.4f\n", tt$p.value))
cat(sprintf("95%% t CI: (%.2f, %.2f)\n", tt$conf.int[1], tt$conf.int[2]))
cat("decision at alpha:", ifelse(tt$p.value <= alpha,
    "reject H0", "fail to reject H0"), "\n")
