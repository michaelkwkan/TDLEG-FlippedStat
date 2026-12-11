# Method-transfer check (base R). Run from topic folder.
d <- read.csv("data/transfer_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
for (g in c("X", "Y")) {
  s <- d[d$faculty == g, ]
  tp <- sum(s$needs_support == 1 & s$flagged == 1)
  fn <- sum(s$needs_support == 1 & s$flagged == 0)
  fp <- sum(s$needs_support == 0 & s$flagged == 1)
  tn <- sum(s$needs_support == 0 & s$flagged == 0)
  cat(sprintf("Faculty %s n=%d TP=%d FN=%d FP=%d TN=%d\n",
              g, nrow(s), tp, fn, fp, tn))
  cat(sprintf(" prev=%.4f acc=%.4f tpr=%.4f fpr=%.4f\n",
              mean(s$needs_support), (tp + tn) / nrow(s),
              tp / (tp + fn), fp / (fp + tn)))
  cat(sprintf(" ppv=%.4f sel=%.4f\n",
              tp / (tp + fp), mean(s$flagged)))
}
