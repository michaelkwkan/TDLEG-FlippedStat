# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_workshop_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("completed:", sum(d$completed), " with mentor:",
    sum(d$mentor), "\n")
fit <- glm(completed ~ practice_hours + mentor, data = d,
           family = binomial)
print(round(coef(summary(fit))[, 1:2], 3))
b <- coef(fit); se <- sqrt(diag(vcov(fit)))
cat(sprintf("OR mentor = %.2f, Wald 95%% CI (%.2f, %.2f)\n",
            exp(b[3]), exp(b[3] - 1.96 * se[3]),
            exp(b[3] + 1.96 * se[3])))
grid <- expand.grid(practice_hours = c(1, 5, 9),
                    mentor = c(0, 1))
grid <- grid[order(grid$practice_hours, grid$mentor), ]
grid$eta <- predict(fit, grid)  # default: log-odds
grid$p <- predict(fit, grid, type = "response")
print(round(grid, 3), row.names = FALSE)
d0 <- d; d0$mentor <- 0
d1 <- d; d1$mentor <- 1
m0 <- mean(predict(fit, d0, type = "response"))
m1 <- mean(predict(fit, d1, type = "response"))
cat(sprintf("mean p mentor off = %.3f, on = %.3f\n", m0, m1))
cat(sprintf("average predicted difference = %.3f (%.1f pp)\n",
            m1 - m0, 100 * (m1 - m0)))
