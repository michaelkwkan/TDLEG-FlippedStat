cat(R.version.string, "\n")
d <- read.csv("data/transfer_canteen_synthetic.csv", stringsAsFactors = FALSE)
cat("rows:", nrow(d), "| missing cells:", sum(is.na(d)), "\n")
tab <- table(d$cohort, d$lunch_source)
cat("counts:\n"); print(tab)
cat("row % within cohort:\n")
print(round(100 * prop.table(tab, margin = 1), 1))
sat <- table(factor(d$satisfaction, levels = 1:5))
cat("satisfaction counts 1-5:", as.integer(sat), "\n")
cat(sprintf("share scoring 4-5: %d/%d = %.1f%%\n", sum(sat[4:5]), nrow(d),
            100 * sum(sat[4:5]) / nrow(d)))
for (g in c("junior", "senior")) {
  x <- d$skipped_lunch[d$cohort == g]
  cat(sprintf("skipped_lunch %s: %d/%d = %.2f\n", g, sum(x), length(x), mean(x)))
}
