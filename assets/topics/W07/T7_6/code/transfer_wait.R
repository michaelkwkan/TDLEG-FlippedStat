# AI-generated code, checked by running. Run from the T7_6 folder.
d <- read.csv("data/transfer_wait_synthetic.csv")
x <- d$wait_minutes
cat("n:", length(x), " missing:", sum(is.na(x)), "\n")
cat("mean:", round(mean(x), 4), " sd (n-1):", round(sd(x), 4), "\n")
fit <- t.test(x, conf.level = 0.95)  # two-sided t interval, df = 23
print(fit$conf.int)
cat("df:", unname(fit$parameter), " t crit:", round(qt(0.975, 23), 4), "\n")
cat(R.version.string, "\n")
