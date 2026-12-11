# AI-generated code, checked by running. Topic 5.6 conditional probability.
# Run from this topic folder: Rscript code/conditional_rates.R
cat(R.version.string, "\n")
d <- read.csv("data/cuhk_commute_synthetic.csv")  # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing values:", sum(is.na(d)), "\n")
tab <- as.matrix(d[, c("late", "on_time")])       # rows = mode, cols = arrival
rownames(tab) <- d$mode
print(tab)
cat("row totals:", rowSums(tab), "\n")
cat("column totals:", colSums(tab), "\n")
cat("grand total:", sum(tab), "\n")
cat("P(late | mode):", tab[, "late"] / rowSums(tab), "\n")
cat("P(late):", sum(tab[, "late"]) / sum(tab), "\n")
cat("total-probability check:", sum(rowSums(tab) / sum(tab) *
      (tab[, "late"] / rowSums(tab))), "\n")
cat("P(MTR | late):", tab[1, "late"] / sum(tab[, "late"]), "\n")
cat("no randomness, so no seed is needed\n")
