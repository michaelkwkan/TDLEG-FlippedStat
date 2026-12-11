# Transfer check: screening districts X and Y (base R).
d <- read.csv("data/screening_transfer_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
for (g in c("X", "Y")) {
  s <- d[d$district == g, ]
  tp <- sum(s$case == 1 & s$referred == 1)
  fn <- sum(s$case == 1 & s$referred == 0)
  fp <- sum(s$case == 0 & s$referred == 1)
  tn <- sum(s$case == 0 & s$referred == 0)
  cat(sprintf("District %s n=%d TP=%d FN=%d FP=%d TN=%d\n",
              g, nrow(s), tp, fn, fp, tn))
  cat(sprintf(" base=%.4f sens=%.4f fpr=%.4f prec=%.4f sel=%.4f\n",
              mean(s$case), tp/(tp+fn), fp/(fp+tn),
              tp/(tp+fp), mean(s$referred)))
}
cat(sprintf("selection ratio Y/X = %.4f\n", 0.135/0.305))
