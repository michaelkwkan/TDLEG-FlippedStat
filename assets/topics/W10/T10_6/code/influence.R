# Influence diagnostics: leverage, standardised residuals, Cook's D.
# AI-generated code, checked by running (Rscript, R 4.3.3).
# No randomness, so no seed is needed.
d <- read.csv("data/influence_synthetic.csv")
cat("rows read:", nrow(d), " missing x/y:",
    sum(is.na(d$x) | is.na(d$y)), "\n")
fit <- lm(y ~ x, data = d)          # intercept included by default
h <- hatvalues(fit)                 # leverage h_i
r <- rstandard(fit)                 # INTERNALLY standardised residuals
D <- cooks.distance(fit)            # Cook's distance, p = 2
cat("sum of leverages:", round(sum(h), 6), "(should be p = 2)\n")
i <- which.max(D)
cat("most influential row id:", d$id[i], " x =", d$x[i], "\n")
cat(sprintf("h = %.4f  r = %.4f  D = %.3f\n", h[i], r[i], D[i]))
cat(sprintf("residual e = %.4f  deletion residual = %.4f\n",
            residuals(fit)[i], residuals(fit)[i] / (1 - h[i])))
s <- summary(fit)
cat(sprintf("with point:    n = %d slope = %.4f s = %.4f R2 = %.4f\n",
            nrow(d), coef(fit)[2], s$sigma, s$r.squared))
fit9 <- lm(y ~ x, data = d[-i, ])   # sensitivity fit, NOT a deletion
s9 <- summary(fit9)
cat(sprintf("without point: n = %d slope = %.4f s = %.4f R2 = %.4f\n",
            nrow(d) - 1, coef(fit9)[2], s9$sigma, s9$r.squared))
cat("flag 2p/n =", 2 * 2 / nrow(d), " flag 4/(n-p) =",
    4 / (nrow(d) - 2), "\n")
