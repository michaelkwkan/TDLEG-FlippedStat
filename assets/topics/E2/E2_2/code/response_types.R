cat(R.version.string, "\n")
d <- read.csv("data/e2_commute_synthetic.csv", stringsAsFactors = FALSE)
cat("rows:", nrow(d), "| missing cells:", sum(is.na(d)), "\n")
late <- sum(d$late)
cat(sprintf("late (binary 0/1): %d/%d = %.3f\n", late, nrow(d), late / nrow(d)))
sat <- table(factor(d$satisfaction, levels = 1:5))
cat("satisfaction counts 1-5:", as.integer(sat), "| sum", sum(sat), "\n")
cum <- cumsum(sat)
med_cat <- which(cum >= (nrow(d) + 1) / 2)[1]
cat("cumulative counts:", as.integer(cum), "| median category:", med_cat, "\n")
share45 <- sum(sat[4:5])
cat(sprintf("share scoring 4-5: %d/%d = %.1f%%\n", share45, nrow(d),
            100 * share45 / nrow(d)))
cat(sprintf("mean of satisfaction codes (labelled as such): %.4f\n",
            mean(d$satisfaction)))
cat("mode counts (nominal, no mean):\n")
print(table(d$mode))
