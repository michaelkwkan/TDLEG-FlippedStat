# Rank effect sizes: theta, rank-biserial, Hodges-Lehmann (base R)
t <- read.csv("data/tutorial_scores_synthetic.csv")
f <- read.csv("data/faculty_satisfaction_synthetic.csv")
cat("rows:", nrow(t), nrow(f),
    " missing:", sum(is.na(t)) + sum(is.na(f)), "\n")
A <- t$score[t$group == "A"]; B <- t$score[t$group == "B"]
U <- suppressWarnings(wilcox.test(A, B)$statistic)
theta <- U / (length(A) * length(B))
cat(sprintf("U_A = %.0f  theta = U/100 = %.2f\n", U, theta))
cat(sprintf("rank-biserial r = 2*theta - 1 = %.2f\n", 2 * theta - 1))
hl <- median(outer(A, B, "-"))
cat(sprintf("Hodges-Lehmann shift (median of A-B) = %.0f\n", hl))
kw <- kruskal.test(f$satisfaction, factor(f$faculty))
cat(sprintf("Kruskal-Wallis H = %.2f  epsilon^2 = H/(N-1) = %.2f\n",
            kw$statistic, kw$statistic / (nrow(f) - 1)))
welch <- t.test(A, B)  # Welch by default in R; for contrast only
cat(sprintf("Welch t-test p (contrast) = %.4f\n", welch$p.value))
cat(R.version.string, "\n")
