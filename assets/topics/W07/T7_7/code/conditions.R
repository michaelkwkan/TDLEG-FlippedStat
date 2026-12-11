cat(R.version.string, "\n")
d <- read.csv("data/fish_mercury_synthetic.csv")
x <- d$mercury_ppm
cat("rows", nrow(d), "missing", sum(is.na(x)), "\n")
print(round(c(mean = mean(x), median = median(x), sd = sd(x),
              min = min(x), max = max(x)), 4))
print(round(quantile(x, c(0.25, 0.75)), 4))  # type 7 default
n <- length(x); z <- (x - mean(x)) / sd(x)
skew_adj <- n / ((n - 1) * (n - 2)) * sum(z^3)
cat("adjusted skewness:", round(skew_adj, 4), "\n")
cat("max in SDs above mean:", round(max(z), 4), "\n")
