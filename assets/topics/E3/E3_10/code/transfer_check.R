# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/flood_warning_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), " flooded=1:",
    sum(d$flooded), "\n")
y <- d$flooded; s <- d$score
for (t in c(0.2, 0.25, 0.3, 0.5)) {          # flag if score >= t
  pred <- s >= t
  TP <- sum(pred & y == 1); FP <- sum(pred & y == 0)
  FN <- sum(!pred & y == 1); TN <- sum(!pred & y == 0)
  cat(sprintf("t=%.2f flagged %d TP %d FP %d FN %d TN %d cost %d\n",
              t, TP + FP, TP, FP, FN, TN, FP + 4 * FN))
}
cap <- sort(s, decreasing = TRUE)[60]         # capacity: 60 warnings
cat(sprintf("capacity threshold %.4f flags >= %d, > %d\n",
            cap, sum(s >= cap), sum(s > cap)))
edges <- c(0, 0.2, 0.3, 0.45, 0.6, 1.01)      # bins [a, b)
bin <- cut(s, edges, right = FALSE)
for (b in levels(bin)) {
  m <- bin == b
  cat(sprintf("bin %s n %d mean pred %.3f observed %.3f\n",
              b, sum(m), mean(s[m]), mean(y[m])))
}
fit <- d$half == "fit"                        # rows 1-150 only
lp <- qlogis(pmin(pmax(s, 1e-6), 1 - 1e-6))
platt <- glm(y ~ lp, binomial, subset = fit)
cat(sprintf("Platt intercept %.3f slope %.3f\n",
            coef(platt)[1], coef(platt)[2]))
p_platt <- plogis(coef(platt)[1] + coef(platt)[2] * lp)
ev <- !fit
cat(sprintf("eval Brier raw %.4f Platt %.4f\n",
            mean((s[ev] - y[ev])^2), mean((p_platt[ev] - y[ev])^2)))
