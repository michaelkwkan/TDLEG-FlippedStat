# Transfer check: humidity vs library occupancy (base R only)
d <- read.csv("data/humidity_occupancy_synthetic.csv")
cat("rows:", nrow(d), "missing:", sum(is.na(d)), "\n")
train <- subset(d, split == "train")
test  <- subset(d, split == "test")
cat("train rows:", nrow(train), "test rows:", nrow(test), "\n")
rmse <- function(y, yhat) sqrt(mean((y - yhat)^2))
cat("degree train_RMSE test_RMSE\n")
for (deg in 1:10) {
  fit <- lm(occupancy_pct ~ poly(humidity_pct, deg),
            data = train)
  cat(deg, round(rmse(train$occupancy_pct, predict(fit)), 2),
      round(rmse(test$occupancy_pct,
                 predict(fit, newdata = test)), 2), "\n")
}
