# Rank tests: signed-rank, Mann-Whitney, Kruskal-Wallis (base R)
g <- read.csv("data/paired_gains_synthetic.csv")
t <- read.csv("data/tutorial_scores_synthetic.csv")
f <- read.csv("data/faculty_satisfaction_synthetic.csv")
cat("rows:", nrow(g), nrow(t), nrow(f),
    " missing:", sum(is.na(g)) + sum(is.na(t)) + sum(is.na(f)), "\n")
gain <- g$gain
r <- rank(abs(gain))
cat("signed-rank W+ =", sum(r[gain > 0]),
    " W- =", sum(r[gain < 0]), "\n")
# Ties in |gain|: exact p unavailable; normal approx. is used
sr <- wilcox.test(gain, exact = FALSE)  # continuity corr. default
cat(sprintf("signed-rank normal approx. (continuity corr.) p = %.4f\n",
            sr$p.value))
A <- t$score[t$group == "A"]; B <- t$score[t$group == "B"]
cat("ties across A/B:", sum(A %in% B), "values of A also in B\n")
mw <- suppressWarnings(wilcox.test(A, B, exact = TRUE))
cat(sprintf("Mann-Whitney U_A = %.0f, R exact request -> ", mw$statistic))
cat("warning (ties), asymptotic p =", sprintf("%.4f\n", mw$p.value))
# Exact permutation over pooled midranks (ties respected)
rk <- rank(c(A, B)); sums <- colSums(combn(rk, length(A)))
p_perm <- mean(abs(sums - 105) >= abs(sum(rk[1:10]) - 105))
cat(sprintf("permutation p (ties respected) = %.4f\n", p_perm))
kw <- kruskal.test(f$satisfaction, factor(f$faculty))
cat(sprintf("Kruskal-Wallis H = %.2f, df = %d, p = %.4f\n",
            kw$statistic, kw$parameter, kw$p.value))
cat(R.version.string, "\n")
