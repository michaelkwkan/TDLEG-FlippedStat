# AI-generated code, checked by running. Topic 5.7 independence.
# Run from this topic folder: Rscript code/independence_check.R
cat(R.version.string, "\n")
d <- read.csv("data/hk_commute_synthetic.csv")   # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing values:", sum(is.na(d)), "\n")
tab <- as.matrix(d[, c("early", "late")])        # rows = route, cols = arrival
rownames(tab) <- d$route
print(tab)
cat("row totals:", rowSums(tab), "\n")
cat("column totals:", colSums(tab), "\n")
cat("grand total:", sum(tab), "\n")
cat("early rate by route:", tab[, "early"] / rowSums(tab), "\n")
cat("joint P(MTR and early):", tab[1, 1] / sum(tab), "\n")
cat("product P(A)P(B):", (rowSums(tab)[1] / sum(tab)) *
      (colSums(tab)[1] / sum(tab)), "\n")
cat("expected counts under independence:\n")
print(outer(rowSums(tab), colSums(tab)) / sum(tab))
cat("no randomness, so no seed is needed\n")
