## D-1 evidence: generate course_completion.csv with the best refined-search seed
## u20 family, seed 2483 (score 3.61 over 150,000 seeds searched).
set.seed(2483)
n <- 400
sessions <- sample(0:20, n, replace = TRUE)
group <- factor(sample(c("A", "B"), n, replace = TRUE), levels = c("A", "B"))
complete <- rbinom(n, 1, plogis(-3.11 + 0.251 * sessions + 0.108 * (group == "B")))
stopifnot(sum(complete) == 159)
course <- data.frame(complete = complete, sessions = sessions, group = group)
write.csv(course, "course_completion_seed2483.csv", row.names = FALSE)
cat("rows:", nrow(course), " completions:", sum(course$complete), "\n")
fit <- glm(complete ~ sessions + group, family = binomial, data = course)
print(summary(fit)$coefficients)
cat("null deviance:", fit$null.deviance, " residual deviance:", fit$deviance, "\n")
cat("McFadden R2:", 1 - fit$deviance / fit$null.deviance, "\n")
ph <- fitted(fit); pred <- as.integer(ph >= 0.5); y <- course$complete
cat("confusion TP FP FN TN:",
    sum(pred == 1 & y == 1), sum(pred == 1 & y == 0),
    sum(pred == 0 & y == 1), sum(pred == 0 & y == 0), "\n")
cat("LR chi2:", fit$null.deviance - fit$deviance, " df 2 p:",
    pchisq(fit$null.deviance - fit$deviance, 2, lower.tail = FALSE), "\n")
