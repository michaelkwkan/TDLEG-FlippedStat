cat(R.version.string, "\n")
d <- read.csv("data/fish_mercury_synthetic.csv")
x <- d$mercury_ppm
cat("rows", nrow(d), "missing", sum(is.na(x)), "\n")
n <- length(x); m <- mean(x); s <- sd(x)  # sd uses n-1
se <- s / sqrt(n)
cat(sprintf("n=%d mean=%.4f sd=%.4f se=%.4f\n", n, m, s, se))
fit <- t.test(x, conf.level = 0.95)  # one-sample t interval
print(round(fit$conf.int, 4))
cat("t crit df=19:", round(qt(0.975, 19), 4), "\n")
cat("90% CI:", round(t.test(x, conf.level = 0.90)$conf.int, 4), "\n")
