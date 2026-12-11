# Multicollinearity 11.4: same-rows fits and VIFs (synthetic housing)
# No randomness, so no seed is needed. Run from the topic folder.
d <- read.csv("data/housing_synthetic.csv")
cat(sprintf("rows read = %d\n", nrow(d)))
keep <- d$y != -99 & d$x1 != -99 & d$x2 != -99
cat(sprintf("missing rows = %d  valid n = %d\n", sum(!keep), sum(keep)))
d <- d[keep, ]
cat(sprintf("corr(x1, x2) = %.3f\n", cor(d$x1, d$x2)))
show_fit <- function(fit, label) {
  s <- summary(fit)
  cat(sprintf("%s R2 = %.3f\n", label, s$r.squared))
  print(round(s$coefficients[, 1:2], 3))
}
show_fit(lm(y ~ x1, data = d), "y ~ x1")
show_fit(lm(y ~ x2, data = d), "y ~ x2")
fit <- lm(y ~ x1 + x2, data = d)   # intercept included by default
show_fit(fit, "y ~ x1 + x2")
# VIF by definition: auxiliary regression of each predictor on the other.
# car::vif(fit) reports the same two values when package car is installed.
aux1 <- summary(lm(x1 ~ x2, data = d))$r.squared
aux2 <- summary(lm(x2 ~ x1, data = d))$r.squared
vif1 <- 1 / (1 - aux1); vif2 <- 1 / (1 - aux2)
cat(sprintf("auxiliary R2 x1 = %.3f  x2 = %.3f\n", aux1, aux2))
cat(sprintf("VIF x1 = %.2f  x2 = %.2f  sqrt(VIF) = %.2f\n",
            vif1, vif2, sqrt(vif1)))
cat(sprintf("b1 + b2 = %.2f\n", sum(coef(fit)[c("x1", "x2")])))
