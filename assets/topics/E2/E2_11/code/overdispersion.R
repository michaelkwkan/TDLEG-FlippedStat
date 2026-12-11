cat(R.version.string, "\n")
suppressMessages(library(MASS))  # for glm.nb
d <- read.csv("data/stations_synthetic.csv")
cat("rows", nrow(d), "missing cells", sum(is.na(d)), "\n")
cat("counts", d$count, "\n")
fit <- glm(count ~ 1 + offset(log(exposure)),
           family = poisson, data = d)
pearson <- sum(residuals(fit, type = "pearson")^2)
cat("mean", mean(d$count), "sample variance", round(var(d$count), 4), "\n")
cat("Pearson X2", round(pearson, 4), "df", fit$df.residual,
    "phi", round(pearson / fit$df.residual, 4), "\n")
cat("deviance", round(fit$deviance, 4),
    "deviance/df", round(fit$deviance / fit$df.residual, 4), "\n")
quasi <- glm(count ~ 1 + offset(log(exposure)),
             family = quasipoisson, data = d)
print(round(coef(summary(quasi)), 4))
cat("quasi-Poisson dispersion", round(summary(quasi)$dispersion, 4), "\n")
nb <- glm.nb(count ~ 1 + offset(log(exposure)), data = d)
print(round(coef(summary(nb)), 4))
cat("NB theta", round(nb$theta, 4),
    "alpha = 1/theta", round(1 / nb$theta, 4), "\n")
