# Polynomial degree sweep: train vs test RMSE (base R only)
d <- read.csv("data/temp_demand_synthetic.csv")
cat("rows:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
train <- subset(d, split == "train")
test  <- subset(d, split == "test")
cat("train rows:", nrow(train), " test rows:", nrow(test), "\n")
cat("train temp sd (R sd, denominator n-1):",
    round(sd(train$temp_c), 4), "\n")
rmse <- function(y, yhat) sqrt(mean((y - yhat)^2))
cat("degree train_RMSE test_RMSE train_R2\n")
for (deg in 1:10) {
  # poly() default: orthogonal polynomials (raw = FALSE)
  fit <- lm(demand_index ~ poly(temp_c, deg), data = train)
  tr_hat <- predict(fit)                 # training rows
  te_hat <- predict(fit, newdata = test) # fresh rows
  r2 <- summary(fit)$r.squared
  cat(deg, round(rmse(train$demand_index, tr_hat), 2),
      round(rmse(test$demand_index, te_hat), 2),
      round(r2, 3), "\n")
}
