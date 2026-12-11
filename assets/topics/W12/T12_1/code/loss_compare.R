# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic teaching data only. No randomness, so no seed is needed.
d <- read.csv("data/shuttle_errors_synthetic.csv")
cat(sprintf("rows read: %d\n", nrow(d)))
cat(sprintf("missing (-99): %d\n", sum(d$err_a_min == -99)))
d <- d[d$err_a_min != -99 & d$err_b_min != -99, ]
cat(sprintf("valid n: %d\n", nrow(d)))
rmse <- function(e) sqrt(mean(e^2))  # denominator n, by definition
mae <- function(e) mean(abs(e))
for (nm in c("err_a_min", "err_b_min")) {
  e <- d[[nm]]
  cat(sprintf("%s RMSE %.4f MAE %.4f minutes\n", nm, rmse(e), mae(e)))
  cat(sprintf("  sqrt(sum(e^2)/(n-1)) %.4f  sd(e) %.4f\n",
              sqrt(sum(e^2) / (length(e) - 1)), sd(e)))
}
cat("RMSE >= MAE check:", rmse(d$err_a_min) >= mae(d$err_a_min), "\n")
