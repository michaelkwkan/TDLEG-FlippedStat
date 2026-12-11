# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/early_alert_validation_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), " need_support=1:",
    sum(d$need_support), "\n")
y <- d$need_support; s <- d$score
for (t in c(0.2, 0.3, 0.4, 0.5)) {           # flag if score >= t
  pred <- s >= t
  TP <- sum(pred & y == 1); FP <- sum(pred & y == 0)
  FN <- sum(!pred & y == 1); TN <- sum(!pred & y == 0)
  cat(sprintf("t=%.1f flagged %d TP %d FP %d FN %d TN %d cost %d\n",
              t, TP + FP, TP, FP, FN, TN, FP + 5 * FN))
}
cap <- sort(s, decreasing = TRUE)[120]        # 120th largest score
cat(sprintf("capacity threshold %.4f flags >= %d, > %d\n",
            cap, sum(s >= cap), sum(s > cap)))
edges <- c(0, 0.2, 0.3, 0.45, 0.6, 1.01)      # bins [a, b)
bin <- cut(s, edges, right = FALSE)           # right=FALSE gives [a,b)
for (b in levels(bin)) {
  m <- bin == b
  cat(sprintf("bin %s n %d mean pred %.3f observed %.3f\n",
              b, sum(m), mean(s[m]), mean(y[m])))
}
fit <- d$half == "fit"                        # rows 1-200 only
lp <- qlogis(pmin(pmax(s, 1e-6), 1 - 1e-6))   # clip before logit
platt <- glm(y ~ lp, binomial, subset = fit)  # Platt scaling
cat(sprintf("Platt intercept %.3f slope %.3f\n",
            coef(platt)[1], coef(platt)[2]))
p_platt <- plogis(coef(platt)[1] + coef(platt)[2] * lp)
iso <- isoreg(s[fit], y[fit])                 # isotonic, PAVA
o <- order(s[fit]); xs <- s[fit][o]; yf <- iso$yf  # already in sorted-x order
p_iso <- yf[pmax(1, findInterval(s, xs))]     # explicit step, clipped
p_naive <- as.stepfun(iso)(s)                 # R default stepfun rule
ev <- !fit
cat(sprintf("eval Brier raw %.4f Platt %.4f isotonic %.4f\n",
            mean((s[ev] - y[ev])^2), mean((p_platt[ev] - y[ev])^2),
            mean((p_iso[ev] - y[ev])^2)))
cat(sprintf("eval Brier isotonic via as.stepfun default %.4f\n",
            mean((p_naive[ev] - y[ev])^2)))
cat("scores equal to 0.3:", sum(s == 0.3), " flagged >= 0.3:",
    sum(s >= 0.3), " flagged > 0.3:", sum(s > 0.3), "\n")
