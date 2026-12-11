# AI-generated code, checked by running (R 4.3.3, base R)
# Synthetic data, generated with seed 121; fitting is deterministic.
tr <- read.csv("data/complexity_train_synthetic.csv")
te <- read.csv("data/complexity_test_synthetic.csv")
cat(sprintf("train rows: %d  test rows: %d\n", nrow(tr), nrow(te)))
cat(sprintf("missing train: %d  missing test: %d\n",
            sum(is.na(tr)), sum(is.na(te))))
rmse <- function(y, p) sqrt(mean((y - p)^2))  # denominator n
for (deg in c(0, 1, 2, 3, 5, 8, 12, 20)) {
  fit <- if (deg == 0) lm(y ~ 1, data = tr)
         else lm(y ~ poly(x, deg, raw = TRUE), data = tr)
  p_tr <- predict(fit, newdata = tr)
  p_te <- predict(fit, newdata = te)
  cat(sprintf("degree %2d train RMSE %.4f test RMSE %.4f sigma %.4f\n",
              deg, rmse(tr$y, p_tr), rmse(te$y, p_te),
              summary(fit)$sigma))
}
