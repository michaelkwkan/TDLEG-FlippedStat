# AI-generated code, checked by running. Topic 5.3 calibration and axioms.
# Run from this topic folder: Rscript code/calibration_axioms.R
cat(R.version.string, "\n")
d <- read.csv("data/t5_3_forecast_synthetic.csv")  # synthetic teaching data
cat("rows in file:", nrow(d), "\n")
cat("missing values:", sum(is.na(d)), "\n")         # check before computing
cat("forecast values (pct):", unique(d$forecast_pct), "\n")
rainy <- sum(d$rained == 1); dry <- sum(d$rained == 0)
cat(sprintf("rainy days: %d of %d = %.2f\n", rainy, nrow(d), mean(d$rained)))
cat(sprintf("dry days:   %d of %d = %.2f\n", dry, nrow(d), mean(d$rained == 0)))
cat(sprintf("proportions sum to: %.2f\n",
            mean(d$rained) + mean(d$rained == 0)))  # must equal 1
cat(sprintf("complement of forecast 0.30: %.2f\n", 1 - 0.30))
cat(sprintf("reciprocal trap 1/0.30 = %.2f (> 1: impossible)\n", 1 / 0.30))
cat(sprintf("loaded die sums to: %.1f (valid)\n", 5 * 0.1 + 0.5))
cat(sprintf("four 0.3 quotes sum to: %.1f (invalid)\n", 4 * 0.3))
cat(sprintf("Dutch-book loss, quotes 0.6 + 0.6: %.1f\n", 0.6 + 0.6 - 1))
