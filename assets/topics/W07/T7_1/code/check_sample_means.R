# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/check_sample_means.R
d <- read.csv("data/T7_1_synthetic_sample_means.csv")
x <- d$sample_mean_min
cat("rows:", nrow(d), " missing:", sum(is.na(x)), "\n")
cat("n per sample (unique):", unique(d$n_per_sample), "\n")
cat("mean of sample means:", sprintf("%.4f", mean(x)), "min\n")
cat("sd, denominator n-1 (R default):", sprintf("%.4f", sd(x)), "min\n")
cat("sd, denominator n:", sprintf("%.4f", sqrt(mean((x - mean(x))^2))), "min\n")
cat("median:", sprintf("%.4f", median(x)), "min\n")
cat("quartiles (R type 7):", sprintf("%.4f", quantile(x, c(0.25, 0.75))), "min\n")
cat("theory: centre 45 min, SE 4 min\n")
cat("difference, mean - 45:", sprintf("%.4f", mean(x) - 45), "min\n")
cat("difference, sd - 4:", sprintf("%.4f", sd(x) - 4), "min\n")
