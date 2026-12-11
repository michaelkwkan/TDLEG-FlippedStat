# Method transfer (cycling): AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/cycling_transfer_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("x range:", range(d$training_hours), "\n")
fit <- lm(time_10km_min ~ training_hours, data = d)
cat("a (min) =", round(coef(fit)[1], 4),
    " b (min/hour) =", round(coef(fit)[2], 4), "\n")
cat("b per minute of training =", round(coef(fit)[2]/60, 5), "\n")
cat("r =", round(cor(d$training_hours, d$time_10km_min), 4),
    " SSE =", round(sum(resid(fit)^2), 2), "\n")
