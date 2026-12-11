# Transfer cohort check (base R, no randomness, no seed needed)
bins <- read.csv("data/transfer_bins_synthetic.csv")
cat("bin rows:", nrow(bins), "\n")
cat("missing per column:", colSums(is.na(bins)), "\n")
stopifnot(all(bins$correct <= bins$n))
N <- sum(bins$n); K <- sum(bins$correct)
acc <- K / N; mc <- sum(bins$bin_centre * bins$n) / N
brier <- sum(bins$correct * (bins$bin_centre - 1)^2 +
             (bins$n - bins$correct) * bins$bin_centre^2) / N
cat(sprintf("cohort N=%d correct=%d accuracy=%.4f\n", N, K, acc))
cat(sprintf("mean confidence=%.4f gap=%+.4f Brier=%.4f\n",
            mc, mc - acc, brier))
top <- bins[which.max(bins$bin_centre), ]
p_top <- top$correct / top$n
se_top <- sqrt(p_top * (1 - p_top) / top$n)  # Wald binomial SE
cat(sprintf("top bin %d/%d = %.4f, Wald SE = %.4f\n",
            top$correct, top$n, p_top, se_top))
