# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/check_separation.R
s <- read.csv("data/scholarship_synthetic.csv")
cat("scholarship rows:", nrow(s), " offers:",
    sum(s$offer), "\n")
cat("missing:", sum(is.na(s)), "\n")
print(table(score_at_least_70 = s$score >= 70,
            offer = s$offer))

warns <- character(0)
fit <- withCallingHandlers(
  glm(offer ~ score, data = s, family = binomial),
  warning = function(w) {
    warns <<- c(warns, conditionMessage(w))
    invokeRestart("muffleWarning")
  })
cat("warnings, word for word:\n")
for (w in warns) cat(" -", w, "\n")
print(round(coef(summary(fit)), 3))
cat("Wald p above is untrustworthy: separation.\n")
cat(sprintf("fitted probabilities %.2g to %.6f\n",
            min(fitted(fit)), max(fitted(fit))))
x <- (s$score - 70) / 10
for (slope in c(1, 2, 4, 8, 16)) {
  mu <- plogis(slope * x)
  ll <- sum(s$offer * log(mu) +
            (1 - s$offer) * log(1 - mu))
  cat(sprintf("slope %2d per 10 pts: logLik %.2f\n",
              slope, ll))
}
cat("logLik still rising: no finite MLE.\n")
cat("Firth package logistf installed:",
    requireNamespace("logistf", quietly = TRUE), "\n")

p <- read.csv("data/programme_synthetic.csv")
cat("programme rows:", nrow(p), " students:",
    sum(p$pass + p$fail), "\n")
tab <- as.matrix(p[, c("pass", "fail")])
rownames(tab) <- p$programme
print(tab)
expected <- outer(rowSums(tab), colSums(tab)) / sum(tab)
cat(sprintf("smallest expected count %.2f\n",
            min(expected)))
ct <- suppressWarnings(chisq.test(tab, correct = FALSE))
cat(sprintf("Pearson X2 (no Yates) %.2f on %d df,",
            ct$statistic, ct$parameter))
cat(sprintf(" p = %.3f\n", ct$p.value))
cat(sprintf("Fisher exact (4x2) p = %.3f\n",
            fisher.test(tab)$p.value))

cd <- tab[c("C", "D"), ]
or_cd <- (7 * 8) / (3 * 2)
se <- sqrt(1/7 + 1/3 + 1/2 + 1/8)
cat(sprintf("C vs D odds ratio %.2f\n", or_cd))
cat(sprintf("Wald 95%% CI (%.2f, %.1f), Wald p = %.3f\n",
            exp(log(or_cd) - 1.96 * se),
            exp(log(or_cd) + 1.96 * se),
            2 * pnorm(-abs(log(or_cd) / se))))
ft <- fisher.test(cd)
cat(sprintf("Fisher exact p = %.3f, exact CI (%.2f, %.0f)\n",
            ft$p.value, ft$conf.int[1], ft$conf.int[2]))
y1 <- suppressWarnings(chisq.test(cd))  # Yates default
y0 <- suppressWarnings(chisq.test(cd, correct = FALSE))
cat(sprintf("C vs D X2 Yates (default) %.2f p = %.3f;",
            y1$statistic, y1$p.value))
cat(sprintf(" no Yates %.2f p = %.3f\n",
            y0$statistic, y0$p.value))

tab2 <- rbind(tab[c("A", "B"), ],
              CD = colSums(tab[c("C", "D"), ]))
ct2 <- chisq.test(tab2, correct = FALSE)
cat(sprintf("collapsed C+D: Pearson X2 %.2f on %d df,",
            ct2$statistic, ct2$parameter))
cat(sprintf(" p = %.3f; Fisher exact p = %.3f\n",
            ct2$p.value, fisher.test(tab2)$p.value))
