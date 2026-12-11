# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_mooc_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("completed (events):", sum(d$completed), "of",
    nrow(d), "\n")

fit <- glm(completed ~ videos + mentor, data = d,
           family = binomial)
print(round(coef(summary(fit)), 4))  # Wald z and p
cat(sprintf("ungrouped deviance %.2f on %d df: NOT a\n",
            fit$deviance, fit$df.residual))
cat(" chi-square goodness-of-fit test (rows are 0/1)\n")
cat(sprintf("fitted probabilities %.3f to %.3f\n",
            min(fitted(fit)), max(fitted(fit))))

d$band <- cut(d$videos, c(-Inf, 12, 22, Inf),
              right = FALSE)
g <- aggregate(completed ~ band + mentor, data = d,
               FUN = function(z) c(n = length(z),
                                   k = sum(z)))
g <- data.frame(band = g$band, mentor = g$mentor,
                n = g$completed[, "n"],
                k = g$completed[, "k"],
                mv = aggregate(videos ~ band + mentor,
                               data = d, mean)$videos)
g <- g[order(g$band, g$mentor), ]
gf <- glm(cbind(k, n - k) ~ mv + mentor, data = g,
          family = binomial)
cat(sprintf("grouped deviance %.2f on %d df, p = %.3f\n",
            gf$deviance, gf$df.residual,
            pchisq(gf$deviance, gf$df.residual,
                   lower.tail = FALSE)))
pr <- residuals(gf, type = "pearson")
cat(sprintf("grouped Pearson X2 %.2f, p = %.3f\n",
            sum(pr^2),
            pchisq(sum(pr^2), 3, lower.tail = FALSE)))
cat("Pearson residuals:", paste(sprintf("%+.2f", pr),
                                collapse = " "), "\n")

o <- order(fitted(fit))
grp <- integer(nrow(d)); grp[o] <- rep(1:5, each = 32)
for (q in 1:5) {
  s <- grp == q
  cat(sprintf("quintile %d: mean predicted %.3f,",
              q, mean(fitted(fit)[s])))
  cat(sprintf(" observed %d/32 = %.3f\n",
              sum(d$completed[s]), mean(d$completed[s])))
}
quad <- glm(completed ~ videos + I(videos^2) + mentor,
            data = d, family = binomial)
lrq <- fit$deviance - quad$deviance
cat(sprintf("add videos^2: LR %.2f on 1 df, p = %.3f\n",
            lrq, pchisq(lrq, 1, lower.tail = FALSE)))
