# AI-generated code, checked by running.
# MASS::polr: logit P(Y <= k) = zeta_k - eta, so a
# positive coefficient means higher sleep quality.
d <- read.csv("data/transfer_sleep_synthetic.csv")
cat("rows", nrow(d), "missing", sum(is.na(d)), "\n")
print(table(d$residence, d$y))
d$y <- factor(d$y, levels = c("poor", "fair", "good",
                              "excellent"),
              ordered = TRUE)
d$residence <- factor(d$residence,
                      levels = c("hall", "home"))
fit <- MASS::polr(y ~ residence, data = d,
                  Hess = TRUE)
b <- coef(fit)[["residencehome"]]
se <- sqrt(vcov(fit)["residencehome",
                     "residencehome"])
cat(sprintf("beta %.3f  SE %.3f  common OR %.3f\n",
            b, se, exp(b)))
cat(sprintf("Wald 95%% CI for OR: %.3f to %.3f\n",
            exp(b - 1.96 * se), exp(b + 1.96 * se)))
new <- data.frame(
  residence = factor(c("hall", "home"),
                     levels = c("hall", "home")))
p <- predict(fit, newdata = new, type = "probs")
cat("predicted hall poor fair good excellent:",
    paste(sprintf("%.3f", p[1, ]), collapse = " "),
    "\n")
cat("predicted home poor fair good excellent:",
    paste(sprintf("%.3f", p[2, ]), collapse = " "),
    "\n")
cat(R.version.string, "| MASS",
    as.character(packageVersion("MASS")), "\n")
