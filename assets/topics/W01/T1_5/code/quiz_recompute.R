# Topic 1.5: recompute quiz summaries, then bootstrap the mean.
# AI-generated code, checked by running: Rscript code/quiz_recompute.R
# Synthetic teaching data; blanks in quiz_score mean missing.
cat(R.version.string, "\n")
quiz <- read.csv("data/quiz_synthetic.csv")  # blanks become NA
scores <- quiz$quiz_score
cat("rows read:", nrow(quiz), "\n")
cat("missing quiz_score:", sum(is.na(scores)), "\n")
cat("valid n:", sum(!is.na(scores)), "\n")
x <- scores[!is.na(scores)]                 # recorded scores only
cat(sprintf("sum = %.2f\n", sum(x)))
cat(sprintf("mean = %.4f\n", mean(x)))
cat(sprintf("median = %.4f\n", median(x)))
cat(sprintf("sd (n - 1 denominator) = %.4f\n", sd(x)))
cat(sprintf("10%% trimmed mean = %.4f\n", mean(x, trim = 0.1)))
q <- quantile(x, c(0.25, 0.75))              # default: type 7
cat(sprintf("Q1 = %.4f  Q3 = %.4f (quantile type 7)\n", q[1], q[2]))
cat(sprintf("cor(study_hours, quiz_score) = %.4f\n",
            cor(quiz$study_hours, scores, use = "complete.obs")))
# Above is deterministic. Below is stochastic: bootstrap resampling
# of the 18 recorded scores, with replacement.
set.seed(2026)
B <- 1000
boot_means <- replicate(B, mean(sample(x, size = length(x),
                                       replace = TRUE)))
cat(sprintf("bootstrap: B = %d, seed = 2026, resample size = %d\n",
            B, length(x)))
cat(sprintf("mean of bootstrap means = %.4f\n", mean(boot_means)))
cat(sprintf("sd of bootstrap means = %.4f\n", sd(boot_means)))
bq <- quantile(boot_means, c(0.025, 0.975))
cat(sprintf("bootstrap 2.5%% and 97.5%% percentiles = %.4f, %.4f\n",
            bq[1], bq[2]))
cat("first 8 bootstrap means:",
    paste(sprintf("%.2f", boot_means[1:8]), collapse = " "), "\n")
