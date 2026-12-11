# Follow-up 1: orthogonal (default) vs raw polynomial, degree 2
d <- read.csv("data/temp_demand_synthetic.csv")
train <- subset(d, split == "train")
test  <- subset(d, split == "test")
rmse <- function(y, yhat) sqrt(mean((y - yhat)^2))
orth <- lm(demand_index ~ poly(temp_c, 2), data = train)
raw  <- lm(demand_index ~ poly(temp_c, 2, raw = TRUE),
           data = train)
cat("orthogonal coefficients:\n"); print(round(coef(orth), 4))
cat("raw coefficients:\n"); print(round(coef(raw), 4))
new <- data.frame(temp_c = 30)
cat("prediction at 30 degC, orthogonal:",
    round(predict(orth, newdata = new), 4), "\n")
cat("prediction at 30 degC, raw:       ",
    round(predict(raw, newdata = new), 4), "\n")
cat("test RMSE orthogonal:",
    round(rmse(test$demand_index,
               predict(orth, newdata = test)), 4), "\n")
cat("test RMSE raw:       ",
    round(rmse(test$demand_index,
               predict(raw, newdata = test)), 4), "\n")
