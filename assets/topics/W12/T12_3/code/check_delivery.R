# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/check_delivery.R
train <- read.csv("data/delivery_train_synthetic.csv")
test  <- read.csv("data/delivery_test_synthetic.csv")
cat("train rows:", nrow(train), " missing:", sum(is.na(train)), "\n")
cat("test rows:", nrow(test), " missing:", sum(is.na(test)), "\n")

train_mean <- mean(train$minutes); train_med <- median(train$minutes)
cat(sprintf("train mean = %.4f min, train median = %.4f min\n",
            train_mean, train_med))
cat(sprintf("train sd (n-1 denominator) = %.4f min\n",
            sd(train$minutes)))

rmse <- function(e) sqrt(mean(e^2))   # denominator n, not n - p
mae  <- function(e) mean(abs(e))
e_base <- test$actual_minutes - train_mean
e_med  <- test$actual_minutes - train_med
e_mod  <- test$actual_minutes - test$predicted_minutes
cat(sprintf("mean baseline:   SSE = %.0f  RMSE = %.4f  MAE = %.4f\n",
            sum(e_base^2), rmse(e_base), mae(e_base)))
cat(sprintf("median baseline: SSE = %.2f  RMSE = %.4f  MAE = %.4f\n",
            sum(e_med^2), rmse(e_med), mae(e_med)))
cat(sprintf("model:           SSE = %.0f  RMSE = %.4f  MAE = %.4f\n",
            sum(e_mod^2), rmse(e_mod), mae(e_mod)))
cat(sprintf("skill vs mean baseline = 1 - %.0f/%.0f = %.4f\n",
            sum(e_mod^2), sum(e_base^2),
            1 - sum(e_mod^2) / sum(e_base^2)))

# Follow-up check: where are the largest model residuals?
o <- order(-abs(e_mod))[1:3]
cat("largest model residuals (actual - predicted), minutes:\n")
print(round(e_mod[o], 1))
cat("test actual mean:", round(mean(test$actual_minutes), 4),
    " sd (n-1):", round(sd(test$actual_minutes), 4), "\n")
