d <- read.csv("data/payments_synthetic.csv")
cat("rows", nrow(d), "cols", ncol(d), "\n")
cat("missing per column:",
    paste(colSums(is.na(d)), collapse = " "), "\n")
tab <- table(actual = d$actual_fraud, flagged = d$flagged)
print(tab)
tp <- tab[2, 2]; fn <- tab[2, 1]; fp <- tab[1, 2]; tn <- tab[1, 1]
cat(sprintf("accuracy  = %d/%d = %.3f\n", tp + tn, sum(tab), (tp + tn) / sum(tab)))
cat(sprintf("recall    = %d/%d = %.3f\n", tp, tp + fn, tp / (tp + fn)))
cat(sprintf("precision = %d/%d = %.3f\n", tp, tp + fp, tp / (tp + fp)))
cat(sprintf("specificity = %d/%d = %.4f\n", tn, tn + fp, tn / (tn + fp)))
cat(sprintf("balanced accuracy = %.4f\n", (tp/(tp+fn) + tn/(tn+fp)) / 2))
cat(sprintf("majority baseline accuracy = %d/%d = %.3f\n",
            max(rowSums(tab)), sum(tab), max(rowSums(tab)) / sum(tab)))
cat("alerts =", tp + fp, "\n")
cat(R.version.string, "\n")
