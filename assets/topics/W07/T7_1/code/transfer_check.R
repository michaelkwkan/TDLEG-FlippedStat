# Method-transfer check (R 4.3.3, base R only); run from the topic folder.
d <- read.csv("data/transfer_sample_means_synthetic.csv")
x <- d$sample_mean_min
cat("rows:", nrow(d), " missing:", sum(is.na(x)), "\n")
cat("n per sample (unique):", unique(d$n_per_sample), "\n")
cat("mean of sample means:", sprintf("%.4f", mean(x)), "min\n")
cat("sd, denominator n-1 (R default):", sprintf("%.4f", sd(x)), "min\n")
cat("theory: centre 30 min, SE 2 min\n")
