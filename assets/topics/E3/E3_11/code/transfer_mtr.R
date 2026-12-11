# Method transfer (Topic E3.11): MTR severe-delay interpretation.
# AI-generated code, checked by running (R 4.3.3, base R only).
# Logistic regression is fitted with glm() on the train rows and
# audited on the validation rows.
# Run from the topic folder: Rscript code/transfer_mtr.R
cat(R.version.string, "| base R only\n")
d <- read.csv("data/transfer_mtr_synthetic.csv")
NAMES <- c("rain_mm", "wet_platform", "passenger_load",
           "headway_min", "signal_faults", "adverts")
tr <- d[d$split == "train", ]
va <- d[d$split == "validation", ]
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " train:", nrow(tr), " validation:", nrow(va),
    " severe_delay validation:", sum(va$severe_delay), "\n")
fit <- glm(severe_delay ~ rain_mm + wet_platform +
             passenger_load + headway_min + signal_faults +
             adverts, data = tr, family = binomial)
cat("coefficients:",
    paste(sprintf("%+.3f", coef(fit)), collapse = " "), "\n")
auc <- function(y, s) {
  r <- rank(s); n1 <- sum(y); n0 <- length(y) - n1
  (sum(r[y == 1]) - n1 * (n1 + 1) / 2) / (n1 * n0)
}
base <- auc(va$severe_delay,
            predict(fit, newdata = va, type = "response"))
cat(sprintf("validation AUC: %.3f\n", base))
set.seed(7)  # R generator: same seed number, different shuffles
results <- list()
for (name in NAMES) {
  da <- numeric(20)
  for (k in 1:20) {
    vp <- va; vp[[name]] <- sample(vp[[name]])
    da[k] <- base - auc(va$severe_delay,
                        predict(fit, newdata = vp,
                                type = "response"))
  }
  results[[name]] <- c(mean(da), sd(da))  # sd(): denominator 19
}
for (name in names(sort(sapply(results, `[`, 1),
                        decreasing = TRUE))) {
  v <- results[[name]]
  cat(sprintf("%-15s dAUC %+.3f  sd19 %.3f\n", name, v[1], v[2]))
}
da <- numeric(20)
for (k in 1:20) {  # joint rain + wet_platform, same row order
  vp <- va; idx <- sample(nrow(va))
  vp[, c("rain_mm", "wet_platform")] <-
    va[idx, c("rain_mm", "wet_platform")]
  da[k] <- base - auc(va$severe_delay,
                      predict(fit, newdata = vp,
                              type = "response"))
}
cat(sprintf(paste0("joint rain_mm+wet_platform dAUC %+.3f  ",
                   "(sum of singles %.3f)\n"), mean(da),
            results$rain_mm[1] + results$wet_platform[1]))
vals <- sapply(c(0, 5, 10, 15, 20), function(v) {
  vp <- va; vp$rain_mm <- v
  mean(predict(fit, newdata = vp, type = "response"))
})
cat("PDP rain_mm 0/5/10/15/20:",
    paste(sprintf("%.3f", vals), collapse = " "), "\n")
