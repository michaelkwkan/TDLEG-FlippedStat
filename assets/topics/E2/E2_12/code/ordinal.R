# AI-generated code, checked by running.
# MASS::polr models logit P(Y <= k) = zeta_k - eta,
# with eta = beta for group B, so beta > 0 means
# higher replies in group B.
d <- read.csv("data/satisfaction_synthetic.csv")
cat("rows", nrow(d), "missing", sum(is.na(d)), "\n")
print(table(d$group, d$y))
d$y <- factor(d$y, levels = c("SD", "D", "A", "SA"),
              ordered = TRUE)
d$group <- factor(d$group, levels = c("A", "B"))
fit <- MASS::polr(y ~ group, data = d, Hess = TRUE)
b <- coef(fit)[["groupB"]]
se <- sqrt(vcov(fit)["groupB", "groupB"])
cat(sprintf("beta %.3f  SE %.3f  common OR %.3f\n",
            b, se, exp(b)))
cat(sprintf("Wald 95%% CI for OR: %.3f to %.3f\n",
            exp(b - 1.96 * se), exp(b + 1.96 * se)))
cat("zeta thresholds:",
    paste(sprintf("%.3f", fit$zeta), collapse = " "),
    "\n")
new <- data.frame(group = factor(c("A", "B"),
                                 levels = c("A", "B")))
p <- predict(fit, newdata = new, type = "probs")
cat("predicted A shares SD D A SA:",
    paste(sprintf("%.3f", p[1, ]), collapse = " "),
    "\n")
cat("predicted B shares SD D A SA:",
    paste(sprintf("%.3f", p[2, ]), collapse = " "),
    "\n")
cat(R.version.string, "| MASS",
    as.character(packageVersion("MASS")), "\n")
