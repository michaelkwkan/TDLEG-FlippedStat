d <- read.csv("data/stations_synthetic.csv")
small <- d[d$count < max(d$count), ]
fit <- glm(count ~ 1 + offset(log(exposure)),
           family = poisson, data = small)
pearson <- sum(residuals(fit, type = "pearson")^2)
cat("without the count of 18: rows", nrow(small),
    "mean", round(mean(small$count), 4),
    "Pearson X2", round(pearson, 4),
    "phi", round(pearson / fit$df.residual, 4), "\n")
cat("expected stations of 10 at count 12 under Poisson(7):",
    round(10 * dpois(12, 7), 4), "\n")
cat("expected stations of 10 at count 18 under Poisson(7):",
    round(10 * dpois(18, 7), 4), "\n")
cat("P(Y >= 12) under Poisson(7):",
    round(1 - ppois(11, 7), 4), "\n")
