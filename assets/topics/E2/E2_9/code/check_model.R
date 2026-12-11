# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/check_model.R
d <- read.csv("data/pass_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("passes (events):", sum(d$pass), " of", nrow(d), "\n")

fit <- glm(pass ~ hours + tutorial, data = d,
           family = binomial)
print(round(coef(summary(fit)), 4))  # Wald z and p
cat(sprintf("ungrouped deviance %.2f on %d df: NOT a\n",
            fit$deviance, fit$df.residual))
cat(" chi-square goodness-of-fit test (rows are 0/1)\n")
cat(sprintf("null deviance %.2f on %d df; AIC %.2f\n",
            fit$null.deviance, fit$df.null, fit$aic))
red <- glm(pass ~ hours, data = d, family = binomial)
lr <- red$deviance - fit$deviance
cat(sprintf("drop tutorial: LR %.2f on 1 df, p = %.4f\n",
            lr, pchisq(lr, 1, lower.tail = FALSE)))
cat(sprintf("AIC with tutorial %.2f, without %.2f\n",
            fit$aic, red$aic))

# Grouped: hours band x tutorial, x = mean hours.
d$band <- cut(d$hours, c(-Inf, 4, 7, 10, Inf),
              right = FALSE)
g <- aggregate(pass ~ band + tutorial, data = d,
               FUN = function(z) c(n = length(z),
                                   k = sum(z)))
g <- data.frame(band = g$band, tut = g$tutorial,
                n = g$pass[, "n"], k = g$pass[, "k"],
                mh = aggregate(hours ~ band + tutorial,
                               data = d, mean)$hours)
g <- g[order(g$band, g$tut), ]
gf <- glm(cbind(k, n - k) ~ mh + tut, data = g,
          family = binomial)
cat(sprintf("grouped deviance %.2f on %d df, p = %.3f\n",
            gf$deviance, gf$df.residual,
            pchisq(gf$deviance, gf$df.residual,
                   lower.tail = FALSE)))
pr <- residuals(gf, type = "pearson")
cat(sprintf("grouped Pearson X2 %.2f, p = %.3f\n",
            sum(pr^2),
            pchisq(sum(pr^2), 5, lower.tail = FALSE)))
cat("Pearson residuals:", paste(sprintf("%+.2f", pr),
                                collapse = " "), "\n")
dr <- residuals(gf, type = "deviance")
cat("deviance residuals:", paste(sprintf("%+.2f", dr),
                                 collapse = " "), "\n")
cat("default residuals() type is deviance; sums of\n")
cat(sprintf(" squares: deviance %.2f, Pearson %.2f\n",
            sum(dr^2), sum(pr^2)))

# Calibration quintiles by rank of fitted probability.
o <- order(fitted(fit))
grp <- integer(nrow(d)); grp[o] <- rep(1:5, each = 48)
for (q in 1:5) {
  s <- grp == q
  cat(sprintf("quintile %d: mean predicted %.3f,",
              q, mean(fitted(fit)[s])))
  cat(sprintf(" observed %d/48 = %.3f\n",
              sum(d$pass[s]), mean(d$pass[s])))
}
quad <- glm(pass ~ hours + I(hours^2) + tutorial,
            data = d, family = binomial)
lrq <- fit$deviance - quad$deviance
cat(sprintf("add hours^2: LR %.2f on 1 df, p = %.3f\n",
            lrq, pchisq(lrq, 1, lower.tail = FALSE)))
cat(sprintf("fitted probabilities %.3f to %.3f\n",
            min(fitted(fit)), max(fitted(fit))))

# Follow-up checks: deciles; drop the 10+ tutorial group.
grp10 <- integer(nrow(d)); grp10[o] <- rep(1:10, each = 24)
s6 <- grp10 == 6; s9 <- grp10 == 9
cat(sprintf("decile 6: predicted %.3f observed %.3f;",
            mean(fitted(fit)[s6]), mean(d$pass[s6])))
cat(sprintf(" decile 9: %.3f vs %.3f (24 rows)\n",
            mean(fitted(fit)[s9]), mean(d$pass[s9])))
keep <- !(d$hours >= 10 & d$tutorial == 1)
f2 <- glm(pass ~ hours + tutorial, data = d[keep, ],
          family = binomial)
cat(sprintf("drop 10+ tutorial group (n = %d):\n",
            sum(keep)))
print(round(coef(summary(f2)), 4))
# Default demo: glm silently drops a row with NA.
d2 <- d; d2$hours[1] <- NA
f3 <- glm(pass ~ hours + tutorial, data = d2,
          family = binomial)
cat("one NA hour: glm uses", nobs(f3), "of 240 rows\n")
