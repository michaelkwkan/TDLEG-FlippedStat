# Method transfer: AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/delivery_transfer_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("distance_km range:", range(d$distance_km),
    " mean:", mean(d$distance_km), "\n")
cat("minutes range:", range(d$minutes),
    " mean:", round(mean(d$minutes), 4), "\n")
fit <- lm(minutes ~ distance_km, data = d)
a <- unname(coef(fit)[1]); b <- unname(coef(fit)[2])
cat(sprintf("a = %.4f minutes, b = %.4f min per km\n", a, b))
cat(sprintf("fitted at mean x = 7.5: %.4f minutes\n",
            a + b * mean(d$distance_km)))
r <- residuals(fit)
cat("residual signs in x order:",
    paste(ifelse(r > 0, "+", "-"), collapse = ""), "\n")
cat(sprintf("residual SD (n-2) = %.4f minutes\n",
            sqrt(sum(r^2) / (nrow(d) - 2))))
