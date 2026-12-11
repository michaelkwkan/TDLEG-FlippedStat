# E5.11 synthetic teaching data analysis. AI-generated code, checked by running.
# R 4.3.3, base R only. Seed 2862 used in data generation.
d <- read.csv("data/synthetic.csv")
cat("n =", nrow(d), "missing =", sum(is.na(d$y)), "\n")
cat(sprintf("mean = %.3f  sd (n-1) = %.3f\n", mean(d$y), sd(d$y)))
cat(sprintf("lag-1 autocorrelation = %.3f\n", acf(d$y, lag.max=1, plot=FALSE)$acf[2]))
for (g in c("A","B")) { v <- d$y[d$group==g]; cat(sprintf("group %s n = %d mean = %.3f\n", g, length(v), mean(v))) }
