# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_noshow_synthetic.csv")
cat("rows read:", nrow(d), " missing:", sum(is.na(d)), "\n")
tp <- sum(d$actual == 1 & d$flagged == 1)
fn <- sum(d$actual == 1 & d$flagged == 0)
fp <- sum(d$actual == 0 & d$flagged == 1)
tn <- sum(d$actual == 0 & d$flagged == 0)
cat("TP", tp, "FN", fn, "FP", fp, "TN", tn, "alerts", tp + fp, "\n")
cat(sprintf("accuracy = %.4f  precision = %d/%d = %.4f\n",
            (tp + tn) / nrow(d), tp, tp + fp, tp / (tp + fp)))
cat(sprintf("recall = %d/%d = %.4f  specificity = %.4f\n",
            tp, tp + fn, tp / (tp + fn), tn / (tn + fp)))
cat(sprintf("balanced accuracy = %.4f  F1 = %.4f\n",
            (tp/(tp+fn) + tn/(tn+fp)) / 2, 2*tp / (2*tp + fp + fn)))
cat("majority baseline accuracy = 720/800 =", 720/800, "\n")
