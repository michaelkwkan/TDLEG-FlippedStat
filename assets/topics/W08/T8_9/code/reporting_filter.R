# AI-generated code, checked by running. Topic 8.9.3.
cat(R.version.string, "\n")
d <- read.csv("data/studies20_synthetic.csv")
cat("rows:", nrow(d), " missing p-values:",
    sum(is.na(d$p_value)), "\n")
cat("count p < 0.05:", sum(d$p_value < 0.05),
    " expected under no effect:", nrow(d) * 0.05, "\n")
set.seed(20261210)
B <- 100000
z <- rnorm(B)
kept <- abs(z[abs(z) > 1.96])
cat("simulation B:", B, " seed: 20261210\n")
cat("proportion kept, |Z| > 1.96:", length(kept) / B, "\n")
cat("mean |Z| among kept:", mean(kept), "\n")
cat("mean |Z| overall:", mean(abs(z)), "\n")
cat("exact kept proportion:", 2 * (1 - pnorm(1.96)), "\n")
cat("exact mean |Z| given kept:",
    dnorm(1.96) / (1 - pnorm(1.96)), "\n")
cat("qnorm(0.975) is", qnorm(0.975), "not exactly 1.96\n")
