# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/check_fraud.R
d <- read.csv("data/fraud_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("actual fraud (positive class = 1):", sum(d$actual == 1), "\n")

metrics <- function(flag, label) {
  tp <- sum(d$actual == 1 & flag == 1); fn <- sum(d$actual == 1 & flag == 0)
  fp <- sum(d$actual == 0 & flag == 1); tn <- sum(d$actual == 0 & flag == 0)
  cat(label, "TP", tp, "FN", fn, "FP", fp, "TN", tn,
      " alerts", tp + fp, "\n")
  cat(sprintf(" accuracy  = (%d+%d)/%d = %.4f\n", tp, tn, tp+fn+fp+tn,
              (tp + tn) / (tp + fn + fp + tn)))
  cat(sprintf(" precision = %d/(%d+%d) = %.4f  [of alerts]\n",
              tp, tp, fp, tp / (tp + fp)))
  cat(sprintf(" recall    = %d/(%d+%d) = %.4f  [of actual fraud]\n",
              tp, tp, fn, tp / (tp + fn)))
  cat(sprintf(" specificity = %d/(%d+%d) = %.4f  [of actual genuine]\n",
              tn, tn, fp, tn / (tn + fp)))
  cat(sprintf(" balanced accuracy = %.4f   F1 = %.4f\n",
              (tp/(tp+fn) + tn/(tn+fp)) / 2, 2*tp / (2*tp + fp + fn)))
  c(tp = tp, fn = fn, fp = fp, tn = tn)
}
loose  <- metrics(d$flagged_loose,  "loose threshold:")
strict <- metrics(d$flagged_strict, "strict threshold:")

# Majority-class baseline: flag nobody. Precision is 0/0, undefined.
cat("majority baseline: accuracy = 960/1000 =", 960/1000, "\n")
cat(" recall = 0/40 = 0  balanced accuracy = 0.5\n")
cat("cost if FN = 20 x FP: loose", 60 + 20*10,
    " strict", 10 + 20*20, "false-alarm units\n")
cat("cost if FN = 5 x FP:  loose", 60 + 5*10,
    " strict", 10 + 5*20, "(a tie)\n")

# Follow-up check: swap the positive class to genuine (loose flags).
tp <- sum(d$actual == 0 & d$flagged_loose == 0)
fp <- sum(d$actual == 1 & d$flagged_loose == 0)
fn <- sum(d$actual == 0 & d$flagged_loose == 1)
cat(sprintf("swapped positive: precision = %d/(%d+%d) = %.4f\n",
            tp, tp, fp, tp / (tp + fp)))
# Default demo: base R mean() keeps NA unless na.rm = TRUE.
cat("mean(c(40, NA)) in R:", mean(c(40, NA)), "\n")
