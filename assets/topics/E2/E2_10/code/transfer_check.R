# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_atrisk_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("at risk (positive class = 1):", sum(d$atrisk == 1),
    " prevalence:", mean(d$atrisk), "\n")
for (t in c(0.7, 0.5, 0.3, 0.15)) {
  flag <- d$phat >= t
  tp <- sum(flag & d$atrisk == 1); fp <- sum(flag & d$atrisk == 0)
  fn <- sum(!flag & d$atrisk == 1); tn <- sum(!flag & d$atrisk == 0)
  cat(sprintf(paste0("t=%.2f TP %d FP %d FN %d TN %d sens %.3f ",
                     "spec %.3f prec %.3f acc %.3f cost1/5 %d\n"),
              t, tp, fp, fn, tn, tp/120, tn/480, tp/(tp+fp),
              (tp+tn)/600, fp+5*fn))
}
cat("majority baseline (flag nobody) accuracy:", 480/600, "\n")
sp <- d$phat[d$atrisk == 1]; gd <- d$phat[d$atrisk == 0]
cmp <- outer(sp, gd, function(a, b) (a > b) + 0.5*(a == b))
cat(sprintf("AUC = %.4f\n", mean(cmp)))
for (p in sort(unique(d$phat), decreasing = TRUE)) {
  sel <- d$phat == p
  cat(sprintf("bin %.2f n %3d mean phat %.2f observed %.3f\n",
              p, sum(sel), mean(d$phat[sel]), mean(d$atrisk[sel])))
}
cat(sprintf("Brier = %.4f  prevalence baseline = %.4f\n",
            mean((d$phat - d$atrisk)^2),
            mean((mean(d$atrisk) - d$atrisk)^2)))
