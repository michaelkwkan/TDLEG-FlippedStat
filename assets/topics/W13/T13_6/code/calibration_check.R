# Calibration check, post-submission debrief (base R, no randomness)
bins <- read.csv("data/cohort_bins_synthetic.csv")
stu  <- read.csv("data/student_verdicts_synthetic.csv")
cat("bin rows:", nrow(bins), " student rows:", nrow(stu), "\n")
cat("missing per column (bins):", colSums(is.na(bins)), "\n")
cat("missing per column (student):", colSums(is.na(stu)), "\n")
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
cat(sprintf("student mean conf=%.4f accuracy=%.4f Brier=%.4f\n",
            mean(stu$confidence), mean(stu$correct),
            mean((stu$confidence - stu$correct)^2)))
cat(sprintf("student conf sd (n-1) = %.4f\n", sd(stu$confidence)))
cat(sprintf("student conf median (type 7) = %.4f\n",
            median(stu$confidence)))
